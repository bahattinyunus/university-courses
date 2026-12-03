#!/usr/bin/env python3
"""
UAOS v5.0 — Interdisciplinary Polymathic Learning Tracks Infographic Renderer.

Generates a deterministic 2400x1350 (1200x675 @ device_scale_factor=2) dark-academia
cosmic infographic at `assets/uaos_learning_tracks.jpg` via Playwright (system Chrome/Edge)
and Pillow.
"""

from __future__ import annotations

import html
import io
import math
import random
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_PATH = ROOT_DIR / "assets" / "uaos_learning_tracks.jpg"

VIEWPORT_W = 1200
VIEWPORT_H = 675
DEVICE_SCALE = 2

TRACKS = [
    {
        "num": "01",
        "side": "left",
        "slot": 0,
        "accent": "cyan",
        "title": "Yapay Zeka & Bilişsel Sistemler",
        "subtitle": "Algoritmik Zekâdan Zihin Felsefesine",
        "rows": [
            ["Matematik", "Bilgisayar Müh.", "Yapay Zeka"],
            ["BCI", "Psikoloji", "Felsefe"],
        ],
    },
    {
        "num": "02",
        "side": "left",
        "slot": 1,
        "accent": "gold",
        "title": "Uzay, Havacılık & İleri Enerji",
        "subtitle": "Temel Fizikten Yörünge Endüstrisine",
        "rows": [
            ["Fizik", "Astronomi", "Havacılık & Uzay"],
            ["Kontrol", "Nükleer Enerji", "Uzay Madenciliği"],
        ],
    },
    {
        "num": "03",
        "side": "left",
        "slot": 2,
        "accent": "cyan",
        "title": "Siber Egemenlik & Savunma",
        "subtitle": "Kuantum Kriptodan Stratejik İstihbarata",
        "rows": [
            ["Yazılım Müh.", "Siber Güvenlik", "Kuantum Kripto"],
            ["Elektronik Harp", "OSINT", "Hukuk & AI Etiği"],
        ],
    },
    {
        "num": "04",
        "side": "right",
        "slot": 0,
        "accent": "gold",
        "title": "Biyoteknoloji & Longevity",
        "subtitle": "Hücresel Kodlamadan Yaşam Uzatımına",
        "rows": [
            ["Biyoloji", "Kimya", "Moleküler Biyoloji"],
            ["Biyoinformatik", "Biyomedikal", "Longevity", "Tıp"],
        ],
    },
    {
        "num": "05",
        "side": "right",
        "slot": 1,
        "accent": "cyan",
        "title": "Solopreneur Kaldıraç & Fintek",
        "subtitle": "Sermaye Mühendisliğinden Derin Odaklanmaya",
        "rows": [
            ["İktisat", "Finans Müh.", "Fintek AI"],
            ["Blokzincir & Web3", "Monk Mode", "Müzakere"],
        ],
    },
    {
        "num": "06",
        "side": "right",
        "slot": 2,
        "accent": "gold",
        "title": "Medeniyet, Estetik & Mekân",
        "subtitle": "Tarihsel Hafızadan Kentsel Tasarıma",
        "rows": [
            ["Tarih", "Zihin Mimarisi", "Mimarlık"],
            ["Şehir Planlama", "Endüstriyel Tasarım", "Sanat Tarihi"],
        ],
    },
]

# Exact geometry in 1200x675 logical CSS pixels
CENTER_X = 600.0
CENTER_Y = 368.0

CARD_RECTS = {
    ("left", 0): {"x": 36, "y": 114, "w": 452, "h": 154},
    ("left", 1): {"x": 22, "y": 291, "w": 444, "h": 154},
    ("left", 2): {"x": 36, "y": 468, "w": 452, "h": 154},
    ("right", 0): {"x": 712, "y": 114, "w": 452, "h": 154},
    ("right", 1): {"x": 734, "y": 291, "w": 444, "h": 154},
    ("right", 2): {"x": 712, "y": 468, "w": 452, "h": 154},
}


