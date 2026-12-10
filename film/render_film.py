"""Render the Sihtak film (film.html) to MP4.

    python film/render_film.py stills [ar|en] [t1 t2 ...]   # PNG stills for checking
    python film/render_film.py render [ar|en]               # every frame + score -> MP4s

Serves the repo on 127.0.0.1:8766 (the film loads /icon-512.png, the app
screens and the fonts from the site), drives window.render(t) frame by frame
in headless Chromium at 540x960 CSS px and 2x, and hands the frames to ffmpeg.

Outputs:
  film/out/<lang>/frames/         intermediate JPEGs (gitignored)
  film/out/sihtak-film-<lang>-1080.mp4   1080x1920 master with sound, for Reels
  images/home/film/sihtak-<lang>.mp4     720x1280 web cut with sound, for the home page
  images/home/film/sihtak-<lang>.webp     poster (the settled outro frame)
The settled outro frame is also baked in as frame 0, so every platform's
thumbnail shows it. The score comes from film/score.py.
"""
import asyncio
import functools
import http.server
import os
import shutil
import subprocess
import sys
import threading

from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "out")
WEB = os.path.join(ROOT, "images", "home", "film")
PORT = 8766
FPS = 30
POSTER_T = 19.2  # outro, fully settled


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


async def open_film(p, lang):
    browser = await p.chromium.launch()
    page = await browser.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    await page.goto(f"http://127.0.0.1:{PORT}/film/film.html?lang={lang}", wait_until="networkidle")
    await page.evaluate("document.fonts.ready")
    await page.evaluate("Promise.all(Array.from(document.images).map(i => i.decode()))")
    return browser, page, errors


async def stills(lang, times):
    os.makedirs(os.path.join(OUT, "stills"), exist_ok=True)
    async with async_playwright() as p:
        browser, page, errors = await open_film(p, lang)
        for t in times:
            await page.evaluate(f"render({t})")
            path = os.path.join(OUT, "stills", f"{lang}-{t:05.2f}.png")
            await page.screenshot(path=path)
            print(path)
        await browser.close()
        if errors:
            print("CONSOLE ERRORS:", errors)


async def frames(lang):
    d = os.path.join(OUT, lang, "frames")
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    async with async_playwright() as p:
        browser, page, errors = await open_film(p, lang)
        n = round((await page.evaluate("FILM.duration")) * FPS)
        await page.evaluate(f"render({POSTER_T})")
        await page.screenshot(path=os.path.join(d, "poster.png"))
        for f in range(n):
            await page.evaluate(f"render({f / FPS})")
            await page.screenshot(path=os.path.join(d, f"{f:04d}.jpg"), type="jpeg", quality=94)
            if f % 60 == 0:
                print(f"  {lang} frame {f}/{n}", flush=True)
        await browser.close()
        if errors:
            raise SystemExit("console errors: %r" % errors)
    # frame 0 is the poster, so thumbnails show the settled outro
    shutil.copy(os.path.join(d, "poster.png"), os.path.join(d, "0000.png"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(d, "0000.png"),
                    "-q:v", "1", os.path.join(d, "0000.jpg")], check=True)
    return d, n


def encode(lang, d, n):
    score = os.path.join(OUT, "score.wav")
    if not os.path.exists(score):
        subprocess.run([sys.executable, os.path.join(HERE, "score.py"), score], check=True)
    os.makedirs(WEB, exist_ok=True)
    src = ["-framerate", str(FPS), "-i", os.path.join(d, "%04d.jpg"), "-i", score]
    master = os.path.join(OUT, f"sihtak-film-{lang}-1080.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src,
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", master], check=True)
    web = os.path.join(WEB, f"sihtak-{lang}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src,
                    "-vf", "scale=720:1280:flags=lanczos",
                    "-c:v", "libx264", "-preset", "veryslow", "-crf", "27", "-pix_fmt", "yuv420p",
                    "-profile:v", "high", "-c:a", "aac", "-b:a", "96k", "-shortest",
                    "-movflags", "+faststart", web], check=True)
    poster = os.path.join(d, "poster.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", poster, "-vf", "scale=720:1280:flags=lanczos",
                    "-quality", "82", os.path.join(WEB, f"sihtak-{lang}.webp")], check=True)
    # check the file, not just the frames
    probe = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                            "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", web],
                           capture_output=True, text=True, check=True).stdout.strip()
    print(f"  {lang}: {n} frames rendered, {probe} in {os.path.basename(web)}, "
          f"{os.path.getsize(web) / 1e6:.2f} MB web, {os.path.getsize(master) / 1e6:.2f} MB master")
    if int(probe) != n:
        raise SystemExit("frame count mismatch")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    lang = sys.argv[2] if len(sys.argv) > 2 else "ar"
    srv = serve()
    try:
        if mode == "stills":
            times = [float(x) for x in sys.argv[3:]] or [
                0.5, 2.6, 3.2, 3.4, 5.2, 6.0, 7.2, 9.2, 9.5, 9.7, 11.2, 12.4, 13.6,
                13.85, 14.1, 15.5, 16.95, 17.2, 19.2]
            asyncio.run(stills(lang, times))
        else:
            d, n = asyncio.run(frames(lang))
            encode(lang, d, n)
    finally:
        srv.shutdown()


if __name__ == "__main__":
    main()
