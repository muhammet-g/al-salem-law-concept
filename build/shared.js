// مشتركات البناء فقط: المسارات والترميز وقوالب الرأس والتذييل والخصوصية للغتين.
// تستخدمها pages وhome وconsultation؛ لا يوجد توليد محتوى أساسي في المتصفح.
export const services = [
  'corporate',
  'contracts',
  'disputes',
  'employment',
  'real-estate',
  'advice',
];
export const pagePath = (lang, privacy = false) =>
  `${lang === 'en' ? '/en/' : '/'}${privacy ? 'privacy.html' : ''}`;
const htmlEntities = {
  '&': '&amp;',
  '<': '&lt;',
  '>': '&gt;',
  '"': '&quot;',
  "'": '&#39;',
};

// تمر جميع نصوص JSON بهذا الترميز قبل حقنها؛ لا يقبل HTML خامًا.
export function escapeHTML(value) {
  return String(value).replace(
    /[&<>"']/g,
    (character) => htmlEntities[character],
  );
}
export const arrow =
  '<svg class="link-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6"/></svg>';

// ترويسة مشتركة للغتين؛ روابط الخصوصية تعود إلى أقسام الرئيسية.
export function renderHeader(copy, lang, privacy) {
  const t = (key) => escapeHTML(copy[key]);
  const home = pagePath(lang);
  const target = privacy ? home : '';
  const other = lang === 'ar' ? 'en' : 'ar';
  const languageURL = pagePath(other, privacy);
  const navIcons = {
    services: 'M4 7h16v13H4zM9 7V4h6v3M4 12c5 3 11 3 16 0M12 12v4',
    about: 'M16 7a4 4 0 1 1-8 0 4 4 0 0 1 8 0M4 21v-2a8 8 0 0 1 16 0v2',
    process: 'M8 5h13M8 12h13M8 19h13M3 5h.01M3 12h.01M3 19h.01',
    faq: 'M4 4h16v13H9l-5 4zM10 9a2 2 0 1 1 3 1.73c-.7.4-1 1-1 1.27M12 14h.01',
  };
  return /* HTML */ `
    <header class="site-header" id="site-header">
      <div class="container header-inner">
        <a
          class="wordmark"
          href="${home}#home"
          aria-label="${t('global.brand')} — ${t('nav.home')}"
        >
          <span class="wordmark__name">
            ${lang === 'ar' ? 'السالم' : 'AL SALEM'}
          </span>
          <span class="wordmark__descriptor">
            ${lang === 'ar'
              ? 'للمحاماة والاستشارات القانونية'
              : 'LAW &amp; LEGAL CONSULTANCY'}
          </span>
        </a>
        <nav
          class="primary-navigation"
          id="primary-navigation"
          aria-label="${t('a11y.main-nav')}"
        >
          <ul>
            ${['services', 'about', 'process', 'faq']
              .map(
                (key) => /* HTML */ `
                  <li>
                    <a href="${target}#${key}" aria-label="${t(`nav.${key}`)}">
                      <svg
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        stroke-width="1.5"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                        aria-hidden="true"
                      >
                        <path d="${navIcons[key]}" />
                      </svg>
                      <span class="nav-label--full">${t(`nav.${key}`)}</span>
                      <span class="nav-label--compact">
                        ${t(`nav.mobile.${key}`)}
                      </span>
                    </a>
                  </li>
                `,
              )
              .join('')}
          </ul>
        </nav>
        <div class="header-actions">
          <a
            class="button button--primary button--header"
            href="${target}#contact"
          >
            ${t('action.consult')}
          </a>
          <a
            class="language-link"
            href="${languageURL}"
            hreflang="${other}"
            lang="${other}"
            data-language-link
            aria-label="${t(
              other === 'en' ? 'a11y.to-english' : 'a11y.to-arabic',
            )}"
          >
            ${t('nav.language')}
          </a>
        </div>
      </div>
    </header>
  `;
}

// تذييل مشترك يتضمن الإفصاح وروابط الخصوصية واللغة.
export function renderFooter(copy, lang, privacy) {
  const t = (key) => escapeHTML(copy[key]);
  const home = pagePath(lang);
  const target = privacy ? home : '';
  const privacyURL = pagePath(lang, true);
  const other = lang === 'ar' ? 'en' : 'ar';
  const languageURL = pagePath(other, privacy);
  return /* HTML */ `
    <footer class="site-footer" id="site-footer">
      <div class="container">
        <div class="footer-top">
          <a class="footer-wordmark" href="${home}#home">
            ${lang === 'ar'
              ? '\u0627\u0644\u0633\u0627\u0644\u0645'
              : 'AL SALEM'}
          </a>
          <p>${t('footer.concept')}</p>
        </div>
        <div class="footer-bottom">
          <small>${t('footer.copyright')}</small>
          <div>
            <a href="${privacyURL}">
              <svg
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="1.5"
                stroke-linecap="round"
                stroke-linejoin="round"
                aria-hidden="true"
              >
                <path d="M12 3l8 3v6c0 5-8 9-8 9s-8-4-8-9V6zM9 12l2 2 4-4" />
              </svg>
              <span>${t('nav.privacy')}</span>
            </a>
            <a
              href="${languageURL}"
              hreflang="${other}"
              lang="${other}"
              data-language-link
            >
              <svg
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="1.5"
                stroke-linecap="round"
                stroke-linejoin="round"
                aria-hidden="true"
              >
                <path
                  d="M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M3 12h18M12 3c4 5 4 13 0 18M12 3c-4 5-4 13 0 18"
                />
              </svg>
              <span>${t('nav.language')}</span>
            </a>
            <a href="${target}#home">
              <svg
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="1.5"
                stroke-linecap="round"
                stroke-linejoin="round"
                aria-hidden="true"
              >
                <path d="M12 20V4M5 11l7-7 7 7" />
              </svg>
              <span>${t('a11y.back-top')}</span>
            </a>
          </div>
        </div>
      </div>
    </footer>
  `;
}

// أقسام الخصوصية تأتي من نفس معرفات المحتوى في اللغتين.
export function renderPrivacy(copy, lang) {
  const t = (key) => escapeHTML(copy[key]);
  return /* HTML */ `
    <article class="privacy-page container" id="privacy-main">
      <header class="privacy-heading">
        <p class="section-kicker">${t('nav.privacy')}</p>
        <h1>${t('privacy.title')}</h1>
        <p class="privacy-date">${t('privacy.date')}</p>
        <a class="text-link" href="${lang === 'ar' ? '/' : '/en/'}">
          ${t('privacy.return')} ${arrow}
        </a>
      </header>
      <div class="privacy-copy">
        ${[
          'scope',
          'entries',
          'retention',
          'sensitive',
          'language',
          'tracking',
          'hosting',
          'links',
          'contact',
        ]
          .map(
            (id, index) => /* HTML */ `
              <section aria-labelledby="privacy-${id}">
                <span class="privacy-number" aria-hidden="true">
                  ${String(index + 1).padStart(2, '0')}
                </span>
                <div>
                  <h2 id="privacy-${id}">${t(`privacy.${id}.heading`)}</h2>
                  <p>${t(`privacy.${id}.body`)}</p>
                  ${id === 'hosting'
                    ? '<p><a href="https://vercel.com/legal/privacy-notice">Vercel Privacy Notice</a></p>'
                    : ''}${id === 'contact'
                    ? '<p><a href="https://github.com/muhammet-g">GitHub · muhammet-g</a></p>'
                    : ''}
                </div>
              </section>
            `,
          )
          .join('')}
      </div>
    </article>
  `;
}
