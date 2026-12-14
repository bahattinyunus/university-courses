#!/usr/bin/env python3
"""
University Courses (UC) - Evrensel Akademik Arama, İnceleme ve Müfredat İndeksleyici
Bu araç tüm fakülte konteynerlerini, akademik disiplinleri, kademeleri ve ileri araştırma monograflarını tarar, arar ve inceler.
"""

import os
import re
import sys
import json
import argparse

# Safe stdout encoding for Windows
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
    TIER_NAMES,
    normalize_text,
    format_dept_name,
    extract_monograph_metadata,
)

INDEX_PATH = os.path.join(ROOT_DIR, 'assets', 'curriculum_index.json')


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


def build_index() -> list:
    """Tüm repository ağacını tarar ve yapılandırılmış JSON indeksi oluşturur."""
    os.makedirs(os.path.dirname(INDEX_PATH), exist_ok=True)
    index_data = []

    for container_key in CANONICAL_CONTAINERS:
        c_path = os.path.join(ROOT_DIR, container_key)
        if not os.path.isdir(c_path):
            continue

        container_title = CONTAINER_META[container_key]['title']
        depts = sorted([
            d for d in os.listdir(c_path)
            if os.path.isdir(os.path.join(c_path, d)) and not d.startswith('.')
        ])
        for dept_slug in depts:
            dept_path = os.path.join(c_path, dept_slug)
            rel_path = f"{container_key}/{dept_slug}"
            name = format_dept_name(dept_slug)
            readme_path = os.path.join(dept_path, 'README.md')
            has_custom_readme = os.path.isfile(readme_path) and os.path.getsize(readme_path) > 1500

            # Discover tiers & research monographs
            tiers = []
            research_papers = []
            course_module_count = 0
            covered_tier_codes = set()
            tokens = set()
            tokens.update(dept_slug.lower().split('_'))
            tokens.update(normalize_text(name).split())
            tokens.add(container_key.lower())
            tokens.add(normalize_text(container_title))

            for t_dir in sorted(os.listdir(dept_path)):
                tp = os.path.join(dept_path, t_dir)
                if os.path.isdir(tp) and t_dir.startswith(('00_', '01_', '02_', '03_', '04_', '05_', '06_')):
                    tier_code = t_dir[:2]
                    tier_label = TIER_NAMES.get(tier_code, t_dir[3:].replace('_', ' '))

                    tier_files = []
                    for tf in sorted(os.listdir(tp)):
                        if tf.endswith('.md') and tf.lower() != 'readme.md':
                            full_fpath = os.path.join(tp, tf)
                            if not os.path.isfile(full_fpath):
                                continue
                            f_path = f"{rel_path}/{t_dir}/{tf}"
                            covered_tier_codes.add(tier_code)
                            if tf.startswith('arastirma_'):
                                meta = extract_monograph_metadata(full_fpath)
                                title = meta.get("title") or tf.replace('arastirma_', '').replace('.md', '').replace('_', ' ').title()
                                focus = meta.get("focus", "")
                                file_bytes = meta.get("bytes", os.path.getsize(full_fpath) if os.path.isfile(full_fpath) else 0)

                                tier_files.append({"filename": tf, "path": f_path, "title": title})
                                research_papers.append({
                                    "title": title,
                                    "filename": tf,
                                    "path": f_path,
                                    "tier": tier_code,
                                    "focus": focus,
                                    "bytes": file_bytes,
                                })
                                tokens.update(normalize_text(title).split())
                                tokens.update(tf.replace('.md', '').split('_'))
                                if focus:
                                    tokens.update(normalize_text(focus).split())
                            else:
                                doc_title = _extract_doc_title(full_fpath, tf)
                                tier_files.append({"filename": tf, "path": f_path, "title": doc_title})
                                course_module_count += 1
                                tokens.update(normalize_text(doc_title).split())
                                tokens.update(tf.replace('.md', '').split('_'))

                    tiers.append({
                        "code": tier_code,
                        "dir": t_dir,
                        "label": tier_label,
                        "path": f"{rel_path}/{t_dir}",
                        "files": tier_files
                    })

            is_full_tier = len(covered_tier_codes) == 7

            entry = {
                "slug": dept_slug,
                "name": name,
                "container": container_key,
                "container_title": container_title,
                "path": rel_path,
                "tier_count": len(tiers),
                "monograph_count": len(research_papers),
                "course_module_count": course_module_count,
                "is_full_tier": is_full_tier,
                "has_custom_readme": has_custom_readme,
                "tiers": tiers,
                "research_papers": research_papers,
                "tokens": sorted(list(tokens))
            }
            index_data.append(entry)

    with open(INDEX_PATH, 'w', encoding='utf-8') as f:
        json.dump(index_data, f, ensure_ascii=False, indent=2, sort_keys=True)

    return index_data

