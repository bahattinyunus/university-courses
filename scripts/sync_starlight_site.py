#!/usr/bin/env python3
"""
UAOS v5.5 -> Official Astro Starlight Content & Asset Sync Engine.

Generates deterministic, sanitized Starlight documentation pages under
`site/src/content/docs/` and mirrors required artwork into `site/src/assets/`
and `site/public/assets/`.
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

from common_metadata import CANONICAL_CONTAINERS, CONTAINER_META, ROOT_DIR, TIER_NAMES
from generate_english_readme import CONTAINER_EN_META

INDEX_PATH = os.path.join(ROOT_DIR, "assets", "curriculum_index.json")
SITE_DIR = os.path.join(ROOT_DIR, "site")
SITE_DOCS_DIR = os.path.join(SITE_DIR, "src", "content", "docs")
SITE_SRC_ASSETS_DIR = os.path.join(SITE_DIR, "src", "assets")
SITE_PUBLIC_ASSETS_DIR = os.path.join(SITE_DIR, "public", "assets")

REPO_URL = "https://github.com/bahattinyunus/university-courses"
RAW_BASE_URL = "https://raw.githubusercontent.com/bahattinyunus/university-courses/main"
PAGES_URL = "https://bahattinyunus.github.io/university-courses/"

SRC_ARTWORKS = (
    "uaos_portal_hero_v6.png",
    "uaos_study_sanctuary.png",
    "uaos_constellation_nebula.png",
    "uaos_research_library.png",
    "ulug-crest.svg",
    "ulug_track_ai.png",
    "ulug_track_space.png",
    "ulug_track_cyber.png",
    "ulug_track_biotech.png",
    "ulug_track_fintech.png",
    "ulug_track_civilization.png",
    "ulug_samarkand_banner.png",
    "ulug_code_lab.png",
)

PUBLIC_ASSETS = (
    "arat-dynamics-footer.svg",
    "uaos_portal_hero_v6.png",
)

CONTAINER_PALETTE = [
    "#12d6df", "#d4af37", "#7c6cf0", "#34d399", "#f472b6", "#38bdf8", "#fb923c",
    "#a78bfa", "#2dd4bf", "#fbbf24", "#60a5fa", "#e879f9", "#4ade80", "#f87171",
    "#22d3ee", "#c084fc", "#facc15", "#818cf8", "#fb7185", "#a3e635", "#94a3b8",
]

TIER_STUDY_GUIDE = {
    "00": (
        "Temel kavramlar, matematiksel ve kavramsal dil ile disiplinin epistemolojik çerçevesi",
        "Kavram haritası ve temel terminoloji hakimiyeti",
    ),
    "01": (
        "Giriş düzeyi çekirdek ilkeler, kurucu teoriler ve başlangıç problemleri",
        "Temel problem çözme ve literatüre giriş becerisi",
    ),
    "02": (
        "Orta düzey sistem analizi, çekirdek yöntemler ve yapısal modeller",
        "Disiplinin ana araç setiyle bağımsız çözüm üretme",
    ),
    "03": (
        "İleri uzmanlık alanları, derin kuramsal çerçeveler ve optimizasyon",
        "Karmaşık vakalarda ileri analiz ve mimari tasarım",
    ),
    "04": (
        "Uygulamalı laboratuvarlar, gerçek dünya projeleri, vaka analizleri ve prototipleme",
        "Uçtan uca doğrulanmış uygulama ve proje portföyü",
    ),
    "05": (
        "Güncel araştırma sınırları, makale sentezi, açık problemler ve metodoloji",
        "Özgün araştırma önerisi ve teknik monograf sentezi",
    ),
    "06": (
        "Bitirme tezi, disiplinlerarası sentez, standartlar ve mesleki ustalık",
        "Savunulabilir kapsamlı sentez çalışması ve referans rehber",
    ),
}

ACADEMIC_PILLARS = [
    {
        "id": "fen-muhendislik",
        "order": 1,
        "title": "Fen, Mühendislik ve Teknoloji",
        "short_title": "Fen & Müh.",
        "subtitle": "Temel bilimler, ileri mühendislik, savunma teknolojileri ve sınır ar-ge.",
        "containers": ["temel_bilimler", "meta_muhendislik", "ozel_arastirma_alanlari", "askeri_bilimler_ve_savunma_teknolojileri"],
    },
    {
        "id": "yasam-saglik-doga",
        "order": 2,
        "title": "Sağlık, Yaşam ve Doğa Bilimleri",
        "short_title": "Sağlık & Doğa",
        "subtitle": "Klinik tıp, sağlık bilimleri, tarım, biyosistem ve spor kinetiği.",
        "containers": ["saglik", "tarim_ve_ziraat_bilimleri", "spor_bilimleri"],
    },
    {
        "id": "sosyal-hukuk-egitim",
        "order": 3,
        "title": "Sosyal Bilimler, Hukuk ve Eğitim",
        "short_title": "Sosyal & Hukuk",
        "subtitle": "İktisat, hukuk kuramı, siyaset, iletişim ve pedagojik bilimler.",
        "containers": ["sosyal_ve_beseri_bilimler", "hukuk_bilimi", "ogretmenlik", "iletisim"],
    },
    {
        "id": "sanat-medeniyet-dil",
        "order": 4,
        "title": "Mimarlık, Sanat, Dil ve Medeniyet",
        "short_title": "Sanat & Dil",
        "subtitle": "Mimarlık, güzel sanatlar, dünya edebiyatı, ilahiyat ve gastronomi.",
        "containers": ["mimarlik_ve_tasarim", "guzel_sanatlar", "edebiyat_ve_diller", "ilahiyat_ve_din", "turizm_ve_gastronomi"],
    },
    {
        "id": "mesleki-polimatik-kariyer",
        "order": 5,
        "title": "Mesleki Eğitim, Polimatik ve Kariyer",
        "short_title": "Mesleki & Polimatik",
        "subtitle": "Ön lisans programları, endüstriyel sertifikalar, epistemik sistemler ve meta-zihin.",
        "containers": ["on_lisans_programlari", "kariyer_ve_sertifikasyonlar", "meta_yetkinlikler_ve_gelisim", "epistemik", "genel"],
    },
]

PILLAR_BY_CONTAINER = {
    c_key: pillar
    for pillar in ACADEMIC_PILLARS
    for c_key in pillar["containers"]
}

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

TRACK_BANNER_BY_ID = {
    "track-ai-cognitive": ("ulug_track_ai.png", "Yapay Zeka ve Bilişsel Sistemler Takımyıldızı"),
    "track-space-energy": ("ulug_track_space.png", "Uzay, Havacılık ve İleri Enerji Yörüngesi"),
    "track-cyber-defense": ("ulug_track_cyber.png", "Siber Egemenlik ve Stratejik Savunma Kalkanı"),
    "track-biotech-longevity": ("ulug_track_biotech.png", "Biyoteknoloji ve Uzun Ömür Laboratuvarı"),
    "track-solopreneur-fintech": ("ulug_track_fintech.png", "Solopreneur Kaldıraç ve Fintek Usturlabı"),
    "track-civilization-aesthetics": ("ulug_track_civilization.png", "Semerkant Medeniyet ve Mekân Gözlemevi"),
}

EXTRA_GUIDES = [
    ("genel/sozluk.md", "sozluk", "Evrensel Akademik Sözlük", "ULUĞ ve UAOS v5.5 temel İngilizce–Türkçe teknik kavramlar sözlüğü."),
    ("CODE_OF_CONDUCT.md", "davranis-kurallari", "Topluluk Davranış Kuralları", "ULUĞ açık kaynak akademik topluluğu etik ve işbirliği ilkeleri."),
    ("GIT_KOMUTLARI.md", "git-rehberi", "Git & Depo Yönetimi Rehberi", "Git iş akışları ve UAOS derleme/doğrulama komutları başvuru kılavuzu."),
]

CODE_LAB_SPECS = [
    {
        "slug": "algoritma-ornekleri",
        "title": "Algoritma & Arama Laboratuvarı",
        "dir": "meta_muhendislik/yazilim_muhendisligi/01_Temel_Bilimler_ve_Giris/algoritma/examples",
        "container": "meta_muhendislik",
        "discipline_slug": "yazilim_muhendisligi",
        "lang_badge": "Python",
        "files": ["binary_search.py", "bubble_sort.py", "factorial.py"],
    },
    {
        "slug": "betik-diller-otomasyon",
        "title": "Betik Diller, Bash & Otomasyon Laboratuvarı",
        "dir": "meta_muhendislik/yazilim_muhendisligi/02_Alan_Dersleri/betik_diller/examples",
        "container": "meta_muhendislik",
        "discipline_slug": "yazilim_muhendisligi",
        "lang_badge": "Python · Bash",
        "files": ["otomasyon_ornekleri.py", "bash_ornekleri.sh", "web_scraping_ornegi.py"],
    },
    {
        "slug": "veri-tabani-sql",
        "title": "Veri Tabanı & SQL Sorgu Laboratuvarı",
        "dir": "meta_muhendislik/yazilim_muhendisligi/02_Alan_Dersleri/veri_tabani_yonetimi/examples",
        "container": "meta_muhendislik",
        "discipline_slug": "yazilim_muhendisligi",
        "lang_badge": "SQL",
        "files": ["ornek_veritabani.sql"],
    },
    {
        "slug": "goruntu-isleme",
        "title": "Görüntü İşleme & Bilgisayarlı Görü Laboratuvarı",
        "dir": "meta_muhendislik/elektronik_ve_haberlesme_muhendisligi/02_Alan_Dersleri/goruntu_isleme/examples",
        "container": "meta_muhendislik",
        "discipline_slug": "elektronik_ve_haberlesme_muhendisligi",
        "lang_badge": "Python · OpenCV",
        "files": ["renk_filtreleme.py", "yuz_algilama.py"],
    },
    {
        "slug": "fizik-hesaplamalari",
        "title": "Fizik Hesaplamaları Kod Laboratuvarı",
        "dir": "ozel_arastirma_alanlari/muhendislik_ortak/01_Temel_Bilimler_ve_Giris/fizik/examples",
        "container": "ozel_arastirma_alanlari",
        "discipline_slug": "muhendislik_ortak",
        "lang_badge": "Python",
        "files": ["fizik_hesaplamalari.py"],
    },
]

EXTRA_CURRICULUM_DOCS = [
    ("ozel_arastirma_alanlari/hukuk_ve_ai_etigi/ai_hukuki_kisilik.md", "ai-hukuki-kisilik", "Yapay Zekanın Hukuki Kişiliği", "ozel_arastirma_alanlari", "hukuk_ve_ai_etigi"),
    ("ozel_arastirma_alanlari/hukuk_ve_ai_etigi/verilerin_korunmasi.md", "yapay-zeka-veri-koruma", "Yapay Zeka Çağında Veri Koruma: KVKK ve GDPR", "ozel_arastirma_alanlari", "hukuk_ve_ai_etigi"),
    ("meta_muhendislik/yazilim_muhendisligi/01_Temel_Bilimler_ve_Giris/iktisat/ek.md", "iktisat-derin-anlatim", "İktisat Dersi — Derin Anlatım", "meta_muhendislik", "yazilim_muhendisligi"),
    ("meta_muhendislik/yazilim_muhendisligi/01_Temel_Bilimler_ve_Giris/iktisat/grafik.md", "iktisat-grafikleri", "Grafiklerle İktisat", "meta_muhendislik", "yazilim_muhendisligi"),
    ("meta_muhendislik/yazilim_muhendisligi/01_Temel_Bilimler_ve_Giris/iktisat/sozluk.md", "iktisat-terimleri-sozlugu", "İktisat Terimleri Sözlüğü", "meta_muhendislik", "yazilim_muhendisligi"),
    ("ozel_arastirma_alanlari/muhendislik_ortak/01_Temel_Bilimler_ve_Giris/biyoloji/README.md", "muhendislik-icin-biyoloji", "Mühendislik için Biyoloji Rehberi", "ozel_arastirma_alanlari", "muhendislik_ortak"),
    ("mimarlik_ve_tasarim/mimarlik/02_Alan_Dersleri/tasarim_studyolari/README.md", "mimarlik-tasarim-studyolari", "Mimari Tasarım Stüdyoları", "mimarlik_ve_tasarim", "mimarlik"),
    ("mimarlik_ve_tasarim/mimarlik/02_Alan_Dersleri/mimarlik_tarihi_ve_teorisi/README.md", "mimarlik-tarihi-teorisi", "Mimarlık Tarihi ve Teorisi", "mimarlik_ve_tasarim", "mimarlik"),
    ("mimarlik_ve_tasarim/mimarlik/02_Alan_Dersleri/yapi_teknolojisi_ve_malzeme/README.md", "mimarlik-yapi-teknolojisi", "Yapı Teknolojisi ve Malzeme", "mimarlik_ve_tasarim", "mimarlik"),
    ("mimarlik_ve_tasarim/mimarlik/02_Alan_Dersleri/gorsel_iletisim_ve_anlatim/README.md", "mimarlik-gorsel-iletisim", "Görsel İletişim ve Anlatım", "mimarlik_ve_tasarim", "mimarlik"),
    ("mimarlik_ve_tasarim/mimarlik/02_Alan_Dersleri/yapi_fizigi_ve_cevre/README.md", "mimarlik-yapi-fizigi", "Yapı Fiziği ve Çevre", "mimarlik_ve_tasarim", "mimarlik"),
    ("mimarlik_ve_tasarim/mimarlik/02_Alan_Dersleri/bilgisayar_destekli_tasarim/README.md", "mimarlik-bilgisayar-destekli-tasarim", "Bilgisayar Destekli Tasarım (CAD)", "mimarlik_ve_tasarim", "mimarlik"),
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

ALERT_MAP = {
    "NOTE": ":::note",
    "TIP": ":::tip",
    "IMPORTANT": ":::note[Önemli]",
    "WARNING": ":::caution",
    "CAUTION": ":::danger",
}

TR_FOLD = str.maketrans({
    "ç": "c", "Ç": "c", "ğ": "g", "Ğ": "g", "ı": "i", "İ": "i",
    "ö": "o", "Ö": "o", "ş": "s", "Ş": "s", "ü": "u", "Ü": "u",
    "â": "a", "Â": "a", "î": "i", "Î": "i", "û": "u", "Û": "u",
})


def slugify(text: str, fallback: str = "item") -> str:
    """Create a clean lowercase ASCII kebab-case slug safe for URLs."""
    folded = text.translate(TR_FOLD).lower()
    slug = re.sub(r"[^a-z0-9]+", "-", folded).strip("-")
    return slug or fallback


def allocate_slug(base_text: str, used: set, fallback: str = "item") -> str:
    """Allocate a deterministic unique slug inside a target directory."""
    candidate = slugify(base_text, fallback=fallback)
    if candidate not in used:
        used.add(candidate)
        return candidate
    idx = 2
    while f"{candidate}-{idx}" in used:
        idx += 1
    unique = f"{candidate}-{idx}"
    used.add(unique)
    return unique


def _clean_heading(text: str) -> str:
    """Strip leading emoji or non-word symbol prefixes while keeping clean Turkish titles."""
    cleaned = re.sub(r"^[^\wÇĞİÖŞÜçğıöşü0-9(]+", "", (text or "").strip())
    return cleaned.strip() or (text or "").strip()


def yaml_str(text: str) -> str:
    """Safely encode a string scalar for YAML frontmatter."""
    cleaned = re.sub(r"\s+", " ", str(text or "")).strip()
    return json.dumps(cleaned, ensure_ascii=False)


def frontmatter(fields: dict) -> str:
    """Serialize an ordered dict of YAML frontmatter keys cleanly."""
    lines = ["---"]
    for key, val in fields.items():
        if isinstance(val, bool):
            lines.append(f"{key}: {'true' if val else 'false'}")
        elif isinstance(val, int):
            lines.append(f"{key}: {val}")
        else:
            lines.append(f"{key}: {yaml_str(str(val))}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def rel_route(from_route: str, to_route: str) -> str:
    """Compute base-independent relative Starlight URL between trailing-slash routes."""
    frm = from_route.strip("/")
    to = to_route.strip("/")
    if not to:
        if not frm:
            return "./"
        depth = len(frm.split("/"))
        return "../" * depth
    if not frm:
        return f"{to}/"
    if frm == to:
        return "./"
    rel = posixpath.relpath(to, start=frm)
    return rel.rstrip("/") + "/"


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
    """Transform curriculum_index.json entries into structured normalized curriculum metadata."""
    sorted_raw = sorted(raw_index, key=lambda x: (x.get("container", ""), x.get("slug", "")))

    containers_map = {}
    disciplines = []
    monographs = []
    course_modules = []
    total_tiers = 0
    full_tier_disciplines = 0

    for item in sorted_raw:
        c_key = item.get("container", "")
        if c_key not in CANONICAL_CONTAINERS:
            continue
        c_title = item.get("container_title", c_key)
        tr_meta = CONTAINER_META.get(c_key, {})
        en_meta = CONTAINER_EN_META.get(c_key, {})
        quotes = tr_meta.get("quotes", [])

        if c_key not in containers_map:
            containers_map[c_key] = {
                "color": CONTAINER_PALETTE[len(containers_map) % len(CONTAINER_PALETTE)],
                "course_module_count": 0,
                "dept_count": 0,
                "en_summary": en_meta.get("summary", tr_meta.get("summary", "")),
                "en_title": en_meta.get("title", c_title),
                "key": c_key,
                "monograph_count": 0,
                "quote": quotes[0] if quotes else "",
                "summary": tr_meta.get("summary", ""),
                "tier_count": 0,
                "title": c_title,
            }

        slug = item.get("slug", "")
        name = item.get("name", slug)
        dept_path = item.get("path", f"{c_key}/{slug}").replace("\\", "/")
        tiers = sorted(item.get("tiers", []), key=lambda t: t.get("code", ""))
        tier_count = int(item.get("tier_count", len(tiers)))
        total_tiers += tier_count

        clean_tiers = []
        dept_course_modules = []
        covered_codes = set()

        for t in tiers:
            t_code = t.get("code", "")
            t_label = t.get("label", t_code)
            files = []
            for f in sorted(t.get("files", []), key=lambda x: x.get("filename", "")):
                rel = f.get("path", "").replace("\\", "/")
                fname = f.get("filename", "")
                title = f.get("title", fname)
                if fname.endswith(".md") and fname.lower() != "readme.md":
                    covered_codes.add(t_code)
                    if not fname.startswith("arastirma_"):
                        cm_obj = {
                            "container": c_key,
                            "container_title": c_title,
                            "discipline_name": name,
                            "discipline_slug": slug,
                            "filename": fname,
                            "path": rel,
                            "read_min": _estimate_read_minutes(rel),
                            "tier": t_code,
                            "tier_label": t_label,
                            "title": title,
                        }
                        course_modules.append(cm_obj)
                        dept_course_modules.append(cm_obj)
                files.append(
                    {
                        "filename": fname,
                        "path": rel,
                        "title": title,
                    }
                )
            clean_tiers.append(
                {
                    "code": t_code,
                    "dir": t.get("dir", ""),
                    "files": files,
                    "label": t_label,
                    "path": t.get("path", "").replace("\\", "/"),
                }
            )

        is_full_tier = bool(item.get("is_full_tier")) or (len(covered_codes) == 7)
        if is_full_tier:
            full_tier_disciplines += 1

        raw_papers = sorted(
            item.get("research_papers", []),
            key=lambda p: (p.get("tier", ""), p.get("filename", "")),
        )
        dept_monographs = []
        for p in raw_papers:
            p_title = p.get("title", p.get("filename", ""))
            p_path = p.get("path", "").replace("\\", "/")
            p_bytes = int(p.get("bytes", 0) or 0)
            tags = extract_monograph_focus_tags(p_path, p_title, name)
            mono_obj = {
                "container": c_key,
                "container_title": c_title,
                "discipline_name": name,
                "discipline_slug": slug,
                "focus_tags": tags,
                "path": p_path,
                "read_min": _estimate_read_minutes(p_path, p_bytes),
                "size_bytes": p_bytes,
                "title": p_title,
            }
            monographs.append(mono_obj)
            dept_monographs.append(mono_obj)

        c_meta = containers_map[c_key]
        c_meta["dept_count"] += 1
        c_meta["tier_count"] += tier_count
        c_meta["monograph_count"] += len(dept_monographs)
        c_meta["course_module_count"] += len(dept_course_modules)

        disciplines.append(
            {
                "container": c_key,
                "container_title": c_title,
                "course_module_count": len(dept_course_modules),
                "has_monograph": len(dept_monographs) > 0,
                "is_full_tier": bool(is_full_tier),
                "name": name,
                "readme_path": f"{dept_path}/README.md",
                "research_papers": [
                    {
                        "focus_tags": m["focus_tags"],
                        "path": m["path"],
                        "read_min": m["read_min"],
                        "title": m["title"],
                    }
                    for m in dept_monographs
                ],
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


def _write_bytes_if_changed(path: str, data: bytes) -> bool:
    """Write raw bytes deterministically only when missing or differing."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.isfile(path):
        with open(path, "rb") as fh:
            if fh.read() == data:
                return False
    with open(path, "wb") as fh:
        fh.write(data)
    return True


