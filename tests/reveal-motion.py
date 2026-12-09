"""Check staggered reveals from the top, after reload, and with reduced motion."""

from browser_support import ROOT, BASE, EDGE, OUT, SHOTS
import os
from playwright.sync_api import sync_playwright

TRACE = """() => {
  window.revealTrace = [];
  const original = Element.prototype.animate;
  Element.prototype.animate = function (frames, options) {
    const animation = original.call(this, frames, options);
    if (this.matches('.service-item')) {
      revealTrace.push({delay: options.delay, initial: getComputedStyle(this).translate});
    }
    return animation;
  };
}"""

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=EDGE, headless=True)
    for route in ["/", "/en/"]:
        for width in [390, 1440]:
            context = browser.new_context(viewport={"width": width, "height": 1000})
            context.add_init_script("(" + TRACE + ")()")
            page = context.new_page()
            page.goto(BASE + route)
            page.wait_for_function(
                'document.documentElement.hasAttribute("data-navigation-ready")'
            )
            for _ in range(12):
                page.mouse.wheel(0, 200)
                page.wait_for_timeout(60)
                if page.evaluate("revealTrace.length >= 3"):
                    break
            for action in ["scroll", "reload"]:
                if action == "reload":
                    page.reload()
                page.wait_for_function("revealTrace.length >= 3")
                delayed = page.evaluate("revealTrace.filter(entry => entry.delay > 0)")
                assert delayed and all(
                    entry["initial"] == "0px 18px" for entry in delayed
                ), (route, width, action, delayed)
                page.wait_for_function(
                    "[...document.querySelectorAll('.service-item')].every(e => e.getAnimations().length === 0)"
                )
                assert page.locator(".service-item").evaluate_all(
                    "els => els.every(e => getComputedStyle(e).translate === 'none')"
                )
            context.close()
        context = browser.new_context(reduced_motion="reduce")
        context.add_init_script("(" + TRACE + ")()")
        page = context.new_page()
        page.goto(BASE + route + "#services")
        page.wait_for_function(
            'document.documentElement.hasAttribute("data-navigation-ready")'
        )
        assert page.evaluate("revealTrace.length") == 0
        assert page.locator(".service-item").first.is_visible()
        context.close()
    browser.close()
print(
    "PASS: delayed cards hold their starting position on scroll/reload; final styles and reduced motion remain intact."
)
