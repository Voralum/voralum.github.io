# -*- coding: utf-8 -*-
"""The pictures of the site, made from the site itself: the tile walls photographed in large, the icons and the card for social networks.

    python -I src/pictures.py <folder with the design skill's browser_policy.py> [walls] [icons] [og]

Nothing goes to the network: every request is answered from this folder.
"""
import base64, io, mimetypes, sys
from pathlib import Path

H = Path(__file__).resolve().parents[1]
sys.path.insert(0, sys.argv[1]); sys.dont_write_bytecode = True
from browser_policy import GPU, launch_browser  # noqa: E402
from PIL import Image  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

DO = sys.argv[2:] or ["walls", "icons", "og"]
OUT = H / "assets/walls"
FONT = '@font-face{font-family:I;src:url(/assets/fonts/instrument-sans-latin-wdth-normal.woff2);font-weight:400 700}'
PAGES = {}


def answer(route):
    p = route.request.url.split("/", 3)[3].split("?")[0]
    if p in PAGES:
        return route.fulfill(body=PAGES[p], content_type="text/html; charset=utf-8")
    f = H / p
    return route.fulfill(path=str(f), content_type="text/javascript" if p.endswith(".js") else mimetypes.guess_type(p)[0] or "application/octet-stream") if f.is_file() else route.abort()


def wall(tab, name, w, h, face=0):
    PAGES["w.html"] = f'<!doctype html><style>body{{margin:0}}.wall{{position:relative;width:{w}px;height:{h}px}}canvas{{position:absolute;inset:0;width:100%;height:100%}}</style><div class="wall" data-mosaic="{name}"></div>'
    tab.set_viewport_size({"width": w, "height": h}); tab.goto("http://v.local/w.html")
    tab.evaluate("""async face => { const m = await import('/assets/walls.js'); m.VOR.max = 4000; m.VOR.dpr = 1; const a = m.start(); if (!a) throw Error('no graphics card'); window.W = a[0]; window.F = face; }""", face)
    tab.wait_for_function("document.querySelector('.wall').classList.contains('live')", timeout=60000)
    if face:
        tab.evaluate("W.next()"); tab.wait_for_timeout(500); tab.wait_for_function("!W.moving()", timeout=60000)
    tab.wait_for_timeout(900)
    return Image.open(io.BytesIO(base64.b64decode(tab.evaluate("document.querySelector('canvas').toDataURL('image/png').split(',')[1]")))).convert("RGB")


def save(im, name, q=80):
    OUT.mkdir(parents=True, exist_ok=True); p = OUT / f"{name}.webp"; im.save(p, quality=q, method=6); print(p.name, im.size, p.stat().st_size)


def shot(tab, body, w, h, wait=300):
    PAGES["p.html"] = f"<!doctype html><meta charset=utf-8><style>{FONT}*{{box-sizing:border-box;margin:0}}body{{width:{w}px;height:{h}px;overflow:hidden}}svg{{display:block}}</style>{body}"
    tab.set_viewport_size({"width": w, "height": h}); tab.goto("http://v.local/p.html"); tab.evaluate("document.fonts.ready"); tab.wait_for_timeout(wait)
    return Image.open(io.BytesIO(tab.screenshot())).convert("RGB")


with sync_playwright() as p:
    b = launch_browser(p.chromium, channel="chromium", args=GPU); c = b.new_context(service_workers="block"); c.route("**/*", answer); tab = c.new_page()
    if "pieces" in DO or "walls" in DO:
        save(wall(tab, "naranjas", 1200, 800), "pieces")
    if "walls" in DO:
        for name in ("mar", "cabanyal", "azahar"):
            big = wall(tab, name, 2400, 1100); save(big, name); save(big.resize((1280, 587), Image.LANCZOS), name + "-1280", 82); save(wall(tab, name, 1000, 1200), name + "-tall")
    if "icons" in DO:
        v = (H / "src/icon.svg").read_text(encoding="utf-8")
        for name, s in (("apple-touch-icon.png", 180), ("assets/icon-192.png", 192), ("assets/icon-512.png", 512)):
            shot(tab, f'<div style="background:#000;width:{s}px;height:{s}px">{v}</div>', s, s).save(H / name, optimize=True)
        im = shot(tab, f'<div style="background:#000;width:192px;height:192px">{v}</div>', 192, 192); im.save(H / "favicon.ico", sizes=[(48, 48), (32, 32), (16, 16)])
        (H / "assets/favicon.svg").write_text(v.replace("<g ", '<rect width="1000" height="1000" fill="#000"/><g ', 1), encoding="utf-8", newline="\n")
    if "og" in DO:
        logo = (H / "src/logo.svg").read_text(encoding="utf-8")
        shot(tab, f'<div style="height:630px;background:#000;color:#F7F5F1;font-family:I;position:relative"><img src="/assets/walls/mar.webp" style="position:absolute;left:0;bottom:0;width:1200px;height:330px;object-fit:cover">'
             f'<div style="position:absolute;left:56px;top:52px;width:230px">{logo}</div><div style="position:absolute;left:56px;top:158px;font-weight:600;font-size:88px;letter-spacing:-.045em;line-height:1;white-space:nowrap">Que lo repita la máquina<i style="display:inline-block;width:.17em;height:.17em;background:#EF9501;margin-left:.045em"></i></div></div>', 1200, 630).save(H / "assets/og.png", optimize=True)
    b.close()
