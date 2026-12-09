// تستورد main هذه الوحدة عند السماح بالحركة فقط؛ HTML يحمل المحتوى والأرقام النهائية.
// مراقب الظهور يبدأ العمل مرة واحدة، وstop ينظفه عند المغادرة أو تقليل الحركة.
const COUNTER_DURATION = 1100;
const CARD_DURATION = 650;
const HEADING_DURATION = 700;
const STAGGER_DELAY = 90;

export function initMotion() {
  const media = window.matchMedia('(prefers-reduced-motion: no-preference)');
  const counters = [...document.querySelectorAll('[data-count]')];
  const formatter = new Intl.NumberFormat(
    document.documentElement.lang === 'ar' ? 'ar-SA' : 'en',
  );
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
    animation.finished.then(
      () => animations.delete(animation),
      () => animations.delete(animation),
    );
  };
  // إطار واحد يحدّث العدادات النشطة فقط. | A single frame loop updates only active counters.
  const tick = (now) => {
    for (const [element, state] of activeCounters) {
      const progress = Math.min(1, (now - state.start) / COUNTER_DURATION);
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
      element.querySelector('[data-count-value]').textContent =
        formatter.format(Number(element.dataset.count));
      if (element.dataset.counted) element.dataset.countComplete = 'true';
    });
  };
  const startCounter = (element) => {
    if (element.dataset.counted) return;
    element.dataset.counted = 'true';
    const target = Number(element.dataset.count);
    activeCounters.set(element, {
      target,
      start: performance.now(),
      value: -1,
      output: element.querySelector('[data-count-value]'),
      labels: Array.from({ length: target + 1 }, (_, value) =>
        formatter.format(value),
      ),
    });
  };

  const reveal = (element) => {
    if (element.dataset.revealed) return;
    element.dataset.revealed = 'true';
    if (element.dataset.reveal === 'cards') {
      [...element.children].forEach((card, index) => {
        animate(card, 18, CARD_DURATION, index * STAGGER_DELAY);
      });
      return;
    }
    if (element.dataset.reveal === 'steps') {
      element.querySelectorAll('.process-number').forEach((number, index) => {
        animate(number, 12, CARD_DURATION, index * STAGGER_DELAY);
      });
      return;
    }
    animate(element, 8, HEADING_DURATION);
    element.classList.add('is-revealed');
  };

  // المراقبان يحددان متى يبدأ العمل؛ دالتا البدء تحددان ما الذي يتغير.
  const start = () => {
    if (!media.matches) return;
    counterObserver = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          counterObserver.unobserve(entry.target);
          startCounter(entry.target);
        }
        if (activeCounters.size && frame === undefined)
          frame = requestAnimationFrame(tick);
      },
      { threshold: 0.5 },
    );
    counters.forEach((element) => counterObserver.observe(element));
    revealObserver = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          revealObserver.unobserve(entry.target);
          reveal(entry.target);
        }
      },
      { threshold: 0.15 },
    );
    document
      .querySelectorAll('[data-reveal]')
      .forEach((element) => revealObserver.observe(element));
  };
  media.addEventListener('change', () => {
    stop();
    start();
  });
  window.addEventListener('pagehide', stop);
  window.addEventListener('pageshow', (event) => {
    if (event.persisted) start();
  });
  start();
}
