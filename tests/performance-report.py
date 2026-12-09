"""Create the comparison from completed measured reports, without hard-coded scores."""
import json,statistics,hashlib
from pathlib import Path
ROOT=Path('docs/performance')
before=json.loads((ROOT/'before/summary.json').read_text(encoding='utf-8'))
after=json.loads((ROOT/'after/summary.json').read_text(encoding='utf-8'))
assert len(before)==len(after)==24,'Wait for all 48 Lighthouse runs to finish.'
rows=[]
for name in ['ar-home','en-home','ar-privacy','en-privacy']:
 for device in ['mobile','desktop']:
  old=[r for r in before if r['name']==name and r['device']==device]
  new=[r for r in after if r['name']==name and r['device']==device]
  assert len(old)==len(new)==3
  assert all(o['settings']==n['settings'] for o,n in zip(old,new)),(name,device)
  med=lambda rs,key:statistics.median(r[key] for r in rs)
  score=lambda rs,cat:statistics.median(r['scores'][cat] for r in rs)
  row={'page':name,'device':device,'before':{},'after':{}}
  for label,runs in [('before',old),('after',new)]:
   row[label]={'scores':{cat:{'median':score(runs,cat),'min':min(r['scores'][cat] for r in runs),'max':max(r['scores'][cat] for r in runs)} for cat in ['performance','accessibility','best-practices','seo']},'metrics':{key:{'median':med(runs,key),'min':min(r[key] for r in runs),'max':max(r[key] for r in runs)} for key in ['fcp','lcp','tbt','cls','speedIndex','jsBytes']}}
  rows.append(row)
