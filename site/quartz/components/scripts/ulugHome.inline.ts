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

  let activePillar = "all"
  let flagshipOnly = false
  let expandAll = false
  let rawQuery = ""
  const expandedCards = new Set<string>()

  const searchInput = root.querySelector<HTMLInputElement>("[data-ulug-search]")
  const clearBtn = root.querySelector<HTMLButtonElement>("[data-ulug-search-clear]")
  const matchCountEl = root.querySelector<HTMLElement>("[data-ulug-match-count]")
  const emptyEl = root.querySelector<HTMLElement>("[data-ulug-empty]")
  const resetBtn = root.querySelector<HTMLButtonElement>("[data-ulug-reset-filters]")
  const flagshipBtn = root.querySelector<HTMLButtonElement>("[data-ulug-flagship-toggle]")
  const expandAllBtn = root.querySelector<HTMLButtonElement>("[data-ulug-expand-all]")
  const pillarTabs = Array.from(root.querySelectorAll<HTMLButtonElement>("[data-ulug-pillar-tab]"))
  const pillarSelectBtns = Array.from(
    root.querySelectorAll<HTMLButtonElement>("[data-ulug-select-pillar]"),
  )
  const facultyCards = Array.from(root.querySelectorAll<HTMLElement>("[data-ulug-faculty]"))
  const catalogSection = root.querySelector<HTMLElement>("#ulug-catalog")

  const syncControlStates = () => {
    for (const tab of pillarTabs) {
      const active = tab.dataset.ulugPillarTab === activePillar
      tab.classList.toggle("is-active", active)
      tab.setAttribute("aria-pressed", active ? "true" : "false")
    }
    if (flagshipBtn) {
      flagshipBtn.classList.toggle("is-active", flagshipOnly)
      flagshipBtn.setAttribute("aria-pressed", flagshipOnly ? "true" : "false")
    }
    if (expandAllBtn) {
      expandAllBtn.classList.toggle("is-active", expandAll)
      expandAllBtn.setAttribute("aria-pressed", expandAll ? "true" : "false")
      expandAllBtn.textContent = expandAll ? "Kartları Daralt" : "Tüm Bölümleri Göster"
    }
    if (clearBtn) {
      clearBtn.hidden = rawQuery.trim().length === 0
    }
  }

  const applyCatalogFilter = () => {
    const folded = foldTurkish(rawQuery)
    const tokens = folded ? folded.split(/\s+/).filter(Boolean) : []
    let visibleDepts = 0
    let visibleFaculties = 0

    for (const card of facultyCards) {
      const fKey = card.dataset.ulugFaculty ?? ""
      const fPillar = card.dataset.pillar ?? ""
      const fSearch = card.dataset.search ?? ""

      const pillarOk = activePillar === "all" || fPillar === activePillar
      if (!pillarOk) {
        card.hidden = true
        continue
      }

      const facultyMatchedByQuery = tokens.length > 0 && tokens.every((t) => fSearch.includes(t))
      const deptLinks = Array.from(card.querySelectorAll<HTMLElement>("[data-ulug-dept]"))
      const isCardExpanded =
        expandAll || expandedCards.has(fKey) || tokens.length > 0 || flagshipOnly

      let matchedInCard = 0
      let hiddenByCollapse = 0

      for (const link of deptLinks) {
        const dSearch = link.dataset.search ?? ""
        const isFlagship = link.dataset.flagship === "1"
        const flagshipOk = !flagshipOnly || isFlagship
        const queryOk =
          tokens.length === 0 ||
          facultyMatchedByQuery ||
          tokens.every((t) => dSearch.includes(t))

        if (flagshipOk && queryOk) {
          link.hidden = false
          const collapse = !isCardExpanded && matchedInCard >= 8
          link.classList.toggle("is-collapsed-dept", collapse)
          if (collapse) hiddenByCollapse += 1
          matchedInCard += 1
        } else {
          link.hidden = true
          link.classList.remove("is-collapsed-dept")
        }
      }

      card.hidden = matchedInCard === 0
      if (matchedInCard > 0) {
        visibleFaculties += 1
        visibleDepts += matchedInCard
      }

      const cardToggleBtn = card.querySelector<HTMLButtonElement>("[data-ulug-expand-card]")
      if (cardToggleBtn) {
        if (tokens.length > 0 || flagshipOnly || expandAll) {
          cardToggleBtn.hidden = true
        } else if (expandedCards.has(fKey)) {
          cardToggleBtn.hidden = false
          cardToggleBtn.textContent = "İlk 8 bölümü göster"
        } else if (hiddenByCollapse > 0) {
          cardToggleBtn.hidden = false
          cardToggleBtn.textContent = `+${hiddenByCollapse} bölüm daha`
        } else {
          cardToggleBtn.hidden = true
        }
      }
    }

    if (matchCountEl) {
      matchCountEl.textContent = `${visibleDepts} bölüm · ${visibleFaculties} fakülte`
    }
    if (emptyEl) {
      emptyEl.hidden = visibleFaculties > 0
    }
    syncControlStates()
  }

  bind(searchInput, "input", () => {
    rawQuery = searchInput?.value ?? ""
    applyCatalogFilter()
  })

  bind(clearBtn, "click", () => {
    rawQuery = ""
    if (searchInput) searchInput.value = ""
    applyCatalogFilter()
    searchInput?.focus()
  })

  for (const tab of pillarTabs) {
    bind(tab, "click", () => {
      activePillar = tab.dataset.ulugPillarTab || "all"
      applyCatalogFilter()
    })
  }

  for (const selBtn of pillarSelectBtns) {
    bind(selBtn, "click", () => {
      activePillar = selBtn.dataset.ulugSelectPillar || "all"
      applyCatalogFilter()
      catalogSection?.scrollIntoView({ behavior: "smooth", block: "start" })
    })
  }

  bind(flagshipBtn, "click", () => {
    flagshipOnly = !flagshipOnly
    applyCatalogFilter()
  })

  bind(expandAllBtn, "click", () => {
    expandAll = !expandAll
    if (!expandAll) expandedCards.clear()
    applyCatalogFilter()
  })

  bind(resetBtn, "click", () => {
    activePillar = "all"
    flagshipOnly = false
    expandAll = false
    rawQuery = ""
    expandedCards.clear()
    if (searchInput) searchInput.value = ""
    applyCatalogFilter()
  })

  for (const card of facultyCards) {
    const fKey = card.dataset.ulugFaculty ?? ""
    const cardBtn = card.querySelector<HTMLButtonElement>("[data-ulug-expand-card]")
    bind(cardBtn, "click", () => {
      if (expandedCards.has(fKey)) {
        expandedCards.delete(fKey)
      } else {
        expandedCards.add(fKey)
      }
      applyCatalogFilter()
    })
  }

  // 7-Tier Protocol Explorer tabs (`00-06`)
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

  // Mental Models grid toggle (`8` <-> `16`)
  const modelsToggle = root.querySelector<HTMLButtonElement>("[data-ulug-models-toggle]")
  const modelsGrid = root.querySelector<HTMLElement>("[data-ulug-models-grid]")
  bind(modelsToggle, "click", () => {
    if (!modelsGrid || !modelsToggle) return
    const expanded = modelsGrid.classList.toggle("is-expanded")
    modelsToggle.textContent = expanded ? "İlk 8 Modele Daralt" : "16 Modelin Tümünü Göster"
    modelsToggle.setAttribute("aria-expanded", expanded ? "true" : "false")
  })

  // Initial pass
  applyCatalogFilter()

  window.addCleanup(() => {
    for (const fn of cleanups) fn()
  })
})
