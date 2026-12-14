/* ==========================================================================
   UAOS v5.5 Reader Pro Module (Zero-Dependency, Offline-Ready)
   Exports window.UAOSReaderPro = { enhance, formatMath, renderMermaidOffline }
   ========================================================================== */
(function (global) {
  "use strict";

  const FONT_SCALE_STORAGE_KEY = "uaos_reader_font_scale";
  const FONT_SCALE_MIN = 0.9;
  const FONT_SCALE_MAX = 1.25;
  const FONT_SCALE_STEP = 0.05;
  const FONT_SCALE_DEFAULT = 1.0;

  const scrollListeners = new WeakMap();
  const controlListeners = new WeakMap();
  let activeScrollCleanup = null;
  let delegatedMermaidBound = false;
  let mermaidSeq = 0;

  function defaultEscapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function getHelpers(ctx) {
    const safeCtx = ctx && typeof ctx === "object" ? ctx : {};
    const esc = typeof safeCtx.escapeHtml === "function" ? safeCtx.escapeHtml : defaultEscapeHtml;
    const isEn = Boolean(safeCtx.state && safeCtx.state.lang === "en");
    const toast = typeof safeCtx.toast === "function" ? safeCtx.toast : function () {};
    return { ctx: safeCtx, esc, isEn, toast };
  }

  function injectStylesOnce() {
    if (typeof document === "undefined" || !document.head) return;
    if (document.getElementById("uaos-reader-pro-styles")) return;

    const style = document.createElement("style");
    style.id = "uaos-reader-pro-styles";
    style.textContent = `
      .reader-pro-meta {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        margin: 0 0 16px 0;
        padding: 8px 12px;
        background: var(--bg-panel, rgba(19, 29, 51, 0.72));
        border: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.18));
        border-radius: var(--radius-sm, 6px);
        font-size: 0.78rem;
        color: var(--text-secondary, #a5b4d0);
      }
      .reader-read-time-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-family: var(--font-mono, monospace);
        font-size: 0.75rem;
        font-weight: 600;
        color: var(--cyan, #12d6df);
        background: var(--cyan-soft, rgba(18, 214, 223, 0.14));
        border: 1px solid var(--border-cyan, rgba(18, 214, 223, 0.3));
        padding: 3px 9px;
        border-radius: 999px;
      }
      .reader-word-count {
        font-family: var(--font-mono, monospace);
        font-size: 0.72rem;
        color: var(--text-muted, #6f80a1);
      }

      /* Collapsible TOC Sidebar */
      .reader-toc-sidebar {
        background: var(--bg-panel, rgba(19, 29, 51, 0.72));
        border: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.18));
        border-radius: var(--radius-md, 10px);
        padding: 10px 12px;
        margin-bottom: 16px;
      }
      #reader-toc-mount .reader-toc-sidebar {
        margin-bottom: 0;
        position: sticky;
        top: 12px;
      }
      .reader-toc-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
      }
      .reader-toc-sidebar-title {
        font-family: var(--font-mono, monospace);
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: var(--gold, #d4af37);
      }
      .reader-toc-toggle {
        background: transparent;
        border: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.2));
        color: var(--text-secondary, #a5b4d0);
        border-radius: 4px;
        padding: 2px 7px;
        font-size: 0.72rem;
        cursor: pointer;
      }
      .reader-toc-toggle:hover {
        border-color: var(--cyan, #12d6df);
        color: var(--cyan, #12d6df);
      }
      .reader-toc-list {
        display: flex;
        flex-direction: column;
        gap: 3px;
        margin-top: 8px;
        max-height: 58vh;
        overflow-y: auto;
      }
      .reader-toc-sidebar.is-collapsed .reader-toc-list {
        display: none;
      }
      .reader-toc-sidebar .reader-toc-link {
        display: block;
        font-size: 0.78rem;
        line-height: 1.35;
        color: var(--text-secondary, #a5b4d0);
        padding: 4px 8px;
        border-radius: 5px;
        border-left: 2px solid transparent;
        text-decoration: none;
        transition: background 0.15s ease, color 0.15s ease, border-color 0.15s ease;
      }
      .reader-toc-sidebar .reader-toc-link.lvl-2 {
        padding-left: 14px;
      }
      .reader-toc-sidebar .reader-toc-link.lvl-3 {
        padding-left: 24px;
        font-size: 0.74rem;
      }
      .reader-toc-sidebar .reader-toc-link:hover {
        background: var(--bg-obsidian, rgba(13, 20, 36, 0.65));
        color: var(--cyan, #12d6df);
      }
      .reader-toc-sidebar .reader-toc-link.is-active {
        background: var(--cyan-soft, rgba(18, 214, 223, 0.14));
        color: var(--cyan, #12d6df);
        border-left-color: var(--cyan, #12d6df);
        font-weight: 600;
      }
      .reader-toc-empty {
        font-size: 0.74rem;
        color: var(--text-muted, #6f80a1);
        padding: 4px 2px;
      }

      /* Code Copy Wrapper */
      .reader-code-wrap {
        position: relative;
        margin: 14px 0;
      }
      .reader-code-wrap > pre {
        margin: 0;
        padding-top: 34px;
      }
      .reader-copy-btn {
        position: absolute;
        top: 8px;
        right: 8px;
        z-index: 2;
        font-family: var(--font-mono, monospace);
        font-size: 0.7rem;
        font-weight: 600;
        padding: 3px 9px;
        border-radius: 5px;
        border: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.25));
        background: var(--bg-panel, #131d33);
        color: var(--text-secondary, #a5b4d0);
        cursor: pointer;
        transition: all 0.15s ease;
      }
      .reader-copy-btn:hover {
        border-color: var(--cyan, #12d6df);
        color: var(--cyan, #12d6df);
      }
      .reader-copy-btn.is-copied {
        border-color: var(--emerald, #34d399);
        color: var(--emerald, #34d399);
        background: var(--emerald-soft, rgba(52, 211, 153, 0.14));
      }

      /* Offline Math Typography */
      .uaos-math-inline {
        font-family: var(--font-serif, Georgia, serif);
        font-style: italic;
        color: var(--gold-bright, #fde68a);
        padding: 0 2px;
      }
      .uaos-math-block {
        margin: 14px 0;
        padding: 14px 16px;
        background: var(--code-bg, #080d1a);
        border: 1px dashed var(--border-gold, rgba(212, 175, 55, 0.36));
        border-radius: var(--radius-sm, 6px);
        font-family: var(--font-serif, Georgia, serif);
        font-size: 1.05em;
        line-height: 1.7;
        color: var(--gold-bright, #fde68a);
        text-align: center;
        overflow-x: auto;
      }
      .uaos-math-frac {
        display: inline-flex;
        flex-direction: column;
        align-items: center;
        vertical-align: middle;
        margin: 0 3px;
        font-size: 0.88em;
        line-height: 1.15;
      }
      .uaos-math-num {
        border-bottom: 1px solid currentColor;
        padding: 0 4px 2px;
      }
      .uaos-math-den {
        padding: 2px 4px 0;
      }
      .uaos-math-sqrt {
        display: inline-flex;
        align-items: baseline;
        vertical-align: baseline;
      }
      .uaos-math-radic {
        font-style: normal;
        margin-right: 1px;
      }
      .uaos-math-radicand {
        border-top: 1px solid currentColor;
        padding: 0 3px;
      }
      .uaos-math-text {
        font-style: normal;
        font-family: var(--font-sans, sans-serif);
        font-size: 0.92em;
      }
      .uaos-math-cal {
        font-family: "Lucida Calligraphy", "Apple Chancery", Georgia, serif;
        font-style: italic;
      }
      .uaos-math-bb {
        font-style: normal;
        font-weight: 700;
        letter-spacing: 0.03em;
      }

      /* Offline Mermaid Box */
      .reader-mermaid-box {
        margin: 16px 0;
        border: 1px solid var(--border-cyan, rgba(18, 214, 223, 0.3));
        background: var(--code-bg, #080d1a);
        border-radius: var(--radius-md, 10px);
        overflow: hidden;
      }
      .reader-mermaid-toolbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        padding: 8px 12px;
        background: var(--bg-panel, #131d33);
        border-bottom: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.15));
      }
      .reader-mermaid-title {
        font-family: var(--font-mono, monospace);
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        color: var(--cyan, #12d6df);
        text-transform: uppercase;
      }
      .reader-mermaid-toggle {
        font-family: var(--font-mono, monospace);
        font-size: 0.7rem;
        padding: 2px 8px;
        border-radius: 4px;
        border: 1px solid var(--border-hairline, rgba(148, 163, 184, 0.25));
        background: transparent;
        color: var(--text-secondary, #a5b4d0);
        cursor: pointer;
      }
      .reader-mermaid-toggle:hover {
        border-color: var(--gold, #d4af37);
        color: var(--gold, #d4af37);
      }
      .reader-mermaid-svg-wrap {
        padding: 14px;
        overflow-x: auto;
        display: flex;
        justify-content: center;
      }
      .reader-mermaid-svg {
        max-width: 100%;
        height: auto;
        display: block;
      }
      .reader-mermaid-source {
        margin: 0 !important;
        padding: 12px 14px !important;
        border: none !important;
        border-radius: 0 !important;
        background: transparent !important;
        font-family: var(--font-mono, monospace);
        font-size: 0.8rem;
        color: var(--text-secondary, #a5b4d0);
        overflow-x: auto;
      }
      .reader-mermaid-source.is-hidden,
      .reader-mermaid-svg-wrap.is-hidden {
        display: none;
      }
      .reader-mermaid-note {
        padding: 8px 12px 0;
        font-size: 0.74rem;
        color: var(--text-muted, #6f80a1);
        font-family: var(--font-mono, monospace);
      }

      @media print {
        body * {
          visibility: hidden !important;
        }
        #reader-modal,
        #reader-modal *,
        .reader-prose,
        .reader-prose * {
          visibility: visible !important;
        }
        #reader-modal {
          position: static !important;
          background: #ffffff !important;
          color: #111827 !important;
        }
        .reader-dialog {
          width: 100% !important;
          height: auto !important;
          border: none !important;
          box-shadow: none !important;
        }
        .reader-actions,
        .reader-copy-btn,
        .reader-toc-toggle,
        .reader-mermaid-toggle {
          display: none !important;
        }
      }
    `;
    document.head.appendChild(style);
  }

  // ------------------------------------------------------------------
  // 1. OFFLINE KATEX-LITE MATH FORMATTER
  // ------------------------------------------------------------------
  const LATEX_SYMBOLS = Object.freeze({
    // Greek letters (required + common)
    alpha: "α",
    beta: "β",
    gamma: "γ",
    delta: "δ",
    epsilon: "ε",
    varepsilon: "ε",
    zeta: "ζ",
    eta: "η",
    theta: "θ",
    vartheta: "ϑ",
    iota: "ι",
    kappa: "κ",
    lambda: "λ",
    mu: "μ",
    nu: "ν",
    xi: "ξ",
    pi: "π",
    varpi: "ϖ",
    rho: "ρ",
    sigma: "σ",
    varsigma: "ς",
    tau: "τ",
    upsilon: "υ",
    phi: "φ",
    varphi: "φ",
    chi: "χ",
    psi: "ψ",
    omega: "ω",
    Gamma: "Γ",
    Delta: "Δ",
    Theta: "Θ",
    Lambda: "Λ",
    Xi: "Ξ",
    Pi: "Π",
    Sigma: "Σ",
    Upsilon: "Υ",
    Phi: "Φ",
    Psi: "Ψ",
    Omega: "Ω",
    // Operators & relations (required + common)
    sum: "∑",
    prod: "∏",
    int: "∫",
    iint: "∬",
    oint: "∮",
    partial: "∂",
    nabla: "∇",
    infty: "∞",
    approx: "≈",
    neq: "≠",
    ne: "≠",
    leq: "≤",
    le: "≤",
    geq: "≥",
    ge: "≥",
    ll: "≪",
    gg: "≫",
    equiv: "≡",
    sim: "∼",
    simeq: "≃",
    cong: "≅",
    propto: "∝",
    times: "×",
    cdot: "·",
    pm: "±",
    mp: "∓",
    div: "÷",
    rightarrow: "→",
    to: "→",
    leftarrow: "←",
    leftrightarrow: "↔",
    Rightarrow: "⇒",
    Leftarrow: "⇐",
    Leftrightarrow: "⇔",
    mapsto: "↦",
    in: "∈",
    notin: "∉",
    ni: "∋",
    subset: "⊂",
    subseteq: "⊆",
    supset: "⊃",
    supseteq: "⊇",
    cup: "∪",
    cap: "∩",
    emptyset: "∅",
    varnothing: "∅",
    forall: "∀",
    exists: "∃",
    nexists: "∄",
    neg: "¬",
    land: "∧",
    lor: "∨",
    oplus: "⊕",
    otimes: "⊗",
    perp: "⊥",
    parallel: "∥",
    angle: "∠",
    degree: "°",
    prime: "′",
    hbar: "ℏ",
    ell: "ℓ",
    Re: "ℜ",
    Im: "ℑ",
    aleph: "ℵ",
    ldots: "…",
    cdots: "⋯",
    vdots: "⋮",
    ddots: "⋱",
    langle: "⟨",
    rangle: "⟩",
    lceil: "⌈",
    rceil: "⌉",
    lfloor: "⌊",
    rfloor: "⌋",
    mid: "∣"
  });

  const TEXT_WRAP_CMDS = new Set([
    "text",
    "textrm",
    "mathrm",
    "operatorname",
    "mathsf",
    "mathtt",
    "textit"
  ]);
  const BOLD_WRAP_CMDS = new Set(["mathbf", "textbf", "boldsymbol"]);
  const SIZING_CMDS = new Set(["left", "right", "big", "Big", "bigg", "Bigg"]);
  const ACCENT_MARKS = Object.freeze({
    hat: "\u0302",
    bar: "\u0304",
    vec: "\u20D7",
    tilde: "\u0303",
    dot: "\u0307",
    ddot: "\u0308"
  });

  function skipWs(str, pos) {
    while (pos < str.length && /\s/.test(str[pos])) pos++;
    return pos;
  }

  function readBracedGroup(str, pos) {
    if (str[pos] !== "{") return null;
    let depth = 0;
    let i = pos;
    while (i < str.length) {
      if (str[i] === "\\" && i + 1 < str.length) {
        i += 2;
        continue;
      }
      if (str[i] === "{") depth++;
      else if (str[i] === "}") {
        depth--;
        if (depth === 0) {
          return { content: str.slice(pos + 1, i), next: i + 1 };
        }
      }
      i++;
    }
    return { content: str.slice(pos + 1), next: str.length };
  }

  function readBracketGroup(str, pos) {
    if (str[pos] !== "[") return null;
    let depth = 0;
    let i = pos;
    while (i < str.length) {
      if (str[i] === "\\" && i + 1 < str.length) {
        i += 2;
        continue;
      }
      if (str[i] === "[") depth++;
      else if (str[i] === "]") {
        depth--;
        if (depth === 0) {
          return { content: str.slice(pos + 1, i), next: i + 1 };
        }
      }
      i++;
    }
    return null;
  }

  function readMathArg(str, pos) {
    const p = skipWs(str, pos);
    if (p >= str.length) return { content: "", next: p };
    if (str[p] === "{") {
      return readBracedGroup(str, p);
    }
    if (str[p] === "\\") {
      const m = /^\\[a-zA-Z]+/.exec(str.slice(p));
      if (m) return { content: m[0], next: p + m[0].length };
      if (p + 1 < str.length) return { content: str.slice(p, p + 2), next: p + 2 };
    }
    if (str.startsWith("&lt;", p)) return { content: "&lt;", next: p + 4 };
    if (str.startsWith("&gt;", p)) return { content: "&gt;", next: p + 4 };
    if (str.startsWith("&amp;", p)) return { content: "&amp;", next: p + 5 };
    return { content: str[p], next: p + 1 };
  }

  function transformEscapedTex(escapedTex) {
    let out = "";
    let i = 0;

    while (i < escapedTex.length) {
      const ch = escapedTex[i];

      if (ch === "{") {
        const grp = readBracedGroup(escapedTex, i);
        out += transformEscapedTex(grp.content);
        i = grp.next;
        continue;
      }

      if (ch === "^" || ch === "_") {
        const tag = ch === "^" ? "sup" : "sub";
        const arg = readMathArg(escapedTex, i + 1);
        out += `<${tag}>${transformEscapedTex(arg.content)}</${tag}>`;
        i = arg.next;
        continue;
      }

      if (ch === "\\") {
        const nextCh = escapedTex[i + 1];
        if (nextCh === undefined) {
          i++;
          continue;
        }
        if (nextCh === "\\") {
          out += "<br/>";
          i += 2;
          continue;
        }
        if (nextCh === "{" || nextCh === "}" || nextCh === "%" || nextCh === "$" || nextCh === "_") {
          out += nextCh;
          i += 2;
          continue;
        }
        if (nextCh === "|") {
          out += "‖";
          i += 2;
          continue;
        }
        if (nextCh === "," || nextCh === ";" || nextCh === ":" || nextCh === "!" || nextCh === " ") {
          out += nextCh === "!" ? "" : "&thinsp;";
          i += 2;
          continue;
        }

        const cmdMatch = /^\\([a-zA-Z]+)/.exec(escapedTex.slice(i));
        if (cmdMatch) {
          const cmd = cmdMatch[1];
          const afterCmd = i + cmdMatch[0].length;

          if (cmd === "frac" || cmd === "dfrac" || cmd === "tfrac") {
            const num = readMathArg(escapedTex, afterCmd);
            const den = readMathArg(escapedTex, num.next);
            out += `<span class="uaos-math-frac"><span class="uaos-math-num">${transformEscapedTex(
              num.content
            )}</span><span class="uaos-math-den">${transformEscapedTex(den.content)}</span></span>`;
            i = den.next;
            continue;
          }

          if (cmd === "sqrt") {
            let p = skipWs(escapedTex, afterCmd);
            let rootHtml = "";
            if (escapedTex[p] === "[") {
              const rootGrp = readBracketGroup(escapedTex, p);
              if (rootGrp) {
                rootHtml = `<sup>${transformEscapedTex(rootGrp.content)}</sup>`;
                p = rootGrp.next;
              }
            }
            const body = readMathArg(escapedTex, p);
            out += `<span class="uaos-math-sqrt">${rootHtml}<span class="uaos-math-radic">√</span><span class="uaos-math-radicand">${transformEscapedTex(
              body.content
            )}</span></span>`;
            i = body.next;
            continue;
          }

          if (TEXT_WRAP_CMDS.has(cmd)) {
            const arg = readMathArg(escapedTex, afterCmd);
            out += `<span class="uaos-math-text">${arg.content}</span>`;
            i = arg.next;
            continue;
          }

          if (BOLD_WRAP_CMDS.has(cmd)) {
            const arg = readMathArg(escapedTex, afterCmd);
            out += `<strong>${transformEscapedTex(arg.content)}</strong>`;
            i = arg.next;
            continue;
          }

          if (cmd === "mathcal" || cmd === "mathscr") {
            const arg = readMathArg(escapedTex, afterCmd);
            out += `<span class="uaos-math-cal">${transformEscapedTex(arg.content)}</span>`;
            i = arg.next;
            continue;
          }

          if (cmd === "mathbb") {
            const arg = readMathArg(escapedTex, afterCmd);
            out += `<span class="uaos-math-bb">${transformEscapedTex(arg.content)}</span>`;
            i = arg.next;
            continue;
          }

          if (ACCENT_MARKS[cmd]) {
            const arg = readMathArg(escapedTex, afterCmd);
            out += `${transformEscapedTex(arg.content)}${ACCENT_MARKS[cmd]}`;
            i = arg.next;
            continue;
          }

          if (SIZING_CMDS.has(cmd)) {
            let p = skipWs(escapedTex, afterCmd);
            if ((cmd === "left" || cmd === "right") && escapedTex[p] === ".") {
              p++;
            }
            i = p;
            continue;
          }

          if (cmd === "quad") {
            out += "&emsp;";
            i = afterCmd;
            continue;
          }
          if (cmd === "qquad") {
            out += "&emsp;&emsp;";
            i = afterCmd;
            continue;
          }

          if (Object.prototype.hasOwnProperty.call(LATEX_SYMBOLS, cmd)) {
            out += LATEX_SYMBOLS[cmd];
            i = afterCmd;
            continue;
          }

          out += cmdMatch[0];
          i = afterCmd;
          continue;
        }
      }

      out += ch;
      i++;
    }

    return out;
  }

  function formatMath(tex, escapeFn) {
    if (tex === null || tex === undefined) return "";
    const esc = typeof escapeFn === "function" ? escapeFn : defaultEscapeHtml;
    const escaped = esc(String(tex).trim());
    if (!escaped) return "";
    return transformEscapedTex(escaped);
  }

  function splitMathSegments(text) {
    const segments = [];
    let cursor = 0;
    let i = 0;

    while (i < text.length) {
      if (text[i] === "\\" && text[i + 1] === "$") {
        i += 2;
        continue;
      }

      // Display math $$...$$
      if (text[i] === "$" && text[i + 1] === "$") {
        const closeIdx = text.indexOf("$$", i + 2);
        if (closeIdx !== -1) {
          const inner = text.slice(i + 2, closeIdx).trim();
          if (inner.length > 0) {
            if (i > cursor) segments.push({ type: "text", value: text.slice(cursor, i) });
            segments.push({ type: "display", value: inner });
            i = closeIdx + 2;
            cursor = i;
            continue;
          }
        }
      }

      // Inline math $...$
      if (text[i] === "$" && text[i + 1] !== "$") {
        const prevCh = i > 0 ? text[i - 1] : "";
        const nextCh = text[i + 1] || "";
        // Opening $ cannot be preceded by digit or followed by whitespace/empty
        if (!/\d/.test(prevCh) && nextCh && !/\s/.test(nextCh)) {
          let closeIdx = -1;
          let j = i + 1;
          while (j < text.length) {
            if (text[j] === "\n") break;
            if (text[j] === "\\" && text[j + 1] === "$") {
              j += 2;
              continue;
            }
            if (text[j] === "$") {
              if (text[j + 1] === "$") {
                j += 2;
                continue;
              }
              const beforeClose = text[j - 1];
              const afterClose = text[j + 1] || "";
              // Reject trailing space before closing $ or digit immediately after closing $ (e.g. $100-$200)
              if (!/\s/.test(beforeClose) && !/\d/.test(afterClose)) {
                closeIdx = j;
                break;
              }
            }
            j++;
          }

          if (closeIdx !== -1) {
            const inner = text.slice(i + 1, closeIdx);
            const isPureCurrencyNumber = /^\d[\d,.]*$/.test(inner);
            if (inner.length > 0 && !isPureCurrencyNumber) {
              if (i > cursor) segments.push({ type: "text", value: text.slice(cursor, i) });
              segments.push({ type: "inline", value: inner });
              i = closeIdx + 1;
              cursor = i;
              continue;
            }
          }
        }
      }

      i++;
    }

    if (cursor < text.length) {
      segments.push({ type: "text", value: text.slice(cursor) });
    }
    return segments;
  }

  function enhanceMathInArticle(articleEl, esc) {
    // Upgrade existing .math-block nodes produced by app.js
    const existingBlocks = articleEl.querySelectorAll(".math-block");
    existingBlocks.forEach((block) => {
      if (block.dataset.uaosMathDone === "1") return;
      const raw = block.textContent || "";
      block.innerHTML = formatMath(raw, esc);
      block.classList.add("uaos-math-block");
      block.dataset.uaosMathDone = "1";
    });

    if (typeof document === "undefined" || typeof NodeFilter === "undefined") return;

    const SKIP_SELECTOR = "code, pre, script, style, textarea, svg, .uaos-math, .uaos-math-block, .math-block, .reader-mermaid-box, .reader-toc-sidebar, .reader-pro-meta";
    const walker = document.createTreeWalker(articleEl, NodeFilter.SHOW_TEXT, {
      acceptNode(node) {
        if (!node.nodeValue || node.nodeValue.indexOf("$") === -1) return NodeFilter.FILTER_REJECT;
        const parent = node.parentElement;
        if (!parent || parent.closest(SKIP_SELECTOR)) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });

    const textNodes = [];
    let current = walker.nextNode();
    while (current) {
      textNodes.push(current);
      current = walker.nextNode();
    }

    textNodes.forEach((textNode) => {
      const raw = textNode.nodeValue;
      const segments = splitMathSegments(raw);
      if (!segments.some((s) => s.type === "inline" || s.type === "display")) return;

      const frag = document.createDocumentFragment();
      segments.forEach((seg) => {
        if (seg.type === "text") {
          frag.appendChild(document.createTextNode(seg.value));
        } else if (seg.type === "display") {
          const div = document.createElement("div");
          div.className = "uaos-math uaos-math-block";
          div.dataset.uaosMathDone = "1";
          div.innerHTML = formatMath(seg.value, esc);
          frag.appendChild(div);
        } else {
          const span = document.createElement("span");
          span.className = "uaos-math uaos-math-inline";
          span.dataset.uaosMathDone = "1";
          span.innerHTML = formatMath(seg.value, esc);
          frag.appendChild(span);
        }
      });

      if (textNode.parentNode) {
        textNode.parentNode.replaceChild(frag, textNode);
      }
    });
  }

  // ------------------------------------------------------------------
  // 2. OFFLINE MERMAID-LITE FLOWCHART/GRAPH SVG RENDERER
  // ------------------------------------------------------------------
  function parseMermaidNodeToken(rawToken) {
    let tok = String(rawToken || "").trim();
    if (!tok) return null;

    // Remove trailing class shorthand like :::cls
    tok = tok.replace(/:::[a-zA-Z0-9_-]+$/, "").trim();

    let match;
    let id = tok;
    let label = tok;
    let shape = "rect";

    if ((match = /^([A-Za-z0-9_.-]+)\(\(([\s\S]+)\)\)$/.exec(tok))) {
      id = match[1];
      label = match[2];
      shape = "circle";
    } else if ((match = /^([A-Za-z0-9_.-]+)\[([\s\S]+)\]$/.exec(tok))) {
      id = match[1];
      label = match[2];
      shape = "rect";
    } else if ((match = /^([A-Za-z0-9_.-]+)\(([\s\S]+)\)$/.exec(tok))) {
      id = match[1];
      label = match[2];
      shape = "round";
    } else if ((match = /^([A-Za-z0-9_.-]+)\{([\s\S]+)\}$/.exec(tok))) {
      id = match[1];
      label = match[2];
      shape = "diamond";
    } else if ((match = /^([A-Za-z0-9_.-]+)$/.exec(tok))) {
      id = match[1];
      label = match[1];
      shape = "rect";
    } else {
      return null;
    }

    label = label.trim();
    if ((label.startsWith('"') && label.endsWith('"')) || (label.startsWith("'") && label.endsWith("'"))) {
      label = label.slice(1, -1);
    }
    return { id, label, shape };
  }

  function findNextMermaidEdgeOp(str, startIdx) {
    const rest = str.slice(startIdx);
    const patterns = [
      // A -->|label| B
      { re: /^(-->|==>|-\.->|---)\|([^|]+)\|/, hasLabel: true, dashed: (op) => op.includes(".") },
      // A -- label --> B or A == label ==> B or A -. label .-> B
      { re: /^--\s+([^-\n]+?)\s+--+>/, hasLabel: true, dashed: () => false },
      { re: /^==\s+([^=\n]+?)\s+==+>/, hasLabel: true, dashed: () => false },
      { re: /^-\.\s+([^.\n]+?)\s+\.-+>/, hasLabel: true, dashed: () => true },
      // Bare arrows -->, --->, -.->, ==>, ---
      { re: /^(-+\.+->|-\.->|==+>|---+>|-->|---)/, hasLabel: false, dashed: (op) => op.includes(".") }
    ];

    let best = null;
    for (let idx = startIdx; idx < str.length; idx++) {
      // Avoid matching inside brackets/quotes
      const ch = str[idx];
      if (ch === '"' || ch === "'") {
        const q = ch;
        idx++;
        while (idx < str.length && str[idx] !== q) idx++;
        continue;
      }
      if (ch === "[" || ch === "(" || ch === "{") {
        const closeMap = { "[": "]", "(": ")", "{": "}" };
        const closeCh = closeMap[ch];
        let depth = 1;
        idx++;
        while (idx < str.length && depth > 0) {
          if (str[idx] === ch) depth++;
          else if (str[idx] === closeCh) depth--;
          idx++;
        }
        idx--;
        continue;
      }

      const sub = str.slice(idx);
      for (const p of patterns) {
        const m = p.re.exec(sub);
        if (m) {
          best = {
            index: idx,
            length: m[0].length,
            label: p.hasLabel ? (m[2] !== undefined ? m[2] : m[1]).trim() : "",
            dashed: p.dashed(m[0]),
            arrow: !m[0].endsWith("---")
          };
          return best;
        }
      }
    }
    void rest;
    return best;
  }

  function parseMermaidChainLine(line) {
    const edges = [];
    const nodes = [];
    let pos = 0;
    let prevNode = null;

    while (pos < line.length) {
      const op = findNextMermaidEdgeOp(line, pos);
      if (!op) {
        const tailTok = line.slice(pos).trim();
        if (tailTok) {
          const parsed = parseMermaidNodeToken(tailTok);
          if (parsed) {
            nodes.push(parsed);
            if (prevNode && prevNode.op) {
              edges.push({
                from: prevNode.node.id,
                to: parsed.id,
                label: prevNode.op.label,
                dashed: prevNode.op.dashed,
                arrow: prevNode.op.arrow
              });
            }
          }
        }
        break;
      }

      const leftTok = line.slice(pos, op.index).trim();
      const parsedLeft = parseMermaidNodeToken(leftTok);
      if (!parsedLeft) return null;
      nodes.push(parsedLeft);
      if (prevNode && prevNode.op) {
        edges.push({
          from: prevNode.node.id,
          to: parsedLeft.id,
          label: prevNode.op.label,
          dashed: prevNode.op.dashed,
          arrow: prevNode.op.arrow
        });
      }
      prevNode = { node: parsedLeft, op };
      pos = op.index + op.length;
    }

    return { nodes, edges };
  }

  function parseMermaidGraph(code) {
    const rawLines = String(code || "")
      .replace(/\r\n/g, "\n")
      .split("\n")
      .map((l) => l.trim())
      .filter((l) => l && !l.startsWith("%%"));

    if (!rawLines.length) return null;

    const headerMatch = /^(graph|flowchart)\s+(TD|TB|BT|LR|RL)\b/i.exec(rawLines[0]);
    if (!headerMatch) return null;

    const direction = headerMatch[2].toUpperCase();
    const nodeMap = new Map();
    const edges = [];

    function registerNode(n) {
      if (!n) return;
      const existing = nodeMap.get(n.id);
      if (!existing) {
        nodeMap.set(n.id, n);
      } else {
        if (existing.label === existing.id && n.label !== n.id) {
          existing.label = n.label;
        }
        if (existing.shape === "rect" && n.shape !== "rect") {
          existing.shape = n.shape;
        }
      }
    }

    const IGNORE_PREFIX = /^(subgraph\b|end\b|style\b|classDef\b|class\b|linkStyle\b|click\b|direction\b)/i;

    for (let i = 1; i < rawLines.length; i++) {
      const stmtParts = rawLines[i].split(";").map((s) => s.trim()).filter(Boolean);
      for (const stmt of stmtParts) {
        if (IGNORE_PREFIX.test(stmt)) continue;
        const parsed = parseMermaidChainLine(stmt);
        if (!parsed) return null;
        parsed.nodes.forEach(registerNode);
        parsed.edges.forEach((e) => edges.push(e));
      }
    }

    if (nodeMap.size === 0) return null;
    return { direction, nodes: Array.from(nodeMap.values()), edges };
  }

  function wrapDiagramLines(label) {
    const rawLines = String(label || "")
      .replace(/<br\s*\/?>/gi, "\n")
      .split("\n");
    const wrapped = [];
    rawLines.forEach((rawLine) => {
      const clean = rawLine.trim();
      if (!clean) return;
      if (clean.length <= 28) {
        wrapped.push(clean);
        return;
      }
      const words = clean.split(/\s+/);
      let buf = "";
      words.forEach((w) => {
        if ((buf + " " + w).trim().length > 28 && buf) {
          wrapped.push(buf);
          buf = w;
        } else {
          buf = (buf + " " + w).trim();
        }
      });
      if (buf) wrapped.push(buf);
    });
    return wrapped.length ? wrapped : [""];
  }

  function layoutAndBuildMermaidSvg(graph, esc, uid) {
    const isHorizontal = graph.direction === "LR" || graph.direction === "RL";
    const isReversed = graph.direction === "RL" || graph.direction === "BT";

    const adj = new Map();
    const inDeg = new Map();
    graph.nodes.forEach((n) => {
      adj.set(n.id, []);
      inDeg.set(n.id, 0);
    });
    graph.edges.forEach((e) => {
      if (e.from !== e.to && adj.has(e.from) && adj.has(e.to)) {
        adj.get(e.from).push(e.to);
        inDeg.set(e.to, (inDeg.get(e.to) || 0) + 1);
      }
    });

    // Identify DAG edges via DFS to avoid cycle loops
    const state = new Map();
    const dagEdges = [];
    function dfs(u) {
      state.set(u, 1);
      const nexts = adj.get(u) || [];
      nexts.forEach((v) => {
        const st = state.get(v) || 0;
        if (st === 0) {
          dagEdges.push([u, v]);
          dfs(v);
        } else if (st === 2) {
          dagEdges.push([u, v]);
        }
      });
      state.set(u, 2);
    }
    graph.nodes.forEach((n) => {
      if (!state.get(n.id)) dfs(n.id);
    });

    const rank = new Map();
    graph.nodes.forEach((n) => rank.set(n.id, 0));
    for (let pass = 0; pass < graph.nodes.length; pass++) {
      let changed = false;
      dagEdges.forEach(([u, v]) => {
        const cand = (rank.get(u) || 0) + 1;
        if (cand > (rank.get(v) || 0)) {
          rank.set(v, cand);
          changed = true;
        }
      });
      if (!changed) break;
    }

    const maxRank = Math.max(0, ...Array.from(rank.values()));
    if (isReversed) {
      rank.forEach((r, id) => rank.set(id, maxRank - r));
    }

    // Measure boxes
    const measured = new Map();
    graph.nodes.forEach((n) => {
      const lines = wrapDiagramLines(n.label);
      const maxChars = Math.max(6, ...lines.map((l) => l.length));
      const padX = n.shape === "diamond" ? 36 : 24;
      const padY = n.shape === "diamond" ? 26 : 18;
      const w = Math.min(250, Math.max(110, maxChars * 7.4 + padX));
      const h = Math.max(42, lines.length * 16 + padY);
      measured.set(n.id, { node: n, lines, w, h, rank: rank.get(n.id) || 0 });
    });

    // Group by rank
    const layers = [];
    for (let r = 0; r <= maxRank; r++) layers.push([]);
    graph.nodes.forEach((n) => {
      const m = measured.get(n.id);
      layers[m.rank].push(m);
    });

    const padOuter = 28;
    const gapAlong = isHorizontal ? 68 : 54;
    const gapCross = 26;

    // Calculate layer dimensions
    const layerSizes = layers.map((items) => {
      const maxMain = items.length ? Math.max(...items.map((m) => (isHorizontal ? m.w : m.h))) : 0;
      const totalCross = items.reduce((acc, m) => acc + (isHorizontal ? m.h : m.w), 0) + Math.max(0, items.length - 1) * gapCross;
      return { maxMain, totalCross };
    });

    const maxCrossSpan = Math.max(120, ...layerSizes.map((s) => s.totalCross));
    let mainOffset = padOuter;

    layers.forEach((items, rIdx) => {
      const { maxMain, totalCross } = layerSizes[rIdx];
      let crossOffset = padOuter + (maxCrossSpan - totalCross) / 2;
      items.forEach((m) => {
        if (isHorizontal) {
          m.x = mainOffset + (maxMain - m.w) / 2;
          m.y = crossOffset;
          crossOffset += m.h + gapCross;
        } else {
          m.x = crossOffset;
          m.y = mainOffset + (maxMain - m.h) / 2;
          crossOffset += m.w + gapCross;
        }
        m.cx = m.x + m.w / 2;
        m.cy = m.y + m.h / 2;
      });
      mainOffset += maxMain + gapAlong;
    });

    const svgW = Math.round((isHorizontal ? mainOffset - gapAlong + padOuter : maxCrossSpan + padOuter * 2));
    const svgH = Math.round((isHorizontal ? maxCrossSpan + padOuter * 2 : mainOffset - gapAlong + padOuter));
    const markerId = `uaos-mmd-arrow-${uid}`;

    const edgeParts = [];
    graph.edges.forEach((e) => {
      const a = measured.get(e.from);
      const b = measured.get(e.to);
      if (!a || !b) return;

      let x1 = a.cx;
      let y1 = a.cy;
      let x2 = b.cx;
      let y2 = b.cy;

      if (e.from === e.to) {
        const lx = a.x + a.w;
        const ly = a.cy;
        edgeParts.push(
          `<path d="M ${lx} ${ly - 8} C ${lx + 36} ${ly - 24}, ${lx + 36} ${ly + 24}, ${lx} ${ly + 8}" fill="none" stroke="var(--cyan, #12d6df)" stroke-width="1.75" ${
            e.dashed ? 'stroke-dasharray="5 4"' : ""
          } ${e.arrow ? `marker-end="url(#${markerId})"` : ""}/>`
        );
        return;
      }

      if (isHorizontal) {
        if (b.cx >= a.cx) {
          x1 = a.x + a.w;
          x2 = b.x;
        } else {
          x1 = a.x;
          x2 = b.x + b.w;
        }
        const midX = (x1 + x2) / 2;
        edgeParts.push(
          `<path d="M ${x1} ${y1} C ${midX} ${y1}, ${midX} ${y2}, ${x2} ${y2}" fill="none" stroke="var(--cyan, #12d6df)" stroke-width="1.75" ${
            e.dashed ? 'stroke-dasharray="5 4"' : ""
          } ${e.arrow ? `marker-end="url(#${markerId})"` : ""}/>`
        );
      } else {
        if (b.cy >= a.cy) {
          y1 = a.y + a.h;
          y2 = b.y;
        } else {
          y1 = a.y;
          y2 = b.y + b.h;
        }
        const midY = (y1 + y2) / 2;
        edgeParts.push(
          `<path d="M ${x1} ${y1} C ${x1} ${midY}, ${x2} ${midY}, ${x2} ${y2}" fill="none" stroke="var(--cyan, #12d6df)" stroke-width="1.75" ${
            e.dashed ? 'stroke-dasharray="5 4"' : ""
          } ${e.arrow ? `marker-end="url(#${markerId})"` : ""}/>`
        );
      }

      if (e.label) {
        const mx = (x1 + x2) / 2;
        const my = (y1 + y2) / 2;
        const pillW = Math.max(44, e.label.length * 7 + 14);
        edgeParts.push(
          `<g class="reader-mermaid-edge-label">
            <rect x="${mx - pillW / 2}" y="${my - 10}" width="${pillW}" height="20" rx="5" fill="var(--bg-obsidian, #0d1424)" stroke="var(--border-gold, rgba(212, 175, 55, 0.36))" stroke-width="1"/>
            <text x="${mx}" y="${my + 4}" text-anchor="middle" font-family="var(--font-mono, monospace)" font-size="11" fill="var(--gold, #d4af37)">${esc(
              e.label
            )}</text>
          </g>`
        );
      }
    });

    const nodeParts = [];
    measured.forEach((m) => {
      const shape = m.node.shape;
      let shapeSvg = "";
      if (shape === "diamond") {
        const pts = `${m.cx},${m.y} ${m.x + m.w},${m.cy} ${m.cx},${m.y + m.h} ${m.x},${m.cy}`;
        shapeSvg = `<polygon points="${pts}" fill="var(--bg-panel, #131d33)" stroke="var(--gold, #d4af37)" stroke-width="1.6"/>`;
      } else {
        const rx = shape === "circle" ? 999 : shape === "round" ? 16 : 7;
        shapeSvg = `<rect x="${m.x}" y="${m.y}" width="${m.w}" height="${m.h}" rx="${rx}" fill="var(--bg-panel, #131d33)" stroke="var(--border-cyan, rgba(18, 214, 223, 0.45))" stroke-width="1.6"/>`;
      }

      const lineHeight = 16;
      const startY = m.cy - ((m.lines.length - 1) * lineHeight) / 2 + 4;
      const tspans = m.lines
        .map(
          (lineText, idx) =>
            `<tspan x="${m.cx}" y="${startY + idx * lineHeight}">${esc(lineText)}</tspan>`
        )
        .join("");

      nodeParts.push(
        `<g class="reader-mermaid-node">${shapeSvg}<text text-anchor="middle" font-family="var(--font-sans, sans-serif)" font-size="12.5" font-weight="600" fill="var(--text-primary, #eef2ff)">${tspans}</text></g>`
      );
    });

    return `<svg class="reader-mermaid-svg" viewBox="0 0 ${svgW} ${svgH}" width="${svgW}" height="${svgH}" role="img" aria-label="Mermaid diagram">
      <defs>
        <marker id="${markerId}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--cyan, #12d6df)"/>
        </marker>
      </defs>
      ${edgeParts.join("\n")}
      ${nodeParts.join("\n")}
    </svg>`;
  }

  function renderMermaidOffline(code, opts) {
    const options = opts && typeof opts === "object" ? opts : {};
    const esc = typeof options.escapeHtml === "function" ? options.escapeHtml : defaultEscapeHtml;
    const isEn = Boolean(options.isEn);
    const rawCode = String(code == null ? "" : code).trim();
    const uid = ++mermaidSeq;

    const parsed = parseMermaidGraph(rawCode);
    if (!parsed) {
      const fallbackNote = isEn
        ? "Offline preview supports graph/flowchart syntax; displaying formatted source."
        : "Çevrimdışı önizleme graph/flowchart sözdizimini destekler; biçimli kaynak gösteriliyor.";
      return `<div class="reader-mermaid-box" data-uaos-mermaid="fallback">
        <div class="reader-mermaid-toolbar">
          <span class="reader-mermaid-title">MERMAID · ${isEn ? "SOURCE" : "KAYNAK"}</span>
        </div>
        <div class="reader-mermaid-note">${esc(fallbackNote)}</div>
        <pre class="reader-mermaid-source"><code>${esc(rawCode)}</code></pre>
      </div>`;
    }

    const svgHtml = layoutAndBuildMermaidSvg(parsed, esc, uid);
    const showSrcLabel = isEn ? "Show Source" : "Kodu Göster";
    const showDiagLabel = isEn ? "Show Diagram" : "Diyagramı Göster";

    return `<div class="reader-mermaid-box" data-uaos-mermaid="svg">
      <div class="reader-mermaid-toolbar">
        <span class="reader-mermaid-title">MERMAID · ${esc(parsed.direction)}</span>
        <button class="reader-mermaid-toggle" type="button" data-show-src="${esc(showSrcLabel)}" data-show-diag="${esc(showDiagLabel)}">${esc(
          showSrcLabel
        )}</button>
      </div>
      <div class="reader-mermaid-svg-wrap">${svgHtml}</div>
      <pre class="reader-mermaid-source is-hidden"><code>${esc(rawCode)}</code></pre>
    </div>`;
  }

  function bindDelegatedMermaidToggle() {
    if (delegatedMermaidBound || typeof document === "undefined") return;
    delegatedMermaidBound = true;
    document.addEventListener("click", (ev) => {
      const btn = ev.target && ev.target.closest ? ev.target.closest(".reader-mermaid-toggle") : null;
      if (!btn) return;
      const box = btn.closest(".reader-mermaid-box");
      if (!box) return;
      const svgWrap = box.querySelector(".reader-mermaid-svg-wrap");
      const srcPre = box.querySelector(".reader-mermaid-source");
      if (!svgWrap || !srcPre) return;

      const showingSource = !srcPre.classList.contains("is-hidden");
      if (showingSource) {
        srcPre.classList.add("is-hidden");
        svgWrap.classList.remove("is-hidden");
        btn.textContent = btn.dataset.showSrc || "Source";
      } else {
        svgWrap.classList.add("is-hidden");
        srcPre.classList.remove("is-hidden");
        btn.textContent = btn.dataset.showDiag || "Diagram";
      }
    });
  }

  function enhanceMermaidBlocks(articleEl, esc, isEn) {
    // 1) Existing .mermaid-box containers from app.js
    const legacyBoxes = articleEl.querySelectorAll(".mermaid-box");
    legacyBoxes.forEach((box) => {
      if (box.dataset.uaosMermaidDone === "1") return;
      const codeEl = box.querySelector("pre code") || box.querySelector("pre");
      if (!codeEl) return;
      const raw = codeEl.textContent || "";
      const wrapper = document.createElement("div");
      wrapper.innerHTML = renderMermaidOffline(raw, { escapeHtml: esc, isEn });
      const newBox = wrapper.firstElementChild;
      if (newBox && box.parentNode) {
        newBox.dataset.uaosMermaidDone = "1";
        box.parentNode.replaceChild(newBox, box);
      }
    });

    // 2) Standard Markdown <pre><code class="language-mermaid|lang-mermaid|mermaid">
    const preBlocks = articleEl.querySelectorAll("pre");
    preBlocks.forEach((pre) => {
      if (pre.closest(".reader-mermaid-box")) return;
      const codeEl = pre.querySelector("code");
      const hasMermaidClass =
        pre.classList.contains("language-mermaid") ||
        pre.classList.contains("lang-mermaid") ||
        (codeEl &&
          (codeEl.classList.contains("language-mermaid") ||
            codeEl.classList.contains("lang-mermaid") ||
            codeEl.classList.contains("mermaid")));
      if (!hasMermaidClass) return;

      const raw = (codeEl || pre).textContent || "";
      const wrapper = document.createElement("div");
      wrapper.innerHTML = renderMermaidOffline(raw, { escapeHtml: esc, isEn });
      const newBox = wrapper.firstElementChild;
      if (newBox && pre.parentNode) {
        newBox.dataset.uaosMermaidDone = "1";
        pre.parentNode.replaceChild(newBox, pre);
      }
    });
  }

  // ------------------------------------------------------------------
  // 3. CODE BLOCK COPY BUTTONS (IDEMPOTENT)
  // ------------------------------------------------------------------
  function copyTextToClipboard(text) {
    if (typeof navigator !== "undefined" && navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
      return navigator.clipboard.writeText(text);
    }
    return new Promise((resolve, reject) => {
      if (typeof document === "undefined") {
        reject(new Error("Clipboard unavailable"));
        return;
      }
      try {
        const ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        const ok = document.execCommand && document.execCommand("copy");
        document.body.removeChild(ta);
        if (ok) resolve();
        else reject(new Error("execCommand copy failed"));
      } catch (err) {
        reject(err);
      }
    });
  }

  function enhanceCodeBlocks(articleEl, isEn, toast) {
    const pres = articleEl.querySelectorAll("pre");
    const labelCopy = isEn ? "Copy" : "Kopyala";
    const labelCopied = isEn ? "Copied ✓" : "Kopyalandı ✓";
    const toastCopied = isEn ? "Code copied to clipboard" : "Kod panoya kopyalandı";
    const toastFailed = isEn ? "Copy failed" : "Kopyalama başarısız";

    pres.forEach((pre) => {
      if (pre.closest(".reader-mermaid-box")) return;
      if (pre.parentElement && pre.parentElement.classList.contains("reader-code-wrap")) {
        const existingBtn = pre.parentElement.querySelector(".reader-copy-btn");
        if (existingBtn && !existingBtn.classList.contains("is-copied")) {
          existingBtn.textContent = labelCopy;
        }
        return;
      }

      const wrap = document.createElement("div");
      wrap.className = "reader-code-wrap";

      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "reader-copy-btn";
      btn.textContent = labelCopy;
      btn.setAttribute("aria-label", labelCopy);

      btn.addEventListener("click", () => {
        const codeEl = pre.querySelector("code");
        const text = (codeEl || pre).textContent || "";
        copyTextToClipboard(text)
          .then(() => {
            btn.textContent = labelCopied;
            btn.classList.add("is-copied");
            toast(toastCopied);
            setTimeout(() => {
              btn.classList.remove("is-copied");
              btn.textContent = labelCopy;
            }, 1600);
          })
          .catch(() => {
            toast(toastFailed);
          });
      });

      if (pre.parentNode) {
        pre.parentNode.insertBefore(wrap, pre);
        wrap.appendChild(btn);
        wrap.appendChild(pre);
      }
    });
  }

  // ------------------------------------------------------------------
  // 4. DETERMINISTIC TOC + READING TIME + PROGRESS BAR
  // ------------------------------------------------------------------
  function slugifyHeading(text) {
    const trMap = {
      ğ: "g",
      Ğ: "g",
      ü: "u",
      Ü: "u",
      ş: "s",
      Ş: "s",
      ı: "i",
      İ: "i",
      ö: "o",
      Ö: "o",
      ç: "c",
      Ç: "c"
    };
    const ascii = String(text || "")
      .replace(/[ğĞüÜşŞıİöÖçÇ]/g, (ch) => trMap[ch] || ch)
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-+|-+$/g, "");
    return ascii || "section";
  }

  function collectHeadingsWithDeterministicIds(articleEl) {
    const headings = Array.from(articleEl.querySelectorAll("h1, h2, h3"));
    const usedIds = new Set();

    headings.forEach((h) => {
      if (h.id && !usedIds.has(h.id)) {
        usedIds.add(h.id);
        return;
      }
      const base = `sec-${slugifyHeading(h.textContent)}`;
      let candidate = base;
      let idx = 2;
      while (usedIds.has(candidate)) {
        candidate = `${base}-${idx++}`;
      }
      h.id = candidate;
      usedIds.add(candidate);
    });

    return headings.map((h) => ({
      el: h,
      id: h.id,
      level: Number(h.tagName.slice(1)) || 2,
      text: (h.textContent || "").trim()
    }));
  }

  function computeWordCount(articleEl) {
    const clone = articleEl.cloneNode(true);
    clone.querySelectorAll(".reader-pro-meta, .reader-toc-sidebar, script, style").forEach((el) => el.remove());
    const text = (clone.textContent || "").trim();
    if (!text) return 0;
    return text.split(/\s+/).filter(Boolean).length;
  }

  function renderMetaBadge(articleEl, isEn) {
    const words = computeWordCount(articleEl);
    const mins = Math.max(1, Math.ceil(words / 200));
    const readText = isEn ? `~${mins} min read` : `~${mins} dk okuma`;
    const wordText = isEn ? `${words} words` : `${words} kelime`;

    let metaEl = articleEl.querySelector('[data-uaos-reader-pro="meta"]');
    if (!metaEl) {
      metaEl = document.createElement("div");
      metaEl.className = "reader-pro-meta";
      metaEl.dataset.uaosReaderPro = "meta";
      articleEl.insertBefore(metaEl, articleEl.firstChild);
    }
    metaEl.innerHTML = `<span class="reader-read-time-badge">⏱ ${defaultEscapeHtml(readText)}</span><span class="reader-word-count">${defaultEscapeHtml(
      wordText
    )}</span>`;
  }

  function renderTocSidebar(articleEl, headings, scrollEl, esc, isEn) {
    const tocMount = typeof document !== "undefined" ? document.getElementById("reader-toc-mount") : null;

    // Remove previous sidebars inside mount or articleEl for idempotency
    if (tocMount) {
      tocMount.querySelectorAll(".reader-toc-sidebar").forEach((el) => el.remove());
    }
    articleEl.querySelectorAll(".reader-toc-sidebar").forEach((el) => el.remove());

    const sidebar = document.createElement("nav");
    sidebar.className = "reader-toc-sidebar";
    sidebar.setAttribute("aria-label", isEn ? "Table of Contents" : "İçindekiler");

    const titleTxt = isEn ? "Contents" : "İçindekiler";
    const toggleTxtCollapse = isEn ? "Hide" : "Gizle";
    const toggleTxtExpand = isEn ? "Show" : "Göster";

    const listHtml = headings.length
      ? headings
          .map(
            (h) =>
              `<a class="reader-toc-link lvl-${h.level}" href="#${esc(h.id)}" data-toc-target="${esc(h.id)}">${esc(
                h.text
              )}</a>`
          )
          .join("")
      : `<div class="reader-toc-empty">${esc(isEn ? "No section headings" : "Alt başlık bulunmuyor")}</div>`;

    sidebar.innerHTML = `
      <div class="reader-toc-header">
        <span class="reader-toc-sidebar-title">${esc(titleTxt)}</span>
        <button class="reader-toc-toggle" type="button" aria-expanded="true">${esc(toggleTxtCollapse)}</button>
      </div>
      <div class="reader-toc-list">${listHtml}</div>
    `;

    const toggleBtn = sidebar.querySelector(".reader-toc-toggle");
    toggleBtn.addEventListener("click", () => {
      const collapsed = sidebar.classList.toggle("is-collapsed");
      toggleBtn.setAttribute("aria-expanded", collapsed ? "false" : "true");
      toggleBtn.textContent = collapsed ? toggleTxtExpand : toggleTxtCollapse;
    });

    sidebar.addEventListener("click", (ev) => {
      const link = ev.target && ev.target.closest ? ev.target.closest("[data-toc-target]") : null;
      if (!link) return;
      ev.preventDefault();
      const targetId = link.getAttribute("data-toc-target");
      const targetEl =
        headings.find((h) => h.id === targetId)?.el ||
        (typeof document !== "undefined" ? document.getElementById(targetId) : null);
      if (!targetEl) return;

      sidebar.querySelectorAll(".reader-toc-link").forEach((a) => {
        const match = a === link;
        a.classList.toggle("is-active", match);
        if (match) a.setAttribute("aria-current", "true");
        else a.removeAttribute("aria-current");
      });

      if (scrollEl && typeof scrollEl.scrollTo === "function" && scrollEl.scrollHeight > scrollEl.clientHeight) {
        const containerRect = scrollEl.getBoundingClientRect ? scrollEl.getBoundingClientRect() : { top: 0 };
        const targetRect = targetEl.getBoundingClientRect ? targetEl.getBoundingClientRect() : { top: 0 };
        const destTop = Math.max(0, scrollEl.scrollTop + (targetRect.top - containerRect.top) - 16);
        scrollEl.scrollTo({ top: destTop, behavior: "smooth" });
      } else if (typeof targetEl.scrollIntoView === "function") {
        targetEl.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });

    if (tocMount) {
      tocMount.appendChild(sidebar);
    } else {
      const metaNode = articleEl.querySelector('[data-uaos-reader-pro="meta"]');
      if (metaNode && metaNode.nextSibling) {
        articleEl.insertBefore(sidebar, metaNode.nextSibling);
      } else {
        articleEl.insertBefore(sidebar, articleEl.firstChild);
      }
    }

    return sidebar;
  }

  function resolveScrollContainer(articleEl, ctx) {
    if (ctx && ctx.containerEl) return ctx.containerEl;
    if (articleEl.closest) {
      const body = articleEl.closest(".reader-body");
      if (body) return body;
      const content = articleEl.closest(".reader-content");
      if (content) return content;
    }
    return articleEl;
  }

  function bindScrollTracking(scrollEl, headings, sidebar) {
    if (!scrollEl) return;

    // Remove previous listener on this element and any prior tracked scrollEl
    if (activeScrollCleanup) {
      activeScrollCleanup();
      activeScrollCleanup = null;
    }
    const existing = scrollListeners.get(scrollEl);
    if (existing) {
      scrollEl.removeEventListener("scroll", existing);
      scrollListeners.delete(scrollEl);
    }

    const updateProgressAndActiveHeading = () => {
      const maxScroll = Math.max(0, (scrollEl.scrollHeight || 0) - (scrollEl.clientHeight || 0));
      const pct = maxScroll > 0 ? Math.min(100, Math.max(0, ((scrollEl.scrollTop || 0) / maxScroll) * 100)) : 0;
      const pctStr = `${pct.toFixed(1)}%`;

      if (typeof document !== "undefined") {
        const fillEl = document.getElementById("reader-progress-fill");
        if (fillEl) fillEl.style.width = pctStr;
        const barEl = document.getElementById("reader-progress-bar");
        if (barEl) barEl.style.width = pctStr;
      }

      if (sidebar && headings.length) {
        const scrollRect = scrollEl.getBoundingClientRect ? scrollEl.getBoundingClientRect() : { top: 0 };
        let activeId = headings[0].id;
        for (let i = 0; i < headings.length; i++) {
          const hEl = headings[i].el;
          const rect = hEl.getBoundingClientRect ? hEl.getBoundingClientRect() : null;
          const relTop = rect ? rect.top - scrollRect.top : hEl.offsetTop - (scrollEl.scrollTop || 0);
          if (relTop <= 48) {
            activeId = headings[i].id;
          } else {
            break;
          }
        }
        sidebar.querySelectorAll(".reader-toc-link").forEach((link) => {
          const isMatch = link.getAttribute("data-toc-target") === activeId;
          link.classList.toggle("is-active", isMatch);
          if (isMatch) link.setAttribute("aria-current", "true");
          else link.removeAttribute("aria-current");
        });
      }
    };

    scrollEl.addEventListener("scroll", updateProgressAndActiveHeading, { passive: true });
    scrollListeners.set(scrollEl, updateProgressAndActiveHeading);
    activeScrollCleanup = () => {
      scrollEl.removeEventListener("scroll", updateProgressAndActiveHeading);
      scrollListeners.delete(scrollEl);
    };

    updateProgressAndActiveHeading();
  }

  // ------------------------------------------------------------------
  // 5. FONT SCALE & PRINT CONTROLS
  // ------------------------------------------------------------------
  function clampFontScale(val) {
    const num = Number(val);
    if (!Number.isFinite(num)) return FONT_SCALE_DEFAULT;
    return Math.min(FONT_SCALE_MAX, Math.max(FONT_SCALE_MIN, Math.round(num * 100) / 100));
  }

  function loadFontScale() {
    try {
      if (typeof localStorage !== "undefined") {
        const raw = localStorage.getItem(FONT_SCALE_STORAGE_KEY);
        if (raw !== null) return clampFontScale(parseFloat(raw));
      }
    } catch (_err) {
      /* ignore restricted storage */
    }
    return FONT_SCALE_DEFAULT;
  }

  function saveFontScale(scale) {
    try {
      if (typeof localStorage !== "undefined") {
        localStorage.setItem(FONT_SCALE_STORAGE_KEY, scale.toFixed(2));
      }
    } catch (_err) {
      /* ignore restricted storage */
    }
  }

  function applyFontScale(articleEl, scale) {
    const clamped = clampFontScale(scale);
    articleEl.style.fontSize = `${clamped.toFixed(2)}rem`;
    articleEl.dataset.fontScale = clamped.toFixed(2);
    return clamped;
  }

  function bindControlButton(el, handler) {
    if (!el) return;
    const prev = controlListeners.get(el);
    if (prev) el.removeEventListener("click", prev);
    el.addEventListener("click", handler);
    controlListeners.set(el, handler);
  }

  function wireFontAndPrintControls(articleEl) {
    let currentScale = applyFontScale(articleEl, loadFontScale());
    if (typeof document === "undefined") return;

    const decBtn = document.getElementById("reader-font-dec");
    const incBtn = document.getElementById("reader-font-inc");
    const printBtn = document.getElementById("reader-print-btn");

    const syncDisabled = () => {
      if (decBtn) decBtn.disabled = currentScale <= FONT_SCALE_MIN;
      if (incBtn) incBtn.disabled = currentScale >= FONT_SCALE_MAX;
    };

    if (decBtn) {
      bindControlButton(decBtn, () => {
        currentScale = applyFontScale(articleEl, currentScale - FONT_SCALE_STEP);
        saveFontScale(currentScale);
        syncDisabled();
      });
    }

    if (incBtn) {
      bindControlButton(incBtn, () => {
        currentScale = applyFontScale(articleEl, currentScale + FONT_SCALE_STEP);
        saveFontScale(currentScale);
        syncDisabled();
      });
    }

    if (printBtn) {
      bindControlButton(printBtn, () => {
        if (typeof global.print === "function") global.print();
      });
    }

    syncDisabled();
  }

  // ------------------------------------------------------------------
  // 6. MAIN ENTRYPOINT: enhance(articleEl, ctx)
  // ------------------------------------------------------------------
  function enhance(articleEl, ctx) {
    if (!articleEl) return;
    injectStylesOnce();
    bindDelegatedMermaidToggle();

    const { ctx: safeCtx, esc, isEn, toast } = getHelpers(ctx);

    // 1. Offline Mermaid diagrams (before generic <pre> code wrapping)
    enhanceMermaidBlocks(articleEl, esc, isEn);

    // 2. Code block copy buttons (idempotent)
    enhanceCodeBlocks(articleEl, isEn, toast);

    // 3. Offline KaTeX-lite math rendering in text nodes & .math-block
    enhanceMathInArticle(articleEl, esc);

    // 4. Deterministic heading IDs, reading time badge, and collapsible TOC
    const headings = collectHeadingsWithDeterministicIds(articleEl);
    renderMetaBadge(articleEl, isEn);
    const scrollEl = resolveScrollContainer(articleEl, safeCtx);
    const sidebar = renderTocSidebar(articleEl, headings, scrollEl, esc, isEn);

    // 5. Scroll progress bar & active TOC highlight (leak-safe)
    bindScrollTracking(scrollEl, headings, sidebar);

    // 6. Font size & print buttons
    wireFontAndPrintControls(articleEl);
  }

  global.UAOSReaderPro = {
    enhance,
    formatMath(tex) {
      return formatMath(tex, defaultEscapeHtml);
    },
    renderMermaidOffline(code) {
      return renderMermaidOffline(code, { escapeHtml: defaultEscapeHtml, isEn: false });
    }
  };
})(typeof window !== "undefined" ? window : globalThis);
