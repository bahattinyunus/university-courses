#!/usr/bin/env python3
"""
University Courses (UAOS) - Repository Integrity & Sanity Check
Verifies canonical containers, departments, 00-06 tiers, markdown links,
monograph quality thresholds, and root README local image references.
"""
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import CANONICAL_CONTAINERS, ROOT_DIR, discover_all_monographs

_MD_LINK_RE = re.compile(r'\]\(([^)]+)\)')
_MD_IMAGE_RE = re.compile(r'!\[[^\]]*\]\(([^)]+)\)')
_HTML_SRC_RE = re.compile(r'src\s*=\s*["\']([^"\']+)["\']', re.IGNORECASE)


def _check_relative_links(md_path: str, base_dir: str, label: str, errors: list[str]) -> None:
    """Verify relative markdown links and ensure no DERS_SABLONU leftovers remain."""
    try:
        with open(md_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except OSError as exc:
        errors.append(f"Unreadable README ({label}): {exc}")
        return

    if 'DERS_SABLONU' in content:
        errors.append(f"DERS_SABLONU leftover in {label}")

    for match in _MD_LINK_RE.finditer(content):
        target = match.group(1).strip()
        if not target or target.startswith(('http://', 'https://', 'mailto:', 'tel:', 'javascript:', '#')):
            continue
        no_title = re.split(r'\s+["\']', target, maxsplit=1)[0].strip()
        clean_target = no_title.split('#', 1)[0].split('?', 1)[0].strip('<> "\'')
        if not clean_target:
            continue
        resolved = os.path.normpath(os.path.join(base_dir, clean_target))
        if not os.path.exists(resolved):
            errors.append(f"Broken relative link in {label}: {target}")


def _verify_readme_images(root_dir: str, errors: list[str], filename: str = 'readme.md') -> int:
    """Verify every local image referenced in a root README exists on disk."""
    readme_path = os.path.join(root_dir, filename)
    if not os.path.isfile(readme_path):
        return 0

    try:
        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except OSError as exc:
        errors.append(f"Unreadable {filename}: {exc}")
        return 0

    image_paths: list[str] = []
    for pattern in (_MD_IMAGE_RE, _HTML_SRC_RE):
        for match in pattern.finditer(content):
            src = match.group(1).strip()
            if not src or src.startswith(('http://', 'https://', 'data:')):
                continue
            clean_src = src.split('#', 1)[0].split('?', 1)[0].strip()
            if clean_src:
                image_paths.append(clean_src)

    verified = 0
    for rel_img in image_paths:
        resolved = os.path.normpath(os.path.join(root_dir, rel_img))
        if os.path.exists(resolved):
            verified += 1
        else:
            errors.append(f"Missing README image: {rel_img}")
    return verified


def final_sanity_check() -> bool:
    """Run full integrity verification across canonical UAOS containers."""
    errors: list[str] = []
    container_count = 0
    dept_count = 0
    tier_count = 0
    tier_readme_count = 0
    course_module_count = 0
    full_tier_dept_count = 0

    for container in CANONICAL_CONTAINERS:
        c_path = os.path.join(ROOT_DIR, container)
        if not os.path.isdir(c_path):
            errors.append(f"Missing canonical container directory: {container}")
            continue

        container_count += 1
        if not os.path.isfile(os.path.join(c_path, 'README.md')):
            errors.append(f"Missing container README.md: {container}/README.md")

        for dept in sorted(os.listdir(c_path)):
            d_path = os.path.join(c_path, dept)
            if not os.path.isdir(d_path) or dept.startswith('.'):
                continue

            dept_count += 1
            dept_readme = os.path.join(d_path, 'README.md')
            if not os.path.isfile(dept_readme):
                errors.append(f"Missing README: {container}/{dept}")
            else:
                _check_relative_links(dept_readme, d_path, f"{container}/{dept}/README.md", errors)

            dept_entries = os.listdir(d_path)
            covered_tier_codes = set()
            for i in range(7):
                matching_tiers = [
                    t_dir for t_dir in sorted(dept_entries)
                    if t_dir.startswith(f"0{i}_") and os.path.isdir(os.path.join(d_path, t_dir))
                ]
                if not matching_tiers:
                    errors.append(f"Missing Tier Directory 0{i}: {container}/{dept}")
                    continue
                for t_dir in matching_tiers:
                    tier_count += 1
                    t_path = os.path.join(d_path, t_dir)
                    tier_readme = os.path.join(t_path, 'README.md')
                    if not os.path.isfile(tier_readme):
                        errors.append(f"Missing Tier README: {container}/{dept}/{t_dir}")
                    else:
                        tier_readme_count += 1
                        _check_relative_links(
                            tier_readme,
                            t_path,
                            f"{container}/{dept}/{t_dir}/README.md",
                            errors,
                        )
                    for fname in sorted(os.listdir(t_path)):
                        if not fname.endswith('.md') or fname.lower() == 'readme.md':
                            continue
                        f_full = os.path.join(t_path, fname)
                        if not os.path.isfile(f_full):
                            continue
                        covered_tier_codes.add(f"0{i}")
                        if not fname.startswith('arastirma_'):
                            course_module_count += 1
                            rel_label = f"{container}/{dept}/{t_dir}/{fname}"
                            if os.path.getsize(f_full) < 1200:
                                errors.append(f"Course module too small ({os.path.getsize(f_full)} bytes < 1200): {rel_label}")
                            try:
                                with open(f_full, 'r', encoding='utf-8') as mf:
                                    has_h1 = any(line.strip().startswith('# ') and len(line.strip()) > 2 for line in mf)
                                if not has_h1:
                                    errors.append(f"Course module missing valid '# ' title: {rel_label}")
                            except OSError as exc:
                                errors.append(f"Unreadable course module {rel_label}: {exc}")
                            _check_relative_links(f_full, t_path, rel_label, errors)
            if len(covered_tier_codes) == 7:
                full_tier_dept_count += 1

    monographs = discover_all_monographs(ROOT_DIR)
    monograph_count = len(monographs)
    for m in monographs:
        m_full = os.path.join(ROOT_DIR, m['rel_path'])
        if m['bytes'] < 2500:
            errors.append(f"Monograph too small ({m['bytes']} bytes < 2500): {m['rel_path']}")
        try:
            with open(m_full, 'r', encoding='utf-8') as f:
                has_h1 = any(line.strip().startswith('# ') and len(line.strip()) > 2 for line in f)
            if not has_h1:
                errors.append(f"Monograph missing valid '# ' title: {m['rel_path']}")
        except OSError as exc:
            errors.append(f"Unreadable monograph {m['rel_path']}: {exc}")

    image_count = _verify_readme_images(ROOT_DIR, errors, 'readme.md')

    en_readme = os.path.join(ROOT_DIR, 'README.en.md')
    if not os.path.isfile(en_readme):
        errors.append("Missing English overview: README.en.md")
    else:
        _check_relative_links(en_readme, ROOT_DIR, 'README.en.md', errors)
        image_count += _verify_readme_images(ROOT_DIR, errors, 'README.en.md')

    nojekyll_path = os.path.join(ROOT_DIR, 'docs', '.nojekyll')
    if not os.path.isfile(nojekyll_path):
        errors.append("Missing GitHub Pages marker: docs/.nojekyll")

    print("==================================================")
    print("           REPOSITORY INTEGRITY REPORT            ")
    print("==================================================")
    print(f"Containers Verified   : {container_count}")
    print(f"Departments Verified  : {dept_count} ({full_tier_dept_count} full 7/7 tier)")
    print(f"Tiers (00-06) Verified: {tier_count} ({tier_readme_count} READMEs)")
    print(f"Course Modules Verified: {course_module_count}")
    print(f"Monographs Verified   : {monograph_count}")
    print(f"README Images Verified: {image_count}")
    print(f"Bilingual/Pages Ready : README.en.md={os.path.isfile(en_readme)}, .nojekyll={os.path.isfile(nojekyll_path)}")
    print("--------------------------------------------------")

    if not errors:
        print("[SUCCESS] ALL CLEAR: Every node, link, monograph, and image is verified.")
        print("==================================================")
        return True

    print(f"[FAILED] FOUND {len(errors)} ANOMALIES:")
    for err in errors[:25]:
        print(f"  - {err}")
    if len(errors) > 25:
        print(f"  ... and {len(errors) - 25} more.")
    print("==================================================")
    return False


if __name__ == "__main__":
    if not final_sanity_check():
        sys.exit(1)
