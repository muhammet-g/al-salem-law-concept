import { services, escapeHTML } from './shared.js';

// تستدعيه home وقت البناء؛ الحقول HTML صريح، وconsultation.js يضيف السلوك في المتصفح.
// تتضمن الصفحة رسائل التحقق اللازمة فقط، ولا تتضمن مدخلات مستخدم.
// النموذج عرض محلي فقط؛ غياب action وname وزر submit مقصود لمنع إرسال البيانات.
export function renderConsultation(copy, lang) {
  const t = (key) => escapeHTML(copy[key]);
  // أرسل نصوص التحقق المطلوبة فقط، دون تحميل ملف المحتوى كاملًا.
  // Include only the copy needed for validation, rather than the entire content file.
  const clientCopy = {
    errors: Object.fromEntries(
      Object.entries(copy).filter(([key]) => key.startsWith('error.')),
    ),
    selected: copy['form.service-selected'],
    services: Object.fromEntries(
      services.map((id) => [id, copy[`service.${id}.title`]]),
    ),
  };
  const contactIcons = {
    address:
      'M20 10c0 6-8 11-8 11S4 16 4 10a8 8 0 1 1 16 0M15 10a3 3 0 1 1-6 0 3 3 0 0 1 6 0',
    phone:
      'M7 3H4a1 1 0 0 0-1 1c0 9.4 7.6 17 17 17a1 1 0 0 0 1-1v-3l-5-2-2 2a14 14 0 0 1-7-7l2-2z',
    email: 'M3 5h18v14H3zM3 6l9 7 9-7',
  };
  const contactRow = (key) => /* HTML */ `
    <div class="contact-detail">
      <dt>
        <svg
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="1.5"
          stroke-linecap="round"
          stroke-linejoin="round"
          aria-hidden="true"
        >
          <path d="${contactIcons[key]}" />
        </svg>
        <span>${t(`contact.details.${key}.label`)}</span>
      </dt>
      <dd>
        <bdi ${key === 'address' ? '' : ' dir="ltr"'}>
          ${t(`contact.details.${key}.value`)}
        </bdi>
      </dd>
    </div>
  `;
  return /* HTML */ `
    <section
      class="contact section-space"
      id="contact"
      aria-labelledby="consultation-title"
    >
      <div class="container contact-grid">
        <div class="contact-intro" data-reveal="heading">
          <p class="section-kicker">${t('nav.contact')}</p>
          <h2 class="section-title" id="consultation-title">
            ${t('consultation.heading')}
          </h2>
          <p class="contact-description">${t('consultation.body')}</p>
          <div class="office-information">
            <p class="office-location">${t('contact.location')}</p>
            <h3>${t('contact.hours-title')}</h3>
            <p>${t('contact.hours-week')}</p>
            <p>${t('contact.hours-weekend')}</p>
          </div>
          <a class="text-link" href="#process">
            ${t('consultation.secondary')}
          </a>
        </div>
        <div class="consultation-panel">
          <h3 id="consultation-form-title" tabindex="-1">
            ${t('contact.heading')}
          </h3>
          <p class="form-intro">${t('contact.intro')}</p>
          <p class="form-sensitive" id="form-sensitive-note">
            ${t('contact.sensitive')}
          </p>
          <noscript>
            <p class="form-message">${t('a11y.no-script')}</p>
          </noscript>
          <form
            id="consultation-form"
            novalidate
            aria-labelledby="consultation-form-title"
            aria-describedby="form-sensitive-note"
            autocomplete="off"
          >
            <div
              id="form-errors"
              class="form-message form-message--error"
              role="region"
              aria-labelledby="form-errors-title"
              tabindex="-1"
              hidden
            >
              <p id="form-errors-title">${t('form.error-summary')}</p>
              <ul data-error-list></ul>
            </div>
            <p
              class="service-selection"
              id="service-selection"
              aria-live="polite"
              aria-atomic="true"
            ></p>
            <!-- تبقى الحقول معطلة حتى تتهيأ المعالجة المحلية. | Keep fields disabled until local handling is initialized. -->
            <fieldset disabled data-form-fields>
              <legend class="visually-hidden">${t('a11y.form')}</legend>
              <p class="required-note">${t('form.required-note')}</p>
              <div class="form-grid">
                <div class="field ">
                  <label for="demo-name">${t('form.name.label')}</label>
                  <input
                    id="demo-name"
                    type="text"
                    required
                    maxlength="100"
                    autocomplete="off"
                    aria-describedby="name-help"
                  />
                  <small class="field-help" id="name-help">
                    ${t('form.name.help')}
                  </small>
                  <span class="field-error" id="name-error" hidden></span>
                </div>
                <div class="field ">
                  <label for="demo-phone">${t('form.phone.label')}</label>
                  <input
                    id="demo-phone"
                    type="tel"
                    required
                    dir="ltr"
                    autocomplete="off"
                    aria-describedby="phone-help"
                  />
                  <small class="field-help" id="phone-help">
                    ${t('form.phone.help')}
                  </small>
                  <span class="field-error" id="phone-error" hidden></span>
                </div>
                <div class="field ">
                  <label for="demo-email">${t('form.email.label')}</label>
                  <input
                    id="demo-email"
                    type="email"
                    dir="ltr"
                    maxlength="254"
                    autocomplete="off"
                    aria-describedby="email-help"
                  />
                  <small class="field-help" id="email-help">
                    ${t('form.email.help')}
                  </small>
                  <span class="field-error" id="email-error" hidden></span>
                </div>
                <div class="field ">
                  <label for="demo-service">${t('form.service.label')}</label>
                  <select
                    id="demo-service"
                    required
                    aria-describedby="service-help"
                  >
                    <option value="">${t('form.service.prompt')}</option>
                    ${services
                      .map(
                        (id) => /* HTML */ `
                          <option value="${id}">
                            ${t(
                              id === 'advice'
                                ? 'form.service.other'
                                : `service.${id}.title`,
                            )}
                          </option>
                        `,
                      )
                      .join('')}
                  </select>
                  <small class="field-help" id="service-help">
                    ${t('form.service.help')}
                  </small>
                  <span class="field-error" id="service-error" hidden></span>
                </div>
                <div class="field field--full">
                  <label for="demo-summary">${t('form.summary.label')}</label>
                  <textarea
                    id="demo-summary"
                    rows="4"
                    maxlength="600"
                    aria-describedby="summary-help"
                  ></textarea>
                  <small class="field-help" id="summary-help">
                    ${t('form.summary.help')}
                  </small>
                  <span class="field-error" id="summary-error" hidden></span>
                </div>
                <div class="field field--full consent-field">
                  <label class="checkbox-label" for="demo-consent">
                    <input id="demo-consent" type="checkbox" required />
                    <span>${t('form.consent.label')}</span>
                  </label>
                  <span class="field-error" id="consent-error" hidden></span>
                  <a
                    class="privacy-link"
                    href="${lang === 'ar'
                      ? '/privacy.html'
                      : '/en/privacy.html'}"
                    target="_blank"
                    rel="noopener noreferrer"
                  >
                    ${t('form.privacy.link')}
                  </a>
                </div>
              </div>
            </fieldset>
            <div data-form-actions>
              <button
                class="button button--primary form-submit"
                type="button"
                disabled
                data-complete
              >
                ${t('form.submit')}
              </button>
            </div>
            <div
              class="form-message form-message--success"
              role="region"
              aria-labelledby="demo-success-title"
              aria-describedby="demo-success-body"
              data-form-success
              tabindex="-1"
              hidden
            >
              <h4 id="demo-success-title">${t('form.success.title')}</h4>
              <p id="demo-success-body">${t('form.success.body')}</p>
              <button class="button button--primary" type="button" data-restart>
                ${t('form.restart')}
              </button>
            </div>
            <div
              class="form-message form-message--error"
              data-form-failure
              role="alert"
              hidden
            >
              <p>${t('form.failure')}</p>
              <button class="text-link" type="button" data-retry>
                ${t('form.retry')}
              </button>
            </div>
          </form>
        </div>
        <aside class="contact-details" aria-labelledby="contact-details-title">
          <h3 id="contact-details-title">${t('contact.details.heading')}</h3>
          <p class="contact-details-note">${t('contact.details.note')}</p>
          <dl>${['address', 'phone', 'email'].map(contactRow).join('')}</dl>
        </aside>
      </div>
      <script type="application/json" id="consultation-copy">
        ${JSON.stringify(clientCopy).replaceAll('<', '\\u003c')}
      </script>
    </section>
    <!-- تأكيد المغادرة يحمي المستخدم من فقد المدخلات عند تغيير اللغة. | Confirm navigation to avoid silently losing entries when changing language. -->
    <dialog
      class="language-dialog"
      id="language-confirmation"
      aria-labelledby="language-confirmation-title"
    >
      <h2 id="language-confirmation-title">${t('language.leave')}</h2>
      <form method="dialog">
        <button class="button button--primary" value="cancel" autofocus>
          ${t('language.cancel')}
        </button>
        <button
          class="button button--secondary"
          type="button"
          data-confirm-language
        >
          ${t('language.continue')}
        </button>
      </form>
    </dialog>
  `;
}
