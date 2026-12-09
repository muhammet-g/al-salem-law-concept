"""Run against npm run preview. Uses the existing local Playwright/Edge installation."""

from browser_support import ROOT, BASE, EDGE, OUT, SHOTS
from pathlib import Path
import json
from playwright.sync_api import sync_playwright

OUT.mkdir(parents=True, exist_ok=True)
report = {
    "layouts": [],
    "interactions": [],
    "console_errors": [],
    "failed_requests": [],
}

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=EDGE, headless=True)
    for lang, route in [("ar", "/"), ("en", "/en/")]:
        copy = json.loads(
            (ROOT / f"src/content/{lang}.json").read_text(encoding="utf-8")
        )
        context = browser.new_context(
            viewport={"width": 390, "height": 844}, reduced_motion="reduce"
        )
        context.add_init_script(
            """window.__storageWrites=[];const original=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){window.__storageWrites.push([k,v]);return original.call(this,k,v)}"""
        )
        page = context.new_page()
        requests = []
        context.on(
            "request", lambda request: requests.append((request.method, request.url))
        )
        page.on("pageerror", lambda error: report["console_errors"].append(str(error)))
        page.on(
            "requestfailed",
            lambda request: report["failed_requests"].append(request.url),
        )
        page.goto(BASE + route)
        page.evaluate("async()=>await document.fonts.ready")
        assert page.locator("#consultation-form").get_attribute("action") is None
        assert page.locator("#consultation-form [name]").count() == 0
        assert page.locator('button[type="submit"]').count() == 0
        assert page.locator("#demo-consent").is_checked() is False
        assert page.locator("#form-errors").is_hidden()

        assert page.locator("[data-menu-toggle]").count() == 0
        assert page.locator(".section-progress").count() == 0
        assert page.locator("#primary-navigation a").count() == 4
        assert page.locator("#primary-navigation a svg").count() == 4
        assert page.locator("#primary-navigation").is_visible()
        first = page.locator(".faq-item summary").first
        first.focus()
        page.keyboard.press("Enter")
        assert page.locator(".faq-item").first.get_attribute("open") is not None
        page.keyboard.press("Enter")
        assert page.locator(".faq-item").first.get_attribute("open") is None

        start = len(requests)
        page.locator("[data-complete]").click()
        assert page.locator("[data-error-list] li").count() == 4
        assert page.locator("#form-errors").evaluate("(e)=>e===document.activeElement")
        page.locator("#contact").screenshot(path=str(SHOTS / f"form-errors-{lang}.png"))
        assert len(requests) == start

        page.locator("#demo-name").fill("SAMPLE_LOCAL_ONLY")
        page.locator("#demo-phone").fill("٠٠٠٠٠٠٠٠٠٠")
        page.locator("#demo-consent").check()
        for key in [
            "corporate",
            "contracts",
            "disputes",
            "employment",
            "real-estate",
            "advice",
        ]:
            page.locator(f'[data-service="{key}"]').click()
            assert page.locator("#demo-service").input_value() == key
            assert page.locator("#demo-name").input_value() == "SAMPLE_LOCAL_ONLY"
            assert page.locator("#demo-consent").is_checked()
            assert (
                copy[f"service.{key}.title"]
                in page.locator("#service-selection").inner_text()
            )
        page.locator(".hero .button--primary").click()
        assert page.locator("#demo-service").input_value() == "advice"

        page.locator("[data-language-link]").first.click()
        assert page.locator("#language-confirmation").is_visible()
        page.locator('#language-confirmation [value="cancel"]').click()
        assert page.locator("#language-confirmation").is_hidden()
        assert page.locator("#demo-name").input_value() == "SAMPLE_LOCAL_ONLY"
        assert page.locator("[data-language-link]").first.evaluate(
            "(e)=>e===document.activeElement"
        )
        assert page.evaluate("window.__storageWrites.length") == 0
        with page.expect_popup() as event:
            page.locator(".privacy-link").click()
        policy = event.value
        policy.wait_for_load_state()
        assert policy.locator("html").get_attribute("lang") == lang
        assert policy.locator(".privacy-copy section").count() == 9
        policy.close()
        assert page.locator("#demo-name").input_value() == "SAMPLE_LOCAL_ONLY"

        page.locator("#demo-phone").fill("invalid")
        page.locator("[data-complete]").click()
        assert page.locator("#demo-phone").get_attribute("aria-invalid") == "true"
        page.locator("#demo-phone").fill("+۰۰۰ (۰۰۰) ۰۰۰۰")
        page.locator("#demo-email").fill("name@")
        page.locator("[data-complete]").click()
        assert page.locator("#demo-email").get_attribute("aria-invalid") == "true"
        page.locator("#demo-email").fill("")
        start = len(requests)
        page.locator("[data-complete]").click()
        assert page.locator("[data-form-success]").is_visible()
        assert (
            copy["form.success.body"]
            in page.locator("[data-form-success]").inner_text()
        )
        for key in ["name", "phone", "email", "service", "summary"]:
            assert page.locator("#demo-" + key).input_value() == ""
        assert not page.locator("#demo-consent").is_checked()
        assert len(requests) == start
        page.locator("#contact").screenshot(
            path=str(SHOTS / f"form-success-{lang}.png")
        )
        page.locator("[data-restart]").click()
        assert page.locator("#demo-name").evaluate("(e)=>e===document.activeElement")

        # A genuine local failure must retain the sample entries and never claim success.
        page.locator("#demo-name").fill("SAMPLE_LOCAL_ONLY")
        page.locator("#demo-phone").fill("0000000000")
        page.locator("#demo-service").select_option("contracts")
        page.locator("#demo-consent").check()
        page.evaluate(
            "() => { document.querySelector('#consultation-form').reset=()=>{throw new Error('synthetic local failure')}; }"
        )
        page.locator("[data-complete]").click()
        assert page.locator("[data-form-failure]").is_visible()
        assert page.locator("#demo-name").input_value() == "SAMPLE_LOCAL_ONLY"
        page.evaluate("delete document.querySelector('#consultation-form').reset")
        page.locator("[data-retry]").click()
        assert page.locator("[data-form-success]").is_visible()
        page.locator("[data-restart]").click()
        page.locator("#demo-name").fill("SAMPLE_LOCAL_ONLY")
        assert page.evaluate("window.__storageWrites.length") == 0
        assert page.evaluate("sessionStorage.length") == 0
        page.locator('#primary-navigation a[href="#faq"]').click()
        page.locator("[data-language-link]").first.click()
        page.locator("[data-confirm-language]").click()
        page.wait_for_load_state()
        assert page.locator("html").get_attribute("lang") != lang
        assert page.url.endswith("#faq")
        assert (
            page.locator("#demo-name").input_value() == ""
            and page.locator("#demo-service").input_value() == ""
        )
        assert not page.locator("#demo-consent").is_checked()
        assert page.evaluate('localStorage.getItem("preferred-language")') == (
            "en" if lang == "ar" else "ar"
        )
        assert page.evaluate("localStorage.length") == 1
        assert all(method == "GET" for method, url in requests)
        assert all(
            "SAMPLE_LOCAL_ONLY" not in url and "name%40" not in url
            for method, url in requests
        )
        assert all(url.startswith(BASE) for method, url in requests)
        assert context.cookies() == []
        context.close()
        report["interactions"].append(
            {
                "language": lang,
                "menu_faq_services_form_errors_success_failure_retry_privacy_language": "passed",
                "network_contains_no_form_entries": True,
            }
        )

    context = browser.new_context(reduced_motion="reduce")
    page = context.new_page()
    documents = {}
    for route in ["/", "/en/", "/privacy.html", "/en/privacy.html"]:
        for width in [320, 390, 768, 1024, 1440, 1920]:
            page.set_viewport_size({"width": width, "height": 1000})
            page.goto(BASE + route)
            page.evaluate("async()=>await document.fonts.ready")
            size = page.evaluate(
                "({width:innerWidth,scrollWidth:document.documentElement.scrollWidth})"
            )
            assert size["scrollWidth"] <= width, size
            assert page.locator("h1").count() == 1
            assert "noindex" in page.locator('meta[name="robots"]').get_attribute(
                "content"
            )
            assert page.locator("html").get_attribute("lang") == (
                "en" if route.startswith("/en/") else "ar"
            )
            assert page.locator("img").evaluate_all(
                "(els)=>els.every(e=>e.complete&&e.naturalWidth>0)"
            )
            report["layouts"].append({"route": route, "width": width, "passed": True})
        documents[route] = page.evaluate(
            '({ids:[...document.querySelectorAll("[id]")].map(e=>e.id),links:[...document.querySelectorAll("a[href]")].filter(e=>new URL(e.href).origin===location.origin).map(e=>({path:new URL(e.href).pathname,hash:new URL(e.href).hash.slice(1)}))})'
        )
        assert len(documents[route]["ids"]) == len(set(documents[route]["ids"]))
        if route in ["/", "/en/"]:
            page.set_viewport_size({"width": 390, "height": 844})
            page.goto(BASE + route)
            for id in ["services", "about", "contact"]:
                page.locator("#" + id).screenshot(
                    path=str(
                        SHOTS
                        / f'{id}-{"en" if route.startswith("/en/") else "ar"}-390.png'
                    )
                )
    for data in documents.values():
        for link in data["links"]:
            assert link["path"] in documents, link
            assert (
                not link["hash"] or link["hash"] in documents[link["path"]]["ids"]
            ), link
    context.close()

    context = browser.new_context(
        java_script_enabled=False, viewport={"width": 390, "height": 844}
    )
    page = context.new_page()
    for route in documents:
        page.goto(BASE + route)
        assert (
            page.locator("h1").is_visible()
            and page.locator("#primary-navigation").is_visible()
        )
        if route in ["/", "/en/"]:
            assert (
                page.locator("[data-form-fields]").get_attribute("disabled") is not None
            )
            assert page.locator("#demo-name").is_disabled()
            assert page.locator("[data-complete]").is_disabled()
            assert page.locator(".service-item").count() == 6
            assert page.locator("[data-count-value]").all_text_contents() == [
                "12",
                "6",
                "2",
            ]
            assert page.locator(".section-progress").count() == 0
    context.close()
    browser.close()

assert not report["console_errors"], report["console_errors"]
assert not report["failed_requests"], report["failed_requests"]
report["local_links_valid"] = True
report["no_js_content_and_form_safety"] = "passed"
report["scope"] = (
    "Development checks; not a full WCAG, screen-reader, cross-browser or field performance audit."
)
(OUT / "browser-checks.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(
    "PASS:",
    len(report["layouts"]),
    "route/viewport checks; bilingual interactions, privacy, no-JS and internal links.",
)
