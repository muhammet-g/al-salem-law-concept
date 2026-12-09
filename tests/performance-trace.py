"""CDP traces and layout-shift attribution on the same production preview before/after."""

import asyncio, gzip, json, sys, os
from browser_support import ROOT, BASE, EDGE, source_hashes
from pathlib import Path
from playwright.async_api import async_playwright

STAGE = sys.argv[1] if len(sys.argv) > 1 else "after"
OUT = Path(os.environ.get("TRACE_OUTPUT", ROOT / "docs/refactoring" / STAGE / "traces"))
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "source-hashes.json").write_text(
    json.dumps(source_hashes(), indent=2), encoding="utf-8"
)
OBSERVER = """window.__shifts=[];new PerformanceObserver(list=>{for(const e of list.getEntries())window.__shifts.push({time:e.startTime,value:e.value,input:e.hadRecentInput,sources:e.sources.map(s=>({node:s.node?.id||s.node?.className||s.node?.nodeName,before:s.previousRect.toJSON(),after:s.currentRect.toJSON()}))})}).observe({type:'layout-shift',buffered:true});"""


async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(
            executable_path=EDGE,
            headless=True,
        )
        reports = []
        for name, route in [
            ("ar-home", "/"),
            ("en-home", "/en/"),
            ("ar-privacy", "/privacy.html"),
            ("en-privacy", "/en/privacy.html"),
        ]:
            for device in ["mobile", "desktop"]:
                for stress in [False, True]:
                    # Stress proves stability when modules/fonts arrive after the first paint.
                    context = await browser.new_context(
                        viewport={
                            "width": 412 if device == "mobile" else 1350,
                            "height": 823 if device == "mobile" else 940,
                        },
                        device_scale_factor=1.75 if device == "mobile" else 1,
                    )
                    if stress:

                        async def delayed(route):
                            await asyncio.sleep(1.5)
                            await route.continue_()

                        await context.route("**/*.js", delayed)
                        await context.route("**/*.woff2", delayed)
                    page = await context.new_page()
                    await page.add_init_script(OBSERVER)
                    cdp = await context.new_cdp_session(page)
                    await cdp.send("Network.enable")
                    await cdp.send("Network.setCacheDisabled", {"cacheDisabled": True})
                    await cdp.send(
                        "Emulation.setCPUThrottlingRate",
                        {"rate": 4 if device == "mobile" else 1},
                    )
                    await cdp.send(
                        "Network.emulateNetworkConditions",
                        {
                            "offline": False,
                            "latency": 150 if device == "mobile" else 40,
                            "downloadThroughput": (
                                200000 if device == "mobile" else 1250000
                            ),
                            "uploadThroughput": 100000,
                        },
                    )
                    await cdp.send(
                        "Tracing.start",
                        {
                            "categories": "devtools.timeline,blink.user_timing,loading,v8.execute,disabled-by-default-devtools.timeline,disabled-by-default-devtools.timeline.stack,disabled-by-default-devtools.timeline.invalidationTracking",
                            "transferMode": "ReturnAsStream",
                        },
                    )
                    await page.goto(BASE + route)
                    await page.evaluate("document.fonts.ready")
                    await page.wait_for_timeout(1600)
                    loaded = await page.evaluate("window.__shifts.length")
                    if "home" in name:
                        for id in [
                            "trust",
                            "services",
                            "about",
                            "process",
                            "faq",
                            "contact",
                        ]:
                            await page.evaluate(
                                "id=>document.getElementById(id).scrollIntoView({behavior:'instant'})",
                                id,
                            )
                            await page.wait_for_timeout(450)
                        await page.locator(".service-item").first.hover()
                        await page.wait_for_timeout(350)
                        await page.locator(".service-item .service-link").first.hover()
                        await page.wait_for_timeout(250)
                        await page.locator(".faq-item summary").first.click()
                        await page.wait_for_timeout(700)
                        await page.locator(".hero-figure").hover()
                        await page.wait_for_timeout(1000)
                    await page.evaluate(
                        "window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})"
                    )
                    await page.locator(".footer-bottom a").first.hover()
                    await page.wait_for_timeout(350)
                    shifts = await page.evaluate("window.__shifts")
                    future = asyncio.get_running_loop().create_future()
                    cdp.on(
                        "Tracing.tracingComplete", lambda data: future.set_result(data)
                    )
                    await cdp.send("Tracing.end")
                    stream = (await future)["stream"]
                    chunks = []
                    while True:
                        response = await cdp.send("IO.read", {"handle": stream})
                        chunks.append(response["data"])
                        if response.get("eof"):
                            break
                    await cdp.send("IO.close", {"handle": stream})
                    trace = "".join(chunks)
                    id = f"{name}-{device}-" + ("delayed" if stress else "normal")
                    (OUT / f"{id}.interaction.trace.json.gz").write_bytes(
                        gzip.compress(trace.encode())
                    )
                    events = json.loads(trace)["traceEvents"]
                    layouts = [e for e in events if e.get("name") == "Layout"]
                    forced = [
                        e
                        for e in layouts
                        if e.get("args", {}).get("beginData", {}).get("stackTrace")
                    ]
                    animations = [
                        e
                        for e in events
                        if "Animation" in e.get("name", "") and e.get("args")
                    ]
                    report = {
                        "id": id,
                        "loadShifts": shifts[:loaded],
                        "interactionShifts": shifts[loaded:],
                        "layoutCount": len(layouts),
                        "layoutMs": sum(e.get("dur", 0) for e in layouts) / 1000,
                        "forcedLayouts": forced,
                        "animationEvents": animations,
                        "browser": browser.version,
                    }
                    reports.append(report)
                    (OUT / "interaction-summary.json").write_text(
                        json.dumps(reports, indent=2), encoding="utf-8"
                    )
                    print(
                        json.dumps(
                            {
                                "id": id,
                                "loadShiftSum": sum(
                                    s["value"]
                                    for s in shifts[:loaded]
                                    if not s["input"]
                                ),
                                "postLoadShiftSum": sum(
                                    s["value"]
                                    for s in shifts[loaded:]
                                    if not s["input"]
                                ),
                                "forcedLayoutCount": len(forced),
                                "forcedLayoutMs": sum(e.get("dur", 0) for e in forced)
                                / 1000,
                            }
                        ),
                        flush=True,
                    )
                    await context.close()
        await browser.close()


asyncio.run(main())
