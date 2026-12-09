"""Guard live traces tied to the current runtime sources, plus build budgets."""

import json, sys
from browser_support import ROOT, BASE, source_hashes
from pathlib import Path


def classify_animations(events):
    """Keep every event; distinguish the native disclosure from regressions."""
    running = {}
    intentional = []
    failures = []
    for event in events:
        identity = (
            event.get("pid"),
            event.get("tid"),
            event.get("id2", {}).get("local"),
        )
        data = event.get("args", {}).get("data", {})
        if event.get("ph") == "b":
            running[identity] = data
        # Blink bit 17 means no visible change, as in the original guard.
        mask = data.get("compositeFailed", 0) & ~(1 << 17)
        if not mask:
            continue
        animation = running.get(identity, {})
        property_name = animation.get("displayName")
        # Native details deliberately interpolates height and switches content-visibility.
        # Require its exact shadow target, property and failure reason; never waive other motion.
        native_disclosure = (
            mask == 8192
            and animation.get("nodeName") == "SLOT id='details-content'"
            and property_name in ["height", "content-visibility"]
            and data.get("unsupportedProperties") == [property_name]
        )
        record = {"event": event, "animation": animation}
        if native_disclosure:
            intentional.append(record)
        else:
            failures.append(record)
    return intentional, failures


trace_file = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else ROOT / "docs/refactoring/after/traces/interaction-summary.json"
)
recorded_hashes = json.loads(
    trace_file.with_name("source-hashes.json").read_text(encoding="utf-8")
)
assert (
    recorded_hashes == source_hashes()
), "Trace is stale: runtime sources changed; run performance-trace.py again."
cases = json.loads(trace_file.read_text(encoding="utf-8"))
assert len(cases) == 16
classification = []
for case in cases:
    shifts = [s for s in case["loadShifts"] if not s["input"]]
    assert sum(s["value"] for s in shifts) < 0.1, (case["id"], shifts)
    assert not [s for s in case["interactionShifts"] if not s["input"]], case["id"]
    application_reflows = [
        e
        for e in case["forcedLayouts"]
        if any(
            frame.get("url", "").startswith(BASE + "/")
            for frame in e["args"]["beginData"]["stackTrace"]
        )
    ]
    assert not application_reflows, (case["id"], application_reflows)
    intentional, failures = classify_animations(case["animationEvents"])
    classification.append(
        {
            "id": case["id"],
            "intentionalNativeDisclosure": intentional,
            "unexpected": failures,
        }
    )
    assert not failures, (case["id"], failures[:1])
trace_file.with_name("compositor-classification.json").write_text(
    json.dumps(classification, indent=2), encoding="utf-8"
)
for path in [
    "dist/index.html",
    "dist/en/index.html",
    "dist/privacy.html",
    "dist/en/privacy.html",
]:
    html = Path(path).read_text(encoding="utf-8")
    assert 'content="noindex, follow"' in html, path
    assert 'class="section-progress"' not in html, path
    assert 'class="nav-label--compact"' in html, path
assert "gsap" not in json.loads(Path("package.json").read_text(encoding="utf-8")).get(
    "dependencies", {}
)
assert all(p.stat().st_size < 16000 for p in Path("dist/assets").glob("*.js"))
print(
    "PASS: 16 normal/delayed production traces, CLS < 0.1, zero application reflows, zero unexpected compositor failures (native FAQ height/content-visibility retained and reported), noindex and JS size budget."
)
