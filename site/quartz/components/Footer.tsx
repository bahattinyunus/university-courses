import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import style from "./styles/footer.scss"
import { version } from "../../package.json"
import { FullSlug, resolveRelative, SimpleSlug } from "../util/path"
import { ULUG_DATA } from "../data/ulugData"

interface Options {
  links?: Record<string, string>
}

const CENTER_LINKS: ReadonlyArray<{ label: string; slug: string }> = [
  { label: "374 Disiplin Kataloğu", slug: "00-Baslangic/374-disiplin-katalogu" },
  { label: "26 Amiral Bölüm (7/7)", slug: "tags/amiral-bolum" },
  { label: "6 Polimatik Rota", slug: "06-Polimatik-Rotalar/index" },
  { label: "5 Kod Laboratuvarı", slug: "07-Kod-Laboratuvarlari/index" },
  { label: "12 Ek Alan Rehberi", slug: "08-Ek-Alan-Rehberleri/index" },
]

const SOURCE_LINKS: ReadonlyArray<{ label: string; target: string }> = [
  { label: "ULUĞ Mimarisi (00–06)", target: "00-Baslangic/ulug-mimarisi" },
  { label: "16 Zihinsel Model", target: "00-Baslangic/16-zihinsel-model" },
  { label: "Evrensel Akademik Sözlük", target: "00-Baslangic/sozluk" },
  { label: "Ders Modülü Şablonu", target: "00-Baslangic/ders-sablonu" },
  { label: "Katkı Rehberi & Lisans", target: "00-Baslangic/katki-rehberi" },
  { label: "GitHub Kaynak Deposu", target: "https://github.com/bahattinyunus/university-courses" },
]

export default ((opts?: Options) => {
  const Footer: QuartzComponent = ({ displayClass, fileData }: QuartzComponentProps) => {
    const year = new Date().getFullYear()
    const slug = (fileData.slug ?? "index") as FullSlug
    const extraLinks = opts?.links ?? {}
    const homeHref = resolveRelative(slug, "index" as SimpleSlug)
    const licenseHref = resolveRelative(slug, "00-Baslangic/lisans" as SimpleSlug)

    return (
      <footer class={`ulug-footer ${displayClass ?? ""}`}>
        <div class="ulug-footer-grid">
          <div class="ulug-footer-brand">
            <a class="ulug-footer-logo internal" href={homeHref}>
              <svg viewBox="0 0 32 32" width="24" height="24" fill="none" aria-hidden="true">
                <circle cx="16" cy="16" r="14" stroke="currentColor" stroke-width="1.2" stroke-opacity="0.45" />
                <rect x="7.5" y="7.5" width="17" height="17" rx="1.5" stroke="currentColor" stroke-width="1.6" transform="rotate(45 16 16)" />
                <rect x="7.5" y="7.5" width="17" height="17" rx="1.5" stroke="currentColor" stroke-width="1.6" />
                <circle cx="16" cy="16" r="2.6" fill="currentColor" />
              </svg>
              <span class="ulug-footer-wordmark">ULUĞ</span>
              <span class="ulug-footer-tag">UAOS v5.5</span>
            </a>
            <p class="ulug-footer-desc">
              Semerkant Rasathanesi bilimsel tasnif geleneğiyle 5 üst bilim alanı, 21 fakülte ve 374 disiplini tek bir açık bilgi grafiğinde buluşturan akademik işletim sistemi.
            </p>
            <a
              class="ulug-arat-pill"
              href="https://github.com/ARAT-DYNAMICS"
              target="_blank"
              rel="noopener noreferrer"
            >
              <span>Arat Dynamics</span>
              <span>· Açık Bilim Mühendisliği ↗</span>
            </a>
          </div>

          <div class="ulug-footer-col">
            <h4>5 Üst Bilim Alanı</h4>
            <ul class="ulug-footer-list">
              {ULUG_DATA.pillars.map((p) => (
                <li>
                  <a class="internal" href={resolveRelative(slug, p.slug as SimpleSlug)}>
                    {p.code}. {p.title}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          <div class="ulug-footer-col">
            <h4>Akademik Merkezler</h4>
            <ul class="ulug-footer-list">
              {CENTER_LINKS.map((item) => (
                <li>
                  <a class="internal" href={resolveRelative(slug, item.slug as SimpleSlug)}>
                    {item.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          <div class="ulug-footer-col">
            <h4>Mimari &amp; Kaynak</h4>
            <ul class="ulug-footer-list">
              {SOURCE_LINKS.map((item) => {
                const isExt = item.target.startsWith("http")
                const href = isExt
                  ? item.target
                  : resolveRelative(slug, item.target as SimpleSlug)
                return (
                  <li>
                    <a
                      class={isExt ? "external" : "internal"}
                      href={href}
                      target={isExt ? "_blank" : undefined}
                      rel={isExt ? "noopener noreferrer" : undefined}
                    >
                      {item.label}
                    </a>
                  </li>
                )
              })}
              {Object.keys(extraLinks).length === 0 && null}
            </ul>
          </div>
        </div>

        <div class="ulug-footer-bottom">
          <span>
            © {year} ULUĞ (UAOS v5.5) ·{" "}
            <a class="internal" href={licenseHref}>
              MIT Lisansı
            </a>{" "}
            · Quartz v{version}
          </span>
          <span>
            Tasarım &amp; Altyapı:{" "}
            <a href="https://github.com/ARAT-DYNAMICS" target="_blank" rel="noopener noreferrer">
              Arat Dynamics
            </a>
          </span>
        </div>
      </footer>
    )
  }

  Footer.css = style
  return Footer
}) satisfies QuartzComponentConstructor
