"""Run the project's browser and maintenance checks with isolated logs.

Start Vite dev on 5173 and a fresh production preview on 4173 first.
Lighthouse and CDP traces run separately to avoid measurement interference.
"""

import json
import subprocess
import sys
import time
from browser_support import ROOT, ARTIFACTS, source_hashes

logs = ARTIFACTS / "logs"
logs.mkdir(parents=True, exist_ok=True)
results = []
for filename in [
    "browser-checks.py",
    "design-interactions.py",
    "picker-checks.py",
    "disclosure-navigation.py",
    "reveal-motion.py",
    "critical-css.py",
    "refactoring-checks.py",
    "refactoring-dom.py",
    "maintenance-checks.py",
]:
    started = time.perf_counter()
    result = subprocess.run(
        [sys.executable, str(ROOT / "tests" / filename)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    (logs / f"{filename}.txt").write_text(
        result.stdout + result.stderr, encoding="utf-8"
    )
    results.append(
        {
            "test": filename,
            "status": "passed" if result.returncode == 0 else "failed",
            "seconds": round(time.perf_counter() - started, 2),
        }
    )
    (ARTIFACTS / "test-results.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8"
    )
    print(f"{results[-1]['status']}: {filename}", flush=True)
    if result.returncode:
        print(result.stdout + result.stderr)
        sys.exit(result.returncode)
(ARTIFACTS / "tested-source-hashes.json").write_text(
    json.dumps(source_hashes(), indent=2), encoding="utf-8"
)
