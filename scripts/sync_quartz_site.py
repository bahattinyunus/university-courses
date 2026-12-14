#!/usr/bin/env python3
"""
ULUĞ (UAOS v5.5) -> Official Quartz 4 Knowledge Vault Sync Engine.

Generates a deterministic, interconnected hierarchical Markdown vault under
`site/content/` structured across:
  - `00-Baslangic/` (Architecture, 374 Directory, 16 Mental Models, Glossary, Guides)
  - `01-Fen-Muhendislik-ve-Teknoloji/` .. `05-Mesleki-Egitim-Polimatik-ve-Kariyer/`
      -> `<faculty-slug>/<dept-slug>.md`
      -> `<faculty-slug>/moduller/<module-slug>.md`
      -> `<faculty-slug>/monograflar/<monograph-slug>.md`
  - `06-Polimatik-Rotalar/` (6 illustrated interdisciplinary tracks)
  - `07-Kod-Laboratuvarlari/` (5 interactive Python/Bash/SQL code labs)
  - `08-Ek-Alan-Rehberleri/` (12 extra architecture, economics, law & biology guides)
  - `assets/` (12 Nano Banana PNG artworks)
"""

import json
import os
import posixpath
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from sync_starlight_site import (
    ACADEMIC_PILLARS,
    CODE_LAB_SPECS,
    EXTRA_CURRICULUM_DOCS,
    EXTRA_GUIDES,
    MENTAL_MODELS,
    PANTHEON_QUOTES,
    PILLAR_BY_CONTAINER,
    POLYMATH_TRACKS,
    RAW_BASE_URL,
    ROOT_DIR,
    SRC_ARTWORKS,
    TIER_NAMES,
    TIER_STUDY_GUIDE,
    TRACK_BANNER_BY_ID,
    _clean_heading,
    _fence_code,
    _prune_stale_files,
    _read_source_md,
    _resolve_repo_rel,
    _sync_asset_group,
    _write_text_if_changed,
    allocate_slug,
    build_explorer_payload,
    load_curriculum_data,
    yaml_str,
)

QUARTZ_SITE_DIR = os.path.join(ROOT_DIR, "site")
QUARTZ_CONTENT_DIR = os.path.join(QUARTZ_SITE_DIR, "content")
QUARTZ_ASSETS_DIR = os.path.join(QUARTZ_CONTENT_DIR, "assets")
QUARTZ_DATA_FILE = os.path.join(QUARTZ_SITE_DIR, "quartz", "data", "ulugData.ts")

_TR_FOLD_MAP = str.maketrans({
    "ç": "c",
    "Ç": "c",
    "ğ": "g",
    "Ğ": "g",
    "ı": "i",
    "İ": "i",
    "I": "i",
    "ö": "o",
    "Ö": "o",
    "ş": "s",
    "Ş": "s",
    "ü": "u",
    "Ü": "u",
})


def _tr_fold(text: str) -> str:
    """Fold Turkish characters into ASCII lowercase for deterministic client filtering."""
    return (text or "").translate(_TR_FOLD_MAP).lower().strip()


def _md_to_slug(md_path: str) -> str:
    """Convert a generated file path under site/content/ into a Quartz SimpleSlug."""
    clean = md_path.replace("\\", "/").strip("/")
    if clean == "index.md":
        return "index"
    if clean.endswith(".md"):
        return clean[:-3]
    return clean

PILLAR_DIR_MAP = {
    "fen-muhendislik": "01-Fen-Muhendislik-ve-Teknoloji",
    "yasam-saglik-doga": "02-Saglik-Yasam-ve-Doga-Bilimleri",
    "sosyal-hukuk-egitim": "03-Sosyal-Bilimler-Hukuk-ve-Egitim",
    "sanat-medeniyet-dil": "04-Mimarlik-Sanat-Dil-ve-Medeniyet",
    "mesleki-polimatik-kariyer": "05-Mesleki-Egitim-Polimatik-ve-Kariyer",
}

KNOWN_HTML_TAGS = {
    "a", "b", "i", "u", "s", "p", "br", "hr", "em", "strong", "code", "pre",
    "ul", "ol", "li", "table", "tr", "td", "th", "thead", "tbody", "tfoot",
    "blockquote", "details", "summary", "div", "span", "h1", "h2", "h3",
    "h4", "h5", "h6", "img", "sub", "sup", "kbd", "mark", "del", "ins",
}