def build_starfield_svg() -> str:
    """Build deterministic celestial starfield, coordinate grid, and astrolabe SVG."""
    rng = random.Random(5050)
    parts: list[str] = []

    # Subtle background astronomical grid circles & sightlines
    for radius, dash, opacity in [
        (215, "2 6", 0.14),
        (305, "1 5", 0.11),
        (410, "4 8", 0.09),
        (525, "2 10", 0.07),
    ]:
        parts.append(
            f'<circle cx="{CENTER_X}" cy="{CENTER_Y}" r="{radius}" '
            f'fill="none" stroke="#d4af37" stroke-width="0.8" '
            f'stroke-dasharray="{dash}" opacity="{opacity}"/>'
        )

    # Subtle diagonal sightlines radiating from center
    for angle_deg in (28, 152, 208, 332, 90, 270):
        rad = math.radians(angle_deg)
        x1 = CENTER_X + math.cos(rad) * 112
        y1 = CENTER_Y + math.sin(rad) * 112
        x2 = CENTER_X + math.cos(rad) * 650
        y2 = CENTER_Y + math.sin(rad) * 650
        parts.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="#12d6df" stroke-width="0.6" stroke-dasharray="3 7" opacity="0.11"/>'
        )

    # Deterministic starfield dots
    for _ in range(280):
        x = rng.uniform(10, VIEWPORT_W - 10)
        y = rng.uniform(10, VIEWPORT_H - 10)
        r = rng.uniform(0.45, 1.35)
        op = rng.uniform(0.14, 0.72)
        pick = rng.random()
        if pick < 0.16:
            color = "#12d6df"
        elif pick < 0.34:
            color = "#f2d27a"
        else:
            color = "#dce9ff"
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" '
            f'fill="{color}" opacity="{op:.2f}"/>'
        )

    # A few crisp 4-point celestial sparkles in outer/open areas
    sparkle_coords = [
        (86, 56, 4.5, "#f2d27a", 0.65),
        (1114, 56, 4.5, "#f2d27a", 0.65),
        (542, 165, 3.8, "#12d6df", 0.55),
        (658, 165, 3.8, "#12d6df", 0.55),
        (542, 575, 3.8, "#f2d27a", 0.50),
        (658, 575, 3.8, "#f2d27a", 0.50),
        (506, 260, 3.2, "#dce9ff", 0.48),
        (694, 260, 3.2, "#dce9ff", 0.48),
        (506, 478, 3.2, "#dce9ff", 0.48),
        (694, 478, 3.2, "#dce9ff", 0.48),
    ]
    for sx, sy, sr, scolor, sop in sparkle_coords:
        d = (
            f"M {sx} {sy - sr} Q {sx} {sy} {sx + sr} {sy} "
            f"Q {sx} {sy} {sx} {sy + sr} Q {sx} {sy} {sx - sr} {sy} "
            f"Q {sx} {sy} {sx} {sy - sr} Z"
        )
        parts.append(f'<path d="{d}" fill="{scolor}" opacity="{sop}"/>')

    # Central Astrolabe Concentric Rings
    parts.append(
        f'<circle cx="{CENTER_X}" cy="{CENTER_Y}" r="118" fill="none" '
        f'stroke="#d4af37" stroke-width="0.9" opacity="0.28"/>'
    )
    parts.append(
        f'<circle cx="{CENTER_X}" cy="{CENTER_Y}" r="106" fill="none" '
        f'stroke="#12d6df" stroke-width="0.8" stroke-dasharray="4 4" opacity="0.34"/>'
    )
    parts.append(
        f'<circle cx="{CENTER_X}" cy="{CENTER_Y}" r="94" fill="rgba(7, 11, 20, 0.85)" '
        f'stroke="url(#goldRingGrad)" stroke-width="1.6"/>'
    )
    parts.append(
        f'<circle cx="{CENTER_X}" cy="{CENTER_Y}" r="82" fill="none" '
        f'stroke="#f2d27a" stroke-width="0.7" opacity="0.55"/>'
    )
    parts.append(
        f'<circle cx="{CENTER_X}" cy="{CENTER_Y}" r="74" fill="rgba(12, 19, 36, 0.94)" '
        f'stroke="#12d6df" stroke-width="0.9" opacity="0.52"/>'
    )

    # Astrolabe degree tick marks around r=82..94
    for deg in range(0, 360, 5):
        rad = math.radians(deg)
        is_major = deg % 30 == 0
        is_mid = deg % 15 == 0
        r_in = 84.0 if is_major else (87.0 if is_mid else 89.5)
        r_out = 93.0
        x1 = CENTER_X + math.cos(rad) * r_in
        y1 = CENTER_Y + math.sin(rad) * r_in
        x2 = CENTER_X + math.cos(rad) * r_out
        y2 = CENTER_Y + math.sin(rad) * r_out
        stroke = "#f2d27a" if is_major else ("#d4af37" if is_mid else "#12d6df")
        sw = "1.4" if is_major else ("0.9" if is_mid else "0.6")
        op = "0.85" if is_major else ("0.55" if is_mid else "0.35")
        parts.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'
        )

    # Compass Rose cardinal points behind central text
    for deg in (0, 90, 180, 270):
        rad = math.radians(deg)
        px = CENTER_X + math.cos(rad) * 102
        py = CENTER_Y + math.sin(rad) * 102
        lx = CENTER_X + math.cos(rad + 0.14) * 88
        ly = CENTER_Y + math.sin(rad + 0.14) * 88
        rx = CENTER_X + math.cos(rad - 0.14) * 88
        ry = CENTER_Y + math.sin(rad - 0.14) * 88
        parts.append(
            f'<polygon points="{px:.1f},{py:.1f} {lx:.1f},{ly:.1f} {rx:.1f},{ry:.1f}" '
            f'fill="#f2d27a" opacity="0.72"/>'
        )

    # Orbital tethers connecting central compass ring (r=96) to each track card anchor
    for track in TRACKS:
        rect = CARD_RECTS[(track["side"], track["slot"])]
        cy_card = rect["y"] + rect["h"] / 2.0
        if track["side"] == "left":
            ax = rect["x"] + rect["w"]
            dx = ax - CENTER_X
            dy = cy_card - CENTER_Y
            angle = math.atan2(dy, dx)
            sx = CENTER_X + math.cos(angle) * 96.0
            sy = CENTER_Y + math.sin(angle) * 96.0
            c1x = sx - 36.0
            c1y = sy
            c2x = ax + 34.0
            c2y = cy_card
        else:
            ax = rect["x"]
            dx = ax - CENTER_X
            dy = cy_card - CENTER_Y
            angle = math.atan2(dy, dx)
            sx = CENTER_X + math.cos(angle) * 96.0
            sy = CENTER_Y + math.sin(angle) * 96.0
            c1x = sx + 36.0
            c1y = sy
            c2x = ax - 34.0
            c2y = cy_card

        color = "#12d6df" if track["accent"] == "cyan" else "#f2d27a"
        path_d = (
            f"M {sx:.1f} {sy:.1f} "
            f"C {c1x:.1f} {c1y:.1f}, {c2x:.1f} {c2y:.1f}, {ax:.1f} {cy_card:.1f}"
        )
        # Soft glow underlay
        parts.append(
            f'<path d="{path_d}" fill="none" stroke="{color}" '
            f'stroke-width="3.2" opacity="0.16"/>'
        )
        # Crisp trajectory arc
        parts.append(
            f'<path d="{path_d}" fill="none" stroke="{color}" '
            f'stroke-width="1.35" opacity="0.78"/>'
        )
        # Anchor nodes on central ring and card edge
        parts.append(
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="3.4" '
            f'fill="#070b14" stroke="{color}" stroke-width="1.5"/>'
        )
        parts.append(
            f'<circle cx="{ax:.1f}" cy="{cy_card:.1f}" r="4.0" '
            f'fill="#070b14" stroke="{color}" stroke-width="1.6"/>'
        )
        parts.append(
            f'<circle cx="{ax:.1f}" cy="{cy_card:.1f}" r="1.6" fill="{color}"/>'
        )

    return "\n".join(parts)


