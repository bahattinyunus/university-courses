/* ==========================================================================
   UAOS v5.5 — Academic Study Studio Module
   Zero-dependency ES6+ IIFE exporting window.UAOSStudyStudio
   ========================================================================== */
(function () {
  "use strict";

  const STUDIO_STORAGE_KEY = "uaos_studio_v1";
  const NOTES_STORAGE_KEY = "uaos_studio_notes_v1";
  const STYLE_ELEMENT_ID = "uaos-study-studio-styles";
  const RING_RADIUS = 94;
  const RING_CIRCUMFERENCE = 2 * Math.PI * RING_RADIUS;

  const PRESETS = [
    { id: "classic", focusMin: 25, breakMin: 5, labelTr: "25/5 Klasik", labelEn: "25/5 Classic" },
    { id: "deep", focusMin: 50, breakMin: 10, labelTr: "50/10 Derin Araştırma", labelEn: "50/10 Deep Research" },
    { id: "ultradian", focusMin: 90, breakMin: 20, labelTr: "90/20 Ultradiyen", labelEn: "90/20 Ultradian" },
  ];

  // ------------------------------------------------------------------
  // UTILITIES & SAFE STORAGE
  // ------------------------------------------------------------------
  function fallbackEscapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function getTodayKey(dateObj) {
    const d = dateObj || new Date();
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, "0");
    const day = String(d.getDate()).padStart(2, "0");
    return `${y}-${m}-${day}`;
  }

  function formatClock(totalSecs) {
    const clamped = Math.max(0, Math.floor(Number(totalSecs) || 0));
    const mins = Math.floor(clamped / 60);
    const secs = clamped % 60;
    return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
  }

  function formatTimeShort(ts) {
    try {
      const d = new Date(ts);
      return `${String(d.getHours()).padStart(2, "0")}:${String(d.getMinutes()).padStart(2, "0")}`;
    } catch (_e) {
      return "--:--";
    }
  }

  function getPreset(presetId) {
    return PRESETS.find((p) => p.id === presetId) || PRESETS[0];
  }

  function loadStudioStore() {
    const fallback = {
      version: 1,
      presetId: "classic",
      mode: "focus",
      muted: false,
      targetId: "general",
      totalPomodoros: 0,
      dailyMinutes: Object.create(null),
      dailyPomodoros: Object.create(null),
      sessions: [],
    };
    try {
      const raw = localStorage.getItem(STUDIO_STORAGE_KEY);
      if (!raw) return fallback;
      const parsed = JSON.parse(raw);
      if (!parsed || typeof parsed !== "object") return fallback;
      return {
        version: 1,
        presetId: PRESETS.some((p) => p.id === parsed.presetId) ? parsed.presetId : "classic",
        mode: parsed.mode === "break" ? "break" : "focus",
        muted: Boolean(parsed.muted),
        targetId: typeof parsed.targetId === "string" && parsed.targetId ? parsed.targetId : "general",
        totalPomodoros: Number(parsed.totalPomodoros) || 0,
        dailyMinutes: parsed.dailyMinutes && typeof parsed.dailyMinutes === "object" ? parsed.dailyMinutes : Object.create(null),
        dailyPomodoros: parsed.dailyPomodoros && typeof parsed.dailyPomodoros === "object" ? parsed.dailyPomodoros : Object.create(null),
        sessions: Array.isArray(parsed.sessions) ? parsed.sessions.slice(0, 40) : [],
      };
    } catch (_e) {
      return fallback;
    }
  }

  function saveStudioStore(store) {
    try {
      localStorage.setItem(STUDIO_STORAGE_KEY, JSON.stringify(store));
    } catch (_e) {
      /* ignore storage errors */
    }
  }

  function loadNotesStore() {
    const fallback = {
      version: 1,
      activeKey: "general",
      notes: Object.create(null),
    };
    try {
      const raw = localStorage.getItem(NOTES_STORAGE_KEY);
      if (!raw) return fallback;
      const parsed = JSON.parse(raw);
      if (!parsed || typeof parsed !== "object") return fallback;
      const notesMap = parsed.notes && typeof parsed.notes === "object" ? parsed.notes : Object.create(null);
      return {
        version: 1,
        activeKey: typeof parsed.activeKey === "string" && parsed.activeKey ? parsed.activeKey : "general",
        notes: notesMap,
      };
    } catch (_e) {
      return fallback;
    }
  }

  function saveNotesStore(store) {
    try {
      localStorage.setItem(NOTES_STORAGE_KEY, JSON.stringify(store));
    } catch (_e) {
      /* ignore storage errors */
    }
  }

  // ------------------------------------------------------------------
  // MODULE-LEVEL PERSISTENT STATE (Survives tab re-renders cleanly)
  // ------------------------------------------------------------------
  const initialStore = loadStudioStore();
  const initialPreset = getPreset(initialStore.presetId);
  const initialDurationSec = (initialStore.mode === "break" ? initialPreset.breakMin : initialPreset.focusMin) * 60;

  const timerState = {
    intervalId: null,
    running: false,
    presetId: initialStore.presetId,
    mode: initialStore.mode,
    muted: initialStore.muted,
    targetId: initialStore.targetId,
    totalSeconds: initialDurationSec,
    remainingSeconds: initialDurationSec,
  };

  let notesUiState = {
    viewMode: "split", // "edit" | "preview" | "split"
    activeKey: loadNotesStore().activeKey || "general",
  };

  let activePanelEl = null;
  let activeCtx = null;
  const boundPanels = new WeakSet();

  // ------------------------------------------------------------------
  // WEB AUDIO SYNTHESIZED HARMONIC CHIME (Zero external audio)
  // ------------------------------------------------------------------
  function playHarmonicBell() {
    if (timerState.muted) return;
    try {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtx) return;
      const ac = new AudioCtx();
      const now = ac.currentTime;
      const master = ac.createGain();
      master.gain.setValueAtTime(0.001, now);
      master.gain.exponentialRampToValueAtTime(0.18, now + 0.04);
      master.gain.exponentialRampToValueAtTime(0.0001, now + 1.55);
      master.connect(ac.destination);

      const partials = [
        { freq: 528, gain: 0.65 },
        { freq: 792, gain: 0.25 },
        { freq: 1056, gain: 0.14 },
      ];
      partials.forEach((p) => {
        const osc = ac.createOscillator();
        const g = ac.createGain();
        osc.type = "sine";
        osc.frequency.setValueAtTime(p.freq, now);
        g.gain.setValueAtTime(p.gain, now);
        osc.connect(g);
        g.connect(master);
        osc.start(now);
        osc.stop(now + 1.6);
      });

      setTimeout(() => {
        try {
          if (typeof ac.close === "function") ac.close();
        } catch (_e) {
          /* ignore */
        }
      }, 1750);
    } catch (_e) {
      /* ignore Web Audio restrictions */
    }
  }

  // ------------------------------------------------------------------
  // SAFE MARKDOWN RENDERER (Escapes HTML BEFORE inline formatting)
  // ------------------------------------------------------------------
  function formatInlineSafe(escapedLine) {
    const codeTokens = [];
    const withPlaceholders = escapedLine.replace(/`([^`]+)`/g, (_m, code) => {
      const idx = codeTokens.length;
      codeTokens.push(`<code>${code}</code>`);
      return `\u0000CODE${idx}\u0000`;
    });
    const withBold = withPlaceholders.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    return withBold.replace(/\u0000CODE(\d+)\u0000/g, (_m, i) => codeTokens[Number(i)] || "");
  }

  function renderSafeMarkdown(rawText, esc) {
    const safe = esc(rawText || "");
    if (!safe.trim()) {
      return `<div class="studio-md-empty">${esc(isEn() ? "Your live Markdown preview appears here…" : "Canlı Markdown önizlemeniz burada görünür…")}</div>`;
    }

    const lines = safe.split(/\r?\n/);
    const out = [];
    let inList = false;

    const closeList = () => {
      if (inList) {
        out.push("</ul>");
        inList = false;
      }
    };

    lines.forEach((line) => {
      const trimmed = line.trim();
      if (!trimmed) {
        closeList();
        return;
      }
      const hMatch = trimmed.match(/^(#{1,3})\s+(.+)$/);
      if (hMatch) {
        closeList();
        const level = hMatch[1].length;
        out.push(`<h${level}>${formatInlineSafe(hMatch[2])}</h${level}>`);
        return;
      }
      const liMatch = trimmed.match(/^[-*]\s+(.+)$/);
      if (liMatch) {
        if (!inList) {
          out.push("<ul>");
          inList = true;
        }
        out.push(`<li>${formatInlineSafe(liMatch[1])}</li>`);
        return;
      }
      closeList();
      out.push(`<p>${formatInlineSafe(trimmed)}</p>`);
    });

    closeList();
    return out.join("");
  }

  // ------------------------------------------------------------------
  // DATA & METRIC HELPERS
  // ------------------------------------------------------------------
  function isEn() {
    return Boolean(activeCtx && activeCtx.state && activeCtx.state.lang === "en");
  }

  function getEscaper(ctx) {
    const c = ctx || activeCtx;
    return c && typeof c.escapeHtml === "function" ? c.escapeHtml : fallbackEscapeHtml;
  }

  function notify(msg) {
    if (activeCtx && typeof activeCtx.toast === "function") {
      activeCtx.toast(msg);
    }
  }

  function buildTargetCatalog(data) {
    const d = data || {};
    const disciplines = Array.isArray(d.disciplines) ? d.disciplines : [];
    const modules = Array.isArray(d.course_modules) ? d.course_modules : [];
    const monographs = Array.isArray(d.monographs) ? d.monographs : [];

    const byId = Object.create(null);
    const generalItem = {
      id: "general",
      kind: "general",
      labelTr: "Genel Derin Çalışma Tezgahı",
      labelEn: "General Deep Work Workbench",
    };
    byId[generalItem.id] = generalItem;

    const discItems = disciplines.map((disc) => {
      const item = {
        id: `disc:${disc.slug}`,
        kind: "discipline",
        slug: disc.slug,
        label: disc.name || disc.slug,
        sub: disc.container_title || disc.container || "",
      };
      byId[item.id] = item;
      return item;
    });

    const modItems = modules.map((cm) => {
      const item = {
        id: `mod:${cm.id || cm.path}`,
        kind: "module",
        path: cm.path,
        slug: cm.discipline_slug,
        label: `${cm.id ? cm.id + " · " : ""}${cm.title || cm.filename}`,
        sub: cm.discipline_name || "",
      };
      byId[item.id] = item;
      return item;
    });

    const monoItems = monographs.map((m) => {
      const item = {
        id: `mono:${m.id || m.path}`,
        kind: "monograph",
        path: m.path,
        slug: m.discipline_slug,
        label: `${m.id ? m.id + " · " : ""}${m.title || m.path}`,
        sub: m.discipline_name || "",
      };
      byId[item.id] = item;
      return item;
    });

    return { generalItem, discItems, modItems, monoItems, byId };
  }

  function resolveTargetLabel(targetId, catalog, en) {
    const item = catalog.byId[targetId];
    if (!item) return en ? "General Workbench" : "Genel Tezgah";
    if (item.kind === "general") return en ? item.labelEn : item.labelTr;
    return item.label;
  }

  function computeStreakDays(dailyMinutes) {
    if (!dailyMinutes || typeof dailyMinutes !== "object") return 0;
    const today = new Date();
    const todayKey = getTodayKey(today);
    let cursor = new Date(today.getFullYear(), today.getMonth(), today.getDate());
    if (!(Number(dailyMinutes[todayKey]) > 0)) {
      cursor.setDate(cursor.getDate() - 1);
    }
    let streak = 0;
    while (streak < 3650) {
      const key = getTodayKey(cursor);
      if (Number(dailyMinutes[key]) > 0) {
        streak += 1;
        cursor.setDate(cursor.getDate() - 1);
      } else {
        break;
      }
    }
    return streak;
  }

  function computeMetrics(ctx) {
    const store = loadStudioStore();
    const notesStore = loadNotesStore();
    const todayKey = getTodayKey();
    const todayMinutes = Number(store.dailyMinutes[todayKey]) || 0;
    const todayPomodoros = Number(store.dailyPomodoros[todayKey]) || 0;
    const totalPomodoros = Number(store.totalPomodoros) || 0;
    const streakDays = computeStreakDays(store.dailyMinutes);

    const st = ctx && ctx.state ? ctx.state : {};
    const d = ctx && ctx.DATA ? ctx.DATA : {};
    let completedCount = 0;
    if (st.completedIds instanceof Set) {
      completedCount = st.completedIds.size;
    } else if (st.doneMap && typeof st.doneMap === "object") {
      completedCount = Object.values(st.doneMap).filter(Boolean).length;
    }
    const totalCurriculum =
      (Array.isArray(d.course_modules) ? d.course_modules.length : 0) +
      (Array.isArray(d.monographs) ? d.monographs.length : 0);
    const recallPct = totalCurriculum > 0 ? Math.round((completedCount / totalCurriculum) * 100) : 0;

    const noteEntries = Object.values(notesStore.notes || {});
    const totalNotes = noteEntries.filter((n) => n && typeof n.text === "string" && n.text.trim().length > 0).length;

    return {
      todayMinutes,
      todayPomodoros,
      totalPomodoros,
      streakDays,
      completedCount,
      totalCurriculum,
      recallPct,
      totalNotes,
    };
  }

  // ------------------------------------------------------------------
  // POMODORO ENGINE
  // ------------------------------------------------------------------
  function getPresetDurationSeconds(presetId, mode) {
    const preset = getPreset(presetId);
    return (mode === "break" ? preset.breakMin : preset.focusMin) * 60;
  }

  function completeCurrentSession() {
    stopTimerInterval();
    timerState.running = false;
    timerState.remainingSeconds = 0;
    playHarmonicBell();

    const en = isEn();
    const store = loadStudioStore();
    const preset = getPreset(timerState.presetId);
    const mins = timerState.mode === "break" ? preset.breakMin : preset.focusMin;
    const todayKey = getTodayKey();
    const catalog = buildTargetCatalog(activeCtx ? activeCtx.DATA : null);
    const targetLabel = resolveTargetLabel(timerState.targetId, catalog, en);

    if (timerState.mode === "focus") {
      store.dailyMinutes[todayKey] = (Number(store.dailyMinutes[todayKey]) || 0) + mins;
      store.dailyPomodoros[todayKey] = (Number(store.dailyPomodoros[todayKey]) || 0) + 1;
      store.totalPomodoros = (Number(store.totalPomodoros) || 0) + 1;
    }

    store.sessions.unshift({
      id: `sess_${Date.now()}`,
      ts: Date.now(),
      date: todayKey,
      mode: timerState.mode,
      minutes: mins,
      presetId: timerState.presetId,
      targetId: timerState.targetId,
      targetLabel,
    });
    store.sessions = store.sessions.slice(0, 30);
    saveStudioStore(store);

    notify(
      timerState.mode === "focus"
        ? en
          ? `Focus complete (+${mins} min): ${targetLabel}`
          : `Odak tamamlandı (+${mins} dk): ${targetLabel}`
        : en
          ? "Break complete — ready for next deep focus block."
          : "Mola tamamlandı — yeni derin odak bloğuna hazırsınız."
    );

    // Auto-switch phase ready for next start
    timerState.mode = timerState.mode === "focus" ? "break" : "focus";
    timerState.totalSeconds = getPresetDurationSeconds(timerState.presetId, timerState.mode);
    timerState.remainingSeconds = timerState.totalSeconds;
    persistTimerSettings();

    syncLiveDomAfterTick();
  }

  function persistTimerSettings() {
    const store = loadStudioStore();
    store.presetId = timerState.presetId;
    store.mode = timerState.mode;
    store.muted = timerState.muted;
    store.targetId = timerState.targetId;
    saveStudioStore(store);
  }

  function handleTick() {
    if (!timerState.running) return;
    if (timerState.remainingSeconds > 1) {
      timerState.remainingSeconds -= 1;
      updateTimerDom();
    } else {
      completeCurrentSession();
    }
  }

  function startTimer() {
    if (timerState.running) return;
    if (timerState.remainingSeconds <= 0) {
      timerState.totalSeconds = getPresetDurationSeconds(timerState.presetId, timerState.mode);
      timerState.remainingSeconds = timerState.totalSeconds;
    }
    timerState.running = true;
    if (timerState.intervalId === null) {
      timerState.intervalId = setInterval(handleTick, 1000);
    }
    updateTimerDom();
  }

  function stopTimerInterval() {
    if (timerState.intervalId !== null) {
      clearInterval(timerState.intervalId);
      timerState.intervalId = null;
    }
  }

  function pauseTimer() {
    timerState.running = false;
    stopTimerInterval();
    updateTimerDom();
  }

  function resetTimer() {
    timerState.running = false;
    stopTimerInterval();
    timerState.totalSeconds = getPresetDurationSeconds(timerState.presetId, timerState.mode);
    timerState.remainingSeconds = timerState.totalSeconds;
    updateTimerDom();
  }

  function setPreset(presetId) {
    timerState.running = false;
    stopTimerInterval();
    timerState.presetId = getPreset(presetId).id;
    timerState.totalSeconds = getPresetDurationSeconds(timerState.presetId, timerState.mode);
    timerState.remainingSeconds = timerState.totalSeconds;
    persistTimerSettings();
    updateTimerDom();
    updatePresetButtonsDom();
  }

  function setMode(mode) {
    timerState.running = false;
    stopTimerInterval();
    timerState.mode = mode === "break" ? "break" : "focus";
    timerState.totalSeconds = getPresetDurationSeconds(timerState.presetId, timerState.mode);
    timerState.remainingSeconds = timerState.totalSeconds;
    persistTimerSettings();
    updateTimerDom();
    updateModeButtonsDom();
  }

  // ------------------------------------------------------------------
  // IN-PLACE DOM UPDATES (Zero orphaned timers, preserves mount points)
  // ------------------------------------------------------------------
  function updateTimerDom() {
    if (!activePanelEl || !activePanelEl.isConnected) return;
    const en = isEn();

    const clockEl = activePanelEl.querySelector("[data-studio-clock]");
    if (clockEl) clockEl.textContent = formatClock(timerState.remainingSeconds);

    const phaseEl = activePanelEl.querySelector("[data-studio-phase]");
    if (phaseEl) {
      phaseEl.textContent =
        timerState.mode === "break"
          ? en
            ? "REST & CONSOLIDATE"
            : "MOLA & PEKİŞTİRME"
          : en
            ? "DEEP FOCUS"
            : "DERİN ODAK";
      phaseEl.dataset.mode = timerState.mode;
    }

    const ringEl = activePanelEl.querySelector(".pomo-ring-progress");
    if (ringEl) {
      const ratio = timerState.totalSeconds > 0 ? Math.max(0, Math.min(1, timerState.remainingSeconds / timerState.totalSeconds)) : 0;
      const offset = RING_CIRCUMFERENCE * (1 - ratio);
      ringEl.style.strokeDasharray = RING_CIRCUMFERENCE.toFixed(2);
      ringEl.style.strokeDashoffset = offset.toFixed(2);
      ringEl.classList.toggle("is-break", timerState.mode === "break");
    }

    const startPauseBtn = activePanelEl.querySelector("[data-pomo-action='toggle']");
    if (startPauseBtn) {
      startPauseBtn.textContent = timerState.running
        ? en
          ? "⏸ Pause"
          : "⏸ Duraklat"
        : en
          ? "▶ Start"
          : "▶ Başlat";
      startPauseBtn.classList.toggle("is-running", timerState.running);
    }
  }

  function updatePresetButtonsDom() {
    if (!activePanelEl || !activePanelEl.isConnected) return;
    activePanelEl.querySelectorAll("[data-pomo-preset]").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.pomoPreset === timerState.presetId);
    });
  }

  function updateModeButtonsDom() {
    if (!activePanelEl || !activePanelEl.isConnected) return;
    activePanelEl.querySelectorAll("[data-pomo-mode]").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.pomoMode === timerState.mode);
    });
  }

  function updateKpiDom() {
    if (!activePanelEl || !activePanelEl.isConnected) return;
    const m = computeMetrics(activeCtx);
    const en = isEn();
    const setVal = (key, val) => {
      const el = activePanelEl.querySelector(`[data-studio-kpi="${key}"]`);
      if (el) el.textContent = val;
    };
    setVal("focus", `${m.todayMinutes} ${en ? "min" : "dk"}`);
    setVal("pomodoros", String(m.totalPomodoros));
    setVal("streak", `${m.streakDays} ${en ? "d" : "g"}`);
    setVal("recall", `${m.completedCount}/${m.totalCurriculum} (${m.recallPct}%)`);
    setVal("notes", String(m.totalNotes));
  }

  function updateSessionLogDom() {
    if (!activePanelEl || !activePanelEl.isConnected) return;
    const logEl = activePanelEl.querySelector("[data-studio-sessions]");
    if (!logEl) return;
    logEl.innerHTML = renderSessionLogHtml(getEscaper(), isEn());
  }

  function syncLiveDomAfterTick() {
    updateTimerDom();
    updateModeButtonsDom();
    updateKpiDom();
    updateSessionLogDom();
  }

  // ------------------------------------------------------------------
  // HTML BUILDERS
  // ------------------------------------------------------------------
  function renderTargetOptionsHtml(catalog, selectedId, esc, en) {
    const sel = (id) => (id === selectedId ? "selected" : "");
    let html = `<option value="general" ${sel("general")}>${esc(en ? catalog.generalItem.labelEn : catalog.generalItem.labelTr)}</option>`;

    if (catalog.discItems.length) {
      html += `<optgroup label="${esc(en ? "Disciplines" : "Disiplinler")}">`;
      catalog.discItems.forEach((item) => {
        html += `<option value="${esc(item.id)}" ${sel(item.id)}>${esc(item.label)}</option>`;
      });
      html += `</optgroup>`;
    }
    if (catalog.modItems.length) {
      html += `<optgroup label="${esc(en ? "Course Modules" : "Ders Modülleri")}">`;
      catalog.modItems.forEach((item) => {
        html += `<option value="${esc(item.id)}" ${sel(item.id)}>${esc(item.label)}</option>`;
      });
      html += `</optgroup>`;
    }
    if (catalog.monoItems.length) {
      html += `<optgroup label="${esc(en ? "Research Monographs" : "Araştırma Monografları")}">`;
      catalog.monoItems.forEach((item) => {
        html += `<option value="${esc(item.id)}" ${sel(item.id)}>${esc(item.label)}</option>`;
      });
      html += `</optgroup>`;
    }
    return html;
  }

  function renderSessionLogHtml(esc, en) {
    const store = loadStudioStore();
    const sessions = store.sessions.slice(0, 6);
    if (!sessions.length) {
      return `<div class="studio-empty-log">${esc(en ? "No completed sessions yet. Start a focus block to log progress." : "Henüz tamamlanan oturum yok. İlerleme kaydetmek için bir odak bloğu başlatın.")}</div>`;
    }
    return sessions
      .map((s) => {
        const isBreak = s.mode === "break";
        const badge = isBreak ? (en ? "BREAK" : "MOLA") : (en ? "FOCUS" : "ODAK");
        return `
          <div class="studio-session-row">
            <span class="studio-session-badge ${isBreak ? "is-break" : ""}">${esc(badge)}</span>
            <span class="studio-session-target">${esc(s.targetLabel || (en ? "General" : "Genel"))}</span>
            <span class="studio-session-meta">${esc(String(s.minutes || 0))} ${esc(en ? "m" : "dk")} · ${esc(formatTimeShort(s.ts))}</span>
          </div>`;
      })
      .join("");
  }

  function renderNoteChipsHtml(notesStore, catalog, esc, en) {
    const entries = Object.entries(notesStore.notes || {}).filter(
      ([k, v]) => k === notesUiState.activeKey || (v && typeof v.text === "string" && v.text.trim().length > 0)
    );
    if (!entries.length) {
      return `<span class="studio-chip active" data-note-select="general">${esc(en ? "General Note" : "Genel Not")}</span>`;
    }
    return entries
      .slice(0, 8)
      .map(([key, val]) => {
        const active = key === notesUiState.activeKey ? "active" : "";
        const label = (val && val.label) || resolveTargetLabel(key, catalog, en);
        return `<button type="button" class="studio-chip ${active}" data-note-select="${esc(key)}">${esc(label)}</button>`;
      })
      .join("");
  }

  // ------------------------------------------------------------------
  // SCOPED STYLES (Respects dark & light themes via styles.css tokens)
  // ------------------------------------------------------------------
  function ensureStyles() {
    if (typeof document === "undefined" || !document.head) return;
    if (document.getElementById(STYLE_ELEMENT_ID)) return;

    const style = document.createElement("style");
    style.id = STYLE_ELEMENT_ID;
    style.textContent = `
      .studio-wrap {
        max-width: 1360px;
        margin: 0 auto;
        display: flex;
        flex-direction: column;
        gap: 22px;
        padding-bottom: 32px;
      }
      .studio-hero {
        position: relative;
        display: grid;
        grid-template-columns: 1.35fr 0.85fr;
        gap: 24px;
        align-items: center;
        padding: 26px 28px;
        border-radius: var(--radius-lg);
        background:
          radial-gradient(circle at 86% 18%, var(--gold-soft), transparent 44%),
          radial-gradient(circle at 12% 84%, var(--cyan-soft), transparent 46%),
          var(--bg-obsidian);
        border: 1px solid var(--border-gold);
        box-shadow: var(--shadow-deep);
        overflow: hidden;
      }
      .studio-eyebrow {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 4px 12px;
        border-radius: 99px;
        background: var(--cyan-soft);
        border: 1px solid var(--border-cyan);
        color: var(--cyan);
        font-family: var(--font-mono);
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.05em;
      }
      .studio-title {
        font-family: var(--font-serif);
        font-size: clamp(1.6rem, 2.7vw, 2.35rem);
        line-height: 1.15;
        margin: 12px 0 8px;
        color: var(--text-primary);
      }
      .studio-title span {
        color: var(--gold);
      }
      .studio-lead {
        margin: 0 0 18px;
        color: var(--text-secondary);
        font-size: 0.94rem;
        max-width: 60ch;
      }
      .studio-kpis {
        display: grid;
        grid-template-columns: repeat(5, minmax(96px, 1fr));
        gap: 8px;
      }
      .studio-kpi {
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-md);
        padding: 10px 8px;
        text-align: center;
      }
      .studio-kpi.gold {
        border-color: var(--border-gold);
      }
      .studio-kpi.emerald {
        border-color: var(--border-emerald);
      }
      .studio-kpi-val {
        font-family: var(--font-mono);
        font-size: 1.05rem;
        font-weight: 800;
        color: var(--cyan);
        line-height: 1.2;
      }
      .studio-kpi.gold .studio-kpi-val {
        color: var(--gold);
      }
      .studio-kpi.emerald .studio-kpi-val {
        color: var(--emerald);
      }
      .studio-kpi-lbl {
        margin-top: 3px;
        font-size: 0.67rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: var(--text-muted);
      }
      .studio-hero-art {
        position: relative;
        border-radius: var(--radius-md);
        overflow: hidden;
        border: 1px solid var(--border-gold);
        box-shadow: var(--shadow-glow-gold);
        background: var(--bg-void);
        aspect-ratio: 16 / 10;
      }
      .studio-hero-art img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
      }
      .studio-hero-art-caption {
        position: absolute;
        left: 10px;
        right: 10px;
        bottom: 10px;
        padding: 7px 10px;
        border-radius: var(--radius-sm);
        background: var(--bg-glass);
        border: 1px solid var(--border-hairline);
        color: var(--text-primary);
        font-family: var(--font-mono);
        font-size: 0.72rem;
        backdrop-filter: blur(8px);
      }
      .studio-grid {
        display: grid;
        grid-template-columns: minmax(320px, 0.95fr) minmax(340px, 1.15fr);
        gap: 20px;
        align-items: start;
      }
      .studio-card {
        background: var(--bg-obsidian);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-lg);
        padding: 20px;
        box-shadow: var(--shadow-deep);
        display: flex;
        flex-direction: column;
        gap: 14px;
      }
      .studio-card-head {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
      }
      .studio-card-title {
        margin: 0;
        font-family: var(--font-serif);
        font-size: 1.18rem;
        color: var(--text-primary);
      }
      .studio-pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        align-items: center;
      }
      .studio-pill-btn {
        appearance: none;
        border: 1px solid var(--border-hairline);
        background: var(--bg-panel);
        color: var(--text-secondary);
        border-radius: 99px;
        padding: 5px 11px;
        font-size: 0.76rem;
        font-family: var(--font-mono);
        cursor: pointer;
        transition: all 0.14s ease;
      }
      .studio-pill-btn:hover {
        border-color: var(--cyan);
        color: var(--text-primary);
      }
      .studio-pill-btn.active {
        background: var(--cyan-soft);
        border-color: var(--border-cyan);
        color: var(--cyan);
        font-weight: 700;
      }
      .studio-pill-btn.gold.active {
        background: var(--gold-soft);
        border-color: var(--border-gold);
        color: var(--gold-bright);
      }
      .pomo-stage {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 14px;
        padding: 8px 0;
      }
      .pomo-ring-wrap {
        position: relative;
        width: 210px;
        height: 210px;
        display: grid;
        place-items: center;
      }
      .pomo-ring-svg {
        width: 210px;
        height: 210px;
        transform: rotate(-90deg);
      }
      .pomo-ring-track {
        fill: none;
        stroke: var(--bg-panel);
        stroke-width: 10;
      }
      .pomo-ring-progress {
        fill: none;
        stroke: var(--cyan);
        stroke-width: 10;
        stroke-linecap: round;
        transition: stroke-dashoffset 0.35s linear, stroke 0.2s ease;
      }
      .pomo-ring-progress.is-break {
        stroke: var(--emerald);
      }
      .pomo-ring-center {
        position: absolute;
        inset: 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        pointer-events: none;
      }
      .pomo-phase {
        font-family: var(--font-mono);
        font-size: 0.68rem;
        letter-spacing: 0.08em;
        color: var(--gold);
        font-weight: 700;
      }
      .pomo-phase[data-mode="break"] {
        color: var(--emerald);
      }
      .pomo-clock {
        font-family: var(--font-mono);
        font-size: 2.35rem;
        font-weight: 800;
        color: var(--text-primary);
        line-height: 1.1;
        margin-top: 2px;
      }
      .pomo-controls {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        justify-content: center;
      }
      .studio-btn {
        appearance: none;
        border: 1px solid var(--border-hairline);
        background: var(--bg-panel);
        color: var(--text-primary);
        padding: 8px 14px;
        border-radius: var(--radius-sm);
        font-size: 0.82rem;
        font-weight: 700;
        cursor: pointer;
        display: inline-flex;
        align-items: center;
        gap: 6px;
        transition: all 0.14s ease;
      }
      .studio-btn:hover {
        border-color: var(--cyan);
        background: var(--bg-panel-hover);
      }
      .studio-btn.primary {
        background: linear-gradient(135deg, #12d6df, #0ea5e9);
        color: #04101a;
        border-color: transparent;
        box-shadow: var(--shadow-glow-cyan);
      }
      .studio-btn.primary.is-running {
        background: var(--gold-soft);
        color: var(--gold-bright);
        border: 1px solid var(--border-gold);
        box-shadow: var(--shadow-glow-gold);
      }
      .studio-btn.gold {
        background: var(--gold-soft);
        border-color: var(--border-gold);
        color: var(--gold-bright);
      }
      .studio-field-label {
        display: block;
        font-size: 0.74rem;
        font-family: var(--font-mono);
        color: var(--text-muted);
        margin-bottom: 5px;
      }
      .studio-select-row {
        display: flex;
        gap: 8px;
        align-items: center;
      }
      .studio-select {
        flex: 1 1 auto;
        min-width: 0;
        background: var(--bg-void);
        color: var(--text-primary);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-sm);
        padding: 8px 10px;
        font-size: 0.82rem;
        outline: none;
      }
      .studio-select:focus {
        border-color: var(--cyan);
        box-shadow: 0 0 0 3px var(--cyan-soft);
      }
      .studio-sessions-box {
        border-top: 1px solid var(--border-hairline);
        padding-top: 12px;
        display: flex;
        flex-direction: column;
        gap: 7px;
      }
      .studio-sessions-head {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 0.76rem;
        font-family: var(--font-mono);
        color: var(--text-secondary);
      }
      .studio-session-row {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 6px 9px;
        border-radius: var(--radius-sm);
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        font-size: 0.78rem;
      }
      .studio-session-badge {
        font-family: var(--font-mono);
        font-size: 0.66rem;
        font-weight: 700;
        padding: 2px 6px;
        border-radius: 4px;
        background: var(--cyan-soft);
        color: var(--cyan);
        flex-shrink: 0;
      }
      .studio-session-badge.is-break {
        background: var(--emerald-soft);
        color: var(--emerald);
      }
      .studio-session-target {
        flex: 1 1 auto;
        min-width: 0;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
        color: var(--text-primary);
      }
      .studio-session-meta {
        font-family: var(--font-mono);
        font-size: 0.72rem;
        color: var(--text-muted);
        flex-shrink: 0;
      }
      .studio-empty-log {
        font-size: 0.8rem;
        color: var(--text-muted);
        padding: 8px 0;
      }
      .studio-chips {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
      }
      .studio-chip {
        appearance: none;
        border: 1px solid var(--border-hairline);
        background: var(--bg-panel);
        color: var(--text-secondary);
        border-radius: var(--radius-sm);
        padding: 3px 9px;
        font-size: 0.74rem;
        cursor: pointer;
        max-width: 210px;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
      .studio-chip.active {
        border-color: var(--border-gold);
        background: var(--gold-soft);
        color: var(--gold-bright);
        font-weight: 700;
      }
      .studio-notes-panes {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
      }
      .studio-notes-panes[data-view="edit"] {
        grid-template-columns: 1fr;
      }
      .studio-notes-panes[data-view="edit"] .studio-md-preview {
        display: none;
      }
      .studio-notes-panes[data-view="preview"] {
        grid-template-columns: 1fr;
      }
      .studio-notes-panes[data-view="preview"] .studio-textarea {
        display: none;
      }
      .studio-textarea {
        width: 100%;
        min-height: 290px;
        resize: vertical;
        background: var(--bg-void);
        color: var(--text-primary);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-md);
        padding: 12px;
        font-family: var(--font-mono);
        font-size: 0.83rem;
        line-height: 1.55;
        outline: none;
      }
      .studio-textarea:focus {
        border-color: var(--cyan);
        box-shadow: 0 0 0 3px var(--cyan-soft);
      }
      .studio-md-preview {
        min-height: 290px;
        max-height: 440px;
        overflow-y: auto;
        background: var(--bg-panel);
        border: 1px solid var(--border-hairline);
        border-radius: var(--radius-md);
        padding: 12px 14px;
        color: var(--text-primary);
        font-size: 0.88rem;
        line-height: 1.6;
      }
      .studio-md-preview h1,
      .studio-md-preview h2,
      .studio-md-preview h3 {
        font-family: var(--font-serif);
        margin: 0.55em 0 0.35em;
        color: var(--gold);
      }
      .studio-md-preview h1:first-child,
      .studio-md-preview h2:first-child,
      .studio-md-preview h3:first-child {
        margin-top: 0;
      }
      .studio-md-preview p {
        margin: 0.45em 0;
        color: var(--text-secondary);
      }
      .studio-md-preview ul {
        margin: 0.4em 0;
        padding-left: 1.25em;
        color: var(--text-secondary);
      }
      .studio-md-preview code {
        background: var(--code-bg);
        color: var(--cyan);
        padding: 1px 5px;
        border-radius: 4px;
        font-family: var(--font-mono);
        font-size: 0.82em;
      }
      .studio-md-preview strong {
        color: var(--text-primary);
      }
      .studio-md-empty {
        color: var(--text-muted);
        font-style: italic;
      }
      .studio-notes-foot {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 0.74rem;
        font-family: var(--font-mono);
        color: var(--text-muted);
      }
      .studio-modules-stack {
        display: flex;
        flex-direction: column;
        gap: 20px;
      }
      @media (max-width: 980px) {
        .studio-hero {
          grid-template-columns: 1fr;
        }
        .studio-kpis {
          grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));
        }
        .studio-grid {
          grid-template-columns: 1fr;
        }
        .studio-notes-panes {
          grid-template-columns: 1fr;
        }
      }
    `;
    document.head.appendChild(style);
  }

  // ------------------------------------------------------------------
  // EVENT DELEGATION (Bound once per panelEl via WeakSet)
  // ------------------------------------------------------------------
  function bindPanelEvents(panelEl) {
    if (boundPanels.has(panelEl)) return;
    boundPanels.add(panelEl);

    panelEl.addEventListener("click", (ev) => {
      const ctx = activeCtx || {};
      const en = isEn();
      const esc = getEscaper(ctx);
      const catalog = buildTargetCatalog(ctx.DATA);

      const presetBtn = ev.target.closest("[data-pomo-preset]");
      if (presetBtn) {
        setPreset(presetBtn.dataset.pomoPreset);
        return;
      }

      const modeBtn = ev.target.closest("[data-pomo-mode]");
      if (modeBtn) {
        setMode(modeBtn.dataset.pomoMode);
        return;
      }

      const actionBtn = ev.target.closest("[data-pomo-action]");
      if (actionBtn) {
        const act = actionBtn.dataset.pomoAction;
        if (act === "toggle") {
          if (timerState.running) pauseTimer();
          else startTimer();
        } else if (act === "reset") {
          resetTimer();
        } else if (act === "mute") {
          timerState.muted = !timerState.muted;
          persistTimerSettings();
          actionBtn.textContent = timerState.muted
            ? en ? "🔇 Muted" : "🔇 Sessiz"
            : en ? "🔔 Bell On" : "🔔 Zil Açık";
          actionBtn.classList.toggle("active", !timerState.muted);
        } else if (act === "open-target") {
          const item = catalog.byId[timerState.targetId];
          if (item && item.path && typeof ctx.openReader === "function") {
            ctx.openReader(item.path, item.label, item.slug || "");
          } else if (item && item.slug && typeof ctx.switchTab === "function") {
            ctx.switchTab("matrix");
          }
        } else if (act === "clear-sessions") {
          const store = loadStudioStore();
          store.sessions = [];
          saveStudioStore(store);
          updateSessionLogDom();
        }
        return;
      }

      const noteViewBtn = ev.target.closest("[data-note-view]");
      if (noteViewBtn) {
        notesUiState.viewMode = noteViewBtn.dataset.noteView;
        const panes = panelEl.querySelector("[data-notes-panes]");
        if (panes) panes.dataset.view = notesUiState.viewMode;
        panelEl.querySelectorAll("[data-note-view]").forEach((b) => {
          b.classList.toggle("active", b.dataset.noteView === notesUiState.viewMode);
        });
        return;
      }

      const noteSelectBtn = ev.target.closest("[data-note-select]");
      if (noteSelectBtn) {
        selectNoteKey(panelEl, noteSelectBtn.dataset.noteSelect, catalog, esc, en);
        return;
      }

      const noteActionBtn = ev.target.closest("[data-note-action]");
      if (noteActionBtn) {
        const act = noteActionBtn.dataset.noteAction;
        if (act === "sync-target") {
          selectNoteKey(panelEl, timerState.targetId || "general", catalog, esc, en);
        } else if (act === "export-md") {
          const notesStore = loadNotesStore();
          const entry = notesStore.notes[notesUiState.activeKey];
          const label = (entry && entry.label) || resolveTargetLabel(notesUiState.activeKey, catalog, en);
          const body = (entry && entry.text) || "";
          const mdContent = `# ${label}\n\n${body}\n`;
          const slugSafe = String(notesUiState.activeKey || "general")
            .replace(/[^a-zA-Z0-9_-]+/g, "-")
            .replace(/^-+|-+$/g, "") || "general";
          try {
            const blob = new Blob([mdContent], { type: "text/markdown;charset=utf-8" });
            const a = document.createElement("a");
            a.href = URL.createObjectURL(blob);
            a.download = `uaos-note-${slugSafe}.md`;
            a.click();
            setTimeout(() => URL.revokeObjectURL(a.href), 1000);
            notify(en ? "Markdown note exported." : "Markdown notu dışa aktarıldı.");
          } catch (_e) {
            /* ignore blob errors in restricted environments */
          }
        }
      }
    });

    panelEl.addEventListener("change", (ev) => {
      const ctx = activeCtx || {};
      const en = isEn();
      const esc = getEscaper(ctx);
      const catalog = buildTargetCatalog(ctx.DATA);

      if (ev.target.matches("[data-pomo-target]")) {
        timerState.targetId = ev.target.value || "general";
        persistTimerSettings();
        const openBtn = panelEl.querySelector("[data-pomo-action='open-target']");
        const item = catalog.byId[timerState.targetId];
        if (openBtn) {
          openBtn.disabled = !(item && item.path);
        }
        return;
      }

      if (ev.target.matches("[data-note-target]")) {
        selectNoteKey(panelEl, ev.target.value || "general", catalog, esc, en);
      }
    });

    panelEl.addEventListener("input", (ev) => {
      if (!ev.target.matches("[data-note-editor]")) return;
      const ctx = activeCtx || {};
      const en = isEn();
      const esc = getEscaper(ctx);
      const catalog = buildTargetCatalog(ctx.DATA);
      const text = ev.target.value || "";

      const notesStore = loadNotesStore();
      notesStore.activeKey = notesUiState.activeKey;
      notesStore.notes[notesUiState.activeKey] = {
        text,
        updatedAt: Date.now(),
        label: resolveTargetLabel(notesUiState.activeKey, catalog, en),
      };
      saveNotesStore(notesStore);

      const previewEl = panelEl.querySelector("[data-note-preview]");
      if (previewEl) {
        previewEl.innerHTML = renderSafeMarkdown(text, esc);
      }
      const statEl = panelEl.querySelector("[data-note-stats]");
      if (statEl) {
        const words = text.trim() ? text.trim().split(/\s+/).length : 0;
        statEl.textContent = `${words} ${en ? "words" : "kelime"} · ${text.length} ${en ? "chars" : "karakter"}`;
      }
      const chipsEl = panelEl.querySelector("[data-note-chips]");
      if (chipsEl) {
        chipsEl.innerHTML = renderNoteChipsHtml(notesStore, catalog, esc, en);
      }
      updateKpiDom();
    });
  }

  function selectNoteKey(panelEl, key, catalog, esc, en) {
    notesUiState.activeKey = key || "general";
    const notesStore = loadNotesStore();
    notesStore.activeKey = notesUiState.activeKey;
    saveNotesStore(notesStore);

    const entry = notesStore.notes[notesUiState.activeKey];
    const text = entry && typeof entry.text === "string" ? entry.text : "";

    const selectEl = panelEl.querySelector("[data-note-target]");
    if (selectEl && selectEl.value !== notesUiState.activeKey) {
      selectEl.value = notesUiState.activeKey;
    }
    const editorEl = panelEl.querySelector("[data-note-editor]");
    if (editorEl) {
      editorEl.value = text;
    }
    const previewEl = panelEl.querySelector("[data-note-preview]");
    if (previewEl) {
      previewEl.innerHTML = renderSafeMarkdown(text, esc);
    }
    const statEl = panelEl.querySelector("[data-note-stats]");
    if (statEl) {
      const words = text.trim() ? text.trim().split(/\s+/).length : 0;
      statEl.textContent = `${words} ${en ? "words" : "kelime"} · ${text.length} ${en ? "chars" : "karakter"}`;
    }
    const chipsEl = panelEl.querySelector("[data-note-chips]");
    if (chipsEl) {
      chipsEl.innerHTML = renderNoteChipsHtml(notesStore, catalog, esc, en);
    }
  }

  // ------------------------------------------------------------------
  // PUBLIC RENDER ENTRYPOINT
  // ------------------------------------------------------------------
  function render(panelEl, ctx) {
    if (!panelEl) return;
    activePanelEl = panelEl;
    activeCtx = ctx || {};

    ensureStyles();

    const en = isEn();
    const esc = getEscaper(activeCtx);
    const catalog = buildTargetCatalog(activeCtx.DATA);
    const metrics = computeMetrics(activeCtx);
    const notesStore = loadNotesStore();
    const activeNoteKey = notesUiState.activeKey || notesStore.activeKey || "general";
    notesUiState.activeKey = activeNoteKey;
    const activeNoteText =
      notesStore.notes[activeNoteKey] && typeof notesStore.notes[activeNoteKey].text === "string"
        ? notesStore.notes[activeNoteKey].text
        : "";
    const noteWords = activeNoteText.trim() ? activeNoteText.trim().split(/\s+/).length : 0;

    const ratio =
      timerState.totalSeconds > 0
        ? Math.max(0, Math.min(1, timerState.remainingSeconds / timerState.totalSeconds))
        : 0;
    const dashOffset = (RING_CIRCUMFERENCE * (1 - ratio)).toFixed(2);
    const targetItem = catalog.byId[timerState.targetId];
    const hasReaderTarget = Boolean(targetItem && targetItem.path);

    panelEl.innerHTML = `
      <div class="studio-wrap">
        <!-- 1. STUDIO HERO BANNER -->
        <section class="studio-hero">
          <div>
            <span class="studio-eyebrow">UAOS v5.5 • ${esc(en ? "DEEP WORK & ACTIVE RECALL SANCTUARY" : "DERİN ÇALIŞMA VE AKTİF HATIRLAMA STÜDYOSU")}</span>
            <h2 class="studio-title">
              ${en ? "Academic Study <span>Studio</span>" : "Akademik Çalışma <span>Stüdyosu</span>"}
            </h2>
            <p class="studio-lead">
              ${esc(
                en
                  ? "Orchestrate ultradian deep-work cycles, bind persistent Markdown research notes to any discipline, and sharpen recall inside one offline-ready observatory."
                  : "Ultradiyen derin çalışma döngülerini yönetin, kalıcı Markdown araştırma notlarını istediğiniz disipline bağlayın ve aktif hatırlama pratiğini tek çevrimdışı stüdyoda birleştirin."
              )}
            </p>
            <div class="studio-kpis">
              <div class="studio-kpi">
                <div class="studio-kpi-val" data-studio-kpi="focus">${esc(String(metrics.todayMinutes))} ${esc(en ? "min" : "dk")}</div>
                <div class="studio-kpi-lbl">${esc(en ? "Today Focus" : "Bugün Odak")}</div>
              </div>
              <div class="studio-kpi gold">
                <div class="studio-kpi-val" data-studio-kpi="pomodoros">${esc(String(metrics.totalPomodoros))}</div>
                <div class="studio-kpi-lbl">${esc(en ? "Pomodoros" : "Pomodoro")}</div>
              </div>
              <div class="studio-kpi emerald">
                <div class="studio-kpi-val" data-studio-kpi="streak">${esc(String(metrics.streakDays))} ${esc(en ? "d" : "g")}</div>
                <div class="studio-kpi-lbl">${esc(en ? "Streak" : "Seri Gün")}</div>
              </div>
              <div class="studio-kpi">
                <div class="studio-kpi-val" data-studio-kpi="recall">${esc(`${metrics.completedCount}/${metrics.totalCurriculum} (${metrics.recallPct}%)`)}</div>
                <div class="studio-kpi-lbl">${esc(en ? "Active Recall" : "Aktif İlerleme")}</div>
              </div>
              <div class="studio-kpi gold">
                <div class="studio-kpi-val" data-studio-kpi="notes">${esc(String(metrics.totalNotes))}</div>
                <div class="studio-kpi-lbl">${esc(en ? "Study Notes" : "Çalışma Notu")}</div>
              </div>
            </div>
          </div>
          <div class="studio-hero-art">
            <img src="./assets/uaos_study_sanctuary.png" alt="${esc(en ? "Academic Study Studio Sanctuary" : "Akademik Çalışma Stüdyosu")}" loading="lazy" onerror="this.style.display='none'" />
            <div class="studio-hero-art-caption">
              ✦ ${esc(en ? "Obsidian Sanctuary · Offline-Ready Chronometer & Notes" : "Obsidyen Stüdyo · Çevrimdışı Kronometre & Notlar")}
            </div>
          </div>
        </section>

        <!-- 2. POMODORO & STUDY NOTES WORKBENCH -->
        <div class="studio-grid">
          <!-- POMODORO & DEEP WORK CHRONOMETER -->
          <section class="studio-card">
            <div class="studio-card-head">
              <h3 class="studio-card-title">⏱️ ${esc(en ? "Deep Work Chronometer" : "Derin Çalışma Kronometresi")}</h3>
              <div class="studio-pill-row">
                <button type="button" class="studio-pill-btn ${timerState.mode === "focus" ? "active" : ""}" data-pomo-mode="focus">${esc(en ? "Focus" : "Odak")}</button>
                <button type="button" class="studio-pill-btn ${timerState.mode === "break" ? "active" : ""}" data-pomo-mode="break">${esc(en ? "Break" : "Mola")}</button>
                <button type="button" class="studio-pill-btn gold ${!timerState.muted ? "active" : ""}" data-pomo-action="mute">
                  ${timerState.muted ? (en ? "🔇 Muted" : "🔇 Sessiz") : (en ? "🔔 Bell On" : "🔔 Zil Açık")}
                </button>
              </div>
            </div>

            <div class="studio-pill-row">
              ${PRESETS.map(
                (p) => `<button type="button" class="studio-pill-btn ${timerState.presetId === p.id ? "active" : ""}" data-pomo-preset="${esc(p.id)}">${esc(en ? p.labelEn : p.labelTr)}</button>`
              ).join("")}
            </div>

            <div class="pomo-stage">
              <div class="pomo-ring-wrap">
                <svg class="pomo-ring-svg" viewBox="0 0 220 220" aria-hidden="true">
                  <circle class="pomo-ring-track" cx="110" cy="110" r="${RING_RADIUS}"></circle>
                  <circle
                    class="pomo-ring-progress ${timerState.mode === "break" ? "is-break" : ""}"
                    cx="110"
                    cy="110"
                    r="${RING_RADIUS}"
                    style="stroke-dasharray:${RING_CIRCUMFERENCE.toFixed(2)}; stroke-dashoffset:${dashOffset};"
                  ></circle>
                </svg>
                <div class="pomo-ring-center">
                  <span class="pomo-phase" data-studio-phase data-mode="${esc(timerState.mode)}">
                    ${esc(timerState.mode === "break" ? (en ? "REST & CONSOLIDATE" : "MOLA & PEKİŞTİRME") : (en ? "DEEP FOCUS" : "DERİN ODAK"))}
                  </span>
                  <span class="pomo-clock" data-studio-clock>${esc(formatClock(timerState.remainingSeconds))}</span>
                </div>
              </div>

              <div class="pomo-controls">
                <button type="button" class="studio-btn primary ${timerState.running ? "is-running" : ""}" data-pomo-action="toggle">
                  ${timerState.running ? (en ? "⏸ Pause" : "⏸ Duraklat") : (en ? "▶ Start" : "▶ Başlat")}
                </button>
                <button type="button" class="studio-btn" data-pomo-action="reset">
                  ↺ ${esc(en ? "Reset" : "Sıfırla")}
                </button>
              </div>
            </div>

            <div>
              <label class="studio-field-label" for="studio-focus-target">${esc(en ? "Focus Target (Discipline / Module)" : "Odak Hedefi (Disiplin / Modül)")}</label>
              <div class="studio-select-row">
                <select id="studio-focus-target" class="studio-select" data-pomo-target>
                  ${renderTargetOptionsHtml(catalog, timerState.targetId, esc, en)}
                </select>
                <button type="button" class="studio-btn gold" data-pomo-action="open-target" ${hasReaderTarget ? "" : "disabled"} title="${esc(en ? "Open Target in Reader" : "Hedefi Okuyucuda Aç")}">
                  📖 ${esc(en ? "Read" : "Oku")}
                </button>
              </div>
            </div>

            <div class="studio-sessions-box">
              <div class="studio-sessions-head">
                <span>${esc(en ? "Recent Focus Log" : "Son Odak Kayıtları")}</span>
                <button type="button" class="studio-pill-btn" data-pomo-action="clear-sessions">${esc(en ? "Clear" : "Temizle")}</button>
              </div>
              <div data-studio-sessions>
                ${renderSessionLogHtml(esc, en)}
              </div>
            </div>
          </section>

          <!-- 3. PERSONAL STUDY NOTES & MARKDOWN SCRATCHPAD -->
          <section class="studio-card">
            <div class="studio-card-head">
              <h3 class="studio-card-title">📝 ${esc(en ? "Study Notes & Markdown Scratchpad" : "Çalışma Notları & Markdown Defteri")}</h3>
              <div class="studio-pill-row">
                <button type="button" class="studio-pill-btn ${notesUiState.viewMode === "edit" ? "active" : ""}" data-note-view="edit">${esc(en ? "Edit" : "Düzenle")}</button>
                <button type="button" class="studio-pill-btn ${notesUiState.viewMode === "split" ? "active" : ""}" data-note-view="split">${esc(en ? "Split" : "İkili")}</button>
                <button type="button" class="studio-pill-btn ${notesUiState.viewMode === "preview" ? "active" : ""}" data-note-view="preview">${esc(en ? "Preview" : "Önizleme")}</button>
                <button type="button" class="studio-btn gold" data-note-action="export-md">⬇ .md</button>
              </div>
            </div>

            <div>
              <label class="studio-field-label" for="studio-note-target">${esc(en ? "Bound Discipline / Module Note" : "Bağlı Disiplin / Modül Notu")}</label>
              <div class="studio-select-row">
                <select id="studio-note-target" class="studio-select" data-note-target>
                  ${renderTargetOptionsHtml(catalog, activeNoteKey, esc, en)}
                </select>
                <button type="button" class="studio-btn" data-note-action="sync-target" title="${esc(en ? "Match Focus Target" : "Odak Hedefiyle Eşle")}">
                  🎯 ${esc(en ? "Sync" : "Eşle")}
                </button>
              </div>
            </div>

            <div class="studio-chips" data-note-chips>
              ${renderNoteChipsHtml(notesStore, catalog, esc, en)}
            </div>

            <div class="studio-notes-panes" data-notes-panes data-view="${esc(notesUiState.viewMode)}">
              <textarea
                class="studio-textarea"
                data-note-editor
                placeholder="${esc(en ? "# Key Insights\n- First principles summary\n- **Bold** synthesis & `code` formula" : "# Temel Çıkarımlar\n- İlk ilkeler özeti\n- **Vurgulu** sentez ve `kod` formülü")}"
              >${esc(activeNoteText)}</textarea>
              <div class="studio-md-preview" data-note-preview>
                ${renderSafeMarkdown(activeNoteText, esc)}
              </div>
            </div>

            <div class="studio-notes-foot">
              <span data-note-stats>${esc(`${noteWords} ${en ? "words" : "kelime"} · ${activeNoteText.length} ${en ? "chars" : "karakter"}`)}</span>
              <span>${esc(en ? "Auto-saved to localStorage (uaos_studio_notes_v1)" : "Yerel depoya otomatik kaydedilir (uaos_studio_notes_v1)")}</span>
            </div>
          </section>
        </div>

        <!-- 4. MOUNT POINTS FOR SIBLING MODULES -->
        <div class="studio-modules-stack">
          <div id="studio-quiz-mount"></div>
          <div id="studio-comparator-mount"></div>
        </div>
      </div>
    `;

    bindPanelEvents(panelEl);

    const quizMount = panelEl.querySelector("#studio-quiz-mount");
    if (quizMount && window.UAOSQuizArena && typeof window.UAOSQuizArena.render === "function") {
      try {
        window.UAOSQuizArena.render(quizMount, activeCtx);
      } catch (_e) {
        /* isolate sibling module failure */
      }
    }

    const compMount = panelEl.querySelector("#studio-comparator-mount");
    if (compMount && window.UAOSComparator && typeof window.UAOSComparator.render === "function") {
      try {
        window.UAOSComparator.render(compMount, activeCtx);
      } catch (_e) {
        /* isolate sibling module failure */
      }
    }
  }

  window.UAOSStudyStudio = {
    render,
  };
})();
