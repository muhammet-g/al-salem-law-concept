import { initSections } from './modules/sections.js';
import { initConsultation } from './modules/consultation.js';
import { initLanguage } from './modules/language.js';

const consultation = initConsultation();
initLanguage(consultation.isDirty);
initSections();

const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
if (!reduceMotion.matches && document.querySelector('[data-reveal]')) {
  import('./modules/motion.js').then(({ initMotion }) => initMotion()).catch(() => { /* The complete page remains usable without animation. */ });
}

window.addEventListener('pageshow', () => {
  requestAnimationFrame(() => requestAnimationFrame(() => { document.documentElement.setAttribute('data-navigation-ready', ''); }));
});