def build_track_cards_html() -> str:
    """Build positioned HTML cards for all 6 UAOS interdisciplinary learning tracks."""
    cards: list[str] = []
    for track in TRACKS:
        rect = CARD_RECTS[(track["side"], track["slot"])]
        accent = track["accent"]
        total_nodes = sum(len(r) for r in track["rows"])

        rows_html: list[str] = []
        node_idx = 0
        for r_idx, row in enumerate(track["rows"]):
            items_html: list[str] = []
            if r_idx > 0:
                items_html.append('<span class="row-cont" aria-hidden="true">↳</span>')
            for c_idx, label in enumerate(row):
                progress = node_idx / max(total_nodes - 1, 1)
                if progress < 0.34:
                    tier_cls = "tier-foundation"
                elif progress < 0.68:
                    tier_cls = "tier-synthesis"
                else:
                    tier_cls = "tier-apex"
                step_num = f"{node_idx + 1}"
                items_html.append(
                    f'<span class="node-pill {tier_cls}">'
                    f'<span class="node-step">{step_num}</span>'
                    f'<span class="node-label">{html.escape(label)}</span>'
                    f"</span>"
                )
                if c_idx < len(row) - 1:
                    items_html.append('<span class="arrow" aria-hidden="true">→</span>')
                elif r_idx < len(track["rows"]) - 1:
                    items_html.append('<span class="arrow arrow-tail" aria-hidden="true">→</span>')
                node_idx += 1
            rows_html.append(f'<div class="node-row">{"".join(items_html)}</div>')

        card_html = f"""
        <section class="track-card accent-{accent} side-{track["side"]}"
                 style="left:{rect["x"]}px; top:{rect["y"]}px; width:{rect["w"]}px; height:{rect["h"]}px;">
          <span class="corner tl"></span>
          <span class="corner tr"></span>
          <span class="corner bl"></span>
          <span class="corner br"></span>
          <header class="card-head">
            <div class="head-left">
              <span class="track-badge">{html.escape(track["num"])}</span>
              <div class="head-titles">
                <h2>{html.escape(track["title"])}</h2>
                <div class="track-sub">{html.escape(track["subtitle"])}</div>
              </div>
            </div>
            <span class="stage-chip">{total_nodes} Düğüm</span>
          </header>
          <div class="card-divider"></div>
          <div class="nodes-wrap">
            {"".join(rows_html)}
          </div>
        </section>
        """
        cards.append(card_html)
    return "\n".join(cards)