(ROOT/'comparison.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
trace_before=json.loads((ROOT/'before/interaction-summary.json').read_text(encoding='utf-8'))
trace_after=json.loads((ROOT/'after/interaction-summary.json').read_text(encoding='utf-8'))
assert len(trace_before)==len(trace_after)==16

def app_reflows(case):
 return [e for e in case['forcedLayouts'] if any(f.get('url','').startswith('http://127.0.0.1:4173/') for f in e['args']['beginData']['stackTrace'])]
def failures(case):
 return [e for e in case['animationEvents'] if e.get('args',{}).get('data',{}).get('compositeFailed',0)&~(1<<17)]
lines=['# Production performance comparison','','> Retained performance-optimization snapshot. Later UI smoke audits are stored separately in navigation-update/.','',
'## Method','',
'- URL: Vite Preview on `http://127.0.0.1:4173/`, built with `npm run build`. Development-server numbers supplied in chat are not used as the baseline.',
'- Lighthouse 13.7.0, Edge/Chromium 158.0.4370.61 headless, Windows, Node 24.19.0. Same browser executable, audit harness, route order, Lighthouse defaults, and fresh temporary browser profile per run; three runs per page/device before and after (48 Lighthouse runs total). Browser tasks were run sequentially, not alongside another browser test.',
'- Mobile: 412 x 823, DPR 1.75, Lighthouse simulated mobile throttling (150 ms RTT, 1638.4 Kbps, 4x CPU). Desktop: 1350 x 940, DPR 1, Lighthouse desktop preset (40 ms RTT, 10240 Kbps, 1x CPU). Exact settings, environment and benchmark index are retained in each JSON report.',
'- Tables use medians of three runs. Full ranges are in `comparison.json`; no best-run selection. Local lab measurements are not field INP or a full manual accessibility audit.',
'- Additional CDP traces use the same four pages and two viewport profiles, cold caches, real network/CPU emulation, load plus scroll/hover/FAQ interactions. A separate stress variant delays each font and JavaScript request by 1.5 seconds. CDP stress timings are not Lighthouse timings. Raw traces are gzip-compressed DevTools JSON, importable after decompression.',
'', '## Lighthouse results','',
'| Page | Device | Performance before / after | FCP before / after (s) | LCP before / after (s) | TBT before / after (ms) | CLS before / after |',
'|---|---|---|---|---|---|---|']
for row in rows:
 b,a=row['before'],row['after']
 metric=lambda k,scale=1: f"{b['metrics'][k]['median']/scale:.3f} / {a['metrics'][k]['median']/scale:.3f}"
 lines.append(f"| {row['page']} | {row['device']} | {b['scores']['performance']['median']} / {a['scores']['performance']['median']} | {metric('fcp',1000)} | {metric('lcp',1000)} | {metric('tbt')} | {metric('cls')} |")
lines+=['','### Score ranges and retained categories','', '| Page | Device | Performance range before / after | Accessibility before / after | Best Practices before / after | SEO before / after |','|---|---|---|---|---|---|']
for row in rows:
 b,a=row['before']['scores'],row['after']['scores']
 rng=lambda s:f"{s['min']}-{s['max']}"
 lines.append(f"| {row['page']} | {row['device']} | {rng(b['performance'])} / {rng(a['performance'])} | {b['accessibility']['median']} / {a['accessibility']['median']} | {b['best-practices']['median']} / {a['best-practices']['median']} | {b['seo']['median']} / {a['seo']['median']} |")
lines+=['','SEO remains intentionally constrained by `noindex, follow` on all four pages. The only failing SEO audit remains `is-crawlable`; no indexing directive was removed.','',
'## Proven causes and fixes','',
'1. **Late mobile navigation collapse:** the delayed baseline trace moves `#main` from y=262 to y=73 after navigation initialization. Mobile navigation is now given its compact state in CSS before first paint using a tiny head bootstrap; the toggle space is reserved. With JavaScript disabled, the complete navigation remains visible.','2. **Synchronous geometry read during initialization:** baseline Lighthouse attributes forced reflow to `main-CtIhw5Dd.js`, line 1, column 969, the section tracker reading header/section rectangles after DOM writes. Section tracking now uses IntersectionObserver and post-layout ResizeObserver data, with no per-scroll geometry loop. The initial observer setup runs after layout is clean.','3. **Animation runtime and competing transforms:** GSAP was used only for simple reveals, counter interpolation and rule scaling. Traces show synchronous geometry reads from its motion bundle. Native Web Animations preserve 8/12/18 px entrance distances, 650/700 ms duration, 90 ms stagger, easing and 1.1 s counters; independent `translate` composes with hover `transform`. Rule scaling is a compositor transform animation. GSAP and its package-lock entry were removed. Counters have a fixed box and update text only when the displayed integer changes.','4. **Paint-bound hover effects:** trace failures identify border colors, box shadows, text color and image `object-position`. Border/shadow emphasis now fades through opacity on decorative layers; transform/opacity carry movement. The architectural image still pans, through a clipped transform with reserved dimensions. Visible endpoint styles and icons are retained.','5. **Fonts and images:** the English font subset retains the full weight axis and pins the previously-default width axis to 100; Arabic UI subsets avoid downloading both full Arabic fonts for the English language link. English fallback font metrics reduce swap movement. Full Arabic fonts remain, as do local licenses. AVIF derivatives use the existing original illustration at quality 55, with WebP fallback, responsive sizes and explicit dimensions. No new image or layout was substituted.','',
'## Interaction and delayed-loading trace results','',
'Layout-shift sums below exclude recent user input and refer to the scripted load window, not the Lighthouse session metric. All post-load unexpected shifts remained zero.','',
'| Case | Load shift sum before / after | App-forced layouts before / after | App-forced layout time before / after (ms) | Actionable compositor failure events before / after |','|---|---|---|---|---|']
for b,a in zip(trace_before,trace_after):
 assert b['id']==a['id']
 shift=lambda c:sum(s['value'] for s in c['loadShifts'] if not s['input'])
 br,ar=app_reflows(b),app_reflows(a)
 lines.append(f"| {a['id']} | {shift(b):.6f} / {shift(a):.6f} | {len(br)} / {len(ar)} | {sum(e.get('dur',0) for e in br)/1000:.3f} / {sum(e.get('dur',0) for e in ar)/1000:.3f} | {len(failures(b))} / {len(failures(a))} |")
skipped=sum(1 for c in trace_after for e in c['animationEvents'] if e.get('args',{}).get('data',{}).get('compositeFailed',0)==(1<<17))
lines += ['',f"Blink also recorded {skipped} `ANIMATION_HAS_NO_VISIBLE_CHANGE` events after optimization (bit 17), when the image transition was leaving the viewport. These are retained in raw traces and distinguished from unsupported properties or paint work. Playwright's own hit-target/evaluation geometry reads have empty script URLs; they are retained in raw `forcedLayouts` but are not attributed to application code. The regression guard excludes only Blink's documented no-visible-change flag, not other failure masks.", '',
'## Transfer size and files','',
'| Page/device | JS transferred before / after (bytes) |','|---|---|']
for row in rows:
 lines.append(f"| {row['page']} / {row['device']} | {int(row['before']['metrics']['jsBytes']['median'])} / {int(row['after']['metrics']['jsBytes']['median'])} |")
lines+=['', '- Motion module on disk: 71.67 KB to 2.03 KB; compressed build estimate 28.03 KB to 0.95 KB. These are build bytes, distinct from the transfer-byte table above.',
'- Latin font: 230,696 bytes to 68,552 bytes; full Arabic fonts remain 71,464 and 75,856 bytes. The English-page Arabic UI subsets are 3,992 and 4,188 bytes.',
'- Hero at 800 px: WebP baseline 142,928 bytes; AVIF derivative 80,924 bytes. WebP remains available for non-AVIF browsers.',
'- Production minification and unused-JavaScript audits already passed at baseline and continue to pass; the reported 752 KiB minification and 116 KiB unused JS from development were not treated as production measurements.',
'', '## Verification and reproduction','',
'Passed: Node validation tests; build; 24 route/viewport checks; bilingual keyboard, forms, navigation, privacy, no-JS and language preservation; picker interactions; reduced motion; counter once-only behavior; contrast; 16 normal/delayed trace regression cases.',
'', 'Commands and environment paths are documented in README.md. Run the audit harness with `before 3` or `after 3`; do not overwrite the retained baseline when testing subsequent changes. The before/after `source-hashes.json` files record the measured source versions.',
'', 'Reports: each case has three JSON reports plus a first-run HTML report, Lighthouse trace and DevTools log in the corresponding `before/` or `after/` directory. `comparison.json` contains full min/median/max metrics. `interaction-summary.json` contains attributed shift rectangles, stacks and animation failure events.','',
'Implementation guidance consulted: [Chrome: non-composited animations](https://developer.chrome.com/docs/lighthouse/performance/non-composited-animations), [DevTools performance insights](https://developer.chrome.com/blog/devtools-insights-sidebar). Failure-mask classification was verified against the installed Lighthouse trace engine (`models/trace/insights/CLSCulprits.js`).', '']
(ROOT/'report.md').write_text('\n'.join(lines),encoding='utf-8')
print('Wrote docs/performance/report.md and comparison.json from all 48 measured Lighthouse runs.')
