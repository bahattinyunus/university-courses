import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import { FullSlug, SimpleSlug, resolveRelative } from "../util/path"
// @ts-ignore
import script from "./scripts/ulugTopNav.inline"

const NAV_ITEMS: ReadonlyArray<{ label: string; slug: string }> = [
  { label: "Ana Sayfa", slug: "index" },
  { label: "Mimari", slug: "00-Baslangic/ulug-mimarisi" },
  { label: "374 Katalog", slug: "00-Baslangic/374-disiplin-katalogu" },
  { label: "Amiral (26)", slug: "tags/amiral-bolum" },
  { label: "Rotalar", slug: "06-Polimatik-Rotalar/index" },
  { label: "Laboratuvar", slug: "07-Kod-Laboratuvarlari/index" },
  { label: "Ek Rehberler", slug: "08-Ek-Alan-Rehberleri/index" },
]

function isNavActive(currentSlug: FullSlug | undefined, targetSlug: string): boolean {
  if (!currentSlug) return false
  if (targetSlug === "index") return currentSlug === "index"
  const prefix = targetSlug.endsWith("/index") ? targetSlug.slice(0, -6) : targetSlug
  return currentSlug === targetSlug || currentSlug.startsWith(prefix + "/")
}

export default (() => {
  const UlugTopNav: QuartzComponent = ({ fileData }: QuartzComponentProps) => {
    const slug = (fileData.slug ?? "index") as FullSlug
    const homeHref = resolveRelative(slug, "index" as SimpleSlug)

    return (
      <nav class="ulug-topnav" aria-label="Birincil Gezinme">
        <a class="ulug-topnav-brand internal" href={homeHref}>
          <svg
            class="ulug-topnav-crest"
            viewBox="0 0 32 32"
            width="22"
            height="22"
            fill="none"
            aria-hidden="true"
          >
            <rect
              x="6"
              y="6"
              width="20"
              height="20"
              rx="2"
              stroke="currentColor"
              stroke-width="1.75"
              transform="rotate(45 16 16)"
            />
            <rect x="6" y="6" width="20" height="20" rx="2" stroke="currentColor" stroke-width="1.75" />
            <circle cx="16" cy="16" r="3.2" fill="currentColor" />
          </svg>
          <span class="ulug-topnav-name">ULUĞ</span>
          <span class="ulug-topnav-badge">v5.5</span>
        </a>

        <div class="ulug-topnav-links">
          {NAV_ITEMS.map((item) => {
            const href = resolveRelative(slug, item.slug as SimpleSlug)
            const active = isNavActive(fileData.slug, item.slug)
            return (
              <a
                class={`ulug-topnav-link internal${active ? " is-active" : ""}`}
                href={href}
              >
                {item.label}
              </a>
            )
          })}
        </div>

        <div class="ulug-topnav-actions">
          <button
            type="button"
            class="ulug-nav-btn"
            data-ulug-open-search=""
            aria-label="Hızlı arama aç"
          >
            <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
              <circle cx="11" cy="11" r="7" />
              <line x1="20" y1="20" x2="16.2" y2="16.2" />
            </svg>
            <span class="ulug-nav-btn-text">Ara</span>
            <kbd>Ctrl K</kbd>
          </button>

          <button
            type="button"
            class="ulug-nav-btn ulug-nav-btn-primary"
            data-ulug-open-graph=""
            aria-label="Global Bilgi Grafiğini aç"
          >
            <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
              <circle cx="6" cy="6" r="2.5" />
              <circle cx="18" cy="7" r="2.5" />
              <circle cx="12" cy="18" r="2.5" />
              <line x1="8.2" y1="6.3" x2="15.5" y2="6.9" />
              <line x1="7.2" y1="8.2" x2="10.8" y2="15.8" />
              <line x1="16.8" y1="9.2" x2="13.2" y2="15.8" />
            </svg>
            <span>Bilgi Grafiği</span>
          </button>
        </div>
      </nav>
    )
  }

  UlugTopNav.afterDOMLoaded = script
  UlugTopNav.css = `
.page > #quartz-body > .page-header,
.page > #quartz-body .center > header {
  max-width: 100%;
}

.ulug-topnav {
  position: sticky;
  top: 0;
  z-index: 40;
  width: 100%;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.65rem 1rem;
  padding: 0.65rem 1rem;
  margin-bottom: 1.1rem;
  border-radius: 12px;
  border: 1px solid var(--lightgray);
  background: color-mix(in srgb, var(--light) 86%, transparent);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.03);
}

.ulug-topnav-brand {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  text-decoration: none;
  color: var(--dark);
  font-weight: 800;
  letter-spacing: -0.02em;
  background: none !important;
  padding: 0.15rem 0.2rem;
}

.ulug-topnav-crest {
  color: var(--secondary);
  flex-shrink: 0;
}

.ulug-topnav-name {
  font-family: var(--headerFont);
  font-size: 1rem;
  line-height: 1;
}

.ulug-topnav-badge {
  font-family: var(--codeFont);
  font-size: 0.68rem;
  font-weight: 700;
  padding: 0.15rem 0.45rem;
  border-radius: 999px;
  border: 1px solid var(--lightgray);
  color: var(--secondary);
  background: var(--highlight);
}

.ulug-topnav-links {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.2rem;
}

.ulug-topnav-link {
  font-size: 0.82rem;
  font-weight: 500;
  color: var(--darkgray);
  text-decoration: none;
  padding: 0.34rem 0.62rem;
  border-radius: 8px;
  background: none !important;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.ulug-topnav-link:hover {
  color: var(--dark);
  background: var(--highlight) !important;
}

.ulug-topnav-link.is-active {
  color: var(--secondary);
  background: var(--highlight) !important;
  font-weight: 600;
}

.ulug-topnav-actions {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  margin-left: auto;
}

.ulug-nav-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-family: var(--bodyFont);
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--darkgray);
  background: var(--light);
  border: 1px solid var(--lightgray);
  border-radius: 8px;
  padding: 0.36rem 0.65rem;
  cursor: pointer;
  transition: border-color 0.15s ease, color 0.15s ease, background-color 0.15s ease;
}

.ulug-nav-btn:hover {
  border-color: var(--secondary);
  color: var(--dark);
}

.ulug-nav-btn kbd {
  font-family: var(--codeFont);
  font-size: 0.66rem;
  padding: 0.08rem 0.35rem;
  border-radius: 4px;
  border: 1px solid var(--lightgray);
  color: var(--gray);
  background: transparent;
}

.ulug-nav-btn-primary {
  background: var(--highlight);
  border-color: color-mix(in srgb, var(--secondary) 35%, var(--lightgray));
  color: var(--secondary);
}

.ulug-nav-btn-primary:hover {
  background: var(--secondary);
  color: var(--light);
  border-color: var(--secondary);
}

@media (max-width: 900px) {
  .ulug-topnav {
    padding: 0.55rem 0.7rem;
  }
  .ulug-topnav-links {
    order: 3;
    width: 100%;
    overflow-x: auto;
    flex-wrap: nowrap;
    padding-bottom: 0.15rem;
  }
  .ulug-topnav-link {
    white-space: nowrap;
  }
  .ulug-nav-btn kbd {
    display: none;
  }
}
`

  return UlugTopNav
}) satisfies QuartzComponentConstructor
