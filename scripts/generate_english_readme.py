#!/usr/bin/env python3
"""
University Courses (UC) - English Overview README Generator
Universal Academic Operating System & Solopreneur Knowledge Architecture
"""
import os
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
    discover_all_monographs,
)

CONTAINER_EN_META: dict[str, dict[str, str]] = {
    'askeri_bilimler_ve_savunma_teknolojileri': {
        'title': '⚔️ Defense Industry, Military Doctrine & Strategy',
        'short': '⚔️ Defense',
        'summary': 'War doctrine, electronic warfare, cyber defense, intelligence analysis, and strategic command & control',
    },
    'edebiyat_ve_diller': {
        'title': '📚 Philology, Linguistics & World Literature',
        'short': '📚 Philology & Languages',
        'summary': 'World languages, comparative literature, classical philology, translation studies, and linguistic analysis',
    },
    'epistemik': {
        'title': '👁️ Epistemic Vision & Philosophy of Knowledge',
        'short': '👁️ Epistemic',
        'summary': 'Knowledge ontology, philosophical inquiry, mind architecture, and Personal Knowledge Management (PKM)',
    },
    'genel': {
        'title': '📂 General Methodology, Archive & Shared Foundations',
        'short': '📂 General',
        'summary': 'Disaster management, international academic exchange, and professional transition methodology',
    },
    'guzel_sanatlar': {
        'title': '🖼️ Fine Arts, Aesthetics & Visual Culture',
        'short': '🖼️ Fine Arts',
        'summary': 'Philosophy of aesthetics, visual arts, traditional crafts, photography, and digital performing arts',
    },
    'hukuk_bilimi': {
        'title': '⚖️ Justice, Legal Theory & Regulatory Architecture',
        'short': '⚖️ Law & Jurisprudence',
        'summary': 'Constitutional, public, and private law, maritime law, AI regulation, and algorithmic liability',
    },
    'ilahiyat_ve_din': {
        'title': '📚 Theology, History of Religions & Comparative Philosophy',
        'short': '📚 Theology',
        'summary': 'Comparative religion, kalam, philosophical theology, and classical wisdom traditions',
    },
    'iletisim': {
        'title': '📡 Communication, Media Ecology & Digital Narrative',
        'short': '📡 Communication',
        'summary': 'Media ecology, journalism, digital storytelling, public relations, and audiovisual broadcasting',
    },
    'kariyer_ve_sertifikasyonlar': {
        'title': '🚀 Career, Portfolio, Standards & Certifications',
        'short': '🚀 Career & Certs',
        'summary': 'Cloud architecture (AWS/Azure/GCP), cybersecurity, finance (CFA), project management (PMP), and language credentials',
    },
    'meta_muhendislik': {
        'title': '🛠️ Engineering & Advanced Technology Sciences',
        'short': '🛠️ Engineering',
        'summary': 'Computer science, AI, aerospace, nuclear, biomedical, mechatronics, and frontier engineering disciplines',
    },
    'meta_yetkinlikler_ve_gelisim': {
        'title': '🧠 Meta-Mind, Autonomous Will & Cognitive Discipline',
        'short': '🧠 Meta-Mind',
        'summary': 'Stoicism, Monk Mode discipline, accelerated learning, financial literacy, and strategic negotiation',
    },
    'mimarlik_ve_tasarim': {
        'title': '🏛️ Architecture, Design & Spatial Urbanism',
        'short': '🏛️ Architecture & Design',
        'summary': 'Spatial design, urban planning, industrial design, visual communication, and computational architecture',
    },
    'ogretmenlik': {
        'title': '🎓 Faculty of Education, Pedagogy & Didactics',
        'short': '🎓 Education',
        'summary': 'Pedagogy, educational technology, didactics, special education, and psychological counseling',
    },
    'on_lisans_programlari': {
        'title': '📋 Vocational College & Applied Technical Disciplines',
        'short': '📋 Associate Programs',
        'summary': 'Applied technical specialization, clinical technology, industrial production, and field engineering skills',
    },
    'ozel_arastirma_alanlari': {
        'title': '🔬 Special Research, Fusion & Frontier Disciplines',
        'short': '🔬 Frontier Research',
        'summary': 'Quantum engineering, BCI, longevity, Web3/zk-SNARKs, fintech AI, space mining, and climate tech',
    },
    'saglik': {
        'title': '🩺 Health Sciences, Clinical Medicine & Life Sciences',
        'short': '🩺 Health Sciences',
        'summary': 'Clinical medicine, pharmacy, molecular genetics, biomedical safety, rehabilitation, and precision medicine',
    },
    'sosyal_ve_beseri_bilimler': {
        'title': '⚖️ Social, Human, Administrative & Behavioral Sciences',
        'short': '⚖️ Social Sciences',
        'summary': 'Economics, psychology, sociology, history, philosophy, international relations, and MIS',
    },
    'spor_bilimleri': {
        'title': '🏅 Sports Sciences, Kinetics & Physical Performance',
        'short': '🏅 Sports Sciences',
        'summary': 'Kinetic performance, training science, biomechanics, recreation, and sports management',
    },
    'tarim_ve_ziraat_bilimleri': {
        'title': '🌱 Agriculture, Agronomy, Biosystems & Natural Sciences',
        'short': '🌱 Agriculture',
        'summary': 'Soil science, plant protection, biological breeding, animal science, and sustainable agro-ecosystems',
    },
    'temel_bilimler': {
        'title': '🧪 Fundamental Natural Sciences (Physics, Chemistry, Mathematics)',
        'short': '🧪 Natural Sciences',
        'summary': 'Mathematics, theoretical physics, quantum chemistry, structural biology, astronomy, and statistics',
    },
    'turizm_ve_gastronomi': {
        'title': '🏨 Tourism, Hospitality & Culinary Arts',
        'short': '🏨 Tourism & Culinary',
        'summary': 'Culinary science, coffee engineering, hospitality management, and international tourism strategy',
    },
}


