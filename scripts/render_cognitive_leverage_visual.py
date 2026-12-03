"""Deterministic renderer for the UAOS v5.0 Cognitive Leverage & Polymathic System infographic.

Generates a 2400x1350 (1200x675 @ device_scale_factor=2) dark-academia cosmic plate
at assets/uaos_cognitive_leverage.jpg via HTML5 + inline SVG + CSS + Playwright + PIL.
"""

from __future__ import annotations

import io
import math
import random
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = REPO_ROOT / "assets" / "uaos_cognitive_leverage.jpg"
VIEWPORT_WIDTH = 1200
VIEWPORT_HEIGHT = 675
DEVICE_SCALE_FACTOR = 2


def build_starfield_svg(width: int = 1200, height: int = 675, count: int = 160) -> str:
    """Return deterministic cosmic starfield and faint celestial coordinate circles."""
    rng = random.Random(5050)
    stars: list[str] = []
    for _ in range(count):
        x = rng.uniform(8, width - 8)
        y = rng.uniform(8, height - 8)
        r = rng.choices([0.55, 0.85, 1.2, 1.65], weights=[50, 30, 15, 5])[0]
        opacity = rng.uniform(0.18, 0.78)
        color = rng.choices(["#e6f4f8", "#f2d27a", "#12d6df"], weights=[68, 18, 14])[0]
        stars.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{color}" opacity="{opacity:.2f}"/>'
        )

    # Subtle 4-point sparkles on a few bright stars
    for _ in range(9):
        x = rng.uniform(40, width - 40)
        y = rng.uniform(30, height - 30)
        s = rng.uniform(3.5, 6.0)
        color = rng.choice(["#f2d27a", "#7aeef4"])
        stars.append(
            f'<path d="M{x:.1f},{y-s:.1f} L{x+0.9:.1f},{y-0.9:.1f} L{x+s:.1f},{y:.1f} '
            f'L{x+0.9:.1f},{y+0.9:.1f} L{x:.1f},{y+s:.1f} L{x-0.9:.1f},{y+0.9:.1f} '
            f'L{x-s:.1f},{y:.1f} L{x-0.9:.1f},{y-0.9:.1f} Z" fill="{color}" opacity="0.55"/>'
        )
    return "\n      ".join(stars)


