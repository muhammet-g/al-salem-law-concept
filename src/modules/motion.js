// حركة دخول وعدادات؛ تتوقف عند تقليل الحركة أو مغادرة الصفحة.
// Entrance animations and counters; stop when reduced motion is requested or the page is left.
export function initMotion() {
  const media = window.matchMedia('(prefers-reduced-motion: no-preference)');
  const counters = [...document.querySelectorAll('[data-count]')];
  const formatter = new Intl.NumberFormat(document.documentElement.lang === 'ar' ? 'ar-SA' : 'en');
  const animations = new Set();
  const activeCounters = new Map();
  let counterObserver;
  let revealObserver;
  let frame;
  const ease = 'cubic-bezier(.215,.61,.355,1)';
  const animate = (element, distance, duration, delay = 0) => {
    // translate مستقل حتى لا يتعارض مع transform في CSS. | Independent translate avoids conflicting with CSS transforms.
    // ثبّت إطار البداية خلال التأخير لتجنب القفزة عند بدء دور العنصر.
    // Hold the first keyframe during the delay to prevent a jump when the element's turn starts.
    const animation = element.animate(
      [{ translate: `0 ${distance}px` }, { translate: '0 0' }],
      { duration, delay, easing: ease, fill: 'backwards' },
    );
    animations.add(animation);
    animation.finished.then(() => animations.delete(animation), () => animations.delete(animation));
  };
  // إطار واحد يحدّث العدادات النشطة فقط. | A single frame loop updates only active counters.
  const tick = (now) => {
    for (const [element, state] of activeCounters) {
      const progress = Math.min(1, (now - state.start) / 1100);
      const value = Math.round(state.target * (1 - (1 - progress) ** 3));
      if (value !== state.value) {
        state.output.textContent = state.labels[value];
        state.value = value;
      }
      if (progress === 1) {
        element.dataset.countComplete = 'true';
        activeCounters.delete(element);
      }
    }
    frame = activeCounters.size ? requestAnimationFrame(tick) : undefined;
  };
  // أوقف المراقبين والحركة، وأظهر الأرقام النهائية. | Stop observers and animations, and expose final counter values.
  const stop = () => {
    counterObserver?.disconnect();
    revealObserver?.disconnect();
    cancelAnimationFrame(frame);
    frame = undefined;
    activeCounters.clear();
    animations.forEach((animation) => animation.cancel());
    animations.clear();
    counters.forEach((element) => {
      element.querySelector('[data-count-value]').textContent = formatter.format(Number(element.dataset.count));
      if (element.dataset.counted) element.dataset.countComplete = 'true';
    });
  };
  // شغّل الحركة المسموحة فقط، مع عدم إعادة العناصر التي ظهرت. | Start only permitted motion without replaying revealed elements.
  const start = () => {
    if (!media.matches) return;
    counterObserver = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        counterObserver.unobserve(entry.target);
        const element = entry.target;
        if (element.dataset.counted) continue;
        element.dataset.counted = 'true';
        const target = Number(element.dataset.count);
        activeCounters.set(element, { target, start: performance.now(), value: -1, output: element.querySelector('[data-count-value]'), labels: Array.from({ length: target + 1 }, (_, i) => formatter.format(i)) });
      }
      if (activeCounters.size && frame === undefined) frame = requestAnimationFrame(tick);
    }, { threshold: .5 });
    counters.forEach((element) => counterObserver.observe(element));
    revealObserver = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        const target = entry.target;
        revealObserver.unobserve(target);
        if (target.dataset.revealed) continue;
        target.dataset.revealed = 'true';
        if (target.dataset.reveal === 'cards') {
          [...target.children].forEach((child, index) => animate(child, 18, 650, index * 90));
        } else if (target.dataset.reveal === 'steps') {
          target.querySelectorAll('.process-number').forEach((child, index) => animate(child, 12, 650, index * 90));
        } else {
          animate(target, 8, 700);
          target.classList.add('is-revealed');
        }
      }
    }, { threshold: .15 });
    document.querySelectorAll('[data-reveal]').forEach((element) => revealObserver.observe(element));
  };
  media.addEventListener('change', () => { stop(); start(); });
  window.addEventListener('pagehide', stop);
  window.addEventListener('pageshow', (event) => { if (event.persisted) start(); });
  start();
}
