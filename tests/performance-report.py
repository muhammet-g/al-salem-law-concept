"""Compare all measured production runs; never overwrite historical reports."""

import json
import statistics
import sys
from pathlib import Path
from browser_support import ROOT

before_file = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else ROOT / "docs/refactoring/baseline/lighthouse/summary.json"
)
after_file = (
    Path(sys.argv[2])
    if len(sys.argv) > 2
    else ROOT / "docs/refactoring/after/lighthouse/summary.json"
)
before = json.loads(before_file.read_text(encoding="utf-8"))
after = json.loads(after_file.read_text(encoding="utf-8"))
assert len(before) == len(after) == 24, "Complete all 24 runs in each stage."


def summarize(runs):
    summary = {}
    for metric in ["fcp", "lcp", "tbt", "cls", "speedIndex"]:
        values = [run[metric] for run in runs]
        summary[metric] = {
            "median": statistics.median(values),
            "min": min(values),
            "max": max(values),
        }
    summary["scores"] = {}
    for category in ["performance", "accessibility", "best-practices", "seo"]:
        values = [run["scores"][category] for run in runs]
        summary["scores"][category] = {
            "median": statistics.median(values),
            "min": min(values),
            "max": max(values),
        }
    return summary


rows = []
for page in ["ar-home", "en-home", "ar-privacy", "en-privacy"]:
    for device in ["mobile", "desktop"]:
        old = [run for run in before if run["name"] == page and run["device"] == device]
        new = [run for run in after if run["name"] == page and run["device"] == device]
        assert len(old) == len(new) == 3
        for original, current in zip(old, new):
            assert (
                original["settings"] == current["settings"]
            ), "Different Lighthouse settings"
            assert (
                original["version"] == current["version"]
            ), "Different Lighthouse versions"
            assert (
                original["environment"]["hostUserAgent"]
                == current["environment"]["hostUserAgent"]
            ), "Different browser versions"
        rows.append(
            {
                "page": page,
                "device": device,
                "before": summarize(old),
                "after": summarize(new),
            }
        )

output = after_file.parent.parent
(output / "comparison.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
lines = [
    "# Production Lighthouse comparison",
    "",
    "Three runs per page/device; median and full range, under identical Lighthouse settings and browser version.",
    "",
    "| Page | Device | Performance before / after (range) | LCP before / after ms | TBT before / after ms | Max CLS before / after |",
    "|---|---|---|---|---|---|",
]
for row in rows:
    old, new = row["before"], row["after"]

    def score(stage):
        values = stage["scores"]["performance"]
        return f"{values['median']} ({values['min']}-{values['max']})"

    lines.append(
        f"| {row['page']} | {row['device']} | {score(old)} / {score(new)} | {old['lcp']['median']:.0f} / {new['lcp']['median']:.0f} | {old['tbt']['median']:.0f} / {new['tbt']['median']:.0f} | {old['cls']['max']:.6f} / {new['cls']['max']:.6f} |"
    )
(output / "performance-comparison.md").write_text(
    "\n".join(lines) + "\n", encoding="utf-8"
)
print(f"Compared all 48 runs: {output / 'comparison.json'}")
