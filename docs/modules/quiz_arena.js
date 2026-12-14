/* ==========================================================================
   UAOS v5.5 — Active Recall Quiz Arena & Spaced Flashcard Deck
   Zero-dependency ES6+ IIFE module exporting window.UAOSQuizArena
   ========================================================================== */
(function () {
  "use strict";

  const STORAGE_KEY = "uaos_quiz_v1";
  const STYLE_ELEMENT_ID = "uaos-quiz-arena-styles";
  const QUIZ_LENGTH = 8;

  const boundContainers = new WeakSet();
  let activeContainer = null;
  let activeCtx = null;

  const ui = {
    mode: "flashcards", // "flashcards" | "quiz"
    deckFilter: "all", // "all" | "mental_models" | "course_modules" | "disciplines"
    deckOrder: [],
    deckIndex: 0,
    isFlipped: false,
    quiz: null, // { questions: [], index: 0, selectedIdx: null, score: 0, streak: 0, maxStreak: 0, history: [], completed: false }
  };

  // ------------------------------------------------------------------
  // UTILITIES & PERSISTENCE
  // ------------------------------------------------------------------
  function defaultEscapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function getEscaper(ctx) {
    return ctx && typeof ctx.escapeHtml === "function" ? ctx.escapeHtml : defaultEscapeHtml;
  }

  function notify(ctx, msg) {
    if (ctx && typeof ctx.toast === "function") {
      ctx.toast(msg);
    }
  }

  function loadStore() {
    const fallback = {
      version: 1,
      masteredIds: [],
      sm2: {},
      bestScore: 0,
      totalAnswered: 0,
      quizzesCompleted: 0,
    };
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return fallback;
      const parsed = JSON.parse(raw);
      if (!parsed || typeof parsed !== "object") return fallback;
      return {
        version: 1,
        masteredIds: Array.isArray(parsed.masteredIds) ? parsed.masteredIds.map(String) : [],
        sm2: parsed.sm2 && typeof parsed.sm2 === "object" ? parsed.sm2 : {},
        bestScore: Number.isFinite(Number(parsed.bestScore)) ? Number(parsed.bestScore) : 0,
        totalAnswered: Number.isFinite(Number(parsed.totalAnswered)) ? Number(parsed.totalAnswered) : 0,
        quizzesCompleted: Number.isFinite(Number(parsed.quizzesCompleted)) ? Number(parsed.quizzesCompleted) : 0,
      };
    } catch (_e) {
      return fallback;
    }
  }

  function saveStore(store) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(store));
    } catch (_e) {
      /* ignore quota or privacy-mode storage errors */
    }
  }

  function shuffleArray(list) {
    const arr = list.slice();
    for (let i = arr.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      const tmp = arr[i];
      arr[i] = arr[j];
      arr[j] = tmp;
    }
    return arr;
  }

  function buildContainerMap(DATA) {
    const map = Object.create(null);
    const containers = Array.isArray(DATA && DATA.containers) ? DATA.containers : [];
    containers.forEach((c) => {
      if (c && c.key) map[c.key] = c;
    });
    return map;
  }

  function getContainerTitle(containerMap, key, fallbackTitle, en) {
    const c = key ? containerMap[key] : null;
    if (c) {
      return en ? c.en_title || c.title || fallbackTitle || key : c.title || c.en_title || fallbackTitle || key;
    }
    return fallbackTitle || key || (en ? "General Faculty" : "Genel Fakülte");
  }

  // ------------------------------------------------------------------
  // SCOPED STYLES (Theme-Aware: Dark Obsidian & Light Parchment)
  // ------------------------------------------------------------------
  function ensureStyles() {
    if (typeof document === "undefined" || !document.head) return;
    if (document.getElementById(STYLE_ELEMENT_ID)) return;

    const style = document.createElement("style");
    style.id = STYLE_ELEMENT_ID;
    style.textContent = `
      .qa-wrap {
        max-width: 1120px;
        margin: 0 auto;
        display: flex;
        flex-direction: column;
        gap: 18px;
      }
      .qa-header {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 14px;
        padding: 18px 20px;
        background: var(--bg-obsidian);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-lg);
      }
      .qa-title {
        margin: 0;
        font-family: var(--font-serif);
        font-size: 1.35rem;
        color: var(--text-primary);
      }
      .qa-subtitle {
        margin: 4px 0 0;
        font-size: 0.84rem;
        color: var(--text-secondary);
      }
      .qa-mode-pills, .qa-filter-pills {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        align-items: center;
      }
      .qa-stats-bar {
        display: grid;
        grid-template-columns: repeat(4, minmax(130px, 1fr));
        gap: 10px;
      }
      .qa-stat-card {
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-md);
        padding: 12px 14px;
        display: flex;
        flex-direction: column;
        gap: 3px;
      }
      .qa-stat-val {
        font-family: var(--font-mono);
        font-size: 1.18rem;
        font-weight: 700;
        color: var(--cyan);
      }
      .qa-stat-card.is-gold .qa-stat-val { color: var(--gold); }
      .qa-stat-card.is-emerald .qa-stat-val { color: var(--emerald); }
      .qa-stat-lbl {
        font-size: 0.74rem;
        color: var(--text-secondary);
      }
      .qa-toolbar {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
      }
      .qa-progress-track {
        width: 100%;
        height: 6px;
        border-radius: 99px;
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        overflow: hidden;
      }
      .qa-progress-fill {
        height: 100%;
        background: linear-gradient(90deg, var(--cyan), var(--gold), var(--emerald));
        transition: width 0.25s ease;
      }

      /* 3D Flip Flashcard Stage */
      .qa-deck-stage {
        perspective: 1400px;
        width: 100%;
        max-width: 780px;
        margin: 4px auto 0;
      }
      .qa-flashcard {
        position: relative;
        width: 100%;
        min-height: 330px;
        transform-style: preserve-3d;
        transition: transform 0.55s cubic-bezier(0.22, 1, 0.36, 1);
        cursor: pointer;
      }
      .qa-flashcard.is-flipped {
        transform: rotateY(180deg);
      }
      .qa-card-face {
        position: absolute;
        inset: 0;
        backface-visibility: hidden;
        -webkit-backface-visibility: hidden;
        background: var(--bg-obsidian);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-lg);
        padding: 24px 26px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 16px;
        box-shadow: var(--shadow-deep);
      }
      .qa-card-front {
        border-top: 3px solid var(--cyan);
      }
      .qa-card-back {
        transform: rotateY(180deg);
        border-top: 3px solid var(--gold);
        background: linear-gradient(160deg, var(--bg-obsidian), var(--bg-panel));
      }
      .qa-card-top {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
      }
      .qa-card-body {
        display: flex;
        flex-direction: column;
        gap: 10px;
        margin: auto 0;
      }
      .qa-card-title {
        margin: 0;
        font-family: var(--font-serif);
        font-size: 1.42rem;
        line-height: 1.3;
        color: var(--text-primary);
      }
      .qa-card-prompt {
        margin: 0;
        font-size: 0.92rem;
        line-height: 1.55;
        color: var(--text-secondary);
      }
      .qa-card-answer {
        margin: 0;
        font-size: 1.04rem;
        line-height: 1.55;
        color: var(--text-primary);
        font-weight: 600;
      }
      .qa-card-meta {
        font-family: var(--font-mono);
        font-size: 0.78rem;
        color: var(--text-secondary);
        padding: 10px 12px;
        border-radius: var(--radius-sm);
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        word-break: break-word;
      }
      .qa-card-foot {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
        padding-top: 10px;
        border-top: 1px solid var(--border-hairline);
      }
      .qa-flip-hint {
        font-family: var(--font-mono);
        font-size: 0.74rem;
        color: var(--text-muted);
      }
      .qa-deck-controls {
        max-width: 780px;
        width: 100%;
        margin: 0 auto;
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
      }
      .qa-confidence-group {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
      }
      .qa-btn-again {
        border-color: var(--crimson) !important;
        color: var(--crimson) !important;
        background: rgba(210, 31, 60, 0.10) !important;
      }
      .qa-btn-mastered {
        border-color: var(--border-emerald) !important;
        color: var(--emerald) !important;
        background: var(--emerald-soft) !important;
      }

      /* Quiz Arena */
      .qa-quiz-card {
        max-width: 820px;
        width: 100%;
        margin: 0 auto;
        background: var(--bg-obsidian);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-lg);
        padding: 24px 26px;
        display: flex;
        flex-direction: column;
        gap: 16px;
        box-shadow: var(--shadow-deep);
      }
      .qa-quiz-meta {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
      }
      .qa-question-text {
        margin: 0;
        font-family: var(--font-serif);
        font-size: 1.24rem;
        line-height: 1.42;
        color: var(--text-primary);
      }
      .qa-options-list {
        display: grid;
        grid-template-columns: 1fr;
        gap: 10px;
      }
      .qa-option-btn {
        appearance: none;
        text-align: left;
        width: 100%;
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 13px 16px;
        border-radius: var(--radius-md);
        border: 1px solid var(--border-hairline);
        background: var(--bg-panel);
        color: var(--text-primary);
        font-family: var(--font-sans);
        font-size: 0.92rem;
        line-height: 1.4;
        cursor: pointer;
        transition: border-color 0.15s ease, background 0.15s ease, transform 0.12s ease;
      }
      .qa-option-btn:hover:not(:disabled) {
        border-color: var(--cyan);
        background: var(--bg-panel-hover);
        transform: translateY(-1px);
      }
      .qa-option-btn:disabled {
        cursor: default;
      }
      .qa-option-key {
        flex: 0 0 auto;
        width: 26px;
        height: 26px;
        border-radius: 6px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-family: var(--font-mono);
        font-size: 0.78rem;
        font-weight: 700;
        background: var(--bg-obsidian);
        border: 1px solid var(--border-hairline);
        color: var(--text-secondary);
      }
      .qa-option-btn.is-correct {
        border-color: var(--emerald);
        background: var(--emerald-soft);
        color: var(--text-primary);
      }
      .qa-option-btn.is-correct .qa-option-key {
        background: var(--emerald);
        color: #06130d;
        border-color: var(--emerald);
      }
      .qa-option-btn.is-wrong {
        border-color: var(--crimson);
        background: rgba(210, 31, 60, 0.14);
        color: var(--text-primary);
      }
      .qa-option-btn.is-wrong .qa-option-key {
        background: var(--crimson);
        color: #ffffff;
        border-color: var(--crimson);
      }
      .qa-explanation {
        padding: 12px 14px;
        border-radius: var(--radius-md);
        border-left: 4px solid var(--cyan);
        background: var(--cyan-soft);
        font-size: 0.86rem;
        line-height: 1.5;
        color: var(--text-primary);
        display: flex;
        flex-direction: column;
        gap: 8px;
      }
      .qa-explanation.is-wrong {
        border-left-color: var(--crimson);
        background: rgba(210, 31, 60, 0.10);
      }
      .qa-explanation.is-correct {
        border-left-color: var(--emerald);
        background: var(--emerald-soft);
      }
      .qa-summary-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(120px, 1fr));
        gap: 10px;
      }
      .qa-history-list {
        display: flex;
        flex-direction: column;
        gap: 8px;
        max-height: 280px;
        overflow-y: auto;
      }
      .qa-history-item {
        padding: 10px 12px;
        border-radius: var(--radius-sm);
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        gap: 10px;
        font-size: 0.82rem;
      }
      .qa-history-item.is-correct { border-left: 3px solid var(--emerald); }
      .qa-history-item.is-wrong { border-left: 3px solid var(--crimson); }

      @media (max-width: 720px) {
        .qa-stats-bar { grid-template-columns: repeat(2, 1fr); }
        .qa-summary-grid { grid-template-columns: 1fr; }
        .qa-flashcard { min-height: 360px; }
        .qa-card-face, .qa-quiz-card { padding: 18px; }
      }
    `;
    document.head.appendChild(style);
  }

  // ------------------------------------------------------------------
  // FLASHCARD DECK BUILDER
  // ------------------------------------------------------------------
  function buildFlashcards(DATA, filter, en, containerMap) {
    const cards = [];

    if (filter === "all" || filter === "mental_models") {
      const models = Array.isArray(DATA && DATA.mental_models) ? DATA.mental_models : [];
      models.forEach((m) => {
        if (!m || !m.name) return;
        const num = String(m.id != null ? m.id : cards.length + 1).padStart(2, "0");
        cards.push({
          id: `mm:${m.id != null ? m.id : m.name}`,
          type: "mental_models",
          badge: `#${num} · ${en ? "Mental Model" : "Zihinsel Model"}`,
          title: m.name,
          prompt: en
            ? "Recall the core principle and pioneering thinker behind this mental model."
            : "Bu zihinsel modelin temel prensibini ve öncü düşünürünü zihninizde canlandırın.",
          answer: en && m.en_desc ? m.en_desc : m.desc || m.en_desc || "",
          meta: `${en ? "Thinker" : "Düşünür"}: ${m.thinker || "UAOS"} · ${en ? "Polymath Primitive" : "Polimatik Akıl Yürütme Modeli"}`,
          readPath: null,
          readTitle: null,
          readDept: null,
        });
      });
    }

    if (filter === "all" || filter === "course_modules") {
      const modules = Array.isArray(DATA && DATA.course_modules) ? DATA.course_modules : [];
      modules.forEach((cm) => {
        if (!cm || !cm.title) return;
        const faculty = getContainerTitle(containerMap, cm.container, cm.container_title, en);
        const tierText = cm.tier ? `${en ? "Tier" : "Kademe"} ${cm.tier}` : "";
        cards.push({
          id: `cm:${cm.path || cm.id || cm.title}`,
          type: "course_modules",
          badge: `${cm.id || "MOD"} · ${tierText || (en ? "Course Module" : "Ders Modülü")}`,
          title: cm.title,
          prompt: en
            ? "Identify this module's academic discipline, parent faculty, and curriculum tier."
            : "Bu ders modülünün bağlı olduğu akademik disiplini, fakülteyi ve kademe seviyesini hatırlayın.",
          answer: cm.discipline_name || faculty,
          meta: `${faculty}${cm.tier_label ? " · " + cm.tier_label : ""}${cm.path ? " · " + cm.path : ""}`,
          readPath: cm.path || null,
          readTitle: cm.title,
          readDept: cm.discipline_slug || "",
        });
      });
    }

    if (filter === "all" || filter === "disciplines") {
      const disciplines = Array.isArray(DATA && DATA.disciplines) ? DATA.disciplines : [];
      disciplines.forEach((d) => {
        if (!d || !d.name) return;
        const faculty = getContainerTitle(containerMap, d.container, d.container_title, en);
        const tokens = Array.isArray(d.tokens) && d.tokens.length ? d.tokens.slice(0, 5).join(", ") : "";
        cards.push({
          id: `disc:${d.slug || d.name}`,
          type: "disciplines",
          badge: `${d.is_full_tier ? "✦ 7/7 · " : ""}${en ? "Discipline" : "Disiplin"}`,
          title: d.name,
          prompt: en
            ? "Recall the parent faculty, tier coverage, and key concepts of this discipline."
            : "Bu disiplinin bağlı olduğu fakülteyi, kademe kapsamını ve temel kavramlarını hatırlayın.",
          answer: faculty,
          meta: `${d.tier_count || 0}/7 ${en ? "tiers" : "kademe"} · ${d.course_module_count || 0} ${en ? "modules" : "modül"}${tokens ? " · " + tokens : ""}`,
          readPath: d.path ? `${d.path}/README.md` : null,
          readTitle: d.name,
          readDept: d.slug || "",
        });
      });
    }

    return cards;
  }

  function syncDeckOrder(cards, store, forceReset) {
    const validIds = new Set(cards.map((c) => c.id));
    const currentValid = !forceReset && ui.deckOrder.filter((id) => validIds.has(id));

    if (currentValid && currentValid.length === cards.length && currentValid.length > 0) {
      ui.deckOrder = currentValid;
      if (ui.deckIndex >= ui.deckOrder.length) ui.deckIndex = 0;
      return;
    }

    const masteredSet = new Set(store.masteredIds);
    const now = Date.now();
    const dueOrUnmastered = [];
    const masteredLater = [];

    cards.forEach((c) => {
      const sm = store.sm2[c.id];
      const isMastered = masteredSet.has(c.id);
      const isDue = !sm || !sm.dueAt || sm.dueAt <= now;
      if (!isMastered || isDue) {
        dueOrUnmastered.push(c.id);
      } else {
        masteredLater.push(c.id);
      }
    });

    ui.deckOrder = shuffleArray(dueOrUnmastered).concat(shuffleArray(masteredLater));
    ui.deckIndex = 0;
    ui.isFlipped = false;
  }

  // ------------------------------------------------------------------
  // QUIZ ARENA GENERATOR (8 Dynamic Questions from Real DATA)
  // ------------------------------------------------------------------
  function pickDistractors(pool, excludeVal, count) {
    const unique = [];
    const seen = new Set([excludeVal]);
    const shuffled = shuffleArray(pool);
    for (let i = 0; i < shuffled.length && unique.length < count; i++) {
      const val = shuffled[i];
      if (val && !seen.has(val)) {
        seen.add(val);
        unique.push(val);
      }
    }
    return unique;
  }

  function makeQuestionFromMentalModel(model, allModels) {
    if (allModels.length < 4) return null;
    const descTr = model.desc || model.en_desc || "";
    const descEn = model.en_desc || model.desc || "";
    const others = shuffleArray(allModels.filter((m) => m !== model && (m.desc || m.en_desc)));
    if (others.length < 3) return null;

    const useThinkerVariant = Math.random() < 0.45 && model.thinker;
    if (useThinkerVariant) {
      const correctTr = `${model.name} — ${model.thinker}`;
      const correctEn = correctTr;
      const dist = [];
      const seen = new Set([correctTr]);
      for (let i = 0; i < others.length && dist.length < 3; i++) {
        const label = `${others[i].name} — ${others[i].thinker || "UAOS"}`;
        if (!seen.has(label)) {
          seen.add(label);
          dist.push({ labelTr: label, labelEn: label, isCorrect: false });
        }
      }
      if (dist.length < 3) return null;
      return {
        categoryTr: "Zihinsel Model",
        categoryEn: "Mental Model",
        promptTr: `“${descTr}” ilkesiyle tanımlanan zihinsel model ve düşünür eşleşmesi hangisidir?`,
        promptEn: `Which mental model and thinker correspond to: “${descEn}”?`,
        options: shuffleArray([{ labelTr: correctTr, labelEn: correctEn, isCorrect: true }, ...dist]),
        explanationTr: `${model.name} (${model.thinker}): ${descTr}`,
        explanationEn: `${model.name} (${model.thinker}): ${descEn}`,
        readPath: null,
        readTitle: null,
        readDept: null,
      };
    }

    const dist = [];
    const seen = new Set([descTr]);
    for (let i = 0; i < others.length && dist.length < 3; i++) {
      const dTr = others[i].desc || others[i].en_desc;
      const dEn = others[i].en_desc || others[i].desc;
      if (dTr && !seen.has(dTr)) {
        seen.add(dTr);
        dist.push({ labelTr: dTr, labelEn: dEn, isCorrect: false });
      }
    }
    if (dist.length < 3) return null;

    return {
      categoryTr: "Zihinsel Model",
      categoryEn: "Mental Model",
      promptTr: `“${model.name}” zihinsel modelini en doğru açıklayan temel prensip hangisidir?`,
      promptEn: `Which core principle best defines the “${model.name}” mental model?`,
      options: shuffleArray([{ labelTr: descTr, labelEn: descEn, isCorrect: true }, ...dist]),
      explanationTr: `${model.name} (${model.thinker || "UAOS"}): ${descTr}`,
      explanationEn: `${model.name} (${model.thinker || "UAOS"}): ${descEn}`,
      readPath: null,
      readTitle: null,
      readDept: null,
    };
  }

  function makeQuestionFromCourseModule(cm, allDisciplineNames, containerMap) {
    if (!cm || !cm.title || !cm.discipline_name) return null;
    const dist = pickDistractors(allDisciplineNames, cm.discipline_name, 3);
    if (dist.length < 3) return null;
    const facTr = getContainerTitle(containerMap, cm.container, cm.container_title, false);
    const facEn = getContainerTitle(containerMap, cm.container, cm.container_title, true);

    return {
      categoryTr: `Ders Modülü · Kademe ${cm.tier || ""}`,
      categoryEn: `Course Module · Tier ${cm.tier || ""}`,
      promptTr: `“${cm.title}” başlıklı ders modülü hangi akademik disipline aittir?`,
      promptEn: `Which academic discipline does the course module “${cm.title}” belong to?`,
      options: shuffleArray([
        { labelTr: cm.discipline_name, labelEn: cm.discipline_name, isCorrect: true },
        ...dist.map((name) => ({ labelTr: name, labelEn: name, isCorrect: false })),
      ]),
      explanationTr: `“${cm.title}” modülü ${cm.discipline_name} disiplininin (${facTr}) bir parçasıdır.`,
      explanationEn: `“${cm.title}” belongs to ${cm.discipline_name} (${facEn}).`,
      readPath: cm.path || null,
      readTitle: cm.title,
      readDept: cm.discipline_slug || "",
    };
  }

  function makeQuestionFromMonograph(mono, allDisciplineNames, containerMap) {
    if (!mono || !mono.title || !mono.discipline_name) return null;
    const dist = pickDistractors(allDisciplineNames, mono.discipline_name, 3);
    if (dist.length < 3) return null;
    const facTr = getContainerTitle(containerMap, mono.container, mono.container_title, false);
    const facEn = getContainerTitle(containerMap, mono.container, mono.container_title, true);

    return {
      categoryTr: "Araştırma Monografı",
      categoryEn: "Research Monograph",
      promptTr: `“${mono.title}” başlıklı sınır araştırma monografı hangi disiplin kapsamında yer alır?`,
      promptEn: `Which discipline covers the frontier research monograph “${mono.title}”?`,
      options: shuffleArray([
        { labelTr: mono.discipline_name, labelEn: mono.discipline_name, isCorrect: true },
        ...dist.map((name) => ({ labelTr: name, labelEn: name, isCorrect: false })),
      ]),
      explanationTr: `“${mono.title}” monografı ${mono.discipline_name} (${facTr}) alanına aittir.`,
      explanationEn: `The monograph “${mono.title}” is part of ${mono.discipline_name} (${facEn}).`,
      readPath: mono.path || null,
      readTitle: mono.title,
      readDept: mono.discipline_slug || "",
    };
  }

  function makeQuestionFromDiscipline(disc, allContainers, containerMap) {
    if (!disc || !disc.name || !disc.container) return null;
    const correctTr = getContainerTitle(containerMap, disc.container, disc.container_title, false);
    const correctEn = getContainerTitle(containerMap, disc.container, disc.container_title, true);
    const otherContainers = shuffleArray(allContainers.filter((c) => c && c.key !== disc.container));
    if (otherContainers.length < 3) return null;

    const dist = [];
    const seen = new Set([correctTr]);
    for (let i = 0; i < otherContainers.length && dist.length < 3; i++) {
      const c = otherContainers[i];
      const lblTr = c.title || c.en_title || c.key;
      const lblEn = c.en_title || c.title || c.key;
      if (lblTr && !seen.has(lblTr)) {
        seen.add(lblTr);
        dist.push({ labelTr: lblTr, labelEn: lblEn, isCorrect: false });
      }
    }
    if (dist.length < 3) return null;

    return {
      categoryTr: "Disiplin & Fakülte",
      categoryEn: "Discipline & Faculty",
      promptTr: `“${disc.name}” akademik disiplini hangi fakülte (ana alan) altında konumlanmıştır?`,
      promptEn: `Under which faculty (primary domain) is the “${disc.name}” discipline organized?`,
      options: shuffleArray([{ labelTr: correctTr, labelEn: correctEn, isCorrect: true }, ...dist]),
      explanationTr: `${disc.name}, ${correctTr} fakültesi altında yer alır (${disc.tier_count || 0}/7 kademe).`,
      explanationEn: `${disc.name} is organized under ${correctEn} (${disc.tier_count || 0}/7 tiers).`,
      readPath: disc.path ? `${disc.path}/README.md` : null,
      readTitle: disc.name,
      readDept: disc.slug || "",
    };
  }

  function generateQuiz(DATA, containerMap) {
    const models = shuffleArray(Array.isArray(DATA && DATA.mental_models) ? DATA.mental_models : []);
    const modules = shuffleArray(Array.isArray(DATA && DATA.course_modules) ? DATA.course_modules : []);
    const monographs = shuffleArray(Array.isArray(DATA && DATA.monographs) ? DATA.monographs : []);
    const disciplines = shuffleArray(Array.isArray(DATA && DATA.disciplines) ? DATA.disciplines : []);
    const containers = Array.isArray(DATA && DATA.containers) ? DATA.containers : [];

    const allDisciplineNames = Array.from(
      new Set(
        disciplines
          .map((d) => d && d.name)
          .concat(modules.map((m) => m && m.discipline_name))
          .concat(monographs.map((m) => m && m.discipline_name))
          .filter(Boolean)
      )
    );

    const candidateQuestions = [];
    const seenPrompts = new Set();
    const pushUnique = (q) => {
      if (!q || seenPrompts.has(q.promptTr)) return false;
      seenPrompts.add(q.promptTr);
      candidateQuestions.push(q);
      return true;
    };

    // Build a balanced mix across all 4 DATA sources
    let mmIdx = 0;
    let cmIdx = 0;
    let monoIdx = 0;
    let discIdx = 0;
    let safety = 0;

    while (candidateQuestions.length < QUIZ_LENGTH * 2 && safety < 80) {
      safety++;
      if (mmIdx < models.length) pushUnique(makeQuestionFromMentalModel(models[mmIdx++], models));
      if (cmIdx < modules.length) pushUnique(makeQuestionFromCourseModule(modules[cmIdx++], allDisciplineNames, containerMap));
      if (monoIdx < monographs.length) pushUnique(makeQuestionFromMonograph(monographs[monoIdx++], allDisciplineNames, containerMap));
      if (discIdx < disciplines.length) pushUnique(makeQuestionFromDiscipline(disciplines[discIdx++], containers, containerMap));
      if (mmIdx >= models.length && cmIdx >= modules.length && monoIdx >= monographs.length && discIdx >= disciplines.length) {
        break;
      }
    }

    const questions = shuffleArray(candidateQuestions).slice(0, QUIZ_LENGTH);
    return {
      questions,
      index: 0,
      selectedIdx: null,
      score: 0,
      streak: 0,
      maxStreak: 0,
      history: [],
      completed: false,
    };
  }

  // ------------------------------------------------------------------
  // RENDERERS
  // ------------------------------------------------------------------
  function renderFlashcardMode(DATA, ctx, store, containerMap) {
    const esc = getEscaper(ctx);
    const en = Boolean(ctx && ctx.state && ctx.state.lang === "en");

    const cards = buildFlashcards(DATA, ui.deckFilter, en, containerMap);
    syncDeckOrder(cards, store, false);

    const cardById = Object.create(null);
    cards.forEach((c) => {
      cardById[c.id] = c;
    });

    const masteredSet = new Set(store.masteredIds);
    const masteredInFilter = cards.filter((c) => masteredSet.has(c.id)).length;
    const remainingInFilter = Math.max(0, cards.length - masteredInFilter);

    const filterPills = [
      { key: "all", label: en ? "All" : "Tümü" },
      { key: "mental_models", label: en ? "Mental Models" : "Zihinsel Modeller" },
      { key: "course_modules", label: en ? "Course Modules" : "Ders Modülleri" },
      { key: "disciplines", label: en ? "Disciplines" : "Disiplinler" },
    ];

    const currentId = ui.deckOrder[ui.deckIndex];
    const card = currentId ? cardById[currentId] : null;
    const isCardMastered = card ? masteredSet.has(card.id) : false;
    const progressPct = cards.length ? Math.round((masteredInFilter / cards.length) * 100) : 0;

    let stageHtml = "";
    if (!card) {
      stageHtml = `<div class="empty-state">${esc(
        en ? "No flashcards available in this category." : "Bu kategoride gösterilecek bilgi kartı bulunamadı."
      )}</div>`;
    } else {
      const readerBtn = card.readPath
        ? `<button class="btn-link gold" type="button" data-qa-action="open-reader" data-read-path="${esc(
            card.readPath
          )}" data-read-title="${esc(card.readTitle || card.title)}" data-read-dept="${esc(
            card.readDept || ""
          )}">📖 ${esc(en ? "Open in Reader" : "Okuyucuda Aç")}</button>`
        : "";

      stageHtml = `
        <div class="qa-deck-stage">
          <div class="qa-flashcard ${ui.isFlipped ? "is-flipped" : ""}" id="qa-active-card" data-qa-action="flip-card" role="button" tabindex="0" aria-pressed="${
            ui.isFlipped ? "true" : "false"
          }">
            <div class="qa-card-face qa-card-front">
              <div class="qa-card-top">
                <span class="badge-cyan">${esc(card.badge)}</span>
                <span class="${isCardMastered ? "badge-gold" : "badge-cyan"}">${esc(
                  isCardMastered
                    ? en
                      ? "✓ Mastered"
                      : "✓ Hakimim"
                    : en
                    ? "Active Recall"
                    : "Aktif Hatırlama"
                )}</span>
              </div>
              <div class="qa-card-body">
                <h3 class="qa-card-title">${esc(card.title)}</h3>
                <p class="qa-card-prompt">${esc(card.prompt)}</p>
              </div>
              <div class="qa-card-foot">
                <span class="qa-flip-hint">↻ ${esc(
                  en ? "Click card or press Space to flip" : "Çevirmek için karta tıklayın veya Space'e basın"
                )}</span>
                <span style="font-family:var(--font-mono); font-size:0.76rem; color:var(--text-secondary);">
                  ${ui.deckIndex + 1} / ${ui.deckOrder.length}
                </span>
              </div>
            </div>

            <div class="qa-card-face qa-card-back">
              <div class="qa-card-top">
                <span class="badge-gold">${esc(en ? "Answer & Context" : "Yanıt & Bağlam")}</span>
                <span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--text-secondary);">
                  ${ui.deckIndex + 1} / ${ui.deckOrder.length}
                </span>
              </div>
              <div class="qa-card-body">
                <p class="qa-card-answer">${esc(card.answer)}</p>
                <div class="qa-card-meta">${esc(card.meta)}</div>
              </div>
              <div class="qa-card-foot">
                <div style="display:flex; flex-wrap:wrap; gap:8px;">
                  ${readerBtn}
                </div>
                <span class="qa-flip-hint">↻ ${esc(en ? "Click to flip back" : "Ön yüze dön")}</span>
              </div>
            </div>
          </div>
        </div>

        <div class="qa-deck-controls">
          <div style="display:flex; gap:8px; align-items:center;">
            <button class="btn-link" type="button" data-qa-action="prev-card">← ${esc(en ? "Prev" : "Önceki")}</button>
            <button class="btn-link" type="button" data-qa-action="next-card">${esc(en ? "Next" : "Sonraki")} →</button>
            <button class="btn-link" type="button" data-qa-action="shuffle-deck">🔀 ${esc(en ? "Shuffle" : "Karıştır")}</button>
          </div>
          <div class="qa-confidence-group">
            <button class="btn-link qa-btn-again" type="button" data-qa-action="rate-again" data-card-id="${esc(
              card.id
            )}">↺ ${esc(en ? "Again" : "Kaldır / Tekrar Et")}</button>
            <button class="btn-link qa-btn-mastered" type="button" data-qa-action="rate-mastered" data-card-id="${esc(
              card.id
            )}">✓ ${esc(en ? "Mastered" : "Hakimim")}</button>
          </div>
        </div>
      `;
    }

    return `
      <div class="qa-toolbar">
        <div class="qa-filter-pills" role="group" aria-label="${esc(en ? "Deck filter" : "Kart filtresi")}">
          ${filterPills
            .map(
              (fp) => `<button class="faculty-pill ${ui.deckFilter === fp.key ? "active" : ""}" type="button" data-qa-filter="${esc(
                fp.key
              )}">${esc(fp.label)}</button>`
            )
            .join("")}
        </div>
        <div style="font-family:var(--font-mono); font-size:0.78rem; color:var(--text-secondary);">
          ${esc(en ? "Mastered" : "Hakim")}: <strong>${masteredInFilter}</strong> / ${cards.length} · ${esc(
      en ? "Due" : "Kalan"
    )}: <strong>${remainingInFilter}</strong>
        </div>
      </div>

      <div class="qa-progress-track" title="${progressPct}%">
        <div class="qa-progress-fill" style="width:${progressPct}%;"></div>
      </div>

      ${stageHtml}
    `;
  }

  function renderQuizMode(DATA, ctx, store, containerMap) {
    const esc = getEscaper(ctx);
    const en = Boolean(ctx && ctx.state && ctx.state.lang === "en");

    if (!ui.quiz) {
      ui.quiz = generateQuiz(DATA, containerMap);
    }

    const qState = ui.quiz;
    if (!qState.questions.length) {
      return `<div class="empty-state">${esc(
        en
          ? "Insufficient curriculum items to generate a quiz."
          : "Sınav oluşturmak için yeterli müfredat verisi bulunamadı."
      )}</div>`;
    }

    if (qState.completed) {
      const total = qState.questions.length;
      const pct = Math.round((qState.score / total) * 100);
      const rankLabel =
        pct >= 88
          ? en
            ? "Polymath Grandmaster"
            : "Polimat Büyükustası"
          : pct >= 63
          ? en
            ? "Systems Scholar"
            : "Sistem Bilgini"
          : en
          ? "Apprentice Explorer"
          : "Çırak Kâşif";

      return `
        <div class="qa-quiz-card">
          <div class="qa-quiz-meta">
            <span class="badge-gold">🏆 ${esc(en ? "Final Mastery Summary" : "Sınav Hakimiyet Özeti")}</span>
            <span class="badge-cyan">${esc(rankLabel)}</span>
          </div>

          <h3 class="qa-question-text">${esc(
            en
              ? `Quiz Complete: ${qState.score} / ${total} Correct (${pct}%)`
              : `Sınav Tamamlandı: ${qState.score} / ${total} Doğru (%${pct})`
          )}</h3>

          <div class="qa-summary-grid">
            <div class="qa-stat-card is-emerald">
              <div class="qa-stat-val">${qState.score}/${total}</div>
              <div class="qa-stat-lbl">${esc(en ? "Session Score" : "Oturum Skoru")}</div>
            </div>
            <div class="qa-stat-card is-gold">
              <div class="qa-stat-val">🔥 ${qState.maxStreak}</div>
              <div class="qa-stat-lbl">${esc(en ? "Max Streak" : "En Uzun Seri")}</div>
            </div>
            <div class="qa-stat-card">
              <div class="qa-stat-val">${store.bestScore}/${total}</div>
              <div class="qa-stat-lbl">${esc(en ? "All-Time Best" : "En İyi Skor")}</div>
            </div>
          </div>

          <div class="qa-history-list">
            ${qState.history
              .map(
                (h, i) => `
              <div class="qa-history-item ${h.isCorrect ? "is-correct" : "is-wrong"}">
                <div>
                  <div style="font-weight:600; color:var(--text-primary);">${i + 1}. ${esc(
                  en ? h.promptEn : h.promptTr
                )}</div>
                  <div style="color:var(--text-secondary); margin-top:2px;">${esc(
                    en ? h.explanationEn : h.explanationTr
                  )}</div>
                </div>
                <span style="font-family:var(--font-mono); font-weight:700; color:${
                  h.isCorrect ? "var(--emerald)" : "var(--crimson)"
                };">${h.isCorrect ? "✓" : "✕"}</span>
              </div>`
              )
              .join("")}
          </div>

          <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px;">
            <button class="cta-btn primary" type="button" data-qa-action="new-quiz">↻ ${esc(
              en ? "Start New Quiz" : "Yeni Sınav Başlat"
            )}</button>
            <button class="btn-link" type="button" data-qa-mode="flashcards">🃏 ${esc(
              en ? "Review Flashcards" : "Bilgi Kartlarına Dön"
            )}</button>
          </div>
        </div>
      `;
    }

    const total = qState.questions.length;
    const q = qState.questions[qState.index];
    const answered = qState.selectedIdx !== null;
    const progressPct = Math.round(((qState.index + (answered ? 1 : 0)) / total) * 100);
    const keys = ["A", "B", "C", "D"];
    const selectedOpt = answered ? q.options[qState.selectedIdx] : null;
    const isCorrectSelection = Boolean(selectedOpt && selectedOpt.isCorrect);

    const explanationBox = answered
      ? `<div class="qa-explanation ${isCorrectSelection ? "is-correct" : "is-wrong"}">
          <div>
            <strong>${esc(
              isCorrectSelection ? (en ? "✓ Correct!" : "✓ Doğru!") : en ? "✕ Incorrect" : "✕ Yanlış"
            )}</strong> — ${esc(en ? q.explanationEn : q.explanationTr)}
          </div>
          ${
            q.readPath
              ? `<div><button class="btn-link gold" type="button" data-qa-action="open-reader" data-read-path="${esc(
                  q.readPath
                )}" data-read-title="${esc(q.readTitle || "")}" data-read-dept="${esc(
                  q.readDept || ""
                )}">📖 ${esc(en ? "Open in Reader" : "Okuyucuda Aç")}</button></div>`
              : ""
          }
        </div>`
      : "";

    return `
      <div class="qa-quiz-card">
        <div class="qa-quiz-meta">
          <div style="display:flex; flex-wrap:wrap; gap:8px; align-items:center;">
            <span class="badge-cyan">${esc(en ? q.categoryEn : q.categoryTr)}</span>
            <span class="badge-gold">${esc(en ? "Question" : "Soru")} ${qState.index + 1} / ${total}</span>
          </div>
          <div style="display:flex; gap:12px; font-family:var(--font-mono); font-size:0.8rem; color:var(--text-secondary);">
            <span>${esc(en ? "Score" : "Skor")}: <strong style="color:var(--emerald)">${qState.score}</strong></span>
            <span>${esc(en ? "Streak" : "Seri")}: <strong style="color:var(--gold)">🔥 ${qState.streak}</strong></span>
          </div>
        </div>

        <div class="qa-progress-track">
          <div class="qa-progress-fill" style="width:${progressPct}%;"></div>
        </div>

        <h3 class="qa-question-text">${esc(en ? q.promptEn : q.promptTr)}</h3>

        <div class="qa-options-list">
          ${q.options
            .map((opt, idx) => {
              let cls = "";
              if (answered) {
                if (opt.isCorrect) cls = "is-correct";
                else if (idx === qState.selectedIdx) cls = "is-wrong";
              }
              return `
                <button class="qa-option-btn ${cls}" type="button" data-qa-action="answer-quiz" data-opt-idx="${idx}" ${
                answered ? "disabled" : ""
              }>
                  <span class="qa-option-key">${keys[idx] || idx + 1}</span>
                  <span>${esc(en ? opt.labelEn : opt.labelTr)}</span>
                </button>`;
            })
            .join("")}
        </div>

        ${explanationBox}

        <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px;">
          <button class="btn-link" type="button" data-qa-action="new-quiz">↻ ${esc(
            en ? "Restart Quiz" : "Yeni Sınav"
          )}</button>
          ${
            answered
              ? `<button class="cta-btn primary" type="button" data-qa-action="next-question">${esc(
                  qState.index + 1 >= total
                    ? en
                      ? "View Mastery Summary →"
                      : "Sonuçları Gör →"
                    : en
                    ? "Next Question →"
                    : "Sonraki Soru →"
                )}</button>`
              : `<span style="font-size:0.78rem; color:var(--text-muted);">${esc(
                  en ? "Select an option to check your answer." : "Yanıtınızı kontrol etmek için bir seçenek belirleyin."
                )}</span>`
          }
        </div>
      </div>
    `;
  }

  // ------------------------------------------------------------------
  // INTERACTION HANDLERS
  // ------------------------------------------------------------------
  function handleAction(target) {
    if (!activeContainer || !activeCtx) return;
    const DATA = activeCtx.DATA || {};
    const en = Boolean(activeCtx.state && activeCtx.state.lang === "en");
    const store = loadStore();
    const containerMap = buildContainerMap(DATA);

    const modeBtn = target.closest("[data-qa-mode]");
    if (modeBtn) {
      ui.mode = modeBtn.dataset.qaMode === "quiz" ? "quiz" : "flashcards";
      render(activeContainer, activeCtx);
      return;
    }

    const filterBtn = target.closest("[data-qa-filter]");
    if (filterBtn) {
      ui.deckFilter = filterBtn.dataset.qaFilter || "all";
      ui.deckOrder = [];
      ui.deckIndex = 0;
      ui.isFlipped = false;
      render(activeContainer, activeCtx);
      return;
    }

    const actionEl = target.closest("[data-qa-action]");
    if (!actionEl) return;
    const action = actionEl.dataset.qaAction;

    if (action === "open-reader") {
      const path = actionEl.dataset.readPath;
      const title = actionEl.dataset.readTitle || path;
      const dept = actionEl.dataset.readDept || "";
      if (path && typeof activeCtx.openReader === "function") {
        activeCtx.openReader(path, title, dept);
      }
      return;
    }

    if (action === "flip-card") {
      ui.isFlipped = !ui.isFlipped;
      const cardEl = activeContainer.querySelector("#qa-active-card");
      if (cardEl) {
        cardEl.classList.toggle("is-flipped", ui.isFlipped);
        cardEl.setAttribute("aria-pressed", ui.isFlipped ? "true" : "false");
      }
      return;
    }

    if (action === "prev-card") {
      if (ui.deckOrder.length) {
        ui.deckIndex = (ui.deckIndex - 1 + ui.deckOrder.length) % ui.deckOrder.length;
        ui.isFlipped = false;
        render(activeContainer, activeCtx);
      }
      return;
    }

    if (action === "next-card") {
      if (ui.deckOrder.length) {
        ui.deckIndex = (ui.deckIndex + 1) % ui.deckOrder.length;
        ui.isFlipped = false;
        render(activeContainer, activeCtx);
      }
      return;
    }

    if (action === "shuffle-deck") {
      const cards = buildFlashcards(DATA, ui.deckFilter, en, containerMap);
      syncDeckOrder(cards, store, true);
      notify(activeCtx, en ? "Deck shuffled" : "Kart destesi karıştırıldı");
      render(activeContainer, activeCtx);
      return;
    }

    if (action === "rate-again") {
      const cardId = actionEl.dataset.cardId;
      if (cardId) {
        const prev = store.sm2[cardId] || {};
        store.sm2[cardId] = {
          reps: 0,
          interval: 0,
          ease: Math.max(1.3, (prev.ease || 2.5) - 0.2),
          dueAt: Date.now() + 60 * 1000,
        };
        store.masteredIds = store.masteredIds.filter((id) => id !== cardId);
        store.totalAnswered += 1;
        saveStore(store);

        // Re-insert card a few positions ahead for active recall repetition
        if (ui.deckOrder.length > 1) {
          const curIdx = ui.deckIndex;
          ui.deckOrder.splice(curIdx, 1);
          const insertAt = Math.min(ui.deckOrder.length, curIdx + 3);
          ui.deckOrder.splice(insertAt, 0, cardId);
          if (ui.deckIndex >= ui.deckOrder.length) ui.deckIndex = 0;
        }
        ui.isFlipped = false;
        notify(activeCtx, en ? "Scheduled for near-term review" : "Yakın tekrar kuyruğuna alındı");
        render(activeContainer, activeCtx);
      }
      return;
    }

    if (action === "rate-mastered") {
      const cardId = actionEl.dataset.cardId;
      if (cardId) {
        const prev = store.sm2[cardId] || { reps: 0, interval: 0, ease: 2.5 };
        const reps = (prev.reps || 0) + 1;
        const ease = Math.min(3.0, (prev.ease || 2.5) + 0.1);
        const interval = reps === 1 ? 1 : reps === 2 ? 6 : Math.round((prev.interval || 6) * ease);
        store.sm2[cardId] = {
          reps,
          interval,
          ease,
          dueAt: Date.now() + interval * 86400000,
        };
        if (!store.masteredIds.includes(cardId)) {
          store.masteredIds.push(cardId);
        }
        store.totalAnswered += 1;
        saveStore(store);

        if (ui.deckOrder.length) {
          ui.deckIndex = (ui.deckIndex + 1) % ui.deckOrder.length;
        }
        ui.isFlipped = false;
        notify(activeCtx, en ? `Mastered! Next review in ${interval}d` : `Hakim olundu! Sonraki tekrar: ${interval} gün`);
        render(activeContainer, activeCtx);
      }
      return;
    }

    if (action === "answer-quiz") {
      const qState = ui.quiz;
      if (!qState || qState.completed || qState.selectedIdx !== null) return;
      const optIdx = Number(actionEl.dataset.optIdx);
      const q = qState.questions[qState.index];
      if (!q || !Number.isInteger(optIdx) || !q.options[optIdx]) return;

      qState.selectedIdx = optIdx;
      const isCorrect = Boolean(q.options[optIdx].isCorrect);
      if (isCorrect) {
        qState.score += 1;
        qState.streak += 1;
        if (qState.streak > qState.maxStreak) qState.maxStreak = qState.streak;
      } else {
        qState.streak = 0;
      }
      qState.history.push({
        promptTr: q.promptTr,
        promptEn: q.promptEn,
        explanationTr: q.explanationTr,
        explanationEn: q.explanationEn,
        isCorrect,
      });

      store.totalAnswered += 1;
      if (qState.score > store.bestScore) store.bestScore = qState.score;
      saveStore(store);

      render(activeContainer, activeCtx);
      return;
    }

    if (action === "next-question") {
      const qState = ui.quiz;
      if (!qState) return;
      if (qState.index + 1 >= qState.questions.length) {
        qState.completed = true;
        store.quizzesCompleted += 1;
        if (qState.score > store.bestScore) store.bestScore = qState.score;
        saveStore(store);
      } else {
        qState.index += 1;
        qState.selectedIdx = null;
      }
      render(activeContainer, activeCtx);
      return;
    }

    if (action === "new-quiz") {
      ui.quiz = generateQuiz(DATA, containerMap);
      render(activeContainer, activeCtx);
    }
  }

  function bindContainerEvents(containerEl) {
    if (!containerEl || boundContainers.has(containerEl)) return;
    boundContainers.add(containerEl);

    containerEl.addEventListener("click", (ev) => {
      handleAction(ev.target);
    });

    containerEl.addEventListener("keydown", (ev) => {
      if (ev.key === " " || ev.key === "Enter") {
        const card = ev.target.closest("#qa-active-card");
        if (card && !ev.target.closest("button, a")) {
          ev.preventDefault();
          handleAction(card);
        }
      }
    });
  }

  // ------------------------------------------------------------------
  // PUBLIC RENDER CONTRACT
  // ------------------------------------------------------------------
  function render(containerEl, ctx) {
    if (!containerEl) return;
    ensureStyles();

    activeContainer = containerEl;
    activeCtx = ctx || {};
    bindContainerEvents(containerEl);

    const DATA = activeCtx.DATA || {};
    const esc = getEscaper(activeCtx);
    const en = Boolean(activeCtx.state && activeCtx.state.lang === "en");
    const store = loadStore();
    const containerMap = buildContainerMap(DATA);

    const totalAllCards = buildFlashcards(DATA, "all", en, containerMap).length;
    const masteredTotal = store.masteredIds.length;

    const bodyHtml =
      ui.mode === "quiz"
        ? renderQuizMode(DATA, activeCtx, store, containerMap)
        : renderFlashcardMode(DATA, activeCtx, store, containerMap);

    containerEl.innerHTML = `
      <div class="qa-wrap">
        <header class="qa-header">
          <div>
            <h2 class="qa-title">⚡ ${esc(
              en ? "Active Recall Quiz Arena & Flashcard Deck" : "Aktif Hatırlama Sınav Arenası & Bilgi Kartları"
            )}</h2>
            <p class="qa-subtitle">${esc(
              en
                ? "Spaced repetition cards and 8-question dynamic assessments synthesized directly from UAOS curriculum data."
                : "UAOS müfredat verilerinden anlık üretilen aralıklı tekrar kartları ve 8 soruluk dinamik bilgi sınavları."
            )}</p>
          </div>
          <div class="qa-mode-pills" role="tablist" aria-label="${esc(en ? "Arena modes" : "Arena modları")}">
            <button class="faculty-pill ${ui.mode === "flashcards" ? "active" : ""}" type="button" data-qa-mode="flashcards">
              🃏 ${esc(en ? "Flashcards" : "Bilgi Kartları")}
            </button>
            <button class="faculty-pill ${ui.mode === "quiz" ? "active" : ""}" type="button" data-qa-mode="quiz">
              🎯 ${esc(en ? "Quiz Arena" : "Çoktan Seçmeli Sınav")}
            </button>
          </div>
        </header>

        <section class="qa-stats-bar" aria-label="${esc(en ? "Arena telemetry" : "Arena istatistikleri")}">
          <div class="qa-stat-card is-emerald">
            <div class="qa-stat-val">${masteredTotal}</div>
            <div class="qa-stat-lbl">${esc(en ? "Mastered Cards" : "Hakim Olunan Kart")}</div>
          </div>
          <div class="qa-stat-card is-gold">
            <div class="qa-stat-val">${store.bestScore} / ${QUIZ_LENGTH}</div>
            <div class="qa-stat-lbl">${esc(en ? "Best Quiz Score" : "En İyi Sınav Skoru")}</div>
          </div>
          <div class="qa-stat-card">
            <div class="qa-stat-val">${store.totalAnswered}</div>
            <div class="qa-stat-lbl">${esc(en ? "Total Answered" : "Toplam Yanıtlanan")}</div>
          </div>
          <div class="qa-stat-card">
            <div class="qa-stat-val">${totalAllCards}</div>
            <div class="qa-stat-lbl">${esc(en ? "Deck Knowledge Pool" : "Bilgi Kartı Havuzu")}</div>
          </div>
        </section>

        ${bodyHtml}
      </div>
    `;
  }

  window.UAOSQuizArena = {
    render,
  };
})();
