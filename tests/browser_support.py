"""Local browser settings and isolated output paths shared by browser checks."""

import os
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = os.environ.get("BASE_URL", "http://127.0.0.1:4173")
EDGE = os.environ.get(
    "EDGE_PATH", "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
)
ARTIFACTS = Path(
    os.environ.get("BROWSER_ARTIFACT_DIR", ROOT / "docs/refactoring/after")
)
OUT = ARTIFACTS / "checks"
SHOTS = ARTIFACTS / "screenshots"
OUT.mkdir(parents=True, exist_ok=True)
SHOTS.mkdir(parents=True, exist_ok=True)


def source_hashes():
    """Identify runtime inputs so a stale trace cannot pass as a live check."""
    files = [
        ROOT / name
        for name in [
            "index.html",
            "en/index.html",
            "privacy.html",
            "en/privacy.html",
            "vite.config.js",
            "package.json",
            "package-lock.json",
        ]
    ]
    for folder in ["src", "build", "public"]:
        files.extend(
            path
            for path in (ROOT / folder).rglob("*")
            if path.is_file() and "__pycache__" not in path.parts
        )
    return {
        str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(files)
    }
