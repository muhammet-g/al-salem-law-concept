"""Check smooth disclosure/picker transitions and the responsive four-item bottom nav."""

from browser_support import ROOT, BASE, EDGE, OUT, SHOTS
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

report = []
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=EDGE, headless=True)
    for lang, route in [("ar", "/"), ("en", "/en/")]:
        for width in [320, 390, 768, 1440]:
            context = b.new_context(viewport={"width": width, "height": 900})
            p = context.new_page()
            errors = []
            p.on("pageerror", lambda e: errors.append(str(e)))
            p.goto(BASE + route)
            p.evaluate("document.fonts.ready")
            assert p.locator(".section-progress,[data-menu-toggle]").count() == 0
            nav = p.locator("#primary-navigation")
            assert nav.locator("a").count() == 4
            assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
            if width <= 768:
                assert nav.evaluate("e=>getComputedStyle(e).position==='fixed'")
                assert nav.bounding_box()["y"] > 750
                assert nav.locator("svg").first.is_visible()
                nav.locator('a[href="#faq"]').click()
                p.wait_for_function(
                    "document.documentElement.dataset.currentSection==='faq'"
                )
            else:
                assert nav.evaluate("e=>getComputedStyle(e).position!=='fixed'")
                assert nav.locator("svg").first.is_hidden()
            item = p.locator(".faq-item").first
            item.locator("summary").scroll_into_view_if_needed()
            p.wait_for_timeout(150)
            closed = item.bounding_box()["height"]
            item.locator("summary").click()
            p.wait_for_timeout(75)
            mid = item.bounding_box()["height"]
            p.wait_for_timeout(350)
            opened = item.bounding_box()["height"]
            assert closed + 1 < mid < opened - 1, (lang, width, closed, mid, opened)
            item.locator("summary").click()
            p.wait_for_timeout(75)
            closing = item.bounding_box()["height"]
            p.wait_for_timeout(350)
            assert closed + 1 < closing < opened - 1, (
                lang,
                width,
                closed,
                closing,
                opened,
            )
            assert abs(item.bounding_box()["height"] - closed) < 1
            # Fast toggling must finish in the requested state.
            item.locator("summary").click()
            p.wait_for_timeout(40)
            item.locator("summary").click()
            p.wait_for_timeout(350)
            assert not item.evaluate("e=>e.open")
            select = p.locator("#demo-service")
            select.scroll_into_view_if_needed()
            select.click()
            p.wait_for_timeout(45)
            opacity = float(
                select.evaluate("e=>getComputedStyle(e,'::picker(select)').opacity")
            )
            assert 0 < opacity < 1, (width, opacity)
            p.wait_for_timeout(250)
            assert (
                float(
                    select.evaluate("e=>getComputedStyle(e,'::picker(select)').opacity")
                )
                == 1
            )
            p.keyboard.press("Escape")
            p.wait_for_timeout(45)
            opacity = float(
                select.evaluate("e=>getComputedStyle(e,'::picker(select)').opacity")
            )
            assert 0 < opacity < 1, (width, opacity)
            p.wait_for_timeout(250)
            p.evaluate(
                "window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})"
            )
            p.wait_for_timeout(50)
            if width <= 768:
                foot = p.locator(".footer-bottom").bounding_box()
                assert foot["y"] + foot["height"] <= nav.bounding_box()["y"]
            p.screenshot(path=f"{SHOTS}/bottom-nav-{lang}-{width}.png")
            assert not errors, errors
            report.append(
                {
                    "language": lang,
                    "width": width,
                    "faq_heights": {
                        "closed": closed,
                        "during_open": mid,
                        "open": opened,
                        "during_close": closing,
                    },
                    "picker_entry_exit": "passed",
                    "footer_clearance": "passed",
                }
            )
            context.close()
        context = b.new_context(
            viewport={"width": 390, "height": 900}, reduced_motion="reduce"
        )
        p = context.new_page()
        p.goto(BASE + route)
        item = p.locator(".faq-item").first
        item.locator("summary").click()
        assert item.evaluate(
            "e=>getComputedStyle(e,'::details-content').transitionDuration==='0s'"
        )
        context.close()
    b.close()
(OUT / "disclosure-navigation.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)
print(
    "PASS: gradual FAQ open/close, rapid toggles, picker entry/exit, four-icon bottom nav, footer clearance and reduced motion in both languages."
)
