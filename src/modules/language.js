// حافظ على القسم الحالي، واطلب تأكيدًا قبل مغادرة نموذج يحوي مدخلات.
// Preserve the current section and confirm navigation away from a populated form.
export function initLanguage(isDirty) {
  const links = document.querySelectorAll('[data-language-link]');
  const dialog = document.querySelector('#language-confirmation');
  const sections = new Set(['home', 'trust', 'services', 'service-corporate', 'service-contracts', 'service-disputes', 'service-employment', 'service-real-estate', 'service-advice', 'about', 'approach', 'process', 'faq', 'contact']);
  let pendingLink;
  let activeSection;
  const updateTargets = () => {
    const section = activeSection || window.location.hash.slice(1);
    links.forEach((link) => { link.hash = sections.has(section) ? section : ''; });
  };
  // يُحفظ تفضيل اللغة وحده؛ لا تُنقل قيم النموذج إلى الرابط أو التخزين. | Persist only the language preference; never put form values in URLs or storage.
  const remember = (link) => {
    try { window.localStorage.setItem('preferred-language', link.hreflang); } catch { /* تعمل اللغة دون تخزين التفضيل. | Language navigation works without storage. */ }
  };
  for (const link of links) {
    link.addEventListener('click', (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      updateTargets();
      if (dialog && isDirty()) {
        event.preventDefault(); pendingLink = link.cloneNode(); dialog.showModal();
      } else remember(link);
    });
  }
  dialog?.querySelector('[data-confirm-language]').addEventListener('click', () => {
    if (!pendingLink) return;
    remember(pendingLink);
    const target = new URL(pendingLink.href);
    window.location.assign(target.href);
  });
  updateTargets();
  window.addEventListener('hashchange', () => { activeSection = undefined; updateTargets(); });
  document.addEventListener('sectionchange', (event) => { activeSection = event.detail.id; updateTargets(); });
}