def _write_text_if_changed(path: str, content: str) -> bool:
    """Write UTF-8 LF text deterministically only when missing or differing."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    normalized = content.replace("\r\n", "\n")
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            if fh.read() == normalized:
                return False
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(normalized)
    return True


def _sync_asset_group(filenames: tuple, dst_dir: str) -> int:
    """Mirror named image assets from root `assets/` to a destination folder."""
    os.makedirs(dst_dir, exist_ok=True)
    copied = 0
    for name in filenames:
        src = os.path.join(ROOT_DIR, "assets", name)
        dst = os.path.join(dst_dir, name)
        if os.path.isfile(src):
            with open(src, "rb") as fh:
                if _write_bytes_if_changed(dst, fh.read()):
                    copied += 1
    return copied


def _prune_stale_files(root_dir: str, valid_rel_paths: set) -> int:
    """Remove obsolete generated files under `root_dir` not in `valid_rel_paths`."""
    removed = 0
    if not os.path.isdir(root_dir):
        return 0
    for dirpath, _dirnames, filenames in os.walk(root_dir, topdown=False):
        for fname in filenames:
            abs_p = os.path.join(dirpath, fname)
            rel_p = os.path.relpath(abs_p, root_dir).replace("\\", "/")
            if rel_p not in valid_rel_paths:
                os.remove(abs_p)
                removed += 1
        if dirpath != root_dir and not os.listdir(dirpath):
            os.rmdir(dirpath)
    return removed


def _resolve_repo_rel(source_rel_path: str, raw_target: str) -> tuple:
    """Resolve a markdown link/image target against repo root and preserve #anchor."""
    target = raw_target.strip()
    if not target or target.startswith(("http://", "https://", "mailto:", "data:", "#")):
        return None, ""
    if "#" in target:
        path_part, frag = target.split("#", 1)
        anchor = "#" + frag
    else:
        path_part, anchor = target, ""
    path_part = path_part.split("?", 1)[0].strip()
    if not path_part:
        return None, ""
    base_dir = posixpath.dirname(source_rel_path.replace("\\", "/"))
    if path_part.startswith("/"):
        joined = path_part.lstrip("/")
    elif base_dir:
        joined = posixpath.normpath(posixpath.join(base_dir, path_part))
    else:
        joined = posixpath.normpath(path_part)
    return joined, anchor


