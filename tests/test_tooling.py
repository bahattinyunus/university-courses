"""Unit tests for UAOS v5.0 metadata, normalization, formatting, and search tooling."""

import os
import sys
import unittest

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT_DIR, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import discover_all_monographs, format_dept_name, normalize_text
from search_curriculum import search_curriculum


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


if __name__ == "__main__":
    unittest.main()
