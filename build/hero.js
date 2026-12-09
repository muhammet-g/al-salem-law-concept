import { escapeHTML } from './shared.js';

// فواصل العنوان تختلف حسب اللغة؛ الصورة مشتركة بأحجام متجاوبة.
export function renderHero(copy, lang) {
  const t = (key) => escapeHTML(copy[key]);
  const title = copy['hero.h1']
    .split(lang === 'ar' ? /(?<=،)\s+/ : /(?<=\.)\s+/)
    .map(
      (line) => /* HTML */ `
        <span>${escapeHTML(line)}</span>
      `,
    )
    .join(' ');
  return /* HTML */ `
    <section class="hero" id="home" aria-labelledby="hero-title">
      <div class="container hero-grid">
        <div class="hero-copy">
          <p class="hero-eyebrow">${t('hero.eyebrow')}</p>
          <h1 class="hero-title" id="hero-title">${title}</h1>
          <p class="hero-description">${t('hero.description')}</p>
          <div class="hero-actions">
            <a class="button button--primary" href="#contact">
              <span>${t('action.consult')}</span>
              <svg
                class="button__arrow"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="1.5"
                aria-hidden="true"
              >
                <path d="M4 12h15m-6-6 6 6-6 6" />
              </svg>
            </a>
            <a class="button button--secondary" href="#services">
              ${t('action.services')}
            </a>
          </div>
        </div>
        <figure class="hero-figure">
          <div class="hero-photo">
            <picture>
              <source
                type="image/avif"
                srcset="
                  /images/hero-architecture-v2-480.avif   480w,
                  /images/hero-architecture-v2-800.avif   800w,
                  /images/hero-architecture-v2-1024.avif 1024w
                "
                sizes="(max-width: 640px) calc(100vw - 60px), (max-width: 1280px) 43vw, 540px"
              />
              <img
                class="hero-image"
                src="/images/hero-architecture-v2-800.webp"
                srcset="
                  /images/hero-architecture-v2-480.webp   480w,
                  /images/hero-architecture-v2-800.webp   800w,
                  /images/hero-architecture-v2-1024.webp 1024w
                "
                sizes="(max-width: 640px) calc(100vw - 60px), (max-width: 1280px) 43vw, 540px"
                width="1024"
                height="1536"
                fetchpriority="high"
                decoding="async"
                alt="${t('image.architecture.alt')}"
              />
            </picture>
          </div>
          <figcaption>${t('image.architecture.caption')}</figcaption>
        </figure>
      </div>
    </section>
  `;
}
