/* ==========================================================================
   UAOS v5.5 — Discipline Comparator & Polymath Curriculum Compass Module
   Zero-dependency ES6+ IIFE component (offline-ready, TR/EN, Dark/Light)
   Exports: window.UAOSComparator = { render(containerEl, ctx) }
   ========================================================================== */
(function () {
  "use strict";

  const STYLE_ID = "uaos-comparator-styles";

  const uiState = {
    slugA: null,
    slugB: null,
    goal: "polymath",
    hours: 10,
    faculty: "all",
  };

  function defaultEscapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function clamp(val, min, max) {
    return Math.max(min, Math.min(max, val));
  }

  function normalizeText(str) {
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

  function ensureStyles() {
    if (typeof document === "undefined" || !document.head) return;
    if (document.getElementById(STYLE_ID)) return;

    const style = document.createElement("style");
    style.id = STYLE_ID;
    style.textContent = `
      .uaos-comp-wrap {
        display: flex;
        flex-direction: column;
        gap: 22px;
        color: var(--text-primary);
        font-family: var(--font-sans);
      }
      .uaos-comp-section {
        background: var(--bg-obsidian);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-lg, 16px);
        padding: 20px;
        box-shadow: var(--shadow-deep);
      }
      .uaos-comp-header {
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: flex-start;
        gap: 12px;
        margin-bottom: 16px;
        padding-bottom: 14px;
        border-bottom: 1px solid var(--border-hairline);
      }
      .uaos-comp-kicker {
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--cyan);
        margin-bottom: 4px;
      }
      .uaos-comp-kicker.gold {
        color: var(--gold);
      }
      .uaos-comp-title {
        margin: 0;
        font-family: var(--font-serif);
        font-size: 1.3rem;
        color: var(--text-primary);
        line-height: 1.25;
      }
      .uaos-comp-sub {
        margin: 4px 0 0;
        font-size: 0.84rem;
        color: var(--text-secondary);
      }
      .uaos-comp-presets {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 8px;
      }
      .uaos-chip-btn {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 11px;
        border-radius: 999px;
        border: 1px solid var(--border-hairline);
        background: var(--bg-panel);
        color: var(--text-secondary);
        font-size: 0.76rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.16s ease;
      }
      .uaos-chip-btn:hover {
        border-color: var(--border-cyan);
        color: var(--text-primary);
        background: var(--bg-panel-hover);
      }
      .uaos-chip-btn.active {
        border-color: var(--cyan);
        background: var(--cyan-soft);
        color: var(--cyan);
      }
      .uaos-chip-btn.gold.active {
        border-color: var(--gold);
        background: var(--gold-soft);
        color: var(--gold-bright, var(--gold));
      }
      .uaos-selectors-row {
        display: grid;
        grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr);
        gap: 12px;
        align-items: end;
        margin-bottom: 18px;
      }
      .uaos-select-box {
        display: flex;
        flex-direction: column;
        gap: 6px;
      }
      .uaos-select-label {
        display: flex;
        align-items: center;
        gap: 7px;
        font-size: 0.78rem;
        font-weight: 700;
        color: var(--text-secondary);
      }
      .uaos-dot {
        width: 9px;
        height: 9px;
        border-radius: 50%;
        display: inline-block;
        flex-shrink: 0;
      }
      .uaos-dot.a {
        background: var(--cyan);
        box-shadow: 0 0 8px var(--cyan);
      }
      .uaos-dot.b {
        background: var(--gold);
        box-shadow: 0 0 8px var(--gold);
      }
      .uaos-select {
        width: 100%;
        padding: 9px 12px;
        border-radius: var(--radius-md, 10px);
        border: 1px solid var(--border-hairline);
        background: var(--bg-panel);
        color: var(--text-primary);
        font-family: var(--font-sans);
        font-size: 0.86rem;
        outline: none;
        cursor: pointer;
      }
      .uaos-select:focus {
        border-color: var(--cyan);
      }
      .uaos-swap-btn {
        height: 38px;
        padding: 0 12px;
        border-radius: var(--radius-md, 10px);
        border: 1px solid var(--border-hairline);
        background: var(--bg-panel);
        color: var(--text-primary);
        font-size: 0.82rem;
        font-weight: 700;
        cursor: pointer;
        transition: all 0.16s ease;
      }
      .uaos-swap-btn:hover {
        border-color: var(--border-gold);
        background: var(--gold-soft);
        color: var(--gold);
      }
      .uaos-comp-body {
        display: grid;
        grid-template-columns: 360px minmax(0, 1fr);
        gap: 18px;
        align-items: start;
      }
      .uaos-radar-card {
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-md, 10px);
        padding: 14px;
      }
      .uaos-radar-legend {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 14px;
        margin-top: 6px;
        font-size: 0.78rem;
        color: var(--text-secondary);
      }
      .uaos-radar-legend-item {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        max-width: 155px;
      }
      .uaos-radar-legend-item span:last-child {
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
      .uaos-axis-scores {
        margin-top: 12px;
        padding-top: 10px;
        border-top: 1px solid var(--border-hairline);
        display: flex;
        flex-direction: column;
        gap: 6px;
      }
      .uaos-axis-row {
        display: grid;
        grid-template-columns: minmax(0, 1fr) 40px 40px;
        align-items: center;
        gap: 8px;
        font-size: 0.75rem;
      }
      .uaos-axis-name {
        color: var(--text-secondary);
      }
      .uaos-axis-val {
        text-align: right;
        font-family: var(--font-mono);
        font-weight: 700;
      }
      .uaos-axis-val.a { color: var(--cyan); }
      .uaos-axis-val.b { color: var(--gold); }
      .uaos-synergy-box {
        margin-top: 12px;
        padding: 10px 12px;
        border-radius: var(--radius-sm, 6px);
        background: var(--emerald-soft);
        border: 1px solid var(--border-emerald);
        font-size: 0.77rem;
        color: var(--text-primary);
      }
      .uaos-matrix-wrap {
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-md, 10px);
        overflow: hidden;
      }
      .uaos-matrix-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.83rem;
      }
      .uaos-matrix-table th,
      .uaos-matrix-table td {
        padding: 10px 12px;
        border-bottom: 1px solid var(--border-hairline);
        vertical-align: top;
        text-align: left;
      }
      .uaos-matrix-table tr:last-child td {
        border-bottom: none;
      }
      .uaos-matrix-table thead th {
        background: rgba(148, 163, 184, 0.06);
        font-size: 0.78rem;
        font-weight: 700;
        color: var(--text-secondary);
      }
      .uaos-matrix-metric {
        width: 24%;
        font-weight: 600;
        color: var(--text-secondary);
        font-size: 0.78rem;
      }
      .uaos-matrix-col {
        width: 38%;
        color: var(--text-primary);
      }
      .uaos-pill {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        padding: 3px 8px;
        border-radius: 999px;
        font-size: 0.73rem;
        font-weight: 600;
        border: 1px solid var(--border-hairline);
        background: var(--bg-obsidian);
        color: var(--text-secondary);
      }
      .uaos-pill.cyan {
        border-color: var(--border-cyan);
        background: var(--cyan-soft);
        color: var(--cyan);
      }
      .uaos-pill.gold {
        border-color: var(--border-gold);
        background: var(--gold-soft);
        color: var(--gold);
      }
      .uaos-pill.emerald {
        border-color: var(--border-emerald);
        background: var(--emerald-soft);
        color: var(--emerald);
      }
      .uaos-meter {
        height: 6px;
        border-radius: 99px;
        background: var(--bg-obsidian);
        border: 1px solid var(--border-hairline);
        overflow: hidden;
        margin-top: 5px;
      }
      .uaos-meter-fill {
        height: 100%;
        border-radius: 99px;
      }
      .uaos-meter-fill.a { background: var(--cyan); }
      .uaos-meter-fill.b { background: var(--gold); }
      .uaos-actions-inline {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
      }
      .uaos-act-btn {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        padding: 6px 10px;
        border-radius: var(--radius-sm, 6px);
        border: 1px solid var(--border-hairline);
        background: var(--bg-obsidian);
        color: var(--text-primary);
        font-size: 0.76rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.16s ease;
      }
      .uaos-act-btn:hover {
        border-color: var(--cyan);
        background: var(--cyan-soft);
        color: var(--cyan);
      }
      .uaos-act-btn.gold:hover,
      .uaos-act-btn.primary {
        border-color: var(--border-gold);
        background: var(--gold-soft);
        color: var(--gold);
      }
      .uaos-act-btn.primary:hover {
        border-color: var(--gold);
        filter: brightness(1.08);
      }

      /* Tool 2: Polymath Curriculum Compass */
      .uaos-compass-controls {
        display: grid;
        grid-template-columns: minmax(0, 1.4fr) auto minmax(0, 1fr);
        gap: 14px;
        align-items: end;
        margin-bottom: 18px;
        padding: 14px;
        border-radius: var(--radius-md, 10px);
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
      }
      .uaos-control-group {
        display: flex;
        flex-direction: column;
        gap: 7px;
      }
      .uaos-control-label {
        font-size: 0.75rem;
        font-weight: 700;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.04em;
      }
      .uaos-pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
      }
      .uaos-rec-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 14px;
      }
      .uaos-rec-card {
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 12px;
        padding: 16px;
        border-radius: var(--radius-md, 10px);
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        transition: border-color 0.16s ease, transform 0.16s ease;
      }
      .uaos-rec-card:hover {
        border-color: var(--border-cyan);
        transform: translateY(-1px);
      }
      .uaos-rec-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
      }
      .uaos-rec-rank {
        font-family: var(--font-mono);
        font-size: 0.74rem;
        font-weight: 700;
        color: var(--gold);
      }
      .uaos-rec-title {
        margin: 8px 0 4px;
        font-family: var(--font-serif);
        font-size: 1.04rem;
        color: var(--text-primary);
      }
      .uaos-rec-meta {
        font-size: 0.78rem;
        color: var(--text-secondary);
      }
      .uaos-rec-reasons {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        margin-top: 10px;
      }
      .uaos-rec-foot {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
        padding-top: 10px;
        border-top: 1px solid var(--border-hairline);
      }
      .uaos-hint-list {
        margin: 0;
        padding-left: 16px;
        font-size: 0.78rem;
        color: var(--text-secondary);
      }
      .uaos-hint-list li + li {
        margin-top: 3px;
      }
      .uaos-empty {
        padding: 24px;
        text-align: center;
        color: var(--text-muted);
        border: 1px dashed var(--border-hairline);
        border-radius: var(--radius-md, 10px);
      }

      @media (max-width: 980px) {
        .uaos-comp-body {
          grid-template-columns: 1fr;
        }
        .uaos-compass-controls {
          grid-template-columns: 1fr;
        }
      }
      @media (max-width: 720px) {
        .uaos-selectors-row {
          grid-template-columns: 1fr;
        }
        .uaos-rec-grid {
          grid-template-columns: 1fr;
        }
      }
    `;
    document.head.appendChild(style);
  }

  function buildDataIndex(DATA) {
    const containers = Array.isArray(DATA?.containers) ? DATA.containers : [];
    const disciplines = Array.isArray(DATA?.disciplines) ? DATA.disciplines : [];
    const courseModules = Array.isArray(DATA?.course_modules) ? DATA.course_modules : [];
    const monographs = Array.isArray(DATA?.monographs) ? DATA.monographs : [];
    const tracks = Array.isArray(DATA?.tracks) ? DATA.tracks : [];

    const containerByKey = Object.create(null);
    containers.forEach((c) => {
      if (c && c.key) containerByKey[c.key] = c;
    });

    const disciplineBySlug = Object.create(null);
    const disciplinesByToken = Object.create(null);
    disciplines.forEach((d) => {
      if (!d || !d.slug) return;
      disciplineBySlug[d.slug] = d;
      const toks = Array.isArray(d.tokens) ? d.tokens : [];
      toks.forEach((tok) => {
        const key = normalizeText(tok);
        if (!key || key.length < 2) return;
        if (!disciplinesByToken[key]) disciplinesByToken[key] = new Set();
        disciplinesByToken[key].add(d.slug);
      });
    });

    const modulesBySlug = Object.create(null);
    courseModules.forEach((cm) => {
      if (!cm || !cm.discipline_slug) return;
      if (!modulesBySlug[cm.discipline_slug]) modulesBySlug[cm.discipline_slug] = [];
      modulesBySlug[cm.discipline_slug].push(cm);
    });

    const monographsBySlug = Object.create(null);
    monographs.forEach((m) => {
      if (!m || !m.discipline_slug) return;
      if (!monographsBySlug[m.discipline_slug]) monographsBySlug[m.discipline_slug] = [];
      monographsBySlug[m.discipline_slug].push(m);
    });

    const tracksBySlug = Object.create(null);
    tracks.forEach((tr) => {
      if (!tr || !Array.isArray(tr.slugs)) return;
      tr.slugs.forEach((slug) => {
        if (!tracksBySlug[slug]) tracksBySlug[slug] = [];
        tracksBySlug[slug].push(tr);
      });
    });

    return {
      containers,
      disciplines,
      courseModules,
      monographs,
      tracks,
      containerByKey,
      disciplineBySlug,
      disciplinesByToken,
      modulesBySlug,
      monographsBySlug,
      tracksBySlug,
    };
  }

  function computeDisciplineMetrics(d, idx, en) {
    const tiers = Array.isArray(d.tiers) ? d.tiers : [];
    const tierCount = Number(d.tier_count != null ? d.tier_count : tiers.length) || 0;
    const isFullTier = Boolean(d.is_full_tier || tierCount >= 7);

    const relModules = idx.modulesBySlug[d.slug] || [];
    const moduleCount = Number.isFinite(d.course_module_count)
      ? d.course_module_count
      : relModules.length;

    const papers =
      Array.isArray(d.research_papers) && d.research_papers.length
        ? d.research_papers
        : idx.monographsBySlug[d.slug] || [];
    const monographCount = papers.length;

    let totalTierFiles = 0;
    let foundTiers = 0;
    let appliedTiers = 0;
    let researchTierFiles = 0;
    const prereqFiles = [];
    const careerFiles = [];

    tiers.forEach((t) => {
      const code = String(t.code || "");
      const files = Array.isArray(t.files)
        ? t.files.filter((f) => f && f.filename && f.filename.toLowerCase() !== "readme.md")
        : [];
      totalTierFiles += files.length;

      if (code === "00" || code === "01" || code === "02" || code === "03") {
        foundTiers += files.length > 0 ? 1 : 0.4;
      }
      if (code === "04" || code === "05" || code === "06") {
        appliedTiers += files.length > 0 ? 1 : 0.4;
      }
      if (code === "04" || code === "05") {
        researchTierFiles += files.length;
      }
      if (code === "00" || code === "01") {
        files.slice(0, 2).forEach((f) => prereqFiles.push(f.title || f.filename));
        if (!files.length && t.label) prereqFiles.push(t.label);
      }
      if (code === "05" || code === "06") {
        files.slice(0, 2).forEach((f) => careerFiles.push(f.title || f.filename));
        if (!files.length && t.label) careerFiles.push(t.label);
      }
    });

    const monographMinutes = papers.reduce((sum, p) => {
      const mins = Number(p.read_minutes) || Math.max(8, Math.round((Number(p.bytes) || 4000) / 1000));
      return sum + mins;
    }, 0);

    const tokens = Array.isArray(d.tokens) ? d.tokens : [];
    const trackLinks = idx.tracksBySlug[d.slug] || [];
    const peerSlugs = new Set();
    tokens.forEach((tok) => {
      const set = idx.disciplinesByToken[normalizeText(tok)];
      if (set) {
        set.forEach((s) => {
          if (s !== d.slug) peerSlugs.add(s);
        });
      }
    });
    trackLinks.forEach((tr) => {
      (tr.slugs || []).forEach((s) => {
        if (s !== d.slug) peerSlugs.add(s);
      });
    });

    const theory = clamp(
      Math.round(20 + foundTiers * 9 + monographCount * 10 + Math.min(20, monographMinutes / 8)),
      15,
      100
    );
    const applied = clamp(
      Math.round(16 + Math.min(48, moduleCount * 6) + Math.min(24, totalTierFiles * 2.5) + appliedTiers * 6),
      15,
      100
    );
    const research = clamp(
      Math.round(15 + Math.min(50, monographCount * 22) + Math.min(22, monographMinutes / 5) + researchTierFiles * 5),
      15,
      100
    );
    const crossDomain = clamp(
      Math.round(18 + trackLinks.length * 18 + Math.min(28, tokens.length * 5) + Math.min(26, peerSlugs.size / 6)),
      15,
      100
    );
    const coverage = clamp(
      Math.round((Math.min(7, tierCount) / 7) * 84 + (isFullTier ? 16 : 8)),
      15,
      100
    );

    const rigorScore = Math.round(theory * 0.3 + research * 0.35 + coverage * 0.2 + applied * 0.15);

    const container = idx.containerByKey[d.container];
    const facultyLabel = container
      ? en
        ? container.en_title || container.title || d.container_title
        : container.title || d.container_title
      : d.container_title || d.container || "-";

    const levelBadge = d.level_badge
      ? String(d.level_badge)
      : isFullTier
      ? en
        ? "✦ 7/7 Full Curriculum"
        : "✦ 7/7 Tam Müfredat"
      : en
      ? `${tierCount}/7 Tiers`
      : `${tierCount}/7 Kademe`;

    const prereqHints = [];
    if (prereqFiles.length) {
      prereqFiles.slice(0, 2).forEach((p) => prereqHints.push(p));
    } else if (tokens.length) {
      prereqHints.push(
        (en ? "Core Concepts: " : "Temel Kavramlar: ") + tokens.slice(0, 3).join(", ")
      );
    } else {
      prereqHints.push(
        en ? `Introductory ${facultyLabel} literacy` : `${facultyLabel} giriş okuryazarlığı`
      );
    }

    const careerHints = [];
    if (trackLinks.length) {
      trackLinks.slice(0, 2).forEach((tr) =>
        careerHints.push((en ? "Track: " : "Rota: ") + tr.title)
      );
    }
    if (careerFiles.length) {
      careerFiles.slice(0, 2).forEach((c) => careerHints.push(c));
    }
    if (!careerHints.length) {
      careerHints.push(
        en
          ? `Specialist & Cross-disciplinary roles in ${facultyLabel}`
          : `${facultyLabel} uzmanlık ve disiplinlerarası roller`
      );
    }

    let readerTarget = null;
    if (papers.length && papers[0].path) {
      readerTarget = { path: papers[0].path, title: papers[0].title || d.name };
    } else if (relModules.length && relModules[0].path) {
      readerTarget = { path: relModules[0].path, title: relModules[0].title || d.name };
    } else {
      for (let i = 0; i < tiers.length && !readerTarget; i++) {
        const files = Array.isArray(tiers[i].files) ? tiers[i].files : [];
        const md = files.find((f) => f && f.path && f.filename && f.filename.toLowerCase() !== "readme.md") || files[0];
        if (md && md.path) {
          readerTarget = { path: md.path, title: md.title || d.name };
        }
      }
    }
    if (!readerTarget && d.path) {
      readerTarget = { path: `${d.path}/README.md`, title: d.name };
    }

    return {
      discipline: d,
      container,
      facultyLabel,
      levelBadge,
      tierCount,
      isFullTier,
      moduleCount,
      totalTierFiles,
      monographCount,
      monographMinutes,
      tokens,
      trackLinks,
      crossDomainPeers: peerSlugs.size,
      rigorScore,
      axes: { theory, applied, research, crossDomain, coverage },
      prereqHints,
      careerHints,
      readerTarget,
    };
  }

  function findDisciplineByCandidates(disciplines, slugs, regex) {
    for (let i = 0; i < slugs.length; i++) {
      const hit = disciplines.find((d) => d.slug === slugs[i]);
      if (hit) return hit;
    }
    if (regex) {
      const hit = disciplines.find((d) => regex.test(d.slug) || regex.test(d.name));
      if (hit) return hit;
    }
    return null;
  }

  function resolvePresets(disciplines, en) {
    const specs = [
      {
        id: "cs-math",
        label: en ? "CS vs Math" : "Bilgisayar vs Matematik",
        aSlugs: ["bilgisayar_muhendisligi", "bilgisayar_bilimleri", "yazilim_muhendisligi"],
        aRx: /bilgisayar|computer/i,
        bSlugs: ["matematik", "matematik_muhendisligi"],
        bRx: /^matematik|math/i,
      },
      {
        id: "phys-phil",
        label: en ? "Physics vs Philosophy" : "Fizik vs Felsefe",
        aSlugs: ["fizik", "fizik_muhendisligi"],
        aRx: /^fizik|physics/i,
        bSlugs: ["felsefe"],
        bRx: /felsefe|philosoph/i,
      },
      {
        id: "econ-psych",
        label: en ? "Economics vs Psychology" : "Ekonomi vs Psikoloji",
        aSlugs: ["ekonomi", "iktisat"],
        aRx: /ekonomi|iktisat|econ/i,
        bSlugs: ["psikoloji"],
        bRx: /psikoloji|psych/i,
      },
    ];

    const resolved = [];
    specs.forEach((sp) => {
      const dA = findDisciplineByCandidates(disciplines, sp.aSlugs, sp.aRx);
      const dB = findDisciplineByCandidates(disciplines, sp.bSlugs, sp.bRx);
      if (dA && dB && dA.slug !== dB.slug) {
        resolved.push({ id: sp.id, label: sp.label, slugA: dA.slug, slugB: dB.slug });
      }
    });
    return resolved;
  }

  function renderRadarSvg(metricsA, metricsB, en, escapeHtml) {
    const cx = 240;
    const cy = 165;
    const radius = 88;
    const axisDefs = [
      { key: "theory", label: en ? "Theory Density" : "Teori Yoğunluğu" },
      { key: "applied", label: en ? "Applied Modules" : "Uygulama / Modül" },
      { key: "research", label: en ? "Research Depth" : "Araştırma Derinliği" },
      { key: "crossDomain", label: en ? "Cross-Domain" : "Disiplinlerarası Bağ" },
      { key: "coverage", label: en ? "Tier Coverage" : "Kademe Kapsamı" },
    ];

    const angleFor = (i) => -Math.PI / 2 + (i * 2 * Math.PI) / 5;
    const pointAt = (i, pct) => {
      const a = angleFor(i);
      const r = (pct / 100) * radius;
      return {
        x: Number((cx + r * Math.cos(a)).toFixed(1)),
        y: Number((cy + r * Math.sin(a)).toFixed(1)),
      };
    };

    const rings = [20, 40, 60, 80, 100]
      .map((pct) => {
        const pts = axisDefs.map((_, i) => {
          const p = pointAt(i, pct);
          return `${p.x},${p.y}`;
        });
        return `<polygon points="${pts.join(" ")}" fill="none" stroke="var(--border-hairline)" stroke-width="1" />`;
      })
      .join("");

    const ringTicks = [40, 80]
      .map((pct) => {
        const p = pointAt(0, pct);
        return `<text x="${p.x + 4}" y="${p.y + 3}" fill="var(--text-muted)" font-size="9" font-family="var(--font-mono)">${pct}</text>`;
      })
      .join("");

    const spokes = axisDefs
      .map((_, i) => {
        const p = pointAt(i, 100);
        return `<line x1="${cx}" y1="${cy}" x2="${p.x}" y2="${p.y}" stroke="var(--border-hairline)" stroke-width="1" />`;
      })
      .join("");

    const labels = axisDefs
      .map((ax, i) => {
        const a = angleFor(i);
        const r = radius + 20;
        const x = Number((cx + r * Math.cos(a)).toFixed(1));
        const y = Number((cy + r * Math.sin(a)).toFixed(1));
        const cos = Math.cos(a);
        const anchor = Math.abs(cos) < 0.25 ? "middle" : cos > 0 ? "start" : "end";
        const dy = Math.sin(a) < -0.5 ? "-2" : Math.sin(a) > 0.5 ? "8" : "3";
        return `<text x="${x}" y="${y}" dy="${dy}" text-anchor="${anchor}" fill="var(--text-secondary)" font-size="10.5" font-weight="600">${escapeHtml(ax.label)}</text>`;
      })
      .join("");

    const buildSeries = (metrics, colorVar, name) => {
      const pts = axisDefs.map((ax, i) => {
        const val = metrics.axes[ax.key] || 0;
        return { ...pointAt(i, val), val, label: ax.label };
      });
      const poly = `<polygon points="${pts.map((p) => `${p.x},${p.y}`).join(" ")}" fill="var(${colorVar})" fill-opacity="0.20" stroke="var(${colorVar})" stroke-width="2.2" stroke-linejoin="round" />`;
      const dots = pts
        .map(
          (p) =>
            `<circle cx="${p.x}" cy="${p.y}" r="4" fill="var(${colorVar})" stroke="var(--bg-obsidian)" stroke-width="1.5"><title>${escapeHtml(name)} · ${escapeHtml(p.label)}: ${p.val}/100</title></circle>`
        )
        .join("");
      return poly + dots;
    };

    const svg = `
      <svg viewBox="0 0 480 330" style="width:100%;height:auto;max-width:480px;display:block;margin:0 auto" role="img" aria-label="${escapeHtml(
        en ? "5-Axis Academic Radar Chart" : "5 Eksenli Akademik Radar Grafiği"
      )}">
        ${rings}
        ${spokes}
        ${ringTicks}
        ${buildSeries(metricsA, "--cyan", metricsA.discipline.name)}
        ${buildSeries(metricsB, "--gold", metricsB.discipline.name)}
        ${labels}
      </svg>`;

    const scoreRows = axisDefs
      .map(
        (ax) => `
        <div class="uaos-axis-row">
          <span class="uaos-axis-name">${escapeHtml(ax.label)}</span>
          <span class="uaos-axis-val a">${metricsA.axes[ax.key]}</span>
          <span class="uaos-axis-val b">${metricsB.axes[ax.key]}</span>
        </div>`
      )
      .join("");

    return { svg, scoreRows };
  }

  function renderSelectOptions(idx, selectedSlug, en, escapeHtml) {
    const groups = Object.create(null);
    idx.disciplines.forEach((d) => {
      const key = d.container || "__other__";
      if (!groups[key]) groups[key] = [];
      groups[key].push(d);
    });

    const orderedKeys = idx.containers
      .map((c) => c.key)
      .filter((k) => groups[k] && groups[k].length);
    Object.keys(groups).forEach((k) => {
      if (orderedKeys.indexOf(k) === -1) orderedKeys.push(k);
    });

    return orderedKeys
      .map((cKey) => {
        const cont = idx.containerByKey[cKey];
        const label = cont
          ? en
            ? cont.en_title || cont.title || cKey
            : cont.title || cKey
          : cKey;
        const opts = groups[cKey]
          .slice()
          .sort((a, b) => String(a.name).localeCompare(String(b.name), en ? "en" : "tr"))
          .map((d) => {
            const sel = d.slug === selectedSlug ? " selected" : "";
            return `<option value="${escapeHtml(d.slug)}"${sel}>${escapeHtml(d.name)}</option>`;
          })
          .join("");
        return `<optgroup label="${escapeHtml(label)}">${opts}</optgroup>`;
      })
      .join("");
  }

  function computeCompassRecommendations(idx, goal, hours, faculty, en) {
    const candidates = [];
    const goalLower = goal;
    const isMatchFaculty = (cKey) => faculty === "all" || cKey === faculty;

    const keywordScore = (text, keywords) => {
      const norm = normalizeText(text);
      let hits = 0;
      keywords.forEach((kw) => {
        if (norm.indexOf(kw) !== -1) hits += 1;
      });
      return hits;
    };

    const builderKws = ["muhendis", "yazilim", "bilgisayar", "yapay zeka", "robot", "sistem", "mimari", "uygulama", "veri", "siber"];
    const stratKws = ["stratej", "ekonomi", "iktisat", "finans", "hukuk", "yonetim", "lider", "planlama", "savunma", "jeopolitik"];
    const researchKws = ["teori", "kuantum", "genetik", "fizik", "matematik", "felsefe", "arastirma", "norobilim", "biyoloji"];

    // 1. Score Disciplines
    idx.disciplines.forEach((d) => {
      if (!isMatchFaculty(d.container)) return;
      const m = computeDisciplineMetrics(d, idx, en);
      const textBlob = [d.name, d.container_title, ...(d.tokens || [])].join(" ");
      let score = 38;
      const reasons = [];

      if (goalLower === "researcher") {
        score += m.monographCount * 16 + m.axes.research * 0.35 + keywordScore(textBlob, researchKws) * 7;
        if (m.monographCount > 0) {
          reasons.push(en ? `${m.monographCount} Research Monograph(s)` : `${m.monographCount} Araştırma Monografı`);
        }
        reasons.push(en ? `Research Depth ${m.axes.research}/100` : `Araştırma Derinliği ${m.axes.research}/100`);
      } else if (goalLower === "builder") {
        score += m.moduleCount * 6 + m.axes.applied * 0.4 + keywordScore(textBlob, builderKws) * 8;
        if (m.moduleCount > 0) {
          reasons.push(en ? `${m.moduleCount} Structured Modules` : `${m.moduleCount} Ders Modülü`);
        }
        reasons.push(en ? `Applied Focus ${m.axes.applied}/100` : `Uygulama Gücü ${m.axes.applied}/100`);
      } else if (goalLower === "strategist") {
        score += m.axes.crossDomain * 0.42 + m.trackLinks.length * 10 + keywordScore(textBlob, stratKws) * 8;
        if (m.trackLinks.length > 0) {
          reasons.push(en ? `${m.trackLinks.length} Strategic Track(s)` : `${m.trackLinks.length} Stratejik Rota Bağı`);
        }
        reasons.push(en ? `Cross-Domain ${m.axes.crossDomain}/100` : `Disiplinlerarası ${m.axes.crossDomain}/100`);
      } else {
        // polymath
        score += (m.isFullTier ? 18 : 0) + m.trackLinks.length * 11 + m.axes.crossDomain * 0.32 + m.axes.coverage * 0.2;
        if (m.isFullTier) {
          reasons.push(en ? "7/7 Full Curriculum" : "7/7 Tam Müfredat");
        }
        if (m.trackLinks.length > 0) {
          reasons.push(en ? "Polymath Synthesis Node" : "Polimatik Sentez Düğümü");
        }
      }

      if (hours === 20) {
        score += (m.isFullTier ? 12 : 0) + Math.min(10, m.tierCount * 1.4);
        reasons.push(en ? "20h/wk Deep Immersion Fit" : "20 sa/hf Derinleşme Uyumu");
      } else if (hours === 10) {
        score += (m.moduleCount >= 3 ? 9 : 4) + (m.tierCount >= 5 ? 6 : 2);
        reasons.push(en ? "10h/wk Balanced Pace" : "10 sa/hf Dengeli Tempo");
      } else {
        score += m.tierCount <= 5 ? 8 : 3;
        reasons.push(en ? "5h/wk Focused Sprint" : "5 sa/hf Odaklı Sprint");
      }

      if (faculty !== "all") {
        reasons.push(en ? "Faculty Match" : "Fakülte Odağı");
      }

      candidates.push({
        kind: "discipline",
        id: `disc:${d.slug}`,
        slug: d.slug,
        title: d.name,
        subtitle: m.facultyLabel,
        score: Math.round(score),
        badge: en ? "Discipline" : "Disiplin",
        paceNote: en
          ? `${m.tierCount}/7 tiers · ${m.moduleCount} modules · ${m.monographCount} monographs`
          : `${m.tierCount}/7 kademe · ${m.moduleCount} modül · ${m.monographCount} monograf`,
        reasons: reasons.slice(0, 3),
        actionType: m.readerTarget ? "reader" : "matrix",
        readerPath: m.readerTarget ? m.readerTarget.path : "",
        readerTitle: m.readerTarget ? m.readerTarget.title : d.name,
        container: d.container,
      });
    });

    // 2. Score Polymath Tracks
    idx.tracks.forEach((tr) => {
      const trackDiscs = (tr.slugs || []).map((s) => idx.disciplineBySlug[s]).filter(Boolean);
      const matchesFaculty =
        faculty === "all" || trackDiscs.some((d) => d.container === faculty);
      if (!matchesFaculty) return;

      let score = 50;
      const textBlob = [tr.title, tr.subtitle, ...trackDiscs.map((d) => d.name)].join(" ");
      const reasons = [];

      if (goalLower === "polymath") {
        score += 28 + trackDiscs.length * 3;
        reasons.push(en ? "Multi-Discipline Synthesis" : "Çoklu Disiplin Sentezi");
      } else if (goalLower === "strategist") {
        score += 22 + keywordScore(textBlob, stratKws) * 7;
        reasons.push(en ? "Systems Architecture Route" : "Sistem Mimarisi Rotası");
      } else if (goalLower === "builder") {
        score += 14 + keywordScore(textBlob, builderKws) * 7;
        reasons.push(en ? "Applied Engineering Sequence" : "Uygulamalı Mühendislik Hattı");
      } else {
        score += 12 + keywordScore(textBlob, researchKws) * 7;
        reasons.push(en ? "Frontier Research Pathway" : "Sınır Araştırma Hattı");
      }

      if (hours === 20) {
        score += 16;
        reasons.push(en ? "Ideal for 20h/wk Roadmap" : "20 sa/hf Rota İçin İdeal");
      } else if (hours === 10) {
        score += 10;
        reasons.push(en ? "Steady Multi-Week Track" : "Çok Haftalı Dengeli Rota");
      } else {
        score += 2;
      }

      reasons.push(en ? `${trackDiscs.length} Linked Disciplines` : `${trackDiscs.length} Bağlı Disiplin`);

      candidates.push({
        kind: "track",
        id: `track:${tr.id}`,
        trackId: tr.id,
        slug: `track:${tr.id}`,
        title: tr.title,
        subtitle: tr.subtitle || (en ? "Polymath Track" : "Polimatik Rota"),
        score: Math.round(score),
        badge: en ? "Polymath Track" : "Polimatik Rota",
        paceNote: en
          ? `${trackDiscs.length} sequential disciplines`
          : `${trackDiscs.length} aşamalı disiplin zinciri`,
        reasons: reasons.slice(0, 3),
        actionType: "track",
      });
    });

    // 3. Score Course Modules (especially strong for 5h/wk & Builder)
    idx.courseModules.forEach((cm) => {
      if (!isMatchFaculty(cm.container)) return;
      let score = 40;
      const mins = Number(cm.read_minutes) || 10;
      const reasons = [];
      const textBlob = [cm.title, cm.discipline_name, cm.tier_label].join(" ");

      if (goalLower === "builder") {
        score += 22 + keywordScore(textBlob, builderKws) * 8;
        reasons.push(en ? "Hands-on Course Module" : "Uygulamalı Ders Modülü");
      } else if (goalLower === "researcher") {
        score += (cm.tier === "05" || cm.tier === "03" ? 16 : 6) + keywordScore(textBlob, researchKws) * 6;
        reasons.push(en ? `Tier ${cm.tier} Depth` : `Kademe ${cm.tier} Derinliği`);
      } else if (goalLower === "strategist") {
        score += (cm.tier === "06" || cm.tier === "05" ? 16 : 5) + keywordScore(textBlob, stratKws) * 7;
        reasons.push(en ? "Strategic Curriculum Unit" : "Stratejik Müfredat Birimi");
      } else {
        score += 10;
        reasons.push(en ? "Cross-disciplinary Module" : "Çapraz Alan Modülü");
      }

      if (hours === 5) {
        score += mins <= 18 ? 22 : 10;
        reasons.push(en ? `~${mins} min Quick Win (5h/wk)` : `~${mins} dk Hızlı Kazanım (5 sa/hf)`);
      } else if (hours === 10) {
        score += 11;
        reasons.push(en ? `~${mins} min Core Study` : `~${mins} dk Çekirdek Çalışma`);
      } else {
        score += 4;
      }

      reasons.push(cm.discipline_name);

      candidates.push({
        kind: "module",
        id: `mod:${cm.path}`,
        slug: `mod:${cm.discipline_slug}`,
        title: cm.title,
        subtitle: `${cm.discipline_name} · ${cm.tier_label || cm.tier}`,
        score: Math.round(score),
        badge: en ? `Module ${cm.id || ""}` : `Modül ${cm.id || ""}`,
        paceNote: en ? `~${mins} min read · Tier ${cm.tier}` : `~${mins} dk okuma · Kademe ${cm.tier}`,
        reasons: reasons.slice(0, 3),
        actionType: "reader",
        readerPath: cm.path,
        readerTitle: cm.title,
        disciplineSlug: cm.discipline_slug,
      });
    });

    candidates.sort((a, b) => b.score - a.score || a.title.localeCompare(b.title));

    // Select diverse Top 4 (at most 1 item per discipline slug so results cover breadth)
    const picked = [];
    const seenKeys = new Set();
    for (let i = 0; i < candidates.length && picked.length < 4; i++) {
      const c = candidates[i];
      const dedupeKey = c.kind === "module" ? c.disciplineSlug : c.slug;
      if (seenKeys.has(dedupeKey)) continue;
      seenKeys.add(dedupeKey);
      picked.push(c);
    }
    return picked;
  }

  function render(containerEl, ctx) {
    if (!containerEl) return;
    ensureStyles();

    const safeCtx = ctx || {};
    const DATA = safeCtx.DATA || {};
    const state = safeCtx.state || {};
    const escapeHtml = typeof safeCtx.escapeHtml === "function" ? safeCtx.escapeHtml : defaultEscapeHtml;
    const toast = typeof safeCtx.toast === "function" ? safeCtx.toast : function () {};
    const switchTab = typeof safeCtx.switchTab === "function" ? safeCtx.switchTab : null;
    const openReader = typeof safeCtx.openReader === "function" ? safeCtx.openReader : null;
    const en = Boolean(state && state.lang === "en");

    const idx = buildDataIndex(DATA);
    const disciplines = idx.disciplines;

    if (!disciplines.length) {
      containerEl.innerHTML = `<div class="uaos-empty">${escapeHtml(
        en ? "No discipline data available to compare." : "Karşılaştırılacak disiplin verisi bulunamadı."
      )}</div>`;
      return;
    }

    const presets = resolvePresets(disciplines, en);

    if (!uiState.slugA || !idx.disciplineBySlug[uiState.slugA]) {
      uiState.slugA = presets[0] ? presets[0].slugA : disciplines[0].slug;
    }
    if (!uiState.slugB || !idx.disciplineBySlug[uiState.slugB]) {
      uiState.slugB = presets[0]
        ? presets[0].slugB
        : disciplines[Math.min(1, disciplines.length - 1)].slug;
    }

    const discA = idx.disciplineBySlug[uiState.slugA];
    const discB = idx.disciplineBySlug[uiState.slugB];
    const mA = computeDisciplineMetrics(discA, idx, en);
    const mB = computeDisciplineMetrics(discB, idx, en);

    const radar = renderRadarSvg(mA, mB, en, escapeHtml);

    // Synergy / Shared tokens & tracks between A and B
    const tokensBSet = new Set(mB.tokens.map(normalizeText));
    const sharedTokens = mA.tokens.filter((t) => tokensBSet.has(normalizeText(t)));
    const tracksBIds = new Set(mB.trackLinks.map((t) => t.id));
    const sharedTracks = mA.trackLinks.filter((t) => tracksBIds.has(t.id));

    let synergyText;
    if (sharedTracks.length) {
      synergyText = en
        ? `Connected via Polymath Track: ${sharedTracks.map((t) => t.title).join(", ")}`
        : `Ortak Polimatik Rota: ${sharedTracks.map((t) => t.title).join(", ")}`;
    } else if (sharedTokens.length) {
      synergyText = en
        ? `Shared concept bridges: ${sharedTokens.slice(0, 4).join(", ")}`
        : `Ortak kavram köprüleri: ${sharedTokens.slice(0, 4).join(", ")}`;
    } else if (discA.container === discB.container) {
      synergyText = en
        ? `Same Faculty (${mA.facultyLabel}) — high foundational transfer.`
        : `Aynı Fakülte (${mA.facultyLabel}) — yüksek temel bilgi aktarımı.`;
    } else {
      synergyText = en
        ? `Cross-faculty synthesis bridge (${mA.facultyLabel} × ${mB.facultyLabel}).`
        : `Fakülteler arası sentez köprüsü (${mA.facultyLabel} × ${mB.facultyLabel}).`;
    }

    const optionsA = renderSelectOptions(idx, discA.slug, en, escapeHtml);
    const optionsB = renderSelectOptions(idx, discB.slug, en, escapeHtml);

    const goals = [
      { id: "researcher", label: en ? "🔬 Researcher" : "🔬 Araştırmacı" },
      { id: "builder", label: en ? "🛠️ Builder" : "🛠️ Mühendis" },
      { id: "strategist", label: en ? "🏛️ Architect / Strategist" : "🏛️ Stratejist / Mimar" },
      { id: "polymath", label: en ? "🌌 Polymath" : "🌌 Polimat" },
    ];
    const hourOptions = [5, 10, 20];

    const recommendations = computeCompassRecommendations(
      idx,
      uiState.goal,
      uiState.hours,
      uiState.faculty,
      en
    );

    const facultyOptionsHtml = [
      `<option value="all"${uiState.faculty === "all" ? " selected" : ""}>${escapeHtml(
        en ? "All Faculties (21)" : "Tüm Fakülteler (21)"
      )}</option>`,
    ]
      .concat(
        idx.containers.map((c) => {
          const title = en ? c.en_title || c.title || c.key : c.title || c.key;
          const sel = uiState.faculty === c.key ? " selected" : "";
          return `<option value="${escapeHtml(c.key)}"${sel}>${escapeHtml(title)}</option>`;
        })
      )
      .join("");

    containerEl.innerHTML = `
      <div class="uaos-comp-wrap">
        <!-- TOOL 1: SIDE-BY-SIDE DISCIPLINE COMPARATOR -->
        <section class="uaos-comp-section" aria-label="${escapeHtml(
          en ? "Side-by-Side Discipline Comparator" : "Disiplin Karşılaştırıcı"
        )}">
          <div class="uaos-comp-header">
            <div>
              <div class="uaos-comp-kicker">${escapeHtml(
                en ? "ACADEMIC MATRIX · 5-AXIS BENCHMARK" : "AKADEMİK MATRİS · 5 EKSENLİ KARŞILAŞTIRMA"
              )}</div>
              <h2 class="uaos-comp-title">⚖️ ${escapeHtml(
                en ? "Side-by-Side Discipline Comparator" : "Disiplin Karşılaştırıcı"
              )}</h2>
              <p class="uaos-comp-sub">${escapeHtml(
                en
                  ? `Compare any two of ${disciplines.length} disciplines across curriculum depth, modules, monographs, and cross-domain reach.`
                  : `${disciplines.length} disiplin arasından herhangi ikisini kademe derinliği, modül, monograf ve disiplinlerarası erişim açısından kıyaslayın.`
              )}</p>
            </div>
            <div class="uaos-comp-presets">
              ${presets
                .map((p) => {
                  const isActive = p.slugA === discA.slug && p.slugB === discB.slug;
                  return `<button type="button" class="uaos-chip-btn${isActive ? " active" : ""}" data-preset-a="${escapeHtml(
                    p.slugA
                  )}" data-preset-b="${escapeHtml(p.slugB)}">${escapeHtml(p.label)}</button>`;
                })
                .join("")}
            </div>
          </div>

          <div class="uaos-selectors-row">
            <div class="uaos-select-box">
              <label class="uaos-select-label" for="uaos-comp-select-a">
                <span class="uaos-dot a"></span>
                <span>${escapeHtml(en ? "Discipline A" : "Disiplin A")}</span>
              </label>
              <select id="uaos-comp-select-a" class="uaos-select">${optionsA}</select>
            </div>

            <button type="button" id="uaos-comp-swap" class="uaos-swap-btn" title="${escapeHtml(
              en ? "Swap A and B" : "A ve B Disiplinlerini Değiştir"
            )}">⇄ ${escapeHtml(en ? "Swap" : "Değiştir")}</button>

            <div class="uaos-select-box">
              <label class="uaos-select-label" for="uaos-comp-select-b">
                <span class="uaos-dot b"></span>
                <span>${escapeHtml(en ? "Discipline B" : "Disiplin B")}</span>
              </label>
              <select id="uaos-comp-select-b" class="uaos-select">${optionsB}</select>
            </div>
          </div>

          <div class="uaos-comp-body">
            <div class="uaos-radar-card">
              ${radar.svg}
              <div class="uaos-radar-legend">
                <span class="uaos-radar-legend-item" title="${escapeHtml(discA.name)}">
                  <span class="uaos-dot a"></span>
                  <span>${escapeHtml(discA.name)}</span>
                </span>
                <span class="uaos-radar-legend-item" title="${escapeHtml(discB.name)}">
                  <span class="uaos-dot b"></span>
                  <span>${escapeHtml(discB.name)}</span>
                </span>
              </div>
              <div class="uaos-axis-scores">
                ${radar.scoreRows}
              </div>
              <div class="uaos-synergy-box">
                <strong>${escapeHtml(en ? "Synthesis Signal:" : "Sentez Sinyali:")}</strong> ${escapeHtml(synergyText)}
              </div>
            </div>

            <div class="uaos-matrix-wrap">
              <table class="uaos-matrix-table">
                <thead>
                  <tr>
                    <th class="uaos-matrix-metric">${escapeHtml(en ? "Dimension" : "Ölçüt")}</th>
                    <th class="uaos-matrix-col"><span class="uaos-dot a" style="margin-right:6px;"></span>${escapeHtml(discA.name)}</th>
                    <th class="uaos-matrix-col"><span class="uaos-dot b" style="margin-right:6px;"></span>${escapeHtml(discB.name)}</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Parent Faculty" : "Ana Fakülte")}</td>
                    <td class="uaos-matrix-col">${escapeHtml(mA.facultyLabel)}</td>
                    <td class="uaos-matrix-col">${escapeHtml(mB.facultyLabel)}</td>
                  </tr>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Level / Tier" : "Seviye / Kademe")}</td>
                    <td class="uaos-matrix-col"><span class="uaos-pill cyan">${escapeHtml(mA.levelBadge)}</span></td>
                    <td class="uaos-matrix-col"><span class="uaos-pill gold">${escapeHtml(mB.levelBadge)}</span></td>
                  </tr>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Course Modules" : "Ders Modülleri")}</td>
                    <td class="uaos-matrix-col">
                      <strong>${mA.moduleCount}</strong> ${escapeHtml(en ? "modules" : "modül")}
                      <span style="color:var(--text-muted); font-size:0.75rem;">(${mA.totalTierFiles} ${escapeHtml(en ? "tier docs" : "kademe belgesi")})</span>
                    </td>
                    <td class="uaos-matrix-col">
                      <strong>${mB.moduleCount}</strong> ${escapeHtml(en ? "modules" : "modül")}
                      <span style="color:var(--text-muted); font-size:0.75rem;">(${mB.totalTierFiles} ${escapeHtml(en ? "tier docs" : "kademe belgesi")})</span>
                    </td>
                  </tr>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Monographs" : "Monograflar")}</td>
                    <td class="uaos-matrix-col">
                      <strong>${mA.monographCount}</strong> ${escapeHtml(en ? "monographs" : "monograf")}
                      ${mA.monographMinutes ? `<span style="color:var(--text-muted); font-size:0.75rem;">(~${mA.monographMinutes} ${escapeHtml(en ? "min" : "dk")})</span>` : ""}
                    </td>
                    <td class="uaos-matrix-col">
                      <strong>${mB.monographCount}</strong> ${escapeHtml(en ? "monographs" : "monograf")}
                      ${mB.monographMinutes ? `<span style="color:var(--text-muted); font-size:0.75rem;">(~${mB.monographMinutes} ${escapeHtml(en ? "min" : "dk")})</span>` : ""}
                    </td>
                  </tr>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Cognitive Rigor" : "Bilişsel Yoğunluk")}</td>
                    <td class="uaos-matrix-col">
                      <span><strong>${mA.rigorScore}</strong>/100</span>
                      <div class="uaos-meter"><div class="uaos-meter-fill a" style="width:${mA.rigorScore}%"></div></div>
                    </td>
                    <td class="uaos-matrix-col">
                      <span><strong>${mB.rigorScore}</strong>/100</span>
                      <div class="uaos-meter"><div class="uaos-meter-fill b" style="width:${mB.rigorScore}%"></div></div>
                    </td>
                  </tr>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Cross-Domain Reach" : "Disiplinlerarası Erişim")}</td>
                    <td class="uaos-matrix-col">
                      <strong>${mA.axes.crossDomain}</strong>/100
                      <span style="color:var(--text-muted); font-size:0.75rem;">(${mA.crossDomainPeers} ${escapeHtml(en ? "linked peers" : "bağlı disiplin")})</span>
                    </td>
                    <td class="uaos-matrix-col">
                      <strong>${mB.axes.crossDomain}</strong>/100
                      <span style="color:var(--text-muted); font-size:0.75rem;">(${mB.crossDomainPeers} ${escapeHtml(en ? "linked peers" : "bağlı disiplin")})</span>
                    </td>
                  </tr>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Prerequisite Hints" : "Ön Koşul İpuçları")}</td>
                    <td class="uaos-matrix-col">
                      <ul class="uaos-hint-list">
                        ${mA.prereqHints.map((h) => `<li>${escapeHtml(h)}</li>`).join("")}
                      </ul>
                    </td>
                    <td class="uaos-matrix-col">
                      <ul class="uaos-hint-list">
                        ${mB.prereqHints.map((h) => `<li>${escapeHtml(h)}</li>`).join("")}
                      </ul>
                    </td>
                  </tr>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Career Pathways" : "Kariyer & Çıkış Yolları")}</td>
                    <td class="uaos-matrix-col">
                      <ul class="uaos-hint-list">
                        ${mA.careerHints.map((h) => `<li>${escapeHtml(h)}</li>`).join("")}
                      </ul>
                    </td>
                    <td class="uaos-matrix-col">
                      <ul class="uaos-hint-list">
                        ${mB.careerHints.map((h) => `<li>${escapeHtml(h)}</li>`).join("")}
                      </ul>
                    </td>
                  </tr>
                  <tr>
                    <td class="uaos-matrix-metric">${escapeHtml(en ? "Direct Actions" : "Doğrudan Eylemler")}</td>
                    <td class="uaos-matrix-col">
                      <div class="uaos-actions-inline">
                        <button type="button" class="uaos-act-btn" data-open-reader="${escapeHtml(
                          mA.readerTarget ? mA.readerTarget.path : ""
                        )}" data-reader-title="${escapeHtml(
                          mA.readerTarget ? mA.readerTarget.title : discA.name
                        )}" data-reader-slug="${escapeHtml(discA.slug)}">📖 ${escapeHtml(
                          en ? "Open in Reader" : "Okuyucuda Aç"
                        )}</button>
                        <button type="button" class="uaos-act-btn" data-view-modules="${escapeHtml(
                          discA.container
                        )}" data-disc-name="${escapeHtml(discA.name)}">📘 ${escapeHtml(
                          en ? "View Modules" : "Modülleri Gör"
                        )}</button>
                      </div>
                    </td>
                    <td class="uaos-matrix-col">
                      <div class="uaos-actions-inline">
                        <button type="button" class="uaos-act-btn gold" data-open-reader="${escapeHtml(
                          mB.readerTarget ? mB.readerTarget.path : ""
                        )}" data-reader-title="${escapeHtml(
                          mB.readerTarget ? mB.readerTarget.title : discB.name
                        )}" data-reader-slug="${escapeHtml(discB.slug)}">📖 ${escapeHtml(
                          en ? "Open in Reader" : "Okuyucuda Aç"
                        )}</button>
                        <button type="button" class="uaos-act-btn gold" data-view-modules="${escapeHtml(
                          discB.container
                        )}" data-disc-name="${escapeHtml(discB.name)}">📘 ${escapeHtml(
                          en ? "View Modules" : "Modülleri Gör"
                        )}</button>
                      </div>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </section>

        <!-- TOOL 2: POLYMATH CURRICULUM COMPASS -->
        <section class="uaos-comp-section" aria-label="${escapeHtml(
          en ? "Polymath Curriculum Compass" : "Polimatik Müfredat Pusulası"
        )}">
          <div class="uaos-comp-header">
            <div>
              <div class="uaos-comp-kicker gold">${escapeHtml(
                en ? "ADAPTIVE PATHWAY ENGINE" : "UYARLANABİLİR MÜFREDAT MOTORU"
              )}</div>
              <h2 class="uaos-comp-title">🧭 ${escapeHtml(
                en ? "Polymath Curriculum Compass" : "Polimatik Müfredat Pusulası"
              )}</h2>
              <p class="uaos-comp-sub">${escapeHtml(
                en
                  ? "Select your archetype, weekly study bandwidth, and optional faculty lens to rank the top 4 paths."
                  : "Hedef arketipinizi, haftalık çalışma sürenizi ve isteğe bağlı fakülte odağınızı seçerek en uygun 4 rotayı keşfedin."
              )}</p>
            </div>
          </div>

          <div class="uaos-compass-controls">
            <div class="uaos-control-group">
              <span class="uaos-control-label">${escapeHtml(en ? "1. Target Archetype" : "1. Hedef Profil")}</span>
              <div class="uaos-pill-row">
                ${goals
                  .map(
                    (g) =>
                      `<button type="button" class="uaos-chip-btn gold${
                        uiState.goal === g.id ? " active" : ""
                      }" data-compass-goal="${escapeHtml(g.id)}">${escapeHtml(g.label)}</button>`
                  )
                  .join("")}
              </div>
            </div>

            <div class="uaos-control-group">
              <span class="uaos-control-label">${escapeHtml(en ? "2. Weekly Hours" : "2. Haftalık Süre")}</span>
              <div class="uaos-pill-row">
                ${hourOptions
                  .map(
                    (hr) =>
                      `<button type="button" class="uaos-chip-btn${
                        uiState.hours === hr ? " active" : ""
                      }" data-compass-hours="${hr}">${hr} ${escapeHtml(en ? "h/wk" : "sa/hf")}</button>`
                  )
                  .join("")}
              </div>
            </div>

            <div class="uaos-control-group">
              <label class="uaos-control-label" for="uaos-compass-faculty">${escapeHtml(
                en ? "3. Focus Faculty (Optional)" : "3. Fakülte Odağı (İsteğe Bağlı)"
              )}</label>
              <select id="uaos-compass-faculty" class="uaos-select">${facultyOptionsHtml}</select>
            </div>
          </div>

          ${
            recommendations.length
              ? `<div class="uaos-rec-grid">
                  ${recommendations
                    .map(
                      (rec, i) => `
                    <article class="uaos-rec-card">
                      <div>
                        <div class="uaos-rec-top">
                          <span class="uaos-rec-rank">#${i + 1} · ${escapeHtml(
                            en ? `Match ${Math.min(99, rec.score)}` : `Uyum ${Math.min(99, rec.score)}`
                          )}</span>
                          <span class="uaos-pill ${rec.kind === "track" ? "gold" : rec.kind === "module" ? "emerald" : "cyan"}">${escapeHtml(
                            rec.badge
                          )}</span>
                        </div>
                        <h3 class="uaos-rec-title">${escapeHtml(rec.title)}</h3>
                        <div class="uaos-rec-meta">${escapeHtml(rec.subtitle)}</div>
                        <div class="uaos-rec-reasons">
                          ${rec.reasons
                            .map((r) => `<span class="uaos-pill">${escapeHtml(r)}</span>`)
                            .join("")}
                        </div>
                      </div>
                      <div class="uaos-rec-foot">
                        <span style="font-size:0.75rem; color:var(--text-muted);">${escapeHtml(rec.paceNote)}</span>
                        <button type="button" class="uaos-act-btn primary" data-rec-idx="${i}">🚀 ${escapeHtml(
                          en ? "Open Track / Module" : "Rotayı / Modülü Aç"
                        )}</button>
                      </div>
                    </article>`
                    )
                    .join("")}
                </div>`
              : `<div class="uaos-empty">${escapeHtml(
                  en
                    ? "No matching tracks or modules found for this faculty filter."
                    : "Seçili fakülte filtresi için eşleşen rota veya modül bulunamadı."
                )}</div>`
          }
        </section>
      </div>
    `;

    // Wire events cleanly
    const selA = containerEl.querySelector("#uaos-comp-select-a");
    const selB = containerEl.querySelector("#uaos-comp-select-b");
    const swapBtn = containerEl.querySelector("#uaos-comp-swap");
    const facSel = containerEl.querySelector("#uaos-compass-faculty");

    if (selA) {
      selA.addEventListener("change", function () {
        uiState.slugA = selA.value;
        render(containerEl, safeCtx);
      });
    }
    if (selB) {
      selB.addEventListener("change", function () {
        uiState.slugB = selB.value;
        render(containerEl, safeCtx);
      });
    }
    if (swapBtn) {
      swapBtn.addEventListener("click", function () {
        const tmp = uiState.slugA;
        uiState.slugA = uiState.slugB;
        uiState.slugB = tmp;
        render(containerEl, safeCtx);
      });
    }

    containerEl.querySelectorAll("[data-preset-a]").forEach((btn) => {
      btn.addEventListener("click", function () {
        uiState.slugA = btn.getAttribute("data-preset-a");
        uiState.slugB = btn.getAttribute("data-preset-b");
        render(containerEl, safeCtx);
      });
    });

    containerEl.querySelectorAll("[data-open-reader]").forEach((btn) => {
      btn.addEventListener("click", function () {
        const rPath = btn.getAttribute("data-open-reader");
        const rTitle = btn.getAttribute("data-reader-title");
        const rSlug = btn.getAttribute("data-reader-slug");
        if (openReader && rPath) {
          openReader(rPath, rTitle, rSlug);
        } else {
          toast(
            en
              ? "Reader preview unavailable for this item."
              : "Bu öğe için okuyucu önizlemesi bulunamadı."
          );
        }
      });
    });

    containerEl.querySelectorAll("[data-view-modules]").forEach((btn) => {
      btn.addEventListener("click", function () {
        const contKey = btn.getAttribute("data-view-modules");
        const dName = btn.getAttribute("data-disc-name");
        if (state && typeof state === "object") {
          state.selectedFaculty = contKey || "all";
          state.searchQuery = "";
          state.searchNorm = "";
        }
        if (switchTab) {
          switchTab("modules");
          toast(
            en
              ? `Filtered modules for ${dName || contKey}`
              : `${dName || contKey} için modüller listeleniyor`
          );
        } else {
          toast(dName || contKey);
        }
      });
    });

    containerEl.querySelectorAll("[data-compass-goal]").forEach((btn) => {
      btn.addEventListener("click", function () {
        uiState.goal = btn.getAttribute("data-compass-goal") || "polymath";
        render(containerEl, safeCtx);
      });
    });

    containerEl.querySelectorAll("[data-compass-hours]").forEach((btn) => {
      btn.addEventListener("click", function () {
        const hrs = Number(btn.getAttribute("data-compass-hours"));
        if (hrs === 5 || hrs === 10 || hrs === 20) {
          uiState.hours = hrs;
          render(containerEl, safeCtx);
        }
      });
    });

    if (facSel) {
      facSel.addEventListener("change", function () {
        uiState.faculty = facSel.value || "all";
        render(containerEl, safeCtx);
      });
    }

    containerEl.querySelectorAll("[data-rec-idx]").forEach((btn) => {
      btn.addEventListener("click", function () {
        const i = Number(btn.getAttribute("data-rec-idx"));
        const rec = recommendations[i];
        if (!rec) return;

        if (rec.actionType === "track") {
          if (state && typeof state === "object") {
            state.activeTrackId = rec.trackId;
          }
          if (switchTab) {
            switchTab("tracks");
            toast(
              en ? `Opened track: ${rec.title}` : `Rota açıldı: ${rec.title}`
            );
          }
        } else if (rec.actionType === "reader" && rec.readerPath && openReader) {
          openReader(rec.readerPath, rec.readerTitle || rec.title, rec.disciplineSlug || rec.slug);
        } else if (switchTab) {
          if (state && typeof state === "object" && rec.container) {
            state.selectedFaculty = rec.container;
          }
          switchTab("matrix");
        }
      });
    });
  }

  window.UAOSComparator = {
    render: render,
  };
})();
