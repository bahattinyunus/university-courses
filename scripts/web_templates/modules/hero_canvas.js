(function (global) {
  "use strict";

  const NODE_MIN = 26;
  const NODE_MAX = 38;
  const COUNTER_DURATION_MS = 650;

  const PALETTES = {
    dark: {
      gold: "212, 175, 55",
      goldBright: "253, 230, 138",
      cyan: "18, 214, 223",
      emerald: "52, 211, 153",
      ringOuter: "rgba(212, 175, 55, 0.19)",
      ringMid: "rgba(18, 214, 223, 0.16)",
      ringInner: "rgba(212, 175, 55, 0.13)",
      tick: "rgba(212, 175, 55, 0.24)",
      reticle: "rgba(18, 214, 223, 0.16)",
      edgePrimaryAlpha: 0.22,
      edgeSecondaryAlpha: 0.16,
      nodeAlphaMin: 0.38,
      nodeAlphaMax: 0.88,
      haloAlpha: 0.20,
      pointerGlow: "rgba(18, 214, 223, 0.10)"
    },
    light: {
      gold: "154, 107, 14",
      goldBright: "116, 77, 6",
      cyan: "11, 114, 133",
      emerald: "15, 118, 110",
      ringOuter: "rgba(154, 107, 14, 0.15)",
      ringMid: "rgba(11, 114, 133, 0.14)",
      ringInner: "rgba(154, 107, 14, 0.11)",
      tick: "rgba(154, 107, 14, 0.20)",
      reticle: "rgba(11, 114, 133, 0.14)",
      edgePrimaryAlpha: 0.16,
      edgeSecondaryAlpha: 0.13,
      nodeAlphaMin: 0.34,
      nodeAlphaMax: 0.72,
      haloAlpha: 0.12,
      pointerGlow: "rgba(11, 114, 133, 0.08)"
    }
  };

  const countedElements = typeof WeakSet === "function" ? new WeakSet() : null;

  const state = {
    mounted: false,
    container: null,
    canvas: null,
    ctx: null,
    getTheme: null,
    width: 0,
    height: 0,
    dpr: 1,
    nodes: [],
    rafId: null,
    lastTime: 0,
    elapsed: 0,
    px: 0,
    py: 0,
    targetPx: 0,
    targetPy: 0,
    pointerX: 0,
    pointerY: 0,
    pointerActive: false,
    resizeObserver: null,
    themeObserver: null,
    mql: null,
    appliedRelativePosition: false,
    prevInlinePosition: "",
    onMouseMove: null,
    onMouseLeave: null,
    onWindowResize: null,
    onVisibilityChange: null,
    onMotionChange: null
  };

  function clamp(val, min, max) {
    return val < min ? min : val > max ? max : val;
  }

  function getReducedMotionQuery() {
    if (typeof window === "undefined" || typeof window.matchMedia !== "function") {
      return null;
    }
    try {
      return window.matchMedia("(prefers-reduced-motion: reduce)");
    } catch (_) {
      return null;
    }
  }

  function isReducedMotion() {
    const mql = state.mql || getReducedMotionQuery();
    return Boolean(mql && mql.matches);
  }

  function isDocumentHidden() {
    return typeof document !== "undefined" && Boolean(document.hidden);
  }

  function resolveTheme() {
    if (typeof state.getTheme === "function") {
      try {
        const theme = state.getTheme();
        if (theme === "light" || theme === "dark") {
          return theme;
        }
      } catch (_) {
        // Ignore user callback errors and fall back to DOM attribute
      }
    }
    if (typeof document !== "undefined" && document.documentElement) {
      if (document.documentElement.getAttribute("data-theme") === "light") {
        return "light";
      }
    }
    return "dark";
  }

  function targetNodeCount(width) {
    return clamp(Math.round(width / 34), NODE_MIN, NODE_MAX);
  }

  function createNode(width, height, index, total) {
    const cols = Math.max(4, Math.ceil(Math.sqrt(total * 1.4)));
    const rows = Math.max(3, Math.ceil(total / cols));
    const col = index % cols;
    const row = Math.floor(index / cols) % rows;
    const cellW = width / cols;
    const cellH = height / rows;
    const x = clamp((col + 0.15 + Math.random() * 0.7) * cellW, 8, Math.max(8, width - 8));
    const y = clamp((row + 0.15 + Math.random() * 0.7) * cellH, 8, Math.max(8, height - 8));

    const angle = Math.random() * Math.PI * 2;
    const speed = 0.011 + Math.random() * 0.016;
    const roll = Math.random();
    const tone = roll < 0.44 ? "gold" : roll < 0.88 ? "cyan" : "emerald";
    const anchor = Math.random() < 0.2;

    return {
      x: x,
      y: y,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed,
      radius: anchor ? 2.1 + Math.random() * 0.8 : 1.15 + Math.random() * 1.05,
      tone: tone,
      anchor: anchor,
      depth: 0.35 + Math.random() * 0.65,
      phase: Math.random() * Math.PI * 2,
      twinkleSpeed: 0.001 + Math.random() * 0.0016
    };
  }

  function syncNodesToSize(prevW, prevH, nextW, nextH) {
    const desired = targetNodeCount(nextW);
    if (state.nodes.length === 0) {
      for (let i = 0; i < desired; i += 1) {
        state.nodes.push(createNode(nextW, nextH, i, desired));
      }
      return;
    }

    if (prevW > 0 && prevH > 0) {
      const sx = nextW / prevW;
      const sy = nextH / prevH;
      for (let i = 0; i < state.nodes.length; i += 1) {
        state.nodes[i].x = clamp(state.nodes[i].x * sx, 0, nextW);
        state.nodes[i].y = clamp(state.nodes[i].y * sy, 0, nextH);
      }
    }

    while (state.nodes.length < desired) {
      state.nodes.push(createNode(nextW, nextH, state.nodes.length, desired));
    }
    if (state.nodes.length > desired) {
      state.nodes.length = desired;
    }
  }

  function measureContainer() {
    if (!state.container) {
      return { width: 0, height: 0 };
    }
    let width = state.container.clientWidth || 0;
    let height = state.container.clientHeight || 0;
    if ((!width || !height) && typeof state.container.getBoundingClientRect === "function") {
      const rect = state.container.getBoundingClientRect();
      width = width || Math.round(rect.width || 0);
      height = height || Math.round(rect.height || 0);
    }
    return {
      width: Math.max(0, Math.floor(width)),
      height: Math.max(0, Math.floor(height))
    };
  }

  function syncCanvasSize() {
    if (!state.canvas || !state.container) {
      return false;
    }
    const dims = measureContainer();
    const prevW = state.width;
    const prevH = state.height;
    const dpr = typeof window !== "undefined" ? clamp(window.devicePixelRatio || 1, 1, 2) : 1;

    state.width = dims.width;
    state.height = dims.height;
    state.dpr = dpr;

    if (dims.width === 0 || dims.height === 0) {
      state.canvas.width = 0;
      state.canvas.height = 0;
      return false;
    }

    const targetPixelW = Math.round(dims.width * dpr);
    const targetPixelH = Math.round(dims.height * dpr);
    if (state.canvas.width !== targetPixelW || state.canvas.height !== targetPixelH) {
      state.canvas.width = targetPixelW;
      state.canvas.height = targetPixelH;
    }

    syncNodesToSize(prevW, prevH, dims.width, dims.height);
    return true;
  }

  function stopLoop() {
    if (state.rafId !== null && typeof cancelAnimationFrame === "function") {
      cancelAnimationFrame(state.rafId);
    }
    state.rafId = null;
    state.lastTime = 0;
  }

  function drawAstrolabe(ctx, width, height, palette, elapsed) {
    const centerX = (width < 640 ? width * 0.5 : width * 0.77) + state.px * 10;
    const centerY = height * 0.48 + state.py * 8;
    const baseR = clamp(Math.min(width, height) * 0.42, 84, 240);

    ctx.save();
    ctx.translate(centerX, centerY);

    // Outer dashed degree ring
    ctx.save();
    ctx.rotate(elapsed * 0.000045);
    ctx.strokeStyle = palette.ringOuter;
    ctx.lineWidth = 1;
    ctx.setLineDash([4, 9]);
    ctx.beginPath();
    ctx.arc(0, 0, baseR, 0, Math.PI * 2);
    ctx.stroke();
    ctx.setLineDash([]);

    // Cardinal / 15-degree notches
    ctx.strokeStyle = palette.tick;
    for (let deg = 0; deg < 360; deg += 15) {
      const rad = (deg * Math.PI) / 180;
      const inner = deg % 45 === 0 ? baseR - 7 : baseR - 3.5;
      ctx.beginPath();
      ctx.moveTo(Math.cos(rad) * inner, Math.sin(rad) * inner);
      ctx.lineTo(Math.cos(rad) * baseR, Math.sin(rad) * baseR);
      ctx.stroke();
    }
    ctx.restore();

    // Middle orbital ring + opposing highlight arcs + 2 orbital pips
    const midR = baseR * 0.73;
    ctx.save();
    ctx.rotate(-elapsed * 0.00007);
    ctx.strokeStyle = palette.ringMid;
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.arc(0, 0, midR, 0, Math.PI * 2);
    ctx.stroke();

    ctx.strokeStyle = "rgba(" + palette.cyan + ", 0.28)";
    ctx.lineWidth = 1.4;
    ctx.beginPath();
    ctx.arc(0, 0, midR, -0.35, 0.55);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(0, 0, midR, Math.PI - 0.35, Math.PI + 0.55);
    ctx.stroke();

    const pip1X = Math.cos(0.55) * midR;
    const pip1Y = Math.sin(0.55) * midR;
    const pip2X = Math.cos(Math.PI + 0.55) * midR;
    const pip2Y = Math.sin(Math.PI + 0.55) * midR;

    ctx.fillStyle = "rgba(" + palette.cyan + ", 0.75)";
    ctx.beginPath();
    ctx.arc(pip1X, pip1Y, 2.2, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "rgba(" + palette.gold + ", 0.75)";
    ctx.beginPath();
    ctx.arc(pip2X, pip2Y, 2.2, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    // Inner elliptical astrolabe ring + subtle reticle
    const innerR = baseR * 0.45;
    ctx.save();
    ctx.rotate(0.28 + elapsed * 0.00009);
    ctx.strokeStyle = palette.ringInner;
    ctx.lineWidth = 0.9;
    ctx.setLineDash([2, 6]);
    ctx.beginPath();
    if (typeof ctx.ellipse === "function") {
      ctx.ellipse(0, 0, innerR, innerR * 0.76, 0, 0, Math.PI * 2);
    } else {
      ctx.arc(0, 0, innerR, 0, Math.PI * 2);
    }
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.restore();

    // Faint central observatory crosshair
    ctx.strokeStyle = palette.reticle;
    ctx.lineWidth = 0.8;
    const cross = Math.min(18, innerR * 0.35);
    ctx.beginPath();
    ctx.moveTo(-cross, 0);
    ctx.lineTo(cross, 0);
    ctx.moveTo(0, -cross);
    ctx.lineTo(0, cross);
    ctx.stroke();

    ctx.restore();
  }

  function renderFrame(dt) {
    if (!state.ctx || state.width <= 0 || state.height <= 0) {
      return;
    }

    const ctx = state.ctx;
    const width = state.width;
    const height = state.height;
    const palette = PALETTES[resolveTheme()] || PALETTES.dark;
    const reduced = isReducedMotion();

    if (!reduced && dt > 0) {
      state.elapsed += dt;
      const ease = 1 - Math.pow(0.92, dt / 16.667);
      state.px += (state.targetPx - state.px) * ease;
      state.py += (state.targetPy - state.py) * ease;

      const margin = 18;
      for (let i = 0; i < state.nodes.length; i += 1) {
        const n = state.nodes[i];
        n.x += n.vx * dt;
        n.y += n.vy * dt;

        if (n.x < -margin) n.x = width + margin;
        else if (n.x > width + margin) n.x = -margin;

        if (n.y < -margin) n.y = height + margin;
        else if (n.y > height + margin) n.y = -margin;
      }
    }

    ctx.save();
    ctx.setTransform(state.dpr, 0, 0, state.dpr, 0, 0);
    ctx.clearRect(0, 0, width, height);

    // Subtle pointer ambient aura when hovering
    if (state.pointerActive && !reduced) {
      const grad = ctx.createRadialGradient(
        state.pointerX,
        state.pointerY,
        0,
        state.pointerX,
        state.pointerY,
        150
      );
      grad.addColorStop(0, palette.pointerGlow);
      grad.addColorStop(1, "rgba(0, 0, 0, 0)");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, width, height);
    }

    // Orbital astrolabe rings behind constellation graph
    drawAstrolabe(ctx, width, height, palette, state.elapsed);

    // Compute parallax-displaced node screen coordinates
    const nodes = state.nodes;
    const count = nodes.length;
    const sx = new Array(count);
    const sy = new Array(count);
    for (let i = 0; i < count; i += 1) {
      const n = nodes[i];
      const parallaxScale = reduced ? 0 : n.depth;
      sx[i] = n.x + state.px * 14 * parallaxScale;
      sy[i] = n.y + state.py * 10 * parallaxScale;
    }

    // Constellation edges within threshold distance
    const linkDist = clamp(width * 0.135, 108, 158);
    const linkDistSq = linkDist * linkDist;
    ctx.lineWidth = 0.75;

    for (let i = 0; i < count; i += 1) {
      const x1 = sx[i];
      const y1 = sy[i];
      for (let j = i + 1; j < count; j += 1) {
        const dx = sx[j] - x1;
        const dy = sy[j] - y1;
        const dSq = dx * dx + dy * dy;
        if (dSq < linkDistSq) {
          const ratio = 1 - Math.sqrt(dSq) / linkDist;
          const isGoldPair = nodes[i].tone === "gold" || nodes[j].tone === "gold";
          const rgb = isGoldPair ? palette.gold : palette.cyan;
          const baseAlpha = isGoldPair ? palette.edgePrimaryAlpha : palette.edgeSecondaryAlpha;
          ctx.strokeStyle = "rgba(" + rgb + ", " + (ratio * baseAlpha).toFixed(3) + ")";
          ctx.beginPath();
          ctx.moveTo(x1, y1);
          ctx.lineTo(sx[j], sy[j]);
          ctx.stroke();
        }
      }

      // Subtle pointer tether to nearby nodes
      if (state.pointerActive && !reduced) {
        const pdx = state.pointerX - x1;
        const pdy = state.pointerY - y1;
        const pDistSq = pdx * pdx + pdy * pdy;
        const pointerThreshold = linkDist * 0.95;
        if (pDistSq < pointerThreshold * pointerThreshold) {
          const pRatio = 1 - Math.sqrt(pDistSq) / pointerThreshold;
          ctx.strokeStyle = "rgba(" + palette.gold + ", " + (pRatio * 0.22).toFixed(3) + ")";
          ctx.beginPath();
          ctx.moveTo(x1, y1);
          ctx.lineTo(state.pointerX, state.pointerY);
          ctx.stroke();
        }
      }
    }

    // Constellation star nodes
    for (let i = 0; i < count; i += 1) {
      const n = nodes[i];
      const x = sx[i];
      const y = sy[i];
      const pulse = reduced
        ? 0.72
        : 0.55 + 0.45 * Math.sin(state.elapsed * n.twinkleSpeed + n.phase);
      const alpha = palette.nodeAlphaMin + pulse * (palette.nodeAlphaMax - palette.nodeAlphaMin);
      const rgb =
        n.tone === "gold"
          ? n.anchor
            ? palette.goldBright
            : palette.gold
          : n.tone === "emerald"
            ? palette.emerald
            : palette.cyan;

      if (n.anchor) {
        ctx.fillStyle = "rgba(" + rgb + ", " + (palette.haloAlpha * pulse).toFixed(3) + ")";
        ctx.beginPath();
        ctx.arc(x, y, n.radius * 3.1, 0, Math.PI * 2);
        ctx.fill();
      }

      ctx.fillStyle = "rgba(" + rgb + ", " + alpha.toFixed(3) + ")";
      ctx.beginPath();
      ctx.arc(x, y, n.radius, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.restore();
  }

  function tick(timestamp) {
    if (!state.mounted) {
      stopLoop();
      return;
    }
    if (isReducedMotion() || isDocumentHidden() || state.width <= 0 || state.height <= 0) {
      stopLoop();
      if (isReducedMotion() && state.width > 0 && state.height > 0) {
        renderFrame(0);
      }
      return;
    }

    const dt = state.lastTime ? clamp(timestamp - state.lastTime, 0, 64) : 16.667;
    state.lastTime = timestamp;
    renderFrame(dt);

    if (typeof requestAnimationFrame === "function") {
      state.rafId = requestAnimationFrame(tick);
    }
  }

  function scheduleRender() {
    if (!state.mounted) {
      return;
    }
    if (state.width <= 0 || state.height <= 0) {
      stopLoop();
      return;
    }
    if (isReducedMotion()) {
      stopLoop();
      renderFrame(0);
      return;
    }
    if (isDocumentHidden()) {
      stopLoop();
      return;
    }
    if (state.rafId === null && typeof requestAnimationFrame === "function") {
      state.lastTime = 0;
      state.rafId = requestAnimationFrame(tick);
    } else if (typeof requestAnimationFrame !== "function") {
      renderFrame(0);
    }
  }

  function handleResize() {
    if (!state.mounted) {
      return;
    }
    const ready = syncCanvasSize();
    if (!ready) {
      stopLoop();
      return;
    }
    if (isReducedMotion()) {
      renderFrame(0);
    } else {
      scheduleRender();
    }
  }

  function mount(containerEl, getTheme) {
    destroy();

    if (!containerEl || typeof containerEl.prepend !== "function") {
      return;
    }
    if (typeof document === "undefined" || typeof document.createElement !== "function") {
      return;
    }

    // Remove any orphaned canvas layers from previous renders
    if (typeof containerEl.querySelectorAll === "function") {
      const existing = containerEl.querySelectorAll("canvas.hero-canvas-layer");
      for (let i = 0; i < existing.length; i += 1) {
        if (existing[i] && typeof existing[i].remove === "function") {
          existing[i].remove();
        } else if (existing[i] && existing[i].parentNode) {
          existing[i].parentNode.removeChild(existing[i]);
        }
      }
    }

    // Ensure positioning context for absolute full-bleed canvas
    if (typeof window !== "undefined" && typeof window.getComputedStyle === "function") {
      try {
        const computed = window.getComputedStyle(containerEl);
        if (computed && (!computed.position || computed.position === "static")) {
          state.prevInlinePosition = containerEl.style ? containerEl.style.position : "";
          state.appliedRelativePosition = true;
          if (containerEl.style) {
            containerEl.style.position = "relative";
          }
        }
      } catch (_) {
        // Ignore getComputedStyle failures in minimal mock environments
      }
    }

    const canvas = document.createElement("canvas");
    canvas.className = "hero-canvas-layer";
    canvas.setAttribute("aria-hidden", "true");
    if (canvas.style) {
      canvas.style.position = "absolute";
      canvas.style.inset = "0";
      canvas.style.width = "100%";
      canvas.style.height = "100%";
      canvas.style.pointerEvents = "none";
      canvas.style.display = "block";
      canvas.style.zIndex = "0";
    }

    containerEl.prepend(canvas);

    let ctx = null;
    try {
      ctx = typeof canvas.getContext === "function" ? canvas.getContext("2d") : null;
    } catch (_) {
      ctx = null;
    }

    state.mounted = true;
    state.container = containerEl;
    state.canvas = canvas;
    state.ctx = ctx;
    state.getTheme = typeof getTheme === "function" ? getTheme : null;
    state.nodes = [];
    state.elapsed = 0;
    state.px = 0;
    state.py = 0;
    state.targetPx = 0;
    state.targetPy = 0;
    state.pointerActive = false;
    state.mql = getReducedMotionQuery();

    state.onMouseMove = function (e) {
      if (!state.container || !e) return;
      if (typeof state.container.getBoundingClientRect !== "function") return;
      const rect = state.container.getBoundingClientRect();
      if (!rect || rect.width <= 0 || rect.height <= 0) return;
      const relX = e.clientX - rect.left;
      const relY = e.clientY - rect.top;
      state.targetPx = clamp((relX / rect.width - 0.5) * 2, -1, 1);
      state.targetPy = clamp((relY / rect.height - 0.5) * 2, -1, 1);
      state.pointerX = relX;
      state.pointerY = relY;
      state.pointerActive = true;
    };

    state.onMouseLeave = function () {
      state.targetPx = 0;
      state.targetPy = 0;
      state.pointerActive = false;
    };

    if (typeof containerEl.addEventListener === "function") {
      containerEl.addEventListener("mousemove", state.onMouseMove, { passive: true });
      containerEl.addEventListener("mouseleave", state.onMouseLeave, { passive: true });
    }

    if (typeof ResizeObserver === "function") {
      state.resizeObserver = new ResizeObserver(function () {
        handleResize();
      });
      state.resizeObserver.observe(containerEl);
    } else if (typeof window !== "undefined" && typeof window.addEventListener === "function") {
      state.onWindowResize = function () {
        handleResize();
      };
      window.addEventListener("resize", state.onWindowResize, { passive: true });
    }

    state.onVisibilityChange = function () {
      if (!state.mounted) return;
      if (isDocumentHidden()) {
        stopLoop();
      } else {
        scheduleRender();
      }
    };
    if (typeof document.addEventListener === "function") {
      document.addEventListener("visibilitychange", state.onVisibilityChange);
    }

    state.onMotionChange = function () {
      if (!state.mounted) return;
      if (isReducedMotion()) {
        stopLoop();
        if (state.width > 0 && state.height > 0) {
          renderFrame(0);
        }
      } else {
        scheduleRender();
      }
    };
    if (state.mql) {
      if (typeof state.mql.addEventListener === "function") {
        state.mql.addEventListener("change", state.onMotionChange);
      } else if (typeof state.mql.addListener === "function") {
        state.mql.addListener(state.onMotionChange);
      }
    }

    if (typeof MutationObserver === "function" && document.documentElement) {
      state.themeObserver = new MutationObserver(function () {
        if (state.mounted && isReducedMotion() && state.width > 0 && state.height > 0) {
          renderFrame(0);
        }
      });
      state.themeObserver.observe(document.documentElement, {
        attributes: true,
        attributeFilter: ["data-theme"]
      });
    }

    if (syncCanvasSize()) {
      scheduleRender();
    }
  }

  function destroy() {
    stopLoop();

    if (state.resizeObserver && typeof state.resizeObserver.disconnect === "function") {
      state.resizeObserver.disconnect();
    }
    state.resizeObserver = null;

    if (state.themeObserver && typeof state.themeObserver.disconnect === "function") {
      state.themeObserver.disconnect();
    }
    state.themeObserver = null;

    if (state.container && typeof state.container.removeEventListener === "function") {
      if (state.onMouseMove) {
        state.container.removeEventListener("mousemove", state.onMouseMove);
      }
      if (state.onMouseLeave) {
        state.container.removeEventListener("mouseleave", state.onMouseLeave);
      }
    }

    if (
      state.onWindowResize &&
      typeof window !== "undefined" &&
      typeof window.removeEventListener === "function"
    ) {
      window.removeEventListener("resize", state.onWindowResize);
    }

    if (
      state.onVisibilityChange &&
      typeof document !== "undefined" &&
      typeof document.removeEventListener === "function"
    ) {
      document.removeEventListener("visibilitychange", state.onVisibilityChange);
    }

    if (state.mql && state.onMotionChange) {
      if (typeof state.mql.removeEventListener === "function") {
        state.mql.removeEventListener("change", state.onMotionChange);
      } else if (typeof state.mql.removeListener === "function") {
        state.mql.removeListener(state.onMotionChange);
      }
    }

    if (state.appliedRelativePosition && state.container && state.container.style) {
      state.container.style.position = state.prevInlinePosition || "";
    }

    if (state.canvas) {
      if (typeof state.canvas.remove === "function") {
        state.canvas.remove();
      } else if (state.canvas.parentNode) {
        state.canvas.parentNode.removeChild(state.canvas);
      }
    }

    state.mounted = false;
    state.container = null;
    state.canvas = null;
    state.ctx = null;
    state.getTheme = null;
    state.width = 0;
    state.height = 0;
    state.dpr = 1;
    state.nodes = [];
    state.lastTime = 0;
    state.elapsed = 0;
    state.px = 0;
    state.py = 0;
    state.targetPx = 0;
    state.targetPy = 0;
    state.pointerX = 0;
    state.pointerY = 0;
    state.pointerActive = false;
    state.mql = null;
    state.appliedRelativePosition = false;
    state.prevInlinePosition = "";
    state.onMouseMove = null;
    state.onMouseLeave = null;
    state.onWindowResize = null;
    state.onVisibilityChange = null;
    state.onMotionChange = null;
  }

  function parseNumericToken(raw) {
    const trimmed = String(raw || "").trim();
    if (!trimmed) return null;

    let normalized = trimmed;
    let decimals = 0;

    if (/^[+-]?\d{1,3}(,\d{3})+$/.test(trimmed)) {
      normalized = trimmed.replace(/,/g, "");
    } else if (/^[+-]?\d{1,3}(\.\d{3})+$/.test(trimmed)) {
      normalized = trimmed.replace(/\./g, "");
    } else if (/^[+-]?\d{1,3}(,\d{3})+\.\d+$/.test(trimmed)) {
      normalized = trimmed.replace(/,/g, "");
      const parts = normalized.split(".");
      decimals = parts[1] ? parts[1].length : 0;
    } else if (/^[+-]?\d+,\d+$/.test(trimmed)) {
      normalized = trimmed.replace(",", ".");
      const parts = normalized.split(".");
      decimals = parts[1] ? parts[1].length : 0;
    } else if (/^[+-]?\d+\.\d+$/.test(trimmed)) {
      const parts = trimmed.split(".");
      decimals = parts[1] ? parts[1].length : 0;
    } else {
      normalized = trimmed.replace(/,/g, "");
    }

    const num = Number(normalized);
    if (!Number.isFinite(num)) return null;
    return { value: num, decimals: decimals };
  }

  function parseCounterSpec(el) {
    const text = (el.textContent || "").trim();
    const textMatch = text.match(/^([^0-9+-]*?)([+-]?\d[\d.,]*)(.*)$/);
    const dataTarget =
      typeof el.getAttribute === "function" ? el.getAttribute("data-target") : null;
    const explicitPrefix =
      typeof el.getAttribute === "function" ? el.getAttribute("data-prefix") : null;
    const explicitSuffix =
      typeof el.getAttribute === "function" ? el.getAttribute("data-suffix") : null;

    if (dataTarget !== null && dataTarget !== "") {
      const parsedTarget = parseNumericToken(dataTarget);
      if (!parsedTarget) return null;
      return {
        target: parsedTarget.value,
        decimals: parsedTarget.decimals,
        prefix: explicitPrefix !== null ? explicitPrefix : textMatch ? textMatch[1] : "",
        suffix: explicitSuffix !== null ? explicitSuffix : textMatch ? textMatch[3] : ""
      };
    }

    if (!textMatch) return null;
    const parsed = parseNumericToken(textMatch[2]);
    if (!parsed) return null;

    return {
      target: parsed.value,
      decimals: parsed.decimals,
      prefix: explicitPrefix !== null ? explicitPrefix : textMatch[1],
      suffix: explicitSuffix !== null ? explicitSuffix : textMatch[3]
    };
  }

  function formatCounterValue(value, decimals, prefix, suffix) {
    const rounded = decimals > 0 ? Number(value.toFixed(decimals)) : Math.round(value);
    const formatted =
      decimals > 0
        ? rounded.toLocaleString(undefined, {
            minimumFractionDigits: decimals,
            maximumFractionDigits: decimals
          })
        : rounded.toLocaleString();
    return String(prefix || "") + formatted + String(suffix || "");
  }

  function animateCounters(rootEl) {
    if (!rootEl || typeof rootEl.querySelectorAll !== "function") {
      return;
    }

    const nodes = rootEl.querySelectorAll(".hero-stat-val");
    if (!nodes || nodes.length === 0) {
      return;
    }

    const reduced = isReducedMotion() || typeof requestAnimationFrame !== "function";
    const nowFn =
      typeof performance !== "undefined" && typeof performance.now === "function"
        ? function () {
            return performance.now();
          }
        : function () {
            return Date.now();
          };

    for (let i = 0; i < nodes.length; i += 1) {
      const el = nodes[i];
      if (!el) continue;

      if (countedElements) {
        if (countedElements.has(el)) continue;
      } else if (el.dataset && el.dataset.uaosCounted === "1") {
        continue;
      }

      const spec = parseCounterSpec(el);
      if (!spec) continue;

      if (countedElements) {
        countedElements.add(el);
      } else if (el.dataset) {
        el.dataset.uaosCounted = "1";
      }

      const finalText = formatCounterValue(
        spec.target,
        spec.decimals,
        spec.prefix,
        spec.suffix
      );

      if (reduced || spec.target === 0) {
        el.textContent = finalText;
        continue;
      }

      (function (targetEl, targetSpec, targetFinalText) {
        const startTime = nowFn();
        targetEl.textContent = formatCounterValue(
          0,
          targetSpec.decimals,
          targetSpec.prefix,
          targetSpec.suffix
        );

        function step(ts) {
          if (targetEl.isConnected === false) {
            return;
          }
          const currentTs = typeof ts === "number" ? ts : nowFn();
          const progress = clamp((currentTs - startTime) / COUNTER_DURATION_MS, 0, 1);
          const eased = 1 - Math.pow(1 - progress, 3);
          const currentVal = targetSpec.target * eased;

          if (progress >= 1) {
            targetEl.textContent = targetFinalText;
            return;
          }

          targetEl.textContent = formatCounterValue(
            currentVal,
            targetSpec.decimals,
            targetSpec.prefix,
            targetSpec.suffix
          );
          requestAnimationFrame(step);
        }

        requestAnimationFrame(step);
      })(el, spec, finalText);
    }
  }

  global.UAOSHeroCanvas = {
    mount: mount,
    destroy: destroy,
    animateCounters: animateCounters
  };
})(typeof window !== "undefined" ? window : globalThis);
