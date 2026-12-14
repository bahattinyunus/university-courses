"""Web portal assets, modular scripts, HTML shell, and payload integrity tests for UAOS v5.5."""

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MIN_ARTWORK_BYTES = 50_000

NANO_BANANA_ARTWORKS = (
    "uaos_portal_hero_v6.png",
    "uaos_study_sanctuary.png",
    "uaos_constellation_nebula.png",
    "uaos_research_library.png",
)

JS_MODULE_CONTRACTS = (
    ("hero_canvas.js", "window.UAOSHeroCanvas"),
    ("study_studio.js", "window.UAOSStudyStudio"),
    ("quiz_arena.js", "window.UAOSQuizArena"),
    ("reader_pro.js", "window.UAOSReaderPro"),
    ("comparator.js", "window.UAOSComparator"),
    ("ux_polish.js", "window.UAOSUX"),
)

REQUIRED_PORTAL_IDS = (
    "panel-studio",
    "btn-open-shortcuts",
    "shortcuts-modal",
    "reader-progress-fill",
    "reader-toc-mount",
    "reader-font-dec",
    "reader-font-inc",
    "reader-print-btn",
)

DOC_URL_KEYS = frozenset({"path", "url", "doc_url", "readme_url", "href", "src", "filename"})
TITLE_KEYS = frozenset({"title", "en_title", "short_title", "en_short", "name", "discipline_name", "container_title"})


