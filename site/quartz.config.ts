import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

/**
 * ULUĞ — Açık Bilim Gözlemevi & Evrensel Akademik Sistem (UAOS v5.5)
 * Powered by Quartz 4 (https://quartz.jzhao.xyz)
 */
const config: QuartzConfig = {
  configuration: {
    pageTitle: "ULUĞ",
    pageTitleSuffix: " · ULUĞ",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "tr-TR",
    baseUrl: "bahattinyunus.github.io/university-courses",
    ignorePatterns: ["private", "templates", ".obsidian"],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true,
      typography: {
        header: "Plus Jakarta Sans",
        body: "Inter",
        code: "JetBrains Mono",
      },
      colors: {
        lightMode: {
          light: "#ffffff",
          lightgray: "#e4e4e7",
          gray: "#a1a1aa",
          darkgray: "#3f3f46",
          dark: "#09090b",
          secondary: "#2563eb",
          tertiary: "#0d9488",
          highlight: "rgba(37, 99, 235, 0.08)",
          textHighlight: "#fef08a",
        },
        darkMode: {
          light: "#09090b",
          lightgray: "#27272a",
          gray: "#71717a",
          darkgray: "#d4d4d8",
          dark: "#fafafa",
          secondary: "#60a5fa",
          tertiary: "#2dd4bf",
          highlight: "rgba(96, 165, 250, 0.12)",
          textHighlight: "rgba(250, 204, 21, 0.22)",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false }),
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "relative" }),
      Plugin.Description(),
      Plugin.Latex({ renderEngine: "katex" }),
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
    ],
  },
}

export default config
