#!/usr/bin/env python3
"""
Evrensel Akademik İşletim Sistemi (UAOS) - Repository Management Suite
"""
import argparse
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import CANONICAL_CONTAINERS, ROOT_DIR, discover_all_monographs
from final_sanity_check import final_sanity_check


def _call_build_tiers() -> None:
    from fix_tier_readmes import fix_tier_readmes
    fix_tier_readmes()


def _call_build_hubs() -> None:
    from generate_container_hubs import generate_container_hubs
    generate_container_hubs()


def _call_build_index() -> None:
    from search_curriculum import build_index
    build_index()


def _call_build_summary() -> None:
    from generate_summary import generate_summary
    generate_summary()


def _call_build_explorer() -> None:
    from generate_knowledge_explorer import generate_knowledge_explorer
    generate_knowledge_explorer()


def _call_build_readme() -> None:
    from generate_encyclopedic_readme import generate_encyclopedic_readme
    generate_encyclopedic_readme()


def _call_build_english() -> None:
    from generate_english_readme import generate_english_readme
    generate_english_readme()


def print_repo_stats() -> None:
    """Compute and display repository-wide academic statistics across canonical containers."""
    md_count = 0
    pdf_count = 0
    dirs_count = 0
    container_count = 0
    dept_count = 0
    tier_count = 0
    course_module_count = 0
    full_tier_depts = 0

    for entry in os.listdir(ROOT_DIR):
        ep = os.path.join(ROOT_DIR, entry)
        if os.path.isfile(ep):
            if entry.endswith('.md'):
                md_count += 1
            elif entry.endswith('.pdf'):
                pdf_count += 1

    for container in CANONICAL_CONTAINERS:
        cp = os.path.join(ROOT_DIR, container)
        if not os.path.isdir(cp):
            continue
        container_count += 1
        depts = [
            d for d in os.listdir(cp)
            if os.path.isdir(os.path.join(cp, d)) and not d.startswith('.')
        ]
        dept_count += len(depts)
        for d in depts:
            dp = os.path.join(cp, d)
            tiers = [
                t for t in os.listdir(dp)
                if os.path.isdir(os.path.join(dp, t))
                and t.startswith(('00_', '01_', '02_', '03_', '04_', '05_', '06_'))
            ]
            tier_count += len(tiers)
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
                            course_module_count += 1
            if len(covered_codes) == 7:
                full_tier_depts += 1

        for _, dirs, files in os.walk(cp):
            dirs_count += len(dirs)
            for f in files:
                if f.endswith('.md'):
                    md_count += 1
                elif f.endswith('.pdf'):
                    pdf_count += 1

    monograph_count = len(discover_all_monographs(ROOT_DIR))

    print("==================================================")
    print("      UAOS / UNIVERSITY COURSES REPO STATS        ")
    print("==================================================")
    print(f"Total Containers        : {container_count}")
    print(f"Total Academic Depts    : {dept_count} ({full_tier_depts} full 7/7 tier)")
    print(f"Total Standard Tiers    : {tier_count}")
    print(f"Total Research Monographs: {monograph_count}")
    print(f"Total Course Modules    : {course_module_count}")
    print(f"Total Markdown Files    : {md_count}")
    print(f"Total PDF Files         : {pdf_count}")
    print(f"Total Directories       : {dirs_count}")
    print("==================================================")


def main() -> None:
    parser = argparse.ArgumentParser(description="UAOS Repository Management Suite")
    parser.add_argument("--stats", action="store_true", help="Display repository statistics")
    parser.add_argument("--verify", action="store_true", help="Run repository sanity checks")
    parser.add_argument("--build-tiers", action="store_true", help="Regenerate 00-06 tier README.md files")
    parser.add_argument("--build-hubs", action="store_true", help="Generate container hub README.md files")
    parser.add_argument("--build-readme", action="store_true", help="Generate readme.md")
    parser.add_argument("--build-english", action="store_true", help="Generate README.en.md")
    parser.add_argument("--build-summary", action="store_true", help="Generate SUMMARY.md")
    parser.add_argument("--build-index", action="store_true", help="Generate assets/curriculum_index.json")
    parser.add_argument("--build-explorer", action="store_true", help="Generate docs/index.html Knowledge Explorer")
    parser.add_argument(
        "--build-all",
        action="store_true",
        help="Regenerate tier READMEs, hubs, index, SUMMARY, explorer, readme, README.en.md, and run integrity verification",
    )
    parser.add_argument("--search", "-s", type=str, help="Search curriculum for academic departments or topics")
    parser.add_argument("--research", "-r", action="store_true", help="List all advanced academic and technological research monographs")
    parser.add_argument("--modules", "-M", action="store_true", help="List all structured 00-06 course modules")
    parser.add_argument("--flagships", "-F", action="store_true", help="List all 7/7 full-tier flagship disciplines")
    parser.add_argument("--interactive", "-i", action="store_true", help="Launch interactive CLI curriculum search navigator")

    args = parser.parse_args()

    if args.research:
        from search_curriculum import list_all_research_papers
        list_all_research_papers()
        return

    if args.modules:
        from search_curriculum import list_all_course_modules
        list_all_course_modules()
        return

    if args.flagships:
        from search_curriculum import list_flagships
        list_flagships()
        return

    if args.interactive:
        from search_curriculum import interactive_mode
        interactive_mode()
        return

    if args.search:
        from search_curriculum import print_results, search_curriculum
        results = search_curriculum(args.search)
        print_results(results, args.search)
        return

    if len(sys.argv) == 1 or args.build_all:
        print("[1/8] Updating 00-06 tier READMEs...")
        _call_build_tiers()
        print("[2/8] Generating container hubs...")
        _call_build_hubs()
        print("[3/8] Building assets/curriculum_index.json...")
        _call_build_index()
        print("[4/8] Generating SUMMARY.md...")
        _call_build_summary()
        print("[5/8] Generating docs/index.html...")
        _call_build_explorer()
        print("[6/8] Generating readme.md...")
        _call_build_readme()
        print("[7/8] Generating README.en.md...")
        _call_build_english()
        print("[8/8] Running full repository integrity verification...")
        if not final_sanity_check():
            print("[ERROR] Integrity check failed.")
            sys.exit(1)
        print_repo_stats()
        print("\n[SUCCESS] Full repository build and verification completed successfully!")
        return

    if args.stats:
        print_repo_stats()
    if args.verify:
        if not final_sanity_check():
            sys.exit(1)
    if args.build_tiers:
        _call_build_tiers()
    if args.build_hubs:
        _call_build_hubs()
    if args.build_index:
        _call_build_index()
    if args.build_summary:
        _call_build_summary()
    if args.build_explorer:
        _call_build_explorer()
    if args.build_readme:
        _call_build_readme()
    if args.build_english:
        _call_build_english()


if __name__ == "__main__":
    main()