def q_frontmatter(title: str, description: str, tags: list = None, extra: dict = None) -> str:
    """Serialize deterministic Quartz YAML frontmatter."""
    lines = ["---", f"title: {yaml_str(title)}", f"description: {yaml_str(description)}"]
    if tags:
        lines.append("tags:")
        for tg in tags:
            lines.append(f"  - {yaml_str(tg)}")
    if extra:
        for k, v in extra.items():
            lines.append(f"{k}: {yaml_str(str(v))}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def q_rel(from_file: str, to_file: str) -> str:
    """Compute a clean relative Quartz markdown path preserving #fragments."""
    if "#" in to_file:
        base_to, frag = to_file.split("#", 1)
        anchor = "#" + frag
    else:
        base_to = to_file
        anchor = ""
    from_dir = posixpath.dirname(from_file) or "."
    rel = posixpath.relpath(base_to, start=from_dir)
    return rel + anchor


def q_img(from_file: str, asset_filename: str) -> str:
    """Compute relative path from any content file to `content/assets/<file>`."""
    return q_rel(from_file, f"assets/{asset_filename}")


def sanitize_quartz_markdown(
    raw_md: str,
    source_rel_path: str,
    current_file: str,
    file_by_repo_rel: dict,
) -> str:
    """Normalize source markdown into clean Quartz 4 markdown with relative graph links."""
    text = raw_md.replace("\r\n", "\n")

    if text.startswith("---\n"):
        end_idx = text.find("\n---\n", 4)
        if end_idx != -1:
            text = text[end_idx + 5 :]

    lines = text.split("\n")
    out_lines = []
    skipped_first_h1 = False
    in_fence = False
    fence_marker = ""

    for line in lines:
        stripped = line.strip()

        fence_match = re.match(r"^(```+|~~~+)", stripped)
        if fence_match:
            marker = fence_match.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif stripped.startswith(fence_marker * 3):
                in_fence = False
                fence_marker = ""
            out_lines.append(line)
            continue

        if in_fence:
            out_lines.append(line)
            continue

        if not skipped_first_h1 and re.match(r"^#\s+.+", stripped):
            skipped_first_h1 = True
            continue

        # Normalize GitHub Alert headers (`> [!NOTE]` -> `> [!note]`) natively for Quartz Callouts
        alert_match = re.match(r"^(>\s*)\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\](.*)$", line, re.IGNORECASE)
        if alert_match:
            line = f"{alert_match.group(1)}[!{alert_match.group(2).lower()}]{alert_match.group(3)}"

        def _rewrite_link(match: re.Match) -> str:
            bang = match.group(1) or ""
            label = match.group(2)
            href = match.group(3).strip()
            href_only = href
            title_suffix = ""
            title_m = re.match(r'^(\S+)(\s+["\'].*["\'])$', href)
            if title_m:
                href_only = title_m.group(1)
                title_suffix = title_m.group(2)

            resolved, anchor = _resolve_repo_rel(source_rel_path, href_only)
            if resolved is None:
                return match.group(0)

            while resolved.startswith("../"):
                resolved = resolved[3:]
            resolved = resolved.strip("/")

            if bang == "!":
                return f"![{label}]({RAW_BASE_URL}/{resolved}{title_suffix})"

            def _fmt(mapped_file: str) -> str:
                if "#" in mapped_file:
                    base_m, m_frag = mapped_file.split("#", 1)
                    fin_anchor = anchor if anchor else f"#{m_frag}"
                else:
                    base_m = mapped_file
                    fin_anchor = anchor
                return f"[{label}]({q_rel(current_file, base_m)}{fin_anchor}{title_suffix})"

            direct = file_by_repo_rel.get(resolved)
            if direct is not None:
                return _fmt(direct)

            parent = resolved
            while parent and "/" in parent:
                parent = posixpath.dirname(parent)
                for cand in (parent, f"{parent}/README.md", f"{parent}/readme.md"):
                    if cand in file_by_repo_rel:
                        return _fmt(file_by_repo_rel[cand])

            clean_label = label.strip()
            return f"**{clean_label}**" if clean_label else match.group(0)

        parts = re.split(r"(`[^`]+`)", line)
        for idx_p in range(0, len(parts), 2):
            parts[idx_p] = re.sub(r"(!?)\[([^\]]*)\]\(([^)]+)\)", _rewrite_link, parts[idx_p])
            # Escape placeholder tokens like <konu_slug> without breaking known HTML tags
            def _escape_placeholder(pm: re.Match) -> str:
                tag = pm.group(1).lower()
                if tag in KNOWN_HTML_TAGS:
                    return pm.group(0)
                return f"`<{pm.group(1)}>`"

            parts[idx_p] = re.sub(r"<([a-zA-Z][a-zA-Z0-9_-]{2,})>", _escape_placeholder, parts[idx_p])
            if stripped.startswith("|"):
                parts[idx_p] = re.sub(
                    r"(?<!\$)\$(?!\$)([^$\n]+?)\$(?!\$)",
                    lambda mm: "$" + re.sub(r"(?<!\\)\|", r"\\vert ", mm.group(1)) + "$",
                    parts[idx_p],
                )
        rebuilt = "".join(parts)
        rb_strip = rebuilt.strip()
        if rb_strip.startswith("$$") and len(rb_strip) > 2 and not rb_strip.endswith("$$"):
            out_lines.append("$$")
            out_lines.append(rb_strip[2:].lstrip())
        elif rb_strip.endswith("$$") and len(rb_strip) > 2 and not rb_strip.startswith("$$"):
            out_lines.append(rb_strip[:-2].rstrip())
            out_lines.append("$$")
        else:
            out_lines.append(rebuilt)

    return "\n".join(out_lines).strip() + "\n"


def sync_quartz_site() -> dict:
    """Generate complete hierarchical Quartz 4 Markdown knowledge vault under `site/content/`."""
    raw_index = load_curriculum_data()
    payload = build_explorer_payload(raw_index)

    containers = payload["containers"]
    disciplines = payload["disciplines"]
    course_modules = payload["course_modules"]
    monographs = payload["monographs"]
    tracks = payload["tracks"]
    stats = payload["stats"]

    container_by_key = {c["key"]: c for c in containers}
    discipline_by_slug = {d["slug"]: d for d in disciplines}

    # Mirror PNG artworks into site/content/assets/
    png_artworks = tuple(a for a in SRC_ARTWORKS if a.endswith(".png"))
    _sync_asset_group(png_artworks, QUARTZ_ASSETS_DIR)

    # Precompute deterministic Quartz file paths inside `site/content/`
    file_by_repo_rel = {
        "readme.md": "index.md",
        "README.md": "index.md",
        "README.en.md": "index.md",
        "SUMMARY.md": "00-Baslangic/374-disiplin-katalogu.md",
        "templates/COURSE_TEMPLATE.md": "00-Baslangic/ders-sablonu.md",
        "CONTRIBUTING.md": "00-Baslangic/katki-rehberi.md",
        "LICENSE": "00-Baslangic/lisans.md",
    }
    for g_src, g_slug, _gt, _gd in EXTRA_GUIDES:
        file_by_repo_rel[g_src] = f"00-Baslangic/{g_slug}.md"

    faculty_file_by_key = {}
    faculty_dir_by_key = {}
    used_fac_slugs = {"index"}
    for c in containers:
        c_key = c["key"]
        p_id = PILLAR_BY_CONTAINER[c_key]["id"]
        p_dir = PILLAR_DIR_MAP[p_id]
        f_slug = allocate_slug(_clean_heading(c["title"]), used_fac_slugs, fallback=c_key)
        f_dir = f"{p_dir}/{f_slug}"
        f_idx = f"{f_dir}/index.md"
        faculty_dir_by_key[c_key] = f_dir
        faculty_file_by_key[c_key] = f_idx
        file_by_repo_rel[c_key] = f_idx
        file_by_repo_rel[f"{c_key}/README.md"] = f_idx
        file_by_repo_rel[f"{c_key}/readme.md"] = f_idx

    dept_file_by_key = {}
    used_dept_slugs_by_fac = {}
    for d in sorted(disciplines, key=lambda x: (x["container"], x["slug"])):
        c_key = d["container"]
        f_dir = faculty_dir_by_key[c_key]
        used_set = used_dept_slugs_by_fac.setdefault(c_key, {"index", "moduller", "monograflar"})
        d_slug = allocate_slug(d["slug"], used_set, fallback="bolum")
        d_file = f"{f_dir}/{d_slug}.md"
        dept_file_by_key[(c_key, d["slug"])] = d_file
        dept_dir = f"{c_key}/{d['slug']}"
        file_by_repo_rel[dept_dir] = d_file
        file_by_repo_rel[f"{dept_dir}/README.md"] = d_file
        file_by_repo_rel[f"{dept_dir}/readme.md"] = d_file
        if d["readme_path"]:
            file_by_repo_rel[d["readme_path"]] = d_file
        for t in d.get("tiers", []):
            t_code = str(t.get("code", ""))[:2]
            t_path = (t.get("path") or "").strip("/")
            if t_path and t_code:
                t_target = f"{d_file}#kademe-{t_code}"
                file_by_repo_rel[t_path] = t_target
                file_by_repo_rel[f"{t_path}/README.md"] = t_target
                file_by_repo_rel[f"{t_path}/readme.md"] = t_target

    mod_file_by_id = {}
    used_mod_slugs_by_fac = {}
    for cm in course_modules:
        c_key = cm["container"]
        f_dir = faculty_dir_by_key[c_key]
        used_set = used_mod_slugs_by_fac.setdefault(c_key, {"index"})
        m_slug = allocate_slug(f"{cm['discipline_slug']}-{cm['filename'][:-3]}", used_set, fallback=cm["id"].lower())
        m_file = f"{f_dir}/moduller/{m_slug}.md"
        mod_file_by_id[cm["id"]] = m_file
        if cm["path"]:
            file_by_repo_rel[cm["path"]] = m_file

    mono_file_by_id = {}
    used_mono_slugs_by_fac = {}
    for m in monographs:
        c_key = m["container"]
        f_dir = faculty_dir_by_key[c_key]
        used_set = used_mono_slugs_by_fac.setdefault(c_key, {"index"})
        n_slug = allocate_slug(f"{m['discipline_slug']}-{m['id']}", used_set, fallback=m["id"].lower())
        n_file = f"{f_dir}/monograflar/{n_slug}.md"
        mono_file_by_id[m["id"]] = n_file
        if m["path"]:
            file_by_repo_rel[m["path"]] = n_file

    track_file_by_id = {}
    used_track_slugs = {"index"}
    for t in tracks:
        t_slug = allocate_slug(f"{t['order']:02d}-{t['title']}", used_track_slugs, fallback=t["id"])
        track_file_by_id[t["id"]] = f"06-Polimatik-Rotalar/{t_slug}.md"

    labs_by_dept = {}
    lab_file_by_slug = {}
    for lab in CODE_LAB_SPECS:
        l_file = f"07-Kod-Laboratuvarlari/{lab['slug']}.md"
        lab_file_by_slug[lab["slug"]] = l_file
        lab_dir = lab["dir"]
        file_by_repo_rel[lab_dir] = l_file
        file_by_repo_rel[f"{lab_dir}/README.md"] = l_file
        file_by_repo_rel[f"{lab_dir}/readme.md"] = l_file
        for code_fn in lab["files"]:
            file_by_repo_rel[f"{lab_dir}/{code_fn}"] = l_file
        labs_by_dept.setdefault((lab["container"], lab["discipline_slug"]), []).append(lab)

    extras_by_dept = {}
    extra_file_by_slug = {}
    for ex_path, ex_slug, ex_title, ex_cont, ex_dept in EXTRA_CURRICULUM_DOCS:
        ex_file = f"08-Ek-Alan-Rehberleri/{ex_slug}.md"
        extra_file_by_slug[ex_slug] = ex_file
        file_by_repo_rel[ex_path] = ex_file
        if ex_path.endswith("/README.md"):
            file_by_repo_rel[posixpath.dirname(ex_path)] = ex_file
        extras_by_dept.setdefault((ex_cont, ex_dept), []).append((ex_slug, ex_title))

    fac_mods_by_container_tier = {}
    fac_mods_by_container = {}
    for cm in course_modules:
        t_code = str(cm.get("tier", ""))[:2]
        fac_mods_by_container.setdefault(cm["container"], []).append(cm)
        if t_code:
            fac_mods_by_container_tier.setdefault((cm["container"], t_code), []).append(cm)

    fac_monos_by_container = {}
    for m in monographs:
        fac_monos_by_container.setdefault(m["container"], []).append(m)

    generated = {}

    # 1. Home (`index.md`) — concise Knowledge Graph hub (UlugHomeHero renders the interactive UI above)
    idx_lines = [
        q_frontmatter(
            "ULUĞ — Açık Bilim Gözlemevi ve Evrensel Akademik Sistem",
            f"{stats['containers']} Fakülte, {stats['disciplines']} Bölüm, {stats['course_modules']} Ders Modülü, {stats['monographs']} Araştırma Monografı ve {len(CODE_LAB_SPECS)} Kod Laboratuvarı.",
        ),
        "## Bilgi Grafiği Ana Bağlantı Ağı\n\n",
        "> [!info] Semerkant Rasathanesi Dizin Mimarisi\n"
        f"> Bu merkez düğüm; **5 Üst Bilim Alanı**, **{stats['containers']} Tematik Fakülte**, "
        f"**{stats['disciplines']} Bölüm**, **{stats['tracks']} Polimatik Rota**, **{len(CODE_LAB_SPECS)} Kod Laboratuvarı** "
        f"ve **{len(EXTRA_CURRICULUM_DOCS)} Ek Rehber** arasında çift yönlü bilgi grafiği bağlantıları kurar.\n\n",
        "### Çekirdek Referanslar\n\n",
        f"- [ULUĞ Mimarisi ve 7 Kademe (`00–06`)]({q_rel('index.md', '00-Baslangic/ulug-mimarisi.md')}) · "
        f"[374 Disiplin Kataloğu]({q_rel('index.md', '00-Baslangic/374-disiplin-katalogu.md')}) · "
        f"[16 Zihinsel Model]({q_rel('index.md', '00-Baslangic/16-zihinsel-model.md')}) · "
        f"[Evrensel Akademik Sözlük]({q_rel('index.md', '00-Baslangic/sozluk.md')})\n",
        f"- [Amiral Bölümler (26)]({q_rel('index.md', 'tags/amiral-bolum')}) · "
        f"[Ders Modülleri ({stats['course_modules']})]({q_rel('index.md', 'tags/ders-modulu')}) · "
        f"[Araştırma Monografları ({stats['monographs']})]({q_rel('index.md', 'tags/arastirma-monografi')})\n\n",
        "### 5 Üst Bilim Alanı ve 21 Fakülte\n\n",
    ]
    for p in ACADEMIC_PILLARS:
        p_dir = PILLAR_DIR_MAP[p["id"]]
        p_idx = f"{p_dir}/index.md"
        fac_links = " · ".join(
            f"[{_clean_heading(container_by_key[ck]['title'])}]({q_rel('index.md', faculty_file_by_key[ck])})"
            for ck in p["containers"]
        )
        idx_lines.append(f"- **{p['order']:02d}. [{p['title']}]({q_rel('index.md', p_idx)}):** {fac_links}\n")

    idx_lines.append("\n### Polimatik Rotalar, Kod Laboratuvarları ve Ek Rehberler\n\n")
    track_links = " · ".join(
        f"[{t['order']:02d}. {t['title']}]({q_rel('index.md', track_file_by_id[t['id']])})"
        for t in tracks
    )
    lab_links = " · ".join(
        f"[{lab['title']}]({q_rel('index.md', lab_file_by_slug[lab['slug']])})"
        for lab in CODE_LAB_SPECS
    )
    idx_lines.append(f"- **[6 Polimatik Öğrenme Rotası]({q_rel('index.md', '06-Polimatik-Rotalar/index.md')}):** {track_links}\n")
    idx_lines.append(f"- **[5 Kod Laboratuvarı]({q_rel('index.md', '07-Kod-Laboratuvarlari/index.md')}):** {lab_links}\n")
    idx_lines.append(f"- **[12 Ek Alan Rehberi]({q_rel('index.md', '08-Ek-Alan-Rehberleri/index.md')})** · [Katkı Rehberi]({q_rel('index.md', '00-Baslangic/katki-rehberi.md')}) · [Ders Şablonu]({q_rel('index.md', '00-Baslangic/ders-sablonu.md')})\n")
    generated["index.md"] = "".join(idx_lines)

    # 2. `00-Baslangic/` Folder & Core Pages
    generated["00-Baslangic/index.md"] = (
        q_frontmatter(
            "00. Başlangıç ve Mimari",
            "ULUĞ (UAOS v5.5) temel mimarisi, 374 disiplin kataloğu, 16 zihinsel model, akademik sözlük ve katkı belgeleri.",
        )
        + f"![ULUĞ Semerkant Rasathanesi]({q_img('00-Baslangic/index.md', 'ulug_samarkand_banner.png')})\n\n"
        + "- [ULUĞ Mimarisi ve 7 Kademe Protokolü](ulug-mimarisi.md)\n"
        + "- [374 Akademik Disiplin Kataloğu](374-disiplin-katalogu.md)\n"
        + "- [16 Zihinsel Model ve Düşünürler Panteonu](16-zihinsel-model.md)\n"
        + "- [Evrensel Akademik Sözlük](sozluk.md)\n"
        + "- [Ders Modülü Şablonu](ders-sablonu.md)\n"
        + "- [Katkı Rehberi](katki-rehberi.md)\n"
        + "- [Git ve Depo Yönetimi Rehberi](git-rehberi.md)\n"
        + "- [Topluluk Davranış Kuralları](davranis-kurallari.md)\n"
        + "- [MIT Lisansı](lisans.md)\n"
    )

    tier_rows = "\n".join(f"| `{code}` | {label} | {TIER_STUDY_GUIDE[code][0]} |" for code, label in sorted(TIER_NAMES.items()))
    generated["00-Baslangic/ulug-mimarisi.md"] = (
        q_frontmatter(
            "ULUĞ Mimarisi ve 7 Kademe Protokolü",
            "ULUĞ (UAOS v5.5) Evrensel Akademik Sistem mimarisi ve 00–06 müfredat standardı.",
            tags=["mimari", "yedi-kademe"],
        )
        + f"![ULUĞ Gözlemevi]({q_img('00-Baslangic/ulug-mimarisi.md', 'uaos_portal_hero_v6.png')})\n\n"
        + "> *“Dinler sis gibi dağılır, krallıklar yok olur; fakat âlimlerin eserleri ebediyen kalır.”* — **Uluğ Bey**\n\n"
        + "**ULUĞ (UAOS v5.5)**, 5 ana bilim alanı ve 21 tematik fakülte altındaki 374 akademik disiplini tek bir 7 kademeli dizin protokolünde birleştirir.\n\n"
        + "> [!tip] Tekil Çatı Prensibi\n> Bir bilgisayar mühendisi biyoinformatiğe, bir hekim makine öğrenmesine veya bir hukukçu siber egemenliğe geçerken her bölümde aynı `00–06` hiyerarşisiyle karşılaşır.\n\n"
        + "## Standart 7 Kademeli Müfredat Protokolü (`00–06`)\n\n"
        + "| Kademe | Akademik Rol | Kapsam |\n| :---: | :--- | :--- |\n"
        + tier_rows
        + "\n\n## Yerel Otomasyon Komutları\n\n"
        + "```bash\npython scripts/manage_repo.py --build-all\npython scripts/sync_quartz_site.py\npython scripts/search_curriculum.py --interactive\n```\n"
    )

    cat_lines = [
        q_frontmatter(
            "374 Akademik Disiplin Kataloğu",
            f"5 ana bilim alanı ve {stats['containers']} fakülte altında gruplanmış tüm {stats['disciplines']} disiplinin tam dizini.",
        )
        + f"Aşağıda **5 Üst Bilim Alanı** ve **{stats['containers']}** fakülte altındaki tüm **{stats['disciplines']}** disiplin listelenmiştir.\n\n"
    ]
    for p in ACADEMIC_PILLARS:
        p_idx = f"{PILLAR_DIR_MAP[p['id']]}/index.md"
        cat_lines.append(f"## {p['order']:02d}. [{p['title']}]({q_rel('00-Baslangic/374-disiplin-katalogu.md', p_idx)})\n\n")
        for ck in p["containers"]:
            c = container_by_key[ck]
            f_idx = faculty_file_by_key[ck]
            c_discs = sorted([d for d in disciplines if d["container"] == ck], key=lambda x: x["name"])
            cat_lines.append(f"### [{_clean_heading(c['title'])}]({q_rel('00-Baslangic/374-disiplin-katalogu.md', f_idx)}) ({len(c_discs)})\n\n")
            cat_lines.append("| Disiplin | Kademe | Modül | Monograf | Durum |\n| :--- | :---: | :---: | :---: | :--- |\n")
            for d in c_discs:
                d_file = dept_file_by_key[(d["container"], d["slug"])]
                badge = "Amiral (7/7)" if d["is_full_tier"] else "Standart"
                cat_lines.append(
                    f"| [{d['name']}]({q_rel('00-Baslangic/374-disiplin-katalogu.md', d_file)}) | {d['tier_count']} | {d['course_module_count']} | {len(d['research_papers'])} | {badge} |\n"
                )
            cat_lines.append("\n")
    generated["00-Baslangic/374-disiplin-katalogu.md"] = "".join(cat_lines)

    mm_lines = [
        q_frontmatter(
            "16 Zihinsel Model ve Düşünürler Panteonu",
            "Birinci ilkeler, Bayesci güncelleme, sistem düşüncesi ve düşünürler panteonu.",
        ),
        f"![ULUĞ Semerkant Rasathanesi]({q_img('00-Baslangic/16-zihinsel-model.md', 'ulug_samarkand_banner.png')})\n\n",
        "## 16 Temel Zihinsel Model\n\n| # | Model | Açıklama | Düşünür |\n| :---: | :--- | :--- | :--- |\n",
    ]
    for m in MENTAL_MODELS:
        mm_lines.append(f"| **{m['id']:02d}** | **{m['name']}** | {m['desc']} | {m['thinker']} |\n")
    mm_lines.append("\n## Düşünürler Panteonu\n\n")
    for q in PANTHEON_QUOTES:
        mm_lines.append(f"> {q['quote']}\n>\n> — **{q['author']}**\n\n")
    generated["00-Baslangic/16-zihinsel-model.md"] = "".join(mm_lines)

    raw_tmpl = _read_source_md("templates/COURSE_TEMPLATE.md")
    generated["00-Baslangic/ders-sablonu.md"] = (
        q_frontmatter("Ders Modülü Şablonu", "ULUĞ / UAOS standart ders modülü yazım şablonu.")
        + sanitize_quartz_markdown(raw_tmpl, "templates/COURSE_TEMPLATE.md", "00-Baslangic/ders-sablonu.md", file_by_repo_rel)
    )
    raw_contrib = _read_source_md("CONTRIBUTING.md")
    generated["00-Baslangic/katki-rehberi.md"] = (
        q_frontmatter("Katkı Rehberi", "ULUĞ müfredatına yeni modül, monograf ve bölüm ekleme rehberi.")
        + sanitize_quartz_markdown(raw_contrib, "CONTRIBUTING.md", "00-Baslangic/katki-rehberi.md", file_by_repo_rel)
    )
    raw_lic = _read_source_md("LICENSE").strip()
    generated["00-Baslangic/lisans.md"] = (
        q_frontmatter("MIT Lisansı", "ULUĞ (UAOS v5.5) açık kaynak kullanım ve dağıtım lisansı.")
        + "Bu proje ve içerdiği tüm akademik materyaller **MIT Lisansı** altında açık kaynaklıdır.\n\n```text\n"
        + raw_lic
        + "\n```\n"
    )
    for g_src, g_slug, g_title, g_desc in EXTRA_GUIDES:
        raw_g = _read_source_md(g_src)
        g_file = f"00-Baslangic/{g_slug}.md"
        generated[g_file] = q_frontmatter(g_title, g_desc) + sanitize_quartz_markdown(raw_g, g_src, g_file, file_by_repo_rel)

    # 3. 5 Academic Pillars -> 21 Faculties -> 374 Departments + Modules + Monographs
    for p in ACADEMIC_PILLARS:
        p_id = p["id"]
        p_dir = PILLAR_DIR_MAP[p_id]
        p_idx = f"{p_dir}/index.md"
        p_lines = [
            q_frontmatter(
                f"{p['order']:02d}. {p['title']}",
                p["subtitle"],
                tags=[p_id],
            ),
            f"{p['subtitle']}\n\n## Bağlı Fakülteler\n\n| Fakülte | Bölüm | Ders Modülü | Monograf |\n| :--- | :---: | :---: | :---: |\n",
        ]
        for ck in p["containers"]:
            c = container_by_key[ck]
            f_idx = faculty_file_by_key[ck]
            c_clean = _clean_heading(c["title"])
            p_lines.append(
                f"| [{c_clean}]({q_rel(p_idx, f_idx)}) | {c['dept_count']} | {c['course_module_count']} | {c['monograph_count']} |\n"
            )
        generated[p_idx] = "".join(p_lines)

    for c in containers:
        ck = c["key"]
        p_obj = PILLAR_BY_CONTAINER[ck]
        f_dir = faculty_dir_by_key[ck]
        f_idx = faculty_file_by_key[ck]
        c_clean = _clean_heading(c["title"])
        c_discs = sorted([d for d in disciplines if d["container"] == ck], key=lambda x: x["name"])
        c_mods = [cm for cm in course_modules if cm["container"] == ck]
        c_monos = [m for m in monographs if m["container"] == ck]

        f_lines = [
            q_frontmatter(c_clean, c["summary"] or c_clean, tags=["fakulte", p_obj["id"]]),
            f"**Üst Bilim Alanı:** [{p_obj['title']}]({q_rel(f_idx, PILLAR_DIR_MAP[p_obj['id']] + '/index.md')}) · "
            f"**Bölüm:** `{len(c_discs)}` · **Modül:** `{len(c_mods)}` · **Monograf:** `{len(c_monos)}`\n\n",
        ]
        if c["summary"]:
            f_lines.append(f"{c['summary']}\n\n")
        if c["quote"]:
            f_lines.append(f"> {c['quote']}\n\n")
        f_lines.append("## Bağlı Bölümler\n\n| Bölüm | Kademe | Modül | Monograf | Seviye |\n| :--- | :---: | :---: | :---: | :--- |\n")
        for d in c_discs:
            d_file = dept_file_by_key[(ck, d["slug"])]
            lvl = "Amiral (7/7)" if d["is_full_tier"] else "Standart"
            f_lines.append(
                f"| [{d['name']}]({q_rel(f_idx, d_file)}) | {d['tier_count']} | {d['course_module_count']} | {len(d['research_papers'])} | {lvl} |\n"
            )
        if c_mods:
            mod_idx = f"{f_dir}/moduller/index.md"
            f_lines.append(f"\n## Ders Modülleri ({len(c_mods)})\n\n[Tüm Modüller →]({q_rel(f_idx, mod_idx)})\n\n")
            mod_idx_lines = [
                q_frontmatter(f"{c_clean} — Ders Modülleri", f"{c_clean} fakültesinin tüm ders modülleri."),
                f"![Araştırma Kütüphanesi]({q_img(mod_idx, 'uaos_research_library.png')})\n\n",
                "| Kod | Modül | Bölüm | Kademe | Okuma |\n| :---: | :--- | :--- | :---: | :---: |\n",
            ]
            for cm in c_mods:
                m_file = mod_file_by_id[cm["id"]]
                m_title = _clean_heading(cm["title"])
                d_file = dept_file_by_key[(ck, cm["discipline_slug"])]
                f_lines.append(f"- [{m_title}]({q_rel(f_idx, m_file)}) — *{cm['discipline_name']}* (`{cm['tier'][:2]}`)\n")
                mod_idx_lines.append(
                    f"| `{cm['id']}` | [{m_title}]({q_rel(mod_idx, m_file)}) | [{cm['discipline_name']}]({q_rel(mod_idx, d_file)}) | `{cm['tier'][:2]}` | ~{cm['read_min']} dk |\n"
                )
            generated[mod_idx] = "".join(mod_idx_lines)

        if c_monos:
            mono_idx = f"{f_dir}/monograflar/index.md"
            f_lines.append(f"\n## Araştırma Monografları ({len(c_monos)})\n\n[Tüm Monograflar →]({q_rel(f_idx, mono_idx)})\n\n")
            mono_idx_lines = [
                q_frontmatter(f"{c_clean} — Araştırma Monografları", f"{c_clean} fakültesinin ileri araştırma monografları."),
                f"![Çalışma Sığınağı]({q_img(mono_idx, 'uaos_study_sanctuary.png')})\n\n",
                "| Kod | Monograf | Bölüm | Odak | Okuma |\n| :---: | :--- | :--- | :--- | :---: |\n",
            ]
            for m in c_monos:
                n_file = mono_file_by_id[m["id"]]
                n_title = _clean_heading(m["title"])
                d_file = dept_file_by_key[(ck, m["discipline_slug"])]
                tags_s = ", ".join(m["focus_tags"][:3]) if m["focus_tags"] else "-"
                f_lines.append(f"- [{n_title}]({q_rel(f_idx, n_file)}) — *{m['discipline_name']}* (~{m['read_min']} dk)\n")
                mono_idx_lines.append(
                    f"| `{m['id']}` | [{n_title}]({q_rel(mono_idx, n_file)}) | [{m['discipline_name']}]({q_rel(mono_idx, d_file)}) | {tags_s} | ~{m['read_min']} dk |\n"
                )
            generated[mono_idx] = "".join(mono_idx_lines)

        generated[f_idx] = "".join(f_lines)

    # 374 Unified Department Pages
    for d in sorted(disciplines, key=lambda x: (x["container"], x["slug"])):
        ck = d["container"]
        c_obj = container_by_key[ck]
        p_obj = PILLAR_BY_CONTAINER[ck]
        d_file = dept_file_by_key[(ck, d["slug"])]
        f_idx = faculty_file_by_key[ck]
        p_idx = f"{PILLAR_DIR_MAP[p_obj['id']]}/index.md"
        d_tags = ["amiral-bolum" if d["is_full_tier"] else "bolum", p_obj["id"]]

        d_lines = [
            q_frontmatter(
                d["name"],
                f"{_clean_heading(c_obj['title'])} — {d['name']}: 7 kademeli çalışma rehberi ve müfredat.",
                tags=d_tags,
            ),
            f"**Ana Bilim Alanı:** [{p_obj['title']}]({q_rel(d_file, p_idx)}) · "
            f"**Fakülte:** [{_clean_heading(c_obj['title'])}]({q_rel(d_file, f_idx)}) · "
            f"**Kademe:** `{d['tier_count']}/7` · **Modül:** `{d['course_module_count']}` · **Monograf:** `{len(d['research_papers'])}`\n\n",
        ]
        if c_obj.get("summary"):
            d_lines.append(f"{c_obj['summary']}\n\n")
        if c_obj.get("quote"):
            d_lines.append(f"> {c_obj['quote']}\n\n")
        if d["is_full_tier"]:
            d_lines.append(
                "> [!tip] Amiral Bölüm (7/7 Tam Kapsam)\n"
                "> Bu bölüm 00–06 arasındaki tüm akademik kademelerde tam metin ders modülleri ve araştırma monografları içeren bayrak gemisi bölümlerden biridir.\n\n"
            )

        tiers_by_code = {}
        for t in d.get("tiers", []):
            code = str(t.get("code", ""))[:2]
            if code:
                tiers_by_code.setdefault(code, []).append(t)

        d_lines.extend([
            "## 7 Kademeli Müfredat Özeti (`00–06`)\n\n",
            "| Kademe | Akademik Rol | Bölüm İçeriği | Çalışma Rehberi |\n",
            "| :--- | :--- | :--- | :--- |\n",
        ])
        detail_lines = ["\n## Kademe Bazlı Çalışma Rehberi\n\n"]
        tmpl_rel = q_rel(d_file, "00-Baslangic/ders-sablonu.md")
        contrib_rel = q_rel(d_file, "00-Baslangic/katki-rehberi.md")

        for code in sorted(TIER_NAMES.keys()):
            role = TIER_NAMES[code]
            matching = tiers_by_code.get(code, [])
            content_links = []
            for t in matching:
                for f in t.get("files", []):
                    fname = f.get("filename", "")
                    if fname.endswith(".md") and fname.lower() != "readme.md":
                        raw_t = _clean_heading(f.get("title") or fname)
                        f_title = raw_t.replace("|", " ").replace("[", "(").replace("]", ")")
                        target_f = file_by_repo_rel.get(f.get("path", ""))
                        if target_f:
                            content_links.append(f"[{f_title}]({q_rel(d_file, target_f)})")

            content_cell = ", ".join(content_links) if content_links else "Fakülte Rehberi"
            d_lines.append(f"| `{code}` | {role} | {content_cell} | [Kademe {code} →](#kademe-{code}) |\n")

            g_desc, g_out = TIER_STUDY_GUIDE.get(
                code,
                ("Temel ilke ve uygulamalı çalışma hattı", "Bütüncül kavram ve problem çözme becerisi"),
            )
            detail_lines.append(f'<a id="kademe-{code}"></a>\n\n### Kademe {code} — {role}\n\n')
            detail_lines.append(
                f"**Kapsam:** **{d['name']}** kapsamında {g_desc.lower()}.\n\n"
                f"**Beklenen Çıktı:** {g_out}.\n\n"
            )
            if content_links:
                detail_lines.append("**Bölüm Modülleri ve Monograflar:**\n\n")
                for cl in content_links:
                    detail_lines.append(f"- {cl}\n")
                detail_lines.append("\n")
            else:
                rec_mods = [cm for cm in fac_mods_by_container_tier.get((ck, code), []) if cm["discipline_slug"] != d["slug"]][:2]
                if not rec_mods:
                    rec_mods = [cm for cm in fac_mods_by_container.get(ck, []) if cm["discipline_slug"] != d["slug"]][:2]
                rec_monos = [m for m in fac_monos_by_container.get(ck, []) if m["discipline_slug"] != d["slug"]][:2]
                if rec_mods or rec_monos:
                    detail_lines.append(f"**{_clean_heading(c_obj['title'])} Çerçevesinde İlgili Kaynaklar:**\n\n")
                    for cm in rec_mods:
                        detail_lines.append(
                            f"- [{_clean_heading(cm['title'])}]({q_rel(d_file, mod_file_by_id[cm['id']])}) — *{cm['discipline_name']}* (~{cm['read_min']} dk)\n"
                        )
                    for m in rec_monos:
                        detail_lines.append(
                            f"- [{_clean_heading(m['title'])}]({q_rel(d_file, mono_file_by_id[m['id']])}) — *{m['discipline_name']}* (~{m['read_min']} dk)\n"
                        )
                    detail_lines.append("\n")
                detail_lines.append(
                    f"Bu kademeye yeni içerik eklemek için [Ders Modülü Şablonu]({tmpl_rel}) "
                    f"ve [Katkı Rehberi]({contrib_rel}) belgelerinden yararlanabilirsiniz.\n\n"
                )

        d_lines.extend(detail_lines)

        dept_extras = extras_by_dept.get((ck, d["slug"]), [])
        dept_labs = labs_by_dept.get((ck, d["slug"]), [])
        if dept_extras or dept_labs:
            d_lines.append("## Ek Alan Rehberleri ve Kod Laboratuvarları\n\n")
            for ex_s, ex_t in dept_extras:
                d_lines.append(f"- **Ek Rehber:** [{ex_t}]({q_rel(d_file, extra_file_by_slug[ex_s])})\n")
            for lab in dept_labs:
                d_lines.append(f"- **Kod Laboratuvarı:** [{lab['title']}]({q_rel(d_file, lab_file_by_slug[lab['slug']])}) (`{lab['lang_badge']}`)\n")
            d_lines.append("\n")

        member_tracks = [t for t in tracks if d["slug"] in t["slugs"]]
        if member_tracks:
            d_lines.append("## Bağlı Polimatik Rotalar\n\n")
            for t in member_tracks:
                d_lines.append(f"- [{t['title']}]({q_rel(d_file, track_file_by_id[t['id']])})\n")
            d_lines.append("\n")

        if d["is_full_tier"] and d["readme_path"]:
            raw_dept = _read_source_md(d["readme_path"])
            if raw_dept:
                san_dept = sanitize_quartz_markdown(raw_dept, d["readme_path"], d_file, file_by_repo_rel)
                d_lines.append("---\n\n## Amiral Bölüm Kapsamlı Rehberi\n\n" + san_dept + "\n")

        siblings = sorted([s for s in disciplines if s["container"] == ck and s["slug"] != d["slug"]], key=lambda x: x["name"])
        if siblings:
            sib_links = " · ".join(f"[{s['name']}]({q_rel(d_file, dept_file_by_key[(ck, s['slug'])])})" for s in siblings)
            d_lines.append(f"## Aynı Fakültedeki Bölümler\n\n{sib_links}\n")

        generated[d_file] = "".join(d_lines)

    # 156 Course Modules
    for cm in course_modules:
        m_file = mod_file_by_id[cm["id"]]
        ck = cm["container"]
        p_obj = PILLAR_BY_CONTAINER[ck]
        d_file = dept_file_by_key[(ck, cm["discipline_slug"])]
        f_idx = faculty_file_by_key[ck]
        m_title = _clean_heading(cm["title"])
        raw_mod = _read_source_md(cm["path"])
        san_mod = sanitize_quartz_markdown(raw_mod, cm["path"], m_file, file_by_repo_rel)
        tier_code = cm["tier"][:2]
        meta = (
            f"**Fakülte:** [{_clean_heading(cm['container_title'])}]({q_rel(m_file, f_idx)}) · "
            f"**Bölüm:** [{cm['discipline_name']}]({q_rel(m_file, d_file)}) · "
            f"**Kademe:** `{cm['tier']}` · **Okuma:** ~{cm['read_min']} dk\n\n---\n\n"
        )
        generated[m_file] = (
            q_frontmatter(
                m_title,
                f"{_clean_heading(cm['container_title'])} / {cm['discipline_name']} — {cm['tier_label']}",
                tags=["ders-modulu", f"kademe-{tier_code}", p_obj["id"]],
            )
            + meta
            + san_mod
        )

    # 50 Research Monographs
    for m in monographs:
        n_file = mono_file_by_id[m["id"]]
        ck = m["container"]
        p_obj = PILLAR_BY_CONTAINER[ck]
        d_file = dept_file_by_key[(ck, m["discipline_slug"])]
        f_idx = faculty_file_by_key[ck]
        n_title = _clean_heading(m["title"])
        tags_s = ", ".join(m["focus_tags"][:3]) if m["focus_tags"] else "-"
        raw_mono = _read_source_md(m["path"])
        san_mono = sanitize_quartz_markdown(raw_mono, m["path"], n_file, file_by_repo_rel)
        meta = (
            f"**Fakülte:** [{_clean_heading(m['container_title'])}]({q_rel(n_file, f_idx)}) · "
            f"**Bölüm:** [{m['discipline_name']}]({q_rel(n_file, d_file)}) · "
            f"**Odak:** {tags_s} · **Okuma:** ~{m['read_min']} dk\n\n---\n\n"
        )
        generated[n_file] = (
            q_frontmatter(
                n_title,
                f"{_clean_heading(m['container_title'])} / {m['discipline_name']} araştırma monografı",
                tags=["arastirma-monografi", p_obj["id"]],
            )
            + meta
            + san_mono
        )

    # 6 Polymath Tracks (`06-Polimatik-Rotalar/`)
    track_idx = "06-Polimatik-Rotalar/index.md"
    track_idx_lines = [
        q_frontmatter("06. Polimatik Öğrenme Rotaları", "Fakülteler arası sentez ve uzmanlaşma haritaları."),
        f"![Takımyıldız Bulutsusu]({q_img(track_idx, 'uaos_constellation_nebula.png')})\n\n",
        "| # | Rota | Açıklama | Durak |\n| :---: | :--- | :--- | :---: |\n",
    ]
    for t in tracks:
        t_file = track_file_by_id[t["id"]]
        track_idx_lines.append(
            f"| {t['order']:02d} | [{t['title']}]({q_rel(track_idx, t_file)}) | {t['subtitle']} | {len(t['slugs'])} |\n"
        )
        banner = TRACK_BANNER_BY_ID.get(t["id"])
        t_lines = [q_frontmatter(t["title"], t["subtitle"], tags=["polimatik-rota"])]
        if banner:
            t_lines.append(f"![{banner[1]}]({q_img(t_file, banner[0])})\n\n")
        t_lines.append(f"{t['subtitle']}\n\n## Rota Üyesi Disiplinler\n\n| Sıra | Bölüm | Fakülte | Ders Modülü | Monograf |\n| :---: | :--- | :--- | :---: | :---: |\n")
        for step_i, d_slug in enumerate(t["slugs"], 1):
            d_obj = discipline_by_slug.get(d_slug)
            if not d_obj:
                continue
            d_file = dept_file_by_key[(d_obj["container"], d_slug)]
            f_idx = faculty_file_by_key[d_obj["container"]]
            t_lines.append(
                f"| {step_i} | [{d_obj['name']}]({q_rel(t_file, d_file)}) | [{_clean_heading(d_obj['container_title'])}]({q_rel(t_file, f_idx)}) | {d_obj['course_module_count']} | {len(d_obj['research_papers'])} |\n"
            )
        generated[t_file] = "".join(t_lines)
    generated[track_idx] = "".join(track_idx_lines)

    # 5 Code Labs (`07-Kod-Laboratuvarlari/`)
    lab_idx = "07-Kod-Laboratuvarlari/index.md"
    lab_idx_lines = [
        q_frontmatter("07. Kod Laboratuvarları", "Depodaki tüm Python, Bash ve SQL uygulama dosyaları."),
        f"![ULUĞ Kod Laboratuvarı]({q_img(lab_idx, 'ulug_code_lab.png')})\n\n",
        f"Repodaki tüm **{sum(len(x['files']) for x in CODE_LAB_SPECS)}** kaynak kod dosyası doğrudan okunabilir biçimde bu **{len(CODE_LAB_SPECS)}** laboratuvarda yer alır.\n\n",
        "| Laboratuvar | Teknoloji | Dosya | Bağlı Bölüm |\n| :--- | :---: | :---: | :--- |\n",
    ]
    lang_map = {".py": "python", ".sh": "bash", ".sql": "sql"}
    for lab in CODE_LAB_SPECS:
        l_file = lab_file_by_slug[lab["slug"]]
        ck = lab["container"]
        c_obj = container_by_key[ck]
        d_obj = discipline_by_slug.get(lab["discipline_slug"])
        p_id = PILLAR_BY_CONTAINER[ck]["id"]
        d_file = dept_file_by_key[(ck, lab["discipline_slug"])] if d_obj else faculty_file_by_key[ck]
        d_name = d_obj["name"] if d_obj else lab["discipline_slug"]
        lab_idx_lines.append(
            f"| [{lab['title']}]({q_rel(lab_idx, l_file)}) | `{lab['lang_badge']}` | {len(lab['files'])} | [{d_name}]({q_rel(lab_idx, d_file)}) |\n"
        )
        readme_rel = f"{lab['dir']}/README.md"
        raw_l = _read_source_md(readme_rel)
        san_l = sanitize_quartz_markdown(raw_l, readme_rel, l_file, file_by_repo_rel) if raw_l else ""
        l_parts = [
            q_frontmatter(lab["title"], f"{_clean_heading(c_obj['title'])} — {lab['lang_badge']} kod örnekleri", tags=["kod-laboratuvari", p_id]),
            f"**Fakülte:** [{_clean_heading(c_obj['title'])}]({q_rel(l_file, faculty_file_by_key[ck])}) · "
            f"**Bölüm:** [{d_name}]({q_rel(l_file, d_file)}) · **Teknoloji:** `{lab['lang_badge']}`\n\n---\n\n",
        ]
        if san_l:
            l_parts.append(san_l + "\n---\n\n")
        l_parts.append("## Kaynak Kod Dosyaları\n\n")
        for cfn in lab["files"]:
            c_txt = _read_source_md(f"{lab['dir']}/{cfn}")
            ext = posixpath.splitext(cfn)[1].lower()
            l_parts.append(f"### `{cfn}`\n\n")
            l_parts.append(_fence_code(c_txt, lang_map.get(ext, "text"), cfn))
        generated[l_file] = "".join(l_parts)
    generated[lab_idx] = "".join(lab_idx_lines)

    # 12 Extra Guides (`08-Ek-Alan-Rehberleri/`)
    ex_idx = "08-Ek-Alan-Rehberleri/index.md"
    ex_idx_lines = [
        q_frontmatter("08. Ek Alan Rehberleri", "Mimarlık stüdyo rehberleri, AI hukuku, iktisat derin anlatım/grafik/sözlük ve mühendislik biyolojisi."),
        "| Kaynak | Fakülte | Bölüm |\n| :--- | :--- | :--- |\n",
    ]
    for ex_path, ex_slug, ex_title, ex_cont, ex_dept in EXTRA_CURRICULUM_DOCS:
        ex_file = extra_file_by_slug[ex_slug]
        c_obj = container_by_key[ex_cont]
        d_obj = discipline_by_slug.get(ex_dept)
        p_id = PILLAR_BY_CONTAINER[ex_cont]["id"]
        d_file = dept_file_by_key[(ex_cont, ex_dept)] if d_obj else faculty_file_by_key[ex_cont]
        d_name = d_obj["name"] if d_obj else ex_dept
        f_idx = faculty_file_by_key[ex_cont]
        ex_idx_lines.append(
            f"| [{ex_title}]({q_rel(ex_idx, ex_file)}) | [{_clean_heading(c_obj['title'])}]({q_rel(ex_idx, f_idx)}) | [{d_name}]({q_rel(ex_idx, d_file)}) |\n"
        )
        raw_ex = _read_source_md(ex_path)
        san_ex = sanitize_quartz_markdown(raw_ex, ex_path, ex_file, file_by_repo_rel) if raw_ex else ""
        generated[ex_file] = (
            q_frontmatter(ex_title, f"{_clean_heading(c_obj['title'])} — ek alan rehberi", tags=["ek-rehber", p_id])
            + f"**Fakülte:** [{_clean_heading(c_obj['title'])}]({q_rel(ex_file, f_idx)}) · **Bölüm:** [{d_name}]({q_rel(ex_file, d_file)})\n\n---\n\n"
            + san_ex
        )
    generated[ex_idx] = "".join(ex_idx_lines)

    os.makedirs(QUARTZ_CONTENT_DIR, exist_ok=True)
    written = 0
    for rel_out in sorted(generated.keys()):
        if _write_text_if_changed(os.path.join(QUARTZ_CONTENT_DIR, rel_out.replace("/", os.sep)), generated[rel_out]):
            written += 1
    valid_all = set(generated.keys()) | {f"assets/{fn}" for fn in png_artworks}
    removed = _prune_stale_files(QUARTZ_CONTENT_DIR, valid_all)

    # Emit typed ULUG_DATA module for Quartz UI components
    pillars_data = []
    faculties_data = []
    for p in ACADEMIC_PILLARS:
        p_id = p["id"]
        p_discs = [d for d in disciplines if d["container"] in p["containers"]]
        p_mods = [cm for cm in course_modules if cm["container"] in p["containers"]]
        p_monos = [m for m in monographs if m["container"] in p["containers"]]
        pillars_data.append({
            "id": p_id,
            "order": p["order"],
            "code": f"{p['order']:02d}",
            "title": p["title"],
            "subtitle": p["subtitle"],
            "slug": _md_to_slug(f"{PILLAR_DIR_MAP[p_id]}/index.md"),
            "faculty_count": len(p["containers"]),
            "dept_count": len(p_discs),
            "flagship_count": sum(1 for d in p_discs if d["is_full_tier"]),
            "module_count": len(p_mods),
            "monograph_count": len(p_monos),
            "faculties": [_clean_heading(container_by_key[ck]["title"]) for ck in p["containers"]],
        })
        for ck in p["containers"]:
            c_obj = container_by_key[ck]
            c_clean = _clean_heading(c_obj["title"])
            f_dir = faculty_dir_by_key[ck]
            c_discs = sorted(
                [d for d in disciplines if d["container"] == ck],
                key=lambda x: (0 if x["is_full_tier"] else 1, x["name"]),
            )
            c_mods = [cm for cm in course_modules if cm["container"] == ck]
            c_monos = [m for m in monographs if m["container"] == ck]
            disc_rows = []
            for d in c_discs:
                disc_rows.append({
                    "key": d["slug"],
                    "slug": _md_to_slug(dept_file_by_key[(ck, d["slug"])]),
                    "name": d["name"],
                    "tier_count": d["tier_count"],
                    "flagship": bool(d["is_full_tier"]),
                    "modules": d["course_module_count"],
                    "monographs": len(d["research_papers"]),
                    "search": _tr_fold(f"{d['name']} {d['slug']} {c_clean} {p['title']}"),
                })
            faculties_data.append({
                "key": ck,
                "title": c_clean,
                "summary": c_obj["summary"] or c_clean,
                "pillar_id": p_id,
                "pillar_title": p["title"],
                "slug": _md_to_slug(faculty_file_by_key[ck]),
                "mod_index_slug": _md_to_slug(f"{f_dir}/moduller/index.md") if c_mods else "",
                "mono_index_slug": _md_to_slug(f"{f_dir}/monograflar/index.md") if c_monos else "",
                "dept_count": len(c_discs),
                "flagship_count": sum(1 for d in c_discs if d["is_full_tier"]),
                "module_count": len(c_mods),
                "monograph_count": len(c_monos),
                "search": _tr_fold(f"{c_clean} {p['title']} {c_obj['summary'] or ''}"),
                "disciplines": disc_rows,
            })

    tiers_data = []
    for code, role in sorted(TIER_NAMES.items()):
        tier_mods = [cm for cm in course_modules if str(cm.get("tier", "")).startswith(code)]
        samples = []
        for cm in tier_mods[:4]:
            samples.append({
                "title": _clean_heading(cm["title"]),
                "dept": cm["discipline_name"],
                "slug": _md_to_slug(mod_file_by_id[cm["id"]]),
                "read_min": cm["read_min"],
            })
        if code == "05" and len(samples) < 4:
            for m in monographs[: 4 - len(samples)]:
                samples.append({
                    "title": _clean_heading(m["title"]),
                    "dept": m["discipline_name"],
                    "slug": _md_to_slug(mono_file_by_id[m["id"]]),
                    "read_min": m["read_min"],
                })
        tier_tag = f"tags/kademe-{code}" if tier_mods else "tags/arastirma-monografi"
        tiers_data.append({
            "code": code,
            "label": role,
            "summary": TIER_STUDY_GUIDE[code][0],
            "outcome": TIER_STUDY_GUIDE[code][1],
            "module_count": len(tier_mods),
            "tag_slug": tier_tag,
            "samples": samples,
        })

    tracks_data = []
    for t in tracks:
        banner_info = TRACK_BANNER_BY_ID.get(t["id"], ("uaos_constellation_nebula.png", t["title"]))
        stop_names = [discipline_by_slug[s]["name"] for s in t["slugs"] if s in discipline_by_slug]
        tracks_data.append({
            "id": t["id"],
            "order": t["order"],
            "code": f"ROTA {t['order']:02d}",
            "title": t["title"],
            "subtitle": t["subtitle"],
            "slug": _md_to_slug(track_file_by_id[t["id"]]),
            "banner": banner_info[0],
            "banner_alt": banner_info[1],
            "stop_count": len(t["slugs"]),
            "stops": stop_names[:5],
        })

    labs_data = []
    for lab in CODE_LAB_SPECS:
        ck = lab["container"]
        d_slug = lab["discipline_slug"]
        d_obj = discipline_by_slug.get(d_slug)
        labs_data.append({
            "slug": _md_to_slug(lab_file_by_slug[lab["slug"]]),
            "title": lab["title"],
            "lang": lab["lang_badge"],
            "file_count": len(lab["files"]),
            "files": list(lab["files"]),
            "faculty": _clean_heading(container_by_key[ck]["title"]),
            "dept": d_obj["name"] if d_obj else d_slug,
            "dept_slug": _md_to_slug(dept_file_by_key[(ck, d_slug)]) if (ck, d_slug) in dept_file_by_key else "",
        })

    extras_data = []
    for _ex_path, ex_slug, ex_title, ex_cont, ex_dept in EXTRA_CURRICULUM_DOCS:
        d_obj = discipline_by_slug.get(ex_dept)
        extras_data.append({
            "slug": _md_to_slug(extra_file_by_slug[ex_slug]),
            "title": ex_title,
            "faculty": _clean_heading(container_by_key[ex_cont]["title"]),
            "dept": d_obj["name"] if d_obj else ex_dept,
        })

    featured_monos = []
    seen_mono_facs = set()
    sorted_monos = sorted(monographs, key=lambda x: (-int(x.get("read_min", 0)), x["id"]))
    for pass_i in range(2):
        for m in sorted_monos:
            if len(featured_monos) >= 12:
                break
            if pass_i == 0 and m["container"] in seen_mono_facs:
                continue
            if any(x["id"] == m["id"] for x in featured_monos):
                continue
            seen_mono_facs.add(m["container"])
            featured_monos.append({
                "id": m["id"],
                "title": _clean_heading(m["title"]),
                "faculty": _clean_heading(m["container_title"]),
                "dept": m["discipline_name"],
                "read_min": m["read_min"],
                "tags": list(m.get("focus_tags", [])[:3]),
                "slug": _md_to_slug(mono_file_by_id[m["id"]]),
            })

    models_data = [
        {
            "id": m["id"],
            "code": f"M{m['id']:02d}",
            "name": m["name"],
            "desc": m["desc"],
            "thinker": m["thinker"],
            "slug": "00-Baslangic/16-zihinsel-model",
        }
        for m in MENTAL_MODELS
    ]

    quotes_data = [
        {"quote": q["quote"], "author": q["author"]}
        for q in PANTHEON_QUOTES[:4]
    ]

    ulug_payload = {
        "stats": {
            "pillars": len(ACADEMIC_PILLARS),
            "faculties": stats["containers"],
            "disciplines": stats["disciplines"],
            "flagships": stats["full_tier_disciplines"],
            "course_modules": stats["course_modules"],
            "monographs": stats["monographs"],
            "tracks": stats["tracks"],
            "labs": len(CODE_LAB_SPECS),
            "extra_docs": len(EXTRA_CURRICULUM_DOCS),
            "mental_models": len(MENTAL_MODELS),
            "total_pages": len(generated),
        },
        "pillars": pillars_data,
        "faculties": faculties_data,
        "tiers": tiers_data,
        "tracks": tracks_data,
        "labs": labs_data,
        "extra_docs": extras_data,
        "featured_monographs": featured_monos,
        "mental_models": models_data,
        "quotes": quotes_data,
    }
    os.makedirs(os.path.dirname(QUARTZ_DATA_FILE), exist_ok=True)
    ts_banner = "// Auto-generated by scripts/sync_quartz_site.py — do not edit manually.\n"
    ts_body = ts_banner + "export const ULUG_DATA = " + json.dumps(ulug_payload, ensure_ascii=False, indent=2) + " as const\n"
    _write_text_if_changed(QUARTZ_DATA_FILE, ts_body)

    print(
        f"[OK] Quartz 4 bilgi kasası senkronize edildi: {len(generated)} sayfa "
        f"(yazılan={written}, silinen={removed}, 5 Alan, {stats['containers']} Fakülte, "
        f"{stats['disciplines']} Bölüm, {stats['course_modules']} Modül, {stats['monographs']} Monograf)"
    )
    return {
        "total_pages": len(generated),
        "written": written,
        "removed": removed,
        "stats": stats,
        "flagship_count": stats["full_tier_disciplines"],
    }


if __name__ == "__main__":
    sync_quartz_site()