def build_html_document() -> str:
    """Assemble full self-contained HTML5 + inline SVG + CSS document."""
    starfield_svg = build_starfield_svg()
    cards_html = build_track_cards_html()

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=1200, initial-scale=1.0" />
<title>UAOS v5.0 — Disiplinlerarası Polimatik Öğrenme Rotaları</title>
<style>
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  html, body {{
    width: {VIEWPORT_W}px;
    height: {VIEWPORT_H}px;
    overflow: hidden;
    background: #070b14;
    color: #eef3fb;
    font-family: 'Segoe UI', 'Inter', system-ui, -apple-system, sans-serif;
    -webkit-font-smoothing: antialiased;
    text-rendering: geometricPrecision;
  }}

  .canvas {{
    position: relative;
    width: {VIEWPORT_W}px;
    height: {VIEWPORT_H}px;
    background:
      radial-gradient(ellipse 68% 62% at 50% 54%, rgba(18, 214, 223, 0.10) 0%, rgba(12, 19, 36, 0.55) 46%, rgba(7, 11, 20, 0.98) 100%),
      radial-gradient(circle at 18% 28%, rgba(18, 214, 223, 0.06) 0%, transparent 40%),
      radial-gradient(circle at 82% 72%, rgba(212, 175, 55, 0.06) 0%, transparent 42%),
      linear-gradient(180deg, #070b14 0%, #0c1324 52%, #070b14 100%);
    overflow: hidden;
  }}

  /* Museum Double-Hairline Observatory Frame */
  .frame-outer {{
    position: absolute;
    inset: 10px;
    border: 1px solid rgba(212, 175, 55, 0.28);
    border-radius: 6px;
    pointer-events: none;
    z-index: 20;
  }}
  .frame-inner {{
    position: absolute;
    inset: 14px;
    border: 1px solid rgba(18, 214, 223, 0.14);
    border-radius: 4px;
    pointer-events: none;
    z-index: 20;
  }}

  /* Celestial SVG Layer */
  .celestial-svg {{
    position: absolute;
    inset: 0;
    width: {VIEWPORT_W}px;
    height: {VIEWPORT_H}px;
    pointer-events: none;
    z-index: 2;
  }}

  /* Top Header Banner */
  .top-header {{
    position: absolute;
    top: 20px;
    left: 40px;
    right: 40px;
    height: 76px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    z-index: 10;
  }}

  .kicker {{
    font-size: 9.5px;
    letter-spacing: 3.1px;
    text-transform: uppercase;
    color: rgba(18, 214, 223, 0.85);
    margin-bottom: 4px;
    font-weight: 600;
  }}

  .top-header h1 {{
    font-family: 'Georgia', 'Palatino Linotype', 'Book Antiqua', serif;
    font-size: 24px;
    font-weight: 700;
    letter-spacing: 2.6px;
    line-height: 1.15;
    background: linear-gradient(90deg, #d4af37 0%, #f8e5a0 42%, #ffffff 50%, #f2d27a 58%, #d4af37 100%);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    filter: drop-shadow(0 0 12px rgba(212, 175, 55, 0.24));
  }}

  .subtitle {{
    margin-top: 5px;
    font-size: 11.5px;
    letter-spacing: 1.5px;
    color: #b7c8de;
    font-weight: 500;
  }}

  .subtitle .dot {{
    color: #12d6df;
    margin: 0 7px;
  }}

  .header-rule {{
    position: relative;
    width: 680px;
    height: 1px;
    margin-top: 8px;
    background: linear-gradient(90deg, transparent 0%, rgba(212, 175, 55, 0.45) 24%, rgba(18, 214, 223, 0.72) 50%, rgba(212, 175, 55, 0.45) 76%, transparent 100%);
  }}
  .header-rule::after {{
    content: "";
    position: absolute;
    left: 50%;
    top: 50%;
    width: 7px;
    height: 7px;
    transform: translate(-50%, -50%) rotate(45deg);
    background: #0c1324;
    border: 1px solid #f2d27a;
    box-shadow: 0 0 8px rgba(242, 210, 122, 0.7);
  }}

  /* Central UAOS v5.0 Compass Seal */
  .compass-seal {{
    position: absolute;
    left: {CENTER_X - 72}px;
    top: {CENTER_Y - 72}px;
    width: 144px;
    height: 144px;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    z-index: 12;
    background: radial-gradient(circle at 50% 42%, rgba(18, 214, 223, 0.14) 0%, rgba(12, 19, 36, 0.88) 65%, rgba(7, 11, 20, 0.96) 100%);
    box-shadow:
      0 0 28px rgba(18, 214, 223, 0.16),
      inset 0 0 20px rgba(212, 175, 55, 0.12);
  }}

  .seal-over {{
    font-size: 8.5px;
    letter-spacing: 2.3px;
    color: #f2d27a;
    font-weight: 600;
    margin-bottom: 3px;
  }}

  .seal-main {{
    font-family: 'Georgia', 'Palatino Linotype', 'Book Antiqua', serif;
    font-size: 21px;
    font-weight: 700;
    letter-spacing: 1.2px;
    color: #ffffff;
    text-shadow: 0 0 14px rgba(18, 214, 223, 0.45);
    line-height: 1.1;
  }}

  .seal-version {{
    color: #12d6df;
    font-size: 16px;
    display: block;
    letter-spacing: 2px;
    margin-top: 1px;
  }}

  .seal-divider {{
    width: 64px;
    height: 1px;
    margin: 6px 0;
    background: linear-gradient(90deg, transparent, #d4af37, transparent);
  }}

  .seal-sub {{
    font-size: 8px;
    letter-spacing: 1.6px;
    color: #a9bfd8;
    font-weight: 600;
    text-transform: uppercase;
  }}

  /* Track Cards */
  .track-card {{
    position: absolute;
    z-index: 8;
    border-radius: 10px;
    padding: 11px 14px 10px 14px;
    display: flex;
    flex-direction: column;
    background: linear-gradient(155deg, rgba(14, 22, 42, 0.90) 0%, rgba(8, 13, 25, 0.93) 100%);
    backdrop-filter: blur(6px);
  }}

  .track-card.accent-cyan {{
    border: 1px solid rgba(18, 214, 223, 0.34);
    box-shadow:
      0 8px 24px rgba(0, 0, 0, 0.50),
      inset 0 1px 0 rgba(18, 214, 223, 0.14),
      0 0 18px rgba(18, 214, 223, 0.08);
  }}

  .track-card.accent-gold {{
    border: 1px solid rgba(212, 175, 55, 0.36);
    box-shadow:
      0 8px 24px rgba(0, 0, 0, 0.50),
      inset 0 1px 0 rgba(242, 210, 122, 0.14),
      0 0 18px rgba(212, 175, 55, 0.08);
  }}

  /* Corner L-Brackets */
  .corner {{
    position: absolute;
    width: 8px;
    height: 8px;
    pointer-events: none;
  }}
  .accent-cyan .corner {{ border-color: rgba(18, 214, 223, 0.65); }}
  .accent-gold .corner {{ border-color: rgba(242, 210, 122, 0.68); }}
  .corner.tl {{ top: -1px; left: -1px; border-top: 1.5px solid; border-left: 1.5px solid; border-top-left-radius: 10px; }}
  .corner.tr {{ top: -1px; right: -1px; border-top: 1.5px solid; border-right: 1.5px solid; border-top-right-radius: 10px; }}
  .corner.bl {{ bottom: -1px; left: -1px; border-bottom: 1.5px solid; border-left: 1.5px solid; border-bottom-left-radius: 10px; }}
  .corner.br {{ bottom: -1px; right: -1px; border-bottom: 1.5px solid; border-right: 1.5px solid; border-bottom-right-radius: 10px; }}

  .card-head {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }}

  .head-left {{
    display: flex;
    align-items: center;
    gap: 10px;
    min-width: 0;
  }}

  .track-badge {{
    flex: 0 0 auto;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Georgia', 'Palatino Linotype', serif;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.4px;
  }}

  .accent-cyan .track-badge {{
    color: #12d6df;
    background: rgba(18, 214, 223, 0.12);
    border: 1px solid rgba(18, 214, 223, 0.55);
    box-shadow: 0 0 10px rgba(18, 214, 223, 0.25);
  }}

  .accent-gold .track-badge {{
    color: #f2d27a;
    background: rgba(212, 175, 55, 0.13);
    border: 1px solid rgba(242, 210, 122, 0.58);
    box-shadow: 0 0 10px rgba(212, 175, 55, 0.25);
  }}

  .head-titles h2 {{
    font-family: 'Georgia', 'Palatino Linotype', 'Book Antiqua', serif;
    font-size: 13.8px;
    font-weight: 700;
    letter-spacing: 0.3px;
    color: #f4f7fd;
    line-height: 1.2;
    white-space: nowrap;
  }}

  .track-sub {{
    font-size: 9.6px;
    color: #8ea3c2;
    letter-spacing: 0.4px;
    margin-top: 1px;
    white-space: nowrap;
  }}

  .stage-chip {{
    flex: 0 0 auto;
    font-size: 9px;
    font-weight: 600;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    padding: 3px 7px;
    border-radius: 999px;
    color: #d6e2f3;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.12);
    white-space: nowrap;
  }}

  .card-divider {{
    height: 1px;
    margin: 8px 0 9px 0;
    background: linear-gradient(90deg, rgba(212, 175, 55, 0.40), rgba(18, 214, 223, 0.34), transparent);
  }}

  /* Node Pills & Directional Chain */
  .nodes-wrap {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 9px;
  }}

  .node-row {{
    display: flex;
    align-items: center;
    flex-wrap: nowrap;
    gap: 5px;
  }}

  .node-pill {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 8px 4px 5px;
    border-radius: 6px;
    font-size: 10.6px;
    font-weight: 600;
    line-height: 1.15;
    white-space: nowrap;
    letter-spacing: 0.15px;
  }}

  .node-step {{
    width: 14px;
    height: 14px;
    border-radius: 50%;
    font-size: 8.5px;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex: 0 0 auto;
  }}

  .tier-foundation {{
    color: #daf8fa;
    background: rgba(18, 214, 223, 0.10);
    border: 1px solid rgba(18, 214, 223, 0.36);
  }}
  .tier-foundation .node-step {{
    color: #07131a;
    background: #12d6df;
  }}

  .tier-synthesis {{
    color: #edf3fc;
    background: rgba(114, 184, 212, 0.11);
    border: 1px solid rgba(145, 198, 220, 0.34);
  }}
  .tier-synthesis .node-step {{
    color: #070b14;
    background: #9dd4df;
  }}

  .tier-apex {{
    color: #fff4d2;
    background: rgba(212, 175, 55, 0.13);
    border: 1px solid rgba(242, 210, 122, 0.45);
    box-shadow: 0 0 8px rgba(212, 175, 55, 0.12);
  }}
  .tier-apex .node-step {{
    color: #140f04;
    background: #f2d27a;
  }}

  .arrow {{
    font-size: 11px;
    font-weight: 700;
    color: rgba(242, 210, 122, 0.72);
    flex: 0 0 auto;
    line-height: 1;
  }}

  .arrow-tail {{
    color: rgba(18, 214, 223, 0.65);
  }}

  .row-cont {{
    font-size: 11px;
    font-weight: 700;
    color: rgba(18, 214, 223, 0.75);
    margin-right: 1px;
    flex: 0 0 auto;
  }}

  /* Bottom Footer Telemetry */
  .bottom-footer {{
    position: absolute;
    left: 36px;
    right: 36px;
    bottom: 20px;
    height: 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 9.5px;
    letter-spacing: 1.1px;
    color: #8ba0bf;
    z-index: 10;
    border-top: 1px solid rgba(212, 175, 55, 0.16);
    padding-top: 6px;
  }}

  .legend {{
    display: flex;
    align-items: center;
    gap: 16px;
  }}

  .legend-item {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-weight: 600;
  }}

  .swatch {{
    width: 8px;
    height: 8px;
    border-radius: 2px;
  }}
  .swatch.c1 {{ background: #12d6df; box-shadow: 0 0 6px rgba(18, 214, 223, 0.7); }}
  .swatch.c2 {{ background: #9dd4df; }}
  .swatch.c3 {{ background: #f2d27a; box-shadow: 0 0 6px rgba(242, 210, 122, 0.7); }}

  .footer-meta {{
    color: rgba(242, 210, 122, 0.78);
    font-weight: 600;
  }}
</style>
</head>
<body>
  <main class="canvas">
    <div class="frame-outer"></div>
    <div class="frame-inner"></div>

    <svg class="celestial-svg" viewBox="0 0 {VIEWPORT_W} {VIEWPORT_H}" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="goldRingGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#f2d27a" stop-opacity="0.92"/>
          <stop offset="50%" stop-color="#12d6df" stop-opacity="0.68"/>
          <stop offset="100%" stop-color="#d4af37" stop-opacity="0.92"/>
        </linearGradient>
      </defs>
      {starfield_svg}
    </svg>

    <header class="top-header">
      <div class="kicker">✦ Evrensel Akademik İşletim Sistemi · Polimatik Sentez Atlası ✦</div>
      <h1>DİSİPLİNLERARASI POLİMATİK ÖĞRENME ROTALARI</h1>
      <p class="subtitle">
        UAOS v5.0<span class="dot">·</span>6 Yüksek Kaldıraçlı Sentez Yörüngesi<span class="dot">·</span>21 Fakülte Ekosistemi
      </p>
      <div class="header-rule"></div>
    </header>

    <div class="compass-seal">
      <div class="seal-over">POLİMATİK</div>
      <div class="seal-main">UAOS<span class="seal-version">v5.0</span></div>
      <div class="seal-divider"></div>
      <div class="seal-sub">Sentez Pusulası</div>
    </div>

    {cards_html}

    <footer class="bottom-footer">
      <div class="legend">
        <span class="legend-item"><span class="swatch c1"></span>1–2 · Temel Disiplinler</span>
        <span class="legend-item"><span class="swatch c2"></span>3–4 · Çapraz Sentez</span>
        <span class="legend-item"><span class="swatch c3"></span>5–7 · Zirve Hâkimiyeti</span>
      </div>
      <div class="footer-meta">6 SENTEZ YÖRÜNGESİ · 37 DİSİPLİN DÜĞÜMÜ · 21 FAKÜLTE EKOSİSTEMİ</div>
    </footer>
  </main>
</body>
</html>
"""


def launch_browser(playwright):
    """Launch system Chrome, falling back to Microsoft Edge."""
    try:
        return playwright.chromium.launch(channel="chrome", headless=True)
    except Exception:
        return playwright.chromium.launch(channel="msedge", headless=True)


def render_learning_tracks() -> None:
    """Render the infographic to 2400x1350 RGB JPEG at assets/uaos_learning_tracks.jpg."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    html_content = build_html_document()

    with sync_playwright() as p:
        browser = launch_browser(p)
        try:
            context = browser.new_context(
                viewport={"width": VIEWPORT_W, "height": VIEWPORT_H},
                device_scale_factor=DEVICE_SCALE,
            )
            page = context.new_page()
            page.set_content(html_content, wait_until="load")

            # Verify zero horizontal or vertical overflow inside cards or canvas
            overflow_issues = page.evaluate(
                """() => {
                    const issues = [];
                    document.querySelectorAll('.track-card, .node-row, .head-titles h2').forEach(el => {
                        if (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1) {
                            issues.push({
                                cls: el.className || el.tagName,
                                text: (el.innerText || '').slice(0, 60),
                                sw: el.scrollWidth, cw: el.clientWidth,
                                sh: el.scrollHeight, ch: el.clientHeight
                            });
                        }
                    });
                    return issues;
                }"""
            )
            if overflow_issues:
                print(f"[WARN] Overflow detected: {overflow_issues}")

            png_bytes = page.screenshot(type="png", full_page=False)
        finally:
            browser.close()

    with Image.open(io.BytesIO(png_bytes)) as img:
        rgb_img = img.convert("RGB")
        expected_size = (VIEWPORT_W * DEVICE_SCALE, VIEWPORT_H * DEVICE_SCALE)
        if rgb_img.size != expected_size:
            raise RuntimeError(f"Unexpected image size {rgb_img.size}, expected {expected_size}")
        rgb_img.save(OUTPUT_PATH, format="JPEG", quality=94, optimize=True)

    print(f"[OK] Rendered {OUTPUT_PATH} ({expected_size[0]}x{expected_size[1]} RGB JPEG)")


if __name__ == "__main__":
    render_learning_tracks()
