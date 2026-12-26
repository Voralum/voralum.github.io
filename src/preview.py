# -*- coding: utf-8 -*-
"""One file to look at the site without publishing it: pictures, letter, style and walls travel inside, and it opens from disk.

    python -I src/preview.py <folder>     after build.py. Writes "Voralum Website Preview.html" and "... English.html"

It is for reviewing only. What is published is the folder that build.py writes."""
import base64, re, sys
from pathlib import Path

H = Path(__file__).resolve().parents[1]
KIND = {".webp": "image/webp", ".png": "image/png", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".js": "text/javascript"}
NAME = {"es": "Voralum Website Preview.html", "en": "Voralum Website Preview English.html"}


def uri(path):
    p = H / path
    return f"data:{KIND[p.suffix]};base64,{base64.b64encode(p.read_bytes()).decode()}"


def one(lang):
    s = (H / ("index.html" if lang == "es" else "en/index.html")).read_text(encoding="utf-8")
    css = re.sub(r'url\("(fonts|walls)/([^"]+)"\)', lambda m: f'url("{uri(f"assets/{m[1]}/{m[2]}")}")', (H / "assets/site.css").read_text(encoding="utf-8"))
    js = (H / "assets/site.js").read_text(encoding="utf-8").replace("import(new URL(document.body.dataset.walls, document.baseURI))", "import(URL.createObjectURL(new Blob([Uint8Array.from(atob(document.getElementById('walls').textContent), c => c.charCodeAt(0))], { type: 'text/javascript' })))")
    assert "createObjectURL" in js
    s = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>', "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; script-src 'unsafe-inline' blob:; style-src 'unsafe-inline'; img-src data: blob:; font-src data:; base-uri 'none'; form-action 'none'\">\n<meta name=\"robots\" content=\"noindex\">", s)
    s = re.sub(r'<link rel="(?:canonical|alternate|manifest|preload|icon|apple-touch-icon)"[^>]*>\n?', "", s)
    s = re.sub(r'<link rel="stylesheet"[^>]*>', lambda m: f'<link rel="icon" href="{uri("assets/favicon.svg")}">\n<style>{css}</style>', s)
    s = re.sub(r'<script defer src="[^"]*"></script>', "", s)
    s = re.sub(r' srcset="[^"]*-1280\.webp[^"]*" sizes="[^"]*"', "", s)
    s = re.sub(r'(src|srcset)="(?:\.\./)?(assets/walls/[^"]+)"', lambda m: f'{m[1]}="{uri(m[2])}"', s)
    other = NAME["en" if lang == "es" else "es"].replace(" ", "%20")
    s = re.sub(r'(<a class="lang" href=")[^"]*', lambda m: m[1] + other, s)
    s = re.sub(r'(<a class="brand" href=")[^"]*', lambda m: m[1] + "#main", s)
    s = re.sub(r'href="(aviso-legal|legal)/"', lambda m: f'href="https://voralum.com/{"aviso-legal" if lang == "es" else "en/legal"}/"', s)
    s = s.replace("</body>", f'<script type="text/plain" id="walls">{base64.b64encode((H / "assets/walls.js").read_bytes()).decode()}</script>\n<script>{js}</script>\n</body>')
    left = re.findall(r'(?:src|srcset|href)="(?!data:|#|https:|mailto:|Voralum)[^"]{0,60}', s)
    assert not left, left
    return s


if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for lang, name in NAME.items():
        s = one(lang); (out / name).write_text(s, encoding="utf-8", newline="\n"); print(name, len(s) // 1024, "KB")
