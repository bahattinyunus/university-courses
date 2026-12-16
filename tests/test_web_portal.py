"""Quartz 4 knowledge vault scaffold, content sync, artwork, and CI workflow tests for ULUĞ."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from sync_quartz_site import PILLAR_DIR_MAP, sync_quartz_site
from sync_starlight_site import SRC_ARTWORKS

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MIN_ARTWORK_BYTES = 50_000


class TestQuartzInfrastructure(unittest.TestCase):
    """Verifies official Quartz 4 core files, layout, workflows, and legacy removal."""

    def test_quartz_config_and_core_exist(self):
        """Verify Quartz 4 core files, custom PageTitle/Footer, and deploy workflow exist."""
        required_files = (
            "site/package.json",
            "site/tsconfig.json",
            "site/quartz.config.ts",
            "site/quartz.layout.ts",
            "site/quartz/build.ts",
            "site/quartz/components/Graph.tsx",
            "site/quartz/components/Explorer.tsx",
            "site/quartz/components/Backlinks.tsx",
            "site/quartz/components/Footer.tsx",
            "site/quartz/components/PageTitle.tsx",
            "site/quartz/components/UlugTopNav.tsx",
            "site/quartz/components/UlugHomeHero.tsx",
            "site/quartz/components/scripts/ulugTopNav.inline.ts",
            "site/quartz/components/scripts/ulugHome.inline.ts",
            "site/quartz/components/styles/ulugHome.scss",
            "site/quartz/data/ulugData.ts",
            "site/quartz/styles/custom.scss",
            "site/quartz/static/icon.png",
            ".github/workflows/deploy-pages.yml",
        )
        for rel in required_files:
            path = ROOT / rel
            with self.subTest(file=rel):
                self.assertTrue(path.is_file(), f"Missing Quartz file: {rel}")
                self.assertGreater(path.stat().st_size, 0, f"Quartz file empty: {rel}")

        pkg = json.loads((ROOT / "site" / "package.json").read_text(encoding="utf-8"))
        self.assertEqual(pkg.get("name"), "@jackyzha0/quartz")

        cfg = (ROOT / "site" / "quartz.config.ts").read_text(encoding="utf-8")
        self.assertIn('pageTitle: "ULUĞ"', cfg)
        self.assertIn('locale: "tr-TR"', cfg)
        self.assertIn("Newsreader", cfg)
        self.assertIn("bahattinyunus.github.io/university-courses", cfg)

        topnav = (ROOT / "site" / "quartz" / "components" / "UlugTopNav.tsx").read_text(encoding="utf-8")
        self.assertIn("data-ulug-toggle-theme", topnav)

        home_hero = (ROOT / "site" / "quartz" / "components" / "UlugHomeHero.tsx").read_text(encoding="utf-8")
        self.assertIn("ulug-cat-rail", home_hero)
        self.assertIn("data-ulug-hero-jump", home_hero)

        footer = (ROOT / "site" / "quartz" / "components" / "Footer.tsx").read_text(encoding="utf-8")
        self.assertIn("Arat Dynamics", footer)
        self.assertIn("ulug-footer", footer)

        layout = (ROOT / "site" / "quartz.layout.ts").read_text(encoding="utf-8")
        self.assertIn("Component.Graph(", layout)
        self.assertIn("Component.Explorer(", layout)
        self.assertIn("Component.Backlinks(", layout)
        self.assertIn("Component.UlugTopNav(", layout)
        self.assertIn("Component.UlugHomeHero(", layout)

        comp_barrel = (ROOT / "site" / "quartz" / "components" / "index.ts").read_text(encoding="utf-8")
        self.assertIn("UlugTopNav", comp_barrel)
        self.assertIn("UlugHomeHero", comp_barrel)

        wf = (ROOT / ".github" / "workflows" / "deploy-pages.yml").read_text(encoding="utf-8")
        self.assertIn("sync_quartz_site.py", wf)
        self.assertIn("npx quartz build", wf)

    def test_legacy_custom_mashup_removed(self):
        """Ensure obsolete vanilla web_templates and old Astro/vanilla assets are removed."""
        obsolete = (
            "scripts/web_templates",
            "docs/app.js",
            "docs/styles.css",
            "docs/styles",
            "docs/modules",
            "docs/assets",
            "site/astro.config.mjs",
        )
        for rel in obsolete:
            self.assertFalse(
                (ROOT / rel).exists(),
                f"Legacy portal artifact should be removed: {rel}",
            )


class TestQuartzArtworksAndVaultSync(unittest.TestCase):
    """Verifies all 12 artworks and hierarchical Quartz vault generation across 660+ notes."""

    @classmethod
    def setUpClass(cls):
        cls.sync_info = sync_quartz_site()
        cls.content_dir = ROOT / "site" / "content"

    def test_artworks_valid_png_and_mirrored_to_quartz(self):
        """Verify all 12 PNG artworks exist in root assets/ and mirror to site/content/assets/."""
        pngs = [a for a in SRC_ARTWORKS if a.endswith(".png")]
        self.assertEqual(len(pngs), 12)
        for fname in pngs:
            src = ROOT / "assets" / fname
            dst = self.content_dir / "assets" / fname
            with self.subTest(artwork=fname):
                self.assertTrue(src.is_file(), f"Missing {src}")
                self.assertTrue(dst.is_file(), f"Missing mirrored {dst}")
                data = src.read_bytes()
                self.assertTrue(data.startswith(PNG_MAGIC), f"{fname} missing PNG magic")
                self.assertGreater(len(data), MIN_ARTWORK_BYTES, f"{fname} too small")
                self.assertEqual(data, dst.read_bytes(), f"{fname} out of sync in site/content/assets/")

    def test_quartz_vault_structure_and_counts(self):
        """Verify home, 5 pillars, 21 faculties, 374 depts, 156 modules, 50 monographs, 6 tracks, 5 labs, 12 extras."""
        self.assertTrue((self.content_dir / "index.md").is_file())
        for guide in (
            "index.md",
            "ulug-mimarisi.md",
            "374-disiplin-katalogu.md",
            "16-zihinsel-model.md",
            "sozluk.md",
            "ders-sablonu.md",
            "katki-rehberi.md",
            "git-rehberi.md",
            "davranis-kurallari.md",
            "lisans.md",
        ):
            self.assertTrue((self.content_dir / "00-Baslangic" / guide).is_file(), f"Missing 00-Baslangic/{guide}")

        for p_dir in PILLAR_DIR_MAP.values():
            self.assertTrue((self.content_dir / p_dir / "index.md").is_file(), f"Missing {p_dir}/index.md")

        def count_notes(folder: str) -> int:
            d = self.content_dir / folder
            return len([p for p in d.glob("*.md") if p.name != "index.md"])

        self.assertEqual(count_notes("06-Polimatik-Rotalar"), 6)
        self.assertEqual(count_notes("07-Kod-Laboratuvarlari"), 5)
        self.assertEqual(count_notes("08-Ek-Alan-Rehberleri"), 12)

        raw_ts = (ROOT / "site" / "quartz" / "data" / "ulugData.ts").read_text(encoding="utf-8")
        json_start = raw_ts.index("{")
        json_end = raw_ts.rfind("}") + 1
        ulug_data = json.loads(raw_ts[json_start:json_end])
        self.assertEqual(len(ulug_data["pillars"]), 5)
        self.assertEqual(len(ulug_data["faculties"]), 21)
        self.assertEqual(sum(len(f["disciplines"]) for f in ulug_data["faculties"]), 374)
        self.assertEqual(len(ulug_data["tiers"]), 7)
        self.assertEqual(len(ulug_data["tracks"]), 6)
        self.assertEqual(len(ulug_data["labs"]), 5)
        self.assertEqual(len(ulug_data["extra_docs"]), 12)
        self.assertEqual(len(ulug_data["featured_monographs"]), 12)
        self.assertEqual(len(ulug_data["mental_models"]), 16)

        all_mds = list(self.content_dir.rglob("*.md"))
        self.assertGreaterEqual(len(all_mds), 620)
        for md_file in all_mds:
            txt = md_file.read_text(encoding="utf-8")
            self.assertTrue(txt.startswith("---\n"), f"Missing frontmatter: {md_file.relative_to(ROOT)}")
            self.assertIn("title:", txt[:400])

    def test_zero_github_content_redirects(self):
        """Ensure zero generated Quartz notes link out to github.com/.../tree/ or /blob/."""
        forbidden = (
            "github.com/bahattinyunus/university-courses/tree/",
            "github.com/bahattinyunus/university-courses/blob/",
        )
        for md_file in self.content_dir.rglob("*.md"):
            txt = md_file.read_text(encoding="utf-8")
            for pat in forbidden:
                self.assertNotIn(
                    pat,
                    txt,
                    f"Unexpected GitHub content redirect ({pat}) in {md_file.relative_to(ROOT)}",
                )


if __name__ == "__main__":
    unittest.main()
