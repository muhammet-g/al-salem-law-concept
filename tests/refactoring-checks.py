"""Compare the approved DOM, computed styles and pixels against Phase A.

Run after npm run build with Vite Preview on 4173. Artifacts are isolated from
the original design/performance documents. Baseline files are never updated.
"""

import json
import re
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright
from browser_support import BASE, EDGE

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "docs/refactoring/baseline"
OUT = ROOT / "docs/refactoring/after"
OUT.mkdir(parents=True, exist_ok=True)


def normalized_text(value):
    return re.sub(r"\s+", " ", value).strip()


def compare_visuals():
    cases = json.loads((BASELINE / "visual-baseline.json").read_text(encoding="utf-8"))
    results = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            executable_path=EDGE,
            headless=True,
        )
        for case in cases:
            context = browser.new_context(
                viewport={"width": case["width"], "height": case["height"]},
                reduced_motion="reduce",
            )
            page = context.new_page()
            page.goto(BASE + case["route"])
            page.evaluate("document.fonts.ready")
            page.wait_for_function(
                'document.documentElement.hasAttribute("data-navigation-ready")'
            )
            assert normalized_text(
                page.locator("body").inner_text()
            ) == normalized_text(case["text"]), case["case"]
            for attribute in ["lang", "dir"]:
                assert page.locator("html").get_attribute(attribute) == case[attribute]
            assert page.title() == case["title"]
            assert (
                page.locator('meta[name="robots"]').get_attribute("content")
                == case["robots"]
            )
            for element in case["elements"]:
                actual = (
                    page.locator(element["selector"])
                    .nth(element["index"])
                    .evaluate(
                        """(element, keys) => {
                        const rect = element.getBoundingClientRect();
                        const style = getComputedStyle(element);
                        return {
                            rect: {x: rect.x + scrollX, y: rect.y + scrollY, width: rect.width, height: rect.height},
                            styles: Object.fromEntries(keys.map(key => [key, style[key]])),
                        };
                    }""",
                        list(element["styles"]),
                    )
                )
                assert actual["styles"] == element["styles"], (
                    case["case"],
                    case["width"],
                    element["selector"],
                    actual,
                    element,
                )
                for dimension, expected in element["rect"].items():
                    assert abs(actual["rect"][dimension] - expected) < 0.02, (
                        case["case"],
                        case["width"],
                        element["selector"],
                        dimension,
                        actual["rect"],
                        element["rect"],
                    )
            screenshot = BASELINE / "visual" / f"{case['case']}-{case['width']}.png"
            pixel_difference = None
            if screenshot.exists():
                destination = OUT / "visual" / screenshot.name
                destination.parent.mkdir(exist_ok=True)
                page.screenshot(path=str(destination), full_page=True)
                before = Image.open(screenshot).convert("RGB")
                after = Image.open(destination).convert("RGB")
                assert before.size == after.size, screenshot.name
                difference = ImageChops.difference(before, after)
                pixel_difference = difference.getbbox()
                if pixel_difference:
                    difference.save(destination.with_suffix(".diff.png"))
                assert pixel_difference is None, (screenshot.name, pixel_difference)
            results.append(
                {
                    "case": case["case"],
                    "width": case["width"],
                    "computedStyles": "identical",
                    "geometry": "identical",
                    "pixelDifference": pixel_difference,
                }
            )
            context.close()
        for name, route in [
            ("ar-home", "/"),
            ("en-home", "/en/"),
            ("ar-privacy", "/privacy.html"),
            ("en-privacy", "/en/privacy.html"),
        ]:
            context = browser.new_context(
                viewport={"width": 390, "height": 844},
                java_script_enabled=False,
                reduced_motion="reduce",
            )
            page = context.new_page()
            page.goto(BASE + route)
            page.wait_for_load_state("networkidle")
            destination = OUT / "visual" / f"{name}-no-js-390.png"
            page.screenshot(path=str(destination), full_page=True)
            before = Image.open(BASELINE / "visual" / destination.name).convert("RGB")
            after = Image.open(destination).convert("RGB")
            assert (
                before.size == after.size
                and ImageChops.difference(before, after).getbbox() is None
            ), destination.name
            context.close()
        browser.close()
    (OUT / "visual-comparison.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8"
    )
    print(
        f"PASS: {len(results)} DOM/text/computed-style/geometry cases; all available baseline screenshots pixel-identical."
    )


if __name__ == "__main__":
    compare_visuals()
