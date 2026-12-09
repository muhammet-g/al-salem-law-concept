const ids = ['home', 'trust', 'services', 'about', 'process', 'faq', 'contact'];

export function initSections() {
  if (!document.getElementById('home')) return;
  const sections = ids.map((id) => document.getElementById(id));
  const links = [...document.querySelectorAll('.primary-navigation a')];
  const header = document.querySelector('.site-header');
  let current = -1;
  let headerHeight = 96;
  let sectionObserver;
  const setCurrent = (index) => {
    if (index === current) return;
    current = index;
    document.documentElement.dataset.currentSection = ids[index];
    links.forEach((link) => {
      if (link.hash === `#${ids[index]}`) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
    document.dispatchEvent(new CustomEvent('sectionchange', { detail: { id: ids[index] } }));
  };
  const observeSections = () => {
    sectionObserver?.disconnect();
    const marker = Math.min(Math.max(120, headerHeight + 24), window.innerHeight - 1);
    sectionObserver = new IntersectionObserver((entries) => {
      const active = entries.filter((entry) => entry.isIntersecting).at(-1);
      if (active) setCurrent(sections.indexOf(active.target));
    }, { rootMargin: `-${marker}px 0px -${Math.max(0, window.innerHeight - marker - 1)}px 0px`, threshold: 0 });
    sections.forEach((section) => sectionObserver.observe(section));
  };
  // ResizeObserver supplies post-layout geometry, avoiding synchronous layout reads.
  new ResizeObserver(([entry]) => {
    headerHeight = entry.borderBoxSize[0].blockSize;
    observeSections();
  }).observe(header);
  window.addEventListener('resize', observeSections);
  window.addEventListener('pageshow', (event) => { if (event.persisted) observeSections(); });
  // The first observation starts in ResizeObserver, after layout is already clean.
}
