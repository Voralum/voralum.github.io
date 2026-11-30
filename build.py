# -*- coding: utf-8 -*-
"""The first Voralum website: one page, Spanish at / and English at /en/.

    python -I build.py

Javier, 30/11/2026: "una primera web de Voralum para tener algo y subirlo, con la API"; one page in Spanish and
English (who we are, what we do, contact), hosted on GitHub Pages under a 'voralum' organisation, voralum.com
pointed at it through the OVHcloud API. Brand: the Voralum logo of 28/11/2026 (black wordmark, orange square
#EF9501), Instrument Sans, as in the cover letter to Durex.
"""
import html, os

HERE = os.path.dirname(os.path.abspath(__file__))
MAIL = "info@voralum.com"
YEAR = 2026

T = {
 "es": dict(
  lang="es", path="index.html", root="", other=("en/", "English", "EN"),
  title="Voralum · Estudio digital de Valencia",
  desc="Voralum es un estudio digital de Valencia: campañas, diseño y 3D, webs y automatización con IA.",
  h1="Estudio digital de&nbsp;Valencia",
  lead="Hacemos campañas, webs y automatizaciones para empresas que quieren hacer las cosas bien. Con cuidado, con criterio y con IA.",
  cta="Escríbenos", note="Acabamos de empezar, y se nota en las ganas.",
  what_h="Qué hacemos",
  what=[("Campañas y contenido", "Ideas que se recuerdan, desde el concepto hasta la última pieza."),
        ("Diseño y 3D", "Imágenes y producto renderizados con calidad de estudio."),
        ("Webs", "Rápidas, claras y fáciles de mantener."),
        ("Automatización e IA", "Procesos que se hacen solos, para que tu equipo se dedique a lo importante.")],
  who_h="Quiénes somos",
  who="Somos tres cofundadores y amigos de Valencia. Estudiamos en EDEM Escuela de Empresarios y estamos empezando: por eso cuidamos cada proyecto como si fuera el primero.",
  how_h="Cómo trabajamos",
  how=["Escuchamos antes de proponer.", "Enseñamos el trabajo pronto y a menudo.", "Entregamos lo que prometemos."],
  contact_h="¿Tienes algo en mente?", contact_p="Cuéntanoslo y te respondemos.",
  foot="Valencia, España",
 ),
 "en": dict(
  lang="en", path="en/index.html", root="../", other=("../", "Español", "ES"),
  title="Voralum · Digital studio from Valencia",
  desc="Voralum is a digital studio from Valencia: campaigns, design and 3D, websites and AI automation.",
  h1="Digital studio from&nbsp;Valencia",
  lead="We make campaigns, websites and automations for companies that want things done right. With care, with judgement and with AI.",
  cta="Write to us", note="We have just started, and it shows in how much we care.",
  what_h="What we do",
  what=[("Campaigns and content", "Ideas people remember, from the concept to the last piece."),
        ("Design and 3D", "Images and products rendered with studio quality."),
        ("Websites", "Fast, clear and easy to maintain."),
        ("Automation and AI", "Processes that run by themselves, so your team can focus on what matters.")],
  who_h="Who we are",
  who="We are three co-founders and friends from Valencia. We study at EDEM Escuela de Empresarios and we are just starting, so we treat every project as if it were the first.",
  how_h="How we work",
  how=["We listen before we propose.", "We show the work early and often.", "We deliver what we promise."],
  contact_h="Got something in mind?", contact_p="Tell us about it and we will get back to you.",
  foot="Valencia, Spain",
 ),
}


def page(t):
    r = t["root"]
    what = "".join('<li><h3>%s</h3><p>%s</p></li>' % w for w in t["what"])
    how = "".join("<li>%s</li>" % h for h in t["how"])
    href, label, short = t["other"]
    alt_lang = "en" if t["lang"] == "es" else "es"
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{html.escape(t["desc"])}">
<meta name="pb-design-piece" content="web">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{html.escape(t["desc"])}">
<meta property="og:image" content="https://voralum.com/assets/og.png">
<meta property="og:type" content="website">
<link rel="alternate" hreflang="{alt_lang}" href="https://voralum.com/{"en/" if alt_lang == "en" else ""}">
<link rel="alternate" hreflang="{t["lang"]}" href="https://voralum.com/{"en/" if t["lang"] == "en" else ""}">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/InstrumentSans-Bold.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
</head>
<body>
<header class="top">
 <a class="brand" href="{r if r else "./"}" aria-label="Voralum"><img src="{r}assets/voralum.png" alt="Voralum" width="140" height="28"></a>
 <a class="lang" href="{href}" hreflang="{alt_lang}" lang="{alt_lang}"><span class="sr">{label}</span><span aria-hidden="true">{short}</span></a>
</header>
<main>
 <section class="hero">
  <h1>{t["h1"]}<span class="sq" aria-hidden="true"></span></h1>
  <p class="lead">{t["lead"]}</p>
  <p class="actions"><a class="btn" href="mailto:{MAIL}">{t["cta"]}</a><span class="note">{t["note"]}</span></p>
 </section>
 <section class="block" aria-labelledby="what">
  <h2 id="what">{t["what_h"]}</h2>
  <ul class="what">{what}</ul>
 </section>
 <section class="block two" aria-labelledby="who">
  <div><h2 id="who">{t["who_h"]}</h2><p class="body">{t["who"]}</p></div>
  <div><h2 id="how">{t["how_h"]}</h2><ul class="how">{how}</ul></div>
 </section>
 <section class="contact" aria-labelledby="contact">
  <h2 id="contact">{t["contact_h"]}</h2>
  <p>{t["contact_p"]}</p>
  <a class="mail" href="mailto:{MAIL}">{MAIL}</a>
 </section>
</main>
<footer class="foot"><span>© {YEAR} Voralum</span><span>{t["foot"]}</span></footer>
</body>
</html>
'''


if __name__ == "__main__":
    for t in T.values():
        p = os.path.join(HERE, t["path"])
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8", newline="\n").write(page(t))
        print(t["path"])
