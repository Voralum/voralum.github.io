# Voralum website

The first website of Voralum: one page, Spanish at `/` and English at `/en/`. Static HTML, no cookies, no trackers, no forms (contact by mail to info@voralum.com).

- `build.py` writes `index.html` and `en/index.html` from the texts in its `T` dictionary. Edit the texts there, then `python -I build.py`.
- `assets/`: `site.css`, the logo, the favicon, the Open Graph image and Instrument Sans (SIL OFL, licence beside the fonts).
- `CNAME` and `.nojekyll`: for GitHub Pages with the custom domain voralum.com.

Hosting: GitHub Pages under the GitHub organisation `voralum`. DNS of voralum.com at OVHcloud, changed through its API.
