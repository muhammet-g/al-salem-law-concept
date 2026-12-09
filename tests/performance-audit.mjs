import { mkdir, writeFile } from 'node:fs/promises';
import { gzipSync } from 'node:zlib';
import { pathToFileURL } from 'node:url';
import path from 'node:path';

const stage = process.argv[2] || 'after';
const runs = Number(process.argv[3] || 3);
const toolRoot =
  process.env.LIGHTHOUSE_ROOT ||
  'C:/Users/malah/AppData/Local/npm-cache/_npx/0f94ee7615faf582/node_modules';
const { default: lighthouse } = await import(
  pathToFileURL(path.join(toolRoot, 'lighthouse/core/index.js'))
);
const { default: desktopConfig } = await import(
  pathToFileURL(path.join(toolRoot, 'lighthouse/core/config/desktop-config.js'))
);
const { launch } = await import(
  pathToFileURL(path.join(toolRoot, 'chrome-launcher/dist/index.js'))
);
const out = path.resolve(
  process.env.PERFORMANCE_OUTPUT || `docs/refactoring/${stage}/lighthouse`,
);
await mkdir(out, { recursive: true });
const cases = [
  ['ar-home', '/'],
  ['en-home', '/en/'],
  ['ar-privacy', '/privacy.html'],
  ['en-privacy', '/en/privacy.html'],
];
const results = [];
for (const [name, route] of cases) {
  for (const device of ['mobile', 'desktop']) {
    for (let run = 1; run <= runs; run++) {
      const chrome = await launch({
        chromePath:
          process.env.EDGE_PATH ||
          'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
        chromeFlags: [
          '--headless=new',
          '--no-first-run',
          '--disable-extensions',
        ],
      });
      try {
        const result = await lighthouse(
          `${process.env.BASE_URL || 'http://127.0.0.1:4173'}${route}`,
          {
            port: chrome.port,
            output: ['json', 'html'],
            logLevel: 'error',
            onlyCategories: [
              'performance',
              'accessibility',
              'best-practices',
              'seo',
            ],
          },
          device === 'desktop' ? desktopConfig : undefined,
        );
        if (result.lhr.runtimeError)
          throw new Error(JSON.stringify(result.lhr.runtimeError));
        const id = `${name}-${device}-${run}`;
        await writeFile(path.join(out, `${id}.json`), result.report[0]);
        if (run === 1) {
          await writeFile(path.join(out, `${id}.html`), result.report[1]);
          const trace =
            result.artifacts.Trace || result.artifacts.traces?.defaultPass;
          if (trace)
            await writeFile(
              path.join(out, `${id}.trace.json.gz`),
              gzipSync(JSON.stringify(trace)),
            );
          await writeFile(
            path.join(out, `${id}.devtools.json.gz`),
            gzipSync(JSON.stringify(result.artifacts.DevtoolsLog || [])),
          );
        }
        const a = result.lhr.audits;
        const record = {
          name,
          route,
          device,
          run,
          scores: Object.fromEntries(
            Object.entries(result.lhr.categories).map(([k, v]) => [
              k,
              Math.round(v.score * 100),
            ]),
          ),
          fcp: a['first-contentful-paint'].numericValue,
          lcp: a['largest-contentful-paint'].numericValue,
          tbt: a['total-blocking-time'].numericValue,
          cls: a['cumulative-layout-shift'].numericValue,
          speedIndex: a['speed-index'].numericValue,
          version: result.lhr.lighthouseVersion,
          environment: result.lhr.environment,
          settings: result.lhr.configSettings,
          failed: Object.values(a)
            .filter((a) => a.score !== null && a.score < 1)
            .map((a) => ({
              id: a.id,
              score: a.score,
              displayValue: a.displayValue,
            })),
          jsBytes: a['resource-summary']?.details?.items?.find(
            (i) => i.resourceType === 'script',
          )?.transferSize,
        };
        results.push(record);
        await writeFile(
          path.join(out, 'summary.json'),
          JSON.stringify(results, null, 2),
        );
        console.log(
          JSON.stringify({
            stage,
            id,
            scores: record.scores,
            cls: record.cls,
            lcp: Math.round(record.lcp),
            tbt: record.tbt,
          }),
        );
      } finally {
        await chrome.kill();
      }
    }
  }
}
