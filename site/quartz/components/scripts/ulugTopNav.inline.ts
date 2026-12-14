document.addEventListener("nav", () => {
  const searchTriggers = document.querySelectorAll<HTMLButtonElement>("[data-ulug-open-search]")
  const graphTriggers = document.querySelectorAll<HTMLButtonElement>("[data-ulug-open-graph]")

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

  for (const btn of searchTriggers) {
    btn.addEventListener("click", handleOpenSearch)
    window.addCleanup(() => btn.removeEventListener("click", handleOpenSearch))
  }

  for (const btn of graphTriggers) {
    btn.addEventListener("click", handleOpenGraph)
    window.addCleanup(() => btn.removeEventListener("click", handleOpenGraph))
  }
})