def build_chronometer_svg() -> str:
    """Build crisp SVG golden-cyan circular chronometer dial for the 7-day weekly rhythm."""
    cx, cy = 152.0, 102.0
    r_outer = 74.0
    r_arc = 58.0
    r_inner = 36.0

    def polar(radius: float, deg: float) -> tuple[float, float]:
        rad = math.radians(deg - 90.0)
        return cx + radius * math.cos(rad), cy + radius * math.sin(rad)

    def arc_path(radius: float, start_deg: float, end_deg: float) -> str:
        x1, y1 = polar(radius, start_deg)
        x2, y2 = polar(radius, end_deg)
        large = 1 if (end_deg - start_deg) > 180.0 else 0
        return f"M {x1:.2f} {y1:.2f} A {radius:.2f} {radius:.2f} 0 {large} 1 {x2:.2f} {y2:.2f}"

    # 7 days: Pzt-Çar (3 days), Per-Cum (2 days), Cmt (1 day), Paz (1 day)
    day_labels = ["PZT", "SAL", "ÇAR", "PER", "CUM", "CMT", "PAZ"]
    day_colors = [
        "#12d6df",
        "#12d6df",
        "#12d6df",
        "#f2d27a",
        "#f2d27a",
        "#52e8c8",
        "#d4af37",
    ]
    step = 360.0 / 7.0
    gap = 3.2

    segments: list[str] = []
    # Phase outer glow arcs
    phases = [
        (0, 3, "#12d6df", 10.0, "0.95"),     # Pzt-Çar Deep Work
        (3, 5, "#f2d27a", 10.0, "0.95"),     # Per-Cum Sentez & PoC
        (5, 6, "#52e8c8", 10.0, "0.92"),     # Cmt Yatay Keşif
        (6, 7, "#d4af37", 10.0, "0.92"),     # Paz Arşiv & Anki
    ]
    for start_i, end_i, color, stroke_w, op in phases:
        a0 = start_i * step + gap / 2.0
        a1 = end_i * step - gap / 2.0
        d = arc_path(r_arc, a0, a1)
        segments.append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{stroke_w}" '
            f'stroke-linecap="round" opacity="{op}" filter="url(#softGlow)"/>'
        )
        # Inner crisp highlight thread
        d_in = arc_path(r_arc - 12.0, a0 + 1.0, a1 - 1.0)
        segments.append(
            f'<path d="{d_in}" fill="none" stroke="{color}" stroke-width="1.4" opacity="0.55"/>'
        )

    # Radial spokes, day markers & labels
    spokes: list[str] = []
    for idx, (lbl, col) in enumerate(zip(day_labels, day_colors)):
        boundary_deg = idx * step
        bx1, by1 = polar(r_inner + 3, boundary_deg)
        bx2, by2 = polar(r_outer - 5, boundary_deg)
        spokes.append(
            f'<line x1="{bx1:.2f}" y1="{by1:.2f}" x2="{bx2:.2f}" y2="{by2:.2f}" '
            f'stroke="rgba(212,175,55,0.28)" stroke-width="1" stroke-dasharray="2 2"/>'
        )
        mid_deg = (idx + 0.5) * step
        lx, ly = polar(r_outer + 13.5, mid_deg)
        dx, dy = polar(r_outer - 4.0, mid_deg)
        spokes.append(
            f'<circle cx="{dx:.2f}" cy="{dy:.2f}" r="2.2" fill="{col}" opacity="0.9"/>'
        )
        spokes.append(
            f'<text x="{lx:.2f}" y="{ly + 3.0:.2f}" text-anchor="middle" '
            f'font-family="Segoe UI, system-ui, sans-serif" font-size="8.5" font-weight="700" '
            f'letter-spacing="0.8" fill="{col}">{lbl}</text>'
        )

    # Degree tick marks around outer brass bezel
    ticks: list[str] = []
    for deg in range(0, 360, 10):
        t_len = 4.5 if deg % 30 == 0 else 2.2
        tx1, ty1 = polar(r_outer - t_len, deg)
        tx2, ty2 = polar(r_outer, deg)
        t_col = "rgba(242,210,122,0.55)" if deg % 30 == 0 else "rgba(18,214,223,0.26)"
        ticks.append(
            f'<line x1="{tx1:.2f}" y1="{ty1:.2f}" x2="{tx2:.2f}" y2="{ty2:.2f}" '
            f'stroke="{t_col}" stroke-width="0.9"/>'
        )

    return f"""
    <svg viewBox="0 0 304 204" width="304" height="204" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
          <feGaussianBlur stdDeviation="2.4" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <radialGradient id="dialCore" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#12d6df" stop-opacity="0.22"/>
          <stop offset="65%" stop-color="#0c1324" stop-opacity="0.85"/>
          <stop offset="100%" stop-color="#070b14" stop-opacity="0.95"/>
        </radialGradient>
      </defs>

      <!-- Outer observatory rings -->
      <circle cx="{cx}" cy="{cy}" r="{r_outer + 3:.1f}" fill="none" stroke="rgba(212,175,55,0.22)" stroke-width="0.9"/>
      <circle cx="{cx}" cy="{cy}" r="{r_outer:.1f}" fill="rgba(7,11,20,0.62)" stroke="rgba(212,175,55,0.48)" stroke-width="1.2"/>
      {''.join(ticks)}

      <!-- Phase arcs -->
      {''.join(segments)}
      {''.join(spokes)}

      <!-- Inner astrolabe core -->
      <circle cx="{cx}" cy="{cy}" r="{r_inner:.1f}" fill="url(#dialCore)" stroke="rgba(212,175,55,0.55)" stroke-width="1.2"/>
      <circle cx="{cx}" cy="{cy}" r="{r_inner - 7:.1f}" fill="none" stroke="rgba(18,214,223,0.32)" stroke-width="0.8" stroke-dasharray="3 3"/>
      <line x1="{cx - 22}" y1="{cy}" x2="{cx + 22}" y2="{cy}" stroke="rgba(212,175,55,0.25)" stroke-width="0.8"/>
      <line x1="{cx}" y1="{cy - 22}" x2="{cx}" y2="{cy + 22}" stroke="rgba(212,175,55,0.25)" stroke-width="0.8"/>

      <text x="{cx}" y="{cy - 4}" text-anchor="middle" font-family="Georgia, serif" font-size="13" font-weight="700" fill="#f2d27a" letter-spacing="1.1">7 GÜN</text>
      <text x="{cx}" y="{cy + 9}" text-anchor="middle" font-family="Segoe UI, system-ui, sans-serif" font-size="7.4" font-weight="600" fill="#8cecf2" letter-spacing="1.4">RİTİM DÖNGÜSÜ</text>
      <text x="{cx}" y="{cy + 20}" text-anchor="middle" font-family="Consolas, monospace" font-size="7" fill="rgba(242,210,122,0.75)">00 → 06</text>
    </svg>
    """