def generate_english_readme() -> None:
    """Generate the bilingual English overview README.en.md deterministically."""
    total_containers = 0
    total_depts = 0
    total_tiers = 0
    total_course_modules = 0
    full_tier_depts = 0
    container_dept_counts: dict[str, int] = {}
    course_modules_by_container: dict[str, int] = {c: 0 for c in CANONICAL_CONTAINERS}

    for folder in CANONICAL_CONTAINERS:
        c_path = os.path.join(ROOT_DIR, folder)
        if not os.path.isdir(c_path):
            continue
        total_containers += 1
        depts = sorted([
            d for d in os.listdir(c_path)
            if os.path.isdir(os.path.join(c_path, d)) and not d.startswith('.')
        ])
        container_dept_counts[folder] = len(depts)
        total_depts += len(depts)
        for d in depts:
            dp = os.path.join(c_path, d)
            tiers = [
                t for t in os.listdir(dp)
                if os.path.isdir(os.path.join(dp, t))
                and t.startswith(('00_', '01_', '02_', '03_', '04_', '05_', '06_'))
            ]
            total_tiers += len(tiers)
            covered_codes = set()
            for t in tiers:
                tp = os.path.join(dp, t)
                for fname in os.listdir(tp):
                    if (
                        fname.endswith('.md')
                        and fname.lower() != 'readme.md'
                        and os.path.isfile(os.path.join(tp, fname))
                    ):
                        covered_codes.add(t[:2])
                        if not fname.startswith('arastirma_'):
                            total_course_modules += 1
                            course_modules_by_container[folder] = course_modules_by_container.get(folder, 0) + 1
            if len(covered_codes) == 7:
                full_tier_depts += 1

    monographs = discover_all_monographs(ROOT_DIR)
    total_monographs = len(monographs)

    monograph_counts_by_container: dict[str, int] = {c: 0 for c in CANONICAL_CONTAINERS}
    for m in monographs:
        c = m['container']
        monograph_counts_by_container[c] = monograph_counts_by_container.get(c, 0) + 1

    container_rows = []
    for idx, folder in enumerate(CANONICAL_CONTAINERS, 1):
        if folder not in container_dept_counts:
            continue
        en_meta = CONTAINER_EN_META.get(folder, {})
        fallback_meta = CONTAINER_META.get(folder, {})
        c_title = en_meta.get('title', fallback_meta.get('title', format_dept_name(folder)))
        c_summary = en_meta.get('summary', fallback_meta.get('summary', ''))
        d_count = container_dept_counts[folder]
        cm_count = course_modules_by_container.get(folder, 0)
        m_count = monograph_counts_by_container.get(folder, 0)
        container_rows.append(
            f"| **{idx:02d}** | [{c_title}](./{folder}/README.md) | {c_summary} | **{d_count}** | **{cm_count}** | **{m_count}** |"
        )
    containers_table = "\n".join(container_rows)

    monograph_rows = []
    for idx, m in enumerate(monographs, 1):
        c_short = CONTAINER_EN_META.get(m['container'], {}).get('short', m['container_short'])
        monograph_rows.append(
            f"| **{idx:02d}** | [{m['title']}](./{m['rel_path']}) | {m['dept_name']} ({c_short}) | {m['focus']} |"
        )
    monographs_table = "\n".join(monograph_rows)

    content = f"""<div align="center">

![UAOS Banner](assets/uaos_hero_banner.png)

# 🌌 UNIVERSITY COURSES (UC)
### *Universal Academic Operating System & Solopreneur Knowledge Architecture* 🌐🧬🏗️

🇬🇧 **English** · [🇹🇷 Türkçe (Ana Sürüm)](./readme.md) · [🚀 Live Astro Starlight Portal](https://bahattinyunus.github.io/university-courses/) ([Fallback](./docs/index.html))

[![Live Portal](https://img.shields.io/badge/LIVE_PORTAL-Astro_Starlight-12b8c4?style=for-the-badge&logo=astro&logoColor=white)](https://bahattinyunus.github.io/university-courses/)
[![Version](https://img.shields.io/badge/CORE-v5.5--POLYMATH-00A9E0?style=for-the-badge&logo=target)](./)
[![Architect](https://img.shields.io/badge/ARCHITECT-Bahattin_Yunus_%C3%87etin-D4AF37?style=for-the-badge&logo=codeforces&logoColor=white)](https://github.com/bahattinyunus)
[![Scope](https://img.shields.io/badge/SCOPE-{total_depts}_Disciplines-18453B?style=for-the-badge&logo=rocket)](./SUMMARY.md)
[![Modules](https://img.shields.io/badge/TIERS-{total_tiers}_Tiers-6f42c1?style=for-the-badge&logo=diagram)](./SUMMARY.md)
[![Course Modules](https://img.shields.io/badge/COURSE_MODULES-{total_course_modules}_Modules-0e7490?style=for-the-badge&logo=bookstack&logoColor=white)](https://bahattinyunus.github.io/university-courses/)
[![Monographs](https://img.shields.io/badge/MONOGRAPHS-{total_monographs}_Research_Papers-ff69b4?style=for-the-badge&logo=googlescholar&logoColor=white)](./assets/curriculum_index.json)
[![License](https://img.shields.io/badge/LICENSE-MIT-2ea44f?style=for-the-badge&logo=open-source-initiative&logoColor=white)](./LICENSE)

<br/>

| 🏛️ Faculty Containers | 📚 Academic Disciplines | ⚙️ Modular Tiers | 📘 Course Modules | 🔬 Research Monographs |
| :---: | :---: | :---: | :---: | :---: |
| **`{total_containers}` Containers** | **`{total_depts}` Disciplines** | **`{total_tiers}` Tiers (`00-06`)** | **`{total_course_modules}` Modules (`21/21`)** | **`{total_monographs}` Master Monographs** |

</div>

---

## 📜 Manifesto & Architecture Overview

**University Courses (UC)** is not a passive folder of lecture notes. It is an open-source **Universal Academic Operating System (UAOS)** and **Solopreneur Knowledge Architecture** designed for independent researchers, engineers, and modern polymaths.

Conventional higher education locks learners into narrow vertical silos. UAOS unifies the polymathic spirit of the Classical & Islamic Golden Age, the synthesis of the Renaissance, and modern computational rigor behind a single deterministic directory protocol.

> [!IMPORTANT]
> **Why an Academic Operating System?**  
> Every one of the **{total_depts} academic disciplines** across all **{total_containers} faculty containers** implements the exact same **7-Tier Standardized Protocol (`00–06`)**. A software engineer can cross into bioinformatics or AI law, and a physician can transition into machine learning or systems engineering, with zero structural friction.

### ⚙️ The Standardized 7-Tier Protocol (`00–06`)

| Tier | Standard Prefix | Curriculum Role |
| :---: | :--- | :--- |
| **`00`** | `00_Akademik_Hazirlik_ve_Dil` | Academic terminology, foundational prerequisites, and bilingual scientific literacy |
| **`01`** | `01_Temel_Bilimler_*` | Core mathematical, physical, philosophical, and methodological axioms |
| **`02`** | `02_Alan_Dersleri*` | Domain-specific core courses, laboratory work, and engineering practice |
| **`03`** | `03_Secmeli_ve_Ileri_Uygulama` | Niche electives, frontier toolchains, and applied system design |
| **`04`** | `04_Arastirma_ve_Bitirme` | Capstone projects and deep research monographs (`arastirma_*.md`) |
| **`05`** | `05_Lisansustu_ve_Akademik_Kariyer` | Graduate research tracks, peer-review preparation, and scholarly synthesis |
| **`06`** | `06_Sertifikasyon_ve_Endustriyel_Standartlar` | Global industry certifications, regulatory standards, and production readiness |

### 🧠 Key Architectural Pillars

* **Zero-Dependency Python CLI:** All indexing, generation, search, and verification tooling in [`scripts/`](./scripts/) runs purely on the Python standard library — zero external `pip` dependencies required.
* **Obsidian & PKM Ready:** 100% plain-text Markdown (`.md`) with relative links, LaTeX math, and Mermaid architecture diagrams, ready to be opened directly as an **Obsidian Vault** for Graph View exploration and Zettelkasten synthesis.
* **Automated Integrity & CI/CD:** Every container, department, tier, relative link, monograph threshold, and generated artifact is continuously verified by [`scripts/final_sanity_check.py`](./scripts/final_sanity_check.py) and [`tests/test_integrity.py`](./tests/test_integrity.py).

---

## 🌐 Live Astro Starlight Portal & CLI Quickstart

<div align="center">
  <a href="https://bahattinyunus.github.io/university-courses/">
    <img src="assets/uaos_portal_hero_v6.png" alt="UAOS v5.5 Live Astro Starlight Portal" width="100%" />
  </a>
  <sub><i>Live on GitHub Pages via official Astro 7 + Starlight, Pagefind instant search, Expressive Code, and KaTeX math rendering.</i></sub>
</div>

Explore all **{total_containers} containers**, **{total_depts} disciplines**, **{total_tiers} modules**, and **{total_monographs} research monographs** online or directly from your terminal:

* **Live Portal:** **[https://bahattinyunus.github.io/university-courses/](https://bahattinyunus.github.io/university-courses/)** ([21 Faculties](https://bahattinyunus.github.io/university-courses/fakulteler/) · [374 Disciplines](https://bahattinyunus.github.io/university-courses/disiplinler/) · [156 Course Modules](https://bahattinyunus.github.io/university-courses/moduller/) · [50 Monographs](https://bahattinyunus.github.io/university-courses/monograflar/) · [6 Polymath Tracks](https://bahattinyunus.github.io/university-courses/rotalar/))
* **Official Astro Starlight Workspace (`site/`):** Synced automatically via [`scripts/sync_starlight_site.py`](./scripts/sync_starlight_site.py) and deployed by [`.github/workflows/deploy-pages.yml`](./.github/workflows/deploy-pages.yml), with static fallback at [`docs/index.html`](./docs/index.html) and [`docs/.nojekyll`](./docs/.nojekyll).
* **Master Navigation Index:** Browse [`SUMMARY.md`](./SUMMARY.md) or query [`assets/curriculum_index.json`](./assets/curriculum_index.json).
* **Full Turkish Encyclopedia:** Read the primary Turkish edition at [`readme.md`](./readme.md).

```bash
# Regenerate hubs, curriculum index, SUMMARY.md, Knowledge Explorer, both READMEs, and verify integrity
python scripts/manage_repo.py --build-all

# Launch the interactive zero-dependency CLI curriculum & monograph navigator
python scripts/search_curriculum.py --interactive

# List all 7/7 full-tier flagship portals and search course modules
python scripts/search_curriculum.py --flagships
python scripts/search_curriculum.py --modules --tier 02

# Run the complete repository integrity test suite
python -m unittest discover -s tests -v
```

---

## 🏛️ 21 Faculty Containers Overview

Each container below links to its dedicated faculty hub (`<container>/README.md`) with curated scholar quotes, department tables, and localized research monographs:

| # | Faculty Container | Focus & Scope | Disciplines | Course Modules | Monographs |
| :---: | :--- | :--- | :---: | :---: | :---: |
{containers_table}

---

## 🔬 {total_monographs} Master Research Monographs

Every one of the **{total_monographs} research monographs** (`arastirma_*.md`) covers frontier mathematical, algorithmic, and theoretical foundations with LaTeX equations, Mermaid architecture diagrams, canonical bibliographies, and reference implementations:

| No | Research Monograph | Discipline & Container | Focus & Key Models |
| :---: | :--- | :--- | :--- |
{monographs_table}

---

## 🛤️ 6 Interdisciplinary Polymath Learning Tracks

Synthesize high-leverage cross-domain mastery without being confined to a single faculty:

| Track | Target Profile | Recommended Discipline Chain (Direct Access) |
| :--- | :--- | :--- |
| **🤖 1. AI & Cognitive Systems** | AI Architect & AGI Researcher | [Mathematics](./temel_bilimler/matematik/) ➔ [Computer Eng.](./meta_muhendislik/bilgisayar_muhendisligi/) ➔ [AI & Data Eng.](./meta_muhendislik/yapay_zeka_ve_veri_muhendisligi/) ➔ [BCI](./ozel_arastirma_alanlari/bci/) ➔ [Psychology](./sosyal_ve_beseri_bilimler/psikoloji/) ➔ [Philosophy](./sosyal_ve_beseri_bilimler/felsefe/) |
| **🚀 2. Space, Aerospace & Advanced Energy** | Deep-Tech Systems Engineer | [Physics](./temel_bilimler/fizik/) ➔ [Astronomy & Space](./temel_bilimler/astronomi_ve_uzay_bilimleri/) ➔ [Aerospace Eng.](./meta_muhendislik/havacilik_ve_uzay_muhendisligi/) ➔ [Control & Automation](./meta_muhendislik/kontrol_ve_otomasyon_muhendisligi/) ➔ [Nuclear Energy](./meta_muhendislik/nukleer_enerji_muhendisligi/) ➔ [Space Mining](./ozel_arastirma_alanlari/uzay_madenciligi_ve_lojistigi/) |
| **🛡️ 3. Cyber Sovereignty & Strategic Defense** | Cyber Defense & Cryptography Specialist | [Software Eng.](./meta_muhendislik/yazilim_muhendisligi/) ➔ [Cybersecurity Eng.](./meta_muhendislik/siber_guvenlik_muhendisligi/) ➔ [Quantum Cryptography](./ozel_arastirma_alanlari/kuantum_iletisim_ve_kriptografi/) ➔ [Electronic Warfare](./askeri_bilimler_ve_savunma_teknolojileri/siber_savunma_ve_elektronik_harp/) ➔ [Advanced OSINT](./ozel_arastirma_alanlari/osint_ileri_seviye/) ➔ [Law & AI Ethics](./ozel_arastirma_alanlari/hukuk_ve_ai_etigi/) |
| **🧬 4. Biotechnology & Longevity** | Computational Biology & Precision Medicine | [Biology](./temel_bilimler/biyoloji/) ➔ [Chemistry](./temel_bilimler/kimya/) ➔ [Molecular Biology](./saglik/molekuler_biyoloji_ve_genetik/) ➔ [Bioinformatics](./ozel_arastirma_alanlari/biyoinformatik/) ➔ [Biomedical Eng.](./meta_muhendislik/biyomedikal_muhendisligi/) ➔ [Bio-Hacking & Longevity](./ozel_arastirma_alanlari/bio_hacking_ve_longevity/) ➔ [Medicine](./saglik/tip/) |
| **💼 5. Solopreneur Leverage & FinTech** | Independent Founder & Systems Strategist | [Economics](./sosyal_ve_beseri_bilimler/iktisat/) ➔ [Financial Eng.](./meta_muhendislik/finans_muhendisligi/) ➔ [FinTech AI](./ozel_arastirma_alanlari/fintek_ai/) ➔ [Blockchain & Web3](./ozel_arastirma_alanlari/blokzincir_ve_web3/) ➔ [Monk Mode](./meta_yetkinlikler_ve_gelisim/monk_mode_disiplin_sistemi/) ➔ [Negotiation & Persuasion](./meta_yetkinlikler_ve_gelisim/muzakere_ve_ikna_sanati/) |
| **🏛️ 6. Civilization, Aesthetics & Spatial Design** | Design Philosopher & Cultural Architect | [History](./sosyal_ve_beseri_bilimler/tarih/) ➔ [Mind Architecture](./epistemik/zihin_mimarisi/) ➔ [Architecture](./mimarlik_ve_tasarim/mimarlik/) ➔ [Urban & Regional Planning](./mimarlik_ve_tasarim/sehir_ve_bolge_planlama/) ➔ [Industrial Design](./mimarlik_ve_tasarim/endustriyel_tasarim/) ➔ [Art History](./sosyal_ve_beseri_bilimler/sanat_tarihi/) |

---

## 📚 Academic Citation (BibTeX)

If you reference this academic operating system, curriculum architecture, or research monographs in your scholarly or technical work, please cite [`CITATION.cff`](./CITATION.cff) or use the BibTeX entry below:

```bibtex
@dataset{{cetin_2026_uaos,
  author       = {{Çetin, Bahattin Yunus}},
  title        = {{University Courses (UC): Universal Academic Operating System \\& Solopreneur Knowledge Architecture}},
  year         = {{2026}},
  version      = {{5.5.0}},
  publisher    = {{GitHub}},
  url          = {{https://github.com/bahattinyunus/university-courses}},
  license      = {{MIT}}
}}
```

---

## 🤝 Contributing & Community Governance

UAOS grows through collective scholarship and open science. Please review [`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening a Pull Request and [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md) for community standards.

---

<div align="center">

## ⚖️ License

This project is licensed under the **MIT License** — knowledge is the shared heritage of humanity. See [`LICENSE`](./LICENSE) for full terms.

**Architecture & Design**  
### Bahattin Yunus Çetin  
*Software Engineer & Researcher*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/bahattinyunuscetin)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/bahattinyunus)
[![Arat Dynamics](https://img.shields.io/badge/Arat_Dynamics-06111F?style=for-the-badge&logo=github&logoColor=E2B86B)](https://github.com/ARAT-DYNAMICS)

<br/>

<!-- ARAT-DYNAMICS-BRAND -->
<a href="https://github.com/ARAT-DYNAMICS">
  <img src="assets/arat-dynamics-footer.svg" width="100%" alt="University Courses (UAOS) — Arat Dynamics" />
</a>
<br/>
<sub>
  <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> ·
  <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a> ·
  Building What Comes Next · © 2024–2026 Universal Academic Operating System (UAOS) ·
  <a href="#readme">↑ Back to Top</a>
</sub>
<!-- /ARAT-DYNAMICS-BRAND -->

</div>
"""

    output_path = os.path.join(ROOT_DIR, 'README.en.md')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(
        f"README.en.md generated successfully. Total: {total_containers} containers, "
        f"{total_depts} depts, {total_tiers} tiers, {total_course_modules} course modules, {total_monographs} monographs."
    )


if __name__ == "__main__":
    generate_english_readme()
