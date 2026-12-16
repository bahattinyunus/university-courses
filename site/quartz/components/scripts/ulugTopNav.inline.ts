document.addEventListener("nav", () => {
  const searchTriggers = document.querySelectorAll<HTMLButtonElement>("[data-ulug-open-search]")
  const graphTriggers = document.querySelectorAll<HTMLButtonElement>("[data-ulug-open-graph]")
  const themeTriggers = document.querySelectorAll<HTMLButtonElement>("[data-ulug-toggle-theme]")

  const handleOpenSearch = (ev: Event) => {
    ev.preventDefault()
    const nativeBtn = document.querySelector<HTMLButtonElement>(".search .search-button")
    if (nativeBtn) {
      nativeBtn.click()
      return
    }
    window.dispatchEvent(new KeyboardEvent("keydown", { key: "k", ctrlKey: true, bubbles: true }))
  }

  const handleOpenGraph = (ev: Event) => {
    ev.preventDefault()
    const globalBtn = document.querySelector<HTMLButtonElement>(".graph .global-graph-icon")
    if (globalBtn) {
      globalBtn.click()
    }
  }

  const handleToggleTheme = (ev: Event) => {
    ev.preventDefault()
    const nativeToggle =
      document.querySelector<HTMLButtonElement>(".sidebar .darkmode") ??
      document.querySelector<HTMLButtonElement>(".darkmode")
    if (nativeToggle) {
      nativeToggle.click()
    }
  }

  for (const btn of searchTriggers) {
    btn.addEventListener("click", handleOpenSearch)
    window.addCleanup(() => btn.removeEventListener("click", handleOpenSearch))
  }

  for (const btn of graphTriggers) {
    btn.addEventListener("click", handleOpenGraph)
    window.addCleanup(() => btn.removeEventListener("click", handleOpenGraph))
  }

  for (const btn of themeTriggers) {
    btn.addEventListener("click", handleToggleTheme)
    window.addCleanup(() => btn.removeEventListener("click", handleToggleTheme))
  }
})
