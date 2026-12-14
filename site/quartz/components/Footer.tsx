import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import style from "./styles/footer.scss"
import { version } from "../../package.json"
import { resolveRelative, SimpleSlug } from "../util/path"

interface Options {
  links: Record<string, string>
}

export default ((opts?: Options) => {
  const Footer: QuartzComponent = ({ displayClass, fileData }: QuartzComponentProps) => {
    const year = new Date().getFullYear()
    const links = opts?.links ?? {}
    return (
      <footer class={`${displayClass ?? ""}`}>
        <p>
          <strong>ULUĞ</strong> · Evrensel Akademik Sistem (UAOS v5.5) ·{" "}
          <a href="https://github.com/ARAT-DYNAMICS" target="_blank" rel="noopener noreferrer">
            Arat Dynamics
          </a>{" "}
          · Quartz v{version} © {year}
        </p>
        <ul>
          {Object.entries(links).map(([text, target]) => {
            const href = target.startsWith("http")
              ? target
              : resolveRelative(fileData.slug!, target as SimpleSlug)
            return (
              <li>
                <a href={href}>{text}</a>
              </li>
            )
          })}
        </ul>
      </footer>
    )
  }

  Footer.css = style
  return Footer
}) satisfies QuartzComponentConstructor
