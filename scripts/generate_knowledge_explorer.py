#!/usr/bin/env python3
"""
UAOS v5.5 — Flagship Interactive Website & Knowledge Graph Generator
Generates deterministic, zero-dependency HTML5/CSS3/JS portal files under docs/
synthesizing Starlight editorial hero, Quartz reader/⌘K palette, & roadmap.sh tracks.
"""

import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import CONTAINER_META, ROOT_DIR
from generate_english_readme import CONTAINER_EN_META

INDEX_PATH = os.path.join(ROOT_DIR, "assets", "curriculum_index.json")
DOCS_DIR = os.path.join(ROOT_DIR, "docs")
DOCS_ASSETS_DIR = os.path.join(DOCS_DIR, "assets")
TEMPLATES_DIR = os.path.join(SCRIPTS_DIR, "web_templates")
OUTPUT_PATH = os.path.join(DOCS_DIR, "index.html")
REPO_URL = "https://github.com/bahattinyunus/university-courses"

WEB_ASSETS = [
    "uaos_hero_banner.png",
    "uaos_portal_hero_v6.png",
    "uaos_study_sanctuary.png",
    "uaos_constellation_nebula.png",
    "uaos_research_library.png",
    "uaos_discipline_matrix.jpg",
    "uaos_monographs_lab.jpg",
    "uaos_learning_tracks.jpg",
    "uaos_mental_models.jpg",
    "uaos_polymath_pantheon.jpg",
    "uaos_cognitive_leverage.jpg",
    "arat-dynamics-footer.svg",
]

CONTAINER_PALETTE = [
    "#12d6df", "#d4af37", "#7c6cf0", "#34d399", "#f472b6", "#38bdf8", "#fb923c",
    "#a78bfa", "#2dd4bf", "#fbbf24", "#60a5fa", "#e879f9", "#4ade80", "#f87171",
    "#22d3ee", "#c084fc", "#facc15", "#818cf8", "#fb7185", "#a3e635", "#94a3b8",
]

POLYMATH_TRACKS = [
    {
        "id": "track-ai-cognitive",
        "order": 1,
        "title": "Yapay Zeka & Bilişsel Sistemler",
        "subtitle": "Matematiksel temelden sinir-bilgisayar arayüzlerine ve zihin felsefesine uzanan sentez hattı.",
        "accent": "#12d6df",
        "slugs": [
            "matematik", "bilgisayar_muhendisligi", "yapay_zeka_ve_veri_muhendisligi",
            "bci", "psikoloji", "felsefe",
        ],
    },
    {
        "id": "track-space-energy",
        "order": 2,
        "title": "Uzay, Havacılık & İleri Enerji",
        "subtitle": "Temel fizikten itki mühendisliğine, nükleer füzyona ve asteroit madenciliğine uzanan yörünge.",
        "accent": "#38bdf8",
        "slugs": [
            "fizik", "astronomi_ve_uzay_bilimleri", "havacilik_ve_uzay_muhendisligi",
            "kontrol_ve_otomasyon_muhendisligi", "nukleer_enerji_muhendisligi", "uzay_madenciligi_ve_lojistigi",
        ],
    },
    {
        "id": "track-cyber-defense",
        "order": 3,
        "title": "Siber Egemenlik & Stratejik Savunma",
        "subtitle": "Yazılım mimarisinden kuantum kriptografiye, elektronik harbe ve yapay zeka hukukuna savunma kalkanı.",
        "accent": "#f87171",
        "slugs": [
            "yazilim_muhendisligi", "siber_guvenlik_muhendisligi", "kuantum_iletisim_ve_kriptografi",
            "siber_savunma_ve_elektronik_harp", "osint_ileri_seviye", "hukuk_ve_ai_etigi",
        ],
    },
    {
        "id": "track-biotech-longevity",
        "order": 4,
        "title": "Biyoteknoloji & Longevity",
        "subtitle": "Hücresel biyokimyadan genetik mühendisliğe, biyo-hibrit implantlara ve uzun ömür bilimine yaşam ekseni.",
        "accent": "#34d399",
        "slugs": [
            "biyoloji", "kimya", "molekuler_biyoloji_ve_genetik", "biyoinformatik",
            "biyomedikal_muhendisligi", "bio_hacking_ve_longevity", "tip",
        ],
    },
    {
        "id": "track-solopreneur-fintech",
        "order": 5,
        "title": "Solopreneur Kaldıraç & Fintek",
        "subtitle": "Makro iktisat ve algoritmik finanstan merkeziyetsiz protokollere, yüksek odak ve ikna sanatına.",
        "accent": "#d4af37",
        "slugs": [
            "iktisat", "finans_muhendisligi", "fintek_ai", "blokzincir_ve_web3",
            "monk_mode_disiplin_sistemi", "muzakere_ve_ikna_sanati",
        ],
    },
    {
        "id": "track-civilization-aesthetics",
        "order": 6,
        "title": "Medeniyet, Estetik & Mekân",
        "subtitle": "Tarihsel hafızadan ikinci beyin mimarisine, kentsel tasarımdan sanat tarihine uygarlık çizgisi.",
        "accent": "#c084fc",
        "slugs": [
            "tarih", "zihin_mimarisi", "mimarlik", "sehir_ve_bolge_planlama",
            "endustriyel_tasarim", "sanat_tarihi",
        ],
    },
]

