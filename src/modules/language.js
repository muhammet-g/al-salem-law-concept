// تستدعيه main بدالة isDirty من النموذج؛ يستمع إلى sectionchange من sections.
// الروابط تعمل دون JS؛ هذه الوحدة تحفظ القسم وتحذر قبل فقد المدخلات فقط.
// حافظ على القسم الحالي، واطلب تأكيدًا قبل مغادرة نموذج يحوي مدخلات.
export function initLanguage(isDirty) {
  const links = document.querySelectorAll('[data-language-link]');
  const dialog = document.querySelector('#language-confirmation');
  const sections = new Set([
    'home',
    'trust',
    'services',
    'service-corporate',
    'service-contracts',
    'service-disputes',
    'service-employment',
    'service-real-estate',
    'service-advice',
    'about',
    'approach',
    'process',
    'faq',
    'contact',
  ]);
  let pendingNavigation;
  let activeSection;
  const updateTargets = () => {
    const section = activeSection || window.location.hash.slice(1);
    links.forEach((link) => {
      link.hash = sections.has(section) ? section : '';
    });
  };
  // يُحفظ تفضيل اللغة وحده؛ لا تُنقل قيم النموذج إلى الرابط أو التخزين. | Persist only the language preference; never put form values in URLs or storage.
  const rememberLanguage = (language) => {
    try {
      window.localStorage.setItem('preferred-language', language);
    } catch {
      /* تعمل اللغة دون تخزين التفضيل. */
    }
  };
  for (const link of links) {
    link.addEventListener('click', (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)
        return;
      updateTargets();
      if (dialog && isDirty()) {
        event.preventDefault();
        // قد يغيّر مراقب القسم الرابط أثناء فتح النافذة؛ ثبّت وجهة النقر نفسها.
        pendingNavigation = { href: link.href, language: link.hreflang };
        dialog.showModal();
      } else rememberLanguage(link.hreflang);
    });
  }
  dialog
    ?.querySelector('[data-confirm-language]')
    .addEventListener('click', () => {
      if (!pendingNavigation) return;
      rememberLanguage(pendingNavigation.language);
      window.location.assign(pendingNavigation.href);
    });
  updateTargets();
  window.addEventListener('hashchange', () => {
    activeSection = undefined;
    updateTargets();
  });
  document.addEventListener('sectionchange', (event) => {
    activeSection = event.detail.id;
    updateTargets();
  });
}
