"""Guard the retained performance snapshot traces plus current static budgets."""
import json
from pathlib import Path
cases=json.loads(Path('docs/performance/after/interaction-summary.json').read_text(encoding='utf-8'))
assert len(cases)==16
for case in cases:
 shifts=[s for s in case['loadShifts'] if not s['input']]
 assert sum(s['value'] for s in shifts)<.1,(case['id'],shifts)
 assert not [s for s in case['interactionShifts'] if not s['input']],case['id']
 application_reflows=[e for e in case['forcedLayouts'] if any(frame.get('url','').startswith('http://127.0.0.1:4173/') for frame in e['args']['beginData']['stackTrace'])]
 assert not application_reflows,(case['id'],application_reflows)
 # Blink 1<<17 means no visible change (e.g. an image scrolled offscreen).
 # Retain it in the raw trace, but do not mistake a skipped animation for paint work.
 failures=[e for e in case['animationEvents'] if e.get('args',{}).get('data',{}).get('compositeFailed',0) & ~(1<<17)]
 assert not failures,(case['id'],failures[:1])
for path in ['dist/index.html','dist/en/index.html','dist/privacy.html','dist/en/privacy.html']:
 html=Path(path).read_text(encoding='utf-8')
 assert 'content="noindex, follow"' in html,path
 assert 'class="section-progress"' not in html,path
 assert 'class="nav-label--compact"' in html,path
assert 'gsap' not in json.loads(Path('package.json').read_text(encoding='utf-8')).get('dependencies',{})
assert all(p.stat().st_size<16000 for p in Path('dist/assets').glob('*.js'))
print('PASS: 16 normal/delayed production traces, CLS < 0.1, zero application reflows, zero actionable compositor failures, noindex and JS size budget.')