MENTAL_MODELS = [
    {"id": 1, "name": "First Principles (İlk İlkeler)", "desc": "Problemi kabullerden değil temel doğa gerçeklerinden sıfırdan kurma.", "en_desc": "Build solutions up from fundamental axioms rather than analogy.", "thinker": "Aristoteles"},
    {"id": 2, "name": "Second-Order Thinking", "desc": "Kararların dolaylı, zincirleme ve uzun vadeli sonuçlarını analiz etme.", "en_desc": "Trace cascading consequences beyond immediate first-order effects.", "thinker": "Howard Marks"},
    {"id": 3, "name": "Inversion (Tersine Çevirme)", "desc": "Başarısızlığa yol açacak hataları haritalayıp sistematik olarak eleme.", "en_desc": "Identify what guarantees failure and systematically avoid it.", "thinker": "Carl Jacobi"},
    {"id": 4, "name": "Systems Thinking", "desc": "Parçaları tekil değil, geri besleme döngüleri ve gecikmelerle anlama.", "en_desc": "Understand components via feedback loops, stocks, and delays.", "thinker": "Donella Meadows"},
    {"id": 5, "name": "Occam's Razor", "desc": "Eşit açıklayıcı güce sahip hipotezlerden en az varsayım içerenini seçme.", "en_desc": "Prefer the hypothesis requiring the fewest unverified assumptions.", "thinker": "William of Ockham"},
    {"id": 6, "name": "Antifragility (Antikırılganlık)", "desc": "Şok, belirsizlik ve stres altında kırılmak yerine güçlenen yapılar kurma.", "en_desc": "Design systems that strengthen under volatility and stress.", "thinker": "Nassim Nicholas Taleb"},
    {"id": 7, "name": "Pareto İlkesi (80/20)", "desc": "Çıktının %80'ini üreten %20'lik yüksek kaldıraç çekirdeğine odaklanma.", "en_desc": "Focus effort on the vital 20% driving 80% of outcomes.", "thinker": "Vilfredo Pareto"},
    {"id": 8, "name": "Circle of Competence", "desc": "Gerçekte bilinen ile bilindiği sanılan arasındaki sınırı dürüstçe çizme.", "en_desc": "Know precisely where genuine mastery ends and conjecture begins.", "thinker": "Richard Feynman"},
    {"id": 9, "name": "Bayesian Updating", "desc": "Yeni kanıtlar geldikçe olasılık tahminlerini sistematik güncelleme.", "en_desc": "Continuously revise prior beliefs as empirical evidence arrives.", "thinker": "Thomas Bayes"},
    {"id": 10, "name": "Game Theory & Nash Dengesi", "desc": "Çok aktörlü stratejik ortamlarda teşvikleri ve dengeyi modelleme.", "en_desc": "Model multi-agent incentives and equilibrium responses.", "thinker": "John von Neumann"},
    {"id": 11, "name": "Entropi & Termodinamik", "desc": "Bakım ve enerji girişi olmayan her sistemin düzensizliğe kaydığını bilme.", "en_desc": "Every unmaintained system drifts toward disorder over time.", "thinker": "Ludwig Boltzmann"},
    {"id": 12, "name": "Lindy Etkisi", "desc": "Yüzyıllardır ayakta kalan fikirlerin gelecekte de kalıcı olma olasılığı.", "en_desc": "Non-perishable ideas that survive centuries endure longest.", "thinker": "Benoit Mandelbrot"},
    {"id": 13, "name": "Harita Bölge Değildir", "desc": "Her model gerçeğin basitleştirilmiş bir temsilidir; sınırları unutulmamalıdır.", "en_desc": "Abstractions simplify reality; never confuse model with terrain.", "thinker": "Alfred Korzybski"},
    {"id": 14, "name": "Chesterton'ın Çiti", "desc": "Bir kuralın neden var olduğunu anlamadan onu yıkmaktan kaçınma.", "en_desc": "Understand why a barrier exists before removing it.", "thinker": "G. K. Chesterton"},
    {"id": 15, "name": "Kaldıraç & Bileşik Etki", "desc": "Kod, medya ve bilginin sıfır marjinal maliyetli üstel büyüme dinamiği.", "en_desc": "Compound code, media, and specific knowledge with zero marginal cost.", "thinker": "Naval Ravikant"},
    {"id": 16, "name": "Yanlışlanabilirlik", "desc": "Bilimsel bir iddianın hangi deneyle çürütülebileceğinin açık olması.", "en_desc": "A claim is scientific only if a conceivable test could refute it.", "thinker": "Karl Popper"},
]

