#!/usr/bin/env python3
"""
University Courses (UAOS) - SUMMARY.md Generator
Generates the deterministic master curriculum and research monograph index.
"""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import (
    CANONICAL_CONTAINERS,
    CONTAINER_META,
    ROOT_DIR,
    discover_all_monographs,
    format_dept_name,
)


def _escape_md_cell(text: str) -> str:
    return text.replace('|', '\\|').replace('\n', ' ').strip()


def generate_summary() -> None:
    """Generate SUMMARY.md deterministically across all canonical containers and monographs."""
    total_count = 0
    total_tiers = 0
    total_course_modules = 0

    monographs = discover_all_monographs(ROOT_DIR)
    monographs_by_container: dict[str, int] = {}
    for m in monographs:
        monographs_by_container[m['container']] = monographs_by_container.get(m['container'], 0) + 1

    summary_md = "# 🗂️ Evrensel Akademik Müfredat ve Bilgi İndeksi\n\n"
    summary_md += "> *“Öğrenmek akıntıya karşı kürek çekmek gibidir; durursanız gerilersiniz.”* — **Çin Atasözü**\n\n"
    summary_md += (
        "Bu dosya otomatik olarak oluşturulmuştur. Tüm sektörler uluslararası akademik "
        "standartlara ve küresel profesyonel gerekliliklere göre gruplandırılmıştır.\n\n"
    )

    body_content = ""
    for folder in CANONICAL_CONTAINERS:
        meta = CONTAINER_META[folder]
        title = meta['title']
        quote = meta['quotes'][0]
        container_path = os.path.join(ROOT_DIR, folder)
        if not os.path.isdir(container_path):
            continue

        depts = sorted(
            d for d in os.listdir(container_path)
            if os.path.isdir(os.path.join(container_path, d)) and not d.startswith('.')
        )
        if not depts:
            continue

        c_monographs = monographs_by_container.get(folder, 0)
        c_modules = 0
        dept_rows = []

        for d in depts:
            dept_name = format_dept_name(d)
            link = f"[{d}]({folder}/{d}/)"
            dept_path = os.path.join(container_path, d)
            tiers = [
                t for t in os.listdir(dept_path)
                if os.path.isdir(os.path.join(dept_path, t))
                and t.startswith(('00_', '01_', '02_', '03_', '04_', '05_', '06_'))
            ]
            for t in tiers:
                tp = os.path.join(dept_path, t)
                for fname in os.listdir(tp):
                    if (
                        fname.endswith('.md')
                        and fname.lower() != 'readme.md'
                        and not fname.startswith('arastirma_')
                        and os.path.isfile(os.path.join(tp, fname))
                    ):
                        c_modules += 1
            tier_badge = f"`00-06 ({len(tiers)} Kademe)`"
            dept_rows.append(f"| **{dept_name}** | {link} | {tier_badge} |\n")
            total_count += 1
            total_tiers += len(tiers)

        total_course_modules += c_modules
        container_section = f"## {title} ({len(depts)} Alan · {c_monographs} Monograf · {c_modules} Ders Modülü)\n\n"
        container_section += f"> {quote}\n\n"
        container_section += "| Bölüm / Alan | Konum | Standart Kademeler |\n"
        container_section += "| :--- | :--- | :---: |\n"
        container_section += "".join(dept_rows)
        container_section += "\n"
        body_content += container_section

    summary_md += (
        f"**Toplam Kapsam:** {total_count} Akademik ve Profesyonel Alan "
        f"({total_tiers} Standartlaştırılmış Kademe / 7-Kademeli Elit Yapı) "
        f"· {total_course_modules} Ders Modülü · {len(monographs)} Araştırma Monografı\n\n"
    )
    summary_md += body_content

    summary_md += f"## 🔬 İleri Araştırma Monografları İndeksi ({len(monographs)} Eser)\n\n"
    summary_md += "| No | Araştırma Monografı | Disiplin | Konteyner | Odak Alanı |\n"
    summary_md += "| :---: | :--- | :--- | :--- | :--- |\n"
    for idx, m in enumerate(monographs, 1):
        m_title = _escape_md_cell(m['title'])
        m_dept = _escape_md_cell(m['dept_name'])
        m_cont = _escape_md_cell(m['container_short'])
        m_focus = _escape_md_cell(m['focus'])
        summary_md += f"| **{idx:02d}** | [{m_title}]({m['rel_path']}) | {m_dept} | {m_cont} | {m_focus} |\n"
    summary_md += "\n"

    with open(os.path.join(ROOT_DIR, 'SUMMARY.md'), 'w', encoding='utf-8') as f:
        f.write(summary_md)
    print(
        f"SUMMARY.md updated successfully with {total_count} areas, "
        f"{total_tiers} tiers, {total_course_modules} course modules, and {len(monographs)} monographs."
    )


if __name__ == "__main__":
    generate_summary()
