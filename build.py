# -*- coding: utf-8 -*-
"""The Voralum website: one long page with an end, Spanish at / and English at /en/, its legal pages and the 404.

    python -I build.py            writes the pages and assets/site.css, assets/site.js

Words in src/texts.py, look in src/site.css, behaviour in src/site.js, tile walls in src/walls.js (README.md says how
to rebuild the bundle and the pictures). Everything is readable without JavaScript.
"""
import hashlib, html, json, random, sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / "src")); sys.dont_write_bytecode = True
from texts import L, MAIL, NETS, T  # noqa: E402

SITE = "https://voralum.com/"
YEAR = 2026
e = html.escape
LOGO = (H / "src/logo.svg").read_text(encoding="utf-8").strip()
# GitHub Pages sends no security headers, so the policy travels in the page. frame-ancestors and nosniff cannot: README.md
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; "
       "manifest-src 'self'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests")


def tag(p):
    f = H / p
    return hashlib.sha256(f.read_bytes()).hexdigest()[:8] if f.exists() else "0"


def head(t, title, desc, url, alts, robots="", tail=""):
    r = t["root"]
    links = "".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{v}">\n' for k, v in alts.items())
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<meta name="theme-color" content="#000000">
<meta name="pb-design-piece" content="web">
<link rel="canonical" href="{SITE}{url}">
{links}<meta property="og:site_name" content="Voralum">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{SITE}assets/og.png?v={tag("assets/og.png")}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.ico" sizes="48x48">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="manifest" href="{r}site.webmanifest">
<link rel="preload" href="{r}assets/fonts/instrument-sans-latin-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css?v={tag("assets/site.css")}">
{tail}</head>
'''


def picture(name, alt, r, eager=False, sizes="100vw"):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    base = f"{r}assets/walls/{name}"
    return (f'<picture><source media="(max-width: 700px)" srcset="{base}-tall.webp" width="1000" height="1200">'
            f'<img src="{base}.webp" srcset="{base}-1280.webp 1280w, {base}.webp 2400w" sizes="{sizes}" width="2400" height="1100" alt="{e(alt)}" {load}></picture>')


def top(t, home, short=False):
    links = "" if short else "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in t["nav"])
    name = e(t["menu"])
    wide = f'<nav class="wide" aria-label="{name}">{links}</nav>' if links else ""
    small = f'<details class="menu"><summary aria-label="{name}"><i></i><i></i></summary><nav aria-label="{name}">{links}</nav></details>' if links else ""
    lang = f'<a class="lang" href="{t["alt_href"]}" hreflang="{t["alt_lang"]}" lang="{t["alt_lang"]}" aria-label="{t["alt_short"]}, {t["alt_name"]}">{t["alt_short"]}</a>'
    return f'<header class="top"><a class="brand" href="{home}" aria-label="Voralum">{LOGO}</a>{wide}{lang}{small}</header>'


def foot(t, legal_href=None):
    link = f'<a href="{legal_href}">{e(t["legal"])}</a>' if legal_href else ""
    nets = "".join(f'<a href="{u}" rel="me noopener">{n}</a>' for n, u in NETS)
    return (f'<footer class="end"><p><span>© {YEAR} Voralum</span><span>{e(t["place"])}</span><a href="mailto:{MAIL}">{MAIL}</a>{nets}{link}</p>'
            f'<div class="giant" aria-hidden="true">{LOGO}</div></footer>')


def page(t):
    r = t["root"]; n = [i for i, _ in t["nav"]]
    legal_href = "aviso-legal/" if t["lang"] == "es" else "legal/"
    url = "" if t["lang"] == "es" else "en/"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Voralum", "url": SITE,
                     "logo": SITE + "assets/icon-512.png", "email": MAIL, "description": t["desc"], "areaServed": "Valencia, España", "sameAs": [u for _, u in NETS]},
                    ensure_ascii=False)
    plus = '<span class="plus" aria-hidden="true"></span>'
    rows = "".join(f'<details{"" if i else " open"}><summary><h3>{e(a)}</h3>{plus}</summary><div class="pair"><div><h4>{t["today"]}</h4><p>{e(b)}</p></div>'
                   f'<div><h4>{t["after"]}</h4><p>{e(c)}</p></div></div></details>' for i, (a, b, c) in enumerate(t["what"]))
    cases = "".join(f'<article class="case" data-ok="{e(done)}"><h3>{e(a)}</h3><p>{e(b)}</p><label for="case-{i}">{e(c)}</label><textarea id="case-{i}" rows="4" readonly>{e(d)}</textarea></article>'
                    for i, (a, b, c, d, done) in enumerate(t["yes"]))
    tray = " ".join(f'data-{k}="{e(v)}"' for k, v in {"yes": t["yes_ok"], "no": t["yes_no"], "undo": t["yes_undo"], "off": t["yes_off"], "tagyes": t["yes_tag"][0], "tagno": t["yes_tag"][1], "nav": t["yes_nav"]}.items())
    how = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in t["how"])
    fields = "".join(f'<div class="fd"><label for="c-{k}">{e(a)}</label><output for="c-{k}" data-o="{k}">{v}</output>'
                     f'<input id="c-{k}" data-r="{k}" type="range" min="{lo}" max="{hi}" value="{v}"></div>' for k, a, lo, hi, v in t["calc_f"])
    pres = "".join(f'<button type="button" data-pre="{v}" aria-pressed="{"false" if i else "true"}">{e(a)}</button>' for i, (a, v) in enumerate(t["calc_pre"]))
    chips = "".join(f'<button type="button" aria-pressed="false">{e(c)}</button>' for c in t["chips"])
    faq = "".join(f"<details><summary><h3>{e(a)}</h3>{plus}</summary><p>{e(b)}</p></details>" for a, b in t["faq"])
    first, last = t["h1"].rsplit(" ", 1)
    no = "".join(f"<li>{e(x)}</li>" for x in t["no"]); us = "".join(f"<p>{e(x)}</p>" for x in t["us"])
    tail = (f'<script type="application/ld+json">{ld}</script>\n'
            f'<script defer src="{r}assets/site.js?v={tag("assets/site.js")}"></script>\n')
    desk = " ".join(f'data-{k}="{e(v)}"' for k, v in {"mail": MAIL, "subject": t["subject"], "start": t["body_start"], "end": t["body_end"], "ok": t["copied"], "bad": t["copy_fail"]}.items())
    return head(t, t["title"], t["desc"], url, {"es": "", "en": "en/", "x-default": ""}, tail=tail) + f'''<body data-walls="{r}assets/walls.js?v={tag("assets/walls.js")}">
