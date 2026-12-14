/* ==========================================================================
   UAOS v5.5 Interactive Academic Operating System — Client Engine
   Zero-dependency ES6+, synthesizing Quartz, developer-roadmap, & Starlight
   ========================================================================== */
(function () {
  "use strict";

  const DATA = JSON.parse(document.getElementById("uaos-data").textContent);
  const STORAGE_KEY_PROGRESS = "uaos_v55_progress";
  const STORAGE_KEY_THEME = "uaos_v55_theme";
  const STORAGE_KEY_LANG = "uaos_v55_lang";

  // ------------------------------------------------------------------
  // UTILITIES
  // ------------------------------------------------------------------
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

  function createRng(seed) {
    let t = seed >>> 0;
    return function () {
      t += 0x6d2b79f5;
      let r = Math.imul(t ^ (t >>> 15), 1 | t);
      r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    };
  }

  function loadProgress() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY_PROGRESS);
      if (raw) {
        const parsed = JSON.parse(raw);
        if (parsed && typeof parsed === "object" && parsed.done && typeof parsed.done === "object") {
          return parsed.done;
        }
      }
    } catch (_e) {
      /* ignore storage errors */
    }
    return Object.create(null);
  }

  function saveProgress(doneMap) {
    try {
      localStorage.setItem(STORAGE_KEY_PROGRESS, JSON.stringify({ version: "5.5", done: doneMap }));
    } catch (_e) {
      /* ignore storage errors */
    }
  }

  // ------------------------------------------------------------------
  // BILINGUAL STRINGS (TR / EN)
  // ------------------------------------------------------------------
  const I18N = {
    tr: {
      brandTag: "Evrensel Akademik İşletim Sistemi",
      brandSub: "21 Fakülte · 374 Disiplin · 156 Ders Modülü · 50 Araştırma Monografı",
      tabShowcase: "🏛️ Vitrin",
      tabGraph: "🌌 Bilgi Grafiği",
      tabMatrix: "📚 Disiplin Matrisi",
      tabModules: "📘 Ders Modülleri",
      tabMonographs: "🔬 Monograflar",
      tabTracks: "🛤️ Rotalar",
      tabStudio: "⏱️ Stüdyo",
      cmdHint: "Hızlı Ara…",
      resetFilters: "Sıfırla",
      inspectorKicker: "Akademik Müfettiş",
      legFac: "Fakülte (21)",
      legDisc: "Disiplin Yıldızı",
      legMono: "Monograflı",
      legFull: "7/7 Tam Müfredat",
      legDone: "Tamamlandı",
      legTrack: "Polimatik Rota",
    },
    en: {
      brandTag: "Universal Academic Operating System",
      brandSub: "21 Faculties · 374 Disciplines · 156 Course Modules · 50 Research Monographs",
      tabShowcase: "🏛️ Showcase",
      tabGraph: "🌌 Knowledge Graph",
      tabMatrix: "📚 Discipline Matrix",
      tabModules: "📘 Course Modules",
      tabMonographs: "🔬 Monographs",
      tabTracks: "🛤️ Polymath Tracks",
      tabStudio: "⏱️ Studio",
      cmdHint: "Quick Search…",
      resetFilters: "Reset",
      inspectorKicker: "Academic Inspector",
      legFac: "Faculty (21)",
      legDisc: "Discipline Star",
      legMono: "Has Monograph",
      legFull: "7/7 Full Curriculum",
      legDone: "Completed",
      legTrack: "Polymath Track",
    },
  };

  // ------------------------------------------------------------------
  // LOOKUP MAPS & SEARCH INDEXING
  // ------------------------------------------------------------------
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

  // ------------------------------------------------------------------
  // APPLICATION STATE
  // ------------------------------------------------------------------
  const state = {
    activeTab: "showcase",
    lang: localStorage.getItem(STORAGE_KEY_LANG) === "en" ? "en" : "tr",
    theme: localStorage.getItem(STORAGE_KEY_THEME) === "light" ? "light" : "dark",
    searchQuery: "",
    searchNorm: "",
    selectedFaculty: "all",
    selectedTier: "all",
    onlyFullTier: false,
    onlyMonographs: false,
    onlyCompleted: false,
    activeTrackId: null,
    selectedNodeId: "core",
    highlightMonographs: true,
    openAccordions: Object.create(null),
    drawerOpen: false,
    doneMap: loadProgress(),
    cmdOpen: false,
    cmdScope: "all",
    cmdActiveIdx: 0,
    readerPath: null,
    quoteIdx: 0,
  };

  DATA.containers.slice(0, 3).forEach((c) => {
    state.openAccordions[c.key] = true;
  });

  // ------------------------------------------------------------------
  // DOM REFERENCES
  // ------------------------------------------------------------------
  const controlsStrip = document.getElementById("controls-strip");
  const facultyPillsEl = document.getElementById("faculty-pills");
  const searchInput = document.getElementById("search-input");
  const searchClear = document.getElementById("search-clear");
  const matchBadge = document.getElementById("match-badge");
  const progressPillText = document.getElementById("progress-pill-text");
  const langToggle = document.getElementById("lang-toggle");
  const themeToggle = document.getElementById("theme-toggle");
  const drawerToggle = document.getElementById("drawer-toggle");
  const inspectorEl = document.getElementById("inspector");
  const inspectorBody = document.getElementById("inspector-body");
  const inspectorClose = document.getElementById("inspector-close");
  const graphTrackBar = document.getElementById("graph-track-bar");
  const trackBanner = document.getElementById("track-banner");
  const tooltipEl = document.getElementById("graph-tooltip");
  const canvas = document.getElementById("graph-canvas");
  const ctx = canvas.getContext("2d");

  const cmdModal = document.getElementById("cmd-modal");
  const cmdInput = document.getElementById("cmd-input");
  const cmdResults = document.getElementById("cmd-results");

  const readerModal = document.getElementById("reader-modal");
  const readerProgressBar = document.getElementById("reader-progress-bar");
  const readerBadge = document.getElementById("reader-badge");
  const readerTitle = document.getElementById("reader-title");
  const readerSubtitle = document.getElementById("reader-subtitle");
  const readerToggleDone = document.getElementById("reader-toggle-done");
  const readerInspectDept = document.getElementById("reader-inspect-dept");
  const readerGithubLink = document.getElementById("reader-github-link");
  const readerToc = document.getElementById("reader-toc");
  const readerContent = document.getElementById("reader-content");

  // ------------------------------------------------------------------
  // PROGRESS & THEME HELPERS
  // ------------------------------------------------------------------
  function getTotalTrackableCount() {
    return (DATA.course_modules || []).length + DATA.monographs.length;
  }

  function getProgressStats() {
    const doneKeys = Object.keys(state.doneMap).filter((k) => state.doneMap[k]);
    const doneSet = new Set(doneKeys);
    const completedDepts = new Set();
    const completedContainers = new Set();

    (DATA.course_modules || []).forEach((cm) => {
      if (doneSet.has(cm.path)) {
        completedDepts.add(cm.discipline_slug);
        completedContainers.add(cm.container);
      }
    });
    DATA.monographs.forEach((m) => {
      if (doneSet.has(m.path)) {
        completedDepts.add(m.discipline_slug);
        completedContainers.add(m.container);
      }
    });

    const total = getTotalTrackableCount();
    const count = doneKeys.length;
    const pct = total ? Math.round((count / total) * 100) : 0;

    let rank = state.lang === "en" ? "I-Type (Initiate)" : "I-Tipi (Başlangıç)";
    if (completedContainers.size >= 4 || count >= 20) {
      rank = state.lang === "en" ? "M-Type (Solopreneur Polymath)" : "M-Tipi (Solopreneur Polimat)";
    } else if (completedDepts.size >= 2 || count >= 10) {
      rank = state.lang === "en" ? "Π-Type (Dual-Core Polymath)" : "Π-Tipi (Çift Çekirdekli Polimat)";
    } else if (count >= 3) {
      rank = state.lang === "en" ? "T-Type (Broad Generalist)" : "T-Tipi (Geniş Yatay Uzman)";
    }

    return { count, total, pct, depts: completedDepts.size, containers: completedContainers.size, rank };
  }

  function isDisciplineCompleted(d) {
    const files = [];
    (d.tiers || []).forEach((t) => {
      (t.files || []).forEach((f) => {
        if (f.path) files.push(f.path);
      });
    });
    return files.length > 0 && files.some((p) => Boolean(state.doneMap[p]));
  }

  function toggleDone(path) {
    if (!path) return;
    if (state.doneMap[path]) {
      delete state.doneMap[path];
    } else {
      state.doneMap[path] = true;
    }
    saveProgress(state.doneMap);
    updateProgressUI();
    renderCurrentTab();
    renderInspector();
    if (state.readerPath === path) {
      updateReaderDoneButton();
    }
  }

  function updateProgressUI() {
    const st = getProgressStats();
    progressPillText.textContent = `${st.count} / ${st.total}`;
  }

  function toast(msg, kind) {
    if (window.UAOSUX && typeof window.UAOSUX.toast === "function") {
      window.UAOSUX.toast(msg, kind || "info");
    }
  }

  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem(STORAGE_KEY_THEME, theme);
    themeToggle.textContent = theme === "dark" ? "🌙" : "☀️";
    if (state.activeTab === "graph") drawGraph();
  }

  function applyLang(lang) {
    state.lang = lang;
    localStorage.setItem(STORAGE_KEY_LANG, lang);
    document.documentElement.setAttribute("lang", lang);
    langToggle.textContent = lang.toUpperCase();
    const dict = I18N[lang] || I18N.tr;
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const k = el.dataset.i18n;
      if (dict[k]) el.textContent = dict[k];
    });
    searchInput.placeholder =
      lang === "en"
        ? "Search discipline, faculty, course module, or monograph... (Shortcut: /)"
        : "Disiplin, fakülte, ders modülü veya monograf ara... (Kısayol: /)";
    renderFacultyPills();
    updateMatchBadge();
    updateProgressUI();
    renderCurrentTab();
    renderInspector();
  }

  // ------------------------------------------------------------------
  // FILTERS
  // ------------------------------------------------------------------
  function matchesDiscipline(d) {
    if (state.selectedFaculty !== "all" && d.container !== state.selectedFaculty) return false;
    if (state.onlyFullTier && !d.is_full_tier) return false;
    if (state.onlyMonographs && !(d.research_papers || []).length) return false;
    if (state.onlyCompleted && !isDisciplineCompleted(d)) return false;
    if (!state.searchNorm) return true;
    const terms = state.searchNorm.split(/\s+/).filter(Boolean);
    return terms.every((t) => d._norm.includes(t));
  }

  function matchesMonograph(m) {
    if (state.selectedFaculty !== "all" && m.container !== state.selectedFaculty) return false;
    if (state.onlyCompleted && !state.doneMap[m.path]) return false;
    if (!state.searchNorm) return true;
    const terms = state.searchNorm.split(/\s+/).filter(Boolean);
    return terms.every((t) => m._norm.includes(t));
  }

  function matchesCourseModule(cm) {
    if (state.selectedFaculty !== "all" && cm.container !== state.selectedFaculty) return false;
    if (state.selectedTier !== "all" && cm.tier !== state.selectedTier) return false;
    if (state.onlyCompleted && !state.doneMap[cm.path]) return false;
    if (!state.searchNorm) return true;
    const terms = state.searchNorm.split(/\s+/).filter(Boolean);
    return terms.every((t) => cm._norm.includes(t));
  }

  function getContainerLabel(c) {
    if (state.lang === "en" && c.en_title) return c.en_title;
    return c.title;
  }

  function getContainerSummary(c) {
    if (state.lang === "en" && c.en_summary) return c.en_summary;
    return c.summary || "";
  }

  function renderFacultyPills() {
    const allActive = state.selectedFaculty === "all" ? "active" : "";
    const allTxt = state.lang === "en" ? "All" : "Tümü";
    let html = `<button class="faculty-pill ${allActive}" data-faculty="all" type="button">
      <span class="pill-dot" style="background: var(--cyan)"></span>
      <span>${allTxt}</span>
      <span class="pill-count">${DATA.stats.disciplines}</span>
    </button>`;

    DATA.containers.forEach((c) => {
      const isActive = state.selectedFaculty === c.key ? "active" : "";
      const title = getContainerLabel(c).replace(/^[^\w\u00C0-\u024F]+\s*/, "");
      html += `<button class="faculty-pill ${isActive}" data-faculty="${escapeHtml(c.key)}" title="${escapeHtml(getContainerLabel(c))}" type="button">
        <span class="pill-dot" style="background:${escapeHtml(c.color)}"></span>
        <span>${escapeHtml(title)}</span>
        <span class="pill-count">${c.dept_count}</span>
      </button>`;
    });
    facultyPillsEl.innerHTML = html;
  }

  function updateMatchBadge() {
    const count = DATA.disciplines.filter(matchesDiscipline).length;
    const label = state.lang === "en" ? "disciplines" : "disiplin";
    matchBadge.textContent = `${count} / ${DATA.stats.disciplines} ${label}`;
  }

  // ------------------------------------------------------------------
  // TAB 1: MONUMENTAL SHOWCASE LANDING (Starlight + roadmap.sh + Arat)
  // ------------------------------------------------------------------
  function renderShowcaseView() {
    const panel = document.getElementById("panel-showcase");
    const en = state.lang === "en";
    const ps = getProgressStats();
    const flagships = DATA.disciplines.filter((d) => d.is_full_tier);
    const quotes = DATA.pantheon_quotes || [];
    const activeQuote = quotes[state.quoteIdx % Math.max(1, quotes.length)] || {
      quote: "Basitlik, en üst düzeydeki gelişmişliktir.",
      author: "Leonardo da Vinci",
    };

    const kpis = [
      { val: DATA.stats.containers, lbl: en ? "Faculties" : "Fakülte", cls: "" },
      { val: DATA.stats.disciplines, lbl: en ? "Disciplines" : "Disiplin", cls: "" },
      { val: DATA.stats.modules, lbl: en ? "Tiers (00–06)" : "Kademe", cls: "" },
      { val: DATA.stats.course_modules || 0, lbl: en ? "Modules" : "Ders Modülü", cls: "" },
      { val: DATA.stats.monographs, lbl: en ? "Monographs" : "Monograf", cls: "gold" },
      { val: DATA.stats.tracks, lbl: en ? "Tracks" : "Polimatik Rota", cls: "gold" },
    ];

    const galleryItems = [
      {
        img: "./assets/uaos_study_sanctuary.png",
        title: en ? "Deep Work Study Studio & Quiz Arena" : "Derin Çalışma Stüdyosu & Sınav Arenası",
        desc: en ? "Pomodoro focus rings, Markdown scratchpad, SM-2 flashcards, and discipline comparator." : "Pomodoro kronometresi, Markdown defteri, aktif hatırlama kartları ve disiplin karşılaştırıcı.",
        tab: "studio",
      },
      {
        img: "./assets/uaos_constellation_nebula.png",
        title: en ? "21-Faculty Constellation Graph" : "21 Fakülte Takımyıldız Grafiği",
        desc: en ? "Polar orbital atlas connecting 374 academic disciplines across 6 polymath tracks." : "374 akademik disiplini 6 polimatik rota boyunca bağlayan göksel bilgi grafiği.",
        tab: "graph",
      },
      {
        img: "./assets/uaos_research_library.png",
        title: en ? "156 Course Modules & Reader Pro" : "156 Ders Modülü & Okuyucu Pro",
        desc: en ? "Offline math formulas, interactive Mermaid diagrams, collapsible TOC, and clean PDF print." : "Çevrimdışı matematik formülleri, Mermaid diyagramları, akıllı içindekiler ve PDF çıktısı.",
        tab: "modules",
      },
      {
        img: "./assets/uaos_discipline_matrix.jpg",
        title: en ? "Universal Discipline Matrix" : "Evrensel Disiplin Matrisi",
        desc: en ? "21 faculties & 374 academic disciplines unified under one 7-tier protocol." : "21 fakülte ve 374 disiplini tek 7-kademeli arayüzde birleştiren göksel atlas.",
        tab: "matrix",
      },
      {
        img: "./assets/uaos_monographs_lab.jpg",
        title: en ? "50 Frontier Research Monographs" : "50 Sınır Araştırma Monografı",
        desc: en ? "Quantum, fusion, CRISPR, DRFM, LLM reasoning, and formal verification." : "Kuantum, füzyon, CRISPR, DRFM, LLM akıl yürütme ve biçimsel doğrulama.",
        tab: "monographs",
      },
      {
        img: "./assets/uaos_learning_tracks.jpg",
        title: en ? "6 Interdisciplinary Polymath Tracks" : "6 Polimatik Öğrenme Rotası",
        desc: en ? "Cross-faculty constellations from AI & Aerospace to Longevity & FinTech." : "Yapay zeka ve uzaydan longevity ve fintek'e fakülteler arası sentez rotaları.",
        tab: "tracks",
      },
    ];

    const models = DATA.mental_models || [];

    panel.innerHTML = `
      <div class="showcase-wrap">
        <!-- HERO -->
        <section class="hero-card">
          <div>
            <span class="hero-eyebrow">UAOS v5.5 POLYMATH • ${en ? "OPEN-SOURCE KNOWLEDGE OS" : "AÇIK KAYNAK BİLGİ İŞLETİM SİSTEMİ"}</span>
            <h2 class="hero-h1">
              ${en
                ? "University Courses: <span>Universal Academic</span> Operating System"
                : "University Courses: <span>Evrensel Akademik</span> İşletim Sistemi"}
            </h2>
            <p class="hero-lead">
              ${en
                ? "Not a passive folder of notes — an interconnected cognitive headquarters spanning 21 faculties, 374 disciplines, 156 structured course modules, and 50 frontier research monographs."
                : "Sıradan bir ders notu arşivi değil — 21 fakülte, 374 akademik disiplin, 156 yapılandırılmış ders modülü ve 50 sınır araştırma monografını tek etkileşimli merkezde birleştiren bilişsel karargâh."}
            </p>

            <div class="hero-search-bar" id="hero-open-cmd" role="button" tabindex="0">
              <span>🔍</span>
              <span>${en ? "Search disciplines, LEED, CRISPR, Paxos, or mental models…" : "Disiplin, LEED, CRISPR, Paxos veya zihinsel model ara…"}</span>
              <kbd>⌘K</kbd>
            </div>

            <div class="hero-ctas">
              <button class="cta-btn primary" type="button" data-go-tab="graph">🌌 ${en ? "Explore Knowledge Graph" : "Bilgi Grafiğini Başlat"}</button>
              <button class="cta-btn" type="button" data-go-tab="studio">⏱️ ${en ? "Study Studio & Quiz" : "Çalışma Stüdyosu"}</button>
              <button class="cta-btn" type="button" data-go-tab="modules">📘 ${en ? "156 Course Modules" : "156 Ders Modülünü Keşfet"}</button>
              <button class="cta-btn gold" type="button" data-go-tab="monographs">🔬 ${en ? "50 Master Monographs" : "50 Master Monograf"}</button>
              <button class="cta-btn" type="button" data-read-path="readme.md" data-read-title="UAOS Ana Ansiklopedi (readme.md)">📖 ${en ? "Read Encyclopedia" : "Ana Ansiklopediyi Oku"}</button>
            </div>

            <div class="hero-kpis">
              ${kpis
                .map(
                  (k) => `<div class="hero-kpi ${k.cls}">
                    <div class="hero-kpi-val hero-stat-val" data-target="${escapeHtml(k.val)}">${escapeHtml(k.val)}</div>
                    <div class="hero-kpi-lbl">${escapeHtml(k.lbl)}</div>
                  </div>`
                )
                .join("")}
            </div>
          </div>

          <div class="hero-art-frame">
            <img src="./assets/uaos_portal_hero_v6.png" alt="UAOS v5.5 Cosmic Observatory" />
            <div class="hero-art-caption">
              <span>✦ 21/21 ${en ? "Full 7-Tier Faculty Coverage" : "Fakültede 7/7 Tam Müfredat"}</span>
              <span class="badge-gold">MIT Open Source</span>
            </div>
          </div>
        </section>

        <!-- PERSONAL PROGRESS TELEMETRY (roadmap.sh pattern) -->
        <section class="progress-strip">
          <div class="progress-main">
            <div class="progress-head">
              <div>
                <strong>${en ? "Your Polymath Mastery Telemetry" : "Polimatik İlerleme Telemetrisi"}</strong>
                <span class="rank-badge" style="margin-left:8px;">${escapeHtml(ps.rank)}</span>
              </div>
              <span style="font-family:var(--font-mono); font-size:0.78rem; color:var(--text-secondary)">
                ${ps.count} / ${ps.total} (${ps.pct}%) · ${ps.depts} ${en ? "disciplines" : "disiplin"} · ${ps.containers} ${en ? "faculties" : "fakülte"}
              </span>
            </div>
            <div class="progress-bar-bg">
              <div class="progress-bar-fill" style="width:${ps.pct}%"></div>
            </div>
          </div>
          <div class="progress-actions">
            <button class="btn-link" id="btn-export-progress" type="button">⬇ ${en ? "Export JSON" : "Dışa Aktar"}</button>
            <button class="btn-link" id="btn-import-progress" type="button">⬆ ${en ? "Import JSON" : "İçe Aktar"}</button>
            <input id="input-import-progress" type="file" accept="application/json,.json" hidden />
            <button class="btn-link" id="btn-reset-progress" type="button">↺ ${en ? "Reset" : "Sıfırla"}</button>
          </div>
        </section>

        <!-- 21 FACULTY BENTO ATLAS -->
        <section>
          <div class="section-head">
            <div>
              <h2 class="section-title">🏛️ ${en ? "21 Faculty Containers Bento Atlas" : "21 Tematik Fakülte Bento Atlası"}</h2>
              <p class="section-sub">${en ? "Click any faculty to inspect its disciplines, course modules, and research monographs." : "Herhangi bir fakülte kartına tıklayarak o alandaki disiplinleri, dersleri ve monografları keşfedin."}</p>
            </div>
            <button class="btn-link gold" type="button" data-go-tab="matrix">${en ? "Open Full 374 Matrix →" : "374 Disiplin Matrisini Aç →"}</button>
          </div>

          <div class="bento-grid">
            ${DATA.containers
              .map(
                (c) => `
              <article class="bento-card" data-open-faculty="${escapeHtml(c.key)}" style="border-top: 3px solid ${escapeHtml(c.color)}">
                <div>
                  <div class="bento-top">
                    <h3 class="bento-title">${escapeHtml(getContainerLabel(c))}</h3>
                    <span class="pill-dot" style="background:${escapeHtml(c.color)}; margin-top:5px;"></span>
                  </div>
                  <p class="bento-summary" style="margin-top:6px;">${escapeHtml(getContainerSummary(c))}</p>
                </div>
                ${c.quote ? `<p class="bento-quote">${escapeHtml(c.quote)}</p>` : ""}
                <div class="bento-foot">
                  <span class="badge-cyan">${c.dept_count} ${en ? "Depts" : "Bölüm"}</span>
                  <span class="badge-cyan">📘 ${c.course_module_count || 0}</span>
                  <span class="badge-gold">🔬 ${c.monograph_count}</span>
                </div>
              </article>`
              )
              .join("")}
          </div>
        </section>

        <!-- 26 FLAGSHIP PORTALS SPOTLIGHT -->
        <section>
          <div class="section-head">
            <div>
              <h2 class="section-title">⭐ ${en ? "26 Full-Tier (00–06) Flagship Portals" : "26 Tam Kademeli (00–06) Amiral Portal"}</h2>
              <p class="section-sub">${en ? "100% coverage across all 21 faculties — every portal below includes full 00–06 course modules and a master monograph." : "21/21 fakültede %100 kapsam — aşağıdaki her amiral bölüm tam 00–06 ders modüllerine ve master monografa sahiptir."}</p>
            </div>
            <button class="btn-link" type="button" data-go-tab="modules">${en ? "Browse All 156 Modules →" : "Tüm 156 Modüle Git →"}</button>
          </div>

          <div class="flagship-grid">
            ${flagships
              .map((d) => {
                const c = containerByKey[d.container];
                const col = c ? c.color : "#12d6df";
                const mono = (d.research_papers || [])[0];
                return `
                  <article class="flagship-card">
                    <div>
                      <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
                        <span class="badge-cyan">✦ 7/7</span>
                        <span style="font-size:0.71rem; color:${escapeHtml(col)}; font-weight:600;">${escapeHtml((c && c.short_title) || d.container)}</span>
                      </div>
                      <h3 style="font-family:var(--font-serif); font-size:0.98rem; margin:6px 0 4px;">${escapeHtml(d.name)}</h3>
                      <div style="font-size:0.73rem; color:var(--text-muted);">${mono ? `🔬 ${escapeHtml(mono.title)}` : ""}</div>
                    </div>
                    <div class="action-row">
                      <button class="btn-link" type="button" data-select-node="dept:${escapeHtml(d.slug)}">🧭 ${en ? "Inspect" : "İncele"}</button>
                      <button class="btn-link gold" type="button" data-read-path="${escapeHtml(d.path + "/README.md")}" data-read-title="${escapeHtml(d.name)}">📖 ${en ? "Read Portal" : "Sitede Oku"}</button>
                    </div>
                  </article>`;
              })
              .join("")}
          </div>
        </section>

        <!-- VISUAL UNIVERSE & PANTHEON QUOTE -->
        <section>
          <div class="section-head">
            <div>
              <h2 class="section-title">🎨 ${en ? "Epistemic Visual Atlas & Pantheon" : "Epistemik Görsel Atlas & Panteon"}</h2>
              <p class="section-sub">${escapeHtml(activeQuote.quote)} — <strong>${escapeHtml(activeQuote.author)}</strong></p>
            </div>
            <button class="btn-link gold" id="btn-next-quote" type="button">↻ ${en ? "Next Thinker Quote" : "Yeni Düşünür Sözü"}</button>
          </div>
          <div class="gallery-grid">
            ${galleryItems
              .map(
                (g) => `
              <article class="gallery-card" style="cursor:pointer" data-go-tab="${escapeHtml(g.tab)}">
                <img src="${escapeHtml(g.img)}" alt="${escapeHtml(g.title)}" loading="lazy" />
                <div class="gallery-card-body">
                  <h3 class="gallery-card-title">${escapeHtml(g.title)}</h3>
                  <p class="gallery-card-desc">${escapeHtml(g.desc)}</p>
                </div>
              </article>`
              )
              .join("")}
          </div>
        </section>

        <!-- 16 POLYMATH MENTAL MODELS -->
        <section>
          <div class="section-head">
            <div>
              <h2 class="section-title">🧠 ${en ? "16 Polymath Mental Models" : "Polimatin 16 Zihinsel Modeli"}</h2>
              <p class="section-sub">${en ? "Foundational reasoning primitives for synthesis, systems architecture, and decision-making." : "Sentez, sistem mimarisi ve stratejik karar alma için temel akıl yürütme modelleri."}</p>
            </div>
          </div>
          <div class="models-grid">
            ${models
              .map(
                (m) => `
              <article class="model-card">
                <div class="model-num">#${String(m.id).padStart(2, "0")}</div>
                <div class="model-name">${escapeHtml(m.name)}</div>
                <div class="model-desc">${escapeHtml(en && m.en_desc ? m.en_desc : m.desc)}</div>
                <div class="model-thinker">— ${escapeHtml(m.thinker)}</div>
              </article>`
              )
              .join("")}
          </div>
        </section>

        <!-- ARAT DYNAMICS VISUAL FOOTER -->
        <footer class="arat-footer">
          <a href="https://github.com/ARAT-DYNAMICS" target="_blank" rel="noopener">
            <img class="arat-footer-banner" src="./assets/arat-dynamics-footer.svg" alt="University Courses (UAOS) — Arat Dynamics" />
          </a>
          <div class="arat-footer-meta">
            <a href="https://github.com/ARAT-DYNAMICS" target="_blank" rel="noopener"><strong>Arat Dynamics</strong></a>
            <span>·</span>
            <a href="https://github.com/bahattinyunus" target="_blank" rel="noopener"><strong>Bahattin Yunus ÇETİN</strong></a>
            <span>·</span>
            <span>MIT License · © 2024–2026 UAOS v5.5</span>
            <span>·</span>
            <a href="${escapeHtml(DATA.repo_url)}" target="_blank" rel="noopener">GitHub Repository</a>
            <span>·</span>
            <button class="btn-link" type="button" id="btn-scroll-top">↑ ${en ? "Back to Top" : "Başa Dön"}</button>
          </div>
        </footer>
      </div>
    `;

    const heroCard = panel.querySelector(".hero-card");
    if (heroCard && window.UAOSHeroCanvas) {
      if (typeof window.UAOSHeroCanvas.mount === "function") {
        window.UAOSHeroCanvas.mount(heroCard, () => state.theme);
      }
      if (typeof window.UAOSHeroCanvas.animateCounters === "function") {
        window.UAOSHeroCanvas.animateCounters(heroCard);
      }
    }
  }

  // ------------------------------------------------------------------
  // TAB 2: CONSTELLATION GRAPH (Polar Layout + Smooth Camera Easing)
  // ------------------------------------------------------------------
  const graphNodes = [];
  const graphEdges = [];
  const nodeById = Object.create(null);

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

    const totalWeight = DATA.containers.reduce((acc, c) => acc + Math.max(c.dept_count, 7), 0);
    let cursorAngle = -Math.PI / 2;

    DATA.containers.forEach((c, cIdx) => {
      const weight = Math.max(c.dept_count, 7);
      const span = (weight / totalWeight) * Math.PI * 2;
      const startAngle = cursorAngle;
      const endAngle = cursorAngle + span;
      const midAngle = (startAngle + endAngle) / 2;
      cursorAngle = endAngle;

      const hubOrbit = 250 + (cIdx % 2) * 34;
      const hubNode = {
        id: `container:${c.key}`,
        type: "container",
        container: c,
        x: Math.cos(midAngle) * hubOrbit,
        y: Math.sin(midAngle) * hubOrbit,
        angle: midAngle,
        radius: Math.max(12, Math.min(23, 9 + Math.sqrt(c.dept_count) * 1.9)),
        color: c.color,
        label: c.title.replace(/^[^\w\u00C0-\u024F]+\s*/, ""),
      };
      graphNodes.push(hubNode);
      nodeById[hubNode.id] = hubNode;

      graphEdges.push({ from: coreNode, to: hubNode, kind: "core-hub", color: c.color });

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
        const dist = rBase + (((dIdx * 37) % 5) * 10 - 20);
        const hasMono = (d.research_papers || []).length > 0;

        const dNode = {
          id: `dept:${d.slug}`,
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
        nodeById[dNode.id] = dNode;
        graphEdges.push({ from: hubNode, to: dNode, kind: "hub-dept", color: c.color });
      });
    });
  }

  buildGraphGeometry();

  const camera = { x: 0, y: 0, scale: 0.48, minScale: 0.18, maxScale: 3.4 };
  let animRaf = 0;
  let hoveredNode = null;
  let isDragging = false;
  let dragMoved = false;
  let dragStartX = 0;
  let dragStartY = 0;
  let camStartX = 0;
  let camStartY = 0;
  let canvasWidth = 800;
  let canvasHeight = 600;

  function animateCamera(targetX, targetY, targetScale) {
    if (animRaf) cancelAnimationFrame(animRaf);
    const startX = camera.x;
    const startY = camera.y;
    const startS = camera.scale;
    const startT = performance.now();
    const duration = 360;

    function step(now) {
      const t = Math.min(1, (now - startT) / duration);
      const ease = 1 - Math.pow(1 - t, 3);
      camera.x = startX + (targetX - startX) * ease;
      camera.y = startY + (targetY - startY) * ease;
      camera.scale = startS + (targetScale - startS) * ease;
      drawGraph();
      if (t < 1) {
        animRaf = requestAnimationFrame(step);
      } else {
        animRaf = 0;
      }
    }
    animRaf = requestAnimationFrame(step);
  }

  function fitGraphToViewport() {
    const minDim = Math.min(canvasWidth, canvasHeight);
    const targetScale = Math.max(0.24, Math.min(0.75, minDim / 1720));
    animateCamera(0, 0, targetScale);
  }

  function focusNodeInGraph(nodeId) {
    const node = nodeById[nodeId];
    if (!node) return;
    const targetScale = node.type === "core" ? 0.52 : node.type === "container" ? 0.85 : 1.35;
    animateCamera(-node.x, -node.y, targetScale);
  }

  function screenToWorld(sx, sy) {
    return {
      x: (sx - canvasWidth / 2) / camera.scale - camera.x,
      y: (sy - canvasHeight / 2) / camera.scale - camera.y,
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
      if (dx * dx + dy * dy <= r * r) return n;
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
    const isLight = state.theme === "light";
    ctx.save();
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    ctx.fillStyle = isLight ? "#f4f0e6" : "#060a13";
    ctx.fillRect(0, 0, canvasWidth, canvasHeight);

    const radGrad = ctx.createRadialGradient(
      canvasWidth / 2,
      canvasHeight / 2,
      20,
      canvasWidth / 2,
      canvasHeight / 2,
      Math.max(canvasWidth, canvasHeight) * 0.72
    );
    radGrad.addColorStop(0, isLight ? "rgba(11, 114, 133, 0.08)" : "rgba(18, 214, 223, 0.09)");
    radGrad.addColorStop(1, "rgba(0, 0, 0, 0)");
    ctx.fillStyle = radGrad;
    ctx.fillRect(0, 0, canvasWidth, canvasHeight);

    ctx.translate(canvasWidth / 2, canvasHeight / 2);
    ctx.scale(camera.scale, camera.scale);
    ctx.translate(camera.x, camera.y);

    if (!isLight) {
      for (let i = 0; i < bgStars.length; i++) {
        const st = bgStars[i];
        ctx.fillStyle = `rgba(203, 213, 225, ${st.a})`;
        ctx.beginPath();
        ctx.arc(st.x, st.y, st.r, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    const ringRadii = [265, 420, 590, 760];
    ctx.lineWidth = 1 / camera.scale;
    ringRadii.forEach((rr, idx) => {
      ctx.strokeStyle = idx === 0
        ? (isLight ? "rgba(11, 114, 133, 0.18)" : "rgba(18, 214, 223, 0.16)")
        : (isLight ? "rgba(23, 32, 51, 0.08)" : "rgba(148, 163, 184, 0.07)");
      ctx.beginPath();
      ctx.arc(0, 0, rr, 0, Math.PI * 2);
      ctx.stroke();
    });

    const hasFilter = state.selectedFaculty !== "all" || Boolean(state.searchNorm) || state.onlyFullTier || state.onlyMonographs;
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

    graphEdges.forEach((e) => {
      let alpha = e.kind === "core-hub" ? 0.30 : 0.16;
      if (hasFilter) {
        const toMatch = e.to.type === "container"
          ? matchedContainers.has(e.to.container.key)
          : matchedDeptSlugs.has(e.to.discipline.slug);
        alpha = toMatch ? 0.45 : 0.03;
      }
      if (activeTrack && e.kind === "hub-dept") {
        alpha = trackSlugOrder[e.to.discipline.slug] ? 0.45 : 0.04;
      }
      if (state.selectedNodeId === e.to.id || state.selectedNodeId === e.from.id) {
        alpha = Math.max(alpha, 0.68);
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

    if (activeTrack && activeTrack.slugs.length > 1) {
      const trackNodes = activeTrack.slugs.map((s) => nodeById[`dept:${s}`]).filter(Boolean);
      if (trackNodes.length > 1) {
        ctx.save();
        ctx.strokeStyle = "rgba(212, 175, 55, 0.28)";
        ctx.lineWidth = 8 / camera.scale;
        ctx.lineCap = "round";
        ctx.lineJoin = "round";
        ctx.beginPath();
        trackNodes.forEach((n, idx) => (idx === 0 ? ctx.moveTo(n.x, n.y) : ctx.lineTo(n.x, n.y)));
        ctx.stroke();

        ctx.strokeStyle = "#d4af37";
        ctx.lineWidth = 2.6 / camera.scale;
        ctx.setLineDash([8 / camera.scale, 5 / camera.scale]);
        ctx.beginPath();
        trackNodes.forEach((n, idx) => (idx === 0 ? ctx.moveTo(n.x, n.y) : ctx.lineTo(n.x, n.y)));
        ctx.stroke();
        ctx.restore();
      }
    }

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
      const isDone = n.type === "discipline" && isDisciplineCompleted(n.discipline);

      ctx.save();
      ctx.globalAlpha = dimmed ? 0.14 : 1;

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

      if (n.isFullTier) {
        ctx.strokeStyle = "rgba(18, 214, 223, 0.78)";
        ctx.lineWidth = 1.2 / Math.max(0.65, camera.scale);
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.radius + 5.8, 0, Math.PI * 2);
        ctx.stroke();
      }

      if (isSelected || isHovered) {
        ctx.strokeStyle = isSelected ? "#12d6df" : (isLight ? "#172033" : "#eef2ff");
        ctx.lineWidth = 2.4 / Math.max(0.65, camera.scale);
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.radius + 7.5, 0, Math.PI * 2);
        ctx.stroke();
      }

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
        ctx.fillStyle = isDone
          ? "#34d399"
          : (n.hasMonograph && state.highlightMonographs ? "#f5d76e" : n.color);
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.radius, 0, Math.PI * 2);
        ctx.fill();
        if (n.type === "container") {
          ctx.strokeStyle = isLight ? "#ffffff" : "#060a13";
          ctx.lineWidth = 2;
          ctx.stroke();
        }
      }

      const fontSize = Math.max(9, Math.min(13, 11 / Math.sqrt(camera.scale)));
      if (n.type === "core") {
        ctx.fillStyle = "#eef2ff";
        ctx.font = `700 ${Math.round(fontSize + 1)}px sans-serif`;
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText("UAOS", 0, 0);
      } else if (n.type === "container" && camera.scale >= 0.32) {
        ctx.fillStyle = isLight ? "#172033" : "#eef2ff";
        ctx.font = `600 ${Math.round(fontSize)}px sans-serif`;
        ctx.textAlign = "center";
        ctx.textBaseline = "top";
        const shortLbl = n.label.length > 22 ? n.label.slice(0, 20) + "…" : n.label;
        ctx.fillText(shortLbl, n.x, n.y + n.radius + 5);
      } else if (
        n.type === "discipline" &&
        (inTrackStep || isSelected || isHovered || (camera.scale >= 0.92 && !dimmed) || (state.searchNorm && !dimmed && camera.scale >= 0.48))
      ) {
        ctx.fillStyle = inTrackStep ? (isLight ? "#744d06" : "#fde68a") : (isLight ? "#172033" : "#e2e8f0");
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

  function renderGraphTrackBar() {
    graphTrackBar.innerHTML = DATA.tracks
      .map((tr) => {
        const active = state.activeTrackId === tr.id ? "active" : "";
        return `<button class="track-chip ${active}" data-track-id="${escapeHtml(tr.id)}" title="${escapeHtml(tr.subtitle)}" type="button">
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
        </div>`;
    } else {
      trackBanner.classList.remove("visible");
      trackBanner.innerHTML = "";
    }
  }

  function toggleTrackOverlay(trackId, forceOn) {
    state.activeTrackId = forceOn ? trackId : (state.activeTrackId === trackId ? null : trackId);
    renderGraphTrackBar();
    drawGraph();
  }

  // ------------------------------------------------------------------
  // TAB 3: DISCIPLINE MATRIX
  // ------------------------------------------------------------------
  function renderMatrixView() {
    const panel = document.getElementById("panel-matrix");
    const en = state.lang === "en";
    const filtered = DATA.disciplines.filter(matchesDiscipline);
    const grouped = Object.create(null);
    filtered.forEach((d) => {
      if (!grouped[d.container]) grouped[d.container] = [];
      grouped[d.container].push(d);
    });

    const visibleContainers = DATA.containers.filter((c) => grouped[c.key] && grouped[c.key].length > 0);

    let html = `
      <div class="matrix-toolbar">
        <div>
          <h2 style="margin:0; font-family:var(--font-serif); font-size:1.25rem;">📚 ${en ? "Discipline Matrix" : "Disiplin Matrisi"}</h2>
          <div style="font-size:0.8rem; color:var(--text-secondary)">
            ${visibleContainers.length} ${en ? "Faculties" : "Fakülte"} · ${filtered.length} ${en ? "disciplines" : "disiplin"} (${DATA.stats.full_tier_disciplines || 0} × 7/7)
          </div>
        </div>
        <div style="display:flex; flex-wrap:wrap; gap:7px;">
          <button class="icon-btn ${state.onlyFullTier ? "active" : ""}" id="btn-only-full-tier" type="button">✦ ${en ? "Only 7/7 Full Tier" : "Yalnızca 7/7 Tam"}</button>
          <button class="icon-btn ${state.onlyMonographs ? "active" : ""}" id="btn-only-mono" type="button">🔬 ${en ? "Has Monograph" : "Monograflı"}</button>
          <button class="icon-btn" id="btn-expand-all" type="button">${en ? "Expand All" : "Tümünü Aç"}</button>
          <button class="icon-btn" id="btn-collapse-all" type="button">${en ? "Collapse All" : "Tümünü Kapat"}</button>
        </div>
      </div>`;

    if (!visibleContainers.length) {
      html += `<div class="empty-state">${en ? "No matching disciplines found." : "Arama veya filtreyle eşleşen disiplin bulunamadı."}</div>`;
      panel.innerHTML = html;
      return;
    }

    html += `<div class="matrix-grid">`;
    visibleContainers.forEach((c) => {
      const depts = grouped[c.key];
      const isOpen =
        Boolean(state.searchNorm) ||
        state.selectedFaculty !== "all" ||
        state.onlyFullTier ||
        state.onlyMonographs ||
        Boolean(state.openAccordions[c.key]);
      const monoTotal = depts.reduce((acc, d) => acc + (d.research_papers || []).length, 0);
      const modTotal = depts.reduce((acc, d) => acc + (d.course_module_count || 0), 0);

      html += `
        <div class="faculty-accordion">
          <button class="faculty-acc-head" data-acc-toggle="${escapeHtml(c.key)}" type="button">
            <span class="faculty-acc-left">
              <span class="pill-dot" style="background:${escapeHtml(c.color)}; width:11px; height:11px;"></span>
              <span class="faculty-acc-title">${escapeHtml(getContainerLabel(c))}</span>
            </span>
            <span class="faculty-acc-meta">
              <span>${depts.length} ${en ? "Depts" : "Disiplin"}</span>
              ${modTotal ? `<span class="badge-cyan">📘 ${modTotal}</span>` : ""}
              ${monoTotal ? `<span class="badge-gold">🔬 ${monoTotal}</span>` : ""}
              <span>${isOpen ? "▾" : "▸"}</span>
            </span>
          </button>`;

      if (isOpen) {
        html += `<div class="dept-card-grid">`;
        depts.forEach((d) => {
          const mc = (d.research_papers || []).length;
          const dc = d.course_module_count || 0;
          const isSelected = state.selectedNodeId === `dept:${d.slug}` ? "selected" : "";
          const done = isDisciplineCompleted(d);
          const badges = [
            done ? `<span class="badge-emerald">✓</span>` : "",
            dc ? `<span class="badge-cyan">📘 ${dc}</span>` : "",
            mc ? `<span class="badge-gold">🔬 ${mc}</span>` : "",
          ]
            .filter(Boolean)
            .join(" ");
          html += `
            <div class="dept-card ${mc ? "has-monograph" : ""} ${isSelected}" data-select-node="dept:${escapeHtml(d.slug)}">
              <div class="dept-card-name">${escapeHtml(d.name)}</div>
              <div class="dept-card-foot">
                <span>${d.is_full_tier ? "✦ 7/7 Tam" : `${d.tier_count} Kademe`}</span>
                <span>${badges || `<span style="color:var(--text-muted)">00–06</span>`}</span>
              </div>
            </div>`;
        });
        html += `</div>`;
      }
      html += `</div>`;
    });
    html += `</div>`;
    panel.innerHTML = html;
  }

  // ------------------------------------------------------------------
  // TAB 4: COURSE MODULES (156 Modules + Reader + Progress)
  // ------------------------------------------------------------------
  function renderModulesView() {
    const panel = document.getElementById("panel-modules");
    const en = state.lang === "en";
    const allModules = DATA.course_modules || [];
    const filtered = allModules.filter(matchesCourseModule);
    const tierButtons = [
      { code: "all", label: en ? "All Tiers" : "Tümü" },
      { code: "00", label: en ? "00 Prep" : "00 Hazırlık" },
      { code: "01", label: en ? "01 Foundation" : "01 Temel" },
      { code: "02", label: en ? "02 Core" : "02 Alan" },
      { code: "03", label: en ? "03 Advanced" : "03 İleri" },
      { code: "05", label: en ? "05 Graduate" : "05 Lisansüstü" },
      { code: "06", label: en ? "06 Standards" : "06 Sertifikasyon" },
    ];

    let html = `
      <div class="matrix-toolbar">
        <div>
          <h2 style="margin:0; font-family:var(--font-serif); font-size:1.25rem;">📘 ${en ? "Structured Course Modules" : "Kademe Ders ve Uygulama Modülleri"}</h2>
          <div style="font-size:0.8rem; color:var(--text-secondary)">
            ${DATA.stats.full_tier_disciplines || 0} ${en ? "flagship portals" : "amiral disiplinde"} · ${filtered.length} / ${allModules.length} ${en ? "modules" : "ders modülü"}
          </div>
        </div>
        <button class="icon-btn ${state.onlyCompleted ? "active" : ""}" id="btn-only-completed" type="button">✓ ${en ? "Completed Only" : "Yalnızca Tamamlananlar"}</button>
      </div>
      <div class="tier-filter-bar" aria-label="Kademe Filtresi">
        ${tierButtons
          .map(
            (tb) => `<button class="faculty-pill ${state.selectedTier === tb.code ? "active" : ""}" data-tier-filter="${escapeHtml(tb.code)}" type="button">${escapeHtml(tb.label)}</button>`
          )
          .join("")}
      </div>`;

    if (!filtered.length) {
      html += `<div class="empty-state">${en ? "No course modules match your filter." : "Seçili kriterlere uygun ders modülü bulunamadı."}</div>`;
      panel.innerHTML = html;
      return;
    }

    html += `<div class="monograph-grid">`;
    filtered.forEach((cm) => {
      const cont = containerByKey[cm.container];
      const color = cont ? cont.color : "#12d6df";
      const ghHref = `${DATA.repo_url}/blob/main/${cm.path}`;
      const isDone = Boolean(state.doneMap[cm.path]);
      const mins = cm.read_minutes || 8;

      html += `
        <article class="module-card ${isDone ? "is-done" : ""}">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
              <span class="badge-cyan">${escapeHtml(cm.id)} • Kademe ${escapeHtml(cm.tier)} • ~${mins} dk</span>
              <span style="font-size:0.74rem; color:${escapeHtml(color)}; font-weight:600;">${escapeHtml(cm.discipline_name)}</span>
            </div>
            <h3 class="monograph-title">${escapeHtml(cm.title)}</h3>
            <div style="font-size:0.75rem; color:var(--text-muted); margin-top:4px;">${escapeHtml(cm.tier_label)} · ${escapeHtml(cm.container_title)}</div>
          </div>
          <div class="action-row">
            <button class="btn-link gold" type="button" data-read-path="${escapeHtml(cm.path)}" data-read-title="${escapeHtml(cm.title)}" data-read-dept="${escapeHtml(cm.discipline_slug)}">📖 ${en ? "Read Here" : "Sitede Oku"}</button>
            <button class="btn-link ${isDone ? "done" : ""}" type="button" data-toggle-done="${escapeHtml(cm.path)}">${isDone ? (en ? "✓ Done" : "✓ Tamamlandı") : (en ? "☐ Complete" : "☐ Tamamla")}</button>
            <a class="btn-link" href="${escapeHtml(ghHref)}" target="_blank" rel="noopener">🔗 GitHub</a>
            <button class="btn-link" type="button" data-select-node="dept:${escapeHtml(cm.discipline_slug)}">🧭</button>
          </div>
        </article>`;
    });
    html += `</div>`;
    panel.innerHTML = html;
  }

  // ------------------------------------------------------------------
  // TAB 5: RESEARCH MONOGRAPHS
  // ------------------------------------------------------------------
  function renderMonographsView() {
    const panel = document.getElementById("panel-monographs");
    const en = state.lang === "en";
    const filtered = DATA.monographs.filter(matchesMonograph);

    let html = `
      <div class="matrix-toolbar">
        <div>
          <h2 style="margin:0; font-family:var(--font-serif); font-size:1.25rem;">🔬 ${en ? "Frontier Research Monographs" : "İleri Araştırma Monografları"}</h2>
          <div style="font-size:0.8rem; color:var(--text-secondary)">${filtered.length} / ${DATA.stats.monographs} ${en ? "master monographs" : "derin bilimsel monograf"}</div>
        </div>
        <button class="icon-btn ${state.onlyCompleted ? "active" : ""}" id="btn-only-completed" type="button">✓ ${en ? "Completed Only" : "Yalnızca Tamamlananlar"}</button>
      </div>`;

    if (!filtered.length) {
      html += `<div class="empty-state">${en ? "No monographs match your filter." : "Seçili kriterlere uygun araştırma monografı bulunamadı."}</div>`;
      panel.innerHTML = html;
      return;
    }

    html += `<div class="monograph-grid">`;
    filtered.forEach((m) => {
      const cont = containerByKey[m.container];
      const color = cont ? cont.color : "#d4af37";
      const ghHref = `${DATA.repo_url}/blob/main/${m.path}`;
      const isDone = Boolean(state.doneMap[m.path]);
      const mins = m.read_minutes || 14;
      const tags = (m.focus_tags || []).map((t) => `<span class="tag-chip">${escapeHtml(t)}</span>`).join("");

      html += `
        <article class="monograph-card ${isDone ? "is-done" : ""}">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
              <span class="badge-gold">${escapeHtml(m.id)} • Kademe ${escapeHtml(m.tier)} • ~${mins} dk</span>
              <span style="font-size:0.74rem; color:${escapeHtml(color)}; font-weight:600;">${escapeHtml(m.discipline_name)}</span>
            </div>
            <h3 class="monograph-title">${escapeHtml(m.title)}</h3>
            <div style="font-size:0.75rem; color:var(--text-muted); margin-top:4px;">${escapeHtml(m.container_title)}</div>
          </div>
          <div class="tag-row">${tags}</div>
          <div class="action-row">
            <button class="btn-link gold" type="button" data-read-path="${escapeHtml(m.path)}" data-read-title="${escapeHtml(m.title)}" data-read-dept="${escapeHtml(m.discipline_slug)}">📖 ${en ? "Read Here" : "Sitede Oku"}</button>
            <button class="btn-link ${isDone ? "done" : ""}" type="button" data-toggle-done="${escapeHtml(m.path)}">${isDone ? (en ? "✓ Done" : "✓ Tamamlandı") : (en ? "☐ Complete" : "☐ Tamamla")}</button>
            <a class="btn-link" href="${escapeHtml(ghHref)}" target="_blank" rel="noopener">🔗 GitHub</a>
            <button class="btn-link" type="button" data-select-node="dept:${escapeHtml(m.discipline_slug)}">🧭</button>
          </div>
        </article>`;
    });
    html += `</div>`;
    panel.innerHTML = html;
  }

  // ------------------------------------------------------------------
  // TAB 6: POLYMATHIC TRACKS (with roadmap.sh progress tracking)
  // ------------------------------------------------------------------
  function renderTracksView() {
    const panel = document.getElementById("panel-tracks");
    const en = state.lang === "en";
    let html = `
      <div class="matrix-toolbar">
        <div>
          <h2 style="margin:0; font-family:var(--font-serif); font-size:1.25rem;">🛤️ ${en ? "Interdisciplinary Polymath Tracks" : "Disiplinlerarası Polimatik Rotalar"}</h2>
          <div style="font-size:0.8rem; color:var(--text-secondary)">${en ? "6 strategic cross-faculty learning tracks with live completion telemetry." : "Birbirini besleyen fakülteler arasında 6 stratejik öğrenme rotası ve canlı tamamlanma takibi."}</div>
        </div>
      </div>
      <div class="tracks-grid">`;

    DATA.tracks.forEach((tr) => {
      const monoCount = tr.slugs.reduce((acc, s) => acc + ((disciplineBySlug[s] || {}).research_papers || []).length, 0);
      const doneSteps = tr.slugs.filter((s) => {
        const d = disciplineBySlug[s];
        return d && isDisciplineCompleted(d);
      }).length;
      const pct = tr.slugs.length ? Math.round((doneSteps / tr.slugs.length) * 100) : 0;

      const chainHtml = tr.slugs
        .map((s, idx) => {
          const d = disciplineBySlug[s];
          const label = d ? d.name : s;
          const hasMono = d && (d.research_papers || []).length > 0;
          const done = d && isDisciplineCompleted(d);
          const arrow = idx < tr.slugs.length - 1 ? `<span class="chain-arrow">→</span>` : "";
          return `<button class="chain-node-btn ${done ? "is-done" : ""}" type="button" data-jump-track="${escapeHtml(tr.id)}" data-jump-slug="${escapeHtml(s)}">
            <span class="chain-step">0${idx + 1}</span>
            <span>${escapeHtml(label)}</span>
            ${done ? `<span style="color:var(--emerald)">✓</span>` : (hasMono ? `<span style="color:var(--gold)">✦</span>` : "")}
          </button>${arrow}`;
        })
        .join("");

      html += `
        <article class="track-card" style="border-top: 3px solid ${escapeHtml(tr.accent)}">
          <div class="track-card-head">
            <div>
              <span class="badge-cyan">Rota 0${tr.order} • ${tr.slugs.length} Disiplin</span>
              ${monoCount ? `<span class="badge-gold" style="margin-left:6px;">🔬 ${monoCount} Monograf</span>` : ""}
              <span class="badge-emerald" style="margin-left:6px;">${doneSteps}/${tr.slugs.length} (${pct}%)</span>
              <h3 class="track-card-title">${escapeHtml(tr.title)}</h3>
            </div>
            <button class="btn-link gold" type="button" data-show-track="${escapeHtml(tr.id)}">🌌 ${en ? "Show Graph" : "Grafikte Göster"}</button>
          </div>
          <div class="progress-bar-bg"><div class="progress-bar-fill" style="width:${pct}%"></div></div>
          <p style="margin:0; font-size:0.83rem; color:var(--text-secondary);">${escapeHtml(tr.subtitle)}</p>
          <div class="track-chain">${chainHtml}</div>
        </article>`;
    });

    html += `</div>`;
    panel.innerHTML = html;
  }

  // ------------------------------------------------------------------
  // RIGHT INSPECTOR DRAWER
  // ------------------------------------------------------------------
  function renderInspector() {
    const nodeId = state.selectedNodeId || "core";
    const en = state.lang === "en";

    if (nodeId.startsWith("dept:")) {
      const slug = nodeId.slice(5);
      const d = disciplineBySlug[slug];
      if (d) {
        const cont = containerByKey[d.container];
        const color = cont ? cont.color : "#12d6df";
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
              <span class="inspector-slug">${escapeHtml(d.path)}</span>
              ${d.is_full_tier ? `<span class="badge-cyan">✦ 7/7 Tam Müfredat</span>` : ""}
            </div>
          </div>

          <div class="action-row">
            <button class="btn-link gold" type="button" data-read-path="${escapeHtml(d.path + "/README.md")}" data-read-title="${escapeHtml(d.name)}" data-read-dept="${escapeHtml(d.slug)}">📖 ${en ? "Read Portal" : "Sitede Oku"}</button>
            <a class="btn-link" href="${escapeHtml(ghTree)}" target="_blank" rel="noopener">🌐 GitHub</a>
            <button class="btn-link" type="button" data-focus-graph="${escapeHtml(nodeId)}">🌌 ${en ? "Focus" : "Odaklan"}</button>
          </div>`;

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
            </div>`;
        }

        if ((d.research_papers || []).length) {
          html += `
            <div class="section-card" style="border-color: var(--border-gold);">
              <h4>🔬 Araştırma Monografları <span>${d.research_papers.length}</span></h4>
              <div style="display:flex; flex-direction:column; gap:9px;">
                ${d.research_papers
                  .map((rp) => {
                    const isDone = Boolean(state.doneMap[rp.path]);
                    return `<div style="padding:8px; border-radius:6px; background:var(--bg-obsidian); border:1px solid var(--border-gold);">
                      <div style="font-weight:600; font-size:0.84rem; color:var(--gold-bright);">${escapeHtml(rp.title)}</div>
                      <div class="tag-row" style="margin:6px 0;">
                        ${(rp.focus_tags || []).map((t) => `<span class="tag-chip">${escapeHtml(t)}</span>`).join("")}
                      </div>
                      <div class="action-row">
                        <button class="btn-link gold" type="button" data-read-path="${escapeHtml(rp.path)}" data-read-title="${escapeHtml(rp.title)}" data-read-dept="${escapeHtml(d.slug)}">📖 Sitede Oku</button>
                        <button class="btn-link ${isDone ? "done" : ""}" type="button" data-toggle-done="${escapeHtml(rp.path)}">${isDone ? "✓" : "☐"}</button>
                        <a class="btn-link" href="${escapeHtml(DATA.repo_url)}/blob/main/${escapeHtml(rp.path)}" target="_blank" rel="noopener">🔗 GH</a>
                      </div>
                    </div>`;
                  })
                  .join("")}
              </div>
            </div>`;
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
                            const cls = isMono ? "tier-file-btn" : "tier-file-btn module-link";
                            const label = f.title || f.filename;
                            const isDone = Boolean(state.doneMap[f.path]);
                            return `<div class="tier-file-row">
                              <button class="${cls}" type="button" data-read-path="${escapeHtml(f.path)}" data-read-title="${escapeHtml(label)}" data-read-dept="${escapeHtml(d.slug)}">${icon} ${escapeHtml(label)}</button>
                              <button class="badge-emerald" style="cursor:pointer" type="button" data-toggle-done="${escapeHtml(f.path)}">${isDone ? "✓" : "☐"}</button>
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
                    </div>`;
                })
                .join("")}
            </div>
          </div>`;

        inspectorBody.innerHTML = html;
        return;
      }
    }

    if (nodeId.startsWith("container:")) {
      const cKey = nodeId.slice(10);
      const c = containerByKey[cKey];
      if (c) {
        const depts = disciplinesByContainer[cKey] || [];
        const ghTree = `${DATA.repo_url}/tree/main/${c.key}`;

        inspectorBody.innerHTML = `
          <div>
            <span class="badge-cyan" style="border-color:${escapeHtml(c.color)}; color:${escapeHtml(c.color)}">Fakülte Konteyneri</span>
            <h2 class="inspector-title" style="margin-top:8px;">${escapeHtml(getContainerLabel(c))}</h2>
            <span class="inspector-slug">${escapeHtml(c.key)}</span>
          </div>

          <div class="action-row">
            <button class="btn-link gold" type="button" data-read-path="${escapeHtml(c.key + "/README.md")}" data-read-title="${escapeHtml(getContainerLabel(c))}">📖 Fakülte Hub</button>
            <a class="btn-link" href="${escapeHtml(ghTree)}" target="_blank" rel="noopener">🌐 GitHub</a>
            <button class="btn-link" type="button" data-focus-graph="${escapeHtml(nodeId)}">🌌 Odaklan</button>
            <button class="btn-link" type="button" data-open-faculty="${escapeHtml(c.key)}">🔍 Matris</button>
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
          </div>`;
        return;
      }
    }

    // Default Core
    inspectorBody.innerHTML = `
      <div>
        <span class="badge-gold">Merkez Çekirdek</span>
        <h2 class="inspector-title" style="margin-top:8px;">UAOS Core v5.5</h2>
        <p style="font-size:0.83rem; color:var(--text-secondary); margin:6px 0 0;">
          ${DATA.stats.containers} tematik fakülte, ${DATA.stats.disciplines} akademik disiplin, ${DATA.stats.modules} kademe, ${DATA.stats.course_modules || 0} ders modülü ve ${DATA.stats.monographs} araştırma monografı.
        </p>
      </div>

      <div class="action-row">
        <button class="btn-link gold" type="button" data-read-path="readme.md" data-read-title="UAOS Ana Ansiklopedi (readme.md)">📖 Ana readme.md</button>
        <a class="btn-link" href="../readme.md" target="_blank" rel="noopener">📄 Ham Dosya</a>
        <a class="btn-link" href="${escapeHtml(DATA.repo_url)}" target="_blank" rel="noopener">🌐 GitHub</a>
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
      </div>`;
  }

  // ------------------------------------------------------------------
  // COMMAND PALETTE MODAL (Quartz ⌘K Pattern)
  // ------------------------------------------------------------------
  function openCmdPalette() {
    state.cmdOpen = true;
    state.cmdActiveIdx = 0;
    cmdModal.classList.remove("hidden");
    cmdInput.value = "";
    renderCmdResults();
    setTimeout(() => cmdInput.focus(), 20);
  }

  function closeCmdPalette() {
    state.cmdOpen = false;
    cmdModal.classList.add("hidden");
  }

  function buildCmdMatches(query) {
    const q = normalizeTR(query.trim());
    const terms = q ? q.split(/\s+/).filter(Boolean) : [];
    const results = [];

    const scopeOk = (kind) => state.cmdScope === "all" || state.cmdScope === kind;

    if (scopeOk("discipline")) {
      DATA.disciplines.forEach((d) => {
        if (!terms.length || terms.every((t) => d._norm.includes(t))) {
          results.push({
            kind: "discipline",
            badge: d.is_full_tier ? "✦ 7/7" : "Disiplin",
            title: d.name,
            sub: d.container_title,
            action: () => {
              closeCmdPalette();
              selectNode(`dept:${d.slug}`, state.activeTab === "graph");
            },
          });
        }
      });
    }

    if (scopeOk("module")) {
      (DATA.course_modules || []).forEach((cm) => {
        if (!terms.length || terms.every((t) => cm._norm.includes(t))) {
          results.push({
            kind: "module",
            badge: `📘 ${cm.tier}`,
            title: cm.title,
            sub: `${cm.discipline_name} · ${cm.tier_label}`,
            action: () => {
              closeCmdPalette();
              openReader(cm.path, cm.title, cm.discipline_slug);
            },
          });
        }
      });
    }

    if (scopeOk("monograph")) {
      DATA.monographs.forEach((m) => {
        if (!terms.length || terms.every((t) => m._norm.includes(t))) {
          results.push({
            kind: "monograph",
            badge: `🔬 ${m.id}`,
            title: m.title,
            sub: `${m.discipline_name} · ${(m.focus_tags || []).join(", ")}`,
            action: () => {
              closeCmdPalette();
              openReader(m.path, m.title, m.discipline_slug);
            },
          });
        }
      });
    }

    if (scopeOk("model")) {
      (DATA.mental_models || []).forEach((mm) => {
        const hay = normalizeTR(`${mm.name} ${mm.desc} ${mm.thinker}`);
        if (!terms.length || terms.every((t) => hay.includes(t))) {
          results.push({
            kind: "model",
            badge: `🧠 #${mm.id}`,
            title: mm.name,
            sub: `${mm.desc} (${mm.thinker})`,
            action: () => {
              closeCmdPalette();
              switchTab("showcase");
            },
          });
        }
      });
    }

    return results.slice(0, 36);
  }

  let currentCmdMatches = [];

  function renderCmdResults() {
    currentCmdMatches = buildCmdMatches(cmdInput.value);
    if (state.cmdActiveIdx >= currentCmdMatches.length) state.cmdActiveIdx = 0;

    if (!currentCmdMatches.length) {
      cmdResults.innerHTML = `<div class="empty-state" style="padding:22px;">Eşleşen sonuç bulunamadı.</div>`;
      return;
    }

    cmdResults.innerHTML = currentCmdMatches
      .map(
        (item, idx) => `
      <button class="cmd-item ${idx === state.cmdActiveIdx ? "active" : ""}" data-cmd-idx="${idx}" type="button">
        <div>
          <div class="cmd-item-title">${escapeHtml(item.title)}</div>
          <div class="cmd-item-sub">${escapeHtml(item.sub)}</div>
        </div>
        <span class="badge-cyan">${escapeHtml(item.badge)}</span>
      </button>`
      )
      .join("");
  }

  // ------------------------------------------------------------------
  // IN-BROWSER MARKDOWN READER MODAL (Quartz + Starlight Pattern)
  // ------------------------------------------------------------------
  function inlineFormat(raw) {
    let s = escapeHtml(raw);
    s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/\*([^*]+)\*/g, "<em>$1</em>");
    s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_m, txt, href) => {
      if (/^https?:\/\//i.test(href)) {
        return `<a href="${escapeHtml(href)}" target="_blank" rel="noopener">${txt}</a>`;
      }
      return `<span style="color:var(--cyan)">${txt}</span>`;
    });
    return s;
  }

  function renderMarkdownToHtml(md) {
    const lines = md.replace(/\r\n/g, "\n").split("\n");
    const htmlParts = [];
    const toc = [];
    let i = 0;
    let headingIdx = 0;

    while (i < lines.length) {
      const line = lines[i];
      const trimmed = line.trim();

      // Fenced code / mermaid block
      if (trimmed.startsWith("```")) {
        const lang = trimmed.slice(3).trim().toLowerCase();
        const codeLines = [];
        i++;
        while (i < lines.length && !lines[i].trim().startsWith("```")) {
          codeLines.push(lines[i]);
          i++;
        }
        i++;
        const codeBody = codeLines.join("\n");
        if (lang === "mermaid") {
          htmlParts.push(
            `<div class="mermaid-box"><div class="mermaid-badge">MERMAID MİMARİ DİYAGRAMI</div><pre><code>${escapeHtml(codeBody)}</code></pre></div>`
          );
        } else {
          htmlParts.push(`<pre><code>${escapeHtml(codeBody)}</code></pre>`);
        }
        continue;
      }

      // Display Math block $$ ... $$
      if (trimmed.startsWith("$$")) {
        if (trimmed.endsWith("$$") && trimmed.length > 4) {
          htmlParts.push(`<div class="math-block">${escapeHtml(trimmed.slice(2, -2).trim())}</div>`);
          i++;
        } else {
          const mathLines = [trimmed.slice(2)];
          i++;
          while (i < lines.length && !lines[i].trim().endsWith("$$")) {
            mathLines.push(lines[i]);
            i++;
          }
          if (i < lines.length) {
            mathLines.push(lines[i].trim().slice(0, -2));
            i++;
          }
          htmlParts.push(`<div class="math-block">${escapeHtml(mathLines.join("\n").trim())}</div>`);
        }
        continue;
      }

      // Headings
      const hm = /^(#{1,4})\s+(.+)$/.exec(trimmed);
      if (hm) {
        const lvl = hm[1].length;
        const text = hm[2];
        const hid = `uaos-sec-${++headingIdx}`;
        if (lvl === 2 || lvl === 3) {
          toc.push({ id: hid, lvl, text: text.replace(/[*_`]/g, "") });
        }
        htmlParts.push(`<h${lvl} id="${hid}">${inlineFormat(text)}</h${lvl}>`);
        i++;
        continue;
      }

      // Horizontal rule
      if (/^[-*_]{3,}$/.test(trimmed)) {
        htmlParts.push("<hr />");
        i++;
        continue;
      }

      // Callout / Blockquote
      if (trimmed.startsWith(">")) {
        const qLines = [];
        while (i < lines.length && lines[i].trim().startsWith(">")) {
          qLines.push(lines[i].trim().replace(/^>\s?/, ""));
          i++;
        }
        const first = qLines[0] || "";
        const cm = /^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]/i.exec(first);
        if (cm) {
          const kind = cm[1].toLowerCase();
          const rest = qLines.slice(1).map(inlineFormat).join("<br/>");
          htmlParts.push(
            `<div class="reader-callout ${kind}"><div class="reader-callout-title">${escapeHtml(cm[1].toUpperCase())}</div><div>${rest}</div></div>`
          );
        } else {
          htmlParts.push(`<blockquote>${qLines.map(inlineFormat).join("<br/>")}</blockquote>`);
        }
        continue;
      }

      // Markdown Table
      if (trimmed.startsWith("|") && i + 1 < lines.length && /^\|\s*[-:]+/.test(lines[i + 1].trim())) {
        const parseRow = (r) =>
          r
            .trim()
            .replace(/^\|/, "")
            .replace(/\|$/, "")
            .split("|")
            .map((cell) => cell.trim());
        const headers = parseRow(trimmed);
        i += 2;
        const rows = [];
        while (i < lines.length && lines[i].trim().startsWith("|")) {
          rows.push(parseRow(lines[i]));
          i++;
        }
        htmlParts.push(
          `<table><thead><tr>${headers.map((h) => `<th>${inlineFormat(h)}</th>`).join("")}</tr></thead><tbody>${rows
            .map((r) => `<tr>${r.map((c) => `<td>${inlineFormat(c)}</td>`).join("")}</tr>`)
            .join("")}</tbody></table>`
        );
        continue;
      }

      // Unordered / Ordered List
      if (/^([-*+]|\d+\.)\s+/.test(trimmed)) {
        const isOrd = /^\d+\./.test(trimmed);
        const tag = isOrd ? "ol" : "ul";
        const items = [];
        while (i < lines.length && /^([-*+]|\d+\.)\s+/.test(lines[i].trim())) {
          let itemTxt = lines[i].trim().replace(/^([-*+]|\d+\.)\s+/, "");
          itemTxt = itemTxt.replace(/^\[x\]\s+/i, "☑ ").replace(/^\[ \]\s+/, "☐ ");
          items.push(`<li>${inlineFormat(itemTxt)}</li>`);
          i++;
        }
        htmlParts.push(`<${tag}>${items.join("")}</${tag}>`);
        continue;
      }

      if (!trimmed) {
        i++;
        continue;
      }

      // Paragraph
      const pLines = [];
      while (
        i < lines.length &&
        lines[i].trim() &&
        !/^(#{1,4}\s|```|\$\$|>|\||[-*+]\s|\d+\.\s|[-*_]{3,}$)/.test(lines[i].trim())
      ) {
        pLines.push(lines[i].trim());
        i++;
      }
      htmlParts.push(`<p>${inlineFormat(pLines.join(" "))}</p>`);
    }

    return { html: htmlParts.join("\n"), toc };
  }

  function updateReaderDoneButton() {
    const isDone = state.readerPath && Boolean(state.doneMap[state.readerPath]);
    readerToggleDone.classList.toggle("done", Boolean(isDone));
    readerToggleDone.textContent = isDone ? "✓ Tamamlandı" : "☐ Tamamlandı İşaretle";
  }

  async function openReader(relPath, title, deptSlug) {
    state.readerPath = relPath;
    readerModal.classList.remove("hidden");
    readerProgressBar.style.width = "0%";
    readerBadge.textContent = relPath.includes("arastirma_") ? "🔬 MONOGRAF" : "📘 MODÜL";
    readerTitle.textContent = title || relPath;
    readerSubtitle.textContent = relPath;
    readerGithubLink.href = `${DATA.repo_url}/blob/main/${relPath}`;
    readerInspectDept.style.display = deptSlug ? "inline-flex" : "none";
    readerInspectDept.dataset.deptSlug = deptSlug || "";
    updateReaderDoneButton();

    readerToc.innerHTML = `<div class="reader-toc-title">İçindekiler</div>`;
    readerContent.innerHTML = `<div class="empty-state">İçerik yükleniyor…</div>`;
    readerContent.scrollTop = 0;

    let rawMd = null;
    const localUrl = `../${relPath}`;
    const rawGhUrl = `https://raw.githubusercontent.com/bahattinyunus/university-courses/main/${relPath}`;

    try {
      const resp = await fetch(localUrl);
      if (resp.ok) rawMd = await resp.text();
    } catch (_e) {
      /* fallback to GitHub raw */
    }

    if (rawMd === null) {
      try {
        const resp2 = await fetch(rawGhUrl);
        if (resp2.ok) rawMd = await resp2.text();
      } catch (_e2) {
        /* offline file:// fallback */
      }
    }

    if (rawMd === null) {
      readerContent.innerHTML = `
        <div class="reader-callout important">
          <div class="reader-callout-title">ÇEVRİMDIŞI ÖNİZLEME NOTU</div>
          <div>Tarayıcı güvenlik kısıtı (<code>file://</code>) nedeniyle harici Markdown dosyası doğrudan okunamadı. Yerel sunucu (<code>python -m http.server</code>) üzerinden açtığınızda tüm modüller doğrudan bu pencerede görüntülenir, ya da sağ üstten <strong>GitHub</strong> bağlantısını kullanabilirsiniz.</div>
        </div>
        <p><a class="btn-link gold" href="${escapeHtml(localUrl)}" target="_blank" rel="noopener">📄 Yerel Dosyayı Yeni Sekmede Aç</a></p>`;
      return;
    }

    const parsed = renderMarkdownToHtml(rawMd);
    readerContent.innerHTML = parsed.html;

    if (window.UAOSReaderPro && typeof window.UAOSReaderPro.enhance === "function") {
      readerToc.innerHTML = `<div id="reader-toc-mount"></div>`;
      window.UAOSReaderPro.enhance(readerContent, {
        state,
        escapeHtml,
        toast,
        containerEl: readerContent,
      });
    } else {
      readerToc.innerHTML =
        `<div class="reader-toc-title">İçindekiler</div>` +
        (parsed.toc.length
          ? parsed.toc
              .map(
                (item) => `<a class="reader-toc-link lvl-${item.lvl}" href="#${escapeHtml(item.id)}" data-toc-target="${escapeHtml(item.id)}">${escapeHtml(item.text)}</a>`
              )
              .join("")
          : `<span style="font-size:0.75rem; color:var(--text-muted)">Alt başlık yok</span>`);
    }
  }

  function closeReader() {
    readerModal.classList.add("hidden");
    state.readerPath = null;
  }

  // ------------------------------------------------------------------
  // NAVIGATION & DISPATCH
  // ------------------------------------------------------------------
  function renderStudioView() {
    const panel = document.getElementById("panel-studio");
    if (!panel) return;
    if (window.UAOSStudyStudio && typeof window.UAOSStudyStudio.render === "function") {
      const completedIds = new Set(Object.keys(state.doneMap).filter((k) => state.doneMap[k]));
      window.UAOSStudyStudio.render(panel, {
        DATA,
        state: { ...state, completedIds },
        escapeHtml,
        toast,
        switchTab,
        openReader,
      });
    }
  }

  function renderCurrentTab() {
    if (state.activeTab === "showcase") renderShowcaseView();
    else if (state.activeTab === "graph") drawGraph();
    else if (state.activeTab === "matrix") renderMatrixView();
    else if (state.activeTab === "modules") renderModulesView();
    else if (state.activeTab === "monographs") renderMonographsView();
    else if (state.activeTab === "tracks") renderTracksView();
    else if (state.activeTab === "studio") renderStudioView();
  }

  function switchTab(tabName) {
    if (tabName !== "showcase" && window.UAOSHeroCanvas && typeof window.UAOSHeroCanvas.destroy === "function") {
      window.UAOSHeroCanvas.destroy();
    }
    state.activeTab = tabName;
    document.querySelectorAll(".tab-btn").forEach((btn) => {
      const active = btn.dataset.tab === tabName;
      btn.classList.toggle("active", active);
      btn.setAttribute("aria-selected", active ? "true" : "false");
    });
    document.querySelectorAll(".view-panel").forEach((panel) => {
      panel.classList.toggle("active", panel.id === `panel-${tabName}`);
    });
    const showFilterStrip = tabName === "graph" || tabName === "matrix" || tabName === "modules" || tabName === "monographs";
    controlsStrip.classList.toggle("hidden", !showFilterStrip);

    if (tabName === "graph") {
      resizeCanvas();
    } else {
      renderCurrentTab();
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
    renderCurrentTab();
  }

  // ------------------------------------------------------------------
  // EVENT LISTENERS
  // ------------------------------------------------------------------
  document.getElementById("brand-home").addEventListener("click", () => switchTab("showcase"));
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  document.getElementById("btn-open-cmd").addEventListener("click", openCmdPalette);
  document.getElementById("cmd-close").addEventListener("click", closeCmdPalette);
  cmdModal.addEventListener("click", (ev) => {
    if (ev.target === cmdModal) closeCmdPalette();
  });
  cmdInput.addEventListener("input", () => {
    state.cmdActiveIdx = 0;
    renderCmdResults();
  });
  document.getElementById("cmd-scope-bar").addEventListener("click", (ev) => {
    const btn = ev.target.closest("[data-cmd-scope]");
    if (!btn) return;
    state.cmdScope = btn.dataset.cmdScope;
    document.querySelectorAll("[data-cmd-scope]").forEach((b) => b.classList.toggle("active", b === btn));
    state.cmdActiveIdx = 0;
    renderCmdResults();
  });
  cmdResults.addEventListener("click", (ev) => {
    const item = ev.target.closest("[data-cmd-idx]");
    if (!item) return;
    const hit = currentCmdMatches[Number(item.dataset.cmdIdx)];
    if (hit && hit.action) hit.action();
  });

  document.getElementById("reader-close").addEventListener("click", closeReader);
  readerModal.addEventListener("click", (ev) => {
    if (ev.target === readerModal) closeReader();
  });
  readerToggleDone.addEventListener("click", () => {
    if (state.readerPath) toggleDone(state.readerPath);
  });
  readerInspectDept.addEventListener("click", () => {
    const slug = readerInspectDept.dataset.deptSlug;
    if (slug) {
      closeReader();
      selectNode(`dept:${slug}`, state.activeTab === "graph");
    }
  });
  readerContent.addEventListener("scroll", () => {
    const maxScroll = readerContent.scrollHeight - readerContent.clientHeight;
    const pct = maxScroll > 0 ? Math.min(100, Math.round((readerContent.scrollTop / maxScroll) * 100)) : 100;
    readerProgressBar.style.width = `${pct}%`;
  });
  readerToc.addEventListener("click", (ev) => {
    const link = ev.target.closest("[data-toc-target]");
    if (!link) return;
    ev.preventDefault();
    const target = document.getElementById(link.dataset.tocTarget);
    if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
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
  document.getElementById("btn-reset-filters").addEventListener("click", () => {
    state.searchQuery = "";
    searchInput.value = "";
    state.selectedFaculty = "all";
    state.selectedTier = "all";
    state.onlyFullTier = false;
    state.onlyMonographs = false;
    state.onlyCompleted = false;
    applyFilters();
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
  themeToggle.addEventListener("click", () => applyTheme(state.theme === "dark" ? "light" : "dark"));
  langToggle.addEventListener("click", () => applyLang(state.lang === "tr" ? "en" : "tr"));
  document.getElementById("progress-pill").addEventListener("click", () => switchTab("tracks"));

  // Canvas pointer & zoom events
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
        tipHtml = `<strong>UAOS Core v5.5</strong><br><span style="color:var(--text-secondary)">${DATA.stats.containers} Fakülte • ${DATA.stats.disciplines} Disiplin • ${DATA.stats.course_modules || 0} Ders</span>`;
      } else if (hit.type === "container") {
        tipHtml = `<strong>${escapeHtml(hit.container.title)}</strong><br><span style="color:var(--text-secondary)">${hit.container.dept_count} Disiplin • ${hit.container.monograph_count} Monograf • ${hit.container.course_module_count || 0} Ders</span>`;
      } else {
        const d = hit.discipline;
        const mc = (d.research_papers || []).length;
        const dc = d.course_module_count || 0;
        tipHtml = `<strong>${escapeHtml(d.name)}</strong><br><span style="color:var(--text-secondary)">${escapeHtml(d.container_title)}</span><br><span style="color:${mc ? "#d4af37" : "#12d6df"}">${d.tier_count} Kademe${dc ? ` • 📘 ${dc}` : ""}${mc ? ` • 🔬 ${mc}` : ""}</span>`;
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
      if (hit) selectNode(hit.id, false);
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

  // Global Click Delegation
  document.addEventListener("click", (ev) => {
    if (ev.target.closest("#hero-open-cmd")) {
      openCmdPalette();
      return;
    }
    const goTabBtn = ev.target.closest("[data-go-tab]");
    if (goTabBtn) {
      switchTab(goTabBtn.dataset.goTab);
      return;
    }
    const openFacBtn = ev.target.closest("[data-open-faculty]");
    if (openFacBtn) {
      state.selectedFaculty = openFacBtn.dataset.openFaculty;
      renderFacultyPills();
      updateMatchBadge();
      switchTab("matrix");
      selectNode(`container:${state.selectedFaculty}`, false);
      return;
    }
    const readBtn = ev.target.closest("[data-read-path]");
    if (readBtn) {
      openReader(readBtn.dataset.readPath, readBtn.dataset.readTitle, readBtn.dataset.readDept);
      return;
    }
    const toggleDoneBtn = ev.target.closest("[data-toggle-done]");
    if (toggleDoneBtn) {
      toggleDone(toggleDoneBtn.dataset.toggleDone);
      return;
    }
    if (ev.target.closest("#btn-next-quote")) {
      state.quoteIdx += 1;
      renderShowcaseView();
      return;
    }
    if (ev.target.closest("#btn-scroll-top")) {
      document.getElementById("panel-showcase").scrollTo({ top: 0, behavior: "smooth" });
      return;
    }
    if (ev.target.closest("#btn-export-progress")) {
      const blob = new Blob([JSON.stringify({ version: "5.5", done: state.doneMap }, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "uaos-progress.json";
      a.click();
      URL.revokeObjectURL(a.href);
      toast(state.lang === "en" ? "Progress exported as JSON." : "İlerleme JSON olarak indirildi.", "success");
      return;
    }
    if (ev.target.closest("#btn-import-progress")) {
      const fileInput = document.getElementById("input-import-progress");
      if (fileInput) fileInput.click();
      return;
    }
    if (ev.target.closest("#btn-reset-progress")) {
      state.doneMap = Object.create(null);
      saveProgress(state.doneMap);
      updateProgressUI();
      renderCurrentTab();
      return;
    }
    const accBtn = ev.target.closest("[data-acc-toggle]");
    if (accBtn) {
      const key = accBtn.dataset.accToggle;
      state.openAccordions[key] = !state.openAccordions[key];
      renderMatrixView();
      return;
    }
    if (ev.target.closest("#btn-only-full-tier")) {
      state.onlyFullTier = !state.onlyFullTier;
      renderCurrentTab();
      return;
    }
    if (ev.target.closest("#btn-only-mono")) {
      state.onlyMonographs = !state.onlyMonographs;
      renderCurrentTab();
      return;
    }
    if (ev.target.closest("#btn-only-completed")) {
      state.onlyCompleted = !state.onlyCompleted;
      renderCurrentTab();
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
    const showTrackBtn = ev.target.closest("[data-show-track]");
    if (showTrackBtn) {
      switchTab("graph");
      toggleTrackOverlay(showTrackBtn.dataset.showTrack, true);
      fitGraphToViewport();
      return;
    }
    const jumpTrackBtn = ev.target.closest("[data-jump-track]");
    if (jumpTrackBtn) {
      switchTab("graph");
      toggleTrackOverlay(jumpTrackBtn.dataset.jumpTrack, true);
      selectNode(`dept:${jumpTrackBtn.dataset.jumpSlug}`, true);
    }
  });

  // Keyboard shortcuts
  document.addEventListener("keydown", (ev) => {
    if ((ev.metaKey || ev.ctrlKey) && ev.key.toLowerCase() === "k") {
      ev.preventDefault();
      if (state.cmdOpen) closeCmdPalette();
      else openCmdPalette();
      return;
    }
    if (state.cmdOpen) {
      if (ev.key === "Escape") {
        closeCmdPalette();
      } else if (ev.key === "ArrowDown") {
        ev.preventDefault();
        state.cmdActiveIdx = Math.min(currentCmdMatches.length - 1, state.cmdActiveIdx + 1);
        renderCmdResults();
      } else if (ev.key === "ArrowUp") {
        ev.preventDefault();
        state.cmdActiveIdx = Math.max(0, state.cmdActiveIdx - 1);
        renderCmdResults();
      } else if (ev.key === "Enter" && currentCmdMatches[state.cmdActiveIdx]) {
        ev.preventDefault();
        currentCmdMatches[state.cmdActiveIdx].action();
      }
      return;
    }
    if (!readerModal.classList.contains("hidden")) {
      if (ev.key === "Escape") closeReader();
      return;
    }
    if (ev.key === "/" && document.activeElement !== searchInput) {
      ev.preventDefault();
      if (state.activeTab === "showcase") openCmdPalette();
      else searchInput.focus();
    } else if (ev.key === "Escape") {
      if (document.activeElement === searchInput && searchInput.value) {
        searchInput.value = "";
        state.searchQuery = "";
        applyFilters();
      } else if (state.drawerOpen) {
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

  // Import JSON progress handler
  document.addEventListener("change", (ev) => {
    const fileInput = ev.target && ev.target.id === "input-import-progress" ? ev.target : null;
    if (!fileInput || !fileInput.files || !fileInput.files[0]) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(String(reader.result || "{}"));
        const doneObj = parsed && typeof parsed.done === "object" && parsed.done ? parsed.done : {};
        let merged = 0;
        Object.keys(doneObj).forEach((k) => {
          if (doneObj[k] === true && typeof k === "string" && k.length < 300) {
            state.doneMap[k] = true;
            merged += 1;
          }
        });
        saveProgress(state.doneMap);
        updateProgressUI();
        renderCurrentTab();
        toast(
          state.lang === "en"
            ? `Imported ${merged} completed items.`
            : `${merged} tamamlanan öğe içe aktarıldı.`,
          "success"
        );
      } catch (_err) {
        toast(
          state.lang === "en" ? "Invalid JSON progress file." : "Geçersiz JSON ilerleme dosyası.",
          "warn"
        );
      }
      fileInput.value = "";
    };
    reader.readAsText(fileInput.files[0]);
  });

  // Boot
  applyTheme(state.theme);
  applyLang(state.lang);
  renderGraphTrackBar();
  setDrawerOpen(false);
  switchTab("showcase");

  if (window.UAOSUX && typeof window.UAOSUX.init === "function") {
    window.UAOSUX.init({
      state,
      switchTab,
      toggleTheme: () => applyTheme(state.theme === "dark" ? "light" : "dark"),
      toggleLang: () => applyLang(state.lang === "tr" ? "en" : "tr"),
      openCmdModal: openCmdPalette,
      closeModals: () => {
        if (state.cmdOpen) closeCmdPalette();
        if (!readerModal.classList.contains("hidden")) closeReader();
        if (state.drawerOpen) setDrawerOpen(false);
      },
    });
  }
})();
