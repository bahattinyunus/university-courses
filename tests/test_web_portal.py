"""Astro Starlight portal scaffold, content sync, asset, and workflow tests for UAOS v5.5."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from sync_starlight_site import sync_starlight_site

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MIN_ARTWORK_BYTES = 50_000

STARLIGHT_ARTWORKS = (
    "uaos_portal_hero_v6.png",
    "uaos_study_sanctuary.png",
    "uaos_constellation_nebula.png",
    "uaos_research_library.png",
    "ulug_track_ai.png",
    "ulug_track_space.png",
    "ulug_track_cyber.png",
    "ulug_track_biotech.png",
    "ulug_track_fintech.png",
    "ulug_track_civilization.png",
    "ulug_samarkand_banner.png",
    "ulug_code_lab.png",
)


class TestStarlightInfrastructure(unittest.TestCase):
    """Verifies official Astro Starlight project files, workflows, and removal of old mashup."""

    def test_starlight_config_and_components_exist(self):
        """Verify Astro 7 / Starlight core project files and custom theme/footer exist."""
        required_files = (
            "site/package.json",
            "site/tsconfig.json",
            "site/astro.config.mjs",
            "site/src/content.config.ts",
            "site/src/styles/uaos-theme.css",
            "site/src/components/Hero.astro",
            "site/src/components/PillarShowcase.astro",
            "site/src/components/AcademicCatalog.astro",
            "site/src/components/TierProtocol.astro",
            "site/src/components/TracksSection.astro",
            "site/src/components/LibraryTabs.astro",
            "site/src/components/MentalModelsSection.astro",
            "site/src/components/UaosHome.astro",
            "site/src/components/Footer.astro",
            "site/src/assets/ulug-crest.svg",
            "site/public/favicon.svg",
            ".github/workflows/deploy-pages.yml",
        )
        for rel in required_files:
            path = ROOT / rel
            with self.subTest(file=rel):
                self.assertTrue(path.is_file(), f"Missing Starlight project file: {rel}")
                self.assertGreater(path.stat().st_size, 0, f"Starlight file is empty: {rel}")

        pkg = json.loads((ROOT / "site" / "package.json").read_text(encoding="utf-8"))
        deps = pkg.get("dependencies", {})
        for dep in ("astro", "@astrojs/starlight", "starlight-theme-black", "remark-math", "rehype-katex", "katex"):
            self.assertIn(dep, deps, f"site/package.json must declare {dep}")

        config_text = (ROOT / "site" / "astro.config.mjs").read_text(encoding="utf-8")
        self.assertIn("@astrojs/starlight", config_text)
        self.assertIn("starlightThemeBlack", config_text)
        self.assertIn("title: 'ULUĞ'", config_text)
        self.assertIn("ulug-crest.svg", config_text)
        self.assertIn("Footer: './src/components/Footer.astro'", config_text)
        self.assertIn("remarkMath", config_text)
        self.assertIn("rehypeKatex", config_text)

    def test_legacy_custom_mashup_removed(self):
        """Ensure obsolete vanilla web_templates and old docs/app.js mashup artifacts are absent."""
        obsolete = (
            "scripts/web_templates",
            "docs/app.js",
            "docs/styles.css",
            "docs/styles",
            "docs/modules",
            "docs/assets",
        )
        for rel in obsolete:
            self.assertFalse(
                (ROOT / rel).exists(),
                f"Legacy portal artifact should be removed: {rel}",
            )


class TestStarlightArtworksAndSync(unittest.TestCase):
    """Verifies artworks and deterministic Starlight markdown sync across all curriculum entities."""

    @classmethod
    def setUpClass(cls):
        cls.sync_info = sync_starlight_site()
        cls.docs_dir = ROOT / "site" / "src" / "content" / "docs"

    def test_artworks_valid_png_and_mirrored(self):
        """Verify 4 PNG artworks and Arat Dynamics SVG exist and mirror cleanly to site/."""
        for fname in STARLIGHT_ARTWORKS:
            root_art = ROOT / "assets" / fname
            site_art = ROOT / "site" / "src" / "assets" / fname
            with self.subTest(artwork=fname):
                self.assertTrue(root_art.is_file(), f"Missing {root_art}")
                self.assertTrue(site_art.is_file(), f"Missing mirrored {site_art}")
                data = root_art.read_bytes()
                self.assertTrue(data.startswith(PNG_MAGIC), f"{fname} missing PNG signature")
                self.assertGreater(len(data), MIN_ARTWORK_BYTES, f"{fname} unexpectedly small")
                self.assertEqual(data, site_art.read_bytes(), f"{fname} out of sync in site/src/assets/")

        footer_src = ROOT / "assets" / "arat-dynamics-footer.svg"
        footer_pub = ROOT / "site" / "public" / "assets" / "arat-dynamics-footer.svg"
        self.assertTrue(footer_src.is_file() and footer_pub.is_file())
        self.assertEqual(footer_src.read_bytes(), footer_pub.read_bytes())

        crest_src = ROOT / "assets" / "ulug-crest.svg"
        crest_dst = ROOT / "site" / "src" / "assets" / "ulug-crest.svg"
        self.assertTrue(crest_src.is_file() and crest_dst.is_file())
        self.assertEqual(crest_src.read_bytes(), crest_dst.read_bytes())

    def test_generated_starlight_content_counts_and_frontmatter(self):
        """Verify synced counts (21 faculties, 26 flagships, 156 modules, 50 monographs, 6 tracks, 5 labs, 12 extras)."""
        for top in (
            "index.mdx",
            "genel-bakis.md",
            "disiplinler.md",
            "zihinsel-modeller.md",
            "ders-sablonu.md",
            "katki-rehberi.md",
            "lisans.md",
            "sozluk.md",
            "davranis-kurallari.md",
            "git-rehberi.md",
        ):
            self.assertTrue((self.docs_dir / top).is_file(), f"Missing synced page: {top}")

        def count_pages(subdir: str) -> int:
            d = self.docs_dir / subdir
            return len([p for p in d.glob("*.md") if p.name != "index.md"])

        self.assertEqual(count_pages("rotalar"), 6)
        self.assertEqual(count_pages("fakulteler"), 21)
        self.assertEqual(count_pages("amiral"), 26)
        self.assertEqual(count_pages("moduller"), 156)
        self.assertEqual(count_pages("monograflar"), 50)
        self.assertEqual(count_pages("laboratuvar"), 5)
        self.assertEqual(count_pages("ek-kaynaklar"), 12)
        self.assertTrue((self.docs_dir / "bolumler" / "index.md").is_file(), "Missing bolumler/index.md")
        self.assertEqual(count_pages("bolumler"), 374)

        index_mdx_text = (self.docs_dir / "index.mdx").read_text(encoding="utf-8")
        self.assertIn("UaosHome", index_mdx_text, "index.mdx must render UaosHome showcase component")

        home_json_path = ROOT / "site" / "src" / "data" / "uaos-home.json"
        self.assertTrue(home_json_path.is_file(), "Missing site/src/data/uaos-home.json")
        home_data = json.loads(home_json_path.read_text(encoding="utf-8"))
        self.assertEqual(len(home_data.get("faculties", [])), 21)
        all_home_depts = [d for fac in home_data["faculties"] for d in fac.get("disciplines", [])]
        self.assertEqual(len(all_home_depts), 374)
        self.assertEqual(sum(1 for d in all_home_depts if d.get("flagship")), 26)
        self.assertEqual(len(home_data.get("tracks", [])), 6)
        self.assertEqual(len(home_data.get("monographs", [])), 50)
        self.assertEqual(len(home_data.get("mental_models", [])), 16)

        for md_file in self.docs_dir.rglob("*.md"):
            txt = md_file.read_text(encoding="utf-8")
            self.assertTrue(
                txt.startswith("---\n"),
                f"Generated Starlight page missing frontmatter: {md_file.relative_to(ROOT)}",
            )
            self.assertIn("title:", txt[:400])

    def test_no_github_content_redirects(self):
        """Ensure zero generated docs redirect to github.com/tree or /blob and dept pages have 7 tier guides."""
        forbidden = (
            "github.com/bahattinyunus/university-courses/tree/",
            "github.com/bahattinyunus/university-courses/blob/",
        )
        for doc_file in list(self.docs_dir.rglob("*.md")) + list(self.docs_dir.rglob("*.mdx")):
            txt = doc_file.read_text(encoding="utf-8")
            for pat in forbidden:
                self.assertNotIn(
                    pat,
                    txt,
                    f"Unexpected GitHub content redirect ({pat}) in {doc_file.relative_to(ROOT)}",
                )

        sample_dept = self.docs_dir / "bolumler" / "adli-bilisim-muhendisligi.md"
        self.assertTrue(sample_dept.is_file(), "Missing sample department page adli-bilisim-muhendisligi.md")
        dept_txt = sample_dept.read_text(encoding="utf-8")
        for code in ("00", "01", "02", "03", "04", "05", "06"):
            self.assertIn(f'id="kademe-{code}"', dept_txt)

    def test_taxonomy_pillars_tiers_and_resources_json(self):
        """Verify uaos-home.json taxonomy: 5 pillars, 7 tiers, faculties/disciplines schema, featured modules, labs, extras."""
        home_json_path = ROOT / "site" / "src" / "data" / "uaos-home.json"
        self.assertTrue(home_json_path.is_file(), "Missing site/src/data/uaos-home.json")
        home_data = json.loads(home_json_path.read_text(encoding="utf-8"))

        pillars = home_data.get("pillars", [])
        self.assertEqual(len(pillars), 5)
        pillar_ids = {p.get("id") for p in pillars}
        self.assertNotIn(None, pillar_ids)
        self.assertEqual(len(pillar_ids), 5)
        self.assertEqual(sum(p["faculty_count"] for p in pillars), 21)
        self.assertEqual(sum(p["dept_count"] for p in pillars), 374)
        self.assertEqual(sum(p["module_count"] for p in pillars), 156)
        self.assertEqual(sum(p["monograph_count"] for p in pillars), 50)
        self.assertEqual(sum(p["flagship_count"] for p in pillars), 26)

        faculties = home_data.get("faculties", [])
        self.assertEqual(len(faculties), 21)
        for fac in faculties:
            self.assertIn(fac.get("pillar_id"), pillar_ids)
            clean_title = fac.get("clean_title", "")
            self.assertIsInstance(clean_title, str)
            self.assertTrue(clean_title.strip(), f"Empty clean_title in faculty: {fac.get('key')}")
            for disc in fac.get("disciplines", []):
                self.assertIn("pillar_id", disc)
                self.assertIn(disc["pillar_id"], pillar_ids)
                self.assertIn("has_lab", disc)
                self.assertIsInstance(disc["has_lab"], bool)
                self.assertIn("has_extra", disc)
                self.assertIsInstance(disc["has_extra"], bool)

        tiers = home_data.get("tiers", [])
        self.assertEqual(len(tiers), 7)
        self.assertEqual([t.get("code") for t in tiers], ["00", "01", "02", "03", "04", "05", "06"])
        for tier in tiers:
            self.assertTrue(str(tier.get("scope", "")).strip(), f"Missing scope for tier {tier.get('code')}")
            self.assertTrue(str(tier.get("outcome", "")).strip(), f"Missing outcome for tier {tier.get('code')}")

        featured_modules = home_data.get("featured_modules", [])
        self.assertGreaterEqual(len(featured_modules), 25)
        featured_pillars = set()
        for mod in featured_modules:
            self.assertTrue(str(mod.get("title", "")).strip())
            self.assertTrue(str(mod.get("route", "")).strip())
            pid = mod.get("pillar_id")
            self.assertIn(pid, pillar_ids)
            featured_pillars.add(pid)
        self.assertEqual(featured_pillars, pillar_ids, "featured_modules must cover all 5 pillars")

        stats = home_data.get("stats", {})
        labs = home_data.get("labs", [])
        self.assertEqual(len(labs), 5)
        self.assertEqual(stats.get("labs"), 5)
        self.assertEqual(stats.get("code_files"), 10)

        extra_docs = home_data.get("extra_docs", [])
        self.assertEqual(len(extra_docs), 12)
        self.assertEqual(stats.get("extra_docs"), 12)


if __name__ == "__main__":
    unittest.main()
