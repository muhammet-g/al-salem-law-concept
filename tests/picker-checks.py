from browser_support import ROOT, BASE, EDGE, OUT, SHOTS
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=EDGE, headless=True)
    for lang, path in [("ar", "/"), ("en", "/en/")]:
        for width in [320, 1440]:
            p = b.new_page(
                viewport={"width": width, "height": 900}, reduced_motion="reduce"
            )
            p.goto(BASE + path)
            p.evaluate("async()=>await document.fonts.ready")
            assert p.locator(".section-kicker").evaluate_all(
                "(els)=>els.every(e=>parseFloat(getComputedStyle(e).fontSize)>=16)"
            )
            assert p.locator(".faq-item h3").first.evaluate(
                "(e)=>parseFloat(getComputedStyle(e).fontSize)>=18"
            )
            assert p.locator(".footer-bottom a svg").count() == 3
            select = p.locator("#demo-service")
            select.scroll_into_view_if_needed()
            select.click()
            assert select.evaluate("e=>e.matches(':open')")
            p.screenshot(path=f"{SHOTS}/service-picker-{lang}-{width}.png")
            options = p.locator("#demo-service option")
            assert options.count() == 7
            for box in options.evaluate_all(
                "(els)=>els.map(e=>({x:e.getBoundingClientRect().x,right:e.getBoundingClientRect().right}))"
            ):
                assert box["x"] >= 0 and box["right"] <= width, box
            p.keyboard.press("Escape")
            assert not select.evaluate("e=>e.matches(':open')")
            select.focus()
            p.keyboard.press("ArrowDown")
            p.keyboard.press("End")
            p.keyboard.press("Enter")
            assert select.input_value() == "advice"
            select.click()
            p.get_by_role(
                "option",
                name=(
                    "صياغة العقود ومراجعتها"
                    if lang == "ar"
                    else "Contract drafting & review"
                ),
                exact=True,
            ).click()
            assert select.input_value() == "contracts"
            p.evaluate(
                "window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})"
            )
            p.wait_for_timeout(150)
            p.screenshot(path=f"{SHOTS}/footer-refined-{lang}-{width}.png")
            p.close()
    b.close()
print(
    "PASS: picker keyboard, mouse, dismissal and popup bounds in both languages at 320 and 1440px."
)
