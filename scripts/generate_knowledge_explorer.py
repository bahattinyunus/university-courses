#!/usr/bin/env python3
"""
UAOS v5.5 — Web Portal Synchronization & Docs Entry Entrypoint.

Delegates full Astro Starlight portal generation to `sync_starlight_site.py`
and writes a lightweight fallback entrypoint under `docs/index.html`.
"""

import os
import shutil
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from common_metadata import ROOT_DIR
from sync_quartz_site import sync_quartz_site
from sync_starlight_site import PAGES_URL, REPO_URL

DOCS_DIR = os.path.join(ROOT_DIR, "docs")
OUTPUT_PATH = os.path.join(DOCS_DIR, "index.html")


def _cleanup_legacy_mashup() -> None:
    """Remove obsolete hand-rolled web assets under docs/ while preserving .nojekyll."""
    for rel_file in ("styles.css", "app.js"):
        p = os.path.join(DOCS_DIR, rel_file)
        if os.path.isfile(p):
            os.remove(p)
    for rel_dir in ("assets", "modules", "styles"):
        d = os.path.join(DOCS_DIR, rel_dir)
        if os.path.isdir(d):
            shutil.rmtree(d)


def _write_if_changed(path: str, content: str) -> None:
    """Write UTF-8 LF text deterministically only when missing or differing."""
    existing = None
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            existing = fh.read()
    if existing != content:
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)


def _build_fallback_index_html(stats: dict) -> str:
    """Render a minimal, clean fallback entry page pointing to the Astro Starlight portal."""
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>UAOS v5.5 — Evrensel Akademik İşletim Sistemi Portalı</title>
  <meta http-equiv="refresh" content="0; url={PAGES_URL}" />
  <link rel="canonical" href="{PAGES_URL}" />
  <style>
    :root {{ color-scheme: dark; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      background: #080d17;
      color: #dce4f0;
      font-family: system-ui, -apple-system, Segoe UI, sans-serif;
      padding: 2rem;
    }}
    main {{
      max-width: 600px;
      background: #0c1321;
      border: 1px solid rgba(148, 163, 184, 0.22);
      border-radius: 14px;
      padding: 2rem;
      line-height: 1.6;
    }}
    h1 {{ margin-top: 0; font-size: 1.5rem; color: #9ceef4; }}
    .meta {{ color: #94a3b8; font-size: 0.92rem; }}
    .actions {{ display: flex; flex-wrap: wrap; gap: 0.75rem; margin-top: 1.25rem; }}
    a {{
      display: inline-block;
      padding: 0.6rem 1.1rem;
      border-radius: 8px;
      text-decoration: none;
      font-weight: 600;
    }}
    a.primary {{ background: #12b8c4; color: #080d17; }}
    a.secondary {{ border: 1px solid rgba(148, 163, 184, 0.35); color: #dce4f0; }}
  </style>
</head>
<body>
  <main>
    <h1>UAOS v5.5 — Evrensel Akademik İşletim Sistemi</h1>
    <p>Bu portal artık resmi <strong>Quartz 4</strong> bilgi grafiği altyapısı ile <code>site/</code> altından yayınlanmaktadır.</p>
    <p class="meta">{stats['containers']} Fakülte · {stats['disciplines']} Disiplin · {stats['modules']} Kademe · {stats['course_modules']} Ders Modülü · {stats['monographs']} Araştırma Monografı</p>
    <div class="actions">
      <a class="primary" href="{PAGES_URL}">ULUĞ Portalına Git →</a>
      <a class="secondary" href="{REPO_URL}">GitHub Deposu</a>
    </div>
  </main>
</body>
</html>
"""


def generate_knowledge_explorer() -> str:
    """Sync Quartz 4 portal content and write deterministic docs/ fallback."""
    os.makedirs(DOCS_DIR, exist_ok=True)
    _cleanup_legacy_mashup()
    sync_result = sync_quartz_site()
    stats = sync_result["stats"]

    nojekyll_path = os.path.join(DOCS_DIR, ".nojekyll")
    if not os.path.isfile(nojekyll_path):
        _write_if_changed(nojekyll_path, "")

    _write_if_changed(OUTPUT_PATH, _build_fallback_index_html(stats))
    return OUTPUT_PATH


if __name__ == "__main__":
    generate_knowledge_explorer()
