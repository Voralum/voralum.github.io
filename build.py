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
  privacy="Si nos escribes, usamos tus datos solo para responderte.",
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
  privacy="If you write to us, we only use your data to answer you.",
  foot="Valencia, Spain",
 ),
}


def page(t, legal=None):
    r = t["root"]
    legal_href = (r + legal["path"].replace("index.html", "")) if legal else ""
    if legal and t["lang"] == "en":
        legal_href = "legal/"
    legal_link = '<a href="%s">%s</a>' % (legal_href, legal["link"]) if legal else ""
    privacy_line = ('<p class="privacy">%s <a href="%s">%s</a></p>' % (t["privacy"], legal_href, legal["link"])
                    if legal else "")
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
  {privacy_line}
 </section>
</main>
<footer class="foot"><span>© {YEAR} Voralum</span>{legal_link}<span>{t["foot"]}</span></footer>
</body>
</html>
'''


# ---------------------------------------------------------------- legal notice and privacy
# Javier, 30/11/2026: he is the holder ("pon como titular a mí mismo"). LSSI art. 10.1 a) and e) ask for name,
# residence or domicile, e-mail and NIF (BOE-A-2002-13758, read on 30/11/2026). The page is not built while
# any of them is missing: an incomplete legal notice is never published.
# Javier, 30/11/2026: "No tenemos NIF aún: no tenemos empresa formalizada ni autónomo". Until there is an activity
# registered, the notice gives name, residence (Valencia) and e-mail, and says so; NIF and domicile come with it.
LEGAL = {"name": "Javier Sanz García", "address": "Calle 610, n.º 20 A, 46182 La Cañada, Paterna (Valencia), España"}  # Javier, 30/11/2026

L = {
 "es": dict(path="aviso-legal/index.html", root="../", other="../en/legal/", home="../",
  title="Aviso legal y privacidad · Voralum", link="Aviso legal y privacidad", h1="Aviso legal y privacidad",
  back="Volver al inicio",
  holder_h="Quién está detrás", holder=[("Titular", "{name}"), ("Domicilio", "{address}"), ("Correo", MAIL)],
  holder_note="Voralum es el nombre con el que el titular presenta su proyecto. Todavía no está constituido como sociedad ni el titular está dado de alta como autónomo; cuando lo esté, aquí constará también su NIF.",
  ip_h="Propiedad intelectual",
  ip="Los textos, el diseño y el logotipo de esta web son del titular. No se pueden copiar ni reutilizar sin su permiso.",
  priv_h="Privacidad",
  priv=[
   ("Responsable", "{name}, con los datos de arriba."),
   ("Qué datos", "Solo los que nos mandes si nos escribes a " + MAIL + ": tu dirección de correo y lo que nos cuentes. Esta web no tiene formularios."),
   ("Para qué", "Para responderte y, si nos lo pides, prepararte una propuesta."),
   ("Base legal", "Tu petición, al escribirnos (medidas precontractuales, art. 6.1.b del RGPD), y nuestro interés legítimo en responderte (art. 6.1.f)."),
   ("Cuánto tiempo", "Mientras dure la conversación y, después, solo el tiempo necesario para atender posibles responsabilidades."),
   ("Quién más", "El correo lo aloja OVHcloud, en la Unión Europea. La web la aloja GitHub, Inc., en Estados Unidos, que registra la dirección IP de las visitas por seguridad. GitHub declara cumplir el Marco de Privacidad de Datos UE-EE. UU., reconocido por la Comisión Europea en la Decisión de Ejecución (UE) 2023/1795. No cedemos tus datos a nadie más."),
   ("Tus derechos", "Puedes pedir el acceso, la rectificación, la supresión, la limitación, la portabilidad de tus datos u oponerte a su tratamiento escribiendo a " + MAIL + ". Si no te atendemos bien, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es)."),
  ],
  cookies_h="Cookies", cookies="Esta web no usa cookies ni ninguna herramienta de analítica o seguimiento.",
  updated="Actualizado el 30 de noviembre de 2026."),
 "en": dict(path="en/legal/index.html", root="../../", other="../../aviso-legal/", home="../",
  title="Legal notice and privacy · Voralum", link="Legal notice and privacy", h1="Legal notice and privacy",
  back="Back to the home page",
  holder_h="Who is behind it", holder=[("Holder", "{name}"), ("Address", "Calle 610, n.º 20 A, 46182 La Cañada, Paterna (Valencia), Spain"), ("E-mail", MAIL)],
  holder_note="Voralum is the name under which the holder presents his project. It is not yet incorporated as a company and the holder is not yet registered as self-employed; once he is, his tax ID will also be published here.",
  ip_h="Intellectual property",
  ip="The texts, design and logo of this website belong to the holder. They may not be copied or reused without his permission.",
  priv_h="Privacy",
  priv=[
   ("Controller", "{name}, with the details above."),
   ("What data", "Only what you send us if you write to " + MAIL + ": your e-mail address and what you tell us. This website has no forms."),
   ("What for", "To answer you and, if you ask for it, to prepare a proposal."),
   ("Legal basis", "Your request when you write to us (pre-contractual steps, Art. 6(1)(b) GDPR) and our legitimate interest in answering you (Art. 6(1)(f))."),
   ("How long", "For as long as the conversation lasts and, afterwards, only as long as needed to deal with possible liabilities."),
   ("Who else", "E-mail is hosted by OVHcloud, in the European Union. The website is hosted by GitHub, Inc., in the United States, which logs visitors' IP addresses for security. GitHub states that it complies with the EU-U.S. Data Privacy Framework, recognised by the European Commission in Implementing Decision (EU) 2023/1795. We do not share your data with anyone else."),
   ("Your rights", "You can ask for access, rectification, erasure, restriction or portability of your data, or object to its processing, by writing to " + MAIL + ". If you are not satisfied, you can complain to the Spanish Data Protection Agency (aepd.es)."),
  ],
  cookies_h="Cookies", cookies="This website uses no cookies and no analytics or tracking tools.",
  updated="Updated on 30 November 2026."),
}


def legal_ready():
    return all(LEGAL.values())


def legal_page(lang):
    t, s = L[lang], T[lang]
    r = t["root"]
    f = lambda x: html.escape(x.format(**LEGAL))
    holder = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (k, f(v)) for k, v in t["holder"])
    priv = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (k, f(v)) for k, v in t["priv"])
    alt = "en" if lang == "es" else "es"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="robots" content="noindex">
<meta name="pb-design-piece" content="web">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/site.css">
</head>
<body>
<header class="top">
 <a class="brand" href="{t["home"]}" aria-label="Voralum"><img src="{r}assets/voralum.png" alt="Voralum" width="140" height="28"></a>
 <a class="lang" href="{t["other"]}" hreflang="{alt}" lang="{alt}"><span class="sr">{s["other"][1]}</span><span aria-hidden="true">{s["other"][2]}</span></a>
</header>
<main class="legal">
 <h1>{t["h1"]}<span class="sq" aria-hidden="true"></span></h1>
 <section><h2>{t["holder_h"]}</h2><dl>{holder}</dl><p>{t["holder_note"]}</p></section>
 <section><h2>{t["ip_h"]}</h2><p>{t["ip"]}</p></section>
 <section><h2>{t["priv_h"]}</h2><dl>{priv}</dl></section>
 <section><h2>{t["cookies_h"]}</h2><p>{t["cookies"]}</p></section>
 <p class="updated">{t["updated"]}</p>
 <p><a href="{t["home"]}">{t["back"]}</a></p>
</main>
<footer class="foot"><span>© {YEAR} Voralum</span><span>{s["foot"]}</span></footer>
</body>
</html>
'''


if __name__ == "__main__":
    ready = legal_ready()
    for lang, t in T.items():
        p = os.path.join(HERE, t["path"])
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8", newline="\n").write(page(t, L[lang] if ready else None))
        print(t["path"])
        if ready:
            q = os.path.join(HERE, L[lang]["path"])
            os.makedirs(os.path.dirname(q), exist_ok=True)
            open(q, "w", encoding="utf-8", newline="\n").write(legal_page(lang))
            print(L[lang]["path"])
    if not ready:
        print("LEGAL NOTICE NOT BUILT: missing", [k for k, v in LEGAL.items() if not v])
