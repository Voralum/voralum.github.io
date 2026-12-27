# Voralum website

One long page with an end, Spanish at `/` and English at `/en/`, plus the legal notice in both languages and a 404. Static files: no cookies, no analytics, no server form (contact by email to info@voralum.com). Everything reads without JavaScript.

| To change | Edit | Then run |
|---|---|---|
| Words | `src/texts.py` | `python -I build.py` |
| Look | `src/site.css` | `python -I build.py` |
| Behaviour of the controls | `src/site.js` | `python -I build.py` |
| The tile walls in 3D | `src/tiles/`, `src/walls.js` | `node src/build_js.mjs <esbuild folder> <three folder>`, then `python -I src/pictures.py <design skill>/scripts walls og` |
| Icons | `src/icon.svg` | `python -I src/pictures.py <design skill>/scripts icons` |

`src/tiles` comes from the Voralum brand sheet (V10). The walls need a graphics card: without one, with reduced motion or with data saving on, the photograph of the wall stays.

## Security

- Each page carries its content policy in a `<meta>`: only files of this site, no inline script or style, no forms that send. Any new outside resource has to be allowed in `CSP` in `build.py`.
- GitHub Pages does not let a site set response headers, so `frame-ancestors`, `X-Content-Type-Options` and `Permissions-Policy` are missing. They come with a host that allows headers.
- Do not commit keys. This repository is public.

## Archivos

`archivos/` and `privado/` only lead to <https://archivos-jsg.web.app>, an app with an address of its own since 27/12/2026: here it shared its origin with every GitHub page of the organisation. Both stay out of `sitemap.xml`, with `noindex`.

## Publishing and going back

GitHub Pages serves the root of `main` at voralum.com (`CNAME`). The site before 25/12/2026 is the tag `v1-live-2026-11-30`: `git revert` the merge, or put the files of that tag back in `main`.

Instrument Sans is under the SIL Open Font License (beside the font) and three.js under MIT.
