"""Regression checks for counters, section navigation, contrast and language position."""

from browser_support import ROOT, BASE, EDGE, OUT, SHOTS
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

IDS = ["home", "trust", "services", "about", "process", "faq", "contact"]
report = {"languages": [], "console_errors": [], "contrast": []}
CONTRAST = r"""() => {
  const rgb = value => value.match(/[\d.]+/g).map(Number);
  const luminance = color => color.slice(0,3).map(v => v/255).map(v => v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((sum,v,i)=>sum+v*[.2126,.7152,.0722][i],0);
  const failures=[];
  for (const element of document.querySelectorAll('body *')) {
    if (!element.getClientRects().length || ![...element.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())) continue;
    const style=getComputedStyle(element);
    if (style.visibility==='hidden') continue;
    let background=[255,255,255], node=element;
    while (node) {
      const candidate=rgb(getComputedStyle(node).backgroundColor);
      if (candidate.length===3||candidate[3]===1) { background=candidate;break; }
      node=node.parentElement;
    }
    const a=luminance(rgb(style.color)),b=luminance(background);
    const ratio=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);
    const large=parseFloat(style.fontSize)>=24||(parseFloat(style.fontSize)>=18.66&&parseInt(style.fontWeight)>=700);
    if (ratio+.01<(large?3:4.5)) failures.push({text:element.textContent.slice(0,50),ratio});
  }
  return failures;
}"""
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=EDGE, headless=True)
    for lang, route in [("ar", "/"), ("en", "/en/")]:
        context = browser.new_context(viewport={"width": 1440, "height": 1000})
        page = context.new_page()
        page.on("pageerror", lambda error: report["console_errors"].append(str(error)))
        page.goto(BASE + route)
        page.evaluate("async()=>await document.fonts.ready")
        page.wait_for_function("document.querySelector('[data-navigation-ready]')")
        page.evaluate("""() => {
          window.counterFrames=[];
          new MutationObserver(() => window.counterFrames.push(document.querySelector('[data-count-value]').textContent))
            .observe(document.querySelector('[data-count-value]'), {childList:true});
        }""")
        page.evaluate(
            "document.querySelector('#trust').scrollIntoView({behavior:'instant'})"
        )
        page.wait_for_function(
            "[...document.querySelectorAll('[data-count]')].every(e=>e.dataset.counted==='true')"
        )
        page.wait_for_function(
            "document.querySelectorAll('[data-count-complete]').length===3"
        )
        final = page.locator("[data-count-value]").all_text_contents()
        assert final == (["١٢", "٦", "٢"] if lang == "ar" else ["12", "6", "2"]), final
        frames = page.evaluate("window.counterFrames")
        assert len(set(frames)) > 1, frames
        for id in IDS:
            page.evaluate(
                "id=>document.getElementById(id).scrollIntoView({behavior:'instant'})",
                id,
            )
            page.wait_for_function(
                "id=>document.documentElement.dataset.currentSection===id", arg=id
            )
            assert (
                page.locator("[data-language-link]")
                .first.get_attribute("href")
                .endswith("#" + id)
            )
        assert page.locator("[data-count-value]").all_text_contents() == final
        assert page.evaluate("window.counterFrames") == frames
        page.evaluate(
            "document.querySelector('#services').scrollIntoView({behavior:'instant'})"
        )
        page.wait_for_timeout(150)
        page.screenshot(path=str(SHOTS / f"services-revised-{lang}-1440.png"))
        # Real keyboard activation of a progress link.
        page.locator('#primary-navigation a[href="#about"]').focus()
        page.keyboard.press("Enter")
        page.wait_for_function(
            "document.documentElement.dataset.currentSection==='about'"
        )
        page.locator("[data-language-link]").first.click()
        page.wait_for_url("**/#about")
        page.wait_for_function(
            "document.documentElement.dataset.currentSection==='about'"
        )
        assert page.locator("html").get_attribute("lang") != lang
        assert abs(page.locator("#about").bounding_box()["y"]) < 230
        # The footer remains fully scrollable above the fixed navigation.
        page.evaluate(
            "window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})"
        )
        assert page.locator(".section-progress").count() == 0
        assert (
            page.locator(".footer-bottom").bounding_box()["y"]
            + page.locator(".footer-bottom").bounding_box()["height"]
            <= 1000
        )
        context.close()
        context = browser.new_context(
            viewport={"width": 320, "height": 844}, reduced_motion="reduce"
        )
        page = context.new_page()
        page.goto(BASE + route)
        assert page.locator("[data-count-value]").all_text_contents() == [
            "12",
            "6",
            "2",
        ]
        assert page.locator("[data-counted]").count() == 0
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        page.locator('#primary-navigation a[href="#services"]').click()
        page.wait_for_function(
            "document.documentElement.dataset.currentSection==='services'"
        )
        page.screenshot(path=str(SHOTS / f"services-revised-{lang}-320.png"))
        page.evaluate(
            "window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})"
        )
        assert page.locator(".section-progress").count() == 0
        assert (
            page.locator(".footer-bottom").bounding_box()["y"]
            + page.locator(".footer-bottom").bounding_box()["height"]
            <= page.locator("#primary-navigation").bounding_box()["y"]
        )
        context.close()
        report["languages"].append(
            {
                "language": lang,
                "counters_once_reduced_motion_sections_keyboard_language_footer": "passed",
            }
        )
    context = browser.new_context(
        viewport={"width": 1440, "height": 1000}, reduced_motion="reduce"
    )
    page = context.new_page()
    for route in ["/", "/en/", "/privacy.html", "/en/privacy.html"]:
        page.goto(BASE + route)
        failures = page.evaluate(CONTRAST)
        assert not failures, (route, failures)
        for selector in [".button--header", ".language-link"] + (
            [".hero .button--secondary"] if route in ["/", "/en/"] else []
        ):
            page.locator(selector).first.hover()
            assert not page.evaluate(CONTRAST), (route, selector)
        report["contrast"].append({"route": route, "visible_text_and_hover": "passed"})
    context.close()
    browser.close()
assert not report["console_errors"], report
(OUT / "design-interactions.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)
print(
    "PASS: bilingual counters, section tracking, keyboard, language position, reduced motion and footer clearance."
)
