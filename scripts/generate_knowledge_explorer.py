#!/usr/bin/env python3
"""
UAOS v5.5 — Interactive Knowledge Graph & Curriculum Explorer Generator
Faz 6-7: Generates a zero-dependency, offline-ready, 100% deterministic
dark-academia HTML5/CSS3/JS explorer at docs/index.html.
"""

import json
import os
import re
import sys

# Windows-safe UTF-8 stdout/stderr encoding
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPTS_DIR)
INDEX_PATH = os.path.join(ROOT_DIR, "assets", "curriculum_index.json")
OUTPUT_PATH = os.path.join(ROOT_DIR, "docs", "index.html")
REPO_URL = "https://github.com/bahattinyunus/university-courses"

# Deterministic cosmic dark-academia palette for 21 faculty containers
CONTAINER_PALETTE = [
    "#12d6df",  # Luminous Cyan
    "#d4af37",  # Antique Gold
    "#7c6cf0",  # Astral Violet
    "#34d399",  # Emerald Nebula
    "#f472b6",  # Rose Supernova
    "#38bdf8",  # Cerulean Star
    "#fb923c",  # Amber Pulsar
    "#a78bfa",  # Amethyst
    "#2dd4bf",  # Teal Aurora
    "#fbbf24",  # Solar Gold
    "#60a5fa",  # Cobalt Orbit
    "#e879f9",  # Magenta Quasar
    "#4ade80",  # Viridian
    "#f87171",  # Crimson Mars
    "#22d3ee",  # Arctic Cyan
    "#c084fc",  # Lavender Void
    "#facc15",  # Helios Yellow
    "#818cf8",  # Indigo Deep
    "#fb7185",  # Coral Comet
    "#a3e635",  # Chartreuse Ion
    "#94a3b8",  # Silver Astrolabe
]

POLYMATH_TRACKS = [
    {
        "id": "track-ai-cognitive",
        "order": 1,
        "title": "Yapay Zeka & Bilişsel Sistemler",
        "subtitle": "Matematiksel temelden sinir-bilgisayar arayüzlerine ve zihin felsefesine uzanan sentez hattı.",
        "accent": "#12d6df",
        "slugs": [
            "matematik",
            "bilgisayar_muhendisligi",
            "yapay_zeka_ve_veri_muhendisligi",
            "bci",
            "psikoloji",
            "felsefe",
        ],
    },
    {
        "id": "track-space-energy",
        "order": 2,
        "title": "Uzay, Havacılık & İleri Enerji",
        "subtitle": "Temel fizikten itki mühendisliğine, nükleer füzyona ve asteroit madenciliğine uzanan yörünge.",
        "accent": "#38bdf8",
        "slugs": [
            "fizik",
            "astronomi_ve_uzay_bilimleri",
            "havacilik_ve_uzay_muhendisligi",
            "kontrol_ve_otomasyon_muhendisligi",
            "nukleer_enerji_muhendisligi",
            "uzay_madenciligi_ve_lojistigi",
        ],
    },
    {
        "id": "track-cyber-defense",
        "order": 3,
        "title": "Siber Egemenlik & Stratejik Savunma",
        "subtitle": "Yazılım mimarisinden kuantum kriptografiye, elektronik harbe ve yapay zeka hukukuna savunma kalkanı.",
        "accent": "#f87171",
        "slugs": [
            "yazilim_muhendisligi",
            "siber_guvenlik_muhendisligi",
            "kuantum_iletisim_ve_kriptografi",
            "siber_savunma_ve_elektronik_harp",
            "osint_ileri_seviye",
            "hukuk_ve_ai_etigi",
        ],
    },
    {
        "id": "track-biotech-longevity",
        "order": 4,
        "title": "Biyoteknoloji & Longevity",
        "subtitle": "Hücresel biyokimyadan genetik mühendisliğe, biyo-hibrit implantlara ve uzun ömür bilimine yaşam ekseni.",
        "accent": "#34d399",
        "slugs": [
            "biyoloji",
            "kimya",
            "molekuler_biyoloji_ve_genetik",
            "biyoinformatik",
            "biyomedikal_muhendisligi",
            "bio_hacking_ve_longevity",
            "tip",
        ],
    },
    {
        "id": "track-solopreneur-fintech",
        "order": 5,
        "title": "Solopreneur Kaldıraç & Fintek",
        "subtitle": "Makro iktisat ve algoritmik finanstan merkeziyetsiz protokollere, yüksek odak ve ikna sanatına.",
        "accent": "#d4af37",
        "slugs": [
            "iktisat",
            "finans_muhendisligi",
            "fintek_ai",
            "blokzincir_ve_web3",
            "monk_mode_disiplin_sistemi",
            "muzakere_ve_ikna_sanati",
        ],
    },
    {
        "id": "track-civilization-aesthetics",
        "order": 6,
        "title": "Medeniyet, Estetik & Mekân",
        "subtitle": "Tarihsel hafızadan ikinci beyin mimarisine, kentsel tasarımdan sanat tarihine uygarlık çizgisi.",
        "accent": "#c084fc",
        "slugs": [
            "tarih",
            "zihin_mimarisi",
            "mimarlik",
            "sehir_ve_bolge_planlama",
            "endustriyel_tasarim",
            "sanat_tarihi",
        ],
    },
]

STOPWORDS = {
    "ve", "ile", "icin", "bir", "olan", "arastirma", "raporu", "monografi",
    "monograf", "ileri", "seviye", "sistemler", "mimarisi", "veya", "uzerine",
    "temel", "modern", "2026", "analizi", "teorisi", "yaklasimlari", "teknolojileri",
}


def load_curriculum_data() -> list:
    """Load curriculum index from JSON, or build via search_curriculum if absent."""
    if os.path.exists(INDEX_PATH):
        try:
            with open(INDEX_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list) and data:
                return data
        except Exception as exc:
            print(f"[!] curriculum_index.json okunamadı ({exc}), yeniden derleniyor...", file=sys.stderr)

    if SCRIPTS_DIR not in sys.path:
        sys.path.insert(0, SCRIPTS_DIR)
    import search_curriculum  # type: ignore

    return search_curriculum.build_index()


def extract_monograph_focus_tags(rel_path: str, title: str, dept_name: str) -> list:
    """Deterministically extract clean focus tags from a monograph markdown header or title."""
    tags = []
    full_path = os.path.join(ROOT_DIR, rel_path.replace("/", os.sep))
    subtitle = ""
    if os.path.isfile(full_path):
        try:
            with open(full_path, "r", encoding="utf-8", errors="replace") as f:
                for idx, raw_line in enumerate(f):
                    if idx > 8:
                        break
                    line = raw_line.strip()
                    if line.startswith("### "):
                        subtitle = re.sub(r"^###\s*[*_`]*|[*_`]+$", "", line).strip()
                        subtitle = re.sub(r"\(\d{4}\+?\)\s*$", "", subtitle).strip()
                        break
        except Exception:
            subtitle = ""

    if subtitle:
        cleaned = re.sub(
            r"\b(Araştırma Raporu|Araştırma Monografı|Monografı|Raporu|İleri)\b",
            "",
            subtitle,
            flags=re.IGNORECASE,
        )
        parts = [p.strip(" ,&-:;") for p in re.split(r"[,&/|]+", cleaned)]
        for p in parts:
            if p and len(p) >= 3 and p not in tags:
                tags.append(p)

    if not tags:
        words = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü0-9\-]+", title)
        for w in words:
            wl = w.lower()
            if len(w) >= 4 and wl not in STOPWORDS and w not in tags:
                tags.append(w)
            if len(tags) >= 4:
                break

    if not tags and dept_name:
        tags.append(dept_name)

    return tags[:4]


def build_explorer_payload(raw_index: list) -> dict:
    """Transform raw curriculum_index entries into a normalized, deterministic payload."""
    sorted_raw = sorted(raw_index, key=lambda x: (x.get("container", ""), x.get("slug", "")))

    containers_map = {}
    disciplines = []
    monographs = []
    course_modules = []

    total_tiers = 0
    full_tier_disciplines = 0
    for item in sorted_raw:
        c_key = item.get("container", "")
        c_title = item.get("container_title", c_key)
        slug = item.get("slug", "")
        name = item.get("name", slug)
        path = item.get("path", f"{c_key}/{slug}")
        tiers = sorted(item.get("tiers", []), key=lambda t: t.get("code", ""))
        tier_count = int(item.get("tier_count", len(tiers)))
        total_tiers += tier_count

        clean_tiers = []
        dept_course_modules = 0
        covered_tier_codes = set()
        for t in tiers:
            t_code = t.get("code", "")
            t_label = t.get("label", "")
            raw_files = t.get("files", [])
            clean_files = sorted(
                [
                    {
                        "filename": f.get("filename", ""),
                        "path": f.get("path", ""),
                        "title": f.get("title", f.get("filename", "")),
                    }
                    for f in raw_files
                ],
                key=lambda f: f["filename"],
            )
            for f in clean_files:
                fname = f["filename"]
                if fname.endswith(".md") and fname.lower() != "readme.md":
                    covered_tier_codes.add(t_code)
                    if not fname.startswith("arastirma_"):
                        dept_course_modules += 1
                        course_modules.append(
                            {
                                "container": c_key,
                                "container_title": c_title,
                                "discipline_name": name,
                                "discipline_slug": slug,
                                "filename": fname,
                                "path": f["path"],
                                "tier": t_code,
                                "tier_label": t_label,
                                "title": f["title"],
                            }
                        )
            clean_tiers.append(
                {
                    "code": t_code,
                    "dir": t.get("dir", ""),
                    "files": clean_files,
                    "label": t_label,
                    "path": t.get("path", ""),
                }
            )

        is_full_tier = bool(item.get("is_full_tier")) or (len(covered_tier_codes) == 7)
        if is_full_tier:
            full_tier_disciplines += 1

        raw_papers = sorted(
            item.get("research_papers", []),
            key=lambda p: (p.get("tier", ""), p.get("filename", "")),
        )
        clean_papers = []
        for p in raw_papers:
            p_title = p.get("title", p.get("filename", ""))
            p_path = p.get("path", "")
            p_tier = p.get("tier", "04")
            p_filename = p.get("filename", "")
            focus_tags = extract_monograph_focus_tags(p_path, p_title, name)
            paper_obj = {
                "container": c_key,
                "container_title": c_title,
                "discipline_name": name,
                "discipline_slug": slug,
                "filename": p_filename,
                "focus_tags": focus_tags,
                "path": p_path,
                "tier": p_tier,
                "title": p_title,
            }
            clean_papers.append(paper_obj)
            monographs.append(paper_obj)

        if c_key not in containers_map:
            containers_map[c_key] = {
                "course_module_count": 0,
                "dept_count": 0,
                "key": c_key,
                "monograph_count": 0,
                "tier_count": 0,
                "title": c_title,
            }
        containers_map[c_key]["dept_count"] += 1
        containers_map[c_key]["tier_count"] += tier_count
        containers_map[c_key]["monograph_count"] += len(clean_papers)
        containers_map[c_key]["course_module_count"] += dept_course_modules

        disciplines.append(
            {
                "container": c_key,
                "container_title": c_title,
                "course_module_count": dept_course_modules,
                "is_full_tier": is_full_tier,
                "name": name,
                "path": path,
                "research_papers": clean_papers,
                "slug": slug,
                "tier_count": tier_count,
                "tiers": clean_tiers,
                "tokens": sorted(set(item.get("tokens", []))),
            }
        )

    containers = []
    for idx, c_key in enumerate(sorted(containers_map.keys())):
        c_obj = containers_map[c_key]
        c_obj["color"] = CONTAINER_PALETTE[idx % len(CONTAINER_PALETTE)]
        c_obj["index"] = idx
        containers.append(c_obj)

    monographs.sort(key=lambda m: (m["container"], m["discipline_slug"], m["title"]))
    for idx, m in enumerate(monographs, 1):
        m["id"] = f"M{idx:02d}"

    course_modules.sort(
        key=lambda cm: (cm["container"], cm["discipline_slug"], cm["tier"], cm["filename"])
    )
    for idx, cm in enumerate(course_modules, 1):
        cm["id"] = f"D{idx:03d}"

    slug_lookup = {d["slug"] for d in disciplines}
    tracks = []
    for t in POLYMATH_TRACKS:
        valid_slugs = [s for s in t["slugs"] if s in slug_lookup]
        tracks.append(
            {
                "accent": t["accent"],
                "id": t["id"],
                "order": t["order"],
                "slugs": valid_slugs,
                "subtitle": t["subtitle"],
                "title": t["title"],
            }
        )

    return {
        "containers": containers,
        "course_modules": course_modules,
        "disciplines": disciplines,
        "monographs": monographs,
        "repo_url": REPO_URL,
        "stats": {
            "containers": len(containers),
            "course_modules": len(course_modules),
            "disciplines": len(disciplines),
            "full_tier_disciplines": full_tier_disciplines,
            "modules": total_tiers,
            "monographs": len(monographs),
            "tracks": len(tracks),
        },
        "tracks": tracks,
    }


