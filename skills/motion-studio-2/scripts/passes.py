#!/usr/bin/env python3
"""Look at your shot pass by pass.
  python passes.py page.html --out out            sheet of 4 passes x 3 moments (out/sheet.jpg) + single stills
  python passes.py page.html --pass light         only one pass, bigger
  python passes.py page.html --video out/shot.mp4 every frame of the final pass as MP4 (needs ffmpeg)
  python passes.py page.html --video out/build.mp4 --build   the passes sweep over each other, then the final plays
The page must offer window.studio = {width,height,fps,duration,passes,ready,seek(t,pass)}. See assets/stage.html."""
import argparse, functools, http.server, io, os, pathlib, shutil, subprocess, sys, threading
def need(m, how):
    sys.exit(f"Missing: {m}. {how}")
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    need("playwright", "Run: python -m pip install playwright pillow   (Chrome must be installed)")
try:
    from PIL import Image, ImageDraw
except ImportError:
    need("pillow", "Run: python -m pip install pillow")

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("page"); ap.add_argument("--out", default="out"); ap.add_argument("--pass", dest="only")
ap.add_argument("--times", help="seconds, for example 0,2.5,5"); ap.add_argument("--video"); ap.add_argument("--build", action="store_true")
ap.add_argument("--gpu", action="store_true", help="use the graphics card (default: software, slower but the same everywhere)")
a = ap.parse_args()
page = pathlib.Path(a.page).resolve()
if not page.is_file(): sys.exit(f"No such page: {a.page}")

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(page.parent)))
threading.Thread(target=srv.serve_forever, daemon=True).start()

with sync_playwright() as p:
    args = ["--use-angle=default"] if a.gpu else ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]
    b = p.chromium.launch(channel="chrome", args=args)
    g = b.new_page(); errs = []
    g.on("pageerror", lambda e: errs.append(str(e)))
    g.goto(f"http://127.0.0.1:{srv.server_port}/{page.name}?t=0", timeout=30000)
    try: g.wait_for_function("!!(window.studio && window.studio.seek)", timeout=20000)
    except Exception: sys.exit("window.studio is missing. " + "; ".join(errs)[:400])
    S = g.evaluate("(async()=>{await studio.ready;const s=studio;return [s.width,s.height,s.fps||30,s.duration,s.passes||['final']]})()")
    W, H, FPS, DUR, PASSES = S
    g.set_viewport_size({"width": W, "height": H})
    def shot(t, ps):
        g.evaluate("([t,p])=>studio.seek(t,p)", [t, ps])
        return Image.open(io.BytesIO(g.screenshot(type="jpeg", quality=95))).convert("RGB")
    if a.video:
        ff = shutil.which("ffmpeg") or need("ffmpeg", "Install it from ffmpeg.org")
        os.makedirs(os.path.dirname(os.path.abspath(a.video)), exist_ok=True)
        enc = subprocess.Popen([ff, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.video], stdin=subprocess.PIPE)
        n = round(DUR * FPS)
        for i in range(n):
            t = i / FPS; im = shot(t, PASSES[-1])
            if a.build and i < 1.6 * FPS and len(PASSES) > 1:
                k = i / (1.6 * FPS) * len(PASSES); j = min(int(k), len(PASSES) - 1)
                im = shot(t, PASSES[j]); x = int((k - j) * W)
                if j + 1 < len(PASSES): im.paste(shot(t, PASSES[j + 1]).crop((0, 0, x, H)), (0, 0)); ImageDraw.Draw(im).line((x, 0, x, H), fill="white", width=3)
            im.save(enc.stdin, "JPEG", quality=95)
            if i % 30 == 0: print(f"frame {i}/{n}", flush=True)
        enc.stdin.close(); enc.wait(); print("saved", a.video)
    else:
        T = [float(x) for x in a.times.split(",")] if a.times else [0, DUR * .37, DUR * .74]
        PS = [a.only] if a.only else PASSES
        if a.only and a.only not in PASSES: sys.exit(f"Unknown pass {a.only}. The page has: {', '.join(PASSES)}")
        os.makedirs(a.out, exist_ok=True); w = 640 if len(PS) > 1 else 960; h = round(w * H / W)
        sheet = Image.new("RGB", (w * len(T) + 8 * (len(T) - 1), (h + 30) * len(PS)), "#15130f"); d = ImageDraw.Draw(sheet)
        for r, ps in enumerate(PS):
            for c, t in enumerate(T):
                im = shot(t, ps); im.save(f"{a.out}/{ps}_{t:.2f}.png"); sheet.paste(im.resize((w, h), Image.LANCZOS), (c * (w + 8), r * (h + 30) + 26)); d.text((c * (w + 8) + 6, r * (h + 30) + 7), f"{ps}  {t:.2f} s", fill="#ffb59e")
        sheet.save(f"{a.out}/sheet.jpg", quality=90); print(f"saved {a.out}/sheet.jpg. Open it and look.")
    if errs: print("Page errors:", errs[:3])
    b.close()
