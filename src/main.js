import { initSections } from './modules/sections.js';
import { initConsultation } from './modules/consultation.js';
import { initLanguage } from './modules/language.js';

// ابدأ النموذج قبل اللغة حتى يمكن اكتشاف المدخلات غير المكتملة.
// Initialize the form before language switching so unsaved entries can be detected.
const consultation = initConsultation();
initLanguage(consultation.isDirty);
initSections();

// حمّل الحركة عند الحاجة فقط؛ تبقى الصفحة مكتملة إذا تعذر تحميلها.
// Load motion only when needed; the complete page remains usable if it cannot load.
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
if (!reduceMotion.matches && document.querySelector('[data-reveal]')) {
  import('./modules/motion.js').then(({ initMotion }) => initMotion()).catch(() => { /* تبقى الصفحة قابلة للاستخدام دون الحركة. | The page remains usable without animation. */ });
}

// أجّل التمرير السلس حتى يستقر موضع الرابط بعد التحميل أو الرجوع.
// Enable smooth scrolling after the initial or restored anchor position has settled.
window.addEventListener('pageshow', () => {
  requestAnimationFrame(() => requestAnimationFrame(() => { document.documentElement.setAttribute('data-navigation-ready', ''); }));
});