def build_html() -> str:
    """Construct complete self-contained HTML5/SVG/CSS document for rendering."""
    starfield = build_starfield_svg()
    chronometer_svg = build_chronometer_svg()

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1200, initial-scale=1.0" />
<title>UAOS v5.0 — Bilişsel Kaldıraç Mimarisi</title>
<style>
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  html, body {{
    width: 1200px;
    height: 675px;
    overflow: hidden;
    background: #070b14;
    color: #e9f1f7;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    -webkit-font-smoothing: antialiased;
    text-rendering: geometricPrecision;
  }}

  .canvas {{
    position: relative;
    width: 1200px;
    height: 675px;
    padding: 18px 24px 18px 24px;
    background:
      radial-gradient(ellipse 68% 58% at 50% 44%, rgba(18, 214, 223, 0.085) 0%, rgba(12, 19, 36, 0.0) 68%),
      radial-gradient(ellipse 52% 45% at 50% 10%, rgba(212, 175, 55, 0.09) 0%, transparent 65%),
      radial-gradient(circle at 50% 50%, #0c1324 0%, #070b14 78%, #04070d 100%);
    display: flex;
    flex-direction: column;
    gap: 12px;
  }}

  /* Cosmic SVG backdrop layer */
  .cosmos-bg {{
    position: absolute;
    inset: 0;
    width: 1200px;
    height: 675px;
    pointer-events: none;
    z-index: 0;
  }}

  /* Subtle museum frame border */
  .outer-frame {{
    position: absolute;
    inset: 9px;
    border: 1px solid rgba(212, 175, 55, 0.24);
    border-radius: 10px;
    pointer-events: none;
    z-index: 1;
    box-shadow: inset 0 0 36px rgba(18, 214, 223, 0.04);
  }}

  /* Header Banner */
  .header {{
    position: relative;
    z-index: 2;
    height: 68px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 4px 20px;
    border-bottom: 1px solid rgba(212, 175, 55, 0.28);
    background: linear-gradient(90deg, transparent 0%, rgba(12, 19, 36, 0.72) 20%, rgba(12, 19, 36, 0.72) 80%, transparent 100%);
  }}

  .header-title-row {{
    display: flex;
    align-items: center;
    gap: 14px;
  }}

  .ornament-line {{
    width: 58px;
    height: 1px;
    background: linear-gradient(90deg, transparent, #d4af37);
  }}

  .ornament-line.right {{
    background: linear-gradient(90deg, #d4af37, transparent);
  }}

  .header h1 {{
    font-family: 'Georgia', 'Palatino Linotype', 'Book Antiqua', serif;
    font-size: 21px;
    font-weight: 700;
    letter-spacing: 2.1px;
    color: #f2d27a;
    text-shadow: 0 0 18px rgba(212, 175, 55, 0.38);
    line-height: 1.2;
  }}

  .header-subtitle {{
    margin-top: 5px;
    font-size: 11.5px;
    font-weight: 500;
    letter-spacing: 1.7px;
    color: #9be8ee;
    text-transform: uppercase;
  }}

  .header-subtitle .dot {{
    color: #d4af37;
    margin: 0 5px;
  }}

  /* 3-Panel Grid */
  .panels {{
    position: relative;
    z-index: 2;
    flex: 1;
    display: grid;
    grid-template-columns: 345px 434px 345px;
    gap: 14px;
    height: 559px;
  }}

  .panel {{
    position: relative;
    height: 559px;
    background: linear-gradient(180deg, rgba(14, 22, 42, 0.80) 0%, rgba(8, 13, 26, 0.88) 100%);
    border: 1px solid rgba(212, 175, 55, 0.28);
    border-radius: 10px;
    padding: 13px 15px 13px 15px;
    display: flex;
    flex-direction: column;
    box-shadow:
      0 10px 30px rgba(0, 0, 0, 0.55),
      inset 0 1px 0 rgba(242, 210, 122, 0.14),
      inset 0 0 24px rgba(18, 214, 223, 0.04);
  }}

  .panel.center-panel {{
    border-color: rgba(18, 214, 223, 0.38);
    box-shadow:
      0 12px 36px rgba(0, 0, 0, 0.65),
      0 0 24px rgba(18, 214, 223, 0.08),
      inset 0 1px 0 rgba(18, 214, 223, 0.22);
  }}

  /* Corner brass brackets */
  .corner {{
    position: absolute;
    width: 10px;
    height: 10px;
    border-color: #d4af37;
    border-style: solid;
    opacity: 0.72;
    pointer-events: none;
  }}
  .corner.tl {{ top: 5px; left: 5px; border-width: 1.5px 0 0 1.5px; }}
  .corner.tr {{ top: 5px; right: 5px; border-width: 1.5px 1.5px 0 0; }}
  .corner.bl {{ bottom: 5px; left: 5px; border-width: 0 0 1.5px 1.5px; }}
  .corner.br {{ bottom: 5px; right: 5px; border-width: 0 1.5px 1.5px 0; }}

  .panel-header {{
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    padding-bottom: 8px;
    border-bottom: 1px solid rgba(212, 175, 55, 0.2);
    margin-bottom: 8px;
  }}

  .panel-eyebrow {{
    font-family: 'Consolas', 'Cascadia Mono', monospace;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1.5px;
    color: #12d6df;
    text-transform: uppercase;
    margin-bottom: 2px;
  }}

  .panel-title-row {{
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }}

  .panel-title {{
    font-family: 'Georgia', 'Palatino Linotype', serif;
    font-size: 14px;
    font-weight: 700;
    color: #f2d27a;
    letter-spacing: 0.3px;
    white-space: nowrap;
  }}

  .panel-badge {{
    font-family: 'Consolas', monospace;
    font-size: 9.5px;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 4px;
    background: rgba(212, 175, 55, 0.13);
    border: 1px solid rgba(212, 175, 55, 0.36);
    color: #f2d27a;
    white-space: nowrap;
  }}

  .svg-stage {{
    display: flex;
    align-items: center;
    justify-content: center;
    background: radial-gradient(circle at 50% 50%, rgba(18, 214, 223, 0.06) 0%, rgba(7, 11, 20, 0.55) 100%);
    border: 1px solid rgba(18, 214, 223, 0.16);
    border-radius: 8px;
    margin-bottom: 10px;
    overflow: hidden;
  }}

  /* Left & Right Stacked Cards */
  .card-stack {{
    display: flex;
    flex-direction: column;
    gap: 8px;
    flex: 1;
    justify-content: space-between;
  }}

  .info-card {{
    position: relative;
    padding: 8px 11px;
    border-radius: 7px;
    background: rgba(11, 18, 34, 0.84);
    border: 1px solid rgba(140, 175, 205, 0.20);
    display: flex;
    flex-direction: column;
    justify-content: center;
    min-height: 58px;
  }}

  .info-card.highlight-m {{
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.16) 0%, rgba(18, 214, 223, 0.13) 100%);
    border: 1px solid rgba(242, 210, 122, 0.68);
    box-shadow: 0 0 18px rgba(212, 175, 55, 0.18), inset 0 0 12px rgba(18, 214, 223, 0.10);
  }}

  .info-card-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    margin-bottom: 3px;
  }}

  .card-name {{
    font-size: 12px;
    font-weight: 700;
    color: #e6f4f8;
    letter-spacing: 0.2px;
  }}

  .info-card.highlight-m .card-name {{
    color: #f2d27a;
  }}

  .card-tag {{
    font-family: 'Consolas', monospace;
    font-size: 9px;
    font-weight: 700;
    padding: 1.5px 6px;
    border-radius: 4px;
    background: rgba(18, 214, 223, 0.12);
    border: 1px solid rgba(18, 214, 223, 0.34);
    color: #7eeef4;
    white-space: nowrap;
  }}

  .card-tag.gold {{
    background: rgba(212, 175, 55, 0.18);
    border-color: rgba(242, 210, 122, 0.55);
    color: #f2d27a;
  }}

  .card-tag.mint {{
    background: rgba(82, 232, 200, 0.14);
    border-color: rgba(82, 232, 200, 0.45);
    color: #7df5dc;
  }}

  .card-desc {{
    font-size: 10.6px;
    line-height: 1.35;
    color: #b4c8da;
  }}

  .info-card.highlight-m .card-desc {{
    color: #e8f3f8;
  }}

  /* Center Panel 2x2 Leverage Grid */
  .leverage-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
    flex: 1;
  }}

  .lev-card {{
    padding: 9px 11px;
    border-radius: 7px;
    background: linear-gradient(160deg, rgba(13, 22, 42, 0.90) 0%, rgba(8, 13, 25, 0.94) 100%);
    border: 1px solid rgba(212, 175, 55, 0.28);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: inset 0 0 14px rgba(18, 214, 223, 0.04);
  }}

  .lev-card.cyan-accent {{
    border-color: rgba(18, 214, 223, 0.36);
  }}

  .lev-head {{
    display: flex;
    align-items: center;
    gap: 7px;
    margin-bottom: 4px;
  }}

  .lev-num {{
    width: 19px;
    height: 19px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-family: 'Consolas', monospace;
    font-size: 10px;
    font-weight: 700;
    background: rgba(212, 175, 55, 0.18);
    border: 1px solid rgba(242, 210, 122, 0.62);
    color: #f2d27a;
    flex-shrink: 0;
  }}

  .lev-card.cyan-accent .lev-num {{
    background: rgba(18, 214, 223, 0.16);
    border-color: rgba(18, 214, 223, 0.62);
    color: #7eeef4;
  }}

  .lev-title {{
    font-size: 11.5px;
    font-weight: 700;
    color: #f3f7fa;
    line-height: 1.2;
  }}

  .lev-sub {{
    font-size: 10.5px;
    font-weight: 600;
    color: #f2d27a;
    margin-bottom: 3px;
  }}

  .lev-card.cyan-accent .lev-sub {{
    color: #5ee9f0;
  }}

  .lev-meta {{
    font-size: 9.5px;
    color: #9bb4c9;
    line-height: 1.3;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <!-- Cosmic Background SVG -->
    <svg class="cosmos-bg" viewBox="0 0 1200 675" xmlns="http://www.w3.org/2000/svg">
      <circle cx="600" cy="340" r="460" fill="none" stroke="rgba(212,175,55,0.06)" stroke-width="1" stroke-dasharray="4 6"/>
      <circle cx="600" cy="340" r="320" fill="none" stroke="rgba(18,214,223,0.07)" stroke-width="1"/>
      <line x1="0" y1="340" x2="1200" y2="340" stroke="rgba(18,214,223,0.04)" stroke-width="1"/>
      <line x1="600" y1="0" x2="600" y2="675" stroke="rgba(212,175,55,0.04)" stroke-width="1"/>
      {starfield}
    </svg>
    <div class="outer-frame"></div>

    <!-- Header Banner -->
    <header class="header">
      <div class="header-title-row">
        <div class="ornament-line"></div>
        <h1>BİLİŞSEL KALDIRAÇ MİMARİSİ &amp; POLİMATİK ÜRETİM SİSTEMİ</h1>
        <div class="ornament-line right"></div>
      </div>
      <div class="header-subtitle">
        UAOS v5.0 <span class="dot">·</span> Uzmanlık Geometrisi <span class="dot">·</span> 4 Kaldıraç Katmanı <span class="dot">·</span> Haftalık Ritim
      </div>
    </header>

    <!-- Three-Panel Architectural Layout -->
    <main class="panels">

      <!-- LEFT PANEL: Uzmanlık Geometrisi -->
      <section class="panel">
        <div class="corner tl"></div><div class="corner tr"></div>
        <div class="corner bl"></div><div class="corner br"></div>

        <div class="panel-header">
          <div class="panel-eyebrow">Katman I · Yetkinlik Topolojisi</div>
          <div class="panel-title-row">
            <h2 class="panel-title">Uzmanlık Geometrisi</h2>
            <span class="panel-badge">I → T → Π → M</span>
          </div>
        </div>

        <div class="svg-stage" style="height: 204px;">
          <svg viewBox="0 0 313 202" width="313" height="202" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="colCyan" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#12d6df" stop-opacity="0.95"/>
                <stop offset="100%" stop-color="#0b4d63" stop-opacity="0.88"/>
              </linearGradient>
              <linearGradient id="colSlate" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#7c9ab6" stop-opacity="0.90"/>
                <stop offset="100%" stop-color="#2c3e55" stop-opacity="0.85"/>
              </linearGradient>
              <linearGradient id="colGold" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#f2d27a" stop-opacity="1"/>
                <stop offset="55%" stop-color="#d4af37" stop-opacity="0.92"/>
                <stop offset="100%" stop-color="#12d6df" stop-opacity="0.85"/>
              </linearGradient>
              <filter id="mAura" x="-35%" y="-35%" width="170%" height="170%">
                <feGaussianBlur stdDeviation="3.5" result="blur"/>
                <feMerge>
                  <feMergeNode in="blur"/>
                  <feMergeNode in="SourceGraphic"/>
                </feMerge>
              </filter>
            </defs>

            <!-- Depth reference lines -->
            <line x1="14" y1="56" x2="299" y2="56" stroke="rgba(212,175,55,0.18)" stroke-width="0.9" stroke-dasharray="3 3"/>
            <line x1="14" y1="106" x2="299" y2="106" stroke="rgba(18,214,223,0.14)" stroke-width="0.8" stroke-dasharray="2 3"/>
            <line x1="14" y1="156" x2="299" y2="156" stroke="rgba(18,214,223,0.24)" stroke-width="0.9"/>

            <text x="14" y="18" font-family="Consolas, monospace" font-size="7.4" fill="rgba(242,210,122,0.78)" letter-spacing="0.6">YATAY SENTEZ EKSENİ</text>
            <text x="14" y="191" font-family="Consolas, monospace" font-size="7.4" fill="rgba(140,236,242,0.78)" letter-spacing="0.6">DERİNLİK EKSENİ (UZMANLIK)</text>

            <!-- 1. I-Tipi -->
            <g transform="translate(24, 56)">
              <rect x="10" y="0" width="16" height="8" rx="2" fill="url(#colSlate)" stroke="#9ab8d4" stroke-width="0.8"/>
              <rect x="13" y="8" width="10" height="70" rx="2" fill="url(#colSlate)" stroke="#89a8c4" stroke-width="0.7"/>
              <text x="18" y="-11" text-anchor="middle" font-family="Georgia, serif" font-size="13" font-weight="700" fill="#a8c0d8">I</text>
              <text x="18" y="114" text-anchor="middle" font-family="Consolas, monospace" font-size="8" fill="#8ca6be">1 Sütun</text>
            </g>

            <!-- Arrow I -> T -->
            <text x="70" y="96" text-anchor="middle" font-size="11" fill="rgba(212,175,55,0.78)">→</text>

            <!-- 2. T-Tipi -->
            <g transform="translate(84, 56)">
              <rect x="0" y="0" width="48" height="9" rx="2.5" fill="url(#colCyan)" stroke="#7eeef4" stroke-width="0.8"/>
              <rect x="19" y="9" width="10" height="76" rx="2" fill="url(#colCyan)" stroke="#12d6df" stroke-width="0.8"/>
              <text x="24" y="-11" text-anchor="middle" font-family="Georgia, serif" font-size="13" font-weight="700" fill="#7eeef4">T</text>
              <text x="24" y="114" text-anchor="middle" font-family="Consolas, monospace" font-size="8" fill="#7eeef4">1+Yatay</text>
            </g>

            <!-- Arrow T -> Pi -->
            <text x="144" y="96" text-anchor="middle" font-size="11" fill="rgba(212,175,55,0.78)">→</text>

            <!-- 3. Pi-Tipi -->
            <g transform="translate(154, 56)">
              <rect x="0" y="0" width="52" height="9" rx="2.5" fill="url(#colCyan)" stroke="#7eeef4" stroke-width="0.9"/>
              <rect x="8" y="9" width="10" height="82" rx="2" fill="url(#colCyan)" stroke="#12d6df" stroke-width="0.8"/>
              <rect x="34" y="9" width="10" height="82" rx="2" fill="url(#colCyan)" stroke="#12d6df" stroke-width="0.8"/>
              <line x1="18" y1="44" x2="34" y2="44" stroke="#f2d27a" stroke-width="1.3" stroke-dasharray="2 1.5"/>
              <text x="26" y="-11" text-anchor="middle" font-family="Georgia, serif" font-size="13" font-weight="700" fill="#9cf2f7">Π</text>
              <text x="26" y="114" text-anchor="middle" font-family="Consolas, monospace" font-size="8" fill="#9cf2f7">2+Çapraz</text>
            </g>

            <!-- Arrow Pi -> M -->
            <text x="218" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#f2d27a">→</text>

            <!-- 4. M-Tipi (Highlighted Polymath) -->
            <g transform="translate(229, 56)">
              <!-- Radiant aura backdrop -->
              <rect x="-5" y="-27" width="76" height="148" rx="7" fill="rgba(212,175,55,0.09)" stroke="rgba(242,210,122,0.52)" stroke-width="1"/>
              <!-- Orbital automation ring -->
              <ellipse cx="33" cy="2" rx="33" ry="9" fill="none" stroke="#12d6df" stroke-width="1.1" stroke-dasharray="3 2" filter="url(#mAura)"/>
              <!-- Top synthesis + automation beam -->
              <rect x="1" y="0" width="64" height="10" rx="3" fill="url(#colGold)" stroke="#fff0b8" stroke-width="0.9" filter="url(#mAura)"/>
              <!-- 3 deep pillars + central leverage link -->
              <rect x="5" y="10" width="10" height="86" rx="2" fill="url(#colGold)" stroke="#f2d27a" stroke-width="0.8"/>
              <rect x="28" y="10" width="10" height="90" rx="2" fill="url(#colGold)" stroke="#7eeef4" stroke-width="0.9"/>
              <rect x="51" y="10" width="10" height="86" rx="2" fill="url(#colGold)" stroke="#f2d27a" stroke-width="0.8"/>
              <!-- Cross-synthesis filaments -->
              <line x1="15" y1="42" x2="28" y2="54" stroke="#7eeef4" stroke-width="1.2"/>
              <line x1="38" y1="54" x2="51" y2="42" stroke="#7eeef4" stroke-width="1.2"/>
              <circle cx="33" cy="54" r="2.6" fill="#fff3c4"/>

              <text x="33" y="-11" text-anchor="middle" font-family="Georgia, serif" font-size="14" font-weight="700" fill="#f2d27a" filter="url(#mAura)">M</text>
              <text x="33" y="114" text-anchor="middle" font-family="Consolas, monospace" font-size="7.8" font-weight="700" fill="#f2d27a">POLİMAT</text>
            </g>
          </svg>
        </div>

        <div class="card-stack">
          <div class="info-card">
            <div class="info-card-top">
              <span class="card-name">I-Tipi Uzmanlık</span>
              <span class="card-tag">TEK EKSEN</span>
            </div>
            <div class="card-desc">Tek dikey sütun (Dar uzman) · Yüksek alan derinliği, sınırlı disiplinlerarası aktarım.</div>
          </div>

          <div class="info-card">
            <div class="info-card-top">
              <span class="card-name">T-Tipi Uzmanlık</span>
              <span class="card-tag">YATAY KÖPRÜ</span>
            </div>
            <div class="card-desc">1 derin dikey + geniş yatay sentez · Komşu alanlarla ortak dil ve kavramsal bağ kurumu.</div>
          </div>

          <div class="info-card">
            <div class="info-card-top">
              <span class="card-name">Π-Tipi Uzmanlık</span>
              <span class="card-tag">ÇİFT ÇEKİRDEK</span>
            </div>
            <div class="card-desc">2 derin dikey + çapraz yenilik · İki disiplinin kesişiminde özgün sentez üretimi.</div>
          </div>

          <div class="info-card highlight-m">
            <div class="info-card-top">
              <span class="card-name">M-Tipi (Solopreneur Polymath)</span>
              <span class="card-tag gold">UAOS HEDEFİ</span>
            </div>
            <div class="card-desc">Çoklu derin sütun + otomasyon &amp; kaldıraç · Kod, bilgi grafı ve medya ile çarpan etkisi.</div>
          </div>
        </div>
      </section>

      <!-- CENTER PANEL: 4 Kaldıraç Katmanı & Arşimet Prensibi -->
      <section class="panel center-panel">
        <div class="corner tl"></div><div class="corner tr"></div>
        <div class="corner bl"></div><div class="corner br"></div>

        <div class="panel-header">
          <div class="panel-eyebrow">Katman II · Bilişsel Çarpan Mekanizması</div>
          <div class="panel-title-row">
            <h2 class="panel-title">4 Kaldıraç Katmanı &amp; Arşimet Prensibi</h2>
            <span class="panel-badge">10×–1000× ETKİ</span>
          </div>
        </div>

        <!-- Hero SVG: Archimedes Fulcrum + Golden Celestial Lever + Orbital Zettelkasten Graph -->
        <div class="svg-stage" style="height: 274px;">
          <svg viewBox="0 0 402 272" width="402" height="272" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="goldBeam" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stop-color="#9c7a24"/>
                <stop offset="35%" stop-color="#f2d27a"/>
                <stop offset="65%" stop-color="#d4af37"/>
                <stop offset="100%" stop-color="#12d6df"/>
              </linearGradient>
              <linearGradient id="fulcrumGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#f2d27a"/>
                <stop offset="100%" stop-color="#7c5b14"/>
              </linearGradient>
              <radialGradient id="corePulse" cx="50%" cy="50%" r="50%">
                <stop offset="0%" stop-color="#12d6df" stop-opacity="0.45"/>
                <stop offset="55%" stop-color="#d4af37" stop-opacity="0.16"/>
                <stop offset="100%" stop-color="#070b14" stop-opacity="0"/>
              </radialGradient>
              <filter id="celestialGlow" x="-40%" y="-40%" width="180%" height="180%">
                <feGaussianBlur stdDeviation="3.2" result="blur"/>
                <feMerge>
                  <feMergeNode in="blur"/>
                  <feMergeNode in="SourceGraphic"/>
                </feMerge>
              </filter>
            </defs>

            <!-- Celestial Orbital Zettelkasten Backdrop -->
            <circle cx="201" cy="98" r="88" fill="url(#corePulse)"/>
            <ellipse cx="201" cy="98" rx="152" ry="64" fill="none" stroke="rgba(18,214,223,0.22)" stroke-width="1" stroke-dasharray="4 4"/>
            <ellipse cx="201" cy="98" rx="112" ry="46" fill="none" stroke="rgba(212,175,55,0.28)" stroke-width="1"/>
            <circle cx="201" cy="98" r="56" fill="none" stroke="rgba(18,214,223,0.16)" stroke-width="0.9" stroke-dasharray="2 3"/>

            <!-- Zettelkasten Knowledge Graph Connections -->
            <g stroke="rgba(140,236,242,0.34)" stroke-width="1">
              <line x1="72" y1="54" x2="201" y2="98"/>
              <line x1="330" y1="54" x2="201" y2="98"/>
              <line x1="68" y1="126" x2="201" y2="98"/>
              <line x1="334" y1="118" x2="201" y2="98"/>
              <line x1="72" y1="54" x2="330" y2="54" stroke-dasharray="3 3" opacity="0.60"/>
              <line x1="68" y1="126" x2="334" y2="118" stroke-dasharray="3 3" opacity="0.55"/>
              <line x1="145" y1="38" x2="257" y2="38" opacity="0.5"/>
              <line x1="145" y1="38" x2="72" y2="54" opacity="0.5"/>
              <line x1="257" y1="38" x2="330" y2="54" opacity="0.5"/>
            </g>

            <!-- Secondary Zettelkasten micro-nodes -->
            <circle cx="145" cy="38" r="3" fill="#12d6df" opacity="0.85"/>
            <circle cx="257" cy="38" r="3" fill="#f2d27a" opacity="0.85"/>
            <circle cx="122" cy="92" r="2.4" fill="#7eeef4" opacity="0.7"/>
            <circle cx="280" cy="92" r="2.4" fill="#f2d27a" opacity="0.7"/>

            <!-- Epigraph quote -->
            <text x="201" y="19" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="10" fill="#f2d27a" letter-spacing="0.4">
              “Bana bir dayanak noktası verin, dünyayı yerinden oynatayım.”
            </text>

            <!-- Baseline & Fulcrum Triangle (cleanly separated in lower tier) -->
            <line x1="36" y1="246" x2="366" y2="246" stroke="rgba(18,214,223,0.45)" stroke-width="1.2"/>
            <polygon points="164,202 140,246 188,246" fill="url(#fulcrumGrad)" stroke="#fff0b8" stroke-width="1.1" filter="url(#celestialGlow)"/>
            <circle cx="164" cy="202" r="4.8" fill="#12d6df" stroke="#ffffff" stroke-width="1.1"/>
            <text x="164" y="261" text-anchor="middle" font-family="Consolas, monospace" font-size="8.2" font-weight="700" fill="#f2d27a">
              DAYANAK: UAOS ÇEKİRDEĞİ
            </text>

            <!-- Tilted Golden Celestial Lever Beam -->
            <g transform="rotate(-7.5 164 202)">
              <rect x="74" y="198.5" width="268" height="7" rx="3.5" fill="url(#goldBeam)" stroke="#fff1c2" stroke-width="0.9" filter="url(#celestialGlow)"/>
              <!-- Short-arm input mass (Bireysel Emek) -->
              <rect x="78" y="177" width="44" height="19" rx="4" fill="#0e1b33" stroke="#d4af37" stroke-width="1.2"/>
              <text x="100" y="189.5" text-anchor="middle" font-family="Consolas, monospace" font-size="7.6" font-weight="700" fill="#f2d27a">1× EMEK</text>
              <!-- Long-arm output amplification orb -->
              <circle cx="326" cy="182" r="16" fill="rgba(18,214,223,0.22)" stroke="#12d6df" stroke-width="1.6" filter="url(#celestialGlow)"/>
              <text x="326" y="185.5" text-anchor="middle" font-family="Georgia, serif" font-size="10.5" font-weight="700" fill="#a8f8fc">10³×</text>
            </g>

            <!-- Central Zettelkasten Nexus Core -->
            <circle cx="201" cy="98" r="23" fill="#091224" stroke="#f2d27a" stroke-width="1.5" filter="url(#celestialGlow)"/>
            <circle cx="201" cy="98" r="17" fill="none" stroke="#12d6df" stroke-width="1" stroke-dasharray="3 2"/>
            <text x="201" y="96" text-anchor="middle" font-family="Georgia, serif" font-size="9" font-weight="700" fill="#f2d27a">ZETTEL</text>
            <text x="201" y="106" text-anchor="middle" font-family="Consolas, monospace" font-size="7" fill="#7eeef4">GRAF ÇEKİRDEĞİ</text>

            <!-- 4 Orbital Leverage Anchor Nodes -->
            <!-- Node 1: Kod & Otomasyon -->
            <g transform="translate(72, 54)">
              <circle cx="0" cy="0" r="13" fill="#0b172c" stroke="#12d6df" stroke-width="1.4" filter="url(#celestialGlow)"/>
              <text x="0" y="3.5" text-anchor="middle" font-family="Consolas, monospace" font-size="9.5" font-weight="700" fill="#7eeef4">01</text>
              <text x="0" y="22" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" font-weight="700" fill="#bfeef4">KOD &amp; OTOMASYON</text>
            </g>

            <!-- Node 2: Açık Bilim & Medya -->
            <g transform="translate(330, 54)">
              <circle cx="0" cy="0" r="13" fill="#0b172c" stroke="#f2d27a" stroke-width="1.4" filter="url(#celestialGlow)"/>
              <text x="0" y="3.5" text-anchor="middle" font-family="Consolas, monospace" font-size="9.5" font-weight="700" fill="#f2d27a">02</text>
              <text x="0" y="22" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" font-weight="700" fill="#f2d27a">BİLİM &amp; MEDYA</text>
            </g>

            <!-- Node 3: Epistemik Sermaye -->
            <g transform="translate(68, 126)">
              <circle cx="0" cy="0" r="13" fill="#0b172c" stroke="#f2d27a" stroke-width="1.4" filter="url(#celestialGlow)"/>
              <text x="0" y="3.5" text-anchor="middle" font-family="Consolas, monospace" font-size="9.5" font-weight="700" fill="#f2d27a">03</text>
              <text x="0" y="22" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" font-weight="700" fill="#f2d27a">EPİSTEMİK SERMAYE</text>
            </g>

            <!-- Node 4: Topluluk & Mimari -->
            <g transform="translate(334, 118)">
              <circle cx="0" cy="0" r="13" fill="#0b172c" stroke="#12d6df" stroke-width="1.4" filter="url(#celestialGlow)"/>
              <text x="0" y="3.5" text-anchor="middle" font-family="Consolas, monospace" font-size="9.5" font-weight="700" fill="#7eeef4">04</text>
              <text x="0" y="22" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" font-weight="700" fill="#bfeef4">TOPLULUK &amp; MİMARİ</text>
            </g>
          </svg>
        </div>

        <!-- 4 Leverage Pillar Cards -->
        <div class="leverage-grid">
          <div class="lev-card cyan-accent">
            <div>
              <div class="lev-head">
                <span class="lev-num">1</span>
                <span class="lev-title">Kod &amp; Otomasyon</span>
              </div>
              <div class="lev-sub">Sıfır marjinal maliyet</div>
            </div>
            <div class="lev-meta">Algoritmik boru hatları, otonom ajanlar ve yinelenebilir üretim motorları.</div>
          </div>

          <div class="lev-card">
            <div>
              <div class="lev-head">
                <span class="lev-num">2</span>
                <span class="lev-title">Açık Bilim &amp; Medya</span>
              </div>
              <div class="lev-sub">Monograflar &amp; yayınlar</div>
            </div>
            <div class="lev-meta">Yüksek yoğunluklu teknik incelemeler, görsel atlaslar ve kalıcı külliyat.</div>
          </div>

          <div class="lev-card">
            <div>
              <div class="lev-head">
                <span class="lev-num">3</span>
                <span class="lev-title">Epistemik Sermaye</span>
              </div>
              <div class="lev-sub">Zettelkasten &amp; standartlar</div>
            </div>
            <div class="lev-meta">Atomik not ağı, zihinsel modeller ve uzun ömürlü doğrulama protokolleri.</div>
          </div>

          <div class="lev-card cyan-accent">
            <div>
              <div class="lev-head">
                <span class="lev-num">4</span>
                <span class="lev-title">Topluluk &amp; Mimari</span>
              </div>
              <div class="lev-sub">Açık kaynak ekosistem</div>
            </div>
            <div class="lev-meta">Modüler depo standartları, ortak akıl ağları ve kolektif mühendislik.</div>
          </div>
        </div>
      </section>

      <!-- RIGHT PANEL: Haftalık Polimatik Ritim -->
      <section class="panel">
        <div class="corner tl"></div><div class="corner tr"></div>
        <div class="corner bl"></div><div class="corner br"></div>

        <div class="panel-header">
          <div class="panel-eyebrow">Katman III · Zamansal Mimari</div>
          <div class="panel-title-row">
            <h2 class="panel-title">Haftalık Polimatik Ritim</h2>
            <span class="panel-badge">7 GÜNLÜK DÖNGÜ</span>
          </div>
        </div>

        <div class="svg-stage" style="height: 204px;">
          {chronometer_svg}
        </div>

        <div class="card-stack">
          <div class="info-card">
            <div class="info-card-top">
              <span class="card-name">Pzt–Çar · Deep Work</span>
              <span class="card-tag">01–02 · KURAM &amp; PRATİK</span>
            </div>
            <div class="card-desc">Kesintisiz odak blokları · Temel aksiyomlar, matematiksel ispat ve çekirdek uygulama.</div>
          </div>

          <div class="info-card">
            <div class="info-card-top">
              <span class="card-name">Per–Cum · Sentez &amp; PoC</span>
              <span class="card-tag gold">03–04 · PROTOTİPLEME</span>
            </div>
            <div class="card-desc">Çalışan kanıt prototipleri · Farklı alanlardan fikirleri tek sistemde birleştirme.</div>
          </div>

          <div class="info-card">
            <div class="info-card-top">
              <span class="card-name">Cmt · Yatay Keşif</span>
              <span class="card-tag mint">00–01 · ÇAPRAZ OKUMA</span>
            </div>
            <div class="card-desc">Komşu disiplin taraması · Tarih, felsefe, biyoloji ve yeni paradigmalarla beslenme.</div>
          </div>

          <div class="info-card">
            <div class="info-card-top">
              <span class="card-name">Paz · Arşiv &amp; Anki</span>
              <span class="card-tag gold">05–06 · ZETTELKASTEN &amp; DENETİM</span>
            </div>
            <div class="card-desc">Haftalık bilgi damıtma · Aralıklı tekrar kartları, kalıcı not bağlama ve denetim.</div>
          </div>
        </div>
      </section>

    </main>
  </div>
</body>
</html>
"""


def launch_chromium(playwright_ctx):
    """Launch headless Chromium via Playwright, falling back to system Chrome/Edge channels if needed."""
    try:
        return playwright_ctx.chromium.launch(headless=True)
    except PlaywrightError as first_err:
        for channel in ("chrome", "msedge"):
            try:
                return playwright_ctx.chromium.launch(channel=channel, headless=True)
            except PlaywrightError:
                continue
        raise RuntimeError(
            "Playwright Chromium binary (and system Chrome/Edge channels) could not be launched. "
            f"Original error: {first_err}"
        ) from first_err


def render_infographic() -> Path:
    """Render HTML5/SVG canvas via Playwright Chromium and export 2400x1350 RGB JPEG."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    html_content = build_html()

    with sync_playwright() as p:
        browser = launch_chromium(p)
        try:
            context = browser.new_context(
                viewport={"width": VIEWPORT_WIDTH, "height": VIEWPORT_HEIGHT},
                device_scale_factor=DEVICE_SCALE_FACTOR,
            )
            page = context.new_page()
            page.set_content(html_content, wait_until="load")
            png_bytes = page.screenshot(type="png", full_page=False)
        finally:
            browser.close()

    with Image.open(io.BytesIO(png_bytes)) as img:
        rgb_img = img.convert("RGB")
        expected_size = (
            VIEWPORT_WIDTH * DEVICE_SCALE_FACTOR,
            VIEWPORT_HEIGHT * DEVICE_SCALE_FACTOR,
        )
        if rgb_img.size != expected_size:
            raise RuntimeError(f"Unexpected render dimensions {rgb_img.size}, expected {expected_size}")
        rgb_img.save(OUTPUT_PATH, format="JPEG", quality=94, optimize=True)

    return OUTPUT_PATH


if __name__ == "__main__":
    out = render_infographic()
    print(f"Rendered {out} successfully.")
