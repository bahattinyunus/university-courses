/* ==========================================================================
   UAOS v5.5 — UX Polish Module (Toasts, Shortcuts, Hash Sync, Back-to-Top)
   Zero-dependency ES6+ offline-ready IIFE module exporting window.UAOSUX
   ========================================================================== */
(function (global) {
  "use strict";

  const TAB_ORDER = [
    "showcase",
    "graph",
    "matrix",
    "modules",
    "monographs",
    "tracks",
    "studio",
  ];
  const VALID_TABS = new Set(TAB_ORDER);
  const TOAST_DURATION_MS = 3200;
  const MAX_TOASTS = 4;
  const SCROLL_THRESHOLD_PX = 360;

  let apiRef = Object.create(null);
  let initialized = false;
  let tabObserver = null;
  let lastSyncedTab = null;

  // ------------------------------------------------------------------
  // UTILITIES
  // ------------------------------------------------------------------
  function escapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function isEnglish() {
    if (apiRef && apiRef.state && typeof apiRef.state.lang === "string") {
      return apiRef.state.lang === "en";
    }
    return document.documentElement.getAttribute("lang") === "en";
  }

  function isEditableTarget(target) {
    if (!target || target.nodeType !== 1) return false;
    const tag = target.tagName;
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return true;
    if (target.isContentEditable) return true;
    const editableAncestor = target.closest && target.closest("[contenteditable]");
    if (editableAncestor) {
      const attr = editableAncestor.getAttribute("contenteditable");
      return attr === "" || attr === "true" || attr === "plaintext-only";
    }
    return false;
  }

  function collectValidTabs() {
    const tabs = new Set(VALID_TABS);
    document.querySelectorAll(".tab-btn[data-tab]").forEach((btn) => {
      if (btn.dataset.tab) tabs.add(btn.dataset.tab);
    });
    return tabs;
  }

  function getActiveTab() {
    if (apiRef && apiRef.state && typeof apiRef.state.activeTab === "string") {
      return apiRef.state.activeTab;
    }
    const activeBtn = document.querySelector(".tab-btn.active[data-tab]");
    if (activeBtn) return activeBtn.dataset.tab;
    const activePanel = document.querySelector(".view-panel.active");
    if (activePanel && activePanel.id && activePanel.id.startsWith("panel-")) {
      return activePanel.id.slice("panel-".length);
    }
    return "showcase";
  }

  // ------------------------------------------------------------------
  // SCOPED STYLES (Respects [data-theme="dark"] & [data-theme="light"])
  // ------------------------------------------------------------------
  function ensureStyles() {
    if (!document.head || document.getElementById("uaos-ux-polish-styles")) return;
    const style = document.createElement("style");
    style.id = "uaos-ux-polish-styles";
    style.textContent = `
      .uaos-toast-stack {
        position: fixed;
        right: 20px;
        bottom: 22px;
        z-index: 260;
        display: flex;
        flex-direction: column;
        gap: 10px;
        max-width: min(380px, calc(100vw - 32px));
        pointer-events: none;
      }
      .uaos-toast {
        pointer-events: auto;
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        gap: 12px;
        padding: 12px 15px;
        border-radius: var(--radius-md, 10px);
        background: var(--bg-glass, rgba(10, 16, 30, 0.92));
        color: var(--text-primary, #eef2ff);
        border: 1px solid var(--border-cyan, rgba(18, 214, 223, 0.30));
        box-shadow: var(--shadow-deep, 0 20px 54px rgba(2, 6, 18, 0.72));
        font-family: var(--font-sans, sans-serif);
        font-size: 0.84rem;
        line-height: 1.45;
        cursor: pointer;
        animation: uaos-toast-in 0.22s cubic-bezier(0.22, 1, 0.36, 1) forwards;
        transition: opacity 0.22s ease, transform 0.22s ease, border-color 0.15s ease;
      }
      .uaos-toast.success {
        border-color: var(--border-emerald, rgba(52, 211, 153, 0.36));
      }
      .uaos-toast.info {
        border-color: var(--border-cyan, rgba(18, 214, 223, 0.30));
      }
      .uaos-toast.warn {
        border-color: var(--border-gold, rgba(212, 175, 55, 0.36));
      }
      .uaos-toast.is-leaving {
        opacity: 0 !important;
        transform: translateY(6px) scale(0.97) !important;
        animation: none;
      }
      .uaos-toast-lead {
        display: flex;
        align-items: flex-start;
        gap: 10px;
        flex: 1;
      }
      .uaos-toast-icon {
        flex-shrink: 0;
        width: 20px;
        height: 20px;
        border-radius: 99px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-family: var(--font-mono, monospace);
        font-size: 0.74rem;
        font-weight: 700;
        background: var(--cyan-soft, rgba(18, 214, 223, 0.14));
        color: var(--cyan, #12d6df);
      }
      .uaos-toast.success .uaos-toast-icon {
        background: var(--emerald-soft, rgba(52, 211, 153, 0.14));
        color: var(--emerald, #34d399);
      }
      .uaos-toast.warn .uaos-toast-icon {
        background: var(--gold-soft, rgba(212, 175, 55, 0.16));
        color: var(--gold, #d4af37);
      }
      .uaos-toast-msg {
        flex: 1;
        word-break: break-word;
      }
      @keyframes uaos-toast-in {
        from { opacity: 0; transform: translateY(10px) scale(0.98); }
        to { opacity: 1; transform: translateY(0) scale(1); }
      }

      .shortcuts-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        padding-bottom: 12px;
        border-bottom: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.15));
      }
      .shortcuts-title {
        margin: 0;
        font-family: var(--font-serif, Georgia, serif);
        font-size: 1.12rem;
        color: var(--text-primary, #eef2ff);
      }
      .shortcuts-kicker {
        font-family: var(--font-mono, monospace);
        font-size: 0.68rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--gold, #d4af37);
        margin-bottom: 2px;
      }
      .shortcuts-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
        gap: 10px;
        margin-top: 14px;
      }
      .shortcut-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        padding: 9px 12px;
        border-radius: var(--radius-sm, 6px);
        background: var(--bg-panel, #131d33);
        border: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.15));
        font-size: 0.82rem;
        color: var(--text-secondary, #a5b4d0);
      }
      .shortcut-label {
        color: var(--text-primary, #eef2ff);
        font-weight: 600;
      }
      .shortcut-sub {
        display: block;
        font-size: 0.72rem;
        color: var(--text-muted, #6f80a1);
        margin-top: 2px;
      }
      .shortcut-keys {
        display: inline-flex;
        align-items: center;
        gap: 4px;
        flex-shrink: 0;
        font-family: var(--font-mono, monospace);
        font-size: 0.75rem;
      }
      .shortcut-keys kbd {
        font-family: var(--font-mono, monospace);
        font-size: 0.73rem;
        font-weight: 700;
        padding: 2px 7px;
        border-radius: 5px;
        background: var(--bg-obsidian, #0d1424);
        border: 1px solid var(--border-cyan, rgba(18, 214, 223, 0.30));
        color: var(--cyan, #12d6df);
      }
      .shortcuts-foot {
        margin-top: 14px;
        padding-top: 10px;
        border-top: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.15));
        font-size: 0.74rem;
        color: var(--text-muted, #6f80a1);
        display: flex;
        justify-content: space-between;
        gap: 10px;
      }

      #back-to-top {
        position: fixed;
        right: 22px;
        bottom: 24px;
        z-index: 90;
        width: 42px;
        height: 42px;
        border-radius: 999px;
        border: 1px solid var(--border-cyan, rgba(18, 214, 223, 0.30));
        background: var(--bg-glass, rgba(10, 16, 30, 0.86));
        color: var(--cyan, #12d6df);
        box-shadow: var(--shadow-deep, 0 20px 54px rgba(2, 6, 18, 0.72));
        font-family: var(--font-mono, monospace);
        font-size: 1rem;
        font-weight: 700;
        cursor: pointer;
        display: inline-flex;
        align-items: center;
        justify-content: center;
      }

      @media print {
        #shortcuts-modal,
        #back-to-top,
        .uaos-toast-stack {
          display: none !important;
        }
      }
    `;
    document.head.insertBefore(style, document.head.firstChild);
  }

  // ------------------------------------------------------------------
  // 1. TOAST NOTIFICATION STACK
  // ------------------------------------------------------------------
  function ensureToastStack() {
    let stack = document.querySelector(".uaos-toast-stack");
    if (!stack && document.body) {
      stack = document.createElement("div");
      stack.className = "uaos-toast-stack";
      stack.setAttribute("role", "status");
      stack.setAttribute("aria-live", "polite");
      stack.setAttribute("aria-atomic", "false");
      document.body.appendChild(stack);
    }
    return stack;
  }

  function dismissToast(el) {
    if (!el || el.dataset.uaosDismissing === "1") return;
    el.dataset.uaosDismissing = "1";
    if (el._uaosTimer) {
      clearTimeout(el._uaosTimer);
      el._uaosTimer = null;
    }
    el.classList.add("is-leaving");
    setTimeout(() => {
      if (el.parentNode) el.parentNode.removeChild(el);
    }, 220);
  }

  function toast(msg, kind) {
    if (typeof document === "undefined" || !document.body) return null;
    ensureStyles();
    const stack = ensureToastStack();
    if (!stack) return null;

    const normalizedKind = kind === "success" || kind === "warn" ? kind : "info";
    const iconMap = {
      info: "ℹ",
      success: "✓",
      warn: "⚠",
    };

    while (stack.children.length >= MAX_TOASTS) {
      const oldest = stack.firstElementChild;
      if (!oldest) break;
      if (oldest._uaosTimer) clearTimeout(oldest._uaosTimer);
      stack.removeChild(oldest);
    }

    const item = document.createElement("div");
    item.className = `uaos-toast ${normalizedKind}`;
    item.setAttribute("role", "status");
    item.setAttribute(
      "title",
      isEnglish() ? "Click to dismiss" : "Kapatmak için tıklayın"
    );
    item.innerHTML =
      `<div class="uaos-toast-lead">` +
      `<span class="uaos-toast-icon" aria-hidden="true">${iconMap[normalizedKind]}</span>` +
      `<span class="uaos-toast-msg">${escapeHtml(msg)}</span>` +
      `</div>`;

    item.addEventListener("click", () => dismissToast(item));
    item._uaosTimer = setTimeout(() => dismissToast(item), TOAST_DURATION_MS);

    stack.appendChild(item);
    return item;
  }

  // ------------------------------------------------------------------
  // 2. KEYBOARD SHORTCUTS MODAL (#shortcuts-modal)
  // ------------------------------------------------------------------
  function getShortcutRows(en) {
    return [
      {
        keys: ["1", "–", "7"],
        label: en ? "Switch Primary Views" : "Ana Sekmeler Arası Geçiş",
        sub: en
          ? "Showcase, Knowledge Graph, Matrix, Modules, Monographs, Tracks, Studio"
          : "Vitrin, Bilgi Grafiği, Matris, Modüller, Monograflar, Rotalar, Stüdyo",
      },
      {
        keys: ["Ctrl / ⌘", "+", "K", "/", "/"],
        label: en ? "Open Command Palette / Search" : "Komut Paletini / Aramayı Aç",
        sub: en
          ? "Instant fuzzy jump across disciplines, modules, and monographs"
          : "Disiplin, modül ve monograflar arasında anlık arama",
      },
      {
        keys: ["T"],
        label: en ? "Toggle Dark / Light Theme" : "Koyu / Açık Tema Değiştir",
        sub: en ? "Obsidian Observatory ↔ Ivory Parchment" : "Obsidyen Gözlemevi ↔ Fildişi Parşömen",
      },
      {
        keys: ["L"],
        label: en ? "Toggle Language (TR / EN)" : "Dil Değiştir (TR / EN)",
        sub: en ? "Switch interface strings seamlessly" : "Arayüz dilini anında değiştir",
      },
      {
        keys: ["?"],
        label: en ? "Keyboard Shortcuts" : "Klavye Kısayolları",
        sub: en ? "Open or close this cheat-sheet" : "Bu kısayol rehberini aç veya kapat",
      },
      {
        keys: ["Esc"],
        label: en ? "Close Modals & Drawers" : "Modalları ve Çekmeceyi Kapat",
        sub: en ? "Dismiss active dialog, reader, or inspector" : "Açık pencere, okuyucu veya müfettişi kapat",
      },
    ];
  }

  function renderKeysHtml(keys) {
    return keys
      .map((token) => {
        if (token === "–" || token === "+" || token === "/") {
          return `<span>${escapeHtml(token)}</span>`;
        }
        return `<kbd>${escapeHtml(token)}</kbd>`;
      })
      .join("");
  }

  function renderShortcutsModalContent(modal) {
    if (!modal) return;
    const en = isEnglish();
    const rows = getShortcutRows(en);
    const titleText = en ? "Keyboard Shortcuts" : "Klavye Kısayolları";
    const kickerText = en ? "UAOS v5.5 Navigation" : "UAOS v5.5 Gezinme";
    const closeLabel = en ? "Close (Esc)" : "Kapat (Esc)";
    const footLeft = en
      ? "Shortcuts pause automatically while typing in inputs."
      : "Metin alanlarına yazarken kısayollar otomatik duraklatılır.";
    const footRight = "Esc";

    const rowsHtml = rows
      .map(
        (r) =>
          `<div class="shortcut-row">` +
          `<div><div class="shortcut-label">${escapeHtml(r.label)}</div>` +
          `<span class="shortcut-sub">${escapeHtml(r.sub)}</span></div>` +
          `<div class="shortcut-keys">${renderKeysHtml(r.keys)}</div>` +
          `</div>`
      )
      .join("");

    modal.innerHTML =
      `<div class="shortcuts-dialog">` +
      `<header class="shortcuts-head">` +
      `<div>` +
      `<div class="shortcuts-kicker">${escapeHtml(kickerText)}</div>` +
      `<h2 id="shortcuts-title" class="shortcuts-title">${escapeHtml(titleText)}</h2>` +
      `</div>` +
      `<button id="shortcuts-close" class="icon-btn" type="button" title="${escapeHtml(closeLabel)}" aria-label="${escapeHtml(closeLabel)}">✕</button>` +
      `</header>` +
      `<div class="shortcuts-grid">${rowsHtml}</div>` +
      `<footer class="shortcuts-foot">` +
      `<span>${escapeHtml(footLeft)}</span>` +
      `<span class="shortcut-keys"><kbd>${escapeHtml(footRight)}</kbd> ${escapeHtml(en ? "Close" : "Kapat")}</span>` +
      `</footer>` +
      `</div>`;
  }

  function ensureShortcutsModal() {
    let modal = document.getElementById("shortcuts-modal");
    if (!modal && document.body) {
      modal = document.createElement("div");
      modal.id = "shortcuts-modal";
      modal.className = "modal-backdrop hidden";
      modal.setAttribute("role", "dialog");
      modal.setAttribute("aria-modal", "true");
      modal.setAttribute("aria-labelledby", "shortcuts-title");
      document.body.appendChild(modal);
    }
    if (!modal) return null;

    const isEmpty = !modal.innerHTML.trim();
    const isManaged = modal.dataset.uaosManaged === "1";
    const hasCustomContent = !isEmpty && !isManaged && Boolean(modal.querySelector("#shortcuts-close"));

    if (isEmpty || isManaged || !hasCustomContent) {
      modal.dataset.uaosManaged = "1";
      renderShortcutsModalContent(modal);
    }
    return modal;
  }

  function isShortcutsOpen() {
    const modal = document.getElementById("shortcuts-modal");
    return Boolean(modal && !modal.classList.contains("hidden"));
  }

  function openShortcutsModal() {
    ensureStyles();
    const modal = ensureShortcutsModal();
    if (!modal) return;
    if (modal.dataset.uaosManaged === "1") {
      renderShortcutsModalContent(modal);
    }
    if (typeof apiRef.openShortcuts === "function") {
      try {
        apiRef.openShortcuts();
      } catch (_e) {
        /* ignore optional callback error */
      }
    }
    modal.classList.remove("hidden");
    const closeBtn = document.getElementById("shortcuts-close");
    if (closeBtn && typeof closeBtn.focus === "function") {
      closeBtn.focus();
    }
  }

  function closeShortcutsModal() {
    const modal = document.getElementById("shortcuts-modal");
    if (modal) modal.classList.add("hidden");
  }

  // ------------------------------------------------------------------
  // 3. URL HASH DEEP-LINKING & TAB SYNC
  // ------------------------------------------------------------------
  function parseTabFromHash(hashStr) {
    if (!hashStr) return null;
    const raw = String(hashStr).replace(/^#/, "").trim();
    if (!raw) return null;

    let candidate = null;
    if (raw.includes("=")) {
      const params = new URLSearchParams(raw);
      candidate = params.get("tab");
    } else {
      candidate = raw;
    }

    if (!candidate) return null;
    const valid = collectValidTabs();
    return valid.has(candidate) ? candidate : null;
  }

  function syncHashToTab(tabName) {
    if (!tabName || !collectValidTabs().has(tabName)) return;
    const targetHash = `#tab=${tabName}`;
    if (lastSyncedTab === tabName && global.location && global.location.hash === targetHash) {
      return;
    }
    lastSyncedTab = tabName;
    if (global.location && global.location.hash !== targetHash && global.history && typeof global.history.replaceState === "function") {
      try {
        global.history.replaceState(null, "", targetHash);
      } catch (_e) {
        /* ignore restricted history origins */
      }
    }
  }

  function applyHashTab() {
    if (!global.location) return;
    const tab = parseTabFromHash(global.location.hash);
    if (!tab) return;
    if (typeof apiRef.switchTab === "function") {
      apiRef.switchTab(tab);
    }
    lastSyncedTab = tab;
    updateBackToTop();
  }

  function observeTabChanges() {
    if (tabObserver) {
      tabObserver.disconnect();
      tabObserver = null;
    }
    if (typeof MutationObserver === "undefined") return;
    const tabsNav = document.querySelector(".tabs");
    const stage = document.querySelector(".stage");
    const observeTarget = tabsNav || stage;
    if (!observeTarget) return;

    tabObserver = new MutationObserver(() => {
      const active = getActiveTab();
      if (active && active !== lastSyncedTab) {
        syncHashToTab(active);
        updateBackToTop();
      }
    });
    tabObserver.observe(observeTarget, {
      subtree: true,
      attributes: true,
      attributeFilter: ["class"],
    });
  }

  // ------------------------------------------------------------------
  // 4. BACK-TO-TOP FLOATING BUTTON (#back-to-top)
  // ------------------------------------------------------------------
  function getBackToTopLabel() {
    return isEnglish() ? "Back to top" : "Yukarı çık";
  }

  function ensureBackToTop() {
    let btn = document.getElementById("back-to-top");
    if (!btn && document.body) {
      btn = document.createElement("button");
      btn.id = "back-to-top";
      btn.className = "uaos-back-to-top hidden";
      btn.type = "button";
      btn.textContent = "↑";
      document.body.appendChild(btn);
    }
    if (btn) {
      const label = getBackToTopLabel();
      btn.setAttribute("aria-label", label);
      btn.setAttribute("title", label);
    }
    return btn;
  }

  function getScrollOffset() {
    const winScroll =
      global.scrollY ||
      (document.documentElement && document.documentElement.scrollTop) ||
      (document.body && document.body.scrollTop) ||
      0;
    const activePanel = document.querySelector(".view-panel.active");
    const panelScroll = activePanel ? activePanel.scrollTop || 0 : 0;
    return Math.max(winScroll, panelScroll);
  }

  function updateBackToTop() {
    const btn = document.getElementById("back-to-top");
    if (!btn) return;
    const activeTab = getActiveTab();
    const shouldShow = activeTab !== "graph" && getScrollOffset() > SCROLL_THRESHOLD_PX;
    btn.classList.toggle("hidden", !shouldShow);
  }

  function scrollToTopSmooth() {
    const activePanel = document.querySelector(".view-panel.active");
    if (activePanel && activePanel.scrollTop > 0 && typeof activePanel.scrollTo === "function") {
      activePanel.scrollTo({ top: 0, behavior: "smooth" });
    }
    if (typeof global.scrollTo === "function") {
      global.scrollTo({ top: 0, behavior: "smooth" });
    }
  }

  // ------------------------------------------------------------------
  // 5. GLOBAL KEYBOARD SHORTCUTS & DOM EVENT WIRING
  // ------------------------------------------------------------------
  function hasOtherOpenModal() {
    const openModals = document.querySelectorAll(".modal-backdrop:not(.hidden)");
    for (let i = 0; i < openModals.length; i += 1) {
      if (openModals[i].id !== "shortcuts-modal") return true;
    }
    return Boolean(apiRef && apiRef.state && apiRef.state.cmdOpen);
  }

  function handleKeydown(ev) {
    if (ev.defaultPrevented) return;
    if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
    if (isEditableTarget(ev.target)) return;

    if (ev.key === "Escape") {
      if (isShortcutsOpen()) {
        ev.preventDefault();
        closeShortcutsModal();
        return;
      }
      return;
    }

    if (hasOtherOpenModal()) return;

    if (ev.key === "?") {
      ev.preventDefault();
      if (isShortcutsOpen()) {
        closeShortcutsModal();
      } else {
        openShortcutsModal();
      }
      return;
    }

    if (isShortcutsOpen()) return;

    if (ev.key >= "1" && ev.key <= "7") {
      const idx = Number(ev.key) - 1;
      const targetTab = TAB_ORDER[idx];
      if (targetTab) {
        ev.preventDefault();
        if (typeof apiRef.switchTab === "function") {
          apiRef.switchTab(targetTab);
        }
        syncHashToTab(targetTab);
        updateBackToTop();
      }
      return;
    }

    const lower = ev.key.toLowerCase();
    if (lower === "t") {
      ev.preventDefault();
      if (typeof apiRef.toggleTheme === "function") {
        apiRef.toggleTheme();
        const theme =
          (apiRef.state && apiRef.state.theme) ||
          document.documentElement.getAttribute("data-theme") ||
          "dark";
        const msg = isEnglish()
          ? `Theme: ${theme === "light" ? "Light" : "Dark"}`
          : `Tema: ${theme === "light" ? "Açık" : "Koyu"}`;
        toast(msg, "info");
      }
      return;
    }

    if (lower === "l") {
      ev.preventDefault();
      if (typeof apiRef.toggleLang === "function") {
        apiRef.toggleLang();
        if (isShortcutsOpen()) {
          const modal = document.getElementById("shortcuts-modal");
          if (modal && modal.dataset.uaosManaged === "1") {
            renderShortcutsModalContent(modal);
          }
        }
        ensureBackToTop();
        const msg = isEnglish() ? "Language: English" : "Dil: Türkçe";
        toast(msg, "info");
      }
    }
  }

  function handleDocumentClick(ev) {
    const target = ev.target;
    if (!target || target.nodeType !== 1) return;

    if (target.closest && target.closest("#btn-open-shortcuts")) {
      ev.preventDefault();
      openShortcutsModal();
      return;
    }

    if (target.closest && target.closest("#shortcuts-close")) {
      ev.preventDefault();
      closeShortcutsModal();
      return;
    }

    const shortcutsModal = document.getElementById("shortcuts-modal");
    if (shortcutsModal && target === shortcutsModal) {
      closeShortcutsModal();
      return;
    }

    if (target.closest && target.closest("#back-to-top")) {
      ev.preventDefault();
      scrollToTopSmooth();
      return;
    }

    const tabTrigger = target.closest && target.closest("[data-tab], [data-go-tab]");
    if (tabTrigger) {
      const nextTab = tabTrigger.dataset.tab || tabTrigger.dataset.goTab;
      if (nextTab && collectValidTabs().has(nextTab)) {
        syncHashToTab(nextTab);
        setTimeout(updateBackToTop, 0);
      }
    }
  }

  function attachGlobalListeners() {
    if (initialized) return;
    initialized = true;

    document.addEventListener("keydown", handleKeydown);
    document.addEventListener("click", handleDocumentClick);
    document.addEventListener("scroll", updateBackToTop, true);
    global.addEventListener("scroll", updateBackToTop, { passive: true });
    global.addEventListener("hashchange", applyHashTab);
  }

  // ------------------------------------------------------------------
  // PUBLIC API
  // ------------------------------------------------------------------
  function init(api) {
    apiRef = api && typeof api === "object" ? api : Object.create(null);

    ensureStyles();
    ensureToastStack();
    ensureShortcutsModal();
    ensureBackToTop();
    attachGlobalListeners();
    observeTabChanges();

    const initialHashTab = global.location ? parseTabFromHash(global.location.hash) : null;
    if (initialHashTab) {
      applyHashTab();
    } else {
      lastSyncedTab = getActiveTab();
    }

    updateBackToTop();
  }

  global.UAOSUX = {
    toast,
    init,
  };
})(typeof window !== "undefined" ? window : globalThis);
