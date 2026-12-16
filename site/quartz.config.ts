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
        title: {
          name: "Newsreader",
          weights: [400, 500, 600, 700],
          includeItalic: true,
        },
        header: "Plus Jakarta Sans",
        body: "Inter",
        code: "JetBrains Mono",
      },
      colors: {
        lightMode: {
          light: "#FAF9F5",
          lightgray: "#E5E2D9",
          gray: "#78756E",
          darkgray: "#2C2A26",
          dark: "#0F141E",
          secondary: "#1B3B82",
          tertiary: "#B45309",
          highlight: "rgba(27, 59, 130, 0.07)",
          textHighlight: "#FEF08A",
        },
        darkMode: {
          light: "#070A11",
          lightgray: "#1D2434",
          gray: "#8A94A8",
          darkgray: "#D5DAE6",
          dark: "#F7F5EF",
          secondary: "#E2B75B",
          tertiary: "#38BDF8",
          highlight: "rgba(226, 183, 91, 0.11)",
          textHighlight: "rgba(226, 183, 91, 0.24)",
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