def _extract_uaos_payload(html_text):
    """Extract and parse the embedded uaos-data JSON block from docs/index.html."""
    match = re.search(
        r'<script\b[^>]*\bid=["\']uaos-data["\'][^>]*\btype=["\']application/json["\'][^>]*>(.*?)</script>',
        html_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if not match:
        match = re.search(
            r'<script\b[^>]*\btype=["\']application/json["\'][^>]*\bid=["\']uaos-data["\'][^>]*>(.*?)</script>',
            html_text,
            flags=re.DOTALL | re.IGNORECASE,
        )
    if not match:
        return None, None
    raw_json = match.group(1)
    return raw_json, json.loads(raw_json)


def _iter_dict_fields(node):
    """Yield (key, value) pairs recursively from nested JSON-compatible structures."""
    if isinstance(node, dict):
        for key, value in node.items():
            yield key, value
            yield from _iter_dict_fields(value)
    elif isinstance(node, list):
        for item in node:
            yield from _iter_dict_fields(item)


class TestWebPortalAssets(unittest.TestCase):
    """Verifies v6 Nano Banana artworks and modular CSS/JS parity between templates and docs."""

    def test_v6_artworks_exist_valid_png_and_size(self):
        """Verify all 4 v6 PNG artworks exist in assets/ and docs/assets/ with valid magic bytes and size."""
        for filename in NANO_BANANA_ARTWORKS:
            for base_dir in (ROOT / "assets", ROOT / "docs" / "assets"):
                art_path = base_dir / filename
                with self.subTest(path=str(art_path.relative_to(ROOT))):
                    self.assertTrue(
                        art_path.is_file(),
                        f"Missing required artwork: {art_path.relative_to(ROOT)}",
                    )
                    data = art_path.read_bytes()
                    self.assertTrue(
                        data.startswith(PNG_MAGIC),
                        f"Artwork {art_path.relative_to(ROOT)} lacks valid PNG magic bytes",
                    )
                    self.assertGreater(
                        len(data),
                        MIN_ARTWORK_BYTES,
                        f"Artwork {art_path.relative_to(ROOT)} is too small ({len(data)} bytes)",
                    )

    def test_premium_css_exists_and_matches_byte_for_byte(self):
        """Verify scripts/web_templates/styles/premium.css and docs/styles/premium.css match byte-for-byte."""
        src_css = ROOT / "scripts" / "web_templates" / "styles" / "premium.css"
        doc_css = ROOT / "docs" / "styles" / "premium.css"

        self.assertTrue(src_css.is_file(), f"Missing template CSS: {src_css.relative_to(ROOT)}")
        self.assertTrue(doc_css.is_file(), f"Missing published CSS: {doc_css.relative_to(ROOT)}")

        src_bytes = src_css.read_bytes()
        doc_bytes = doc_css.read_bytes()
        self.assertGreater(len(src_bytes), 0, "premium.css must not be empty")
        self.assertEqual(
            src_bytes,
            doc_bytes,
            "docs/styles/premium.css is out of sync with scripts/web_templates/styles/premium.css",
        )

    def test_js_modules_exist_match_and_export_globals(self):
        """Verify all 6 JS modules exist in templates and docs, match byte-for-byte, and expose globals."""
        for filename, global_symbol in JS_MODULE_CONTRACTS:
            src_js = ROOT / "scripts" / "web_templates" / "modules" / filename
            doc_js = ROOT / "docs" / "modules" / filename

            with self.subTest(module=filename):
                self.assertTrue(
                    src_js.is_file(),
                    f"Missing template JS module: {src_js.relative_to(ROOT)}",
                )
                self.assertTrue(
                    doc_js.is_file(),
                    f"Missing published JS module: {doc_js.relative_to(ROOT)}",
                )

                src_bytes = src_js.read_bytes()
                doc_bytes = doc_js.read_bytes()
                self.assertGreater(len(src_bytes), 0, f"{filename} must not be empty")
                self.assertEqual(
                    src_bytes,
                    doc_bytes,
                    f"docs/modules/{filename} is out of sync with scripts/web_templates/modules/{filename}",
                )

                source_text = src_bytes.decode("utf-8")
                bare_name = global_symbol.split(".", 1)[1]
                self.assertRegex(
                    source_text,
                    rf"(?:window|global)\.{re.escape(bare_name)}\b",
                    f"{filename} must expose global contract {global_symbol}",
                )


class TestWebPortalShellAndPayload(unittest.TestCase):
    """Verifies docs/index.html shell bindings, script ordering, and embedded JSON payload."""

    @classmethod
    def setUpClass(cls):
        cls.index_path = ROOT / "docs" / "index.html"
        cls.html_text = (
            cls.index_path.read_text(encoding="utf-8") if cls.index_path.is_file() else ""
        )

    def test_portal_html_links_stylesheets_and_module_order(self):
        """Verify docs/index.html links CSS files and loads all 6 modules before ./app.js."""
        self.assertTrue(self.index_path.is_file(), "docs/index.html does not exist")

        self.assertIsNotNone(
            re.search(r'<link\b[^>]*\bhref=["\']\./styles\.css["\']', self.html_text),
            "docs/index.html must link ./styles.css",
        )
        self.assertIsNotNone(
            re.search(r'<link\b[^>]*\bhref=["\']\./styles/premium\.css["\']', self.html_text),
            "docs/index.html must link ./styles/premium.css",
        )

        app_match = re.search(
            r'<script\b[^>]*\bsrc=["\']\./app\.js["\']',
            self.html_text,
        )
        self.assertIsNotNone(app_match, "docs/index.html must include ./app.js")
        app_pos = app_match.start()

        for filename, _ in JS_MODULE_CONTRACTS:
            mod_pattern = rf'<script\b[^>]*\bsrc=["\']\./modules/{re.escape(filename)}["\']'
            mod_match = re.search(mod_pattern, self.html_text)
            with self.subTest(module=filename):
                self.assertIsNotNone(
                    mod_match,
                    f"docs/index.html must load ./modules/{filename}",
                )
                self.assertLess(
                    mod_match.start(),
                    app_pos,
                    f"./modules/{filename} must be loaded before ./app.js",
                )

    def test_portal_html_contains_required_interactive_ids(self):
        """Verify docs/index.html includes all required Studio, Shortcuts, and Reader Pro IDs."""
        self.assertTrue(self.index_path.is_file(), "docs/index.html does not exist")

        for elem_id in REQUIRED_PORTAL_IDS:
            with self.subTest(id=elem_id):
                self.assertIsNotNone(
                    re.search(rf'\bid=["\']{re.escape(elem_id)}["\']', self.html_text),
                    f"docs/index.html is missing required element #{elem_id}",
                )

    def test_embedded_uaos_data_counts_and_sanitization(self):
        """Parse #uaos-data JSON and verify curriculum counts, lowercase doc URLs, and safe titles."""
        self.assertTrue(self.index_path.is_file(), "docs/index.html does not exist")

        raw_json, payload = _extract_uaos_payload(self.html_text)
        self.assertIsNotNone(payload, 'docs/index.html is missing <script id="uaos-data" type="application/json">')

        self.assertNotIn("<script", raw_json.lower(), "Unescaped <script tag found inside #uaos-data")
        self.assertNotIn("</script", raw_json.lower(), "Unescaped </script tag found inside #uaos-data")

        self.assertEqual(len(payload.get("containers", [])), 21, "Expected 21 containers in #uaos-data")
        self.assertEqual(len(payload.get("disciplines", [])), 374, "Expected 374 disciplines in #uaos-data")
        self.assertGreaterEqual(
            len(payload.get("course_modules", [])),
            156,
            "Expected at least 156 course_modules in #uaos-data",
        )
        self.assertGreaterEqual(
            len(payload.get("monographs", [])),
            50,
            "Expected at least 50 monographs in #uaos-data",
        )

        bad_readme_urls = []
        unsafe_titles = []
        for key, value in _iter_dict_fields(payload):
            if not isinstance(value, str):
                continue
            if key in DOC_URL_KEYS or value.endswith("README.md"):
                if "README.md" in value:
                    bad_readme_urls.append((key, value))
            if key in TITLE_KEYS:
                lowered = value.lower()
                if "<script" in lowered or "</script" in lowered or "javascript:" in lowered:
                    unsafe_titles.append((key, value))

        self.assertEqual(
            bad_readme_urls,
            [],
            f"Uppercase README.md found in internal doc URLs: {bad_readme_urls[:5]}",
        )
        self.assertEqual(
            unsafe_titles,
            [],
            f"Potential unescaped script injection found in titles: {unsafe_titles[:5]}",
        )


class TestPortalJavaScriptSyntax(unittest.TestCase):
    """Runs node --check on published portal JavaScript files when Node.js is available."""

    def test_node_syntax_check_all_portal_scripts(self):
        """Check JS syntax of docs/app.js and all 6 docs/modules/*.js via node --check."""
        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("node binary is not installed on PATH")

        js_targets = [ROOT / "docs" / "app.js"] + [
            ROOT / "docs" / "modules" / filename for filename, _ in JS_MODULE_CONTRACTS
        ]
        for js_path in js_targets:
            with self.subTest(script=str(js_path.relative_to(ROOT))):
                self.assertTrue(
                    js_path.is_file(),
                    f"Missing JS file for syntax check: {js_path.relative_to(ROOT)}",
                )
                result = subprocess.run(
                    [node_bin, "--check", str(js_path)],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(
                    result.returncode,
                    0,
                    f"node --check failed for {js_path.relative_to(ROOT)}:\n{result.stderr or result.stdout}",
                )


if __name__ == "__main__":
    unittest.main()