def load_index() -> list:
    if os.path.exists(INDEX_PATH):
        try:
            with open(INDEX_PATH, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return build_index()

def search_curriculum(query: str, container_filter: str = None, limit: int = 20) -> list:
    """Sorgu ile disiplinleri arar."""
    index = load_index()
    norm_query = normalize_text(query).strip()
    if not norm_query:
        return []
    words = norm_query.split()

    results = []
    for item in index:
        if container_filter and item['container'] != container_filter:
            continue

        norm_name = normalize_text(item['name'])
        norm_slug = normalize_text(item['slug'])
        norm_slug_spaces = norm_slug.replace('_', ' ')
        item_str = normalize_text(f"{item['name']} {item['slug']} {item['container_title']}")

        score = 0
        # Exact slug/name match
        if norm_query in (norm_name, norm_slug, norm_slug_spaces):
            score += 25
        # Normalized phrase match
        if norm_query in item_str:
            score += 15
        # Monograph title/focus match
        for rp in item.get("research_papers", []):
            rp_str = normalize_text(f"{rp.get('title', '')} {rp.get('focus', '')}")
            if norm_query in rp_str or (len(words) > 1 and all(w in rp_str for w in words)):
                score += 8
        # Course module title match
        for tier in item.get("tiers", []):
            for f in tier.get("files", []):
                fname = f.get("filename", "")
                if fname.startswith("arastirma_"):
                    continue
                mod_str = normalize_text(f"{f.get('title', '')} {fname}")
                if norm_query in mod_str:
                    score += 6
                elif len(words) > 1 and all(w in mod_str for w in words):
                    score += 3
        # Individual word & token matches
        item_tokens = item.get('tokens', [])
        for w in words:
            if w in item_str:
                score += 3
            if any(w in t for t in item_tokens):
                score += 2

        if score > 0:
            results.append((score, item))

    results.sort(key=lambda x: (-x[0], x[1]['container'], x[1]['slug']))
    return [r[1] for r in results[:limit]]

def get_all_research_papers():
    """Tüm depodaki araştırma monograflarını sıralı liste olarak döndürür."""
    index = load_index()
    all_papers = []
    for item in index:
        for rp in item.get("research_papers", []):
            all_papers.append((item, rp))
    # Sort deterministically by container then title
    all_papers.sort(key=lambda x: (x[0]['container'], x[1]['title']))
    return all_papers

def get_all_course_modules():
    """Tüm depodaki kademe ders ve uygulama modüllerini (monograflar hariç) sıralı liste olarak döndürür."""
    index = load_index()
    all_modules = []
    for item in index:
        for tier in item.get("tiers", []):
            for f in tier.get("files", []):
                fname = f.get("filename", "")
                if fname.endswith(".md") and fname.lower() != "readme.md" and not fname.startswith("arastirma_"):
                    all_modules.append((item, tier, f))
    all_modules.sort(key=lambda x: (x[0]['container'], x[0]['slug'], x[1]['code'], x[2]['filename']))
    return all_modules

def get_flagship_disciplines():
    """7/7 tam kademe kapsamına (00-06) sahip tüm amiral gemisi disiplinleri döndürür."""
    index = load_index()
    flagships = []
    for item in index:
        is_full = item.get("is_full_tier")
        if is_full is None:
            covered = {
                tier.get("code")
                for tier in item.get("tiers", [])
                if any(
                    f.get("filename", "").endswith(".md") and f.get("filename", "").lower() != "readme.md"
                    for f in tier.get("files", [])
                )
            }
            is_full = len(covered) == 7
        if is_full:
            flagships.append(item)
    flagships.sort(key=lambda x: (x['container'], x['slug']))
    return flagships

def list_all_course_modules(tier_filter: str = None, container_filter: str = None, as_json: bool = False) -> list:
    """Tüm ders ve uygulama modüllerini listeler (isteğe bağlı kademe/konteyner filtresi ile)."""
    modules = get_all_course_modules()
    filtered = []
    for item, tier, f in modules:
        if tier_filter and tier.get("code") != tier_filter:
            continue
        if container_filter and item.get("container") != container_filter:
            continue
        filtered.append({
            "title": f.get("title", f.get("filename", "")),
            "filename": f.get("filename", ""),
            "path": f.get("path", ""),
            "tier": tier.get("code", ""),
            "tier_label": tier.get("label", ""),
            "department": item.get("name", ""),
            "slug": item.get("slug", ""),
            "container": item.get("container", ""),
            "container_title": item.get("container_title", ""),
        })

    if as_json:
        print(json.dumps(filtered, ensure_ascii=False, indent=2, sort_keys=True))
        return filtered

    print("=" * 80)
    print(f" 📘 UAOS DERS VE UYGULAMA MODÜLLERİ ({len(filtered)} Modül)")
    print("=" * 80)
    for idx, m in enumerate(filtered, 1):
        print(f"[{idx:03d}] [{m['tier']}] {m['title']}")
        print(f"      Disiplin : {m['department']} ({m['container_title']})")
        print(f"      Dosya    : ./{m['path']}")
    print("=" * 80)
    return filtered

def search_modules(query: str, tier_filter: str = None, container_filter: str = None, limit: int = 20, as_json: bool = False) -> list:
    """Ders ve uygulama modülleri içinde başlık, kademe veya disipline göre arama yapar."""
    modules = get_all_course_modules()
    norm_query = normalize_text(query).strip()
    words = norm_query.split()

    scored = []
    if norm_query:
        for item, tier, f in modules:
            if tier_filter and tier.get("code") != tier_filter:
                continue
            if container_filter and item.get("container") != container_filter:
                continue

            norm_title = normalize_text(f.get("title", ""))
            norm_file = normalize_text(f.get("filename", ""))
            norm_tier = normalize_text(f"{tier.get('code', '')} {tier.get('label', '')}")
            norm_dept = normalize_text(f"{item.get('name', '')} {item.get('slug', '')} {item.get('container_title', '')}")
            combined = f"{norm_title} {norm_file} {norm_tier} {norm_dept}"

            score = 0
            if norm_query in norm_title:
                score += 20
            if norm_query in norm_dept:
                score += 10
            if norm_query in norm_file:
                score += 6
            for w in words:
                if w in norm_title:
                    score += 5
                elif w in norm_dept:
                    score += 3
                elif w in combined:
                    score += 2

            if score > 0:
                scored.append((score, item, tier, f))

    scored.sort(key=lambda x: (-x[0], x[1]['container'], x[1]['slug'], x[2]['code'], x[3]['filename']))
    top = scored[:limit]
    payload = [
        {
            "score": sc,
            "title": f.get("title", f.get("filename", "")),
            "filename": f.get("filename", ""),
            "path": f.get("path", ""),
            "tier": tier.get("code", ""),
            "tier_label": tier.get("label", ""),
            "department": item.get("name", ""),
            "slug": item.get("slug", ""),
            "container": item.get("container", ""),
            "container_title": item.get("container_title", ""),
        }
        for sc, item, tier, f in top
    ]

    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
        return payload

    print("=" * 80)
    print(f" 📘 DERS MODÜLÜ ARAMA SONUÇLARI: '{query}' ({len(payload)} Eşleşme)")
    print("=" * 80)
    if not payload:
        print("  Belirtilen sorguyla eşleşen ders modülü bulunamadı.")
        print("  İpucu: 'LEED', 'UEFA', 'DRFM', 'Maillard', 'SymPy', 'AWS' gibi terimler deneyin.")
        print("=" * 80)
        return payload

    for idx, m in enumerate(payload, 1):
        print(f"\n[{idx:02d}] [{m['tier']} - {m['tier_label']}] {m['title']}")
        print(f"     Disiplin : {m['department']} ({m['container_title']})")
        print(f"     Dosya    : ./{m['path']}")
    print("\n" + "=" * 80)
    return payload

def list_flagships(as_json: bool = False) -> list:
    """7/7 tam kademe kapsamına sahip tüm amiral gemisi disiplinleri listeler."""
    flagships = get_flagship_disciplines()
    payload = [
        {
            "name": d.get("name", ""),
            "slug": d.get("slug", ""),
            "container": d.get("container", ""),
            "container_title": d.get("container_title", ""),
            "path": d.get("path", ""),
            "monograph_count": len(d.get("research_papers", [])),
            "course_module_count": sum(
                1
                for tier in d.get("tiers", [])
                for f in tier.get("files", [])
                if not f.get("filename", "").startswith("arastirma_")
            ),
        }
        for d in flagships
    ]

    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
        return payload

    print("=" * 90)
    print(f" ⭐ 7/7 TAM KADEMELİ (00-06) AMİRAL DİSİPLİNLER ({len(payload)} Disiplin)")
    print("=" * 90)
    print(f" {'#':<3} {'DİSİPLİN':<42} {'KONTEYNER':<28} {'MONO':<5} {'DERS'}")
    print("-" * 90)
    for idx, f in enumerate(payload, 1):
        print(f" {idx:<3} {f['name'][:40]:<42} {f['container'][:26]:<28} {f['monograph_count']:<5} {f['course_module_count']}")
    print("=" * 90)
    return payload

def print_results(results: list, query: str):
    print("=" * 70)
    print(f" 🔍 ARAMA SONUÇLARI: '{query}' ({len(results)} Eşleşme)")
    print("=" * 70)

    if not results:
        print("  Belirtilen kriterlere uygun akademik disiplin bulunamadı.")
        print("  İpucu: 'bilgisayar', 'felsefe', 'mimarlık', 'kuantum', 'yapay zeka' gibi anahtar kelimeler deneyin.")
        print("=" * 70)
        return

    for idx, item in enumerate(results, 1):
        print(f"\n[{idx}] 🎓 {item['name']}")
        print(f"    Konteyner: {item['container_title']}")
        print(f"    Konum    : ./{item['path']}/")
        print(f"    Kademeler: {item['tier_count']} Standart Kademe (00-06)")
        if item.get("research_papers"):
            print(f"    🔬 Özgün Araştırma Monografları ({len(item['research_papers'])} Adet):")
            for rp in item["research_papers"]:
                print(f"       • {rp['title']} (./{rp['path']})")
        print(f"    Dizin    : https://github.com/bahattinyunus/university-courses/tree/main/{item['path']}")
    print("\n" + "=" * 70)

def list_all_research_papers():
    """Tüm depodaki ileri seviye araştırma monograflarını listeler."""
    all_papers = get_all_research_papers()
    print("=" * 75)
    print(f" 📚 UAOS İLERİ AKADEMİK VE TEKNOLOJİK ARAŞTIRMA MONOGRAFLARI ({len(all_papers)} Eser)")
    print("=" * 75)
    for idx, (item, rp) in enumerate(all_papers, 1):
        print(f"[{idx:02d}] 📑 {rp['title']}")
        print(f"     Disiplin : {item['name']} ({item['container_title']})")
        if rp.get('focus'):
            print(f"     Odak     : {rp['focus']}")
        print(f"     Dosya    : ./{rp['path']}")
    print("=" * 75)
    print(" 💡 İpucu: Monograf içeriğini doğrudan okumak için: python scripts/search_curriculum.py --read <NO>")
    print("=" * 75)

def list_containers(as_json: bool = False):
    """Tüm 21 konteyneri bölüm ve monograf sayılarıyla listeler."""
    index = load_index()
    stats = {
        c_key: {
            "container": c_key,
            "title": CONTAINER_META[c_key]['title'],
            "short_title": CONTAINER_META[c_key].get('short_title', ''),
            "departments": 0,
            "tiers": 0,
            "monographs": 0,
        }
        for c_key in CANONICAL_CONTAINERS
    }
    for item in index:
        c_key = item['container']
        if c_key in stats:
            stats[c_key]["departments"] += 1
            stats[c_key]["tiers"] += item.get("tier_count", 0)
            stats[c_key]["monographs"] += len(item.get("research_papers", []))

    rows = [stats[c_key] for c_key in CANONICAL_CONTAINERS]
    if as_json:
        print(json.dumps(rows, ensure_ascii=False, indent=2, sort_keys=True))
        return

    total_depts = sum(r["departments"] for r in rows)
    total_tiers = sum(r["tiers"] for r in rows)
    total_monographs = sum(r["monographs"] for r in rows)

    print("=" * 90)
    print(f" 🏛️ UAOS KANONİK FAKÜLTE KONTEYNERLERİ ({len(rows)} Konteyner)")
    print("=" * 90)
    print(f" {'#':<3} {'SLUG':<38} {'BÖLÜM':<7} {'KADEME':<8} {'MONOGRAF':<9} {'BAŞLIK'}")
    print("-" * 90)
    for idx, r in enumerate(rows, 1):
        print(f" {idx:<3} {r['container']:<38} {r['departments']:<7} {r['tiers']:<8} {r['monographs']:<9} {r['title']}")
    print("-" * 90)
    print(f" {'':<3} {'TOPLAM':<38} {total_depts:<7} {total_tiers:<8} {total_monographs:<9}")
    print("=" * 90)

def search_monographs(query: str, limit: int = 20, as_json: bool = False):
    """Tüm araştırma monografları içinde başlık, odak veya disipline göre doğrudan arama yapar."""
    all_papers = get_all_research_papers()
    norm_query = normalize_text(query).strip()
    words = norm_query.split()

    matches = []
    if norm_query:
        for global_idx, (dept_item, rp) in enumerate(all_papers, 1):
            norm_title = normalize_text(rp.get('title', ''))
            norm_focus = normalize_text(rp.get('focus', ''))
            norm_dept = normalize_text(
                f"{dept_item.get('name', '')} {dept_item.get('slug', '')} {dept_item.get('container_title', '')}"
            )
            combined = f"{norm_title} {norm_focus} {norm_dept}"

            score = 0
            if norm_query in norm_title:
                score += 20
            if norm_query in norm_focus:
                score += 12
            if norm_query in norm_dept:
                score += 8
            for w in words:
                if w in norm_title:
                    score += 5
                elif w in norm_focus:
                    score += 4
                elif w in combined:
                    score += 2

            if score > 0:
                matches.append((score, global_idx, dept_item, rp))

    matches.sort(key=lambda x: (-x[0], x[1]))
    top_matches = matches[:limit]

    if as_json:
        payload = [
            {
                "index": global_idx,
                "score": score,
                "title": rp.get("title", ""),
                "focus": rp.get("focus", ""),
                "path": rp.get("path", ""),
                "bytes": rp.get("bytes", 0),
                "department": dept_item.get("name", ""),
                "container": dept_item.get("container", ""),
                "container_title": dept_item.get("container_title", ""),
            }
            for score, global_idx, dept_item, rp in top_matches
        ]
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
        return

    print("=" * 75)
    print(f" 🔬 MONOGRAF ARAMA SONUÇLARI: '{query}' ({len(top_matches)} Eşleşme)")
    print("=" * 75)
    if not top_matches:
        print("  Belirtilen sorguyla eşleşen araştırma monografı bulunamadı.")
        print("  İpucu: 'kuantum', 'CRISPR', 'Paxos', 'zk-SNARKs', 'LLM' gibi terimler deneyin.")
        print("=" * 75)
        return

    for _score, global_idx, dept_item, rp in top_matches:
        print(f"\n[{global_idx:02d}] 📑 {rp['title']}")
        print(f"     Disiplin : {dept_item['name']} ({dept_item['container_title']})")
        if rp.get('focus'):
            print(f"     Odak     : {rp['focus']}")
        print(f"     Dosya    : ./{rp['path']}")
    print("\n" + "=" * 75)
    print(" 💡 İpucu: Okumak için: python scripts/search_curriculum.py --read <NO>")
    print("=" * 75)

def print_statistics():
    """Depo genelindeki istatistikleri ve konteyner dağılımını gösterir."""
    index = load_index()
    all_papers = get_all_research_papers()
    
    total_depts = len(index)
    total_tiers = sum(item.get("tier_count", 0) for item in index)
    total_papers = len(all_papers)
    total_modules = sum(
        1
        for item in index
        for tier in item.get("tiers", [])
        for f in tier.get("files", [])
        if f.get("filename", "").endswith(".md")
        and f.get("filename", "").lower() != "readme.md"
        and not f.get("filename", "").startswith("arastirma_")
    )
    full_tier_count = len(get_flagship_disciplines())
    
    container_stats = {}
    for item in index:
        c_key = item['container']
        if c_key not in container_stats:
            container_stats[c_key] = {
                "title": item['container_title'],
                "depts": 0,
                "tiers": 0,
                "papers": 0,
                "modules": 0
            }
        container_stats[c_key]["depts"] += 1
        container_stats[c_key]["tiers"] += item.get("tier_count", 0)
        container_stats[c_key]["papers"] += len(item.get("research_papers", []))
        container_stats[c_key]["modules"] += sum(
            1
            for tier in item.get("tiers", [])
            for f in tier.get("files", [])
            if f.get("filename", "").endswith(".md")
            and f.get("filename", "").lower() != "readme.md"
            and not f.get("filename", "").startswith("arastirma_")
        )

    print("=" * 86)
    print(" 📊 UNIVERSITY COURSES (UAOS) - EVRENSEL DİSİPLİN MATRİS İSTATİSTİKLERİ")
    print("=" * 86)
    print(f"  🏛️ Toplam Konteyner Sayısı         : {len(container_stats)} Tematik Fakülte & Küme")
    print(f"  🎓 Toplam Akademik Disiplin       : {total_depts} Alan ({full_tier_count} Adet 7/7 Tam Müfredat)")
    print(f"  📦 Toplam Yapılandırılmış Kademe   : {total_tiers} Modüler Kademe (00-06)")
    print(f"  🔬 İleri Araştırma Monografları    : {total_papers} Derin Bilimsel Monograf")
    print(f"  📘 Ders ve Uygulama Modülleri      : {total_modules} Ders ve Uygulama Modülü")
    print("=" * 86)
    print(f" {'#':<3} {'KONTEYNER / FAKÜLTE':<43} {'ALAN':<7} {'MONO':<7} {'DERS'}")
    print("-" * 86)
    for idx, (c_key, s) in enumerate(sorted(container_stats.items(), key=lambda x: x[1]['depts'], reverse=True), 1):
        clean_title = s['title']
        if len(clean_title) > 40:
            clean_title = clean_title[:37] + "..."
        print(f" {idx:<3} {clean_title:<43} {s['depts']:<7} {s['papers']:<7} {s['modules']}")
    print("=" * 86)

def print_discipline_tree(query: str):
    """Bir disiplinin kademe ve dosya ağacını ASCII formatında terminale yazdırır."""
    results = search_curriculum(query, limit=1)
    if not results:
        print(f"[!] '{query}' ile eşleşen bir disiplin bulunamadı.")
        return

    item = results[0]
    dept_full_path = os.path.join(ROOT_DIR, item['path'])

    print("=" * 75)
    print(f" 🌳 AKADEMİK DİSİPLİN AĞACI: {item['name']}")
    print(f"    Konteyner: {item['container_title']}")
    print(f"    Konum    : ./{item['path']}/")
    print("=" * 75)
    print(f"└── {item['slug']}/")

    if not os.path.isdir(dept_full_path):
        print("    [!] Dizin bulunamadı.")
        return

    subdirs = sorted([d for d in os.listdir(dept_full_path) if os.path.isdir(os.path.join(dept_full_path, d))])
    for s_idx, s_dir in enumerate(subdirs):
        is_last_s = (s_idx == len(subdirs) - 1)
        s_pref = "    └── " if is_last_s else "    ├── "
        c_pref = "        " if is_last_s else "    │   "
        
        # Check tier label
        t_code = s_dir[:2]
        label = TIER_NAMES.get(t_code, s_dir)
        print(f"{s_pref}{s_dir}/ ({label})")

        subpath = os.path.join(dept_full_path, s_dir)
        files = sorted([f for f in os.listdir(subpath) if os.path.isfile(os.path.join(subpath, f)) and not f.startswith('.')])
        for f_idx, fn in enumerate(files):
            is_last_f = (f_idx == len(files) - 1)
            f_pref = c_pref + ("└── " if is_last_f else "├── ")
            icon = "📑 [MONOGRAF]" if fn.startswith("arastirma_") else "📄"
            print(f"{f_pref}{icon} {fn}")
    print("=" * 75)

def read_research_paper(target: str):
    """Numara veya başlık ile seçilen araştırma monografını terminalde görüntüler."""
    all_papers = get_all_research_papers()
    selected_paper = None
    selected_dept = None

    if target.isdigit():
        num = int(target)
        if 1 <= num <= len(all_papers):
            selected_dept, selected_paper = all_papers[num - 1]
        else:
            print(f"[!] Geçersiz monograf numarası: {num}. Geçerli aralık: 1-{len(all_papers)}")
            return
    else:
        norm_t = normalize_text(target)
        for dept, paper in all_papers:
            if norm_t in normalize_text(paper['title']) or norm_t in normalize_text(paper['filename']):
                selected_dept, selected_paper = dept, paper
                break

    if not selected_paper:
        print(f"[!] '{target}' ile eşleşen bir araştırma monografı bulunamadı.")
        return

    full_path = os.path.join(ROOT_DIR, selected_paper['path'])
    if not os.path.isfile(full_path):
        print(f"[!] Dosya bulunamadı: {full_path}")
        return

    print("\n" + "=" * 80)
    print(f" 📖 MONOGRAF OKUYUCU: {selected_paper['title']}")
    print(f" 🏛️ Disiplin : {selected_dept['name']} ({selected_dept['container_title']})")
    print(f" 📂 Konum    : ./{selected_paper['path']}")
    print("=" * 80 + "\n")

    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            content = f.read()
        print(content)
        print("\n" + "=" * 80)
        print(" [SON] Monograf sonuna ulaşıldı.")
        print("=" * 80 + "\n")
    except Exception as e:
        print(f"[!] Dosya okunurken hata oluştu: {e}")

def interactive_mode():
    total_papers = len(get_all_research_papers())
    total_modules = len(get_all_course_modules())
    total_flagships = len(get_flagship_disciplines())
    print("=" * 70)
    print(" 🌌 UAOS INTERAKTİF MÜFREDAT VE DİSİPLİN ARAMA TERMİNALİ")
    print(" Komutlar:")
    print("   :stats, :s          - Depo istatistiklerini görüntüle")
    print("   :containers, :c     - Tüm konteynerleri bölüm ve monograf sayılarıyla listele")
    print(f"   :flagships, :f      - Tüm {total_flagships} adet 7/7 tam kademeli disiplini listele")
    print(f"   :research, :r       - Tüm {total_papers} araştırma monografını listele")
    print(f"   :modules [sorgu]    - Tüm {total_modules} ders modülünü listele veya ara (:mod)")
    print("   :monograph <sorgu>  - Monograflarda başlık, odak veya disiplin ara (:m <sorgu>)")
    print("   :read <NO>          - Belirtilen numaralı monografı oku")
    print("   :tree <disiplin>    - Disiplinin kademe ve dosya ağacını göster")
    print("   :quit, :q           - Çıkış yap")
    print("   <arama terimi>      - Disiplin veya kavram ara")
    print("=" * 70)
    
    while True:
        try:
            query = input("\n🔎 Aramak istediğiniz kavram veya komut: ").strip()
            if not query:
                continue
            if query.lower() in (':q', ':quit', 'q', 'exit', 'quit'):
                print("Görüşmek üzere!")
                break
            if query.lower() in (':s', ':stats'):
                print_statistics()
                continue
            if query.lower() in (':c', ':containers'):
                list_containers()
                continue
            if query.lower() in (':f', ':flagships'):
                list_flagships()
                continue
            if query.lower() in (':r', ':research'):
                list_all_research_papers()
                continue
            if query.lower() in (':modules', ':mod'):
                list_all_course_modules()
                continue
            if query.lower().startswith((':modules ', ':mod ')):
                arg = query.split(maxsplit=1)[1]
                search_modules(arg)
                continue
            if query.lower().startswith((':m ', ':monograph ')):
                arg = query.split(maxsplit=1)[1]
                search_monographs(arg)
                continue
            if query.startswith((':read ', ':o ')):
                arg = query.split(maxsplit=1)[1]
                read_research_paper(arg)
                continue
            if query.startswith((':tree ', ':t ')):
                arg = query.split(maxsplit=1)[1]
                print_discipline_tree(arg)
                continue

            results = search_curriculum(query)
            print_results(results, query)
        except (KeyboardInterrupt, EOFError):
            print("\nÇıkış yapıldı.")
            break

def main():
    parser = argparse.ArgumentParser(description="UAOS Curriculum Search and Navigation Tool")
    parser.add_argument("query", nargs="?", default="", help="Arama sorgusu")
    parser.add_argument("--container", "-c", help="Konteyner filtresi (örn: meta_muhendislik, saglik)")
    parser.add_argument("--containers", "-C", action="store_true", help="Tüm 21 konteyneri bölüm ve monograf sayılarıyla listele")
    parser.add_argument("--flagships", "-F", action="store_true", help="7/7 tam kademeli (00-06) tüm amiral disiplinleri listele")
    parser.add_argument("--modules", "-M", action="store_true", help="Tüm ders ve uygulama modüllerini listele")
    parser.add_argument("--module", help="Ders ve uygulama modülleri içinde ara")
    parser.add_argument("--tier", help="Ders modülü filtresi için kademe kodu (00-06)")
    parser.add_argument("--monograph", "-m", help="Araştırma monografları içinde başlık, odak veya disipline göre ara")
    parser.add_argument("--build-index", action="store_true", help="Arama indeksini (curriculum_index.json) yeniden oluştur")
    parser.add_argument("--interactive", "-i", action="store_true", help="İnteraktif terminal arama modunu başlat")
    parser.add_argument("--limit", "-l", type=int, default=15, help="Maksimum sonuç sayısı")
    parser.add_argument("--json", action="store_true", help="Sonuçları JSON formatında çıktı ver")
    parser.add_argument("--research", "-r", action="store_true", help="Tüm ileri araştırma monograflarını listele")
    parser.add_argument("--stats", "-s", action="store_true", help="Depo genelindeki istatistikleri ve dağılımı göster")
    parser.add_argument("--tree", "-t", help="Belirtilen disiplinin ağaç yapısını göster")
    parser.add_argument("--read", "-o", help="Numara veya başlık ile araştırma monografını oku")

    args = parser.parse_args()

    if args.stats:
        print_statistics()
        return

    if args.containers:
        list_containers(as_json=args.json)
        return

    if args.flagships:
        list_flagships(as_json=args.json)
        return

    if args.modules:
        list_all_course_modules(tier_filter=args.tier, container_filter=args.container, as_json=args.json)
        return

    if args.module:
        search_modules(args.module, tier_filter=args.tier, container_filter=args.container, limit=args.limit, as_json=args.json)
        return

    if args.monograph:
        search_monographs(args.monograph, limit=args.limit, as_json=args.json)
        return

    if args.research:
        list_all_research_papers()
        return

    if args.read:
        read_research_paper(args.read)
        return

    if args.tree:
        print_discipline_tree(args.tree)
        return

    if args.build_index:
        index = build_index()
        print(f"[SUCCESS] Search index built with {len(index)} departments at {INDEX_PATH}")
        return

    if args.interactive or (not args.query and not args.build_index):
        interactive_mode()
        return

    results = search_curriculum(args.query, container_filter=args.container, limit=args.limit)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print_results(results, args.query)

if __name__ == "__main__":
    main()