def safe_json_for_html(data: dict) -> str:
    """Serialize sorted JSON safely for embedding inside an HTML <script> tag."""
    raw = json.dumps(data, ensure_ascii=False, sort_keys=True)
    return (
        raw.replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>UAOS v5.5 — İnteraktif Bilgi Grafiği &amp; Müfredat Gezgini</title>
  <style>
    :root {
      --bg-void: #070b14;
      --bg-obsidian: #0e1525;
      --bg-panel: #141d33;
      --bg-panel-hover: #1a2540;
      --cyan: #12d6df;
      --cyan-soft: rgba(18, 214, 223, 0.14);
      --gold: #d4af37;
      --gold-soft: rgba(212, 175, 55, 0.16);
      --text-primary: #eef2ff;
      --text-secondary: #a5b4d0;
      --text-muted: #6e7fa0;
      --border-hairline: rgba(148, 163, 184, 0.14);
      --border-cyan: rgba(18, 214, 223, 0.28);
      --border-gold: rgba(212, 175, 55, 0.36);
      --font-serif: Georgia, Cambria, "Times New Roman", Times, serif;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      --font-mono: "Cascadia Code", "Fira Code", Consolas, "Liberation Mono", Menlo, monospace;
      --radius-sm: 6px;
      --radius-md: 10px;
      --radius-lg: 14px;
      --shadow-deep: 0 18px 48px rgba(2, 6, 18, 0.65);
    }

    *, *::before, *::after {
      box-sizing: border-box;
    }

    html, body {
      margin: 0;
      padding: 0;
      height: 100%;
      background-color: var(--bg-void);
      color: var(--text-primary);
      font-family: var(--font-sans);
      font-size: 14px;
      line-height: 1.5;
      -webkit-font-smoothing: antialiased;
    }

    a {
      color: var(--cyan);
      text-decoration: none;
    }
    a:hover {
      text-decoration: underline;
    }

    /* Scrollbars */
    ::-webkit-scrollbar {
      width: 7px;
      height: 7px;
    }
    ::-webkit-scrollbar-track {
      background: var(--bg-void);
    }
    ::-webkit-scrollbar-thumb {
      background: rgba(148, 163, 184, 0.24);
      border-radius: 99px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: rgba(18, 214, 223, 0.45);
    }

    .app-shell {
      display: flex;
      flex-direction: column;
      height: 100vh;
      overflow: hidden;
      background:
        radial-gradient(ellipse at 18% 0%, rgba(18, 214, 223, 0.08), transparent 46%),
        radial-gradient(ellipse at 85% 8%, rgba(212, 175, 55, 0.07), transparent 44%),
        var(--bg-void);
    }

    /* Header */
    .topbar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px 20px;
      padding: 12px 20px;
      background: rgba(14, 21, 37, 0.92);
      border-bottom: 1px solid var(--border-hairline);
      backdrop-filter: blur(10px);
      z-index: 30;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }

    .brand-emblem {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      display: grid;
      place-items: center;
      background: linear-gradient(135deg, rgba(18, 214, 223, 0.18), rgba(212, 175, 55, 0.18));
      border: 1px solid var(--border-gold);
      font-size: 19px;
      flex-shrink: 0;
      box-shadow: 0 0 20px rgba(18, 214, 223, 0.12);
    }

    .brand-title {
      font-family: var(--font-serif);
      font-size: 1.15rem;
      font-weight: 700;
      letter-spacing: 0.02em;
      color: var(--text-primary);
      margin: 0;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .brand-title span {
      color: var(--gold);
    }

    .brand-subtitle {
      font-size: 0.76rem;
      color: var(--text-secondary);
      margin: 1px 0 0;
      letter-spacing: 0.03em;
    }

    .kpi-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
    }

    .kpi-pill {
      display: flex;
      flex-direction: column;
      padding: 5px 12px;
      background: var(--bg-panel);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-md);
      min-width: 84px;
    }

    .kpi-pill.gold {
      border-color: var(--border-gold);
      background: linear-gradient(180deg, rgba(212, 175, 55, 0.11), rgba(20, 29, 51, 0.95));
    }

    .kpi-pill.cyan {
      border-color: var(--border-cyan);
    }

    .kpi-value {
      font-family: var(--font-mono);
      font-size: 1.02rem;
      font-weight: 700;
      color: var(--cyan);
      line-height: 1.15;
    }

    .kpi-pill.gold .kpi-value {
      color: var(--gold);
    }

    .kpi-label {
      font-size: 0.67rem;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-muted);
    }

    /* Controls Strip */
    .controls-strip {
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding: 10px 20px;
      background: rgba(14, 21, 37, 0.72);
      border-bottom: 1px solid var(--border-hairline);
      z-index: 25;
    }

    .controls-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .tabs {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .tab-btn {
      appearance: none;
      border: 1px solid var(--border-hairline);
      background: var(--bg-panel);
      color: var(--text-secondary);
      padding: 7px 13px;
      border-radius: var(--radius-sm);
      font-size: 0.84rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.16s ease;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .tab-btn:hover {
      background: var(--bg-panel-hover);
      color: var(--text-primary);
      border-color: var(--border-cyan);
    }

    .tab-btn.active {
      background: linear-gradient(135deg, rgba(18, 214, 223, 0.18), rgba(20, 29, 51, 0.96));
      color: var(--cyan);
      border-color: var(--cyan);
      box-shadow: 0 0 16px rgba(18, 214, 223, 0.14);
    }

    .search-cluster {
      display: flex;
      align-items: center;
      gap: 8px;
      flex: 1 1 280px;
      max-width: 480px;
    }

    .search-box {
      position: relative;
      flex: 1;
      display: flex;
      align-items: center;
    }

    .search-icon {
      position: absolute;
      left: 11px;
      color: var(--text-muted);
      pointer-events: none;
      font-size: 0.9rem;
    }

    .search-input {
      width: 100%;
      background: var(--bg-void);
      color: var(--text-primary);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-sm);
      padding: 7px 34px 7px 32px;
      font-size: 0.86rem;
      outline: none;
      transition: border-color 0.16s ease, box-shadow 0.16s ease;
    }

    .search-input:focus {
      border-color: var(--cyan);
      box-shadow: 0 0 0 3px rgba(18, 214, 223, 0.12);
    }

    .search-input::placeholder {
      color: var(--text-muted);
    }

    .search-clear {
      position: absolute;
      right: 7px;
      background: transparent;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 1rem;
      line-height: 1;
      padding: 2px 5px;
      display: none;
    }
    .search-clear.visible {
      display: inline-block;
    }
    .search-clear:hover {
      color: var(--text-primary);
    }

    .match-badge {
      font-family: var(--font-mono);
      font-size: 0.74rem;
      color: var(--text-secondary);
      background: var(--bg-panel);
      border: 1px solid var(--border-hairline);
      padding: 5px 9px;
      border-radius: var(--radius-sm);
      white-space: nowrap;
    }

    .drawer-toggle-btn {
      appearance: none;
      background: var(--bg-panel);
      border: 1px solid var(--border-hairline);
      color: var(--text-secondary);
      padding: 6px 11px;
      border-radius: var(--radius-sm);
      font-size: 0.8rem;
      cursor: pointer;
      white-space: nowrap;
    }
    .drawer-toggle-btn:hover {
      border-color: var(--gold);
      color: var(--gold);
    }

    /* Faculty Filter Pills */
    .faculty-pills {
      display: flex;
      gap: 6px;
      overflow-x: auto;
      padding-bottom: 2px;
      scrollbar-width: thin;
    }

    .faculty-pill {
      appearance: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 10px;
      border-radius: 99px;
      border: 1px solid var(--border-hairline);
      background: rgba(20, 29, 51, 0.75);
      color: var(--text-secondary);
      font-size: 0.75rem;
      white-space: nowrap;
      cursor: pointer;
      transition: all 0.14s ease;
    }

    .faculty-pill:hover {
      border-color: rgba(255, 255, 255, 0.28);
      color: var(--text-primary);
    }

    .faculty-pill.active {
      background: rgba(18, 214, 223, 0.16);
      border-color: var(--cyan);
      color: var(--text-primary);
      font-weight: 600;
    }

    .pill-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      flex-shrink: 0;
    }

    .pill-count {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      color: var(--text-muted);
    }

    /* Main Workspace Layout */
    .workspace {
      flex: 1;
      display: flex;
      min-height: 0;
      position: relative;
      overflow: hidden;
    }

    .stage {
      flex: 1;
      min-width: 0;
      min-height: 0;
      position: relative;
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }

    .view-panel {
      display: none;
      flex: 1;
      min-height: 0;
      overflow-y: auto;
      padding: 20px;
    }

    .view-panel.active {
      display: block;
    }

    .view-panel.graph-panel {
      padding: 0;
      overflow: hidden;
      position: relative;
    }
    .view-panel.graph-panel.active {
      display: flex;
      flex-direction: column;
    }

    /* Canvas Graph */
    #graph-canvas {
      width: 100%;
      height: 100%;
      display: block;
      cursor: grab;
      touch-action: none;
    }
    #graph-canvas:active {
      cursor: grabbing;
    }

    .graph-hud-top {
      position: absolute;
      top: 12px;
      left: 12px;
      right: 12px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
      pointer-events: none;
      z-index: 10;
    }

    .track-overlay-bar {
      pointer-events: auto;
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
      max-width: 760px;
      background: rgba(7, 11, 20, 0.82);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-md);
      padding: 6px 8px;
      backdrop-filter: blur(8px);
    }

    .track-chip {
      appearance: none;
      border: 1px solid var(--border-hairline);
      background: rgba(20, 29, 51, 0.85);
      color: var(--text-secondary);
      font-size: 0.72rem;
      padding: 4px 9px;
      border-radius: 99px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      transition: all 0.15s ease;
    }
    .track-chip:hover {
      border-color: var(--gold);
      color: var(--text-primary);
    }
    .track-chip.active {
      background: var(--gold-soft);
      border-color: var(--gold);
      color: #fde68a;
      font-weight: 600;
      box-shadow: 0 0 12px rgba(212, 175, 55, 0.25);
    }

    .graph-zoom-controls {
      pointer-events: auto;
      display: flex;
      gap: 5px;
      background: rgba(7, 11, 20, 0.84);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-md);
      padding: 5px;
      backdrop-filter: blur(8px);
    }

    .icon-btn {
      appearance: none;
      border: 1px solid var(--border-hairline);
      background: var(--bg-panel);
      color: var(--text-primary);
      min-width: 30px;
      height: 30px;
      padding: 0 9px;
      border-radius: var(--radius-sm);
      font-family: var(--font-mono);
      font-size: 0.82rem;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
    }
    .icon-btn:hover {
      border-color: var(--cyan);
      color: var(--cyan);
    }
    .icon-btn.active {
      border-color: var(--gold);
      color: var(--gold);
      background: var(--gold-soft);
    }

    .graph-hud-bottom {
      position: absolute;
      left: 12px;
      right: 12px;
      bottom: 12px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-end;
      gap: 10px;
      pointer-events: none;
      z-index: 10;
    }

    .graph-legend {
      pointer-events: auto;
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      padding: 6px 12px;
      background: rgba(7, 11, 20, 0.84);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-md);
      font-size: 0.72rem;
      color: var(--text-secondary);
      backdrop-filter: blur(8px);
    }

    .legend-item {
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .legend-dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      display: inline-block;
    }

    .track-banner {
      pointer-events: auto;
      max-width: 520px;
      background: rgba(14, 21, 37, 0.92);
      border: 1px solid var(--border-gold);
      border-radius: var(--radius-md);
      padding: 8px 12px;
      font-size: 0.78rem;
      display: none;
      box-shadow: var(--shadow-deep);
    }
    .track-banner.visible {
      display: block;
    }
    .track-banner-title {
      color: var(--gold);
      font-weight: 700;
      margin-bottom: 3px;
    }

    .graph-tooltip {
      position: absolute;
      pointer-events: none;
      background: rgba(7, 11, 20, 0.96);
      border: 1px solid var(--border-cyan);
      border-radius: var(--radius-sm);
      padding: 8px 11px;
      font-size: 0.77rem;
      color: var(--text-primary);
      max-width: 280px;
      z-index: 40;
      display: none;
      box-shadow: var(--shadow-deep);
    }

    /* Right Inspector Drawer */
    .inspector {
      width: 390px;
      flex-shrink: 0;
      background: var(--bg-obsidian);
      border-left: 1px solid var(--border-hairline);
      display: flex;
      flex-direction: column;
      min-height: 0;
      z-index: 28;
      transition: width 0.18s ease, transform 0.2s ease;
    }

    .inspector.collapsed {
      width: 0;
      border-left: none;
      overflow: hidden;
    }

    .inspector-header {
      padding: 14px 16px;
      border-bottom: 1px solid var(--border-hairline);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      background: rgba(20, 29, 51, 0.55);
    }

    .inspector-kicker {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--gold);
    }

    .inspector-body {
      flex: 1;
      overflow-y: auto;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .inspector-title {
      font-family: var(--font-serif);
      font-size: 1.2rem;
      margin: 0;
      color: var(--text-primary);
      line-height: 1.3;
    }

    .inspector-slug {
      font-family: var(--font-mono);
      font-size: 0.74rem;
      color: var(--cyan);
      background: var(--cyan-soft);
      border: 1px solid var(--border-cyan);
      padding: 2px 8px;
      border-radius: 4px;
      display: inline-block;
      margin-top: 6px;
    }

    .action-row {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .btn-link {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 6px 11px;
      border-radius: var(--radius-sm);
      font-size: 0.77rem;
      font-weight: 600;
      border: 1px solid var(--border-hairline);
      background: var(--bg-panel);
      color: var(--text-primary);
      cursor: pointer;
      text-decoration: none;
    }
    .btn-link:hover {
      border-color: var(--cyan);
      color: var(--cyan);
      text-decoration: none;
    }
    .btn-link.gold {
      border-color: var(--border-gold);
      color: #fde68a;
      background: var(--gold-soft);
    }
    .btn-link.gold:hover {
      border-color: var(--gold);
      color: #fff;
    }

    .section-card {
      background: var(--bg-panel);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-md);
      padding: 12px;
    }

    .section-card h4 {
      margin: 0 0 10px;
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-secondary);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .tier-list {
      display: flex;
      flex-direction: column;
      gap: 7px;
    }

    .tier-item {
      padding: 8px 10px;
      border-radius: var(--radius-sm);
      background: rgba(7, 11, 20, 0.65);
      border: 1px solid var(--border-hairline);
    }

    .tier-item-head {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .tier-code {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      color: var(--cyan);
      background: var(--cyan-soft);
      padding: 2px 6px;
      border-radius: 4px;
    }

    .tier-label {
      font-size: 0.8rem;
      font-weight: 600;
      color: var(--text-primary);
    }

    .tier-dir {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      color: var(--text-muted);
      margin-top: 3px;
      word-break: break-all;
    }

    .tier-files {
      margin-top: 6px;
      padding-top: 6px;
      border-top: 1px dashed var(--border-hairline);
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .tier-file-link {
      font-size: 0.74rem;
      color: var(--gold);
      display: inline-flex;
      align-items: center;
      gap: 5px;
      word-break: break-word;
    }

    /* Matrix View */
    .matrix-toolbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 16px;
    }

    .matrix-grid {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .faculty-accordion {
      background: var(--bg-obsidian);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-md);
      overflow: hidden;
    }

    .faculty-acc-head {
      width: 100%;
      appearance: none;
      border: none;
      background: var(--bg-panel);
      color: var(--text-primary);
      padding: 12px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      cursor: pointer;
      text-align: left;
    }
    .faculty-acc-head:hover {
      background: var(--bg-panel-hover);
    }

    .faculty-acc-left {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .faculty-acc-title {
      font-family: var(--font-serif);
      font-size: 1rem;
      font-weight: 700;
    }

    .faculty-acc-meta {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-shrink: 0;
      font-family: var(--font-mono);
      font-size: 0.74rem;
      color: var(--text-secondary);
    }

    .dept-card-grid {
      padding: 14px;
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
      gap: 10px;
      border-top: 1px solid var(--border-hairline);
    }

    .dept-card {
      background: rgba(7, 11, 20, 0.72);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-sm);
      padding: 10px 12px;
      cursor: pointer;
      transition: all 0.14s ease;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 8px;
    }
    .dept-card:hover {
      border-color: var(--cyan);
      background: var(--bg-panel);
      transform: translateY(-1px);
    }
    .dept-card.has-monograph {
      border-color: rgba(212, 175, 55, 0.35);
    }
    .dept-card.selected {
      border-color: var(--cyan);
      box-shadow: 0 0 0 1px var(--cyan);
    }

    .dept-card-name {
      font-weight: 600;
      font-size: 0.87rem;
      color: var(--text-primary);
    }

    .dept-card-foot {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      font-family: var(--font-mono);
      font-size: 0.69rem;
      color: var(--text-muted);
    }

    .badge-gold {
      background: var(--gold-soft);
      border: 1px solid var(--border-gold);
      color: #fde68a;
      padding: 1px 6px;
      border-radius: 99px;
      font-size: 0.68rem;
      font-family: var(--font-mono);
    }

    .badge-cyan {
      background: var(--cyan-soft);
      border: 1px solid var(--border-cyan);
      color: var(--cyan);
      padding: 1px 6px;
      border-radius: 99px;
      font-size: 0.68rem;
      font-family: var(--font-mono);
    }

    /* Monographs View */
    .monograph-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 14px;
    }

    .monograph-card {
      background: var(--bg-obsidian);
      border: 1px solid var(--border-gold);
      border-radius: var(--radius-md);
      padding: 15px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 11px;
      transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .monograph-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 10px 30px rgba(212, 175, 55, 0.12);
    }

    .module-card {
      background: var(--bg-obsidian);
      border: 1px solid var(--border-cyan);
      border-radius: var(--radius-md);
      padding: 15px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 11px;
      transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .module-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 10px 30px rgba(18, 214, 223, 0.12);
    }

    .tier-filter-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-bottom: 14px;
    }

    .tier-file-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .tier-file-link.module-link {
      color: #a5f3fc;
    }

    .monograph-title {
      font-family: var(--font-serif);
      font-size: 1.02rem;
      font-weight: 700;
      color: var(--text-primary);
      margin: 4px 0 0;
      line-height: 1.35;
    }

    .tag-row {
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
    }

    .tag-chip {
      font-size: 0.7rem;
      color: var(--text-secondary);
      background: var(--bg-panel);
      border: 1px solid var(--border-hairline);
      padding: 2px 7px;
      border-radius: 4px;
    }

    /* Polymath Tracks View */
    .tracks-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(420px, 1fr));
      gap: 16px;
    }

    .track-card {
      background: var(--bg-obsidian);
      border: 1px solid var(--border-hairline);
      border-radius: var(--radius-lg);
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .track-card-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
    }

    .track-card-title {
      font-family: var(--font-serif);
      font-size: 1.12rem;
      margin: 4px 0;
      color: var(--text-primary);
    }

    .track-chain {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 7px;
    }

    .chain-node-btn {
      appearance: none;
      border: 1px solid var(--border-hairline);
      background: var(--bg-panel);
      color: var(--text-primary);
      padding: 6px 10px;
      border-radius: var(--radius-sm);
      font-size: 0.78rem;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.14s ease;
    }
    .chain-node-btn:hover {
      border-color: var(--gold);
      color: #fde68a;
      background: var(--gold-soft);
    }
    .chain-step {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      color: var(--gold);
    }
    .chain-arrow {
      color: var(--text-muted);
      font-size: 0.85rem;
    }

    .empty-state {
      padding: 40px 20px;
      text-align: center;
      color: var(--text-muted);
      border: 1px dashed var(--border-hairline);
      border-radius: var(--radius-md);
      background: rgba(14, 21, 37, 0.5);
    }

    /* Responsive */
    @media (max-width: 1040px) {
      .inspector {
        position: fixed;
        top: 0;
        right: 0;
        bottom: 0;
        width: min(92vw, 390px);
        box-shadow: var(--shadow-deep);
      }
      .inspector.collapsed {
        transform: translateX(100%);
        width: min(92vw, 390px);
      }
      .tracks-grid {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 640px) {
      .topbar {
        padding: 10px 14px;
      }
      .controls-strip {
        padding: 8px 14px;
      }
      .kpi-pill {
        min-width: 68px;
        padding: 4px 8px;
      }
      .monograph-grid {
        grid-template-columns: 1fr;
      }
    }
  </style>
</head>
<body>
  <div class="app-shell">
    <header class="topbar">
      <div class="brand">
        <div class="brand-emblem" aria-hidden="true">🌌</div>
        <div>
          <h1 class="brand-title"><span>UAOS v5.5</span> — İnteraktif Bilgi Grafiği &amp; Müfredat Gezgini</h1>
          <p class="brand-subtitle">Evrensel Akademik İşletim Sistemi • Çevrimdışı Takımyıldız Atlası &amp; 00–06 Kademe Matrisi</p>
        </div>
      </div>
      <div class="kpi-bar" id="kpi-bar"></div>
    </header>

    <section class="controls-strip">
      <div class="controls-row">
        <nav class="tabs" role="tablist" aria-label="Görünüm Sekmeleri">
          <button class="tab-btn active" data-tab="graph" role="tab" aria-selected="true">🌌 Bilgi Grafiği</button>
          <button class="tab-btn" data-tab="matrix" role="tab" aria-selected="false">📚 Disiplin Matrisi</button>
          <button class="tab-btn" data-tab="monographs" role="tab" aria-selected="false">🔬 Araştırma Monografları</button>
          <button class="tab-btn" data-tab="modules" role="tab" aria-selected="false">📘 Ders Modülleri</button>
          <button class="tab-btn" data-tab="tracks" role="tab" aria-selected="false">🛤️ Polimatik Rotalar</button>
        </nav>

        <div class="search-cluster">
          <div class="search-box">
            <span class="search-icon" aria-hidden="true">🔍</span>
            <input id="search-input" class="search-input" type="search" placeholder="Disiplin, fakülte veya monograf ara... (Kısayol: /)" autocomplete="off" />
            <button id="search-clear" class="search-clear" type="button" title="Aramayı Temizle">×</button>
          </div>
          <span id="match-badge" class="match-badge"></span>
          <button id="drawer-toggle" class="drawer-toggle-btn" type="button">🧭 Müfettiş</button>
        </div>
      </div>
      <div class="faculty-pills" id="faculty-pills" aria-label="Fakülte Filtreleri"></div>
    </section>

    <main class="workspace">
      <div class="stage">
        <!-- TAB 1: CONSTELLATION GRAPH -->
        <section id="panel-graph" class="view-panel graph-panel active">
          <div class="graph-hud-top">
            <div class="track-overlay-bar" id="graph-track-bar" aria-label="Polimatik Rota Katmanları"></div>
            <div class="graph-zoom-controls">
              <button id="btn-monograph-halo" class="icon-btn active" type="button" title="Monograflı Disiplinleri Vurgula">✦ Monograf</button>
              <button id="btn-zoom-in" class="icon-btn" type="button" title="Yakınlaştır">+</button>
              <button id="btn-zoom-out" class="icon-btn" type="button" title="Uzaklaştır">−</button>
              <button id="btn-zoom-reset" class="icon-btn" type="button" title="Görünümü Sıfırla">Sıfırla</button>
            </div>
          </div>

          <canvas id="graph-canvas"></canvas>
          <div id="graph-tooltip" class="graph-tooltip"></div>

          <div class="graph-hud-bottom">
            <div class="graph-legend">
              <span class="legend-item"><span class="legend-dot" style="background:#eef2ff; box-shadow:0 0 8px #12d6df"></span> UAOS Core</span>
              <span class="legend-item"><span class="legend-dot" style="background:#12d6df"></span> Fakülte Merkezi (21)</span>
              <span class="legend-item"><span class="legend-dot" style="background:#6e7fa0"></span> Disiplin Yıldızı</span>
              <span class="legend-item"><span class="legend-dot" style="background:#d4af37; box-shadow:0 0 8px #d4af37"></span> Monograflı Disiplin</span>
              <span class="legend-item"><span class="legend-dot" style="background:transparent; border:2px solid #12d6df"></span> 7/7 Tam Müfredat</span>
              <span class="legend-item"><span style="color:#d4af37;font-weight:700">━━</span> Polimatik Rota</span>
            </div>
            <div id="track-banner" class="track-banner"></div>
          </div>
        </section>

        <!-- TAB 2: DISCIPLINE MATRIX -->
        <section id="panel-matrix" class="view-panel"></section>

        <!-- TAB 3: RESEARCH MONOGRAPHS -->
        <section id="panel-monographs" class="view-panel"></section>

        <!-- TAB 4: COURSE MODULES -->
        <section id="panel-modules" class="view-panel"></section>

        <!-- TAB 5: POLYMATH TRACKS -->
        <section id="panel-tracks" class="view-panel"></section>
      </div>

      <!-- RIGHT INSPECTOR DRAWER -->
      <aside id="inspector" class="inspector" aria-label="Akademik Müfettiş Çekmecesi">
        <div class="inspector-header">
          <div>
            <div class="inspector-kicker">Akademik Müfettiş</div>
          </div>
          <button id="inspector-close" class="icon-btn" type="button" title="Paneli Kapat">✕</button>
        </div>
        <div id="inspector-body" class="inspector-body"></div>
      </aside>
    </main>
  </div>

  <script id="uaos-data" type="application/json">__CURRICULUM_JSON__</script>
  <script>
    (function () {
      "use strict";

      const DATA = JSON.parse(document.getElementById("uaos-data").textContent);

      // Turkish-safe normalization (matches search_curriculum.py semantics)
      function normalizeTR(str) {
        if (!str) return "";
        return String(str)
          .replace(/[ıİI]/g, "i")
          .replace(/[ğĞ]/g, "g")
          .replace(/[üÜ]/g, "u")
          .replace(/[şŞ]/g, "s")
          .replace(/[öÖ]/g, "o")
          .replace(/[çÇ]/g, "c")
          .toLowerCase();
      }

      function escapeHtml(str) {
        return String(str || "")
          .replace(/&/g, "&amp;")
          .replace(/</g, "&lt;")
          .replace(/>/g, "&gt;")
          .replace(/"/g, "&quot;")
          .replace(/'/g, "&#39;");
      }

      // Deterministic PRNG (Mulberry32) for fixed starfield coordinates
      function createRng(seed) {
        let t = seed >>> 0;
        return function () {
          t += 0x6d2b79f5;
          let r = Math.imul(t ^ (t >>> 15), 1 | t);
          r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
          return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
        };
      }

      // Lookup maps
      const containerByKey = Object.create(null);
      DATA.containers.forEach((c) => {
        containerByKey[c.key] = c;
      });

      const disciplineBySlug = Object.create(null);
      const disciplinesByContainer = Object.create(null);
      DATA.disciplines.forEach((d) => {
        d._norm = normalizeTR(
          [
            d.name,
            d.slug,
            d.container,
            d.container_title,
            ...(d.tokens || []),
            ...(d.research_papers || []).map((p) => p.title + " " + (p.focus_tags || []).join(" ")),
            ...(d.tiers || []).flatMap((t) => (t.files || []).map((f) => f.title || f.filename)),
          ].join(" ")
        );
        disciplineBySlug[d.slug] = d;
        if (!disciplinesByContainer[d.container]) disciplinesByContainer[d.container] = [];
        disciplinesByContainer[d.container].push(d);
      });

      const tracksBySlug = Object.create(null);
      DATA.tracks.forEach((tr) => {
        tr.slugs.forEach((s, idx) => {
          if (!tracksBySlug[s]) tracksBySlug[s] = [];
          tracksBySlug[s].push({ track: tr, step: idx + 1 });
        });
      });

      DATA.monographs.forEach((m) => {
        m._norm = normalizeTR(
          [m.id, m.title, m.discipline_name, m.discipline_slug, m.container_title, ...(m.focus_tags || [])].join(" ")
        );
      });

      (DATA.course_modules || []).forEach((cm) => {
        cm._norm = normalizeTR(
          [cm.id, cm.title, cm.filename, cm.tier, cm.tier_label, cm.discipline_name, cm.discipline_slug, cm.container_title].join(" ")
        );
      });

      // Application State
      const state = {
        activeTab: "graph",
        searchQuery: "",
        searchNorm: "",
        selectedFaculty: "all",
        selectedTier: "all",
        onlyFullTier: false,
        activeTrackId: null,
        selectedNodeId: "core",
        highlightMonographs: true,
        openAccordions: Object.create(null),
        drawerOpen: window.innerWidth > 1040,
      };

      // Open first 3 containers by default in Matrix view
      DATA.containers.slice(0, 3).forEach((c) => {
        state.openAccordions[c.key] = true;
      });

      // DOM refs
      const kpiBar = document.getElementById("kpi-bar");
      const facultyPillsEl = document.getElementById("faculty-pills");
      const searchInput = document.getElementById("search-input");
      const searchClear = document.getElementById("search-clear");
      const matchBadge = document.getElementById("match-badge");
      const drawerToggle = document.getElementById("drawer-toggle");
      const inspectorEl = document.getElementById("inspector");
      const inspectorBody = document.getElementById("inspector-body");
      const inspectorClose = document.getElementById("inspector-close");
      const graphTrackBar = document.getElementById("graph-track-bar");
      const trackBanner = document.getElementById("track-banner");
      const tooltipEl = document.getElementById("graph-tooltip");
      const canvas = document.getElementById("graph-canvas");
      const ctx = canvas.getContext("2d");

      // Render KPI Bar
      function renderKPIs() {
        const items = [
          { value: DATA.stats.containers, label: "Konteyner", cls: "cyan" },
          { value: DATA.stats.disciplines, label: "Disiplin", cls: "cyan" },
          { value: DATA.stats.modules, label: "Kademe", cls: "" },
          { value: DATA.stats.course_modules || 0, label: "Ders Modülü", cls: "cyan" },
          { value: DATA.stats.monographs, label: "Monograf", cls: "gold" },
          { value: DATA.stats.tracks, label: "Polimatik Rota", cls: "gold" },
        ];
        kpiBar.innerHTML = items
          .map(
            (k) => `
          <div class="kpi-pill ${k.cls}">
            <span class="kpi-value">${escapeHtml(k.value)}</span>
            <span class="kpi-label">${escapeHtml(k.label)}</span>
          </div>`
          )
          .join("");
      }

      // Render Faculty Pills
      function renderFacultyPills() {
        const allActive = state.selectedFaculty === "all" ? "active" : "";
        let html = `<button class="faculty-pill ${allActive}" data-faculty="all">
          <span class="pill-dot" style="background: var(--cyan)"></span>
          <span>Tümü</span>
          <span class="pill-count">${DATA.stats.disciplines}</span>
        </button>`;

        DATA.containers.forEach((c) => {
          const isActive = state.selectedFaculty === c.key ? "active" : "";
          const shortTitle = c.title.replace(/^[^\w\u00C0-\u024F]+\s*/, "");
          html += `<button class="faculty-pill ${isActive}" data-faculty="${escapeHtml(c.key)}" title="${escapeHtml(c.title)}">
            <span class="pill-dot" style="background:${escapeHtml(c.color)}"></span>
            <span>${escapeHtml(shortTitle)}</span>
            <span class="pill-count">${c.dept_count}</span>
          </button>`;
        });
        facultyPillsEl.innerHTML = html;
      }

      function matchesDiscipline(d) {
        if (state.selectedFaculty !== "all" && d.container !== state.selectedFaculty) {
          return false;
        }
        if (!state.searchNorm) return true;
        const terms = state.searchNorm.split(/\s+/).filter(Boolean);
        return terms.every((t) => d._norm.includes(t));
      }

      function matchesMonograph(m) {
        if (state.selectedFaculty !== "all" && m.container !== state.selectedFaculty) {
          return false;
        }
        if (!state.searchNorm) return true;
        const terms = state.searchNorm.split(/\s+/).filter(Boolean);
        return terms.every((t) => m._norm.includes(t));
      }

      function matchesCourseModule(cm) {
        if (state.selectedFaculty !== "all" && cm.container !== state.selectedFaculty) {
          return false;
        }
        if (state.selectedTier !== "all" && cm.tier !== state.selectedTier) {
          return false;
        }
        if (!state.searchNorm) return true;
        const terms = state.searchNorm.split(/\s+/).filter(Boolean);
        return terms.every((t) => cm._norm.includes(t));
      }

      function getFilteredDisciplines() {
        return DATA.disciplines.filter(matchesDiscipline);
      }

      function updateMatchBadge() {
        const count = getFilteredDisciplines().length;
        matchBadge.textContent = `${count} / ${DATA.stats.disciplines} disiplin`;
      }

      // ------------------------------------------------------------------
      // 100% DETERMINISTIC CONSTELLATION GRAPH LAYOUT (Polar / Radial)
      // ------------------------------------------------------------------
      const graphNodes = [];
      const graphEdges = [];
      const nodeById = Object.create(null);

      // Deterministic starfield background
      const bgStars = (function () {
        const rng = createRng(0x55414f53);
        const stars = [];
        for (let i = 0; i < 240; i++) {
          stars.push({
            x: (rng() - 0.5) * 2600,
            y: (rng() - 0.5) * 2600,
            r: 0.6 + rng() * 1.4,
            a: 0.14 + rng() * 0.42,
          });
        }
        return stars;
      })();

      function buildGraphGeometry() {
        graphNodes.length = 0;
        graphEdges.length = 0;

        const coreNode = {
          id: "core",
          type: "core",
          x: 0,
          y: 0,
          radius: 30,
          color: "#eef2ff",
          label: "UAOS Core",
        };
        graphNodes.push(coreNode);
        nodeById["core"] = coreNode;

        // Allocate angular sectors proportional to container size (deterministic)
        const totalWeight = DATA.containers.reduce((acc, c) => acc + Math.max(c.dept_count, 7), 0);
        let cursorAngle = -Math.PI / 2;

        DATA.containers.forEach((c, cIdx) => {
          const weight = Math.max(c.dept_count, 7);
          const span = (weight / totalWeight) * Math.PI * 2;
          const startAngle = cursorAngle;
          const endAngle = cursorAngle + span;
          const midAngle = (startAngle + endAngle) / 2;
          cursorAngle = endAngle;

          // Stagger hub radius slightly on alternating containers for label clarity
          const hubOrbit = 250 + (cIdx % 2) * 34;
          const hubX = Math.cos(midAngle) * hubOrbit;
          const hubY = Math.sin(midAngle) * hubOrbit;
          const hubRadius = Math.max(12, Math.min(23, 9 + Math.sqrt(c.dept_count) * 1.9));

          const hubId = `container:${c.key}`;
          const hubNode = {
            id: hubId,
            type: "container",
            container: c,
            x: hubX,
            y: hubY,
            angle: midAngle,
            radius: hubRadius,
            color: c.color,
            label: c.title.replace(/^[^\w\u00C0-\u024F]+\s*/, ""),
          };
          graphNodes.push(hubNode);
          nodeById[hubId] = hubNode;

          graphEdges.push({
            from: coreNode,
            to: hubNode,
            kind: "core-hub",
            color: c.color,
          });

          // Arrange disciplines inside container's angular sector across radial sub-rings
          const depts = disciplinesByContainer[c.key] || [];
          const ringCount = depts.length <= 6 ? 1 : depts.length <= 16 ? 2 : depts.length <= 30 ? 3 : 4;
          const padAngle = Math.min(span * 0.14, 0.055);
          const usableSpan = Math.max(0.04, span - padAngle * 2);

          depts.forEach((d, dIdx) => {
            const ringIdx = dIdx % ringCount;
            const posInRing = Math.floor(dIdx / ringCount);
            const itemsInRing = Math.ceil((depts.length - ringIdx) / ringCount);

            const tAngle = itemsInRing === 1 ? 0.5 : (posInRing + 0.5) / itemsInRing;
            const ringJitterAngle = ((ringIdx % 2 === 0 ? 1 : -1) * usableSpan) / Math.max(itemsInRing * 3.5, 10);
            const angle = startAngle + padAngle + tAngle * usableSpan + ringJitterAngle;

            const rBase = ringCount === 1 ? 520 : 420 + (ringIdx / Math.max(1, ringCount - 1)) * 340;
            const rFine = ((dIdx * 37) % 5) * 10 - 20;
            const dist = rBase + rFine;

            const hasMono = (d.research_papers || []).length > 0;
            const dId = `dept:${d.slug}`;
            const dNode = {
              id: dId,
              type: "discipline",
              discipline: d,
              container: c,
              x: Math.cos(angle) * dist,
              y: Math.sin(angle) * dist,
              angle: angle,
              radius: hasMono ? 8.2 : 5.2,
              color: c.color,
              hasMonograph: hasMono,
              isFullTier: Boolean(d.is_full_tier),
              label: d.name,
            };
            graphNodes.push(dNode);
            nodeById[dId] = dNode;

            graphEdges.push({
              from: hubNode,
              to: dNode,
              kind: "hub-dept",
              color: c.color,
            });
          });
        });
      }

      buildGraphGeometry();

      // Camera state
      const camera = {
        x: 0,
        y: 0,
        scale: 0.48,
        minScale: 0.18,
        maxScale: 3.4,
      };

      let hoveredNode = null;
      let isDragging = false;
      let dragMoved = false;
      let dragStartX = 0;
      let dragStartY = 0;
      let camStartX = 0;
      let camStartY = 0;
      let canvasWidth = 800;
      let canvasHeight = 600;

      function fitGraphToViewport() {
        const minDim = Math.min(canvasWidth, canvasHeight);
        camera.x = 0;
        camera.y = 0;
        camera.scale = Math.max(0.24, Math.min(0.75, minDim / 1720));
        drawGraph();
      }

      function focusNodeInGraph(nodeId) {
        const node = nodeById[nodeId];
        if (!node) return;
        camera.x = -node.x;
        camera.y = -node.y;
        camera.scale = node.type === "core" ? 0.52 : node.type === "container" ? 0.85 : 1.35;
        drawGraph();
      }

      function screenToWorld(sx, sy) {
        return {
          x: (sx - canvasWidth / 2) / camera.scale - camera.x,
          y: (sy - canvasHeight / 2) / camera.scale - camera.y,
        };
      }

      function worldToScreen(wx, wy) {
        return {
          x: (wx + camera.x) * camera.scale + canvasWidth / 2,
          y: (wy + camera.y) * camera.scale + canvasHeight / 2,
        };
      }

      function findNodeAtScreen(sx, sy) {
        const w = screenToWorld(sx, sy);
        const hitPad = 8 / camera.scale;
        for (let i = graphNodes.length - 1; i >= 0; i--) {
          const n = graphNodes[i];
          const dx = w.x - n.x;
          const dy = w.y - n.y;
          const r = n.radius + hitPad;
          if (dx * dx + dy * dy <= r * r) {
            return n;
          }
        }
        return null;
      }

      function getActiveTrack() {
        if (!state.activeTrackId) return null;
        return DATA.tracks.find((t) => t.id === state.activeTrackId) || null;
      }

      function drawGraph() {
        if (!canvasWidth || !canvasHeight) return;
        const dpr = window.devicePixelRatio || 1;
        ctx.save();
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        // Cosmic obsidian background
        ctx.fillStyle = "#070b14";
        ctx.fillRect(0, 0, canvasWidth, canvasHeight);

        const radGrad = ctx.createRadialGradient(
          canvasWidth / 2,
          canvasHeight / 2,
          20,
          canvasWidth / 2,
          canvasHeight / 2,
          Math.max(canvasWidth, canvasHeight) * 0.72
        );
        radGrad.addColorStop(0, "rgba(18, 214, 223, 0.08)");
        radGrad.addColorStop(0.5, "rgba(20, 29, 51, 0.25)");
        radGrad.addColorStop(1, "rgba(7, 11, 20, 0)");
        ctx.fillStyle = radGrad;
        ctx.fillRect(0, 0, canvasWidth, canvasHeight);

        ctx.translate(canvasWidth / 2, canvasHeight / 2);
        ctx.scale(camera.scale, camera.scale);
        ctx.translate(camera.x, camera.y);

        // Background starfield
        for (let i = 0; i < bgStars.length; i++) {
          const st = bgStars[i];
          ctx.fillStyle = `rgba(203, 213, 225, ${st.a})`;
          ctx.beginPath();
          ctx.arc(st.x, st.y, st.r, 0, Math.PI * 2);
          ctx.fill();
        }

        // Subtle orbital astrolabe guide rings
        const ringRadii = [265, 420, 590, 760];
        ctx.lineWidth = 1 / camera.scale;
        ringRadii.forEach((rr, idx) => {
          ctx.strokeStyle = idx === 0 ? "rgba(18, 214, 223, 0.14)" : "rgba(148, 163, 184, 0.07)";
          ctx.beginPath();
          ctx.arc(0, 0, rr, 0, Math.PI * 2);
          ctx.stroke();
        });

        const hasFilter = state.selectedFaculty !== "all" || Boolean(state.searchNorm);
        const activeTrack = getActiveTrack();
        const trackSlugOrder = Object.create(null);
        if (activeTrack) {
          activeTrack.slugs.forEach((s, idx) => {
            trackSlugOrder[s] = idx + 1;
          });
        }

        const matchedDeptSlugs = new Set();
        const matchedContainers = new Set();
        DATA.disciplines.forEach((d) => {
          if (matchesDiscipline(d)) {
            matchedDeptSlugs.add(d.slug);
            matchedContainers.add(d.container);
          }
        });

        // Draw structural edges
        graphEdges.forEach((e) => {
          let alpha = e.kind === "core-hub" ? 0.28 : 0.14;
          if (hasFilter) {
            const toMatch =
              e.to.type === "container"
                ? matchedContainers.has(e.to.container.key)
                : matchedDeptSlugs.has(e.to.discipline.slug);
            alpha = toMatch ? 0.42 : 0.03;
          }
          if (activeTrack && e.kind === "hub-dept") {
            alpha = trackSlugOrder[e.to.discipline.slug] ? 0.4 : 0.04;
          }
          if (
            state.selectedNodeId === e.to.id ||
            state.selectedNodeId === e.from.id
          ) {
            alpha = Math.max(alpha, 0.65);
          }

          ctx.strokeStyle = e.color;
          ctx.globalAlpha = alpha;
          ctx.lineWidth = (e.kind === "core-hub" ? 1.5 : 0.9) / Math.max(0.5, camera.scale * 0.85);
          ctx.beginPath();
          ctx.moveTo(e.from.x, e.from.y);
          ctx.lineTo(e.to.x, e.to.y);
          ctx.stroke();
        });
        ctx.globalAlpha = 1;

        // Draw Polymath Track constellation path overlay
        if (activeTrack && activeTrack.slugs.length > 1) {
          const trackNodes = activeTrack.slugs
            .map((s) => nodeById[`dept:${s}`])
            .filter(Boolean);

          if (trackNodes.length > 1) {
            // Outer glow path
            ctx.save();
            ctx.strokeStyle = "rgba(212, 175, 55, 0.28)";
            ctx.lineWidth = 8 / camera.scale;
            ctx.lineCap = "round";
            ctx.lineJoin = "round";
            ctx.beginPath();
            trackNodes.forEach((n, idx) => {
              if (idx === 0) ctx.moveTo(n.x, n.y);
              else ctx.lineTo(n.x, n.y);
            });
            ctx.stroke();

            // Inner crisp golden path
            ctx.strokeStyle = "#d4af37";
            ctx.lineWidth = 2.6 / camera.scale;
            ctx.setLineDash([8 / camera.scale, 5 / camera.scale]);
            ctx.beginPath();
            trackNodes.forEach((n, idx) => {
              if (idx === 0) ctx.moveTo(n.x, n.y);
              else ctx.lineTo(n.x, n.y);
            });
            ctx.stroke();
            ctx.restore();
          }
        }

        // Draw Nodes
        graphNodes.forEach((n) => {
          let dimmed = false;
          let inTrackStep = 0;

          if (n.type === "container") {
            if (hasFilter && !matchedContainers.has(n.container.key)) dimmed = true;
          } else if (n.type === "discipline") {
            if (hasFilter && !matchedDeptSlugs.has(n.discipline.slug)) dimmed = true;
            if (activeTrack) {
              inTrackStep = trackSlugOrder[n.discipline.slug] || 0;
              if (!inTrackStep) dimmed = true;
            }
          }

          const isSelected = state.selectedNodeId === n.id;
          const isHovered = hoveredNode && hoveredNode.id === n.id;

          ctx.save();
          ctx.globalAlpha = dimmed ? 0.14 : 1;

          // Golden halo for monograph disciplines or track nodes
          if ((n.hasMonograph && state.highlightMonographs) || inTrackStep) {
            const haloR = n.radius + (inTrackStep ? 9 : 6);
            const g = ctx.createRadialGradient(n.x, n.y, n.radius * 0.6, n.x, n.y, haloR * 1.6);
            g.addColorStop(0, "rgba(212, 175, 55, 0.65)");
            g.addColorStop(1, "rgba(212, 175, 55, 0)");
            ctx.fillStyle = g;
            ctx.beginPath();
            ctx.arc(n.x, n.y, haloR * 1.6, 0, Math.PI * 2);
            ctx.fill();

            ctx.strokeStyle = "#d4af37";
            ctx.lineWidth = (inTrackStep ? 2.2 : 1.4) / Math.max(0.65, camera.scale);
            ctx.beginPath();
            ctx.arc(n.x, n.y, n.radius + 3.5, 0, Math.PI * 2);
            ctx.stroke();
          }

          // Subtle cyan outer ring for 7/7 full-tier flagship stars
          if (n.isFullTier) {
            ctx.strokeStyle = "rgba(18, 214, 223, 0.72)";
            ctx.lineWidth = 1.2 / Math.max(0.65, camera.scale);
            ctx.beginPath();
            ctx.arc(n.x, n.y, n.radius + 5.8, 0, Math.PI * 2);
            ctx.stroke();
          }

          // Selection / Hover Ring
          if (isSelected || isHovered) {
            ctx.strokeStyle = isSelected ? "#12d6df" : "#eef2ff";
            ctx.lineWidth = 2.4 / Math.max(0.65, camera.scale);
            ctx.beginPath();
            ctx.arc(n.x, n.y, n.radius + 6, 0, Math.PI * 2);
            ctx.stroke();
          }

          // Node body
          if (n.type === "core") {
            const cg = ctx.createRadialGradient(0, 0, 4, 0, 0, n.radius * 1.8);
            cg.addColorStop(0, "#ffffff");
            cg.addColorStop(0.5, "#12d6df");
            cg.addColorStop(1, "rgba(18, 214, 223, 0)");
            ctx.fillStyle = cg;
            ctx.beginPath();
            ctx.arc(0, 0, n.radius * 1.8, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#0e1525";
            ctx.strokeStyle = "#12d6df";
            ctx.lineWidth = 2.5;
            ctx.beginPath();
            ctx.arc(0, 0, n.radius, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();
          } else {
            ctx.fillStyle = n.hasMonograph && state.highlightMonographs ? "#f5d76e" : n.color;
            ctx.beginPath();
            ctx.arc(n.x, n.y, n.radius, 0, Math.PI * 2);
            ctx.fill();

            if (n.type === "container") {
              ctx.strokeStyle = "#070b14";
              ctx.lineWidth = 2;
              ctx.stroke();
            }
          }

          // Labels
          const fontSize = Math.max(9, Math.min(13, 11 / Math.sqrt(camera.scale)));
          if (n.type === "core") {
            ctx.fillStyle = "#eef2ff";
            ctx.font = `700 ${Math.round(fontSize + 1)}px ${getComputedStyle(document.body).fontFamily}`;
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            ctx.fillText("UAOS", 0, 0);
          } else if (n.type === "container" && camera.scale >= 0.32) {
            ctx.fillStyle = dimmed ? "rgba(238,242,255,0.2)" : "#eef2ff";
            ctx.font = `600 ${Math.round(fontSize)}px sans-serif`;
            ctx.textAlign = "center";
            ctx.textBaseline = "top";
            const shortLbl = n.label.length > 22 ? n.label.slice(0, 20) + "…" : n.label;
            ctx.fillText(shortLbl, n.x, n.y + n.radius + 5);
          } else if (
            n.type === "discipline" &&
            (inTrackStep || isSelected || isHovered || (camera.scale >= 0.92 && !dimmed) || (state.searchNorm && !dimmed && camera.scale >= 0.48))
          ) {
            ctx.fillStyle = inTrackStep ? "#fde68a" : "#e2e8f0";
            ctx.font = `${inTrackStep ? "700" : "500"} ${Math.round(fontSize - 1)}px sans-serif`;
            ctx.textAlign = "center";
            ctx.textBaseline = "top";
            const prefix = inTrackStep ? `${inTrackStep}. ` : "";
            ctx.fillText(prefix + n.label, n.x, n.y + n.radius + 5);
          }

          ctx.restore();
        });

        ctx.restore();
      }

      function resizeCanvas() {
        const panel = document.getElementById("panel-graph");
        const rect = panel.getBoundingClientRect();
        if (!rect.width || !rect.height) return;
        const dpr = window.devicePixelRatio || 1;
        canvasWidth = rect.width;
        canvasHeight = rect.height;
        canvas.width = Math.round(rect.width * dpr);
        canvas.height = Math.round(rect.height * dpr);
        drawGraph();
      }

      // Canvas Pointer & Wheel Events
      canvas.addEventListener("pointerdown", (ev) => {
        isDragging = true;
        dragMoved = false;
        dragStartX = ev.clientX;
        dragStartY = ev.clientY;
        camStartX = camera.x;
        camStartY = camera.y;
        canvas.setPointerCapture(ev.pointerId);
      });

      canvas.addEventListener("pointermove", (ev) => {
        const rect = canvas.getBoundingClientRect();
        const sx = ev.clientX - rect.left;
        const sy = ev.clientY - rect.top;

        if (isDragging) {
          const dx = ev.clientX - dragStartX;
          const dy = ev.clientY - dragStartY;
          if (Math.abs(dx) > 3 || Math.abs(dy) > 3) dragMoved = true;
          camera.x = camStartX + dx / camera.scale;
          camera.y = camStartY + dy / camera.scale;
          tooltipEl.style.display = "none";
          drawGraph();
          return;
        }

        const hit = findNodeAtScreen(sx, sy);
        if (hit !== hoveredNode) {
          hoveredNode = hit;
          drawGraph();
        }
        if (hit) {
          canvas.style.cursor = "pointer";
          let tipHtml = "";
          if (hit.type === "core") {
            tipHtml = `<strong>UAOS Core v5.5</strong><br><span style="color:#a5b4d0">${DATA.stats.containers} Fakülte • ${DATA.stats.disciplines} Disiplin • ${DATA.stats.course_modules || 0} Ders Modülü</span>`;
          } else if (hit.type === "container") {
            tipHtml = `<strong>${escapeHtml(hit.container.title)}</strong><br><span style="color:#a5b4d0">${hit.container.dept_count} Disiplin • ${hit.container.monograph_count} Monograf • ${hit.container.course_module_count || 0} Ders</span>`;
          } else {
            const d = hit.discipline;
            const mc = (d.research_papers || []).length;
            const dc = d.course_module_count || 0;
            tipHtml = `<strong>${escapeHtml(d.name)}</strong><br><span style="color:#a5b4d0">${escapeHtml(d.container_title)}</span><br><span style="color:${mc ? "#d4af37" : "#12d6df"}">${d.tier_count} Kademe${dc ? ` • 📘 ${dc} Ders` : ""}${mc ? ` • 🔬 ${mc} Monograf` : ""}</span>`;
          }
          tooltipEl.innerHTML = tipHtml;
          tooltipEl.style.display = "block";
          tooltipEl.style.left = Math.min(canvasWidth - 290, sx + 14) + "px";
          tooltipEl.style.top = Math.min(canvasHeight - 90, sy + 14) + "px";
        } else {
          canvas.style.cursor = "grab";
          tooltipEl.style.display = "none";
        }
      });

      canvas.addEventListener("pointerup", (ev) => {
        if (!isDragging) return;
        isDragging = false;
        if (!dragMoved) {
          const rect = canvas.getBoundingClientRect();
          const hit = findNodeAtScreen(ev.clientX - rect.left, ev.clientY - rect.top);
          if (hit) {
            selectNode(hit.id, false);
          }
        }
      });

      canvas.addEventListener("pointerleave", () => {
        isDragging = false;
        hoveredNode = null;
        tooltipEl.style.display = "none";
        drawGraph();
      });

      canvas.addEventListener(
        "wheel",
        (ev) => {
          ev.preventDefault();
          const rect = canvas.getBoundingClientRect();
          const sx = ev.clientX - rect.left;
          const sy = ev.clientY - rect.top;
          const worldBefore = screenToWorld(sx, sy);

          const factor = ev.deltaY < 0 ? 1.14 : 1 / 1.14;
          camera.scale = Math.max(camera.minScale, Math.min(camera.maxScale, camera.scale * factor));

          const worldAfter = screenToWorld(sx, sy);
          camera.x += worldAfter.x - worldBefore.x;
          camera.y += worldAfter.y - worldBefore.y;
          drawGraph();
        },
        { passive: false }
      );

      document.getElementById("btn-zoom-in").addEventListener("click", () => {
        camera.scale = Math.min(camera.maxScale, camera.scale * 1.25);
        drawGraph();
      });
      document.getElementById("btn-zoom-out").addEventListener("click", () => {
        camera.scale = Math.max(camera.minScale, camera.scale / 1.25);
        drawGraph();
      });
      document.getElementById("btn-zoom-reset").addEventListener("click", fitGraphToViewport);
      document.getElementById("btn-monograph-halo").addEventListener("click", (ev) => {
        state.highlightMonographs = !state.highlightMonographs;
        ev.currentTarget.classList.toggle("active", state.highlightMonographs);
        drawGraph();
      });

      // Render Graph Track Bar & Banner
      function renderGraphTrackBar() {
        graphTrackBar.innerHTML = DATA.tracks
          .map((tr) => {
            const active = state.activeTrackId === tr.id ? "active" : "";
            return `<button class="track-chip ${active}" data-track-id="${escapeHtml(tr.id)}" title="${escapeHtml(tr.subtitle)}">
              <span class="pill-dot" style="background:${escapeHtml(tr.accent)}"></span>
              <span>${tr.order}. ${escapeHtml(tr.title)}</span>
            </button>`;
          })
          .join("");

        const activeTrack = getActiveTrack();
        if (activeTrack) {
          trackBanner.classList.add("visible");
          trackBanner.innerHTML = `
            <div class="track-banner-title">🛤️ Rota ${activeTrack.order}: ${escapeHtml(activeTrack.title)}</div>
            <div style="color:var(--text-secondary)">${escapeHtml(activeTrack.subtitle)}</div>
            <div style="margin-top:5px; font-family:var(--font-mono); font-size:0.7rem; color:var(--gold)">
              ${activeTrack.slugs.map((s, i) => `${i + 1}. ${escapeHtml((disciplineBySlug[s] || {}).name || s)}`).join(" → ")}
            </div>
          `;
        } else {
          trackBanner.classList.remove("visible");
          trackBanner.innerHTML = "";
        }
      }

      function toggleTrackOverlay(trackId, forceOn) {
        if (forceOn) {
          state.activeTrackId = trackId;
        } else {
          state.activeTrackId = state.activeTrackId === trackId ? null : trackId;
        }
        renderGraphTrackBar();
        drawGraph();
      }

      // ------------------------------------------------------------------
      // TAB 2: DISCIPLINE MATRIX
      // ------------------------------------------------------------------
      function renderMatrixView() {
        const panel = document.getElementById("panel-matrix");
        const filtered = getFilteredDisciplines().filter((d) => !state.onlyFullTier || d.is_full_tier);
        const grouped = Object.create(null);
        filtered.forEach((d) => {
          if (!grouped[d.container]) grouped[d.container] = [];
          grouped[d.container].push(d);
        });

        const visibleContainers = DATA.containers.filter((c) => grouped[c.key] && grouped[c.key].length > 0);
        const fullBtnActive = state.onlyFullTier ? "active" : "";

        let html = `
          <div class="matrix-toolbar">
            <div>
              <h2 style="margin:0; font-family:var(--font-serif); font-size:1.25rem;">📚 Disiplin Matrisi</h2>
              <div style="font-size:0.8rem; color:var(--text-secondary)">${visibleContainers.length} Fakülte içinde ${filtered.length} akademik disiplin listeleniyor (${DATA.stats.full_tier_disciplines || 0} adet 7/7 Tam Müfredat).</div>
            </div>
            <div style="display:flex; flex-wrap:wrap; gap:8px;">
              <button class="icon-btn ${fullBtnActive}" id="btn-only-full-tier" type="button">✦ Yalnızca 7/7 Tam Müfredat</button>
              <button class="icon-btn" id="btn-expand-all" type="button">Tümünü Aç</button>
              <button class="icon-btn" id="btn-collapse-all" type="button">Tümünü Kapat</button>
            </div>
          </div>
        `;

        if (!visibleContainers.length) {
          html += `<div class="empty-state">Arama veya fakülte filtresiyle eşleşen disiplin bulunamadı.</div>`;
          panel.innerHTML = html;
          return;
        }

        html += `<div class="matrix-grid">`;
        visibleContainers.forEach((c) => {
          const depts = grouped[c.key];
          const isOpen = Boolean(state.searchNorm) || state.selectedFaculty !== "all" || state.onlyFullTier || Boolean(state.openAccordions[c.key]);
          const monoTotal = depts.reduce((acc, d) => acc + (d.research_papers || []).length, 0);
          const modTotal = depts.reduce((acc, d) => acc + (d.course_module_count || 0), 0);

          html += `
            <div class="faculty-accordion">
              <button class="faculty-acc-head" data-acc-toggle="${escapeHtml(c.key)}" type="button">
                <span class="faculty-acc-left">
                  <span class="pill-dot" style="background:${escapeHtml(c.color)}; width:11px; height:11px;"></span>
                  <span class="faculty-acc-title">${escapeHtml(c.title)}</span>
                </span>
                <span class="faculty-acc-meta">
                  <span>${depts.length} Disiplin</span>
                  ${modTotal ? `<span class="badge-cyan">📘 ${modTotal}</span>` : ""}
                  ${monoTotal ? `<span class="badge-gold">🔬 ${monoTotal}</span>` : ""}
                  <span>${isOpen ? "▾" : "▸"}</span>
                </span>
              </button>
          `;

          if (isOpen) {
            html += `<div class="dept-card-grid">`;
            depts.forEach((d) => {
              const mc = (d.research_papers || []).length;
              const dc = d.course_module_count || 0;
              const isSelected = state.selectedNodeId === `dept:${d.slug}` ? "selected" : "";
              const badges = [
                dc ? `<span class="badge-cyan">📘 ${dc} Ders</span>` : "",
                mc ? `<span class="badge-gold">🔬 ${mc}</span>` : "",
              ].filter(Boolean).join(" ");
              html += `
                <div class="dept-card ${mc ? "has-monograph" : ""} ${isSelected}" data-select-node="dept:${escapeHtml(d.slug)}">
                  <div class="dept-card-name">${escapeHtml(d.name)}</div>
                  <div class="dept-card-foot">
                    <span>${d.is_full_tier ? "✦ 7/7 Tam" : `${d.tier_count} Kademe`}</span>
                    <span>${badges || `<span style="color:var(--text-muted)">00–06</span>`}</span>
                  </div>
                </div>
              `;
            });
            html += `</div>`;
          }
          html += `</div>`;
        });
        html += `</div>`;

        panel.innerHTML = html;
      }

      // ------------------------------------------------------------------
      // TAB 3: RESEARCH MONOGRAPHS
      // ------------------------------------------------------------------
      function renderMonographsView() {
        const panel = document.getElementById("panel-monographs");
        const filtered = DATA.monographs.filter(matchesMonograph);

        let html = `
          <div class="matrix-toolbar">
            <div>
              <h2 style="margin:0; font-family:var(--font-serif); font-size:1.25rem;">🔬 İleri Araştırma Monografları</h2>
              <div style="font-size:0.8rem; color:var(--text-secondary)">Kademe 04 bünyesindeki ${filtered.length} / ${DATA.stats.monographs} derin bilimsel monograf.</div>
            </div>
          </div>
        `;

        if (!filtered.length) {
          html += `<div class="empty-state">Seçili kriterlere uygun araştırma monografı bulunamadı.</div>`;
          panel.innerHTML = html;
          return;
        }

        html += `<div class="monograph-grid">`;
        filtered.forEach((m) => {
          const cont = containerByKey[m.container];
          const color = cont ? cont.color : "#d4af37";
          const localHref = `../${m.path}`;
          const ghHref = `${DATA.repo_url}/blob/main/${m.path}`;
          const tags = (m.focus_tags || []).map((t) => `<span class="tag-chip">${escapeHtml(t)}</span>`).join("");

          html += `
            <article class="monograph-card">
              <div>
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                  <span class="badge-gold">${escapeHtml(m.id)} • Kademe ${escapeHtml(m.tier)}</span>
                  <span style="font-size:0.74rem; color:${escapeHtml(color)}; font-weight:600;">${escapeHtml(m.discipline_name)}</span>
                </div>
                <h3 class="monograph-title">${escapeHtml(m.title)}</h3>
                <div style="font-size:0.75rem; color:var(--text-muted); margin-top:4px;">${escapeHtml(m.container_title)}</div>
              </div>
              <div class="tag-row">${tags}</div>
              <div class="action-row">
                <a class="btn-link gold" href="${escapeHtml(localHref)}" target="_blank" rel="noopener">📄 Yerel Oku</a>
                <a class="btn-link" href="${escapeHtml(ghHref)}" target="_blank" rel="noopener">🔗 GitHub</a>
                <button class="btn-link" type="button" data-select-node="dept:${escapeHtml(m.discipline_slug)}">🧭 Disiplini İncele</button>
              </div>
            </article>
          `;
        });
        html += `</div>`;

        panel.innerHTML = html;
      }

      // ------------------------------------------------------------------
      // TAB 4: COURSE MODULES
      // ------------------------------------------------------------------
      function renderModulesView() {
        const panel = document.getElementById("panel-modules");
        const allModules = DATA.course_modules || [];
        const filtered = allModules.filter(matchesCourseModule);
        const tierButtons = [
          { code: "all", label: "Tümü" },
          { code: "00", label: "00 Hazırlık" },
          { code: "01", label: "01 Temel" },
          { code: "02", label: "02 Alan" },
          { code: "03", label: "03 İleri" },
          { code: "05", label: "05 Lisansüstü" },
          { code: "06", label: "06 Sertifikasyon" },
        ];

        let html = `
          <div class="matrix-toolbar">
            <div>
              <h2 style="margin:0; font-family:var(--font-serif); font-size:1.25rem;">📘 Kademe Ders ve Uygulama Modülleri</h2>
              <div style="font-size:0.8rem; color:var(--text-secondary)">${DATA.stats.full_tier_disciplines || 0} amiral disiplinde 00–06 kademeleri kapsayan ${filtered.length} / ${allModules.length} ders modülü.</div>
            </div>
          </div>
          <div class="tier-filter-bar" aria-label="Kademe Filtresi">
            ${tierButtons
              .map(
                (tb) => `<button class="faculty-pill ${state.selectedTier === tb.code ? "active" : ""}" data-tier-filter="${escapeHtml(tb.code)}" type="button">${escapeHtml(tb.label)}</button>`
              )
              .join("")}
          </div>
        `;

        if (!filtered.length) {
          html += `<div class="empty-state">Seçili kriterlere uygun ders modülü bulunamadı.</div>`;
          panel.innerHTML = html;
          return;
        }

        html += `<div class="monograph-grid">`;
        filtered.forEach((cm) => {
          const cont = containerByKey[cm.container];
          const color = cont ? cont.color : "#12d6df";
          const localHref = `../${cm.path}`;
          const ghHref = `${DATA.repo_url}/blob/main/${cm.path}`;

          html += `
            <article class="module-card">
              <div>
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                  <span class="badge-cyan">${escapeHtml(cm.id)} • Kademe ${escapeHtml(cm.tier)}</span>
                  <span style="font-size:0.74rem; color:${escapeHtml(color)}; font-weight:600;">${escapeHtml(cm.discipline_name)}</span>
                </div>
                <h3 class="monograph-title">${escapeHtml(cm.title)}</h3>
                <div style="font-size:0.75rem; color:var(--text-muted); margin-top:4px;">${escapeHtml(cm.tier_label)} • ${escapeHtml(cm.container_title)}</div>
              </div>
              <div class="action-row">
                <a class="btn-link gold" href="${escapeHtml(localHref)}" target="_blank" rel="noopener">📄 Yerel Oku</a>
                <a class="btn-link" href="${escapeHtml(ghHref)}" target="_blank" rel="noopener">🔗 GitHub</a>
                <button class="btn-link" type="button" data-select-node="dept:${escapeHtml(cm.discipline_slug)}">🧭 Disiplini İncele</button>
              </div>
            </article>
          `;
        });
        html += `</div>`;

        panel.innerHTML = html;
      }

      // ------------------------------------------------------------------
      // TAB 5: POLYMATHIC TRACKS
      // ------------------------------------------------------------------
      function renderTracksView() {
        const panel = document.getElementById("panel-tracks");
        let html = `
          <div class="matrix-toolbar">
            <div>
              <h2 style="margin:0; font-family:var(--font-serif); font-size:1.25rem;">🛤️ Disiplinlerarası Polimatik Rotalar</h2>
              <div style="font-size:0.8rem; color:var(--text-secondary)">Birbirini besleyen fakülteler arasında 6 stratejik öğrenme takımyıldızı. Herhangi bir adıma tıklayarak grafikte ve müfettişte açın.</div>
            </div>
          </div>
          <div class="tracks-grid">
        `;

        DATA.tracks.forEach((tr) => {
          const monoCount = tr.slugs.reduce((acc, s) => {
            const d = disciplineBySlug[s];
            return acc + (d ? (d.research_papers || []).length : 0);
          }, 0);

          const chainHtml = tr.slugs
            .map((s, idx) => {
              const d = disciplineBySlug[s];
              const label = d ? d.name : s;
              const hasMono = d && (d.research_papers || []).length > 0;
              const arrow = idx < tr.slugs.length - 1 ? `<span class="chain-arrow">→</span>` : "";
              return `<button class="chain-node-btn" type="button" data-jump-track="${escapeHtml(tr.id)}" data-jump-slug="${escapeHtml(s)}">
                <span class="chain-step">0${idx + 1}</span>
                <span>${escapeHtml(label)}</span>
                ${hasMono ? `<span style="color:var(--gold)">✦</span>` : ""}
              </button>${arrow}`;
            })
            .join("");

          html += `
            <article class="track-card" style="border-top: 3px solid ${escapeHtml(tr.accent)}">
              <div class="track-card-head">
                <div>
                  <span class="badge-cyan">Rota 0${tr.order} • ${tr.slugs.length} Disiplin</span>
                  ${monoCount ? `<span class="badge-gold" style="margin-left:6px;">🔬 ${monoCount} Monograf</span>` : ""}
                  <h3 class="track-card-title">${escapeHtml(tr.title)}</h3>
                </div>
                <button class="btn-link gold" type="button" data-show-track="${escapeHtml(tr.id)}">🌌 Grafikte Göster</button>
              </div>
              <p style="margin:0; font-size:0.83rem; color:var(--text-secondary);">${escapeHtml(tr.subtitle)}</p>
              <div class="track-chain">${chainHtml}</div>
            </article>
          `;
        });

        html += `</div>`;
        panel.innerHTML = html;
      }

      // ------------------------------------------------------------------
      // RIGHT INSPECTOR DRAWER
      // ------------------------------------------------------------------
      function renderInspector() {
        const nodeId = state.selectedNodeId || "core";

        if (nodeId.startsWith("dept:")) {
          const slug = nodeId.slice(5);
          const d = disciplineBySlug[slug];
          if (d) {
            const cont = containerByKey[d.container];
            const color = cont ? cont.color : "#12d6df";
            const localReadme = `../${d.path}/README.md`;
            const ghTree = `${DATA.repo_url}/tree/main/${d.path}`;
            const memberTracks = tracksBySlug[d.slug] || [];

            let html = `
              <div>
                <button class="faculty-pill" type="button" data-select-node="container:${escapeHtml(d.container)}" style="margin-bottom:8px;">
                  <span class="pill-dot" style="background:${escapeHtml(color)}"></span>
                  <span>${escapeHtml(d.container_title)}</span>
                </button>
                <h2 class="inspector-title">${escapeHtml(d.name)}</h2>
                <div style="display:flex; flex-wrap:wrap; align-items:center; gap:6px; margin-top:6px;">
                  <span class="inspector-slug" style="margin-top:0;">${escapeHtml(d.path)}</span>
                  ${d.is_full_tier ? `<span class="badge-cyan">✦ 7/7 Tam Müfredat</span>` : ""}
                </div>
              </div>

              <div class="action-row">
                <a class="btn-link gold" href="${escapeHtml(localReadme)}" target="_blank" rel="noopener">📖 README.md</a>
                <a class="btn-link" href="${escapeHtml(ghTree)}" target="_blank" rel="noopener">🌐 GitHub</a>
                <button class="btn-link" type="button" data-focus-graph="${escapeHtml(nodeId)}">🌌 Grafikte Odaklan</button>
              </div>
            `;

            if (memberTracks.length) {
              html += `
                <div class="section-card">
                  <h4>Polimatik Rota Üyeliği <span>${memberTracks.length}</span></h4>
                  <div style="display:flex; flex-direction:column; gap:6px;">
                    ${memberTracks
                      .map(
                        (mt) => `<button class="btn-link" type="button" data-show-track="${escapeHtml(mt.track.id)}" style="justify-content:space-between; width:100%;">
                          <span>🛤️ ${escapeHtml(mt.track.title)}</span>
                          <span class="badge-gold">Adım ${mt.step}</span>
                        </button>`
                      )
                      .join("")}
                  </div>
                </div>
              `;
            }

            if ((d.research_papers || []).length) {
              html += `
                <div class="section-card" style="border-color: var(--border-gold);">
                  <h4>🔬 Araştırma Monografları <span>${d.research_papers.length}</span></h4>
                  <div style="display:flex; flex-direction:column; gap:9px;">
                    ${d.research_papers
                      .map(
                        (rp) => `
                      <div style="padding:8px; border-radius:6px; background:rgba(7,11,20,0.65); border:1px solid var(--border-gold);">
                        <div style="font-weight:600; font-size:0.84rem; color:#fde68a;">${escapeHtml(rp.title)}</div>
                        <div class="tag-row" style="margin:6px 0;">
                          ${(rp.focus_tags || []).map((t) => `<span class="tag-chip">${escapeHtml(t)}</span>`).join("")}
                        </div>
                        <div class="action-row">
                          <a class="btn-link gold" href="../${escapeHtml(rp.path)}" target="_blank" rel="noopener">📄 Yerel Oku</a>
                          <a class="btn-link" href="${escapeHtml(DATA.repo_url)}/blob/main/${escapeHtml(rp.path)}" target="_blank" rel="noopener">🔗 GitHub</a>
                        </div>
                      </div>`
                      )
                      .join("")}
                  </div>
                </div>
              `;
            }

            html += `
              <div class="section-card">
                <h4>00–06 Akademik Kademe Yapısı <span>${d.tier_count} Kademe</span></h4>
                <div class="tier-list">
                  ${(d.tiers || [])
                    .map((t) => {
                      const filesHtml = (t.files || []).length
                        ? `<div class="tier-files">
                            ${t.files
                              .map((f) => {
                                const isMono = String(f.filename || "").startsWith("arastirma_");
                                const icon = isMono ? "🔬" : "📘";
                                const cls = isMono ? "tier-file-link" : "tier-file-link module-link";
                                const label = f.title || f.filename;
                                return `<div class="tier-file-row">
                                  <a class="${cls}" href="../${escapeHtml(f.path)}" target="_blank" rel="noopener">${icon} ${escapeHtml(label)}</a>
                                  <a class="badge-cyan" href="${escapeHtml(DATA.repo_url)}/blob/main/${escapeHtml(f.path)}" target="_blank" rel="noopener" title="GitHub">GH</a>
                                </div>`;
                              })
                              .join("")}
                           </div>`
                        : "";
                      return `
                        <div class="tier-item">
                          <div class="tier-item-head">
                            <span class="tier-code">${escapeHtml(t.code)}</span>
                            <span class="tier-label">${escapeHtml(t.label)}</span>
                          </div>
                          <div class="tier-dir">./${escapeHtml(t.dir)}/</div>
                          ${filesHtml}
                        </div>
                      `;
                    })
                    .join("")}
                </div>
              </div>
            `;

            inspectorBody.innerHTML = html;
            return;
          }
        }

        if (nodeId.startsWith("container:")) {
          const cKey = nodeId.slice(10);
          const c = containerByKey[cKey];
          if (c) {
            const depts = disciplinesByContainer[cKey] || [];
            const localReadme = `../${c.key}/README.md`;
            const ghTree = `${DATA.repo_url}/tree/main/${c.key}`;

            let html = `
              <div>
                <span class="badge-cyan" style="border-color:${escapeHtml(c.color)}; color:${escapeHtml(c.color)}">Fakülte Konteyneri</span>
                <h2 class="inspector-title" style="margin-top:8px;">${escapeHtml(c.title)}</h2>
                <span class="inspector-slug">${escapeHtml(c.key)}</span>
              </div>

              <div class="action-row">
                <a class="btn-link gold" href="${escapeHtml(localReadme)}" target="_blank" rel="noopener">📖 Fakülte README</a>
                <a class="btn-link" href="${escapeHtml(ghTree)}" target="_blank" rel="noopener">🌐 GitHub</a>
                <button class="btn-link" type="button" data-focus-graph="${escapeHtml(nodeId)}">🌌 Odaklan</button>
                <button class="btn-link" type="button" data-filter-faculty="${escapeHtml(c.key)}">🔍 Filtrele</button>
              </div>

              <div class="section-card">
                <h4>Özet Metrikler</h4>
                <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:6px; text-align:center;">
                  <div class="tier-item"><div class="kpi-value">${c.dept_count}</div><div class="kpi-label">Disiplin</div></div>
                  <div class="tier-item"><div class="kpi-value">${c.tier_count}</div><div class="kpi-label">Kademe</div></div>
                  <div class="tier-item"><div class="kpi-value">${c.course_module_count || 0}</div><div class="kpi-label">Ders</div></div>
                  <div class="tier-item"><div class="kpi-value" style="color:var(--gold)">${c.monograph_count}</div><div class="kpi-label">Monograf</div></div>
                </div>
              </div>

              <div class="section-card">
                <h4>Bağlı Disiplinler <span>${depts.length}</span></h4>
                <div class="tier-list">
                  ${depts
                    .map((d) => {
                      const mc = (d.research_papers || []).length;
                      return `<button class="tier-item" type="button" data-select-node="dept:${escapeHtml(d.slug)}" style="text-align:left; cursor:pointer; display:flex; justify-content:space-between; align-items:center; width:100%;">
                        <span class="tier-label">${escapeHtml(d.name)}</span>
                        ${mc ? `<span class="badge-gold">🔬 ${mc}</span>` : `<span style="font-family:var(--font-mono); font-size:0.7rem; color:var(--text-muted)">00–06</span>`}
                      </button>`;
                    })
                    .join("")}
                </div>
              </div>
            `;
            inspectorBody.innerHTML = html;
            return;
          }
        }

        // Default: UAOS Core
        inspectorBody.innerHTML = `
          <div>
            <span class="badge-gold">Merkez Çekirdek</span>
            <h2 class="inspector-title" style="margin-top:8px;">UAOS Core v5.5</h2>
            <p style="font-size:0.83rem; color:var(--text-secondary); margin:6px 0 0;">
              ${DATA.stats.containers} tematik fakülte konteyneri, ${DATA.stats.disciplines} akademik disiplin, ${DATA.stats.modules} yapılandırılmış kademe, ${DATA.stats.course_modules || 0} ders modülü ve ${DATA.stats.monographs} ileri araştırma monografından oluşan evrensel bilgi mimarisi.
            </p>
          </div>

          <div class="action-row">
            <a class="btn-link gold" href="../readme.md" target="_blank" rel="noopener">📖 Ana readme.md</a>
            <a class="btn-link" href="${escapeHtml(DATA.repo_url)}" target="_blank" rel="noopener">🌐 GitHub Deposu</a>
          </div>

          <div class="section-card">
            <h4>Hızlı Kullanım</h4>
            <ul style="margin:0; padding-left:18px; font-size:0.8rem; color:var(--text-secondary); display:flex; flex-direction:column; gap:6px;">
              <li><strong>Bilgi Grafiği:</strong> Sürükleyerek gezinin, tekerlek ile yakınlaşın, altın haleli yıldızlara tıklayın.</li>
              <li><strong>Türkçe Arama:</strong> <code>yapay zeka</code>, <code>kuantum</code>, <code>mimarlik</code> gibi sorgular Türkçe karakter duyarsız çalışır.</li>
              <li><strong>Polimatik Rotalar:</strong> 6 stratejik rotadan birini seçerek disiplinlerarası yolu altın ışıkla izleyin.</li>
            </ul>
          </div>

          <div class="section-card">
            <h4>Öne Çıkan Polimatik Rotalar <span>${DATA.tracks.length}</span></h4>
            <div style="display:flex; flex-direction:column; gap:6px;">
              ${DATA.tracks
                .map(
                  (tr) => `<button class="btn-link" type="button" data-show-track="${escapeHtml(tr.id)}" style="justify-content:space-between; width:100%;">
                    <span>${tr.order}. ${escapeHtml(tr.title)}</span>
                    <span class="pill-dot" style="background:${escapeHtml(tr.accent)}"></span>
                  </button>`
                )
                .join("")}
            </div>
          </div>
        `;
      }

      // ------------------------------------------------------------------
      // NAVIGATION & SELECTION HELPERS
      // ------------------------------------------------------------------
      function switchTab(tabName) {
        state.activeTab = tabName;
        document.querySelectorAll(".tab-btn").forEach((btn) => {
          const active = btn.dataset.tab === tabName;
          btn.classList.toggle("active", active);
          btn.setAttribute("aria-selected", active ? "true" : "false");
        });
        document.querySelectorAll(".view-panel").forEach((panel) => {
          panel.classList.toggle("active", panel.id === `panel-${tabName}`);
        });
        if (tabName === "graph") {
          resizeCanvas();
        } else if (tabName === "matrix") {
          renderMatrixView();
        } else if (tabName === "monographs") {
          renderMonographsView();
        } else if (tabName === "modules") {
          renderModulesView();
        } else if (tabName === "tracks") {
          renderTracksView();
        }
      }

      function setDrawerOpen(open) {
        state.drawerOpen = open;
        inspectorEl.classList.toggle("collapsed", !open);
        setTimeout(() => {
          if (state.activeTab === "graph") resizeCanvas();
        }, 200);
      }

      function selectNode(nodeId, focusCamera) {
        state.selectedNodeId = nodeId;
        setDrawerOpen(true);
        renderInspector();
        if (state.activeTab === "graph") {
          if (focusCamera) focusNodeInGraph(nodeId);
          else drawGraph();
        } else if (state.activeTab === "matrix") {
          renderMatrixView();
        }
      }

      function applyFilters() {
        state.searchNorm = normalizeTR(state.searchQuery.trim());
        searchClear.classList.toggle("visible", state.searchQuery.length > 0);
        updateMatchBadge();
        renderFacultyPills();
        if (state.activeTab === "graph") drawGraph();
        if (state.activeTab === "matrix") renderMatrixView();
        if (state.activeTab === "monographs") renderMonographsView();
        if (state.activeTab === "modules") renderModulesView();
      }

      // ------------------------------------------------------------------
      // GLOBAL EVENT DELEGATION
      // ------------------------------------------------------------------
      document.querySelectorAll(".tab-btn").forEach((btn) => {
        btn.addEventListener("click", () => switchTab(btn.dataset.tab));
      });

      searchInput.addEventListener("input", () => {
        state.searchQuery = searchInput.value;
        applyFilters();
      });

      searchClear.addEventListener("click", () => {
        searchInput.value = "";
        state.searchQuery = "";
        applyFilters();
        searchInput.focus();
      });

      facultyPillsEl.addEventListener("click", (ev) => {
        const pill = ev.target.closest("[data-faculty]");
        if (!pill) return;
        state.selectedFaculty = pill.dataset.faculty;
        applyFilters();
      });

      graphTrackBar.addEventListener("click", (ev) => {
        const chip = ev.target.closest("[data-track-id]");
        if (!chip) return;
        toggleTrackOverlay(chip.dataset.trackId, false);
      });

      drawerToggle.addEventListener("click", () => setDrawerOpen(!state.drawerOpen));
      inspectorClose.addEventListener("click", () => setDrawerOpen(false));

      document.addEventListener("click", (ev) => {
        const accBtn = ev.target.closest("[data-acc-toggle]");
        if (accBtn) {
          const key = accBtn.dataset.accToggle;
          state.openAccordions[key] = !state.openAccordions[key];
          renderMatrixView();
          return;
        }

        if (ev.target.closest("#btn-only-full-tier")) {
          state.onlyFullTier = !state.onlyFullTier;
          renderMatrixView();
          return;
        }
        const tierBtn = ev.target.closest("[data-tier-filter]");
        if (tierBtn) {
          state.selectedTier = tierBtn.dataset.tierFilter;
          renderModulesView();
          return;
        }
        if (ev.target.closest("#btn-expand-all")) {
          DATA.containers.forEach((c) => {
            state.openAccordions[c.key] = true;
          });
          renderMatrixView();
          return;
        }
        if (ev.target.closest("#btn-collapse-all")) {
          DATA.containers.forEach((c) => {
            state.openAccordions[c.key] = false;
          });
          renderMatrixView();
          return;
        }

        const selBtn = ev.target.closest("[data-select-node]");
        if (selBtn) {
          selectNode(selBtn.dataset.selectNode, false);
          return;
        }

        const focusBtn = ev.target.closest("[data-focus-graph]");
        if (focusBtn) {
          const nid = focusBtn.dataset.focusGraph;
          switchTab("graph");
          selectNode(nid, true);
          return;
        }

        const filterFacBtn = ev.target.closest("[data-filter-faculty]");
        if (filterFacBtn) {
          state.selectedFaculty = filterFacBtn.dataset.filterFaculty;
          applyFilters();
          return;
        }

        const showTrackBtn = ev.target.closest("[data-show-track]");
        if (showTrackBtn) {
          const tid = showTrackBtn.dataset.showTrack;
          switchTab("graph");
          toggleTrackOverlay(tid, true);
          fitGraphToViewport();
          return;
        }

        const jumpTrackBtn = ev.target.closest("[data-jump-track]");
        if (jumpTrackBtn) {
          const tid = jumpTrackBtn.dataset.jumpTrack;
          const slug = jumpTrackBtn.dataset.jumpSlug;
          switchTab("graph");
          toggleTrackOverlay(tid, true);
          selectNode(`dept:${slug}`, true);
          return;
        }
      });

      document.addEventListener("keydown", (ev) => {
        if (ev.key === "/" && document.activeElement !== searchInput) {
          ev.preventDefault();
          searchInput.focus();
        } else if (ev.key === "Escape") {
          if (document.activeElement === searchInput && searchInput.value) {
            searchInput.value = "";
            state.searchQuery = "";
            applyFilters();
          } else if (window.innerWidth <= 1040 && state.drawerOpen) {
            setDrawerOpen(false);
          }
        }
      });

      if (typeof ResizeObserver !== "undefined") {
        const ro = new ResizeObserver(() => {
          if (state.activeTab === "graph") resizeCanvas();
        });
        ro.observe(document.getElementById("panel-graph"));
      }
      window.addEventListener("resize", () => {
        if (state.activeTab === "graph") resizeCanvas();
      });

      // Boot
      renderKPIs();
      renderFacultyPills();
      renderGraphTrackBar();
      updateMatchBadge();
      setDrawerOpen(state.drawerOpen);
      renderInspector();
      resizeCanvas();
      fitGraphToViewport();
    })();
  </script>
</body>
</html>
"""


def generate_knowledge_explorer() -> str:
    """Build and write the deterministic offline knowledge explorer at docs/index.html."""
    raw_index = load_curriculum_data()
    payload = build_explorer_payload(raw_index)
    safe_json = safe_json_for_html(payload)
    html_output = HTML_TEMPLATE.replace("__CURRICULUM_JSON__", safe_json)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(html_output)

    stats = payload["stats"]
    print(
        f"[OK] UAOS Bilgi Grafiği üretildi: {OUTPUT_PATH} "
        f"({stats['containers']} Konteyner, {stats['disciplines']} Disiplin, "
        f"{stats['modules']} Modül, {stats['monographs']} Monograf, {stats['tracks']} Rota)"
    )
    return OUTPUT_PATH


if __name__ == "__main__":
    generate_knowledge_explorer()
