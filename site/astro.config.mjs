// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightThemeBlack from 'starlight-theme-black';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

const base = process.env.ASTRO_BASE || '/';
const navBase = base === '/' ? '' : base.replace(/\/$/, '');

export default defineConfig({
  site: 'https://bahattinyunus.github.io',
  base,
  markdown: {
    remarkPlugins: [[remarkMath, { singleDollarTextMath: true }]],
    rehypePlugins: [[rehypeKatex, { strict: false, throwOnError: false }]],
  },
  integrations: [
    starlight({
      title: 'ULUĞ',
      description:
        'ULUĞ — Açık Bilim Gözlemevi & Evrensel Akademik Sistem (UAOS v5.5): 21 Fakülte, 374 Akademik Bölüm, 2.618 Kademe, 156 Ders Modülü ve 50 Araştırma Monografı.',
      favicon: '/favicon.svg',
      logo: {
        src: './src/assets/ulug-crest.svg',
        alt: 'ULUĞ · Açık Bilim Gözlemevi',
      },
      defaultLocale: 'root',
      locales: {
        root: {
          label: 'Türkçe',
          lang: 'tr',
        },
      },
      plugins: [
        starlightThemeBlack({
          navLinks: [
            { label: 'Genel Bakış', link: `${navBase}/genel-bakis/` },
            { label: 'Fakülteler', link: `${navBase}/fakulteler/` },
            { label: 'Bölümler', link: `${navBase}/bolumler/` },
            { label: 'Modüller', link: `${navBase}/moduller/` },
            { label: 'Monograflar', link: `${navBase}/monograflar/` },
            { label: 'Rotalar', link: `${navBase}/rotalar/` },
            { label: 'Laboratuvar', link: `${navBase}/laboratuvar/` },
          ],
          docs: {
            showMarkdownActions: false,
          },
        }),
      ],
      social: [
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/bahattinyunus/university-courses',
        },
      ],
      customCss: ['./src/styles/uaos-theme.css', 'katex/dist/katex.min.css'],
      components: {
        Hero: './src/components/Hero.astro',
        Footer: './src/components/Footer.astro',
      },
      tableOfContents: {
        minHeadingLevel: 2,
        maxHeadingLevel: 3,
      },
      pagination: true,
      sidebar: [
        {
          label: 'Başlangıç',
          items: [
            { label: 'ULUĞ Mimarisi & 7 Kademe', slug: 'genel-bakis' },
            { label: '374 Disiplin Kataloğu', slug: 'disiplinler' },
            { label: '16 Zihinsel Model & Panteon', slug: 'zihinsel-modeller' },
            { label: 'Evrensel Akademik Sözlük', slug: 'sozluk' },
            { label: 'Ders Modülü Şablonu', slug: 'ders-sablonu' },
            { label: 'Katkı Rehberi', slug: 'katki-rehberi' },
            { label: 'Git & Depo Rehberi', slug: 'git-rehberi' },
          ],
        },
        {
          label: 'Polimatik Rotalar (6)',
          collapsed: false,
          items: [{ autogenerate: { directory: 'rotalar' } }],
        },
        {
          label: '21 Fakülte',
          collapsed: true,
          items: [{ autogenerate: { directory: 'fakulteler' } }],
        },
        {
          label: 'Amiral Bölümler (26)',
          collapsed: true,
          items: [{ autogenerate: { directory: 'amiral' } }],
        },
        {
          label: 'Ders Modülleri (156)',
          collapsed: true,
          items: [{ autogenerate: { directory: 'moduller' } }],
        },
        {
          label: 'Araştırma Monografları (50)',
          collapsed: true,
          items: [{ autogenerate: { directory: 'monograflar' } }],
        },
        {
          label: 'Kod Laboratuvarları (5)',
          collapsed: true,
          items: [{ autogenerate: { directory: 'laboratuvar' } }],
        },
        {
          label: 'Ek Alan Rehberleri (12)',
          collapsed: true,
          items: [{ autogenerate: { directory: 'ek-kaynaklar' } }],
        },
      ],
    }),
  ],
});
