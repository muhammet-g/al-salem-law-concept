"""Compare static DOM contracts and interactive CSS against the saved build."""

import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_support import ROOT, BASE, EDGE, ARTIFACTS

REFERENCE = ROOT / "docs/refactoring/baseline/dom"
NORMALIZE_DOM = r"""html => {
  const document = new DOMParser().parseFromString(html, 'text/html');
  function visit(node) {
    if (node.nodeType === 3) {
      const text = node.textContent.replace(/\s+/g, ' ').trim();
      return text || null;
    }
    if (node.nodeType !== 1) return null;
    const attributes = [...node.attributes].map(({name, value}) => {
      if (name === 'class') value = value.trim().replace(/\s+/g, ' ');
      if (name === 'src' || name === 'href') value = value.replace(/(\/assets\/(?:main|motion))-[\w-]+\.(js|css)/, '$1.$2');
      return [name, value];
    }).sort();
    if (node.matches('script[type="application/json"]')) {
      return [node.tagName, attributes, JSON.parse(node.textContent)];
    }
    return [node.tagName, attributes, [...node.childNodes].map(visit).filter(child => child !== null)];
  }
  return visit(document.documentElement);
}"""

SELECTORS = ".service-item, .service-icon, .service-link, .button, .link-arrow, .hero-image, .faq-item, .faq-symbol, .faq-answer, .field input, .field select, .field textarea, .field-error, .language-dialog, .footer-bottom a"


def snapshot(page):
    return page.locator(SELECTORS).evaluate_all("""elements => elements.map(element => {
        const style = getComputedStyle(element);
        return Object.fromEntries([...style].map(key => [key, style.getPropertyValue(key)]));
    })""")


def interaction_styles(browser, route, width, original):
    context = browser.new_context(
        viewport={"width": width, "height": 1000}, reduced_motion="reduce"
    )
    if original:
        context.route(
            "**/assets/*.css",
            lambda route: route.fulfill(
                body=(REFERENCE / "main.css").read_text(encoding="utf-8"),
                content_type="text/css",
            ),
        )
    page = context.new_page()
    page.goto(BASE + route)
    page.evaluate("document.fonts.ready")
    states = {"normal": snapshot(page)}
    page.locator(".service-link").first.focus()
    states["focus"] = snapshot(page)
    page.locator(".service-item").first.hover()
    states["hover"] = snapshot(page)
    page.locator(".faq-item summary").first.click()
    states["faq-open"] = snapshot(page)
    page.locator("[data-complete]").click()
    states["invalid"] = snapshot(page)
    page.locator("#demo-service").click()
    states["picker-open"] = page.locator("#demo-service").evaluate("""element => {
        const style = getComputedStyle(element, '::picker(select)');
        return Object.fromEntries([...style].map(key => [key, style.getPropertyValue(key)]));
    }""")
    page.keyboard.press("Escape")
    page.locator("#demo-name").fill("Demo Person")
    page.locator("[data-language-link]").first.click()
    states["dialog"] = snapshot(page)
    context.close()
    return states


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=EDGE, headless=True)
    page = browser.new_page()
    for filename, route in [
        ("index.html", "/"),
        ("en/index.html", "/en/"),
        ("privacy.html", "/privacy.html"),
        ("en/privacy.html", "/en/privacy.html"),
    ]:
        current = page.goto(BASE + route).text()
        original = (REFERENCE / filename).read_text(encoding="utf-8")
        assert page.evaluate(NORMALIZE_DOM, current) == page.evaluate(
            NORMALIZE_DOM, original
        ), filename
    page.close()
    for route in ["/", "/en/"]:
        for width in [320, 1440]:
            original = interaction_styles(browser, route, width, True)
            current = interaction_styles(browser, route, width, False)
            for state in original:
                if original[state] != current[state]:
                    differences = []
                    if isinstance(original[state], list):
                        for index, (old_style, new_style) in enumerate(
                            zip(original[state], current[state])
                        ):
                            for key in old_style:
                                if old_style[key] != new_style[key]:
                                    differences.append(
                                        (index, key, old_style[key], new_style[key])
                                    )
                    raise AssertionError((route, width, state, differences[:20]))
    browser.close()

(ARTIFACTS / "dom-state-comparison.json").write_text(
    json.dumps(
        {
            "staticPages": 4,
            "interactiveCases": 4,
            "states": [
                "normal",
                "focus",
                "hover",
                "faq-open",
                "invalid",
                "picker-open",
                "dialog",
            ],
            "result": "identical",
        },
        indent=2,
    ),
    encoding="utf-8",
)
print(
    "PASS: four static DOM/attribute contracts and seven interactive CSS states in both languages at 320/1440px."
)