<a class="skip" href="#main">{e(t["skip"])}</a>
{top(t, t["home"])}
<main id="main">
<section class="hero">
<div class="words"><h1>{e(first)} <span class="dot">{e(last)}</span></h1><div><p>{e(t["lead"])}</p><p class="acts"><a class="btn" href="#{n[3]}">{e(t["cta"])}</a><a class="txt" href="#{n[0]}">{e(t["see"])}</a></p></div></div>
<div class="wall sea" data-mosaic="mar">{picture("mar", t["sea_alt"], r, eager=True)}<button type="button" class="flip" data-day="{e(t["day"])}" data-night="{e(t["night"])}" hidden>{e(t["night"])}</button></div>
</section>
<section class="work" id="{n[0]}"><h2>{e(t["what_h"])}</h2><div class="rows">{rows}</div><p class="also">{e(t["what_more"])}</p></section>
<section class="yes"><div class="words"><h2>{e(t["yes_h"])}</h2><p>{e(t["yes_p"])}</p></div><div class="tray" {tray}>{cases}</div></section>
<section class="for"><div class="wall front" data-mosaic="cabanyal">{picture("cabanyal", t["front_alt"], r, sizes="(max-width: 900px) 100vw, 62vw")}</div><div class="words"><h2>{e(t["who_h"])}</h2><p>{e(t["who_p"])}</p></div></section>
<section class="how" id="{n[1]}"><h2>{e(t["how_h"])}</h2><div class="pieces" aria-hidden="true">{"<i></i>" * 24}</div><ol>{how}</ol></section>
<section class="sum" aria-labelledby="sum-h"><h2 id="sum-h">{e(t["calc_h"])}</h2><p class="ex">{e(t["calc_ex"])}</p>
<div class="tool" data-year="{e(t["calc_year"])}"><div class="set" hidden><div class="chips" role="group" aria-label="{e(t["calc_pre_label"])}">{pres}</div>{fields}</div><div class="res"><p class="big" aria-live="polite"><b data-h>6 h</b> <span>{e(t["calc_unit"])}</span></p><div class="week" aria-hidden="true">{"<i></i>" * 40}</div><p class="sq">{e(t["calc_sq"])}</p><p data-y>{e(t["calc_year"].replace("{h}", "276"))}</p></div></div><p class="note">{e(t["calc_note"])}</p></section>
<section class="not"><h2>{e(t["not_h"])}</h2><ul>{no}</ul></section>
<section class="us" id="{n[2]}"><div class="band">{picture("azahar", t["blossom_alt"], r)}</div><div class="words"><h2>{e(t["us_h"])}</h2><div>{us}</div></div></section>
<section class="faq"><h2>{e(t["faq_h"])}</h2><div>{faq}</div></section>
<section class="write" id="{n[3]}"><h2>{e(t["contact_h"])}</h2><div class="desk" {desk}>
<div class="ask"><p class="lead">{e(t["contact_p"])} <span class="js" hidden>{e(t["contact_js"])}</span></p><div class="pick" hidden><div class="chips" role="group" aria-label="{e(t["chips_label"])}">{chips}</div></div></div>
<div class="letter" hidden><label for="letter">{e(t["letter"])}</label><textarea id="letter" rows="9" spellcheck="true"></textarea></div>
<div class="send"><p class="mail"><a href="mailto:{MAIL}">{MAIL}</a></p>
<p class="acts"><a class="btn" data-write href="mailto:{MAIL}">{e(t["write"])}</a><button type="button" class="txt" data-copy hidden>{e(t["copy"])}</button><span role="status" data-said></span></p>
<p class="small">{e(t["privacy"])} <a href="{legal_href}">{e(t["legal"])}</a></p></div></div></section>
</main>
{foot(t, legal_href)}
</body>
</html>
'''


def legal(lang):
    x = L[lang]; t = {**T[lang], "root": x["root"], "alt_href": x["alt_href"]}
    dl = lambda rows: "<dl>" + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in rows) + "</dl>"
    return head(t, f'{x["title"]} | Voralum', x["title"], x["path"].replace("index.html", ""), {"es": "aviso-legal/", "en": "en/legal/"},
                robots='<meta name="robots" content="noindex">\n') + f'''<body class="doc">
{top(t, x["home"], True)}
<main id="main"><h1>{e(x["title"])}</h1>
<section><h2>{e(x["holder_h"])}</h2>{dl(x["holder"])}<p>{e(x["holder_note"])}</p></section>
<section><h2>{e(x["ip_h"])}</h2><p>{e(x["ip"])}</p></section>
<section><h2>{e(x["priv_h"])}</h2>{dl(x["priv"])}</section>
<section><h2>{e(x["cookies_h"])}</h2><p>{e(x["cookies"])}</p></section>
<p class="date">{e(x["updated"])}</p><p><a href="{x["home"]}">{e(x["back"])}</a></p></main>
{foot(t)}
</body>
</html>
'''


def missing():
    t = {**T["es"], "root": "/", "alt_href": "/en/"}
    return head(t, t["nf_title"] + " | Voralum", t["nf_title"], "404.html", {}, robots='<meta name="robots" content="noindex">\n') + f'''<body class="doc lost">
{top(t, "/", True)}
<main id="main"><h1>{e(t["nf_title"])}</h1><p>{e(t["nf_p"])}</p><p><a class="btn" href="/">{e(t["nf_back"])}</a></p><p lang="en">This page does not exist. <a href="/en/">Back to the home page</a></p></main>
{foot(t, "/aviso-legal/")}
</body>
</html>
'''


def css():
    """src/site.css plus the twenty-four pieces of "how we work": each carries its part of the picture and the place it floats in before it falls into order."""
    rnd = random.Random(7); out = []
    for i in range(24):
        c, row = i % 6, i // 6
        out.append(f".pieces i:nth-child({i + 1}){{background-position:{c * 20}% {row * 100 / 3:.2f}%;--x:{rnd.uniform(-70, 70):.0f}%;"
                   f"--y:{rnd.uniform(-90, 90):.0f}%;--a:{rnd.uniform(-50, 50):.0f}deg;--s:{rnd.uniform(0, 26):.0f}%}}")
    return (H / "src/site.css").read_text(encoding="utf-8") + "\n".join(out) + "\n"


def put(path, text):
    p = H / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8", newline="\n"); print(path, len(text))


if __name__ == "__main__":
    put("assets/site.css", css()); put("assets/site.js", (H / "src/site.js").read_text(encoding="utf-8"))
    for lang, t in T.items():
        put(t["path"], page(t)); put(L[lang]["path"], legal(lang))
    put("404.html", missing())
    put("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    alt = "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{SITE}{v}"/>' for k, v in {"es": "", "en": "en/", "x-default": ""}.items())
    put("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        + "".join(f"<url><loc>{SITE}{u}</loc>{alt}</url>" for u in ("", "en/")) + "</urlset>\n")
    put("site.webmanifest", json.dumps({"name": "Voralum", "short_name": "Voralum", "start_url": "/", "display": "browser", "background_color": "#000000", "theme_color": "#000000",
        "icons": [{"src": f"/assets/icon-{s}.png", "sizes": f"{s}x{s}", "type": "image/png"} for s in (192, 512)]}) + "\n")
