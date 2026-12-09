import { readFileSync } from 'node:fs';
import {
  renderHeader,
  renderFooter,
  renderPrivacy,
  escapeHTML,
  pagePath,
} from './shared.js';
import { renderHome } from './home.js';
import { renderHero } from './hero.js';

// تشغّل Vite هذا الملف في التطوير والبناء، لا في متصفح الزائر.
// الأغلفة تحدد اللغة ونوع الصفحة؛ JSON للنصوص، وبقية build لقوالب HTML الثابتة.
function readSiteOrigin() {
  const configuredURL = process.env.SITE_URL?.trim();
  if (!configuredURL) return null;
  const origin = new URL(configuredURL);
  const isHTTP = ['http:', 'https:'].includes(origin.protocol);
  const hasCredentials = origin.username || origin.password;
  const hasExtraURLParts =
    origin.pathname !== '/' || origin.search || origin.hash;
  if (!isHTTP || hasCredentials || hasExtraURLParts) {
    throw new Error(
      'SITE_URL must be an HTTP(S) origin without a path, credentials, query or fragment.',
    );
  }
  return origin;
}

function renderSEOLinks(origin, lang, privacy) {
  if (!origin) return '';
  const pageURL = (language) =>
    escapeHTML(new URL(pagePath(language, privacy), origin).href);
  const canonical = `<link rel="canonical" href="${pageURL(lang)}" vite-ignore />`;
  const alternates = ['ar', 'en']
    .map(
      (language) =>
        `<link rel="alternate" hreflang="${language}" href="${pageURL(language)}" vite-ignore />`,
    )
    .join('');
  const fallback = `<link rel="alternate" hreflang="x-default" href="${pageURL('ar')}" vite-ignore />`;
  return canonical + alternates + fallback;
}

export function pages() {
  const origin = readSiteOrigin();
  return {
    name: 'al-salem-pages',
    transformIndexHtml: {
      order: 'pre',
      handler(html) {
        const lang = html.match(/<html[^>]*\slang="(ar|en)"/i)?.[1] ?? 'ar';
        const privacy = html.includes('data-page="privacy"');
        const pageType = privacy ? 'privacy' : 'home';
        const contentFile = new URL(
          `../src/content/${lang}.json`,
          import.meta.url,
        );
        const copy = JSON.parse(readFileSync(contentFile, 'utf8'));
        const title = escapeHTML(copy[`seo.${pageType}.title`]);
        const description = escapeHTML(copy[`seo.${pageType}.description`]);

        // بيانات الرأس مستقلة عن القوالب؛ لا نغيّر noindex أو OG الموجودين في الغلاف.
        html = html.replace(/<link\b[^>]*rel="alternate"[^>]*>/g, '');
        html = html.replace(
          '</head>',
          `${renderSEOLinks(origin, lang, privacy)}</head>`,
        );
        html = html.replace(/<title>[^<]*<\/title>/, `<title>${title}</title>`);
        html = html.replace(
          /(<meta name="description" content=")[^"]*("\s*\/?>)/,
          (_match, before, after) => `${before}${description}${after}`,
        );
        html = html.replace(
          '<!-- SITE_HEADER -->',
          renderHeader(copy, lang, privacy),
        );
        if (!privacy)
          html = html.replace('<!-- HERO -->', renderHero(copy, lang));
        const content = privacy
          ? renderPrivacy(copy, lang)
          : renderHome(copy, lang);
        html = html.replace('<!-- PAGE_CONTENT -->', content);
        return html.replace(
          '<!-- SITE_FOOTER -->',
          renderFooter(copy, lang, privacy),
        );
      },
    },
  };
}
