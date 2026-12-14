// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

const base = process.env.ASTRO_BASE || '/';

export default defineConfig({
  site: 'https://bahattinyunus.github.io',
  base,
  markdown: {
    remarkPlugins: [[remarkMath, { singleDollarTextMath: true }]],
    rehypePlugins: [[rehypeKatex, { strict: false, throwOnError: false }]],
  },
  integrations: [
    starlight({
      title: 'UAOS v5.5',
      description:
        'University Courses (UAOS v5.5): 21 Fakülte, 374 Akademik Disiplin, 2.618 Kademe, 156 Ders Modülü ve 50 Araştırma Monografı için açık kaynak akademik portal.',
      defaultLocale: 'root',
      locales: {
        root: {
          label: 'Türkçe',
          lang: 'tr',
        },
      },
      social: [
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/bahattinyunus/university-courses',
        },
      ],
      customCss: ['./src/styles/uaos-theme.css', 'katex/dist/katex.min.css'],
      components: {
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
            { label: 'UAOS Mimarisi & 7 Kademe', slug: 'genel-bakis' },
            { label: '374 Disiplin Kataloğu', slug: 'disiplinler' },
            { label: '16 Zihinsel Model & Panteon', slug: 'zihinsel-modeller' },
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
      ],
    }),
  ],
});
