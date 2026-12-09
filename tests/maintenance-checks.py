"""Exercise ten maintenance tasks in disposable copies; never modify the app.

Each task starts from the final sources, changes only its named files, builds
all four pages, and asserts the intended output. These are project-specific
editing exercises, not new product features.
"""

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from browser_support import ROOT, ARTIFACTS


def replace(workspace, filename, before, after):
    path = workspace / filename
    source = path.read_text(encoding="utf-8")
    assert before in source, (filename, before)
    path.write_text(source.replace(before, after, 1), encoding="utf-8")


def translate(workspace, key, text):
    for language in ["ar", "en"]:
        path = workspace / f"src/content/{language}.json"
        copy = json.loads(path.read_text(encoding="utf-8"))
        copy[key] = text
        path.write_text(json.dumps(copy, ensure_ascii=False), encoding="utf-8")


def apply_exercise(workspace, task):
    if task == "hero-title":
        translate(workspace, "hero.h1", "Maintenance headline.")
        return ["src/content/ar.json", "src/content/en.json"], "Maintenance headline."
    if task == "brand-color":
        replace(
            workspace,
            "src/styles/_tokens.scss",
            "--color-ink: #30483d;",
            "--color-ink: #31493e;",
        )
        return ["src/styles/_tokens.scss"], "#31493e"
    if task == "add-faq":
        translate(workspace, "faq.maintenance.question", "Maintenance question?")
        translate(workspace, "faq.maintenance.answer", "Maintenance answer.")
        replace(
            workspace,
            "build/home.js",
            "'privacy', 'effect']",
            "'privacy', 'effect', 'maintenance']",
        )
        return [
            "src/content/ar.json",
            "src/content/en.json",
            "build/home.js",
        ], "Maintenance question?"
    if task == "edit-service":
        translate(workspace, "service.corporate.title", "Maintenance service")
        return ["src/content/ar.json", "src/content/en.json"], "Maintenance service"
    if task == "edit-field":
        replace(workspace, "build/consultation.js", 'maxlength="100"', 'maxlength="99"')
        return ["build/consultation.js"], 'maxlength="99"'
    if task == "motion-duration":
        replace(
            workspace,
            "src/modules/motion.js",
            "COUNTER_DURATION = 1100",
            "COUNTER_DURATION = 1200",
        )
        return ["src/modules/motion.js"], "1200"
    if task == "add-section":
        translate(workspace, "maintenance.heading", "Maintenance section")
        replace(
            workspace,
            "build/home.js",
            '<section class="faq section-space" id="faq"',
            '<section id="maintenance"><h2>${t(\'maintenance.heading\')}</h2></section><section class="faq section-space" id="faq"',
        )
        for filename in ["src/modules/sections.js", "src/modules/language.js"]:
            replace(workspace, filename, "'faq',", "'maintenance', 'faq',")
        return [
            "src/content/ar.json",
            "src/content/en.json",
            "build/home.js",
            "src/modules/sections.js",
            "src/modules/language.js",
        ], "Maintenance section"
    if task == "mobile-service-card":
        replace(
            workspace,
            "src/styles/_sections.scss",
            ".service-item {\n    padding: 1.5rem;",
            ".service-item {\n    padding: 1.6rem;",
        )
        return ["src/styles/_sections.scss"], "1.6rem"
    if task == "disable-one-reveal":
        replace(
            workspace,
            "build/home.js",
            '<div class="featured-services" data-reveal="cards">',
            '<div class="featured-services">',
        )
        return ["build/home.js"], 'class="featured-services"'
    if task == "phone-validation":
        replace(workspace, "src/lib/validation.js", "count < 7", "count < 8")
        script = "import {validateField} from './src/lib/validation.js'; if(validateField('phone',{value:'1234567'},new Set())!=='error.phone.invalid')process.exit(1);if(validateField('phone',{value:'12345678'},new Set())!==null)process.exit(1);"
        subprocess.run(
            ["node", "--input-type=module", "--eval", script],
            cwd=workspace,
            check=True,
            capture_output=True,
        )
        return ["src/lib/validation.js"], None
    raise ValueError(task)


results = []
for task in [
    "hero-title",
    "brand-color",
    "add-faq",
    "edit-service",
    "edit-field",
    "motion-duration",
    "add-section",
    "mobile-service-card",
    "disable-one-reveal",
    "phone-validation",
]:
    # Inside the project so normal Node resolution finds the existing tools.
    with tempfile.TemporaryDirectory(prefix=".maintenance-", dir=ROOT) as folder:
        workspace = Path(folder)
        for name in ["src", "build", "public"]:
            shutil.copytree(
                ROOT / name,
                workspace / name,
                ignore=shutil.ignore_patterns("__pycache__"),
            )
        for name in [
            "index.html",
            "privacy.html",
            "en/index.html",
            "en/privacy.html",
            "vite.config.js",
            "package.json",
        ]:
            target = workspace / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        files, expected = apply_exercise(workspace, task)
        build = subprocess.run(
            [
                "node",
                str(ROOT / "node_modules/vite/bin/vite.js"),
                "build",
                str(workspace),
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert build.returncode == 0, (task, build.stdout, build.stderr)
        pages = [
            workspace / "dist" / name
            for name in [
                "index.html",
                "en/index.html",
                "privacy.html",
                "en/privacy.html",
            ]
        ]
        assert all(page.exists() for page in pages), task
        if expected:
            outputs = (
                pages[:2]
                if task
                in [
                    "hero-title",
                    "add-faq",
                    "edit-service",
                    "edit-field",
                    "add-section",
                    "disable-one-reveal",
                ]
                else list((workspace / "dist/assets").glob("*"))
            )
            assert any(
                expected in path.read_text(encoding="utf-8")
                for path in outputs
                if path.suffix in [".html", ".js", ".css"]
            ), task
        results.append(
            {
                "task": task,
                "files": files,
                "fileCount": len(files),
                "fourPageBuild": "passed",
                "outputAssertion": "passed",
            }
        )
        print(f"PASS: {task} ({len(files)} files)", flush=True)

(ARTIFACTS / "maintenance-exercises.json").write_text(
    json.dumps(results, indent=2), encoding="utf-8"
)
