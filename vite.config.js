import { defineConfig } from 'vite';
import { fileURLToPath } from 'node:url';
import { pages } from './build/pages.js';

// أربع صفحات HTML مستقلة؛ لا تضف تحويل SPA يحجب صفحات الخصوصية واللغات.
// Four independent HTML pages; avoid an SPA rewrite that masks privacy and language routes.
export default defineConfig({
  plugins: [pages()],
  build: {
    rolldownOptions: {
      input: {
        arabic: fileURLToPath(new URL('./index.html', import.meta.url)),
        english: fileURLToPath(new URL('./en/index.html', import.meta.url)),
        privacyArabic: fileURLToPath(new URL('./privacy.html', import.meta.url)),
        privacyEnglish: fileURLToPath(new URL('./en/privacy.html', import.meta.url)),
      },
    },
  },
});
