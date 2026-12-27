"""Checks docs/ in a real browser. Run: uv run --with playwright explorer_test.py (half a minute; needs Chrome). Exits 1 on a failure.
With a folder as argument it also saves a full-page picture at each width there."""
import asyncio, functools, http.server, sys, threading
from playwright.async_api import async_playwright

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

async def page(b, w, h=860, **kw):
    p = await b.new_page(viewport=dict(width=w, height=h), **kw); p.errs = []
    p.on("pageerror", lambda e: p.errs.append(str(e)))
    p.on("console", lambda m: p.errs.append(m.text) if m.type == "error" else None)
    await p.goto(URL); await p.wait_for_selector("#wait", state="detached", timeout=60000); return p

async def taps(b):
    """Taken apart, seen from above, every part can be tapped; the choice survives a reload."""
    p = await page(b, 1280, reduced_motion="reduce"); got = set(); rows = []
    await p.click("#pose-apart"); await p.click("#view-top"); await p.wait_for_timeout(1500); bx = await p.locator("#gl").bounding_box()
    async def tap(x, y): await p.mouse.click(x, y); n = await p.inner_text("#say b"); got.add(n); return n
    for j in range(16, 90, 4):
        for i in range(10, 92, 4):
            y = bx["y"] + bx["height"]*j/100
            if await tap(bx["x"] + bx["width"]*i/100, y) == "Nib unit": rows.append(y)
    for x in range(900, 1000, 2):                                          # the O-ring is thinner than that grid: go along the tail, level with the nib
        if "O-ring" not in got and rows: await tap(x, sum(rows)/len(rows))
    missing = {"Grip section", "Barrel", "Cap", "Knob", "Nib unit", "Converter", "O-ring", "Tongue"} - got
    await p.reload(); await p.wait_for_selector("#wait", state="detached")
    kept = await p.get_attribute("#pose-apart", "aria-pressed") == "true"
    return p.errs + [f"cannot tap {m}" for m in missing] + ([] if kept else ["choice lost on reload"])

async def sequence(b):
    """Poses changed while the last move is still running, then every clip, cut open and lifted."""
    p = await page(b, 1280)
    for a in ["pose-posted", "pose-capped", "pose-apart", "pose-open", "pose-posted", "cut-on", "body-black", "tip-lifted"]: await p.click("#" + a); await p.wait_for_timeout(300)
    for c in await p.evaluate("[...document.querySelectorAll('#wall button')].map(b=>b.id)"):
        await p.click("#" + c)
        if c == "clip-collar" and await p.is_enabled("#tip-lifted"): p.errs.append("the collar cannot be lifted")
        if await p.get_attribute("#" + c, "aria-pressed") != "true": p.errs.append(c + " not selected")
    return p.errs

async def width(b, w):
    p = await page(b, w); await p.wait_for_timeout(1500); over = await p.evaluate("document.documentElement.scrollWidth") - w
    if len(sys.argv) > 1: await p.screenshot(path=f"{sys.argv[1]}/explorer_{w}.png", full_page=True)
    return p.errs + ([f"{over} px too wide"] if over > 0 else [])

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        jobs = {"taps": taps(b), "sequence": sequence(b), **{f"{w} px": width(b, w) for w in (1280, 720, 360)}}
        res = dict(zip(jobs, await asyncio.gather(*jobs.values()))); await b.close()
    for k, e in res.items(): print(f"{k:10}", "ok" if not e else e[:4])
    return any(res.values())

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory="docs")); URL = f"http://127.0.0.1:{srv.server_port}/"
threading.Thread(target=srv.serve_forever, daemon=True).start()
sys.exit(asyncio.run(main()))