PANTHEON_QUOTES = [
    {"quote": "“Eğer daha uzağı görebildiysem, bu benden önceki devlerin omuzlarında durduğum içindir.”", "author": "Sir Isaac Newton"},
    {"quote": "“Basitlik, en üst düzeydeki gelişmişliktir.”", "author": "Leonardo da Vinci"},
    {"quote": "“Evrenin kitabı matematik dilinde yazılmıştır; onun harfleri üçgenler ve dairelerdir.”", "author": "Galileo Galilei"},
    {"quote": "“İzin gerektirmeyen kaldıraçlar — kod ve medya — siz uyurken bile çalışan ordulardır.”", "author": "Naval Ravikant"},
    {"quote": "“Dış olayları kontrol edemezsin, ama kendi zihnini ve tepkilerini her an kontrol edebilirsin.”", "author": "Marcus Aurelius"},
    {"quote": "“Zihin doldurulacak bir kap değil, tutuşturulacak bir meşaledir.”", "author": "Plutarkhos"},
    {"quote": "“Hayatta en hakiki mürşit ilimdir, fendir.”", "author": "Mustafa Kemal Atatürk"},
    {"quote": "“Bütün bilimler birbirine bağlıdır; biri tam kavranmadan diğeri hakkıyla anlaşılamaz.”", "author": "Roger Bacon"},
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

    import search_curriculum  # type: ignore

    return search_curriculum.build_index()


def _estimate_read_minutes(rel_path: str, byte_size: int = 0) -> int:
    """Estimate reading minutes deterministically from byte size."""
    if byte_size <= 0:
        full_path = os.path.join(ROOT_DIR, rel_path.replace("/", os.sep))
        if os.path.isfile(full_path):
            byte_size = os.path.getsize(full_path)
    return max(4, round(byte_size / 850))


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
            clean_files = sorted(
                [
                    {
                        "filename": f.get("filename", ""),
                        "path": f.get("path", ""),
                        "title": f.get("title", f.get("filename", "")),
                    }
                    for f in t.get("files", [])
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
                                "read_minutes": _estimate_read_minutes(f["path"]),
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
            p_bytes = int(p.get("bytes", 0) or 0)
            focus_tags = extract_monograph_focus_tags(p_path, p_title, name)
            paper_obj = {
                "bytes": p_bytes,
                "container": c_key,
                "container_title": c_title,
                "discipline_name": name,
                "discipline_slug": slug,
                "filename": p_filename,
                "focus_tags": focus_tags,
                "path": p_path,
                "read_minutes": _estimate_read_minutes(p_path, p_bytes),
                "tier": p_tier,
                "title": p_title,
            }
            clean_papers.append(paper_obj)
            monographs.append(paper_obj)

        if c_key not in containers_map:
            tr_meta = CONTAINER_META.get(c_key, {})
            en_meta = CONTAINER_EN_META.get(c_key, {})
            quotes = tr_meta.get("quotes", [])
            containers_map[c_key] = {
                "course_module_count": 0,
                "dept_count": 0,
                "en_short": en_meta.get("short", ""),
                "en_summary": en_meta.get("summary", ""),
                "en_title": en_meta.get("title", c_title),
                "key": c_key,
                "monograph_count": 0,
                "quote": quotes[0] if quotes else "",
                "short_title": tr_meta.get("short_title", c_title),
                "summary": tr_meta.get("summary", ""),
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
        "mental_models": MENTAL_MODELS,
        "monographs": monographs,
        "pantheon_quotes": PANTHEON_QUOTES,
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


def _sync_web_assets() -> int:
    """Mirror curated visual assets from assets/ into docs/assets/ deterministically."""
    os.makedirs(DOCS_ASSETS_DIR, exist_ok=True)
    copied = 0
    for asset_name in WEB_ASSETS:
        src = os.path.join(ROOT_DIR, "assets", asset_name)
        dst = os.path.join(DOCS_ASSETS_DIR, asset_name)
        if not os.path.isfile(src):
            continue
        with open(src, "rb") as sf:
            src_bytes = sf.read()
        write_needed = True
        if os.path.isfile(dst):
            with open(dst, "rb") as df:
                if df.read() == src_bytes:
                    write_needed = False
        if write_needed:
            with open(dst, "wb") as df:
                df.write(src_bytes)
            copied += 1
    return copied


def _write_bytes_if_changed(path: str, data: bytes) -> bool:
    """Write raw bytes deterministically only when missing or content differs."""
    if os.path.isfile(path):
        with open(path, "rb") as fh:
            if fh.read() == data:
                return False
    with open(path, "wb") as fh:
        fh.write(data)
    return True


def _sync_template_subdir(subdir_name: str, ext: str) -> int:
    """Deterministically mirror static sub-assets (styles/*.css, modules/*.js) into docs/."""
    src_dir = os.path.join(TEMPLATES_DIR, subdir_name)
    dst_dir = os.path.join(DOCS_DIR, subdir_name)
    if not os.path.isdir(src_dir):
        return 0
    os.makedirs(dst_dir, exist_ok=True)
    copied = 0
    for filename in sorted(os.listdir(src_dir)):
        if not filename.endswith(ext):
            continue
        src_path = os.path.join(src_dir, filename)
        if not os.path.isfile(src_path):
            continue
        with open(src_path, "rb") as sf:
            src_bytes = sf.read()
        if _write_bytes_if_changed(os.path.join(dst_dir, filename), src_bytes):
            copied += 1
    return copied


def _write_if_changed(path: str, content: str) -> None:
    """Write UTF-8 LF text deterministically only when missing or content differs."""
    existing = None
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            existing = fh.read()
    if existing != content:
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)


def generate_knowledge_explorer() -> str:
    """Build and write the deterministic offline/GitHub Pages web portal under docs/."""
    raw_index = load_curriculum_data()
    payload = build_explorer_payload(raw_index)
    safe_json = safe_json_for_html(payload)

    with open(os.path.join(TEMPLATES_DIR, "index.html"), "r", encoding="utf-8") as fh:
        html_template = fh.read()
    with open(os.path.join(TEMPLATES_DIR, "styles.css"), "r", encoding="utf-8") as fh:
        styles_content = fh.read().replace("\r\n", "\n")
    with open(os.path.join(TEMPLATES_DIR, "app.js"), "r", encoding="utf-8") as fh:
        app_content = fh.read().replace("\r\n", "\n")

    html_output = html_template.replace("\r\n", "\n").replace("__CURRICULUM_JSON__", safe_json)

    os.makedirs(DOCS_DIR, exist_ok=True)
    _sync_web_assets()
    _sync_template_subdir("styles", ".css")
    _sync_template_subdir("modules", ".js")
    _write_if_changed(os.path.join(DOCS_DIR, "styles.css"), styles_content)
    _write_if_changed(os.path.join(DOCS_DIR, "app.js"), app_content)
    _write_if_changed(OUTPUT_PATH, html_output)

    stats = payload["stats"]
    print(
        f"[OK] UAOS Web Portalı üretildi: {OUTPUT_PATH} "
        f"({stats['containers']} Konteyner, {stats['disciplines']} Disiplin, "
        f"{stats['modules']} Kademe, {stats['course_modules']} Ders Modülü, "
        f"{stats['monographs']} Monograf, {stats['tracks']} Rota)"
    )
    return OUTPUT_PATH


if __name__ == "__main__":
    generate_knowledge_explorer()
