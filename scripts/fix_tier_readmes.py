#!/usr/bin/env python3
"""
University Courses (UAOS v5.0) - Tier README Generator & Fixer
21 kanonik fakülte konteynerindeki 374 bölümün 00–06 kademe README.md dosyalarını
deterministik biçimde günceller, ölü DERS_SABLONU.md referanslarını kaldırır
ve mevcut araştırma monografları ile ders dosyalarını otomatik listeler.
"""
import os
import re
import sys

# Safe UTF-8 encoding for Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import (
    CANONICAL_CONTAINERS,
    ROOT_DIR,
    TIER_NAMES,
    extract_monograph_metadata,
    format_dept_name,
)

STANDARD_TIER_PREFIXES = tuple(f"0{i}_" for i in range(7))

TIER_DESCRIPTIONS: dict[str, str] = {
    "00": "Hazırlık sınıfı müfredatı, yabancı dil yeterlilik çalışmaları ve akademik oryantasyon.",
    "01": "Bölüme giriş niteliğindeki temel ders notları, genel kavramlar ve başlangıç kaynakları.",
    "02": "Bölümün özgül ve zorunlu alan derslerine ait notlar, ödevler ve kaynaklar.",
    "03": "Seçmeli dersler, derinlemesine uygulama projeleri ve uzmanlaşma çalışmaları.",
    "04": "Bitirme projeleri, staj raporları, seminer çalışmaları ve akademik araştırma notları.",
    "05": "Yüksek lisans ve doktora çalışmaları, akademik yayın notları ve tez hazırlık dokümanları.",
    "06": "Mesleki yeterlilik sınavları, uluslararası sertifikalar ve endüstri standartları dokümantasyonu.",
}

TEMPLATE_REL_LINK = "[templates/COURSE_TEMPLATE.md](../../../templates/COURSE_TEMPLATE.md)"


def _extract_doc_title(filepath: str, fallback: str) -> str:
    """Extract the first H1 '# ' heading from a markdown file, stripping leading '#' and emojis."""
    if not filepath.lower().endswith(".md"):
        return fallback
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                stripped = line.strip()
                if stripped.startswith("# "):
                    raw = stripped[2:].lstrip("#").strip()
                    cleaned = re.sub(
                        r"^[\U00010000-\U0010ffff\u2600-\u27bf\ufe0f\u200d\s]+",
                        "",
                        raw,
                    ).strip()
                    if cleaned:
                        return cleaned
                    break
    except OSError:
        pass
    return fallback


def _discover_tier_files(tier_path: str) -> tuple[list[dict], list[dict]]:
    """Return sorted monograph metadata dicts and other non-README .md/.pdf item dicts."""
    monographs: list[dict] = []
    other_files: list[dict] = []

    for fname in sorted(os.listdir(tier_path)):
        full_path = os.path.join(tier_path, fname)
        if not os.path.isfile(full_path):
            continue
        if fname == "README.md":
            continue
        if fname.startswith("arastirma_") and fname.endswith(".md"):
            meta = extract_monograph_metadata(full_path)
            monographs.append({
                "filename": fname,
                "title": meta.get("title") or fname,
                "focus": meta.get("focus") or "",
            })
        elif fname.lower().endswith((".md", ".pdf")):
            title = _extract_doc_title(full_path, fname)
            other_files.append({
                "filename": fname,
                "title": title,
            })

    other_files.sort(key=lambda item: item["filename"])
    return monographs, other_files


