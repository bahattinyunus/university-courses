"""Unit tests for UAOS v5.5 metadata, normalization, formatting, and search tooling."""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT_DIR, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import CANONICAL_CONTAINERS, discover_all_monographs, format_dept_name, normalize_text
from search_curriculum import (
    get_all_course_modules,
    get_flagship_disciplines,
    search_curriculum,
    search_modules,
)


class TestTooling(unittest.TestCase):
    """Tests text normalization, department formatting, monograph extraction, and search."""

    def test_normalize_text(self):
        """Verify Turkish diacritics fold deterministically to ASCII lowercase."""
        cases = {
            "İstanbul": "istanbul",
            "Şehir": "sehir",
            "Öğretmenliği": "ogretmenligi",
            "Üretimi": "uretimi",
            "Çalışma": "calisma",
            "ğ": "g",
            "İstanbul Şehir Öğretmenliği Üretimi Çalışma ğ": (
                "istanbul sehir ogretmenligi uretimi calisma g"
            ),
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(normalize_text(raw), expected)

    def test_format_dept_name(self):
        """Verify Turkish diacritics and domain acronyms are properly formatted."""
        bilgisayar = format_dept_name("bilgisayar_muhendisligi")
        self.assertIn("Mühendisliği", bilgisayar)
        self.assertNotIn("Muhendisligi", bilgisayar)

        yapay_zeka = format_dept_name("yapay_zeka_ve_veri_muhendisligi")
        self.assertIn("Yapay Zeka", yapay_zeka)
        self.assertIn("Mühendisliği", yapay_zeka)
        self.assertNotIn("Muhendisligi", yapay_zeka)

        cin = format_dept_name("cin_dili_ve_edebiyati")
        self.assertIn("Çin", cin)
        self.assertIn("Edebiyatı", cin)
        self.assertNotIn("Edebiyati", cin)

        aws = format_dept_name("aws_certified_architect")
        self.assertIn("AWS", aws)
        self.assertNotIn("Aws", aws)

        print_ai = format_dept_name("3d_print_ai")
        self.assertIn("3D", print_ai)
        self.assertIn("AI", print_ai)
        self.assertNotIn("3d", print_ai)
        self.assertNotIn("Ai", print_ai)

        osint = format_dept_name("osint_ileri_seviye")
        self.assertIn("OSINT", osint)
        self.assertIn("İleri", osint)
        self.assertNotIn("Osint", osint)

        zaman = format_dept_name("zaman_yonetimi_ve_u_u")
        self.assertIn("Yönetimi", zaman)
        self.assertNotIn("Yonetimi", zaman)
        self.assertNotIn("_", zaman)

        contex = format_dept_name("contex_engineering")
        self.assertTrue(contex.startswith("Contex"))
        self.assertIn("Engineering", contex)
        self.assertNotIn("_", contex)

    def test_extract_monograph_metadata(self):
        """Verify every discovered monograph has non-empty title, focus, and >= 2500 bytes."""
        monographs = discover_all_monographs()
        self.assertGreaterEqual(len(monographs), 50)

        for entry in monographs:
            path = entry.get("path", "<unknown>")
            with self.subTest(path=path):
                title = entry.get("title", "")
                focus = entry.get("focus", "")
                size_bytes = entry.get("bytes", 0)

                self.assertIsInstance(title, str)
                self.assertTrue(title.strip(), f"Empty title for monograph: {path}")

                self.assertIsInstance(focus, str)
                self.assertTrue(focus.strip(), f"Empty focus for monograph: {path}")

                self.assertIsInstance(size_bytes, int)
                self.assertGreaterEqual(
                    size_bytes,
                    2500,
                    f"Monograph smaller than 2500 bytes ({size_bytes}): {path}",
                )

    def test_search_curriculum(self):
        """Verify search_curriculum returns relevant results and honors container_filter."""
        queries = {
            "kuantum": "kuantum",
            "yapay zeka": "yapay",
            "felsefe": "felsefe",
            "gastronomi": "gastronomi",
        }
        for query, expected_token in queries.items():
            with self.subTest(query=query):
                results = search_curriculum(query)
                self.assertIsInstance(results, list)
                self.assertGreater(
                    len(results),
                    0,
                    f"Expected non-empty search results for '{query}'",
                )
                combined_haystack = " ".join(
                    normalize_text(
                        " ".join(
                            [
                                item.get("name", ""),
                                item.get("slug", ""),
                                item.get("container_title", ""),
                                " ".join(item.get("tokens", [])),
                            ]
                        )
                    )
                    for item in results
                )
                self.assertIn(
                    expected_token,
                    combined_haystack,
                    f"Results for '{query}' did not contain '{expected_token}'",
                )

        filtered = search_curriculum("yapay zeka", container_filter="meta_muhendislik")
        self.assertGreater(
            len(filtered),
            0,
            "Expected non-empty results for 'yapay zeka' in 'meta_muhendislik'",
        )
        for item in filtered:
            self.assertEqual(
                item.get("container"),
                "meta_muhendislik",
                f"container_filter leaked item from {item.get('container')}",
            )

    def test_course_module_discovery_and_search(self):
        """Verify get_all_course_modules, search_modules, and get_flagship_disciplines."""
        modules = get_all_course_modules()
        self.assertGreaterEqual(
            len(modules),
            156,
            f"Expected >= 156 course modules, found {len(modules)}",
        )

        with redirect_stdout(io.StringIO()):
            leed_hits = search_modules("LEED")
        self.assertGreater(len(leed_hits), 0, "Expected search_modules('LEED') to return matches.")
        self.assertTrue(
            any("mimarlik" in m.get("slug", "") for m in leed_hits),
            "Expected 'mimarlik' in search_modules('LEED') results.",
        )

        with redirect_stdout(io.StringIO()):
            uefa_hits = search_modules("UEFA", tier_filter="06")
        self.assertGreater(len(uefa_hits), 0, "Expected search_modules('UEFA', tier_filter='06') to return matches.")
        for m in uefa_hits:
            self.assertEqual(m.get("tier"), "06")

        flagships = get_flagship_disciplines()
        self.assertGreaterEqual(len(flagships), 26, f"Expected >= 26 flagship disciplines, found {len(flagships)}")
        covered = {f.get("container") for f in flagships}
        self.assertEqual(
            sorted(set(CANONICAL_CONTAINERS) - covered),
            [],
            "Every one of the 21 canonical containers must be covered by get_flagship_disciplines().",
        )

    def test_index_enrichment_fields(self):
        """Verify assets/curriculum_index.json contains course_module_count and is_full_tier."""
        index_path = os.path.join(ROOT_DIR, "assets", "curriculum_index.json")
        self.assertTrue(os.path.isfile(index_path), "assets/curriculum_index.json missing.")
        with open(index_path, "r", encoding="utf-8") as fh:
            data = json.load(fh)

        self.assertEqual(len(data), 374)
        full_count = 0
        for item in data:
            self.assertIn("course_module_count", item)
            self.assertIn("is_full_tier", item)
            if item["is_full_tier"]:
                full_count += 1
        self.assertGreaterEqual(full_count, 26, f"Expected >= 26 full_tier entries in index, found {full_count}")


if __name__ == "__main__":
    unittest.main()
