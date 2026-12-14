import { pathToRoot } from "../util/path"
import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import { classNames } from "../util/lang"
import { i18n } from "../i18n"

const PageTitle: QuartzComponent = ({ fileData, cfg, displayClass }: QuartzComponentProps) => {
  const title = cfg?.pageTitle ?? i18n(cfg.locale).propertyDefaults.title
  const baseDir = pathToRoot(fileData.slug!)
  return (
    <h2 class={classNames(displayClass, "page-title")}>
      <a href={baseDir} class="ulug-title-link">
        <svg
          width="24"
          height="24"
          viewBox="0 0 42 42"
          fill="none"
          xmlns="http://www.w3.org/2000/svg"
          aria-hidden="true"
        >
          <circle cx="21" cy="21" r="19" stroke="currentColor" stroke-width="1.5" stroke-opacity="0.7" />
          <ellipse cx="21" cy="21" rx="15" ry="6.8" transform="rotate(-28 21 21)" stroke="currentColor" stroke-width="1.15" stroke-opacity="0.55" />
          <rect x="13.5" y="13.5" width="15" height="15" stroke="currentColor" stroke-width="1.2" />
          <rect x="13.5" y="13.5" width="15" height="15" transform="rotate(45 21 21)" stroke="currentColor" stroke-width="1.2" />
          <circle cx="21" cy="21" r="2.8" fill="currentColor" />
        </svg>
        <span>{title}</span>
      </a>
    </h2>
  )
}

PageTitle.css = `
.page-title {
  font-size: 1.55rem;
  margin: 0;
  font-family: var(--titleFont);
  letter-spacing: -0.02em;
}
.ulug-title-link {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  color: var(--dark);
}
`

export default (() => PageTitle) satisfies QuartzComponentConstructor
