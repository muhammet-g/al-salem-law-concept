const ids = ['home', 'trust', 'services', 'about', 'process', 'faq', 'contact'];

// تستدعيه main في الرئيسية؛ ينشر معرف القسم للغة ويحدّث aria-current للتنقل.
// شريط مراقبة بارتفاع بكسل تحت الرأس يحدد القسم دون قياسه في كل حدث scroll.
// تتبّع القسم النشط للتنقل وتبديل اللغة باستخدام المراقبين بدل قياس الصفحة عند كل تمرير.
export function initSections() {
  if (!document.getElementById('home')) return;
  const sections = ids.map((id) => document.getElementById(id));
  const links = [...document.querySelectorAll('.primary-navigation a')];
  const header = document.querySelector('.site-header');
  let currentSection;
  let headerHeight = 96;
  let sectionObserver;
  const setCurrent = (id) => {
    if (id === currentSection) return;
    currentSection = id;
    document.documentElement.dataset.currentSection = id;
    links.forEach((link) => {
      if (link.hash === `#${id}`) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
    document.dispatchEvent(
      new CustomEvent('sectionchange', { detail: { id } }),
    );
  };
  const observeSections = () => {
    sectionObserver?.disconnect();
    const marker = Math.min(
      Math.max(120, headerHeight + 24),
      window.innerHeight - 1,
    );
    sectionObserver = new IntersectionObserver(
      (entries) => {
        const active = entries.filter((entry) => entry.isIntersecting).at(-1);
        if (active) setCurrent(active.target.id);
      },
      {
        rootMargin: `-${marker}px 0px -${Math.max(0, window.innerHeight - marker - 1)}px 0px`,
        threshold: 0,
      },
    );
    sections.forEach((section) => sectionObserver.observe(section));
  };
  // قياسات الترويسة تأتي بعد التخطيط لتجنب إجبار المتصفح على إعادة الحساب. | ResizeObserver provides post-layout header geometry, avoiding forced layout.
  new ResizeObserver(([entry]) => {
    headerHeight = entry.borderBoxSize[0].blockSize;
    observeSections();
  }).observe(header);
  window.addEventListener('resize', observeSections);
  window.addEventListener('pageshow', (event) => {
    if (event.persisted) observeSections();
  });
  // تبدأ المراقبة الأولى بعد استقرار التخطيط. | The first observation starts after layout has settled.
}