def sanitize_markdown_body(
    raw_md: str,
    source_rel_path: str,
    current_route: str,
    route_by_rel_path: dict,
) -> str:
    """Normalize source markdown into clean Starlight `.md` without broken assets or duplicate H1."""
    text = raw_md.replace("\r\n", "\n")

    # Strip leading frontmatter if present in source file
    if text.startswith("---\n"):
        end_idx = text.find("\n---\n", 4)
        if end_idx != -1:
            text = text[end_idx + 5 :]

    lines = text.split("\n")

    # Remove the first top-level `# Heading` so Starlight page title isn't duplicated
    out_lines = []
    skipped_first_h1 = False
    in_fence = False
    fence_marker = ""

    i = 0
    while i < len(lines):
        line = lines[i]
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
            i += 1
            continue

        if in_fence:
            out_lines.append(line)
            i += 1
            continue

        if not skipped_first_h1 and re.match(r"^#\s+.+", stripped):
            skipped_first_h1 = True
            i += 1
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            continue

        # Convert GitHub Alerts (> [!NOTE] .. > ...) into Starlight :::note blocks
        alert_match = re.match(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", stripped, re.IGNORECASE)
        if alert_match:
            kind = alert_match.group(1).upper()
            inline_rest = alert_match.group(2).strip()
            opener = ALERT_MAP.get(kind, ":::note")
            block_lines = []
            if inline_rest:
                block_lines.append(inline_rest)
            j = i + 1
            while j < len(lines) and re.match(r"^>\s?", lines[j].lstrip()):
                inner = re.sub(r"^>\s?", "", lines[j].lstrip(), count=1)
                block_lines.append(inner)
                j += 1
            out_lines.append(opener)
            out_lines.extend(block_lines if block_lines else [""])
            out_lines.append(":::")
            i = j
            continue

        # Rewrite relative images & links safely line-by-line (skipping inline code spans)
        def _rewrite_link(match: re.Match) -> str:
            bang = match.group(1) or ""
            label = match.group(2)
            href = match.group(3).strip()
            # Handle optional title in `(url "title")`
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

            def _format_route(raw_route: str) -> str:
                if "#" in raw_route:
                    base_r, route_frag = raw_route.split("#", 1)
                    final_anchor = anchor if anchor else f"#{route_frag}"
                else:
                    base_r = raw_route
                    final_anchor = anchor
                return f"[{label}]({rel_route(current_route, base_r)}{final_anchor}{title_suffix})"

            target_route = route_by_rel_path.get(resolved)
            if target_route is not None:
                return _format_route(target_route)

            parent = resolved
            while parent and "/" in parent:
                parent = posixpath.dirname(parent)
                for cand in (parent, f"{parent}/README.md", f"{parent}/readme.md"):
                    if cand in route_by_rel_path:
                        return _format_route(route_by_rel_path[cand])

            clean_label = label.strip()
            if not clean_label:
                return match.group(0)
            return f"**{clean_label}**"

        # Split around backticks so code snippets inside backticks remain untouched
        parts = re.split(r"(`[^`]+`)", line)
        for idx_p in range(0, len(parts), 2):
            parts[idx_p] = re.sub(
                r"(!?)\[([^\]]*)\]\(([^)]+)\)",
                _rewrite_link,
                parts[idx_p],
            )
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
        i += 1

    cleaned = "\n".join(out_lines).strip()
    return cleaned + "\n"


def _read_source_md(rel_path: str) -> str:
    """Read a source markdown file from repository root cleanly."""
    abs_path = os.path.join(ROOT_DIR, rel_path.replace("/", os.sep))
    if not os.path.isfile(abs_path):
        return ""
    with open(abs_path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def _fence_code(content: str, lang: str, filename: str) -> str:
    """Wrap raw source code safely inside an Expressive Code fence without collision."""
    fence = "````" if "```" in content else "```"
    body = content.rstrip("\n")
    return f'{fence}{lang} title="{filename}"\n{body}\n{fence}\n\n'


def sync_starlight_site() -> dict:
    """Generate all Astro Starlight pages and mirror required visual assets."""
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

    # Precompute deterministic Starlight routes & slugs for internal cross-linking
    route_by_rel_path = {
        "readme.md": "",
        "README.md": "",
        "README.en.md": "",
        "SUMMARY.md": "disiplinler",
        "templates/COURSE_TEMPLATE.md": "ders-sablonu",
        "CONTRIBUTING.md": "katki-rehberi",
        "LICENSE": "lisans",
    }
    for g_src, g_slug, _g_title, _g_desc in EXTRA_GUIDES:
        route_by_rel_path[g_src] = g_slug

    labs_by_dept = {}
    for lab in CODE_LAB_SPECS:
        lab_route = f"laboratuvar/{lab['slug']}"
        lab_dir = lab["dir"]
        route_by_rel_path[lab_dir] = lab_route
        route_by_rel_path[f"{lab_dir}/README.md"] = lab_route
        route_by_rel_path[f"{lab_dir}/readme.md"] = lab_route
        for code_fn in lab["files"]:
            route_by_rel_path[f"{lab_dir}/{code_fn}"] = lab_route
        labs_by_dept.setdefault((lab["container"], lab["discipline_slug"]), []).append(lab)

    extras_by_dept = {}
    for ex_path, ex_slug, ex_title, ex_cont, ex_dept in EXTRA_CURRICULUM_DOCS:
        ex_route = f"ek-kaynaklar/{ex_slug}"
        route_by_rel_path[ex_path] = ex_route
        if ex_path.endswith("/README.md"):
            parent_d = posixpath.dirname(ex_path)
            route_by_rel_path[parent_d] = ex_route
        extras_by_dept.setdefault((ex_cont, ex_dept), []).append((ex_slug, ex_title))
    faculty_slug_by_key = {}
    used_fac_slugs = {"index"}
    for c in containers:
        f_slug = allocate_slug(c["title"], used_fac_slugs, fallback=c["key"])
        faculty_slug_by_key[c["key"]] = f_slug
        f_target = f"fakulteler/{f_slug}"
        route_by_rel_path[c["key"]] = f_target
        route_by_rel_path[f"{c['key']}/README.md"] = f_target
        route_by_rel_path[f"{c['key']}/readme.md"] = f_target

    flagships = sorted([d for d in disciplines if d["is_full_tier"]], key=lambda d: (d["container"], d["slug"]))
    flagship_slug_by_dept = {}
    used_amiral_slugs = {"index"}
    for d in flagships:
        a_slug = allocate_slug(d["slug"], used_amiral_slugs, fallback="dept")
        flagship_slug_by_dept[d["slug"]] = a_slug
        if d["readme_path"]:
            route_by_rel_path[d["readme_path"]] = f"amiral/{a_slug}"

    module_slug_by_id = {}
    used_mod_slugs = {"index"}
    for cm in course_modules:
        m_slug = allocate_slug(f"{cm['discipline_slug']}-{cm['filename'][:-3]}", used_mod_slugs, fallback=cm["id"].lower())
        module_slug_by_id[cm["id"]] = m_slug
        if cm["path"]:
            route_by_rel_path[cm["path"]] = f"moduller/{m_slug}"

    mono_slug_by_id = {}
    used_mono_slugs = {"index"}
    for m in monographs:
        n_slug = allocate_slug(f"{m['discipline_slug']}-{m['id']}", used_mono_slugs, fallback=m["id"].lower())
        mono_slug_by_id[m["id"]] = n_slug
        if m["path"]:
            route_by_rel_path[m["path"]] = f"monograflar/{n_slug}"

    track_slug_by_id = {}
    used_track_slugs = {"index"}
    for t in tracks:
        t_slug = allocate_slug(f"{t['order']:02d}-{t['title']}", used_track_slugs, fallback=t["id"])
        track_slug_by_id[t["id"]] = t_slug

    bolum_slug_by_key = {}
    used_bolum_slugs = {"index"}
    for d in sorted(disciplines, key=lambda x: (x["container"], x["slug"])):
        b_slug = allocate_slug(d["slug"], used_bolum_slugs, fallback="bolum")
        bolum_slug_by_key[(d["container"], d["slug"])] = b_slug
        b_target = f"bolumler/{b_slug}"
        dept_target = f"amiral/{flagship_slug_by_dept[d['slug']]}" if d["slug"] in flagship_slug_by_dept else b_target
        dept_dir = f"{d['container']}/{d['slug']}"
        route_by_rel_path[dept_dir] = dept_target
        route_by_rel_path[f"{dept_dir}/README.md"] = dept_target
        route_by_rel_path[f"{dept_dir}/readme.md"] = dept_target
        if d["readme_path"] and d["readme_path"] not in route_by_rel_path:
            route_by_rel_path[d["readme_path"]] = b_target
        for t in d.get("tiers", []):
            t_code = str(t.get("code", ""))[:2]
            t_path = (t.get("path") or "").strip("/")
            if t_path and t_code:
                tier_target = f"{b_target}#kademe-{t_code}"
                route_by_rel_path[t_path] = tier_target
                route_by_rel_path[f"{t_path}/README.md"] = tier_target
                route_by_rel_path[f"{t_path}/readme.md"] = tier_target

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

    def _dept_link(d_obj: dict, from_route: str) -> str:
        if d_obj["slug"] in flagship_slug_by_dept:
            target = "amiral/" + flagship_slug_by_dept[d_obj["slug"]]
        else:
            target = "bolumler/" + bolum_slug_by_key[(d_obj["container"], d_obj["slug"])]
        return f"[{d_obj['name']}]({rel_route(from_route, target)})"

    def _dept_home_route(d_obj: dict) -> str:
        if d_obj["slug"] in flagship_slug_by_dept:
            return f"amiral/{flagship_slug_by_dept[d_obj['slug']]}/"
        return f"bolumler/{bolum_slug_by_key[(d_obj['container'], d_obj['slug'])]}/"

    def _fold_search(text: str) -> str:
        return re.sub(r"\s+", " ", text.translate(TR_FOLD).lower()).strip()

    # Sync images
    _sync_asset_group(SRC_ARTWORKS, SITE_SRC_ASSETS_DIR)
    _sync_asset_group(PUBLIC_ASSETS, SITE_PUBLIC_ASSETS_DIR)

    generated_files = {}

    # 1. Landing Page (`index.mdx`) & Structured Home JSON (`site/src/data/uaos-home.json`)
    hero_tagline = f"{stats['containers']} Fakülte · {stats['disciplines']} Disiplin · {stats['course_modules']} Ders Modülü · {stats['monographs']} Master Araştırma Monografı"
    index_desc = (
        f"{stats['containers']} Fakülte, {stats['disciplines']} Akademik Disiplin, "
        f"{stats['modules']} Kademe, {stats['course_modules']} Ders Modülü ve "
        f"{stats['monographs']} Araştırma Monografı."
    )
    generated_files["index.mdx"] = (
        "---\n"
        + 'title: "ULUĞ — Açık Bilim Gözlemevi & Evrensel Akademik Sistem"\n'
        + f"description: {yaml_str(index_desc)}\n"
        + 'template: "splash"\n'
        + "hero:\n"
        + f"  tagline: {yaml_str(hero_tagline)}\n"
        + "  image:\n"
        + "    file: ../../assets/uaos_portal_hero_v6.png\n"
        + "    alt: ULUĞ Açık Bilim Gözlemevi\n"
        + "  actions:\n"
        + "    - text: Keşfetmeye Başla\n"
        + "      link: genel-bakis/\n"
        + "      icon: right-arrow\n"
        + "      variant: primary\n"
        + "    - text: 374 Bölümü Keşfet\n"
        + "      link: bolumler/\n"
        + "      icon: document\n"
        + "    - text: 50 Araştırma Monografı\n"
        + "      link: monograflar/\n"
        + "      icon: open-book\n"
        + "    - text: 6 Polimatik Rota\n"
        + "      link: rotalar/\n"
        + "      icon: rocket\n"
        + "      variant: minimal\n"
        + "---\n\n"
        + "import UaosHome from '../../components/UaosHome.astro';\n\n"
        + "<UaosHome />\n"
    )

    home_faculties = []
    for c in containers:
        f_slug = faculty_slug_by_key[c["key"]]
        pillar = PILLAR_BY_CONTAINER[c["key"]]
        clean_title = _clean_heading(c["title"])
        short_title = clean_title.split("(")[0].strip()
        c_discs = sorted(
            [d for d in disciplines if d["container"] == c["key"]],
            key=lambda x: x["name"],
        )
        home_faculties.append(
            {
                "clean_title": clean_title,
                "color": c["color"],
                "course_module_count": c["course_module_count"],
                "dept_count": c["dept_count"],
                "disciplines": [
                    {
                        "flagship": bool(d["is_full_tier"]),
                        "has_extra": bool((d["container"], d["slug"]) in extras_by_dept),
                        "has_lab": bool((d["container"], d["slug"]) in labs_by_dept),
                        "modules": d["course_module_count"],
                        "monographs": len(d["research_papers"]),
                        "name": d["name"],
                        "pillar_id": pillar["id"],
                        "route": _dept_home_route(d),
                        "search": _fold_search(f"{d['name']} {clean_title}"),
                        "tiers": d["tier_count"],
                    }
                    for d in c_discs
                ],
                "key": c["key"],
                "monograph_count": c["monograph_count"],
                "pillar_id": pillar["id"],
                "route": f"fakulteler/{f_slug}/",
                "short_title": short_title,
                "summary": c["summary"],
                "title": c["title"],
            }
        )

    home_pillars = []
    for pillar in ACADEMIC_PILLARS:
        p_keys = [ck for ck in pillar["containers"] if ck in container_by_key]
        p_containers = [container_by_key[ck] for ck in p_keys]
        p_flagships = sum(
            1 for d in disciplines if d["container"] in pillar["containers"] and d["is_full_tier"]
        )
        home_pillars.append(
            {
                "dept_count": sum(c["dept_count"] for c in p_containers),
                "faculty_count": len(p_containers),
                "faculty_keys": p_keys,
                "flagship_count": p_flagships,
                "id": pillar["id"],
                "module_count": sum(c["course_module_count"] for c in p_containers),
                "monograph_count": sum(c["monograph_count"] for c in p_containers),
                "order": pillar["order"],
                "short_title": pillar["short_title"],
                "subtitle": pillar["subtitle"],
                "title": pillar["title"],
            }
        )

    home_tiers = []
    for code in sorted(TIER_NAMES.keys()):
        matching_mods = [cm for cm in course_modules if str(cm.get("tier", ""))[:2] == code]
        seen_depts = set()
        sample_mods = []
        for cm in matching_mods:
            if cm["discipline_slug"] not in seen_depts:
                sample_mods.append(cm)
                seen_depts.add(cm["discipline_slug"])
            if len(sample_mods) == 4:
                break
        if len(sample_mods) < 4:
            for cm in matching_mods:
                if cm not in sample_mods:
                    sample_mods.append(cm)
                if len(sample_mods) == 4:
                    break
        scope_txt, outcome_txt = TIER_STUDY_GUIDE[code]
        home_tiers.append(
            {
                "code": code,
                "module_count": len(matching_mods),
                "outcome": outcome_txt,
                "role": TIER_NAMES[code],
                "samples": [
                    {
                        "discipline": cm["discipline_name"],
                        "faculty": _clean_heading(cm["container_title"]),
                        "read_min": cm["read_min"],
                        "route": f"moduller/{module_slug_by_id[cm['id']]}/",
                        "title": _clean_heading(cm["title"]),
                    }
                    for cm in sample_mods
                ],
                "scope": scope_txt,
            }
        )

    pillar_mod_pools = []
    for pillar in ACADEMIC_PILLARS:
        p_id = pillar["id"]
        p_mods = [cm for cm in course_modules if PILLAR_BY_CONTAINER[cm["container"]]["id"] == p_id]
        by_disc = {}
        for cm in p_mods:
            by_disc.setdefault((cm["container"], cm["discipline_slug"]), []).append(cm)
        disc_queues = [by_disc[k] for k in sorted(by_disc.keys())]
        ordered_p_mods = []
        while disc_queues and len(ordered_p_mods) < 8:
            next_queues = []
            for q in disc_queues:
                if q and len(ordered_p_mods) < 8:
                    ordered_p_mods.append(q.pop(0))
                if q:
                    next_queues.append(q)
            disc_queues = next_queues
        pillar_mod_pools.append(ordered_p_mods)

    featured_raw = []
    while any(pillar_mod_pools) and len(featured_raw) < 36:
        for pool in pillar_mod_pools:
            if pool and len(featured_raw) < 36:
                featured_raw.append(pool.pop(0))

    home_featured_modules = [
        {
            "discipline": cm["discipline_name"],
            "faculty": _clean_heading(cm["container_title"]),
            "id": cm["id"],
            "pillar_id": PILLAR_BY_CONTAINER[cm["container"]]["id"],
            "read_min": cm["read_min"],
            "route": f"moduller/{module_slug_by_id[cm['id']]}/",
            "tier": str(cm["tier"])[:2],
            "title": _clean_heading(cm["title"]),
        }
        for cm in featured_raw
    ]

    home_tracks = []
    for t in tracks:
        t_slug = track_slug_by_id[t["id"]]
        members = []
        for d_slug in t["slugs"]:
            d = discipline_by_slug.get(d_slug)
            if d:
                members.append({"name": d["name"], "route": _dept_home_route(d)})
        home_tracks.append(
            {
                "accent": t["accent"],
                "id": t["id"],
                "members": members,
                "order": t["order"],
                "route": f"rotalar/{t_slug}/",
                "subtitle": t["subtitle"],
                "title": t["title"],
            }
        )

    home_monographs = [
        {
            "clean_faculty": _clean_heading(m["container_title"]),
            "clean_title": _clean_heading(m["title"]),
            "discipline": m["discipline_name"],
            "faculty": m["container_title"],
            "pillar_id": PILLAR_BY_CONTAINER[m["container"]]["id"],
            "read_min": m["read_min"],
            "route": f"monograflar/{mono_slug_by_id[m['id']]}/",
            "tags": m["focus_tags"][:3],
            "title": m["title"],
        }
        for m in monographs
    ]

    stats["labs"] = len(CODE_LAB_SPECS)
    stats["code_files"] = sum(len(x["files"]) for x in CODE_LAB_SPECS)
    stats["extra_docs"] = len(EXTRA_CURRICULUM_DOCS)

    home_labs = []
    for lab in CODE_LAB_SPECS:
        d_lab = discipline_by_slug.get(lab["discipline_slug"])
        home_labs.append(
            {
                "badge": lab["lang_badge"],
                "discipline": d_lab["name"] if d_lab else lab["discipline_slug"],
                "file_count": len(lab["files"]),
                "pillar_id": PILLAR_BY_CONTAINER[lab["container"]]["id"],
                "route": f"laboratuvar/{lab['slug']}/",
                "title": lab["title"],
            }
        )

    home_extra_docs = [
        {
            "discipline": discipline_by_slug[ex_dept]["name"] if ex_dept in discipline_by_slug else ex_dept,
            "faculty": _clean_heading(container_by_key[ex_cont]["title"]),
            "pillar_id": PILLAR_BY_CONTAINER[ex_cont]["id"],
            "route": f"ek-kaynaklar/{ex_slug}/",
            "title": ex_title,
        }
        for _ex_path, ex_slug, ex_title, ex_cont, ex_dept in EXTRA_CURRICULUM_DOCS
    ]

    home_payload = {
        "extra_docs": home_extra_docs,
        "faculties": home_faculties,
        "featured_modules": home_featured_modules,
        "labs": home_labs,
        "mental_models": [
            {"desc": m["desc"], "id": m["id"], "name": m["name"], "thinker": m["thinker"]}
            for m in MENTAL_MODELS
        ],
        "monographs": home_monographs,
        "pillars": home_pillars,
        "quotes": PANTHEON_QUOTES,
        "stats": stats,
        "tiers": home_tiers,
        "tracks": home_tracks,
    }
    home_json_path = os.path.join(SITE_DIR, "src", "data", "uaos-home.json")
    _write_text_if_changed(
        home_json_path,
        json.dumps(home_payload, ensure_ascii=False, sort_keys=True, indent=1) + "\n",
    )

    # 2. Genel Bakış (`genel-bakis.md`)
    tier_rows = "\n".join(
        f"| `{code}` | {label} |"
        for code, label in sorted(TIER_NAMES.items())
    )
    generated_files["genel-bakis.md"] = (
        frontmatter(
            {
                "title": "ULUĞ Mimarisi & 7 Kademe Protokolü",
                "description": "ULUĞ (UAOS v5.5) Açık Bilim Gözlemevi ve Evrensel Akademik Sistem mimarisi, 00–06 müfredat standardı.",
            }
        )
        + "![ULUĞ Açık Bilim Gözlemevi](../../assets/uaos_portal_hero_v6.png)\n\n"
        + "> *“Dinler sis gibi dağılır, krallıklar yok olur; fakat âlimlerin eserleri ebediyen kalır.”* — **Uluğ Bey**\n\n"
        + "**ULUĞ** (*Evrensel Akademik İşletim Sistemi · UAOS v5.5*), Semerkant Rasathanesi’nin bilimsel ölçüm ve tasnif geleneğinden ilham alarak 21 tematik fakülte altındaki 374 akademik disiplini tek bir 7 kademeli dizin protokolünde birleştiren açık kaynak **Açık Bilim Gözlemevi**dir.\n\n"
        + ":::tip[Tekil Çatı Prensibi]\n"
        + "Bir bilgisayar mühendisi biyoinformatiğe, bir hekim makine öğrenmesine veya bir hukukçu siber egemenliğe geçerken her bölümde aynı `00–06` hiyerarşisiyle karşılaşır.\n"
        + ":::\n\n"
        + "## Güncel Depo İstatistikleri\n\n"
        + "| Metrik | Değer |\n"
        + "| :--- | :---: |\n"
        + f"| Tematik Fakülte | **{stats['containers']}** |\n"
        + f"| Akademik Disiplin | **{stats['disciplines']}** |\n"
        + f"| Tam Kademeli (7/7) Amiral Bölüm | **{stats['full_tier_disciplines']}** |\n"
        + f"| Modüler Kademe (`00–06`) | **{stats['modules']}** |\n"
        + f"| Ders Modülü | **{stats['course_modules']}** |\n"
        + f"| Araştırma Monografı | **{stats['monographs']}** |\n"
        + f"| Polimatik Öğrenme Rotası | **{stats['tracks']}** |\n\n"
        + "## Standart 7 Kademeli Müfredat Protokolü (`00–06`)\n\n"
        + "| Kademe | Akademik Rol |\n"
        + "| :---: | :--- |\n"
        + tier_rows
        + "\n\n## Yerel CLI & Portal Komutları\n\n"
        + "```bash\n"
        + "# Tüm kademe README'leri, indeksleri ve Starlight portal içeriğini üret & doğrula\n"
        + "python scripts/manage_repo.py --build-all\n\n"
        + "# CLI üzerinden müfredat ve modül araması yap\n"
        + "python scripts/search_curriculum.py --interactive\n"
        + "python scripts/search_curriculum.py --flagships\n"
        + "```\n"
    )

    # 3. 374 Disiplin Kataloğu (`disiplinler.md`)
    disc_sections = [
        frontmatter(
            {
                "title": "374 Akademik Disiplin Kataloğu",
                "description": f"5 akademik sütun ve {stats['containers']} fakülte altında gruplanmış tüm {stats['disciplines']} disiplinin tam dizini.",
            }
        )
        + f"Aşağıda **5 akademik sütun** ve **{stats['containers']}** fakülte konteyneri altındaki tüm **{stats['disciplines']}** disiplin listelenmiştir.\n\n"
    ]
    for pillar in ACADEMIC_PILLARS:
        p_num = f"{pillar['order']:02d}"
        disc_sections.append(f"## {p_num}. {pillar['title']}\n\n{pillar['subtitle']}\n\n")
        for c_key in pillar["containers"]:
            c = container_by_key.get(c_key)
            if not c:
                continue
            f_slug = faculty_slug_by_key[c["key"]]
            f_link = rel_route("disiplinler", f"fakulteler/{f_slug}")
            c_discs = [d for d in disciplines if d["container"] == c["key"]]
            clean_fac_title = _clean_heading(c["title"])
            disc_sections.append(f"### {clean_fac_title} ({len(c_discs)})\n\n[Fakülte Sayfasına Git →]({f_link})\n\n")
            disc_sections.append("| Disiplin | Kademe | Ders Modülü | Monograf | Durum |\n| :--- | :---: | :---: | :---: | :--- |\n")
            for d in sorted(c_discs, key=lambda x: x["name"]):
                d_label = _dept_link(d, "disiplinler")
                badge = "Amiral (7/7)" if d["is_full_tier"] else "Standart"
                disc_sections.append(
                    f"| {d_label} | {d['tier_count']} | {d['course_module_count']} | {len(d['research_papers'])} | {badge} |\n"
                )
            disc_sections.append("\n")
    generated_files["disiplinler.md"] = "".join(disc_sections)

    # 4. 16 Zihinsel Model & Panteon (`zihinsel-modeller.md`)
    mm_lines = [
        frontmatter(
            {
                "title": "Polimatin 16 Zihinsel Modeli & Panteon",
                "description": "Birinci ilkeler, Bayesci güncelleme, sistem düşüncesi ve düşünürler panteonu.",
            }
        )
        + "![ULUĞ Semerkant Rasathanesi](../../assets/ulug_samarkand_banner.png)\n\n"
        + "## 🧠 16 Temel Zihinsel Model\n\n"
        + "| # | Model | Açıklama | Düşünür |\n| :---: | :--- | :--- | :--- |\n"
    ]
    for m in MENTAL_MODELS:
        mm_lines.append(f"| **{m['id']:02d}** | **{m['name']}** | {m['desc']} | {m['thinker']} |\n")
    mm_lines.append("\n## 🏛️ Düşünürler Panteonu\n\n")
    for q in PANTHEON_QUOTES:
        mm_lines.append(f"> {q['quote']}\n>\n> — **{q['author']}**\n\n")
    generated_files["zihinsel-modeller.md"] = "".join(mm_lines)

    # 4b. Ek Portal Rehberleri (`ders-sablonu.md`, `katki-rehberi.md`, `lisans.md`)
    raw_tmpl = _read_source_md("templates/COURSE_TEMPLATE.md")
    sanitized_tmpl = sanitize_markdown_body(raw_tmpl, "templates/COURSE_TEMPLATE.md", "ders-sablonu", route_by_rel_path) if raw_tmpl else ""
    generated_files["ders-sablonu.md"] = (
        frontmatter(
            {
                "title": "Ders Modülü Şablonu",
                "description": "UAOS v5.5 standart ders modülü yazım, matematiksel modelleme ve yapılandırma şablonu.",
            }
        )
        + sanitized_tmpl
    )

    raw_contrib = _read_source_md("CONTRIBUTING.md")
    sanitized_contrib = sanitize_markdown_body(raw_contrib, "CONTRIBUTING.md", "katki-rehberi", route_by_rel_path) if raw_contrib else ""
    generated_files["katki-rehberi.md"] = (
        frontmatter(
            {
                "title": "Katkı Rehberi",
                "description": "UAOS v5.5 açık kaynak müfredatına yeni ders modülü, araştırma monografı ve bölüm ekleme rehberi.",
            }
        )
        + sanitized_contrib
    )

    raw_license = _read_source_md("LICENSE").strip()
    generated_files["lisans.md"] = (
        frontmatter(
            {
                "title": "MIT Lisansı",
                "description": "ULUĞ (UAOS v5.5) açık kaynak kullanım, çoğaltma ve dağıtım lisansı.",
            }
        )
        + "Bu proje ve içerdiği tüm akademik materyaller **MIT Lisansı** altında açık kaynak olarak sunulmaktadır.\n\n"
        + "```text\n"
        + raw_license
        + "\n```\n"
    )

    for g_src, g_slug, g_title, g_desc in EXTRA_GUIDES:
        raw_g = _read_source_md(g_src)
        san_g = sanitize_markdown_body(raw_g, g_src, g_slug, route_by_rel_path) if raw_g else ""
        generated_files[f"{g_slug}.md"] = frontmatter({"title": g_title, "description": g_desc}) + san_g

    # 4c. Etkileşimli Kod Laboratuvarları (`laboratuvar/index.md` + 5 pages covering all 10 source files)
    lab_idx_lines = [
        frontmatter(
            {
                "title": f"{len(CODE_LAB_SPECS)} Kod Laboratuvarı",
                "description": "Depodaki tüm Python, Bash ve SQL uygulama dosyalarının tam metin çalışma laboratuvarları.",
            }
        )
        + "![ULUĞ Kod Laboratuvarı](../../../assets/ulug_code_lab.png)\n\n"
        + f"Repoda yer alan tüm **{stats['code_files']}** örnek kaynak kod dosyası (**Python**, **Bash**, **SQL**), doğrudan okunabilir biçimde bu **{len(CODE_LAB_SPECS)}** laboratuvar sayfasına entegre edilmiştir.\n\n"
        + "| Laboratuvar | Dil / Teknoloji | Dosya Sayısı | Bağlı Bölüm |\n| :--- | :---: | :---: | :--- |\n"
    ]
    lang_map = {".py": "python", ".sh": "bash", ".sql": "sql"}
    for idx_lab, lab in enumerate(CODE_LAB_SPECS, 1):
        l_slug = lab["slug"]
        l_route = f"laboratuvar/{l_slug}"
        c_obj_l = container_by_key[lab["container"]]
        d_obj_l = discipline_by_slug.get(lab["discipline_slug"])
        dept_cell = _dept_link(d_obj_l, "laboratuvar") if d_obj_l else lab["discipline_slug"]
        lab_idx_lines.append(
            f"| [{lab['title']}]({rel_route('laboratuvar', l_route)}) | `{lab['lang_badge']}` | {len(lab['files'])} | {dept_cell} |\n"
        )
        readme_rel = f"{lab['dir']}/README.md"
        raw_l = _read_source_md(readme_rel)
        san_l = sanitize_markdown_body(raw_l, readme_rel, l_route, route_by_rel_path) if raw_l else ""
        f_route_l = f"fakulteler/{faculty_slug_by_key[lab['container']]}"
        dept_in_lab = _dept_link(d_obj_l, l_route) if d_obj_l else lab["discipline_slug"]
        l_fm = (
            f"---\ntitle: {yaml_str(lab['title'])}\n"
            f"description: {yaml_str(c_obj_l['title'] + ' — ' + lab['lang_badge'] + ' uygulama kodları')}\n"
            f"sidebar:\n  order: {idx_lab}\n---\n\n"
        )
        l_parts = [
            l_fm,
            f"**Fakülte:** [{c_obj_l['title']}]({rel_route(l_route, f_route_l)}) · "
            f"**Bölüm:** {dept_in_lab} · **Teknoloji:** `{lab['lang_badge']}` · **Dosya:** `{len(lab['files'])}`\n\n---\n\n",
        ]
        if san_l:
            l_parts.append(san_l + "\n\n---\n\n")
        l_parts.append("## Kaynak Kod Dosyaları\n\n")
        for code_fn in lab["files"]:
            code_rel = f"{lab['dir']}/{code_fn}"
            code_txt = _read_source_md(code_rel)
            ext = posixpath.splitext(code_fn)[1].lower()
            code_lang = lang_map.get(ext, "text")
            l_parts.append(f"### `{code_fn}`\n\n")
            l_parts.append(_fence_code(code_txt, code_lang, code_fn))
        generated_files[f"laboratuvar/{l_slug}.md"] = "".join(l_parts)
    generated_files["laboratuvar/index.md"] = "".join(lab_idx_lines)

    # 4d. Ek Alan Rehberleri & Ders Kaynakları (`ek-kaynaklar/index.md` + 12 pages)
    extra_idx_lines = [
        frontmatter(
            {
                "title": f"{len(EXTRA_CURRICULUM_DOCS)} Ek Alan Rehberi & Ders Kaynağı",
                "description": "Mimarlık stüdyo rehberleri, AI hukuku metinleri, iktisat derin anlatım/grafik/sözlük ve mühendislik biyolojisi.",
            }
        )
        + "Ana ders modülleri ve monograflara ek olarak hazırlanan tüm yardımcı rehberler, grafiksel iktisat anlatımları ve stüdyo kılavuzları:\n\n"
        + "| Kaynak | Fakülte | Bağlı Bölüm |\n| :--- | :--- | :--- |\n"
    ]
    for idx_ex, (ex_path, ex_slug, ex_title, ex_cont, ex_dept) in enumerate(EXTRA_CURRICULUM_DOCS, 1):
        ex_route = f"ek-kaynaklar/{ex_slug}"
        c_obj_ex = container_by_key[ex_cont]
        d_obj_ex = discipline_by_slug.get(ex_dept)
        dept_idx_cell = _dept_link(d_obj_ex, "ek-kaynaklar") if d_obj_ex else ex_dept
        fac_idx_cell = f"[{c_obj_ex['title']}]({rel_route('ek-kaynaklar', f'fakulteler/{faculty_slug_by_key[ex_cont]}')})"
        extra_idx_lines.append(
            f"| [{ex_title}]({rel_route('ek-kaynaklar', ex_route)}) | {fac_idx_cell} | {dept_idx_cell} |\n"
        )
        raw_ex = _read_source_md(ex_path)
        san_ex = sanitize_markdown_body(raw_ex, ex_path, ex_route, route_by_rel_path) if raw_ex else ""
        ex_fm = (
            f"---\ntitle: {yaml_str(ex_title)}\n"
            f"description: {yaml_str(c_obj_ex['title'] + ' — yardımcı müfredat ve alan rehberi')}\n"
            f"sidebar:\n  order: {idx_ex}\n---\n\n"
        )
        dept_ex_link = _dept_link(d_obj_ex, ex_route) if d_obj_ex else ex_dept
        fac_ex_link = f"[{c_obj_ex['title']}]({rel_route(ex_route, f'fakulteler/{faculty_slug_by_key[ex_cont]}')})"
        generated_files[f"ek-kaynaklar/{ex_slug}.md"] = (
            ex_fm
            + f"**Fakülte:** {fac_ex_link} · **Bölüm:** {dept_ex_link}\n\n---\n\n"
            + san_ex
        )
    generated_files["ek-kaynaklar/index.md"] = "".join(extra_idx_lines)

    # 5. Polimatik Rotalar (`rotalar/index.md` + 6 tracks)
    track_idx_lines = [
        frontmatter(
            {
                "title": "6 Disiplinlerarası Polimatik Rota",
                "description": "Fakülteler arası sentez ve uzmanlaşma haritaları.",
            }
        )
        + "![Takımyıldız Bulutsusu](../../../assets/uaos_constellation_nebula.png)\n\n"
        + "UAOS çok disiplinli ustalığı desteklemek için 6 çekirdek polimatik rota sunar:\n\n"
        + "| # | Rota | Açıklama | Disiplin Sayısı |\n| :---: | :--- | :--- | :---: |\n"
    ]
    for t in tracks:
        t_slug = track_slug_by_id[t["id"]]
        t_route = f"rotalar/{t_slug}"
        track_idx_lines.append(
            f"| {t['order']:02d} | [{t['title']}]({rel_route('rotalar', t_route)}) | {t['subtitle']} | {len(t['slugs'])} |\n"
        )
        t_lines = [
            frontmatter(
                {
                    "title": t["title"],
                    "description": t["subtitle"],
                    "sidebar": {"order": t["order"]},
                }
            )
            + f"{t['subtitle']}\n\n## Rota Üyesi Disiplinler\n\n"
            + "| Sıra | Disiplin | Fakülte | Modül | Monograf |\n| :---: | :--- | :--- | :---: | :---: |\n"
        ]
        # Build per-track Markdown carefully with correct YAML frontmatter
        t_fm = (
            f"---\ntitle: {yaml_str(t['title'])}\ndescription: {yaml_str(t['subtitle'])}\n"
            f"sidebar:\n  order: {t['order']}\n---\n\n"
        )
        t_banner = TRACK_BANNER_BY_ID.get(t["id"])
        t_banner_md = f"![{t_banner[1]}](../../../assets/{t_banner[0]})\n\n" if t_banner else ""
        t_body = [f"{t_banner_md}{t['subtitle']}\n\n## Rota Üyesi Disiplinler\n\n| Sıra | Disiplin | Fakülte | Ders Modülü | Monograf |\n| :---: | :--- | :--- | :---: | :---: |\n"]
        for step_idx, d_slug in enumerate(t["slugs"], 1):
            d = discipline_by_slug.get(d_slug)
            if not d:
                continue
            f_link = rel_route(t_route, f"fakulteler/{faculty_slug_by_key[d['container']]}")
            d_label = _dept_link(d, t_route)
            t_body.append(
                f"| {step_idx} | {d_label} | [{d['container_title']}]({f_link}) | {d['course_module_count']} | {len(d['research_papers'])} |\n"
            )
        generated_files[f"rotalar/{t_slug}.md"] = t_fm + "".join(t_body)
    generated_files["rotalar/index.md"] = "".join(track_idx_lines)

    # 6. 21 Fakülte (`fakulteler/index.md` + 21 faculty pages)
    fac_idx_lines = [
        frontmatter(
            {
                "title": "21 Tematik Fakülte",
                "description": f"ULUĞ çatısı altındaki 5 akademik sütun ve {stats['containers']} ana fakülte konteyneri.",
            }
        )
        + "![Takımyıldız Atlası](../../../assets/uaos_constellation_nebula.png)\n\n"
    ]
    for pillar in ACADEMIC_PILLARS:
        p_num = f"{pillar['order']:02d}"
        fac_idx_lines.append(f"## {p_num}. {pillar['title']}\n\n{pillar['subtitle']}\n\n")
        fac_idx_lines.append("| # | Fakülte | Disiplin | Ders Modülü | Monograf |\n| :---: | :--- | :---: | :---: | :---: |\n")
        row_idx = 0
        for c_key in pillar["containers"]:
            c = container_by_key.get(c_key)
            if not c:
                continue
            row_idx += 1
            f_slug = faculty_slug_by_key[c["key"]]
            f_route = f"fakulteler/{f_slug}"
            clean_fac_title = _clean_heading(c["title"])
            fac_idx_lines.append(
                f"| {row_idx:02d} | [{clean_fac_title}]({rel_route('fakulteler', f_route)}) | {c['dept_count']} | {c['course_module_count']} | {c['monograph_count']} |\n"
            )
        fac_idx_lines.append("\n")

    for c_idx, c in enumerate(containers, 1):
        f_slug = faculty_slug_by_key[c["key"]]
        f_route = f"fakulteler/{f_slug}"
        clean_fac_title = _clean_heading(c["title"])
        c_discs = sorted([d for d in disciplines if d["container"] == c["key"]], key=lambda x: x["name"])
        c_mods = [cm for cm in course_modules if cm["container"] == c["key"]]
        c_monos = [m for m in monographs if m["container"] == c["key"]]

        f_body = [
            f"---\ntitle: {yaml_str(clean_fac_title)}\ndescription: {yaml_str(c['summary'] or clean_fac_title)}\n"
            f"sidebar:\n  order: {c_idx}\n---\n\n"
        ]
        if c["summary"]:
            f_body.append(f"{c['summary']}\n\n")
        if c["quote"]:
            f_body.append(f"> {c['quote']}\n\n")
        f_body.append(
            f"**Özet:** `{len(c_discs)}` disiplin · `{len(c_mods)}` ders modülü · `{len(c_monos)}` araştırma monografı\n\n"
        )
        f_body.append("## Bağlı Disiplinler\n\n| Disiplin | Kademe | Modül | Monograf | Seviye |\n| :--- | :---: | :---: | :---: | :--- |\n")
        for d in c_discs:
            d_label = _dept_link(d, f_route)
            lvl = "Amiral (7/7)" if d["is_full_tier"] else "Standart"
            f_body.append(f"| {d_label} | {d['tier_count']} | {d['course_module_count']} | {len(d['research_papers'])} | {lvl} |\n")
        if c_mods:
            f_body.append("\n## Ders Modülleri\n\n")
            for cm in c_mods:
                m_route = f"moduller/{module_slug_by_id[cm['id']]}"
                f_body.append(f"- [{cm['title']}]({rel_route(f_route, m_route)}) — *{cm['discipline_name']}* (`{cm['tier'][:2]}`)\n")
        if c_monos:
            f_body.append("\n## Araştırma Monografları\n\n")
            for m in c_monos:
                n_route = f"monograflar/{mono_slug_by_id[m['id']]}"
                f_body.append(f"- [{m['title']}]({rel_route(f_route, n_route)}) — *{m['discipline_name']}* (~{m['read_min']} dk)\n")
        generated_files[f"fakulteler/{f_slug}.md"] = "".join(f_body)
    generated_files["fakulteler/index.md"] = "".join(fac_idx_lines)

    # 7. Amiral Bölümler (`amiral/index.md` + 26 flagships)
    amiral_idx_lines = [
        frontmatter(
            {
                "title": f"{len(flagships)} Amiral Bölüm (7/7 Tam Müfredat)",
                "description": "21/21 fakültede tüm 00–06 kademeleri modüllerle doldurulmuş tam kapsamlı bölümler.",
            }
        )
        + "![ULUĞ Semerkant Gözlemevi](../../../assets/ulug_samarkand_banner.png)\n\n"
        + "| # | Bölüm | Fakülte | Ders Modülü | Monograf |\n| :---: | :--- | :--- | :---: | :---: |\n"
    ]
    for a_idx, d in enumerate(flagships, 1):
        a_slug = flagship_slug_by_dept[d["slug"]]
        a_route = f"amiral/{a_slug}"
        f_route = f"fakulteler/{faculty_slug_by_key[d['container']]}"
        amiral_idx_lines.append(
            f"| {a_idx:02d} | [{d['name']}]({rel_route('amiral', a_route)}) | [{d['container_title']}]({rel_route('amiral', f_route)}) | {d['course_module_count']} | {len(d['research_papers'])} |\n"
        )
        raw_dept = _read_source_md(d["readme_path"]) if d["readme_path"] else ""
        sanitized_dept = sanitize_markdown_body(raw_dept, d["readme_path"], a_route, route_by_rel_path) if raw_dept else ""
        dept_mods = [cm for cm in course_modules if cm["discipline_slug"] == d["slug"] and cm["container"] == d["container"]]
        mod_links = "".join(
            f"- [{cm['title']}]({rel_route(a_route, 'moduller/' + module_slug_by_id[cm['id']])}) (`{cm['tier']}`)\n"
            for cm in dept_mods
        )
        mono_links = "".join(
            f"- [{m['title']}]({rel_route(a_route, 'monograflar/' + mono_slug_by_id[m['id']])}) (~{m['read_min']} dk)\n"
            for m in monographs
            if m["discipline_slug"] == d["slug"] and m["container"] == d["container"]
        )
        a_fm = (
            f"---\ntitle: {yaml_str(d['name'])}\n"
            f"description: {yaml_str(d['container_title'] + ' — 7/7 Tam Müfredatlı Amiral Bölüm')}\n"
            f"sidebar:\n  order: {a_idx}\n---\n\n"
        )
        b_route = f"bolumler/{bolum_slug_by_key[(d['container'], d['slug'])]}"
        nav_box = (
            f"**Fakülte:** [{d['container_title']}]({rel_route(a_route, f_route)}) · "
            f"**7 Kademe Görünümü:** [Bölüm Kademe Rehberi]({rel_route(a_route, b_route)})\n\n"
        )
        a_extras = extras_by_dept.get((d["container"], d["slug"]), [])
        a_labs = labs_by_dept.get((d["container"], d["slug"]), [])
        extra = ""
        if mod_links:
            extra += f"\n## 00–06 Kademe Ders Modülleri\n\n{mod_links}"
        if mono_links:
            extra += f"\n## Bağlı Araştırma Monografları\n\n{mono_links}"
        if a_extras or a_labs:
            extra += "\n## Ek Alan Rehberleri & Kod Laboratuvarları\n\n"
            for ex_s, ex_t in a_extras:
                extra += f"- **Ek Rehber:** [{ex_t}]({rel_route(a_route, 'ek-kaynaklar/' + ex_s)})\n"
            for lab in a_labs:
                extra += f"- **Kod Laboratuvarı:** [{lab['title']}]({rel_route(a_route, 'laboratuvar/' + lab['slug'])}) (`{lab['lang_badge']}`)\n"
        generated_files[f"amiral/{a_slug}.md"] = a_fm + nav_box + extra + ("\n---\n\n" + sanitized_dept if sanitized_dept else "")
    generated_files["amiral/index.md"] = "".join(amiral_idx_lines)

    # 8. 156 Ders Modülü (`moduller/index.md` + 156 pages)
    mod_idx_lines = [
        frontmatter(
            {
                "title": f"{len(course_modules)} Ders Modülü",
                "description": "21 fakültenin 00–06 kademelerinden tam metin ders modülleri.",
            }
        )
        + "![Araştırma Kütüphanesi](../../../assets/uaos_research_library.png)\n\n"
        + "| Kod | Ders Modülü | Bölüm | Fakülte | Kademe | Okuma |\n| :---: | :--- | :--- | :--- | :---: | :---: |\n"
    ]
    for idx_m, cm in enumerate(course_modules, 1):
        m_slug = module_slug_by_id[cm["id"]]
        m_route = f"moduller/{m_slug}"
        f_route = f"fakulteler/{faculty_slug_by_key[cm['container']]}"
        mod_idx_lines.append(
            f"| `{cm['id']}` | [{cm['title']}]({rel_route('moduller', m_route)}) | {cm['discipline_name']} | "
            f"[{cm['container_title']}]({rel_route('moduller', f_route)}) | `{cm['tier'][:2]}` | ~{cm['read_min']} dk |\n"
        )
        raw_mod = _read_source_md(cm["path"])
        sanitized_mod = sanitize_markdown_body(raw_mod, cm["path"], m_route, route_by_rel_path)
        clean_mod_title = _clean_heading(cm["title"])
        m_fm = (
            f"---\ntitle: {yaml_str(clean_mod_title)}\n"
            f"description: {yaml_str(cm['container_title'] + ' / ' + cm['discipline_name'] + ' — ' + cm['tier_label'])}\n"
            f"sidebar:\n  order: {idx_m}\n---\n\n"
        )
        b_route_m = f"bolumler/{bolum_slug_by_key[(cm['container'], cm['discipline_slug'])]}"
        dept_target_m = (
            f"amiral/{flagship_slug_by_dept[cm['discipline_slug']]}"
            if cm["discipline_slug"] in flagship_slug_by_dept
            else b_route_m
        )
        meta_bar = (
            f"**Fakülte:** [{cm['container_title']}]({rel_route(m_route, f_route)}) · "
            f"**Disiplin:** [{cm['discipline_name']}]({rel_route(m_route, dept_target_m)}) · "
            f"**Kademe:** `{cm['tier']}` · "
            f"**Okuma:** ~{cm['read_min']} dk\n\n---\n\n"
        )
        generated_files[f"moduller/{m_slug}.md"] = m_fm + meta_bar + sanitized_mod
    generated_files["moduller/index.md"] = "".join(mod_idx_lines)

    # 9. 50 Araştırma Monografı (`monograflar/index.md` + 50 pages)
    mono_idx_lines = [
        frontmatter(
            {
                "title": f"{len(monographs)} Araştırma Monografı",
                "description": "21/21 fakülteden ileri araştırma raporları ve teknik monograflar.",
            }
        )
        + "![Çalışma Sığınağı](../../../assets/uaos_study_sanctuary.png)\n\n"
        + "| Kod | Monograf | Disiplin | Fakülte | Odak | Okuma |\n| :---: | :--- | :--- | :--- | :--- | :---: |\n"
    ]
    for idx_n, m in enumerate(monographs, 1):
        n_slug = mono_slug_by_id[m["id"]]
        n_route = f"monograflar/{n_slug}"
        f_route = f"fakulteler/{faculty_slug_by_key[m['container']]}"
        tags_str = ", ".join(m["focus_tags"][:3]) if m["focus_tags"] else "-"
        mono_idx_lines.append(
            f"| `{m['id']}` | [{m['title']}]({rel_route('monograflar', n_route)}) | {m['discipline_name']} | "
            f"[{m['container_title']}]({rel_route('monograflar', f_route)}) | {tags_str} | ~{m['read_min']} dk |\n"
        )
        raw_mono = _read_source_md(m["path"])
        sanitized_mono = sanitize_markdown_body(raw_mono, m["path"], n_route, route_by_rel_path)
        clean_mono_title = _clean_heading(m["title"])
        n_fm = (
            f"---\ntitle: {yaml_str(clean_mono_title)}\n"
            f"description: {yaml_str(m['container_title'] + ' / ' + m['discipline_name'] + ' araştırma monografı')}\n"
            f"sidebar:\n  order: {idx_n}\n---\n\n"
        )
        b_route_n = f"bolumler/{bolum_slug_by_key[(m['container'], m['discipline_slug'])]}"
        dept_target_n = (
            f"amiral/{flagship_slug_by_dept[m['discipline_slug']]}"
            if m["discipline_slug"] in flagship_slug_by_dept
            else b_route_n
        )
        meta_bar = (
            f"**Fakülte:** [{m['container_title']}]({rel_route(n_route, f_route)}) · "
            f"**Disiplin:** [{m['discipline_name']}]({rel_route(n_route, dept_target_n)}) · "
            f"**Odak:** {tags_str} · "
            f"**Okuma:** ~{m['read_min']} dk\n\n---\n\n"
        )
        generated_files[f"monograflar/{n_slug}.md"] = n_fm + meta_bar + sanitized_mono
    generated_files["monograflar/index.md"] = "".join(mono_idx_lines)

    # 10. 374 Akademik Bölüm (`bolumler/index.md` + 374 per-department pages, outside Starlight sidebar)
    bolum_idx_lines = [
        frontmatter(
            {
                "title": f"{len(disciplines)} Akademik Bölüm",
                "description": f"5 akademik sütun ve {stats['containers']} fakülte altında gruplanmış tüm {len(disciplines)} bölümün 7 kademeli portal sayfaları.",
            }
        )
        + f"Her biri kendi `00`–`06` kademe ağacına, bağlı ders modüllerine ve araştırma monograflarına bağlanan tüm **{len(disciplines)}** bölüm, **5 akademik sütun** altında gruplanmıştır:\n\n"
    ]
    for pillar in ACADEMIC_PILLARS:
        p_num = f"{pillar['order']:02d}"
        bolum_idx_lines.append(f"## {p_num}. {pillar['title']}\n\n{pillar['subtitle']}\n\n")
        for c_key in pillar["containers"]:
            c = container_by_key.get(c_key)
            if not c:
                continue
            f_slug = faculty_slug_by_key[c["key"]]
            c_discs = sorted([d for d in disciplines if d["container"] == c["key"]], key=lambda x: x["name"])
            clean_fac_title = _clean_heading(c["title"])
            bolum_idx_lines.append(
                f"### [{clean_fac_title}]({rel_route('bolumler', f'fakulteler/{f_slug}')}) ({len(c_discs)})\n\n"
            )
            bolum_idx_lines.append("| Bölüm | Kademe | Ders Modülü | Monograf | Seviye |\n| :--- | :---: | :---: | :---: | :--- |\n")
            for d in c_discs:
                b_slug = bolum_slug_by_key[(d["container"], d["slug"])]
                b_route = f"bolumler/{b_slug}"
                lvl = "Amiral (7/7)" if d["is_full_tier"] else "Standart"
                bolum_idx_lines.append(
                    f"| [{d['name']}]({rel_route('bolumler', b_route)}) | {d['tier_count']} | {d['course_module_count']} | {len(d['research_papers'])} | {lvl} |\n"
                )
            bolum_idx_lines.append("\n")
    generated_files["bolumler/index.md"] = "".join(bolum_idx_lines)

    for d in sorted(disciplines, key=lambda x: (x["container"], x["slug"])):
        b_slug = bolum_slug_by_key[(d["container"], d["slug"])]
        b_route = f"bolumler/{b_slug}"
        f_route = f"fakulteler/{faculty_slug_by_key[d['container']]}"
        c_obj = container_by_key[d["container"]]

        b_fm = frontmatter(
            {
                "title": d["name"],
                "description": f"{d['container_title']} — {d['name']} bölümü: 7 kademeli çalışma rehberi ve müfredat",
            }
        )
        meta = (
            f"**Fakülte:** [{d['container_title']}]({rel_route(b_route, f_route)}) · "
            f"**Kademe:** `{d['tier_count']}/7` · "
            f"**Ders Modülü:** `{d['course_module_count']}` · "
            f"**Monograf:** `{len(d['research_papers'])}`\n\n"
        )
        intro_parts = []
        if c_obj.get("summary"):
            intro_parts.append(f"{c_obj['summary']}\n\n")
        if c_obj.get("quote"):
            intro_parts.append(f"> {c_obj['quote']}\n\n")
        intro_md = "".join(intro_parts)

        aside = ""
        if d["slug"] in flagship_slug_by_dept:
            a_link = rel_route(b_route, "amiral/" + flagship_slug_by_dept[d["slug"]])
            aside = (
                ":::tip[⭐ Amiral Bölüm]\n"
                f"Bu bölüm tüm 00–06 kademeleri tamamlanmış amiral portallardan biridir. [Amiral Bölüm Portalını Aç →]({a_link})\n"
                ":::\n\n"
            )

        tiers_by_code = {}
        for t in d.get("tiers", []):
            code = str(t.get("code", ""))[:2]
            if code:
                tiers_by_code.setdefault(code, []).append(t)

        table_lines = [
            "## 7 Kademeli Müfredat Özeti\n\n",
            "| Kademe | Akademik Rol | Bölüm İçeriği | Çalışma Rehberi |\n",
            "| :--- | :--- | :--- | :--- |\n",
        ]
        detail_lines = ["\n## Kademe Bazlı Çalışma Rehberi\n\n"]
        tmpl_link = rel_route(b_route, "ders-sablonu")
        contrib_link = rel_route(b_route, "katki-rehberi")

        for code in sorted(TIER_NAMES.keys()):
            role = TIER_NAMES[code]
            matching = tiers_by_code.get(code, [])
            content_links = []
            for t in matching:
                for f in t.get("files", []):
                    fname = f.get("filename", "")
                    if fname.endswith(".md") and fname.lower() != "readme.md":
                        raw_t = f.get("title") or fname
                        f_title = raw_t.replace("|", " ").replace("[", "(").replace("]", ")")
                        target_r = route_by_rel_path.get(f.get("path", ""))
                        if target_r:
                            content_links.append(f"[{f_title}]({rel_route(b_route, target_r)})")

            content_cell = ", ".join(content_links) if content_links else "Fakülte Rehberi"
            guide_anchor = f"#kademe-{code}"
            table_lines.append(f"| `{code}` | {role} | {content_cell} | [Kademe {code} →]({guide_anchor}) |\n")

            guide_desc, guide_out = TIER_STUDY_GUIDE.get(
                code,
                ("Temel ilke ve uygulamalı çalışma hattı", "Bütüncül kavram ve problem çözme becerisi"),
            )
            detail_lines.append(f'<a id="kademe-{code}"></a>\n\n')
            detail_lines.append(f"### Kademe {code} — {role}\n\n")
            detail_lines.append(
                f"**Kapsam:** **{d['name']}** (*{c_obj['title']}*) kapsamında {guide_desc.lower()}.\n\n"
                f"**Beklenen Çıktı:** {guide_out}.\n\n"
            )
            if content_links:
                detail_lines.append("**Bölüm Modülleri & Monograflar:**\n\n")
                for cl in content_links:
                    detail_lines.append(f"- {cl}\n")
                detail_lines.append("\n")
            else:
                rec_mods = [
                    cm for cm in fac_mods_by_container_tier.get((d["container"], code), [])
                    if cm["discipline_slug"] != d["slug"]
                ][:2]
                if not rec_mods:
                    rec_mods = [
                        cm for cm in fac_mods_by_container.get(d["container"], [])
                        if cm["discipline_slug"] != d["slug"]
                    ][:2]
                rec_monos = [
                    m for m in fac_monos_by_container.get(d["container"], [])
                    if m["discipline_slug"] != d["slug"]
                ][:2]
                if rec_mods or rec_monos:
                    detail_lines.append(f"**{c_obj['title']} Çerçevesinde İlgili Modüller & Monograflar:**\n\n")
                    for cm in rec_mods:
                        cm_r = "moduller/" + module_slug_by_id[cm["id"]]
                        detail_lines.append(
                            f"- [{cm['title']}]({rel_route(b_route, cm_r)}) — *{cm['discipline_name']}* (~{cm['read_min']} dk)\n"
                        )
                    for m in rec_monos:
                        m_r = "monograflar/" + mono_slug_by_id[m["id"]]
                        detail_lines.append(
                            f"- [{m['title']}]({rel_route(b_route, m_r)}) — *{m['discipline_name']}* Monografı (~{m['read_min']} dk)\n"
                        )
                    detail_lines.append("\n")
                detail_lines.append(
                    f"Bu kademeye yeni içerik eklemek için [Ders Modülü Şablonu]({tmpl_link}) "
                    f"ve [Katkı Rehberi]({contrib_link}) sayfalarından yararlanabilirsiniz.\n\n"
                )

        dept_extras = extras_by_dept.get((d["container"], d["slug"]), [])
        dept_labs = labs_by_dept.get((d["container"], d["slug"]), [])
        extra_section_md = ""
        if dept_extras or dept_labs:
            ex_bullets = []
            for ex_s, ex_t in dept_extras:
                ex_bullets.append(f"- **Ek Rehber:** [{ex_t}]({rel_route(b_route, 'ek-kaynaklar/' + ex_s)})\n")
            for lab in dept_labs:
                ex_bullets.append(
                    f"- **Kod Laboratuvarı:** [{lab['title']}]({rel_route(b_route, 'laboratuvar/' + lab['slug'])}) (`{lab['lang_badge']}`)\n"
                )
            extra_section_md = "\n## Ek Alan Rehberleri & Kod Laboratuvarları\n\n" + "".join(ex_bullets)

        member_tracks = [t for t in tracks if d["slug"] in t["slugs"]]
        tracks_md = ""
        if member_tracks:
            tracks_md = "\n## Polimatik Rotalar\n\n" + "".join(
                f"- [{t['title']}]({rel_route(b_route, 'rotalar/' + track_slug_by_id[t['id']])})\n"
                for t in member_tracks
            )

        siblings = sorted(
            [s for s in disciplines if s["container"] == d["container"] and s["slug"] != d["slug"]],
            key=lambda x: x["name"],
        )
        siblings_md = ""
        if siblings:
            sib_links = " · ".join(
                f"[{s['name']}]({rel_route(b_route, 'bolumler/' + bolum_slug_by_key[(s['container'], s['slug'])])})"
                for s in siblings
            )
            siblings_md = f"\n## Aynı Fakültedeki Bölümler ({c_obj['title']})\n\n{sib_links}\n"

        generated_files[f"bolumler/{b_slug}.md"] = (
            b_fm + meta + intro_md + aside + "".join(table_lines) + "".join(detail_lines) + extra_section_md + tracks_md + siblings_md
        )

    os.makedirs(SITE_DOCS_DIR, exist_ok=True)
    written = 0
    for rel_out in sorted(generated_files.keys()):
        if _write_text_if_changed(os.path.join(SITE_DOCS_DIR, rel_out.replace("/", os.sep)), generated_files[rel_out]):
            written += 1
    removed = _prune_stale_files(SITE_DOCS_DIR, set(generated_files.keys()))

    print(
        f"[OK] Starlight içeriği senkronize edildi: {len(generated_files)} sayfa "
        f"(yazılan={written}, silinen={removed}, {stats['containers']} Fakülte, "
        f"{len(flagships)} Amiral, {stats['course_modules']} Modül, {stats['monographs']} Monograf)"
    )
    return {
        "total_pages": len(generated_files),
        "written": written,
        "removed": removed,
        "stats": stats,
        "flagship_count": len(flagships),
    }


if __name__ == "__main__":
    sync_starlight_site()
