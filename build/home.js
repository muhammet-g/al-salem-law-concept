import { services, escapeHTML, arrow } from './shared.js';
import { renderConsultation } from './consultation.js';

// تستدعيه pages وقت البناء؛ ترتيب الأقسام وبنية بطاقاتها هنا، والنصوص في JSON.
// تكرار البطاقات محلي لكل قسم؛ لا سجل مكونات عام أو تحميل للنصوص في المتصفح.
// تجميع أقسام الرئيسية من النصوص المشتركة؛ ترتيب الخدمات هو ترتيب الأولوية.
export function renderHome(copy, lang) {
  const t = (key) => escapeHTML(copy[key]);
  const serviceIcons = {
    corporate:
      'M5 20V7l7-3 7 3v13M9 20v-5h6v5M9 9h.01M15 9h.01M9 12h.01M15 12h.01',
    contracts: 'M7 3h7l4 4v14H7zM14 3v5h4M10 12h5M10 16h5',
    disputes: 'M12 3v18M5 7h14M6 7l-3 7h6zM18 7l-3 7h6zM8 21h8',
    employment: 'M8 7V4h8v3M3 7h18v13H3zM3 12c6 3 12 3 18 0M12 12v4',
    'real-estate': 'M3 11l9-8 9 8M5 10v11h14V10M10 21v-7h4v7',
    advice: 'M4 4h16v13H9l-5 4zM8 8h8M8 12h5',
  };
  const service = (id, index) => /* HTML */ `
    <article
      class="service-item ${index < 3
        ? 'service-item--featured'
        : 'service-item--compact'}"
      id="service-${id}"
    >
      <svg
        class="service-icon"
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="1.25"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path d="${serviceIcons[id]}" />
      </svg>
      <span class="service-number" aria-hidden="true">
        ${String(index + 1).padStart(2, '0')}
      </span>
      <h3>${t(`service.${id}.title`)}</h3>
      <p>${t(`service.${id}.summary`)}</p>
      <a
        class="text-link service-link"
        href="#contact"
        data-service="${id}"
        aria-label="${escapeHTML(
          copy['a11y.service-cta'].replace(
            '{service}',
            copy[`service.${id}.title`],
          ),
        )}"
      >
        ${t(`service.${id}.cta`)} ${arrow}
      </a>
    </article>
  `;
  const trustLabel = (key, value) => /* HTML */ `
    <p>
      <span class="trust-number" data-count="${value}">
        <span class="visually-hidden">${value}</span>
        <span aria-hidden="true" data-count-value>${value}</span>
      </span>
      <span>${t(`trust.${key}.label`)}</span>
    </p>
  `;
  return /* HTML */ `
    <!-- الخبرة ومجالات العمل | Experience and practice overview -->
    <section
      class="trust section-space"
      id="trust"
      aria-labelledby="trust-title"
    >
      <div class="container">
        <div class="trust-heading">
          <h2 id="trust-title">${t('trust.heading')}</h2>
        </div>
        <ul class="trust-list" role="list">
          ${[
            { key: 'experience', value: 12 },
            { key: 'areas', value: 6 },
            { key: 'languages', value: 2 },
          ]
            .map(
              ({ key, value }) => /* HTML */ `
                <li>${trustLabel(key, value)}</li>
              `,
            )
            .join('')}
        </ul>
      </div>
    </section>

    <!-- الخدمات القانونية | Legal services -->
    <section
      class="services section-space"
      id="services"
      aria-labelledby="services-title"
    >
      <div class="container">
        <div class="section-intro" data-reveal="heading">
          <div>
            <p class="section-kicker">${t('nav.services')}</p>
            <h2 class="section-title" id="services-title">
              ${t('services.heading')}
            </h2>
          </div>
          <p class="section-intro__aside">${t('services.intro')}</p>
        </div>
        <div class="featured-services" data-reveal="cards">
          ${services.slice(0, 3).map(service).join('')}
        </div>
        <div class="other-services" data-reveal="cards">
          ${services
            .slice(3)
            .map((id, index) => service(id, index + 3))
            .join('')}
        </div>
      </div>
    </section>

    <!-- المكتب والمحامي والمنهج المهني | Firm, lawyer and professional approach -->
    <section
      class="about section-space"
      id="about"
      aria-labelledby="about-title"
    >
      <div class="container">
        <div class="section-intro">
          <div>
            <p class="section-kicker">${t('nav.about')}</p>
            <h2 class="section-title" id="about-title">
              ${t('about.heading')}
            </h2>
          </div>
        </div>
        <div class="about-grid">
          <div class="professional-profile">
            <h3 class="profile-name">${t('about.name')}</h3>
            <p class="profile-role">${t('about.role')}</p>
            <p class="profile-bio">${t('about.bio')}</p>
            <ul class="profile-facts" role="list">
              ${['degree1', 'degree2', 'founded', 'team']
                .map(
                  (id) => /* HTML */ `
                    <li>${t(`about.${id}`)}</li>
                  `,
                )
                .join('')}
            </ul>
            <blockquote class="professional-philosophy" data-reveal="quote">
              <p>${t('about.philosophy')}</p>
            </blockquote>
            <a class="text-link" href="#process">
              ${t('action.process')} ${arrow}
            </a>
          </div>
          <div class="professional-approach" id="approach">
            <h3>${t('approach.heading')}</h3>
            <ol class="professional-values" role="list">
              ${[
                'expertise',
                'confidentiality',
                'clarity',
                'practical',
                'communication',
              ]
                .map(
                  (id, index) => /* HTML */ `
                    <li>
                      <span aria-hidden="true">
                        ${String(index + 1).padStart(2, '0')}
                      </span>
                      <div>
                        <strong>${t(`value.${id}.title`)}</strong>
                        <p>${t(`value.${id}.body`)}</p>
                      </div>
                    </li>
                  `,
                )
                .join('')}
            </ol>
          </div>
        </div>
      </div>
    </section>

    <!-- مراحل العمل | Working process -->
    <section
      class="process section-space"
      id="process"
      aria-labelledby="process-title"
    >
      <div class="container">
        <div class="section-intro">
          <div>
            <p class="section-kicker">${t('nav.process')}</p>
            <h2 class="section-title" id="process-title">
              ${t('process.heading')}
            </h2>
          </div>
          <p class="section-intro__aside">${t('process.intro')}</p>
        </div>
        <ol class="process-steps" role="list" data-reveal="steps">
          ${[1, 2, 3, 4]
            .map(
              (number) => /* HTML */ `
                <li>
                  <span class="process-number" aria-hidden="true">
                    0${number}
                  </span>
                  <h3>${t(`process.${number}.title`)}</h3>
                  <p>${t(`process.${number}.body`)}</p>
                </li>
              `,
            )
            .join('')}
        </ol>
      </div>
    </section>

    <!-- الأسئلة الشائعة؛ details يعمل دون JavaScript. | FAQs; native details work without JavaScript. -->
    <section class="faq section-space" id="faq" aria-labelledby="faq-title">
      <div class="container faq-grid">
        <div>
          <p class="section-kicker">${t('nav.faq')}</p>
          <h2 class="section-title" id="faq-title">${t('faq.heading')}</h2>
        </div>
        <div class="faq-list">
          ${['request', 'companies', 'remote', 'fees', 'privacy', 'effect']
            .map(
              (id) => /* HTML */ `
                <details class="faq-item">
                  <summary>
                    <h3>${t(`faq.${id}.question`)}</h3>
                    <span class="faq-symbol" aria-hidden="true"></span>
                  </summary>
                  <div class="faq-answer"><p>${t(`faq.${id}.answer`)}</p></div>
                </details>
              `,
            )
            .join('')}
        </div>
      </div>
    </section>
    <!-- التواصل ونموذج الاستشارة التجريبي | Contact and demo consultation form -->
    ${renderConsultation(copy, lang)}
  `;
}
