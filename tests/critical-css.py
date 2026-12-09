"""Live regression: initial styling must not wait for application JavaScript.
Run both Vite dev (5173) and production preview (4173) before this check.
"""

from browser_support import ROOT, BASE, EDGE, OUT, SHOTS
import asyncio, json, re
from pathlib import Path
from playwright.async_api import async_playwright

OBSERVERS = """window.__cssCheck={shifts:[],firstPaintStyle:null};
new PerformanceObserver(list=>{for(const entry of list.getEntries())if(!entry.hadRecentInput)window.__cssCheck.shifts.push(entry.value)}).observe({type:'layout-shift',buffered:true});
new PerformanceObserver(list=>{for(const entry of list.getEntries())if(entry.name==='first-contentful-paint'){const hero=document.querySelector('.hero-grid');window.__cssCheck.firstPaintStyle={font:getComputedStyle(document.body).fontFamily,heroDisplay:hero?getComputedStyle(hero).display:null}}}).observe({type:'paint',buffered:true});"""


async def main():
    results = []
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=EDGE, headless=True)
        entry = re.compile(r".*/(?:src/main\.js|assets/main-[^/]+\.js)(?:\?.*)?$")
        for port in [5173, 4173]:
            for route in ["/", "/en/", "/privacy.html", "/en/privacy.html"]:
                context = await browser.new_context(
                    viewport={"width": 1350, "height": 940}
                )

                async def delay(request):
                    await asyncio.sleep(1.5)
                    await request.continue_()

                await context.route(entry, delay)
                page = await context.new_page()
                await page.add_init_script(OBSERVERS)
                await page.goto(f"http://127.0.0.1:{port}{route}")
                await page.evaluate("async()=>await document.fonts.ready")
                await page.wait_for_timeout(200)
                data = await page.evaluate("window.__cssCheck")
                assert (
                    data["firstPaintStyle"]
                    and "IBM Plex" in data["firstPaintStyle"]["font"]
                ), (port, route, data)
                if route in ["/", "/en/"]:
                    assert data["firstPaintStyle"]["heroDisplay"] == "grid", (
                        port,
                        route,
                        data,
                    )
                cls = sum(data["shifts"])
                assert cls < 0.1, (port, route, cls)
                results.append(
                    {
                        "port": port,
                        "route": route,
                        "application_js_delay_ms": 1500,
                        "styled_at_first_paint": True,
                        "layout_shift_sum": cls,
                    }
                )
                print(
                    f"PASS {port} {route}: styled first paint; shift sum {cls:.6f}",
                    flush=True,
                )
                await context.close()
        await browser.close()
    target = OUT / "critical-css.json"
    target.write_text(json.dumps(results, indent=2), encoding="utf-8")


asyncio.run(main())
