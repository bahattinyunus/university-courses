#!/usr/bin/env python3
"""
University Courses (UC) - Department README Template & Diacritic Fixer
Bölüm README.md dosyalarındaki ölü DERS_SABLONU.md referanslarını ve ASCII başlıkları
(10 amiral gemisi bölümü hariç tutarak) güvenli ve deterministik biçimde düzeltir.
"""
import os
import re
import sys

# Safe UTF-8 encoding for Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import (
    ROOT_DIR,
    CANONICAL_CONTAINERS,
    format_dept_name,
)

FLAGSHIP_EXCLUSIONS = {
    "meta_muhendislik/bilgisayar_muhendisligi",
    "meta_muhendislik/yapay_zeka_ve_veri_muhendisligi",
    "meta_muhendislik/siber_guvenlik_muhendisligi",
    "temel_bilimler/matematik",
    "temel_bilimler/fizik",
    "saglik/tip",
    "hukuk_bilimi/hukuk",
    "sosyal_ve_beseri_bilimler/felsefe",
    "epistemik/zihin_mimarisi",
    "ozel_arastirma_alanlari/kuantum_muhendisligi",
}

TEMPLATE_LINK = "[templates/COURSE_TEMPLATE.md](../../templates/COURSE_TEMPLATE.md)"
TR_DIACRITICS = set("çğıöşüÇĞİÖŞÜ")
ASCII_TR_MAP = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
INTRO_RE = re.compile(r"^Bu klasör \*\*(.+?)\*\* (alanına ait .+)$")


def _count_tr_diacritics(text: str) -> int:
    return sum(1 for ch in text if ch in TR_DIACRITICS)


def _normalize_ascii(text: str) -> str:
    return text.translate(ASCII_TR_MAP).lower()


def _is_standard_heading(heading: str, dept_slug: str, formatted_name: str) -> bool:
    """Return True only if the H1 heading is a plain title (not custom prose/emoji)."""
    if not heading:
        return False
    # Custom headings (e.g. emojis or bilingual parenthetical titles) must not be touched
    if any(ord(ch) > 0x024F for ch in heading):
        return False
    if "(" in heading or ")" in heading:
        return False
    norm_h = re.sub(r"[^a-z0-9]+", " ", _normalize_ascii(heading)).strip()
    norm_f = re.sub(r"[^a-z0-9]+", " ", _normalize_ascii(formatted_name)).strip()
    norm_s = re.sub(r"[^a-z0-9]+", " ", dept_slug.lower()).strip()
    return norm_h == norm_f or norm_h == norm_s or bool(
        set(norm_h.split()) & set(norm_s.split())
    )


def _should_replace_title(existing: str, formatted: str) -> bool:
    """
    Replace existing title with formatted_name only when it improves diacritics
    or capitalization/acronyms without losing existing Turkish characters.
    """
    if existing == formatted:
        return False
    existing_tr = _count_tr_diacritics(existing)
    formatted_tr = _count_tr_diacritics(formatted)
    if formatted_tr > existing_tr:
        return True
    if formatted_tr == existing_tr and _normalize_ascii(existing) == _normalize_ascii(formatted):
        return True
    # Also allow upgrading purely ASCII legacy titles (e.g. 'Mikro Elektro Mekanik Sistemler Mems')
    if existing_tr == 0 and formatted != existing:
        return True
    return False


def _fix_template_references(text: str) -> str:
    """Replace DERS_SABLONU.md and bare templates/COURSE_TEMPLATE.md with relative links."""
    # Cleanly rephrase the standard Turkish tip sentence first
    text = text.replace(
        "ana dizindeki `DERS_SABLONU.md` dosyasını kopyalayarak",
        f"{TEMPLATE_LINK} şablonunu kopyalayarak",
    )
    text = text.replace(
        "ana dizindeki DERS_SABLONU.md dosyasını kopyalayarak",
        f"{TEMPLATE_LINK} şablonunu kopyalayarak",
    )
    # Catch any remaining DERS_SABLONU.md references
    text = re.sub(r"`DERS_SABLONU\.md`", TEMPLATE_LINK, text)
    text = re.sub(r"(?<!\[)DERS_SABLONU\.md", TEMPLATE_LINK, text)

    # Linkify bare `templates/COURSE_TEMPLATE.md` when not already part of a markdown link
    text = re.sub(
        r"`templates/COURSE_TEMPLATE\.md`",
        TEMPLATE_LINK,
        text,
    )
    return text


def _fix_department_readme_content(text: str, dept_slug: str) -> str:
    """Apply template link fixes and safe Turkish title fixes while preserving custom content."""
    formatted_name = format_dept_name(dept_slug)
    lines = text.splitlines()

    if lines:
        has_standard_intro = len(lines) >= 3 and bool(INTRO_RE.match(lines[2]))

        if lines[0].startswith("# "):
            existing_h1 = lines[0][2:].strip()
            if (has_standard_intro or _is_standard_heading(existing_h1, dept_slug, formatted_name)) and _should_replace_title(existing_h1, formatted_name):
                lines[0] = f"# {formatted_name}"

        if has_standard_intro:
            m = INTRO_RE.match(lines[2])
            if m:
                existing_bold, suffix = m.group(1), m.group(2)
                if _should_replace_title(existing_bold, formatted_name):
                    lines[2] = f"Bu klasör **{formatted_name}** {suffix}"

    updated = "\n".join(lines)
    if text.endswith("\n"):
        updated += "\n"

    return _fix_template_references(updated)


def fix_department_templates() -> dict:
    """Update non-flagship department README.md files across all canonical containers."""
    stats = {
        "scanned": 0,
        "skipped_flagship": 0,
        "updated": 0,
        "unchanged": 0,
        "missing": 0,
    }

    for container in CANONICAL_CONTAINERS:
        c_path = os.path.join(ROOT_DIR, container)
        if not os.path.isdir(c_path):
            continue

        depts = sorted(
            d for d in os.listdir(c_path)
            if os.path.isdir(os.path.join(c_path, d)) and not d.startswith('.')
        )
        for dept_slug in depts:
            rel_dept = f"{container}/{dept_slug}"
            if rel_dept in FLAGSHIP_EXCLUSIONS:
                stats["skipped_flagship"] += 1
                continue

            readme_path = os.path.join(c_path, dept_slug, "README.md")
            if not os.path.isfile(readme_path):
                stats["missing"] += 1
                continue

            stats["scanned"] += 1
            with open(readme_path, "r", encoding="utf-8") as f:
                original = f.read()

            updated = _fix_department_readme_content(original, dept_slug)
            if updated != original:
                with open(readme_path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(updated)
                stats["updated"] += 1
            else:
                stats["unchanged"] += 1

    print(
        f"Department templates processed: scanned={stats['scanned']}, "
        f"updated={stats['updated']}, unchanged={stats['unchanged']}, "
        f"skipped_flagship={stats['skipped_flagship']}, missing={stats['missing']}."
    )
    return stats


if __name__ == "__main__":
    fix_department_templates()
