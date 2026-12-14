#!/usr/bin/env python3
"""
University Courses (UC) - Container Hub README Generator
21 kanonik fakülte konteyneri için standart README.md merkez sayfaları üretir.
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
    CONTAINER_META,
    format_dept_name,
    extract_monograph_metadata,
)

STANDARD_TIER_PREFIXES = ('00_', '01_', '02_', '03_', '04_', '05_', '06_')


def _escape_table_cell(value: str) -> str:
    """Escape pipes and collapse newlines so Markdown tables stay well-formed."""
    return ' '.join(str(value).splitlines()).replace('|', '\\|').strip()


def _extract_doc_title(filepath: str, fallback: str) -> str:
    """Extract the first H1 '# ' heading from a markdown file, stripping leading '#' and emojis."""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as fh:
            for line in fh:
                stripped = line.strip()
                if stripped.startswith('# '):
                    raw = stripped[2:].lstrip('#').strip()
                    cleaned = re.sub(
                        r'^[\U00010000-\U0010ffff\u2600-\u27bf\ufe0f\u200d\s]+',
                        '',
                        raw,
                    ).strip()
                    if cleaned:
                        return cleaned
                    break
    except OSError:
        pass
    return fallback


def _discover_container_data(container: str) -> dict:
    """Collect sorted departments, tier counts, course modules, and research monographs for a container."""
    c_path = os.path.join(ROOT_DIR, container)
    depts = sorted(
        d for d in os.listdir(c_path)
        if os.path.isdir(os.path.join(c_path, d)) and not d.startswith('.')
    )

    tier_count = 0
    monographs = []
    course_modules = []

    for dept_slug in depts:
        d_path = os.path.join(c_path, dept_slug)
        tiers = sorted(
            t for t in os.listdir(d_path)
            if os.path.isdir(os.path.join(d_path, t)) and t.startswith(STANDARD_TIER_PREFIXES)
        )
        tier_count += len(tiers)

        for tier_dir in tiers:
            t_path = os.path.join(d_path, tier_dir)
            tier_code = tier_dir[:2]
            for fname in sorted(os.listdir(t_path)):
                if not fname.endswith('.md') or fname.lower() == 'readme.md':
                    continue
                full_path = os.path.join(t_path, fname)
                if not os.path.isfile(full_path):
                    continue

                if not fname.startswith('arastirma_'):
                    fallback = fname.removesuffix('.md').replace('_', ' ').title()
                    course_modules.append({
                        'dept_slug': dept_slug,
                        'dept_name': format_dept_name(dept_slug),
                        'tier_code': tier_code,
                        'tier_dir': tier_dir,
                        'filename': fname,
                        'title': _extract_doc_title(full_path, fallback),
                    })
                    continue

                fallback_title = (
                    fname.removeprefix('arastirma_')
                    .removesuffix('.md')
                    .replace('_', ' ')
                    .title()
                )
                meta = extract_monograph_metadata(full_path)
                if isinstance(meta, dict):
                    title = meta.get('title') or fallback_title
                    focus = (
                        meta.get('focus')
                        or meta.get('subtitle')
                        or meta.get('summary')
                        or ''
                    )
                    if not focus and meta.get('keywords'):
                        kws = meta['keywords']
                        focus = ', '.join(kws[:4]) if isinstance(kws, (list, tuple)) else str(kws)
                else:
                    title = str(meta) if meta else fallback_title
                    focus = ''

                monographs.append({
                    'dept_slug': dept_slug,
                    'dept_name': format_dept_name(dept_slug),
                    'tier_dir': tier_dir,
                    'filename': fname,
                    'title': title,
                    'focus': focus or 'İleri Araştırma Monografı',
                })

    monographs.sort(key=lambda m: (m['dept_slug'], m['filename']))
    course_modules.sort(key=lambda cm: (cm['dept_slug'], cm['tier_code'], cm['filename']))

    return {
        'depts': depts,
        'dept_count': len(depts),
        'tier_count': tier_count,
        'monographs': monographs,
        'course_modules': course_modules,
    }


def _render_container_readme(container: str, meta: dict, data: dict) -> str:
    """Render deterministic Markdown content for a single container hub README.md."""
    title = meta['title']
    summary = meta.get('summary', '')
    quotes = meta.get('quotes', [])
    primary_quote = quotes[0] if quotes else ''

    depts = data['depts']
    dept_count = data['dept_count']
    tier_count = data['tier_count']
    monographs = data['monographs']
    monograph_count = len(monographs)
    course_modules = data.get('course_modules', [])
    module_count = len(course_modules)

    lines = [
        "[← Ana Sayfa](../readme.md) · [🗂️ Müfredat İndeksi](../SUMMARY.md) · [🌌 Etkileşimli Bilgi Grafiği](../docs/index.html)",
        "",
        f"# {title}",
        "",
        summary,
        "",
    ]

    if primary_quote:
        lines.extend([
            f"> *{primary_quote}*",
            "",
        ])

    lines.extend([
        "| 🏛️ Fakülte Konteyneri | 📚 Disiplin Sayısı | ⚙️ Standart Kademe | 📘 Ders Modülü | 🔬 Master Araştırma Monografı |",
        "| :--- | :---: | :---: | :---: | :---: |",
        f"| `{container}` | **{dept_count}** | **{tier_count}** | **{module_count}** | **{monograph_count}** |",
        "",
        "---",
        "",
        f"## 🔬 Öne Çıkan Araştırma Monografları ({monograph_count} Eser)",
        "",
    ])

    if monographs:
        lines.extend([
            "| No | Araştırma Monografı | Disiplin | Odak Alanı |",
            "| :---: | :--- | :--- | :--- |",
        ])
        for idx, m in enumerate(monographs, 1):
            m_title = _escape_table_cell(m['title'])
            m_dept = _escape_table_cell(m['dept_name'])
            m_focus = _escape_table_cell(m['focus'])
            rel_link = f"./{m['dept_slug']}/{m['tier_dir']}/{m['filename']}"
            dept_link = f"./{m['dept_slug']}/"
            lines.append(
                f"| **{idx:02d}** | [{m_title}]({rel_link}) | [{m_dept}]({dept_link}) | {m_focus} |"
            )
        lines.append("")
    else:
        lines.extend([
            "> [!NOTE]",
            "> Bu fakülte konteynerinde henüz `arastirma_*.md` formatında master araştırma monografı bulunmamaktadır. Yeni bir monograf eklendikten sonra `python scripts/manage_repo.py --build-all` komutuyla bu tablo otomatik güncellenir.",
            "",
        ])

    if course_modules:
        lines.extend([
            "---",
            "",
            f"## 📘 Öne Çıkan Ders ve Uygulama Modülleri ({module_count} Modül)",
            "",
            "| Kademe | Ders Modülü | Disiplin |",
            "| :---: | :--- | :--- |",
        ])
        for cm in course_modules:
            cm_title = _escape_table_cell(cm['title'])
            cm_dept = _escape_table_cell(cm['dept_name'])
            rel_link = f"./{cm['dept_slug']}/{cm['tier_dir']}/{cm['filename']}"
            dept_link = f"./{cm['dept_slug']}/"
            lines.append(
                f"| **`{cm['tier_code']}`** | [{cm_title}]({rel_link}) | [{cm_dept}]({dept_link}) |"
            )
        lines.append("")

    lines.extend([
        "---",
        "",
        f"## 📚 Disiplinler ({dept_count} Alan)",
        "",
        "|   |   |   |",
        "| :--- | :--- | :--- |",
    ])

    cols = 3
    for i in range(0, dept_count, cols):
        row_cells = [
            f"[{_escape_table_cell(format_dept_name(d))}](./{d}/)"
            for d in depts[i:i + cols]
        ]
        while len(row_cells) < cols:
            row_cells.append(" ")
        lines.append(f"| {' | '.join(row_cells)} |")

    lines.extend([
        "",
        "---",
        "",
        "[← Ana Sayfaya Dön (`readme.md`)](../readme.md) · [🗂️ Müfredat İndeksi](../SUMMARY.md)",
        "",
    ])

    return "\n".join(lines)


def generate_container_hubs() -> int:
    """Generate README.md hub pages for all canonical containers."""
    written = 0
    total_depts = 0
    total_monographs = 0
    total_modules = 0

    for container in CANONICAL_CONTAINERS:
        c_path = os.path.join(ROOT_DIR, container)
        if not os.path.isdir(c_path):
            print(f"[WARN] Canonical container directory missing: {container}")
            continue

        meta = CONTAINER_META.get(container)
        if not meta:
            print(f"[WARN] Metadata missing in CONTAINER_META for: {container}")
            continue

        data = _discover_container_data(container)
        content = _render_container_readme(container, meta, data)
        out_path = os.path.join(c_path, 'README.md')

        with open(out_path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(content)

        written += 1
        total_depts += data['dept_count']
        total_monographs += len(data['monographs'])
        total_modules += len(data.get('course_modules', []))

    print(
        f"Container hubs generated: {written}/{len(CANONICAL_CONTAINERS)} containers, "
        f"{total_depts} departments, {total_modules} course modules, {total_monographs} monographs."
    )
    return written


if __name__ == "__main__":
    generate_container_hubs()
