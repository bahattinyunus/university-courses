"""Repository-wide structural, content, and artifact integrity tests for UAOS v5.5."""

import os
import re
import sys
import unittest

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT_DIR, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import CANONICAL_CONTAINERS, discover_all_monographs
from final_sanity_check import final_sanity_check


class TestRepositoryIntegrity(unittest.TestCase):
    """Verifies canonical repository topology, monograph coverage, and generated outputs."""

    def test_sanity_check_passes(self):
        """Ensure final_sanity_check() completes with zero structural anomalies."""
        self.assertTrue(
            final_sanity_check(),
            "final_sanity_check() returned False; repository integrity check failed.",
        )

    def test_container_and_department_counts(self):
        """Verify 21 canonical containers, 374 departments, and 2618 standard tiers (00-06)."""
        self.assertEqual(
            len(CANONICAL_CONTAINERS),
            21,
            f"Expected 21 canonical containers, got {len(CANONICAL_CONTAINERS)}",
        )

        dept_count = 0
        tier_count = 0
        expected_prefixes = tuple(f"0{i}_" for i in range(7))

        for container in CANONICAL_CONTAINERS:
            c_path = os.path.join(ROOT_DIR, container)
            self.assertTrue(
                os.path.isdir(c_path),
                f"Canonical container directory missing: {container}",
            )
            depts = [
                d
                for d in os.listdir(c_path)
                if os.path.isdir(os.path.join(c_path, d)) and not d.startswith(".")
            ]
            dept_count += len(depts)
            for dept in depts:
                d_path = os.path.join(c_path, dept)
                tiers = [
                    t
                    for t in os.listdir(d_path)
                    if os.path.isdir(os.path.join(d_path, t))
                    and t.startswith(expected_prefixes)
                ]
                tier_count += len(tiers)

        self.assertEqual(dept_count, 374, f"Expected 374 departments, got {dept_count}")
        self.assertEqual(tier_count, 2618, f"Expected 2618 tiers (00-06), got {tier_count}")

    def test_monograph_count_and_full_coverage(self):
        """Verify >= 50 monographs exist and every single one of the 21 containers has >= 1."""
        monographs = discover_all_monographs()
        self.assertGreaterEqual(
            len(monographs),
            50,
            f"Expected at least 50 research monographs, found {len(monographs)}",
        )

        covered_containers = set()
        for monograph in monographs:
            container = monograph.get("container")
            if not container and monograph.get("path"):
                container = monograph["path"].replace("\\", "/").split("/")[0]
            if container:
                covered_containers.add(container)

        missing_containers = sorted(set(CANONICAL_CONTAINERS) - covered_containers)
        self.assertEqual(
            missing_containers,
            [],
            f"Containers lacking research monographs: {missing_containers}",
        )

    def test_no_legacy_template_refs(self):
        """Scan all department README.md files and ensure zero DERS_SABLONU.md references remain."""
        offenders = []
        for container in CANONICAL_CONTAINERS:
            c_path = os.path.join(ROOT_DIR, container)
            if not os.path.isdir(c_path):
                continue
            for dept in sorted(os.listdir(c_path)):
                d_path = os.path.join(c_path, dept)
                if not os.path.isdir(d_path) or dept.startswith("."):
                    continue
                readme_path = os.path.join(d_path, "README.md")
                if os.path.isfile(readme_path):
                    with open(readme_path, "r", encoding="utf-8", errors="replace") as fh:
                        if "DERS_SABLONU.md" in fh.read():
                            offenders.append(f"{container}/{dept}/README.md")

        self.assertEqual(
            offenders,
            [],
            f"Legacy DERS_SABLONU.md references found in: {offenders}",
        )

    def test_readme_images_exist(self):
        """Parse local image paths in readme.md and verify each exists on disk and is non-empty."""
        readme_path = os.path.join(ROOT_DIR, "readme.md")
        self.assertTrue(os.path.isfile(readme_path), "Root readme.md does not exist.")

        with open(readme_path, "r", encoding="utf-8") as fh:
            content = fh.read()

        md_images = re.findall(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)", content)
        html_images = re.findall(
            r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"']", content, flags=re.IGNORECASE
        )

        local_images = []
        for raw_src in md_images + html_images:
            src = raw_src.strip()
            if src.startswith(("http://", "https://", "data:", "#")):
                continue
            src = src.split("#", 1)[0].split("?", 1)[0]
            if src.startswith("./"):
                src = src[2:]
            if src:
                local_images.append(src)

        self.assertGreater(
            len(local_images),
            0,
            "Expected at least one local image reference in readme.md",
        )

        for rel_path in local_images:
            abs_path = os.path.normpath(os.path.join(ROOT_DIR, rel_path))
            self.assertTrue(
                os.path.isfile(abs_path),
                f"Local image referenced in readme.md is missing: {rel_path}",
            )
            self.assertGreater(
                os.path.getsize(abs_path),
                0,
                f"Local image referenced in readme.md is empty (0 bytes): {rel_path}",
            )

    def test_knowledge_explorer_html(self):
        """Verify docs/index.html exists, is HTML5, embeds curriculum JSON, and lists all 21 containers."""
        html_path = os.path.join(ROOT_DIR, "docs", "index.html")
        self.assertTrue(
            os.path.isfile(html_path),
            "Interactive Knowledge Graph Explorer docs/index.html is missing.",
        )

        with open(html_path, "r", encoding="utf-8") as fh:
            html_content = fh.read()

        self.assertIn(
            "<!doctype html>",
            html_content.lower(),
            "docs/index.html must begin with a <!DOCTYPE html> declaration.",
        )

        # Verify embedded curriculum JSON payload markers
        has_embedded_json = (
            '"slug"' in html_content
            and '"container"' in html_content
            and '"course_modules"' in html_content
            and '"mental_models"' in html_content
            and ('"research_papers"' in html_content or '"tiers"' in html_content)
        )
        self.assertTrue(
            has_embedded_json,
            "docs/index.html does not appear to embed enriched v5.5 curriculum JSON data.",
        )
        for marker in ('id="panel-showcase"', 'id="panel-modules"', 'id="cmd-modal"', 'id="reader-modal"'):
            self.assertIn(
                marker,
                html_content,
                f"docs/index.html must include {marker}.",
            )
        for asset_rel in (
            "docs/styles.css",
            "docs/app.js",
            "docs/assets/uaos_hero_banner.png",
            "docs/assets/arat-dynamics-footer.svg",
        ):
            abs_asset = os.path.join(ROOT_DIR, asset_rel)
            self.assertTrue(os.path.isfile(abs_asset) and os.path.getsize(abs_asset) > 0, f"Missing web asset: {asset_rel}")
        self.assertNotIn(
            "../README.md",
            html_content,
            "docs/index.html must link to lowercase ../readme.md (case-sensitive GitHub Pages fix).",
        )

        missing_in_html = [c for c in CANONICAL_CONTAINERS if c not in html_content]
        self.assertEqual(
            missing_in_html,
            [],
            f"docs/index.html is missing references to containers: {missing_in_html}",
        )

    def test_citation_metadata(self):
        """Verify CITATION.cff reflects UAOS v5.5.0, 50 monographs, and 156 course modules."""
        citation_path = os.path.join(ROOT_DIR, "CITATION.cff")
        self.assertTrue(os.path.isfile(citation_path), "CITATION.cff does not exist.")

        with open(citation_path, "r", encoding="utf-8") as fh:
            content = fh.read()

        self.assertRegex(
            content,
            r"(?m)^version:\s*['\"]?5\.5\.0['\"]?\s*$",
            "CITATION.cff must declare version: 5.5.0",
        )
        self.assertIn(
            "50",
            content,
            "CITATION.cff abstract/metadata must mention 50 research monographs.",
        )
        self.assertIn(
            "156",
            content,
            "CITATION.cff abstract/metadata must mention 156 course modules.",
        )

    def test_no_legacy_template_refs_in_tiers(self):
        """Ensure zero DERS_SABLONU references remain across all 2,618 tier README.md files."""
        expected_prefixes = tuple(f"0{i}_" for i in range(7))
        tier_readme_count = 0
        offenders = []

        for container in CANONICAL_CONTAINERS:
            c_path = os.path.join(ROOT_DIR, container)
            if not os.path.isdir(c_path):
                continue
            for dept in sorted(os.listdir(c_path)):
                d_path = os.path.join(c_path, dept)
                if not os.path.isdir(d_path) or dept.startswith("."):
                    continue
                for tier_dir in sorted(os.listdir(d_path)):
                    if not tier_dir.startswith(expected_prefixes):
                        continue
                    t_path = os.path.join(d_path, tier_dir)
                    if not os.path.isdir(t_path):
                        continue
                    readme_path = os.path.join(t_path, "README.md")
                    if os.path.isfile(readme_path):
                        tier_readme_count += 1
                        with open(readme_path, "r", encoding="utf-8", errors="replace") as fh:
                            if "DERS_SABLONU" in fh.read():
                                offenders.append(f"{container}/{dept}/{tier_dir}/README.md")

        self.assertEqual(
            tier_readme_count,
            2618,
            f"Expected 2618 tier README.md files, scanned {tier_readme_count}",
        )
        self.assertEqual(
            offenders,
            [],
            f"Legacy DERS_SABLONU references found in {len(offenders)} tier READMEs: {offenders[:10]}",
        )

    def test_bilingual_readme_and_pages_ready(self):
        """Verify README.en.md and docs/.nojekyll exist and link properly."""
        en_readme_path = os.path.join(ROOT_DIR, "README.en.md")
        self.assertTrue(os.path.isfile(en_readme_path), "README.en.md does not exist.")

        with open(en_readme_path, "r", encoding="utf-8") as fh:
            content = fh.read()

        self.assertIn("50", content, "README.en.md must mention 50 research monographs.")
        self.assertIn("./readme.md", content, "README.en.md must link to ./readme.md.")
        self.assertIn("./docs/index.html", content, "README.en.md must link to ./docs/index.html.")

        nojekyll_path = os.path.join(ROOT_DIR, "docs", ".nojekyll")
        self.assertTrue(os.path.isfile(nojekyll_path), "docs/.nojekyll does not exist.")

    def test_all_21_containers_have_flagship_portal(self):
        """Verify every canonical container has >= 1 enriched flagship department README (>2500 bytes) and >= 26 total."""
        total_flagships = 0
        missing_containers = []

        for container in CANONICAL_CONTAINERS:
            c_path = os.path.join(ROOT_DIR, container)
            if not os.path.isdir(c_path):
                missing_containers.append(container)
                continue
            container_flagships = 0
            for dept in sorted(os.listdir(c_path)):
                d_path = os.path.join(c_path, dept)
                if not os.path.isdir(d_path) or dept.startswith("."):
                    continue
                readme_path = os.path.join(d_path, "README.md")
                if os.path.isfile(readme_path) and os.path.getsize(readme_path) > 2500:
                    container_flagships += 1
            total_flagships += container_flagships
            if container_flagships < 1:
                missing_containers.append(container)

        self.assertEqual(
            missing_containers,
            [],
            f"Containers without any enriched flagship department portal (>2500 bytes): {missing_containers}",
        )
        self.assertGreaterEqual(
            total_flagships,
            26,
            f"Expected at least 26 flagship department portals across 21 containers, found {total_flagships}",
        )

    def test_all_seven_tiers_have_course_content(self):
        """Verify all 21 containers have 7/7 full-tier coverage, >= 156 course modules, and >= 206 total sub-content files."""
        expected_tiers = tuple(f"0{i}" for i in range(7))
        expected_prefixes = tuple(f"{code}_" for code in expected_tiers)
        tier_counts = {code: 0 for code in expected_tiers}
        course_module_count = 0
        monograph_count = 0
        full_tier_depts = 0
        containers_with_full_tier = set()
        undersized_modules = []
        untitled_modules = []

        for container in CANONICAL_CONTAINERS:
            c_path = os.path.join(ROOT_DIR, container)
            if not os.path.isdir(c_path):
                continue
            for dept in sorted(os.listdir(c_path)):
                d_path = os.path.join(c_path, dept)
                if not os.path.isdir(d_path) or dept.startswith("."):
                    continue
                dept_covered_tiers = set()
                for tier_dir in sorted(os.listdir(d_path)):
                    if not tier_dir.startswith(expected_prefixes):
                        continue
                    t_path = os.path.join(d_path, tier_dir)
                    if not os.path.isdir(t_path):
                        continue
                    tier_code = tier_dir[:2]
                    for fname in sorted(os.listdir(t_path)):
                        if not fname.endswith(".md") or fname.lower() == "readme.md":
                            continue
                        full_path = os.path.join(t_path, fname)
                        if not os.path.isfile(full_path):
                            continue
                        dept_covered_tiers.add(tier_code)
                        tier_counts[tier_code] += 1
                        if fname.startswith("arastirma_"):
                            monograph_count += 1
                        else:
                            course_module_count += 1
                            if os.path.getsize(full_path) < 1200:
                                undersized_modules.append(f"{container}/{dept}/{tier_dir}/{fname}")
                            with open(full_path, "r", encoding="utf-8", errors="replace") as mf:
                                has_h1 = any(
                                    line.strip().startswith("# ") and len(line.strip()) > 2
                                    for line in mf
                                )
                            if not has_h1:
                                untitled_modules.append(f"{container}/{dept}/{tier_dir}/{fname}")
                if len(dept_covered_tiers) == 7:
                    full_tier_depts += 1
                    containers_with_full_tier.add(container)

        empty_tiers = [code for code in expected_tiers if tier_counts[code] < 1]
        self.assertEqual(
            empty_tiers,
            [],
            f"Tier codes with zero non-README .md files across the repo: {empty_tiers} (counts={tier_counts})",
        )
        missing_full_containers = sorted(set(CANONICAL_CONTAINERS) - containers_with_full_tier)
        self.assertEqual(
            missing_full_containers,
            [],
            f"Containers lacking a full 7/7 tier (00-06) flagship discipline: {missing_full_containers}",
        )
        self.assertGreaterEqual(
            full_tier_depts,
            26,
            f"Expected at least 26 full 7/7 tier disciplines, found {full_tier_depts}",
        )
        self.assertEqual(
            undersized_modules,
            [],
            f"Course modules smaller than 1200 bytes: {undersized_modules[:10]}",
        )
        self.assertEqual(
            untitled_modules,
            [],
            f"Course modules missing a valid '# ' H1 heading: {untitled_modules[:10]}",
        )
        self.assertGreaterEqual(
            course_module_count,
            156,
            f"Expected at least 156 non-monograph course modules across tiers 00-06, found {course_module_count}",
        )
        total_sub_content = monograph_count + course_module_count
        self.assertGreaterEqual(
            total_sub_content,
            206,
            f"Expected at least 206 total sub-content files (monographs + course modules), found {total_sub_content}",
        )


if __name__ == "__main__":
    unittest.main()
