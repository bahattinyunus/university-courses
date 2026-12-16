function foldTurkish(text: string): string {
  return (text || "")
    .replace(/Ç|ç/g, "c")
    .replace(/Ğ|ğ/g, "g")
    .replace(/İ|I|ı/g, "i")
    .replace(/Ö|ö/g, "o")
    .replace(/Ş|ş/g, "s")
    .replace(/Ü|ü/g, "u")
    .toLowerCase()
    .trim()
}

interface JumpEntry {
  title: string
  sub: string
  kind: string
  href: string
  search: string
}

document.addEventListener("nav", () => {
  const root = document.querySelector<HTMLElement>("[data-ulug-home]")
  if (!root) return

  const cleanups: Array<() => void> = []
  const bind = (
    el: EventTarget | null | undefined,
    type: string,
    handler: EventListenerOrEventListenerObject,
  ) => {
    if (!el) return
    el.addEventListener(type, handler)
    cleanups.push(() => el.removeEventListener(type, handler))
  }

  // 1. Hero Quick-Jump Command Bar
  const heroInput = root.querySelector<HTMLInputElement>("[data-ulug-hero-jump]")
  const heroResults = root.querySelector<HTMLElement>("[data-ulug-hero-results]")

  if (heroInput && heroResults) {
    const entries: JumpEntry[] = []
    const seenHref = new Set<string>()

    const collectLinks = (
      selector: string,
      kind: string,
      getTitle: (el: HTMLAnchorElement) => string,
      getSub: (el: HTMLAnchorElement) => string,
    ) => {
      for (const a of root.querySelectorAll<HTMLAnchorElement>(selector)) {
        const href = a.getAttribute("href")
        if (!href || seenHref.has(href)) continue
        seenHref.add(href)
        const title = getTitle(a).trim()
        const sub = getSub(a).trim()
        const extra = a.dataset.search ?? ""
        entries.push({
          title,
          sub,
          kind,
          href,
          search: `${foldTurkish(title)} ${foldTurkish(sub)} ${extra}`.trim(),
        })
      }
    }

    collectLinks(
      "[data-ulug-dept]",
      "Bölüm",
      (el) => el.querySelector("[data-ulug-dept-name]")?.textContent ?? el.textContent ?? "",
      (el) => el.closest<HTMLElement>("[data-ulug-faculty]")?.dataset.facultyTitle ?? "",
    )
    collectLinks(
      "[data-ulug-faculty] .ulug-stage-title-link",
      "Fakülte",
      (el) => el.textContent ?? "",
      (el) => el.closest<HTMLElement>("[data-ulug-faculty]")?.dataset.pillarTitle ?? "",
    )
    collectLinks(
      "[data-ulug-track-item]",
      "Rota",
      (el) => el.querySelector(".ulug-track-title")?.textContent ?? el.textContent ?? "",
      () => "Polimatik Öğrenme Rotası",
    )
    collectLinks(
      "[data-ulug-lab-item]",
      "Kod Lab",
      (el) => el.querySelector(".ulug-lab-title")?.textContent ?? el.textContent ?? "",
      (el) => el.querySelector(".ulug-lab-meta")?.textContent ?? "Kod Laboratuvarı",
    )
    collectLinks(
      "[data-ulug-mono-item]",
      "Monograf",
      (el) => el.querySelector(".ulug-mono-title")?.textContent ?? el.textContent ?? "",
      (el) => el.querySelector(".ulug-mono-dept")?.textContent ?? "Araştırma Monografı",
    )

    let activeResultIdx = -1

    const closeHeroResults = () => {
      heroResults.hidden = true
      heroResults.innerHTML = ""
      activeResultIdx = -1
    }

    const highlightActiveResult = () => {
      const items = Array.from(heroResults.querySelectorAll<HTMLAnchorElement>(".ulug-jump-item"))
      items.forEach((item, idx) => {
        item.classList.toggle("is-highlighted", idx === activeResultIdx)
      })
    }

    const renderHeroMatches = (query: string) => {
      const folded = foldTurkish(query)
      const tokens = folded ? folded.split(/\s+/).filter(Boolean) : []
      if (tokens.length === 0) {
        closeHeroResults()
        return
      }

      const matches = entries
        .filter((item) => tokens.every((t) => item.search.includes(t)))
        .slice(0, 8)

      heroResults.innerHTML = ""
      activeResultIdx = -1

      if (matches.length === 0) {
        const empty = document.createElement("div")
        empty.className = "ulug-jump-empty"
        empty.textContent = "Doğrudan başlık eşleşmesi bulunamadı."
        heroResults.appendChild(empty)
      } else {
        for (const m of matches) {
          const link = document.createElement("a")
          link.className = "ulug-jump-item internal"
          link.href = m.href

          const badge = document.createElement("span")
          badge.className = "ulug-jump-kind"
          badge.textContent = m.kind

          const body = document.createElement("span")
          body.className = "ulug-jump-text"

          const strong = document.createElement("strong")
          strong.textContent = m.title
          body.appendChild(strong)

          if (m.sub) {
            const sub = document.createElement("small")
            sub.textContent = m.sub
            body.appendChild(sub)
          }

          link.appendChild(badge)
          link.appendChild(body)
          heroResults.appendChild(link)
        }
      }

      const footerBtn = document.createElement("button")
      footerBtn.type = "button"
      footerBtn.className = "ulug-jump-fulltext"
      footerBtn.textContent = "Tüm 685 sayfada tam metin ara (Ctrl K)"
      footerBtn.addEventListener("click", () => {
        closeHeroResults()
        const nativeBtn = document.querySelector<HTMLButtonElement>(".search .search-button")
        if (nativeBtn) {
          nativeBtn.click()
        } else {
          window.dispatchEvent(
            new KeyboardEvent("keydown", { key: "k", ctrlKey: true, bubbles: true }),
          )
        }
      })
      heroResults.appendChild(footerBtn)
      heroResults.hidden = false
    }

    bind(heroInput, "input", () => renderHeroMatches(heroInput.value))
    bind(heroInput, "focus", () => {
      if (heroInput.value.trim()) renderHeroMatches(heroInput.value)
    })
    bind(heroInput, "keydown", (e) => {
      const ev = e as KeyboardEvent
      if (ev.key === "Escape") {
        closeHeroResults()
        heroInput.blur()
        return
      }
      const items = Array.from(heroResults.querySelectorAll<HTMLAnchorElement>(".ulug-jump-item"))
      if (items.length === 0) return
      if (ev.key === "ArrowDown") {
        ev.preventDefault()
        activeResultIdx = (activeResultIdx + 1) % items.length
        highlightActiveResult()
      } else if (ev.key === "ArrowUp") {
        ev.preventDefault()
        activeResultIdx = activeResultIdx <= 0 ? items.length - 1 : activeResultIdx - 1
        highlightActiveResult()
      } else if (ev.key === "Enter") {
        const target = items[activeResultIdx >= 0 ? activeResultIdx : 0]
        if (target) {
          ev.preventDefault()
          target.click()
          closeHeroResults()
        }
      }
    })
    const handleDocClick = (e: MouseEvent) => {
      const target = e.target as Node | null
      if (!target) return
      const wrap = root.querySelector<HTMLElement>(".ulug-jump-box")
      if (wrap && !wrap.contains(target)) {
        closeHeroResults()
      }
    }
    document.addEventListener("click", handleDocClick)
    cleanups.push(() => document.removeEventListener("click", handleDocClick))
  }

  // 2. Master-Detail Observatory Catalog (`#ulug-catalog`)
  const catalogSection = root.querySelector<HTMLElement>("#ulug-catalog")
  const catShell = root.querySelector<HTMLElement>("[data-ulug-catalog-shell]")
  const searchInput = root.querySelector<HTMLInputElement>("[data-ulug-search]")
  const clearBtn = root.querySelector<HTMLButtonElement>("[data-ulug-search-clear]")
  const matchCountEl = root.querySelector<HTMLElement>("[data-ulug-match-count]")
  const emptyEl = root.querySelector<HTMLElement>("[data-ulug-empty]")
  const resetBtn = root.querySelector<HTMLButtonElement>("[data-ulug-reset-filters]")
  const flagshipBtn = root.querySelector<HTMLButtonElement>("[data-ulug-flagship-toggle]")
  const mobileSelect = root.querySelector<HTMLSelectElement>("[data-ulug-mobile-select]")

  const pillarTabs = Array.from(root.querySelectorAll<HTMLButtonElement>("[data-ulug-pillar-tab]"))
  const pillarSelectBtns = Array.from(
    root.querySelectorAll<HTMLButtonElement>("[data-ulug-select-pillar]"),
  )
  const railBtns = Array.from(root.querySelectorAll<HTMLButtonElement>("[data-ulug-rail-btn]"))
  const facultyPanels = Array.from(root.querySelectorAll<HTMLElement>("[data-ulug-faculty]"))

  let activePillar = "all"
  let flagshipOnly = false
  let rawQuery = ""
  let activeFacultyKey = railBtns[0]?.dataset.ulugRailBtn ?? ""

  const applyCatalogState = () => {
    const folded = foldTurkish(rawQuery)
    const tokens = folded ? folded.split(/\s+/).filter(Boolean) : []
    const isSearching = tokens.length > 0

    if (catShell) {
      catShell.classList.toggle("is-searching", isSearching)
    }
    if (clearBtn) {
      clearBtn.hidden = !isSearching
    }
    for (const tab of pillarTabs) {
      const active = tab.dataset.ulugPillarTab === activePillar
      tab.classList.toggle("is-active", active)
      tab.setAttribute("aria-pressed", active ? "true" : "false")
    }
    if (flagshipBtn) {
      flagshipBtn.classList.toggle("is-active", flagshipOnly)
      flagshipBtn.setAttribute("aria-pressed", flagshipOnly ? "true" : "false")
    }

    // Update rail & mobile select visibility in browse mode
    const visibleRailKeys: string[] = []
    for (const rBtn of railBtns) {
      const rKey = rBtn.dataset.ulugRailBtn ?? ""
      const rPillar = rBtn.dataset.pillar ?? ""
      const hasFlagship = Number(rBtn.dataset.flagships ?? "0") > 0
      const rVisible =
        (activePillar === "all" || rPillar === activePillar) && (!flagshipOnly || hasFlagship)
      rBtn.hidden = !rVisible
      if (rVisible) visibleRailKeys.push(rKey)
    }

    if (!isSearching && visibleRailKeys.length > 0 && !visibleRailKeys.includes(activeFacultyKey)) {
      activeFacultyKey = visibleRailKeys[0]
    }

    for (const rBtn of railBtns) {
      const active = !rBtn.hidden && rBtn.dataset.ulugRailBtn === activeFacultyKey
      rBtn.classList.toggle("is-active", active)
      rBtn.setAttribute("aria-selected", active ? "true" : "false")
    }

    if (mobileSelect) {
      for (const opt of Array.from(mobileSelect.options)) {
        opt.hidden = !visibleRailKeys.includes(opt.value)
      }
      if (visibleRailKeys.includes(activeFacultyKey)) {
        mobileSelect.value = activeFacultyKey
      }
    }

    // Evaluate stage panels
    let totalMatchedDepts = 0
    let totalVisibleDeptsAcrossScope = 0
    let visiblePanels = 0

    for (const panel of facultyPanels) {
      const fKey = panel.dataset.ulugFaculty ?? ""
      const fPillar = panel.dataset.pillar ?? ""
      const fSearch = panel.dataset.search ?? ""
      const pillarOk = activePillar === "all" || fPillar === activePillar

      if (!pillarOk) {
        panel.hidden = true
        continue
      }

      const facultyMatchesQuery = isSearching && tokens.every((t) => fSearch.includes(t))
      const deptLinks = Array.from(panel.querySelectorAll<HTMLElement>("[data-ulug-dept]"))

      let panelMatchedDepts = 0
      for (const link of deptLinks) {
        const dSearch = link.dataset.search ?? ""
        const isFlagship = link.dataset.flagship === "1"
        const flagshipOk = !flagshipOnly || isFlagship
        const queryOk =
          !isSearching || facultyMatchesQuery || tokens.every((t) => dSearch.includes(t))

        if (flagshipOk && queryOk) {
          link.hidden = false
          panelMatchedDepts += 1
        } else {
          link.hidden = true
        }
      }

      if (panelMatchedDepts > 0) {
        totalVisibleDeptsAcrossScope += panelMatchedDepts
      }

      if (isSearching) {
        const show = panelMatchedDepts > 0
        panel.hidden = !show
        if (show) {
          visiblePanels += 1
          totalMatchedDepts += panelMatchedDepts
        }
      } else {
        const show = fKey === activeFacultyKey && panelMatchedDepts > 0
        panel.hidden = !show
        if (show) {
          visiblePanels += 1
          totalMatchedDepts = panelMatchedDepts
        }
      }
    }

    if (matchCountEl) {
      if (isSearching) {
        matchCountEl.textContent = `${totalMatchedDepts} bölüm · ${visiblePanels} fakülte eşleşti`
      } else {
        const scopeFacs = visibleRailKeys.length
        matchCountEl.textContent = `${totalVisibleDeptsAcrossScope} bölüm · ${scopeFacs} fakülte`
      }
    }
    if (emptyEl) {
      emptyEl.hidden = visiblePanels > 0
    }
  }

  bind(searchInput, "input", () => {
    rawQuery = searchInput?.value ?? ""
    applyCatalogState()
  })

  bind(clearBtn, "click", () => {
    rawQuery = ""
    if (searchInput) searchInput.value = ""
    applyCatalogState()
    searchInput?.focus()
  })

  for (const tab of pillarTabs) {
    bind(tab, "click", () => {
      activePillar = tab.dataset.ulugPillarTab || "all"
      applyCatalogState()
    })
  }

  for (const rBtn of railBtns) {
    bind(rBtn, "click", () => {
      activeFacultyKey = rBtn.dataset.ulugRailBtn ?? activeFacultyKey
      rawQuery = ""
      if (searchInput) searchInput.value = ""
      applyCatalogState()
    })
  }

  bind(mobileSelect, "change", () => {
    if (mobileSelect?.value) {
      activeFacultyKey = mobileSelect.value
      applyCatalogState()
    }
  })

  for (const selBtn of pillarSelectBtns) {
    bind(selBtn, "click", () => {
      const targetPillar = selBtn.dataset.ulugSelectPillar || "all"
      activePillar = targetPillar
      rawQuery = ""
      if (searchInput) searchInput.value = ""
      const firstInPillar = railBtns.find(
        (b) => targetPillar === "all" || b.dataset.pillar === targetPillar,
      )
      if (firstInPillar?.dataset.ulugRailBtn) {
        activeFacultyKey = firstInPillar.dataset.ulugRailBtn
      }
      applyCatalogState()
      catalogSection?.scrollIntoView({ behavior: "smooth", block: "start" })
    })
  }

  bind(flagshipBtn, "click", () => {
    flagshipOnly = !flagshipOnly
    applyCatalogState()
  })

  bind(resetBtn, "click", () => {
    activePillar = "all"
    flagshipOnly = false
    rawQuery = ""
    if (searchInput) searchInput.value = ""
    activeFacultyKey = railBtns[0]?.dataset.ulugRailBtn ?? ""
    applyCatalogState()
  })

  // 3. 7-Tier Interactive Protocol Timeline (`00-06`)
  const tierTabs = Array.from(root.querySelectorAll<HTMLButtonElement>("[data-ulug-tier-tab]"))
  const tierPanels = Array.from(root.querySelectorAll<HTMLElement>("[data-ulug-tier-panel]"))
  for (const tab of tierTabs) {
    bind(tab, "click", () => {
      const code = tab.dataset.ulugTierTab
      for (const t of tierTabs) {
        const isCurrent = t.dataset.ulugTierTab === code
        t.classList.toggle("is-active", isCurrent)
        t.setAttribute("aria-selected", isCurrent ? "true" : "false")
      }
      for (const panel of tierPanels) {
        const isCurrent = panel.dataset.ulugTierPanel === code
        panel.hidden = !isCurrent
        panel.classList.toggle("is-active", isCurrent)
      }
    })
  }

  // 4. Featured Monographs 6 <-> 12 toggle
  const monosToggle = root.querySelector<HTMLButtonElement>("[data-ulug-monos-toggle]")
  const monosGrid = root.querySelector<HTMLElement>("[data-ulug-monos-grid]")
  bind(monosToggle, "click", () => {
    if (!monosGrid || !monosToggle) return
    const expanded = monosGrid.classList.toggle("is-expanded")
    monosToggle.textContent = expanded ? "İlk 6 Monografa Daralt" : "12 Monografın Tümünü Göster"
    monosToggle.setAttribute("aria-expanded", expanded ? "true" : "false")
  })

  // 5. Mental Models 8 <-> 16 toggle
  const modelsToggle = root.querySelector<HTMLButtonElement>("[data-ulug-models-toggle]")
  const modelsGrid = root.querySelector<HTMLElement>("[data-ulug-models-grid]")
  bind(modelsToggle, "click", () => {
    if (!modelsGrid || !modelsToggle) return
    const expanded = modelsGrid.classList.toggle("is-expanded")
    modelsToggle.textContent = expanded ? "İlk 8 Modele Daralt" : "16 Modelin Tümünü Göster"
    modelsToggle.setAttribute("aria-expanded", expanded ? "true" : "false")
  })

  applyCatalogState()

  window.addCleanup(() => {
    for (const fn of cleanups) fn()
  })
})