def _render_tier_readme(
    dept_slug: str,
    tier_code: str,
    monographs: list[dict],
    other_files: list[dict],
) -> str:
    """Render deterministic Markdown content for a single 00–06 tier README.md."""
    dept_name = format_dept_name(dept_slug)
    tier_label = TIER_NAMES[tier_code]
    description = TIER_DESCRIPTIONS[tier_code]

    lines: list[str] = [
        "[← Bölüm Ana Sayfası](../README.md) · [🏛️ Fakülte](../../README.md) · [🌌 UAOS Ana Sayfa](../../../readme.md)",
        "",
        f"# 📂 {tier_code} — {tier_label} · {dept_name}",
        "",
        "## 📖 Açıklama",
        description,
    ]

    if monographs:
        lines.extend([
            "",
            "## 🔬 Bu Kademedeki Araştırma Monografları",
            "",
        ])
        for monog in monographs:
            title = monog["title"]
            filename = monog["filename"]
            focus = monog["focus"]
            if focus:
                lines.append(f"- [**{title}**](./{filename}) — *{focus}*")
            else:
                lines.append(f"- [**{title}**](./{filename})")

    if other_files:
        lines.extend([
            "",
            "## 📄 Mevcut Ders ve Kaynak Dosyaları",
            "",
        ])
        for item in other_files:
            lines.append(f"- [**{item['title']}**](./{item['filename']})")

    lines.extend([
        "",
        "---",
        "",
        "## 📝 Bu Klasöre Nasıl Katkı Yapılır?",
        "",
        f"1. Kök dizindeki {TEMPLATE_REL_LINK} şablonunu bu klasöre kopyalayın.",
        "2. Dosyayı `DERS_ADI.md` (veya ilgili seminer/proje/sertifika adı) olarak yeniden adlandırın.",
        "3. İçeriği ders notları, kavramsal/matematiksel modeller, ödevler ve kaynaklarla doldurun.",
        "4. Pull Request açın veya değişikliklerinizi doğrudan gönderin.",
        "",
        "> [!NOTE]",
        f"> Bu klasör **{dept_name}** bölümünün **{tier_code} — {tier_label}** kademesine aittir.",
        "",
    ])

    return "\n".join(lines)


def fix_tier_readmes(root_dir: str = ROOT_DIR) -> dict:
    """Regenerate all 00–06 tier README.md files across CANONICAL_CONTAINERS."""
    stats = {
        "scanned": 0,
        "updated": 0,
        "unchanged": 0,
        "monograph_links": 0,
        "other_file_links": 0,
    }

    for container in CANONICAL_CONTAINERS:
        c_path = os.path.join(root_dir, container)
        if not os.path.isdir(c_path):
            continue

        depts = sorted(
            d for d in os.listdir(c_path)
            if os.path.isdir(os.path.join(c_path, d)) and not d.startswith(".")
        )
        for dept_slug in depts:
            d_path = os.path.join(c_path, dept_slug)
            tier_dirs = sorted(
                t for t in os.listdir(d_path)
                if os.path.isdir(os.path.join(d_path, t)) and t.startswith(STANDARD_TIER_PREFIXES)
            )
            for tier_dir in tier_dirs:
                tier_code = tier_dir[:2]
                if tier_code not in TIER_NAMES:
                    continue

                tier_path = os.path.join(d_path, tier_dir)
                readme_path = os.path.join(tier_path, "README.md")

                monographs, other_files = _discover_tier_files(tier_path)
                rendered = _render_tier_readme(dept_slug, tier_code, monographs, other_files)

                stats["scanned"] += 1
                stats["monograph_links"] += len(monographs)
                stats["other_file_links"] += len(other_files)

                existing = None
                if os.path.isfile(readme_path):
                    with open(readme_path, "r", encoding="utf-8", errors="replace") as fh:
                        existing = fh.read()

                if existing != rendered:
                    with open(readme_path, "w", encoding="utf-8", newline="\n") as fh:
                        fh.write(rendered)
                    stats["updated"] += 1
                else:
                    stats["unchanged"] += 1

    print(
        f"Tier READMEs processed: scanned={stats['scanned']}, "
        f"updated={stats['updated']}, unchanged={stats['unchanged']}, "
        f"monograph_links={stats['monograph_links']}, "
        f"other_file_links={stats['other_file_links']}."
    )
    return stats


if __name__ == "__main__":
    fix_tier_readmes()
