import { validateField } from '../lib/validation.js';

// تستدعيه main بعد وجود HTML؛ يتعامل مع القالب في build/consultation والتحقق النقي في lib.
// الحالة محلية: حقول لُمست ومحاولة إكمال؛ اللغة لا تحتاج إلا الدالة isDirty.
// تحقق محلي وإدارة حالات النموذج؛ لا توجد عملية إرسال شبكي.
export function initConsultation() {
  const form = document.querySelector('#consultation-form');
  if (!form) return { isDirty: () => false };
  const copy = JSON.parse(
    document.querySelector('#consultation-copy').textContent,
  );
  const keys = ['name', 'phone', 'email', 'service', 'summary', 'consent'];
  const fields = Object.fromEntries(
    keys.map((key) => [key, form.querySelector(`#demo-${key}`)]),
  );
  const serviceKeys = new Set(Object.keys(copy.services));
  const fieldset = form.querySelector('[data-form-fields]');
  const actions = form.querySelector('[data-form-actions]');
  const button = form.querySelector('[data-complete]');
  const errorSummary = form.querySelector('#form-errors');
  const errorList = form.querySelector('[data-error-list]');
  const success = form.querySelector('[data-form-success]');
  const failure = form.querySelector('[data-form-failure]');
  const selection = form.querySelector('#service-selection');
  const touched = new Set();
  let attempted = false;

  // اربط رسالة الخطأ بالحقل لقارئات الشاشة. | Associate each field error with its control for assistive technology.
  const showFieldError = (key) => {
    const control = fields[key];
    const messageKey = validateField(key, control, serviceKeys);
    const error = form.querySelector(`#${key}-error`);
    error.textContent = messageKey ? copy.errors[messageKey] : '';
    error.hidden = !messageKey;
    control.setAttribute('aria-invalid', String(Boolean(messageKey)));
    control.setAttribute(
      'aria-describedby',
      [key !== 'consent' ? `${key}-help` : '', messageKey ? `${key}-error` : '']
        .filter(Boolean)
        .join(' '),
    );
    return messageKey;
  };

  // ملخص أخطاء قابل للتركيز بروابط إلى الحقول المتأثرة. | Focusable error summary linking to affected fields.
  const updateSummary = () => {
    errorList.replaceChildren();
    for (const key of keys) {
      const messageKey = showFieldError(key);
      if (!messageKey) continue;
      const li = document.createElement('li');
      const link = document.createElement('a');
      link.href = `#demo-${key}`;
      link.textContent = copy.errors[messageKey];
      link.addEventListener('click', () => fields[key].focus());
      li.append(link);
      errorList.append(li);
    }
    errorSummary.hidden = !errorList.children.length;
    return !errorSummary.hidden;
  };

  // مسح القيم وحالات التحقق معًا، دون تخزين مدخلات. | Clear values and validation state together without storing entries.
  const reset = () => {
    form.reset();
    touched.clear();
    attempted = false;
    errorSummary.hidden = true;
    selection.textContent = '';
    failure.hidden = true;
    errorList.replaceChildren();
    for (const key of keys) {
      fields[key].removeAttribute('aria-invalid');
      fields[key].setAttribute(
        'aria-describedby',
        key === 'consent' ? '' : `${key}-help`,
      );
      const error = form.querySelector(`#${key}-error`);
      error.hidden = true;
      error.textContent = '';
    }
  };

  // العودة للتحرير تمسح التجربة السابقة؛ التركيز واختيار الخدمة مسؤولية المستدعي.
  const restartForm = () => {
    reset();
    success.hidden = true;
    fieldset.hidden = false;
    actions.hidden = false;
  };

  // الإكمال يراجع المدخلات ثم يمسحها ويعرض نتيجة تجريبية فقط. | Completion validates, clears entries and shows a demo result only.
  const complete = () => {
    if (button.disabled) return;
    attempted = true;
    failure.hidden = true;
    if (updateSummary()) {
      errorSummary.focus();
      return;
    }
    button.disabled = true;
    try {
      reset();
      fieldset.hidden = true;
      actions.hidden = true;
      success.hidden = false;
      success.focus();
    } catch {
      failure.hidden = false;
      failure.querySelector('button').focus();
    } finally {
      button.disabled = false;
    }
  };

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    complete();
  });
  form.addEventListener('keydown', (event) => {
    if (
      event.key === 'Enter' &&
      event.target.matches('input:not([type="checkbox"])')
    ) {
      event.preventDefault();
      complete();
    }
  });
  button.addEventListener('click', complete);
  form.querySelector('[data-retry]').addEventListener('click', complete);
  form.querySelector('[data-restart]').addEventListener('click', () => {
    restartForm();
    fields.name.focus();
  });
  for (const key of keys) {
    fields[key].addEventListener('blur', () => {
      touched.add(key);
      showFieldError(key);
    });
    fields[key].addEventListener('input', () => {
      if (attempted) updateSummary();
      else if (touched.has(key)) showFieldError(key);
    });
  }

  // أعلن الخدمة المختارة دون تغيير بقية مدخلات المستخدم. | Announce the selected service without replacing other entries.
  const announceService = () => {
    const title = copy.services[fields.service.value];
    selection.textContent = title
      ? copy.selected.replace('{service}', title)
      : '';
  };
  fields.service.addEventListener('change', announceService);
  document.addEventListener('click', (event) => {
    const link = event.target.closest('a');
    if (!link || !link.getAttribute('href')?.endsWith('#contact')) return;
    if (link.dataset.service && serviceKeys.has(link.dataset.service)) {
      if (!success.hidden) {
        restartForm();
      }
      fields.service.value = link.dataset.service;
      showFieldError('service');
      announceService();
      if (attempted) updateSummary();
    }
    requestAnimationFrame(() =>
      document
        .querySelector('#consultation-form-title')
        .focus({ preventScroll: true }),
    );
  });

  // لا تستعد المدخلات الشخصية عند الرجوع من ذاكرة التنقل. | Do not restore personal entries from the navigation cache.
  window.addEventListener('pagehide', restartForm);
  // تفعيل الحقول بعد ربط المعالجات فقط؛ تبقى معطلة دون JavaScript. | Enable fields only after handlers are attached; they stay disabled without JavaScript.
  fieldset.disabled = false;
  button.disabled = false;
  return {
    isDirty: () =>
      keys.some((key) =>
        key === 'consent'
          ? fields[key].checked
          : fields[key].value.trim() !== '',
      ),
  };
}
