import { readFileSync } from 'node:fs';
import { renderHeader, renderFooter, renderPrivacy, escapeHTML, pagePath } from './shared.js';
import { renderHome } from './home.js';
import { renderHero } from './hero.js';

// توليد المحتوى وقت البناء؛ عدّل النصوص في src/content والقوالب في build، لا ملفات dist.
// Render content at build time; edit src/content and build templates, not generated dist files.
export function pages() {
  // أصل النطاق فقط لتوليد روابط اللغات والروابط الأساسية الصحيحة. | Use only the site origin for canonical and language URLs.
  const siteURL = process.env.SITE_URL?.trim();
  const origin = siteURL ? new URL(siteURL) : null;
  if (origin && (!['http:', 'https:'].includes(origin.protocol) || origin.username || origin.password || origin.pathname !== '/' || origin.search || origin.hash)) {
    throw new Error('SITE_URL must be an HTTP(S) origin without a path, credentials, query or fragment.');
  }
  return {
    name: 'al-salem-pages',
    transformIndexHtml: {
      order: 'pre',
      handler(html) {
        const lang = html.match(/<html[^>]*\slang="(ar|en)"/i)?.[1] ?? 'ar';
        const privacy = html.includes('data-page="privacy"');
        const copy = JSON.parse(readFileSync(new URL(`../src/content/${lang}.json`, import.meta.url), 'utf8'));
        const route = pagePath(lang, privacy);
        const seoLinks = origin ? `<link rel="canonical" href="${escapeHTML(new URL(route, origin).href)}" vite-ignore />
          ${['ar', 'en'].map((language) => `<link rel="alternate" hreflang="${language}" href="${escapeHTML(new URL(pagePath(language, privacy), origin).href)}" vite-ignore />`).join('')}
          <link rel="alternate" hreflang="x-default" href="${escapeHTML(new URL(pagePath('ar', privacy), origin).href)}" vite-ignore />` : '';
        return html
          .replace(/<link\b[^>]*rel="alternate"[^>]*>/g, '')
          .replace('</head>', `${seoLinks}</head>`)
          .replace(/<title>[^<]*<\/title>/, `<title>${escapeHTML(copy[privacy ? 'seo.privacy.title' : 'seo.home.title'])}</title>`)
          .replace(/(<meta name="description" content=")[^"]*("\s*\/?>)/, (_match, before, after) => `${before}${escapeHTML(copy[privacy ? 'seo.privacy.description' : 'seo.home.description'])}${after}`)
          .replace('<!-- SITE_HEADER -->', renderHeader(copy, lang, privacy))
          .replace('<!-- HERO -->', renderHero(copy, lang))
          .replace('<!-- PAGE_CONTENT -->', privacy ? renderPrivacy(copy, lang) : renderHome(copy, lang))
          .replace('<!-- SITE_FOOTER -->', renderFooter(copy, lang, privacy));
      },
    },
  };
}
