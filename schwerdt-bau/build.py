#!/usr/bin/env python3
"""Baut die statische Website Schwerdt-Bau nach site/.

Aufruf:  python3 build.py            (Vorschau mit sichtbaren „Angabe folgt“-Markern)
         python3 build.py --live     (Marker ausgeblendet, nur für den Livegang!)

Inhalte stehen oben in den Datenblöcken. Nichts davon ist erfunden: Alles, was noch
nicht belegt ist, hängt an open() und erscheint in der Vorschau als „Angabe folgt“.
"""
import html, json, os, shutil, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
LIVE = "--live" in sys.argv

BASE = "https://www.schwerdt-bau.de"
NAME = "Schwerdt-Bau"
OWNER = "Udo Schwerdt"
MAIL = "UdoSchwerdt@gmail.com"
TEL_M = "0152 33 73 2885"
TEL_M_LINK = "+4915233732885"
TEL_F = "02309 608438"
TEL_F_LINK = "+492309608438"
STREET = "Orffweg 2a"
CITY = "45731 Waltrop"
FORM_ENDPOINT = ""  # z. B. Formspree-/eigene URL; leer = E-Mail-Programm öffnet sich

# Echte Projekte hier eintragen. Leer = Projektseite und Startseiten-Abschnitt werden nicht gebaut.
# Beispiel: {"slug":"kanal-anschluss-waltrop-2026","titel":"Kanal-Hausanschluss","ort":"Waltrop","jahr":"2026",
#            "leistung":"erdbau-kanal","text":"…","bilder":["/assets/projekte/x1.jpg"]}
PROJECTS = []

JOBS = [
    {"slug": "verstaerkung-strassenbau-gala", "titel": "Verstärkung im Straßenbau & GaLa-Bau",
     "fakten": ["Waltrop und Umgebung"]},
]

# ---------------------------------------------------------------- Leistungen
SERVICES = [
    {"slug": "abbruch", "km": "0", "kurz": "Abbruch", "titel": "Abbruch",
     "anlass": "Gebäude oder Anbau muss weg?",
     "lead": "Wir reißen ab, trennen und entsorgen, was anfällt, und verfüllen die Baugrube. Danach ist die Fläche frei für das, was kommt.",
     "teaser": "Gebäudeabbruch, Trennung und Entsorgung, Verfüllung der Baugrube.",
     "items": [("Abbruch von Gebäuden", "Vom Anbau bis zum ganzen Haus."),
               ("Trennung und Entsorgung aller anfallenden Stoffe", "Was beim Abbruch anfällt, wird getrennt und entsorgt."),
               ("Verfüllung von Baugruben", "Die Fläche bleibt nicht als Loch zurück.")],
     "slot": "Foto: Abbruch folgt"},
    {"slug": "erdbau-kanal", "km": "1", "kurz": "Erdbau & Kanal", "titel": "Erdbau, Gründung & Kanalanschluss",
     "anlass": "Baugrube, Fundament oder Kanalanschluss steht an?",
     "lead": "Alles, was unter dem Haus und am Anschluss an die Kanalisation passiert: Aushub, Gründung, Wasserhaltung und Hausanschluss.",
     "teaser": "Baugrube, Gründung, Grundwasserabsenkung und Hausanschluss an die Kanalisation.",
     "items": [("Baugrubenaushub & Verfüllung", "Aushub für Keller, Fundament oder Leitungen und anschließendes Verfüllen."),
               ("Gründungsarbeiten", "Das tragfähige Fundament, auf dem alles Weitere steht."),
               ("Grundwasserabsenkungen", "Hält die Baugrube trocken, wenn Grundwasser im Weg steht."),
               ("Hausanschlüsse an die Kanalisation", "Der Anschluss Ihres Hauses an den öffentlichen Kanal.")],
     "slot": "Foto: Baugrube folgt"},
    {"slug": "grabenlose-verlegung", "km": "2", "kurz": "Grabenlose Verlegung", "titel": "Grabenlose Verlegung & Glasfaser",
     "anlass": "Leitung verlegen, ohne alles aufzureißen?",
     "lead": "Bei der grabenlosen Verlegung wird die Leitung unterirdisch eingezogen. Einfahrt, Straße oder Garten müssen nicht auf ganzer Länge geöffnet werden.",
     "teaser": "Rohre und Leitungen unterirdisch verlegen, auch für Glasfaser und Versorgungsnetze.",
     "items": [("Grabenlose Rohrverlegung", "Einsatz mit der Anlage GRUNDOBORE 200S."),
               ("Glasfaserinfrastrukturen und Versorgungsnetze", "Leerrohre und Leitungen für Netze und Anschlüsse.")],
     "slot": "Foto: Bohrung folgt"},
    {"slug": "strassen-wegebau", "km": "3", "kurz": "Straßen- & Wegebau", "titel": "Straßen- & Wegebau",
     "anlass": "Zufahrt, Weg oder Überfahrt gebraucht?",
     "lead": "Vom Weg auf dem Grundstück bis zur Straße: Wir bauen, was befahren und begangen wird.",
     "teaser": "Straßen, Wege, Gehwegabsenkungen und Überfahrten.",
     "items": [("Straßen und Wegebau", "Tragschicht bis Oberfläche."),
               ("Gehwegabsenkungen / Überfahrten", "Damit Sie mit dem Fahrzeug auf das Grundstück kommen.")],
     "slot": "Foto: Straßenbau folgt"},
    {"slug": "garten-landschaftsbau", "km": "4", "kurz": "Garten & Landschaft", "titel": "Garten- & Landschaftsbau",
     "anlass": "Der Garten soll mehr können?",
     "lead": "Planung und Bau rund um Haus und Garten: Terrasse, Teich, Zaun und die Gestaltung insgesamt.",
     "teaser": "Terrassen, Teiche und Schwimmteiche, Poolbau, Zaunbau, Gartengestaltung.",
     "items": [("Terrassen", ""), ("Teiche / Schwimmteiche / Poolbau", ""),
               ("Gartengestaltung allgemein", ""), ("Zaunbau", "")],
     "slot": "Foto: Garten folgt"},
    {"slug": "pflege-winterdienst", "km": "5", "kurz": "Pflege & Winterdienst", "titel": "Pflege & Winterdienst",
     "anlass": "Grünanlage pflegen, Winter räumen?",
     "lead": "Damit gebaute Flächen gepflegt bleiben und im Winter begehbar sind.",
     "teaser": "Pflege und Unterhaltung von Grünanlagen, Winterdienst.",
     "items": [("Pflege und Unterhaltung Ihrer Grünanlagen", ""), ("Winterdienst", "")],
     "slot": "Foto: Pflege folgt"},
]
SVC = {s["slug"]: s for s in SERVICES}

# ---------------------------------------------------------------- Helfer
e = html.escape


def open_(label="Angabe folgt"):
    """Sichtbarer Platzhalter in der Vorschau, im Live-Build unsichtbar."""
    return "" if LIVE else '<span class="open" title="Noch nicht bestätigt">%s</span>' % e(label)


ARROW = '<svg class="arr" viewBox="0 0 28 22" fill="none" aria-hidden="true"><path d="M0 11h24M15 2l9 9-9 9" stroke="currentColor" stroke-width="3.2" stroke-linecap="square"/></svg>'
BIGARROW = '<svg viewBox="0 0 40 40" fill="none" aria-hidden="true"><path d="M4 20h30M21 6l14 14-14 14" stroke="currentColor" stroke-width="5" stroke-linecap="square"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>'
CAMERA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 7h4l2-3h6l2 3h4v13H3z"/><circle cx="12" cy="13" r="4"/></svg>'
SEAL = '<svg viewBox="0 0 40 40" fill="none" aria-hidden="true"><circle cx="20" cy="20" r="17" stroke="currentColor" stroke-width="3"/><path d="M12 20.5l6 6 11-12" stroke="currentColor" stroke-width="3.5" stroke-linecap="square"/></svg>'


def photo(label, cls="", tag=None):
    t = '<span class="tag">%s</span>' % e(tag) if tag else ""
    return ('<div class="photo %s" role="img" aria-label="%s"><div class="ph">%s<span>%s</span></div>%s</div>'
            % (cls, e(label), CAMERA, e(label), t))


def tel_link(num_link, label, cls=""):
    return '<a class="%s" href="tel:%s">%s</a>' % (cls, num_link, e(label))


def head(title, desc, path, ld=None, noindex=False):
    full = BASE + path
    ldx = '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False) if ld else ""
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(t)s</title>
<meta name="description" content="%(d)s">
%(r)s<link rel="canonical" href="%(u)s">
<meta property="og:type" content="website"><meta property="og:locale" content="de_DE">
<meta property="og:title" content="%(t)s"><meta property="og:description" content="%(d)s"><meta property="og:url" content="%(u)s">
<meta name="theme-color" content="#232527">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/barlow-condensed-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
%(ld)s
</head>
<body>
<a class="skip" href="#main">Zum Inhalt springen</a>
""" % {"t": e(title), "d": e(desc), "u": full, "r": robots, "ld": ldx}


NAV = [("/leistungen/", "Leistungen"), ("/ueber-uns/", "Über uns"), ("/karriere/", "Karriere"), ("/kontakt/", "Kontakt")]


def header(active=""):
    links = "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if active == h else "", t) for h, t in NAV)
    mob = "".join('<a href="%s"%s>%s</a>' % (h, ' class="hl"' if h == "/karriere/" else "", t) for h, t in NAV)
    return """<header class="site-header">
<div class="wrap">
<a class="brand" href="/" aria-label="Schwerdt-Bau, Startseite"><b>Schwerdt-Bau</b><small>Meisterbetrieb · Waltrop</small></a>
<nav class="nav" aria-label="Hauptnavigation">%s</nav>
<div class="hdr-cta"><a class="btn btn-y btn-sm" href="/anfrage/">Anfrage %s</a></div>
<button class="burger" aria-label="Menü" aria-expanded="false" aria-controls="mobile-nav"><span></span></button>
</div>
<nav id="mobile-nav" class="mobile-nav" aria-label="Mobile Navigation">%s<a href="/anfrage/" class="hl">Anfrage stellen</a></nav>
</header>
<main id="main">
""" % (links, ARROW, mob)


def footer(call=("Anfrage", "/anfrage/")):
    svc = "".join('<li><a href="/leistungen/%s/">%s</a></li>' % (s["slug"], e(s["kurz"])) for s in SERVICES)
    return """</main>
<footer class="site-footer">
<div class="wrap">
<div class="foot">
<div><div class="brand" style="margin-bottom:1rem"><b style="color:#fff">Schwerdt-Bau</b><small>Straßenbauermeister %(owner)s</small></div>
<p>%(street)s<br>%(city)s</p>
<p><a href="tel:%(tm)s">%(tml)s</a><br><a href="mailto:%(mail)s">%(mail)s</a></p></div>
<div><h4>Leistungen</h4><ul>%(svc)s</ul></div>
<div><h4>Betrieb</h4><ul><li><a href="/ueber-uns/">Über uns</a></li><li><a href="/karriere/">Karriere</a></li><li><a href="/anfrage/">Anfrage</a></li><li><a href="/kontakt/">Kontakt</a></li></ul></div>
<div><h4>Rechtliches</h4><ul><li><a href="/impressum/">Impressum</a></li><li><a href="/datenschutz/">Datenschutz</a></li></ul></div>
</div>
<div class="legal"><span>© 2026 Schwerdt-Bau, Waltrop</span><span>USt-IdNr. DE230072649</span></div>
</div>
</footer>
<nav class="callbar" aria-label="Schnellkontakt"><a href="tel:%(tm)s">%(phone)s Anrufen</a><a href="%(ch)s">%(cl)s</a></nav>
<script src="/assets/app.js" defer></script>
</body>
</html>
""" % {"owner": OWNER, "street": STREET, "city": CITY, "tm": TEL_M_LINK, "tml": TEL_M, "mail": MAIL,
       "svc": svc, "phone": PHONE, "cl": call[0], "ch": call[1]}


def cta_strip(text="Gern erstellen wir Ihnen ein individuelles Angebot.", href="/anfrage/", label="Anfrage stellen"):
    return ('<section class="cta-strip"><div class="wrap"><h2>%s</h2>'
            '<div style="display:flex;gap:.8rem;flex-wrap:wrap"><a class="btn btn-d" href="%s">%s %s</a>'
            '<a class="btn btn-w" style="color:var(--ink);border-color:var(--ink)" href="tel:%s">%s</a></div></div></section>'
            % (e(text), href, e(label), ARROW, TEL_M_LINK, TEL_M))


def write(path, content):
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)


def page_hero(crumbs, h1, lead=""):
    c = " / ".join(('<a href="%s">%s</a>' % (h, t)) if h else t for h, t in crumbs)
    l = '<p class="lead">%s</p>' % e(lead) if lead else ""
    return ('<section class="page-hero"><div class="wrap"><div class="crumbs">%s</div><h1>%s</h1>%s</div></section>'
            % (c, e(h1), l))


LD_BUSINESS = {
    "@context": "https://schema.org", "@type": "GeneralContractor", "name": NAME, "url": BASE + "/",
    "founder": {"@type": "Person", "name": OWNER, "jobTitle": "Straßenbauermeister"},
    "telephone": "+49 152 33732885", "email": MAIL,
    "address": {"@type": "PostalAddress", "streetAddress": STREET, "postalCode": "45731",
                "addressLocality": "Waltrop", "addressCountry": "DE"},
    "vatID": "DE230072649",
    "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["titel"]}} for s in SERVICES],
}

# ---------------------------------------------------------------- Seiten


def build_home():
    stops = ""
    for s in SERVICES:
        stops += ('<li class="stop rv"><span class="km">km<b>%s</b></span><a href="/leistungen/%s/">'
                  '<div><h3>%s</h3><p>%s</p></div><span class="go">Ansehen %s</span></a></li>'
                  % (s["km"], s["slug"], e(s["kurz"]), e(s["teaser"]), ARROW))

    proj = ""
    if PROJECTS:
        p = PROJECTS[0]
        proj = ('<section class="sec paper"><div class="wrap"><div class="sec-head"><span class="eyebrow">Gebaut</span>'
                '<h2>Ein Projekt im Detail</h2></div><div class="showcase rv"><div>%s</div><div><div class="meta"><span>%s</span><span>%s</span></div>'
                '<h3>%s</h3><p>%s</p><a class="btn btn-d" href="/projekte/%s/">Zum Projekt %s</a></div></div></div></section>'
                % (photo(p["titel"], "wide"), e(p["ort"]), e(p["jahr"]), e(p["titel"]), e(p["text"]), p["slug"], ARROW))

    body = head("Schwerdt-Bau Waltrop · Abbruch, Tiefbau, Straßenbau & Gartenbau vom Meisterbetrieb",
                "Schwerdt-Bau aus Waltrop: Abbruch, Erdbau und Kanalanschluss, grabenlose Verlegung, Straßen- und Wegebau sowie Garten- und Landschaftsbau. Straßenbauermeister Udo Schwerdt.",
                "/", LD_BUSINESS) + header()
    body += """
<section class="hero">
<div class="wrap">
<span class="kicker">Straßenbauermeister · Waltrop</span>
<h1><span class="ln">Vom Abriss bis zur Einfahrt.</span> <em class="ln">Aus einer Hand.</em> <span class="ln">Mit Meisterbrief.</span></h1>
<p class="lead">Schwerdt-Bau macht Abbruch, Tiefbau, Straßenbau sowie Garten- und Landschaftsbau. Ein Betrieb, ein Ansprechpartner: Udo Schwerdt.</p>
<div class="hero-signs">
<a class="sign sign-y" href="/anfrage/"><span>Auftrag anfragen<small>Kurze Anfrage, wir melden uns.</small></span>%(big)s</a>
<a class="sign sign-line" href="/karriere/"><span>Bei uns arbeiten<small>Wir suchen Verstärkung.</small></span>%(big)s</a>
</div>
<div class="hero-meta"><span>Straßenbauermeister, Handwerkskammer Münster</span><span>Sitz in Waltrop</span><a href="tel:%(tm)s">%(tml)s</a></div>
</div>
<div class="edge"></div><div class="road" aria-hidden="true"></div>
</section>

<section class="sec" id="leistungen">
<div class="wrap">
<div class="sec-head rv"><span class="eyebrow">Die Strecke über Ihr Grundstück</span>
<h2>Was auf, unter und um Ihr Grundstück passiert</h2>
<p>Die Leistungen folgen der Reihenfolge einer echten Baustelle: erst weg, dann runter, dann an die Leitungen, dann drüber und zuletzt drumherum.</p></div>
<ol class="strecke">%(stops)s</ol>
</div>
</section>
%(proj)s
<section class="sec dark" id="meister">
<div class="wrap meister">
<div class="rv">%(foto)s</div>
<div class="rv">
<span class="eyebrow">Der Betrieb</span>
<h2>Der Meister steht hinter dem Betrieb</h2>
<div class="badge on-light">%(seal)s<div><b>Straßenbauermeister</b><small>Handwerkskammer Münster</small></div></div>
<p>Udo Schwerdt führt Schwerdt-Bau selbst. Die Mobilnummer auf dieser Seite ist seine.</p>
<p>%(o1)s</p>
<a class="btn btn-y" href="/ueber-uns/">Mehr über den Betrieb %(arr)s</a>
</div>
</div>
</section>

<section class="sec" id="ablauf">
<div class="wrap">
<div class="sec-head rv"><span class="eyebrow">So läuft ein Auftrag</span><h2>In vier Schritten zum fertigen Ergebnis</h2></div>
<div class="dark" style="background:none"><ol class="steps rv">
<li><h3>Anfrage</h3><p>Anrufen oder kurz das Formular ausfüllen.</p></li>
<li><h3>Besichtigung %(o2)s</h3><p>Wir schauen uns vor Ort an, was gebraucht wird.</p></li>
<li><h3>Angebot</h3><p>Sie erhalten ein individuelles Angebot.</p></li>
<li><h3>Ausführung</h3><p>Wir bauen.</p></li>
</ol></div>
<p style="margin-top:1.6rem"><a class="btn btn-d" href="/anfrage/">Anfrage stellen %(arr)s</a></p>
</div>
</section>

<section class="job-band" id="karriere">
<div class="wrap">
<div class="rv"><span class="eyebrow">Für Handwerker</span><h2>Wir suchen Verstärkung im Team.</h2>
<p>Straßenbau und GaLa-Bau, in Waltrop und Umgebung. Bewerben dauert eine Minute, ohne Lebenslauf und ohne Anschreiben.</p></div>
<div class="rv" style="display:grid;gap:.8rem">
<a class="sign sign-y" href="/karriere/bewerben/"><span>Jetzt bewerben<small>In 60 Sekunden, mobil.</small></span>%(big)s</a>
<a class="btn btn-d" href="/karriere/" style="justify-content:center">Das erwartet dich %(arr)s</a></div>
</div>
</section>

<section class="sec dark" id="kontakt">
<div class="wrap contact-grid">
<div class="rv"><span class="eyebrow">Kontakt</span><h2>Gern erstellen wir Ihnen ein individuelles Angebot.</h2>
<a class="big-tel" href="tel:%(tm)s">%(tml)s</a>
<p style="margin-top:.8rem"><a href="mailto:%(mail)s" style="color:#fff">%(mail)s</a></p>
<p>%(street)s, %(city)s</p></div>
<div class="rv"><p style="color:var(--concrete)">Einsatzgebiet</p>
<ul class="places"><li>Waltrop</li></ul><p style="margin-top:.8rem">%(o3)s</p>
<p style="margin-top:1.4rem"><a class="btn btn-y" href="/anfrage/">Anfrage stellen %(arr)s</a></p></div>
</div>
</section>
""" % {"big": BIGARROW, "arr": ARROW, "tm": TEL_M_LINK, "tml": TEL_M, "mail": MAIL, "street": STREET, "city": CITY,
       "stops": stops, "proj": proj, "seal": SEAL, "foto": photo("Foto: Udo Schwerdt folgt", "tall", "Waltrop"),
       "o1": open_("Gründungsjahr, Team, Maschinen"), "o2": open_("zu bestätigen"), "o3": open_("Einsatzradius folgt")}
    body += footer()
    write("/", body)
    # write() legt index.html in site/ ab; "/" ist Root
    return


def build_services():
    # Übersicht
    cards = ""
    for s in SERVICES:
        cards += ('<li class="stop rv"><span class="km">km<b>%s</b></span><a href="/leistungen/%s/">'
                  '<div><h3>%s</h3><p>%s</p></div><span class="go">Ansehen %s</span></a></li>'
                  % (s["km"], s["slug"], e(s["titel"]), e(s["teaser"]), ARROW))
    b = head("Leistungen · Schwerdt-Bau Waltrop", "Abbruch, Erdbau, Kanalanschluss, grabenlose Verlegung, Straßenbau, Garten- und Landschaftsbau, Pflege und Winterdienst vom Meisterbetrieb Schwerdt-Bau.", "/leistungen/") + header("/leistungen/")
    b += page_hero([("/", "Start"), (None, "Leistungen")], "Von der Baugrube bis zum Garten",
                   "Sechs Leistungsbereiche in der Reihenfolge, in der sie auf einem Grundstück gebraucht werden.")
    b += '<section class="sec"><div class="wrap"><ol class="strecke">%s</ol></div></section>' % cards
    b += cta_strip() + footer()
    write("/leistungen/", b)

    for i, s in enumerate(SERVICES):
        items = "".join('<li><span>%s%s</span></li>' % (e(t), ("<small>%s</small>" % e(d)) if d else "") for t, d in s["items"])
        nav = "".join('<li><a href="/leistungen/%s/"%s>%s</a></li>' % (x["slug"], ' aria-current="page"' if x is s else "", e(x["kurz"])) for x in SERVICES)
        related = [p for p in PROJECTS if p["leistung"] == s["slug"]]
        projhtml = ""
        if related:
            projhtml = "<h2 style='margin-top:3rem'>Projekte</h2>" + "".join(
                '<p><a href="/projekte/%s/">%s, %s %s</a></p>' % (p["slug"], e(p["titel"]), e(p["ort"]), e(p["jahr"])) for p in related)
        b = head("%s in Waltrop · Schwerdt-Bau" % s["titel"], "%s %s" % (s["anlass"], s["lead"]), "/leistungen/%s/" % s["slug"]) + header("/leistungen/")
        b += page_hero([("/", "Start"), ("/leistungen/", "Leistungen"), (None, s["kurz"])], s["anlass"], s["lead"])
        b += """<section class="sec"><div class="wrap two">
<div class="rv"><span class="eyebrow">Was wir konkret machen</span><h2>%(t)s</h2>
<ul class="checklist">%(items)s</ul>
<p>Welche Leistung genau gebraucht wird, klären wir gern im Gespräch. Die Liste ist nicht abschließend.</p>
<p style="display:flex;gap:.8rem;flex-wrap:wrap"><a class="btn btn-y" href="/anfrage/?leistung=%(slug)s">Dafür anfragen %(arr)s</a><a class="btn btn-d" href="tel:%(tm)s">%(tml)s</a></p></div>
<div class="rv">%(foto)s%(proj)s</div>
</div></section>
<section class="sec paper"><div class="wrap"><span class="eyebrow">Weitere Leistungen</span><ul class="svc-nav on-light" style="margin-top:.8rem">%(nav)s</ul></div></section>
""" % {"t": e(s["titel"]), "items": items, "slug": s["slug"], "arr": ARROW, "tm": TEL_M_LINK, "tml": TEL_M,
       "foto": photo(s["slot"], "", "Waltrop"), "proj": projhtml, "nav": nav}
        b += cta_strip() + footer()
        write("/leistungen/%s/" % s["slug"], b)


def build_about():
    b = head("Über uns · Schwerdt-Bau Waltrop", "Schwerdt-Bau aus Waltrop wird von Straßenbauermeister Udo Schwerdt geführt.", "/ueber-uns/") + header("/ueber-uns/")
    b += page_hero([("/", "Start"), (None, "Über uns")], "Ein Meisterbetrieb aus Waltrop",
                   "Schwerdt-Bau ist ein Handwerksbetrieb für Tiefbau, Straßenbau sowie Garten- und Landschaftsbau.")
    b += """<section class="sec"><div class="wrap two">
<div class="rv">%(foto)s</div>
<div class="rv"><span class="eyebrow">Der Inhaber</span><h2>Udo Schwerdt</h2>
<div class="badge on-light">%(seal)s<div><b>Straßenbauermeister</b><small>Handwerkskammer Münster</small></div></div>
<p>Udo Schwerdt führt Schwerdt-Bau mit Sitz in Waltrop. Der Betrieb deckt Abbruch, Erdbau, Kanalanschlüsse, grabenlose Verlegung, Straßen- und Wegebau sowie Garten- und Landschaftsbau ab.</p>
<p>%(o1)s</p>
<p style="display:flex;gap:.8rem;flex-wrap:wrap"><a class="btn btn-y" href="/anfrage/">Anfrage stellen %(arr)s</a><a class="btn btn-d" href="tel:%(tm)s">%(tml)s</a></p></div>
</div></section>
<section class="sec paper"><div class="wrap">
<div class="sec-head rv"><span class="eyebrow">Team und Technik</span><h2>Die Leute und die Maschinen</h2></div>
<div class="cards rv on-light">
<div class="card"><h3>Das Team</h3><p>%(o2)s</p></div>
<div class="card"><h3>Maschinen und Geräte</h3><p>%(o3)s</p></div>
</div></div></section>""" % {"foto": photo("Foto: Udo Schwerdt folgt", "tall", "Waltrop"), "seal": SEAL, "arr": ARROW,
                              "tm": TEL_M_LINK, "tml": TEL_M,
                              "o1": open_("Gründungsjahr und Werdegang folgen"), "o2": open_("Teamvorstellung folgt"),
                              "o3": open_("Maschinenliste folgt")}
    b += cta_strip() + footer()
    write("/ueber-uns/", b)


def build_career():
    jobs = "".join(
        '<a class="job" href="/karriere/bewerben/?stelle=%s"><div><h3>%s</h3><div class="facts"><span>%s</span><span>Vollzeit/Teilzeit %s</span><span>Lohn %s</span></div></div>'
        '<span class="btn btn-y btn-sm">Bewerben %s</span></a>' % (j["slug"], e(j["titel"]), e(" · ".join(j["fakten"])), open_(), open_(), ARROW)
        for j in JOBS)
    rows = [("Arbeitszeit", "Beginn und Ende"), ("Lohn", "Stundenlohn oder Gehalt"), ("Anfahrt", "Wie du zur Baustelle kommst"),
            ("Kleidung & Werkzeug", "Wer stellt was"), ("Urlaub", "Urlaubstage"), ("Schlechtwetter", "Was bei Frost und Regen gilt"),
            ("Weiterbildung", "Führerschein, Maschinenschein")]
    table = "".join('<tr><th scope="row">%s</th><td>%s %s</td></tr>' % (e(a), e(b_), open_()) for a, b_ in rows)
    b = head("Karriere im Straßenbau & GaLa-Bau in Waltrop · Schwerdt-Bau", "Schwerdt-Bau sucht Verstärkung im Straßenbau und GaLa-Bau in Waltrop. Bewerbung in 60 Sekunden, ohne Lebenslauf.", "/karriere/") + header("/karriere/")
    b += """
<section class="hero" style="padding-bottom:5.5rem"><div class="wrap">
<span class="kicker">Karriere · Waltrop</span>
<h1>Du kannst <em>Straße, Graben oder Garten?</em> Wir suchen Verstärkung.</h1>
<p class="lead">Bewerben dauert eine Minute. Kein Anschreiben, kein Lebenslauf, kein Login. Udo Schwerdt meldet sich bei dir.</p>
<div class="hero-signs"><a class="sign sign-y" href="/karriere/bewerben/"><span>Jetzt bewerben<small>In 60 Sekunden, mobil.</small></span>%(big)s</a>
<a class="sign sign-line" href="tel:%(tm)s"><span>Lieber anrufen<small>%(tml)s</small></span>%(big)s</a></div>
</div><div class="edge"></div><div class="road" aria-hidden="true"></div></section>

<section class="sec"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Offene Stellen</span><h2>Was wir suchen</h2></div>
<div class="jobs rv on-light">%(jobs)s</div>
<p style="margin-top:1.2rem">Deine Stelle ist nicht dabei? Melde dich trotzdem: <a href="/karriere/bewerben/">Initiativ bewerben</a>.</p></div></section>

<section class="sec dark"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Klartext</span><h2>Was du wissen willst, bevor du anrufst</h2>
<p>Hier stehen Lohn und Bedingungen offen. Ohne Floskeln.</p></div>
<table class="klartext rv"><tbody>%(table)s</tbody></table></div></section>

<section class="sec"><div class="wrap two">
<div class="rv"><span class="eyebrow">Der Chef</span><h2>Udo Schwerdt</h2>
<p>Straßenbauermeister und Inhaber. Bewerbungen landen direkt bei ihm.</p><p>%(o1)s</p></div>
<div class="rv">%(foto)s</div></div></section>

<section class="sec paper"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Einblicke</span><h2>Ein Tag bei uns</h2><p>%(o2)s</p></div>
<div class="people rv on-light">%(p1)s%(p2)s%(p3)s</div></div></section>
""" % {"big": BIGARROW, "tm": TEL_M_LINK, "tml": TEL_M, "jobs": jobs, "table": table,
       "o1": open_("Text von Udo folgt"), "o2": open_("Ablauf und Fotos folgen"), "foto": photo("Foto: Team auf der Baustelle folgt", "", "Waltrop"),
       "p1": photo("Foto: Morgens", "", None), "p2": photo("Foto: Auf der Baustelle", "", None), "p3": photo("Foto: Feierabend", "", None)}
    b += cta_strip("Klingt gut? Dann schreib uns.", "/karriere/bewerben/", "Jetzt bewerben") + footer(("Bewerben", "/karriere/bewerben/"))
    write("/karriere/", b)

    # Bewerbung
    job_opts = ''.join('<label class="opt"><input type="radio" name="stelle" value="%s" required data-label="Stelle"><span>%s</span></label>' % (j["slug"], e(j["titel"])) for j in JOBS)
    job_opts += '<label class="opt"><input type="radio" name="stelle" value="initiativ" data-label="Stelle"><span>Initiativ, ich schreibe einfach mal</span></label>'
    b = head("Bewerben in 60 Sekunden · Schwerdt-Bau", "Kurzbewerbung bei Schwerdt-Bau in Waltrop: ohne Lebenslauf, ohne Anschreiben, in einer Minute.", "/karriere/bewerben/") + header("/karriere/")
    b += page_hero([("/", "Start"), ("/karriere/", "Karriere"), (None, "Bewerben")], "Bewerben in 60 Sekunden", "Drei kurze Schritte. Du brauchst nur dein Handy.")
    b += """<section class="sec"><div class="wrap two">
<div class="rv"><form class="form" data-steps data-done="done" data-mail="%(mail)s" data-subject="Bewerbung über die Website" data-endpoint="%(ep)s" novalidate>
<div class="progress" aria-hidden="true"><i></i><i></i><i></i></div>
<fieldset class="fstep"><legend>Was willst du machen?</legend><div class="opts" data-auto>%(jobopts)s</div></fieldset>
<fieldset class="fstep"><legend>Was bringst du mit?</legend><p style="color:var(--muted)">Alles optional. Wähle, was zutrifft.</p>
<div class="opts cols">
<label class="opt chk"><input type="checkbox" name="mit" value="Ausbildung im Bau" data-label="Mitbringt"><span>Ausbildung im Bau</span></label>
<label class="opt chk"><input type="checkbox" name="mit" value="Führerschein B" data-label="Mitbringt"><span>Führerschein B</span></label>
<label class="opt chk"><input type="checkbox" name="mit" value="Führerschein C/CE" data-label="Mitbringt"><span>Führerschein C/CE</span></label>
<label class="opt chk"><input type="checkbox" name="mit" value="Baumaschinen-Erfahrung" data-label="Mitbringt"><span>Baumaschinen-Erfahrung</span></label>
<label class="opt chk"><input type="checkbox" name="mit" value="Quereinsteiger" data-label="Mitbringt"><span>Quereinsteiger</span></label>
<label class="opt chk"><input type="checkbox" name="mit" value="Helfer, motiviert" data-label="Mitbringt"><span>Helfer, motiviert</span></label></div>
<div class="field" style="margin-top:1.2rem"><label for="kurz">Noch was? (optional)</label><textarea id="kurz" name="kurz" data-label="Hinweis" placeholder="Zum Beispiel: Jahre Erfahrung, Ort, ab wann"></textarea></div></fieldset>
<fieldset class="fstep"><legend>Wie erreicht dich Udo?</legend>
<div class="field"><label for="name">Name</label><input id="name" name="name" autocomplete="name" required data-label="Name" data-msg="Wie heißt du?"></div>
<div class="field"><label for="tel">Handynummer</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required data-label="Telefon" data-msg="Unter welcher Nummer erreicht dich Udo?"></div>
<div class="field"><label for="rueck">Wann passt ein Anruf?</label><select id="rueck" name="rueck" data-label="Rückruf"><option value="egal">Egal</option><option>Morgens</option><option>Mittags</option><option>Abends</option></select></div>
<label class="check"><input type="checkbox" required data-msg="Bitte stimme der Verarbeitung deiner Daten zu."><span>Ich bin einverstanden, dass meine Angaben zur Bearbeitung der Bewerbung verwendet werden. <a href="/datenschutz/">Datenschutz</a></span></label></fieldset>
<p class="f-err" role="alert"></p>
<div class="f-nav"><button type="button" class="btn btn-d" data-back>Zurück</button><button type="button" class="btn btn-y" data-next>Weiter %(arr)s</button><button type="submit" class="btn btn-y" data-send>Bewerbung abschicken %(arr)s</button></div>
</form>
<div id="done" class="form done"><h2>Fast geschafft</h2><p>Falls sich dein E-Mail-Programm geöffnet hat, tippe dort noch auf <b>Senden</b>.</p><p>Schneller geht es per Anruf: <a href="tel:%(tm)s"><b>%(tml)s</b></a></p></div></div>
<div class="rv"><div class="note"><b>Lieber direkt sprechen?</b><br>Ruf einfach an: <a href="tel:%(tm)s">%(tml)s</a>. Udo Schwerdt ist Straßenbauermeister und Inhaber.</div></div>
</div></section>""" % {"mail": MAIL, "ep": FORM_ENDPOINT, "jobopts": job_opts, "arr": ARROW, "tm": TEL_M_LINK, "tml": TEL_M}
    b += footer(("Anfrage", "/anfrage/"))
    write("/karriere/bewerben/", b)


def build_inquiry():
    opts = "".join('<label class="opt"><input type="radio" name="leistung" value="%s" required data-label="Leistung"><span>%s</span></label>' % (s["slug"], e(s["titel"])) for s in SERVICES)
    opts += '<label class="opt"><input type="radio" name="leistung" value="unklar" data-label="Leistung"><span>Weiß ich noch nicht</span></label>'
    b = head("Anfrage stellen · Schwerdt-Bau Waltrop", "Projekt anfragen bei Schwerdt-Bau: in vier kurzen Schritten, mit Rückruf von Straßenbauermeister Udo Schwerdt.", "/anfrage/") + header()
    b += page_hero([("/", "Start"), (None, "Anfrage")], "Projekt anfragen", "Vier kurze Schritte. Pflicht sind nur Leistung, Ort, Name und Telefonnummer.")
    b += """<section class="sec"><div class="wrap two">
<div class="rv"><form class="form" data-steps data-done="done" data-mail="%(mail)s" data-subject="Anfrage über die Website" data-endpoint="%(ep)s" novalidate>
<div class="progress" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
<fieldset class="fstep"><legend>Worum geht es?</legend><div class="opts" data-auto>%(opts)s</div></fieldset>
<fieldset class="fstep"><legend>Wo ist das Projekt?</legend>
<div class="field"><label for="ort">Ort oder PLZ</label><input id="ort" name="ort" required data-label="Ort" data-msg="Bitte Ort oder PLZ angeben." autocomplete="postal-code"><p class="hint">So sehen wir sofort, ob es in unser Einsatzgebiet passt.</p></div>
<div class="field"><label for="beschr">Kurz beschrieben (optional)</label><textarea id="beschr" name="beschr" data-label="Beschreibung" placeholder="Zum Beispiel: Kanalanschluss für Einfamilienhaus, Garage abreißen …"></textarea><p class="hint">Fotos oder Pläne können Sie uns gern per E-Mail nachreichen.</p></div></fieldset>
<fieldset class="fstep"><legend>Wann soll es losgehen?</legend><div class="opts" data-auto>
<label class="opt"><input type="radio" name="wann" value="So schnell wie möglich" required data-label="Zeitraum"><span>So schnell wie möglich</span></label>
<label class="opt"><input type="radio" name="wann" value="In 1 bis 3 Monaten" data-label="Zeitraum"><span>In 1 bis 3 Monaten</span></label>
<label class="opt"><input type="radio" name="wann" value="Später" data-label="Zeitraum"><span>Später</span></label>
<label class="opt"><input type="radio" name="wann" value="Noch offen" data-label="Zeitraum"><span>Noch offen</span></label></div></fieldset>
<fieldset class="fstep"><legend>Wie erreichen wir Sie?</legend>
<div class="field"><label for="name">Name</label><input id="name" name="name" autocomplete="name" required data-label="Name" data-msg="Wie dürfen wir Sie ansprechen?"></div>
<div class="field"><label for="tel">Telefon</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required data-label="Telefon" data-msg="Unter welcher Nummer erreichen wir Sie?"></div>
<div class="field"><label for="mail">E-Mail (optional)</label><input id="mail" name="mail" type="email" autocomplete="email" data-label="E-Mail"></div>
<div class="field"><label for="rueck">Wann passt ein Rückruf?</label><select id="rueck" name="rueck" data-label="Rückruf"><option value="egal">Egal</option><option>Vormittags</option><option>Nachmittags</option></select></div>
<label class="check"><input type="checkbox" required data-msg="Bitte stimmen Sie der Verarbeitung Ihrer Daten zu."><span>Ich bin einverstanden, dass meine Angaben zur Bearbeitung meiner Anfrage verwendet werden. <a href="/datenschutz/">Datenschutz</a></span></label></fieldset>
<p class="f-err" role="alert"></p>
<div class="f-nav"><button type="button" class="btn btn-d" data-back>Zurück</button><button type="button" class="btn btn-y" data-next>Weiter %(arr)s</button><button type="submit" class="btn btn-y" data-send>Anfrage abschicken %(arr)s</button></div>
</form>
<div id="done" class="form done"><h2>Fast geschafft</h2><p>Falls sich Ihr E-Mail-Programm geöffnet hat, klicken Sie dort noch auf <b>Senden</b>.</p><p>Eilig? Rufen Sie direkt an: <a href="tel:%(tm)s"><b>%(tml)s</b></a></p></div></div>
<div class="rv"><div class="note"><b>Lieber direkt sprechen?</b><br>Rufen Sie Straßenbauermeister Udo Schwerdt an: <a href="tel:%(tm)s">%(tml)s</a>.</div></div>
</div></section>""" % {"mail": MAIL, "ep": FORM_ENDPOINT, "opts": opts, "arr": ARROW, "tm": TEL_M_LINK, "tml": TEL_M}
    b += footer()
    write("/anfrage/", b)


def build_contact():
    b = head("Kontakt · Schwerdt-Bau Waltrop", "Kontakt zu Schwerdt-Bau in Waltrop: Telefon, E-Mail und Anschrift von Straßenbauermeister Udo Schwerdt.", "/kontakt/") + header("/kontakt/")
    b += page_hero([("/", "Start"), (None, "Kontakt")], "Sofortkontakt", "Am schnellsten erreichen Sie uns telefonisch.")
    b += """<section class="sec"><div class="wrap"><div class="cards on-light rv">
<div class="card"><h3>Mobil</h3><p><a class="big-tel" style="color:var(--ink);font-size:2.4rem" href="tel:%(tm)s">%(tml)s</a></p><p>Udo Schwerdt</p></div>
<div class="card"><h3>Festnetz</h3><p><a class="big-tel" style="color:var(--ink);font-size:2.4rem" href="tel:%(tf)s">%(tfl)s</a></p></div>
<div class="card"><h3>E-Mail</h3><p><a href="mailto:%(mail)s">%(mail)s</a></p></div>
<div class="card"><h3>Anschrift</h3><p>Schwerdt-Bau<br>%(owner)s<br>%(street)s<br>%(city)s</p></div>
</div>
<p style="margin-top:2rem"><a class="btn btn-y" href="/anfrage/">Projekt anfragen %(arr)s</a> <a class="btn btn-d" href="/karriere/bewerben/">Bewerben %(arr)s</a></p></div></section>""" % {
        "tm": TEL_M_LINK, "tml": TEL_M, "tf": TEL_F_LINK, "tfl": TEL_F, "mail": MAIL, "owner": OWNER, "street": STREET, "city": CITY, "arr": ARROW}
    b += footer()
    write("/kontakt/", b)


def build_legal():
    b = head("Impressum · Schwerdt-Bau", "Impressum von Schwerdt-Bau, Waltrop.", "/impressum/", noindex=True) + header()
    b += page_hero([("/", "Start"), (None, "Impressum")], "Impressum")
    b += """<section class="sec"><div class="wrap prose">
<h2>Angaben gemäß § 5 DDG</h2>
<p>%(owner)s<br>%(street)s<br>%(city)s</p>
<h2>Kontakt</h2>
<p>Telefon: %(tf)s<br>Mobil: %(tm)s<br>E-Mail: %(mail)s</p>
<h2>Umsatzsteuer-ID</h2>
<p>Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz: DE230072649</p>
<h2>Berufsbezeichnung und berufsrechtliche Regelungen</h2>
<p>Berufsbezeichnung: Straßenbauermeister<br>Verliehen in: Deutschland<br>Zuständige Kammer: Handwerkskammer Münster, Bismarckallee 1, 48151 Münster</p>
<p>Es gelten die Regelungen der Handwerksordnung, einsehbar unter <a href="https://www.gesetze-im-internet.de/hwo/">gesetze-im-internet.de/hwo</a>.</p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
%(note)s
</div></section>""" % {"owner": OWNER, "street": STREET, "city": CITY, "tf": TEL_F, "tm": TEL_M, "mail": MAIL,
                      "note": "" if LIVE else '<div class="note">Vorschau-Hinweis: Angaben aus dem bisherigen Impressum übernommen. § 5 DDG ersetzt den früheren § 5 TMG; der EU-Link zur OS-Plattform entfällt, da die Plattform eingestellt wurde. Bitte vor Livegang rechtlich prüfen lassen.</div>'}
    b += footer()
    write("/impressum/", b)

    b = head("Datenschutz · Schwerdt-Bau", "Datenschutzerklärung von Schwerdt-Bau, Waltrop.", "/datenschutz/", noindex=True) + header()
    b += page_hero([("/", "Start"), (None, "Datenschutz")], "Datenschutzerklärung")
    b += """<section class="sec"><div class="wrap prose">
%(note)s
<h2>Verantwortlicher</h2><p>%(owner)s, %(street)s, %(city)s<br>E-Mail: %(mail)s · Telefon: %(tm)s</p>
<h2>Hosting und Server-Logfiles</h2><p>%(o1)s</p>
<h2>Anfrage- und Bewerbungsformular</h2>
<p>Wenn Sie uns über das Anfrage- oder Bewerbungsformular schreiben, verarbeiten wir die von Ihnen eingegebenen Angaben (zum Beispiel Name, Telefonnummer, Ort, Beschreibung), um Ihre Anfrage oder Bewerbung zu bearbeiten und Sie zurückzurufen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (vorvertragliche Maßnahmen) und für Bewerbungen § 26 BDSG. Die Daten werden nicht weitergegeben und gelöscht, sobald sie für den Zweck nicht mehr erforderlich sind.</p>
<h2>Schriften</h2><p>Die Schriften dieser Website werden von unserem eigenen Server geladen. Es findet keine Verbindung zu Google Fonts statt.</p>
<h2>Cookies und Tracking</h2><p>Diese Website setzt keine Cookies und verwendet keine Analyse- oder Werbedienste. %(o2)s</p>
<h2>Ihre Rechte</h2><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Außerdem können Sie sich bei einer Datenschutz-Aufsichtsbehörde beschweren (in Nordrhein-Westfalen: Landesbeauftragte für Datenschutz und Informationsfreiheit NRW).</p>
</div></section>""" % {"owner": OWNER, "street": STREET, "city": CITY, "mail": MAIL, "tm": TEL_M,
                      "o1": open_("Hosting-Anbieter und Logfiles eintragen") if not LIVE else "",
                      "o2": open_("Prüfen, falls Karten, Videos oder Statistik ergänzt werden") if not LIVE else "",
                      "note": "" if LIVE else '<div class="note"><b>Entwurf.</b> Dieser Text ist ein Gerüst und muss vor Livegang rechtlich geprüft und um Hosting-Angaben ergänzt werden.</div>'}
    b += footer()
    write("/datenschutz/", b)


def build_projects():
    if not PROJECTS:
        return
    cards = "".join('<a class="job" href="/projekte/%s/"><div><h3>%s</h3><div class="facts"><span>%s</span><span>%s</span></div></div><span class="btn btn-y btn-sm">Ansehen %s</span></a>'
                    % (p["slug"], e(p["titel"]), e(p["ort"]), e(p["jahr"]), ARROW) for p in PROJECTS)
    b = head("Projekte · Schwerdt-Bau Waltrop", "Ausgeführte Projekte von Schwerdt-Bau.", "/projekte/") + header("/projekte/")
    b += page_hero([("/", "Start"), (None, "Projekte")], "Gebaut in Waltrop und Umgebung")
    b += '<section class="sec"><div class="wrap"><div class="jobs on-light">%s</div></div></section>' % cards
    b += cta_strip() + footer()
    write("/projekte/", b)
    for p in PROJECTS:
        imgs = "".join('<div class="photo wide"><img src="%s" alt="%s, %s" loading="lazy"></div>' % (i, e(p["titel"]), e(p["ort"])) for i in p.get("bilder", []))
        b = head("%s, %s · Schwerdt-Bau" % (p["titel"], p["ort"]), p["text"][:150], "/projekte/%s/" % p["slug"]) + header("/projekte/")
        b += page_hero([("/", "Start"), ("/projekte/", "Projekte"), (None, p["titel"])], p["titel"], "%s · %s" % (p["ort"], p["jahr"]))
        b += '<section class="sec"><div class="wrap prose"><p>%s</p></div><div class="wrap" style="display:grid;gap:1rem;margin-top:2rem">%s</div></section>' % (e(p["text"]), imgs)
        b += cta_strip() + footer()
        write("/projekte/%s/" % p["slug"], b)


def build_static():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    with open(os.path.join(OUT, "assets", "favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#232527"/><path d="M12 36h32M32 18l18 18-18 18" fill="none" stroke="#F2C200" stroke-width="8" stroke-linecap="square"/></svg>')
    urls = ["/", "/leistungen/", "/ueber-uns/", "/karriere/", "/karriere/bewerben/", "/anfrage/", "/kontakt/"]
    urls += ["/leistungen/%s/" % s["slug"] for s in SERVICES]
    if PROJECTS:
        urls += ["/projekte/"] + ["/projekte/%s/" % p["slug"] for p in PROJECTS]
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n'
                % "".join("<url><loc>%s%s</loc></url>\n" % (BASE, u) for u in urls))
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)
    # Weiterleitungen alter Google-Sites-Adressen (Netlify/Cloudflare-Pages-Format)
    with open(os.path.join(OUT, "_redirects"), "w") as f:
        f.write("/startseite / 301\n/leistungen/tiefbau-straßenbau /leistungen/erdbau-kanal/ 301\n/leistungen/tiefbau-stra%C3%9Fenbau /leistungen/erdbau-kanal/ 301\n"
                "/leistungen/abbrucharbeiten /leistungen/abbruch/ 301\n/leistungen/garten-landschaftsbau /leistungen/garten-landschaftsbau/ 301\n"
                "/bewerben /karriere/bewerben/ 301\n/galerie /leistungen/ 301\n/kontakt /kontakt/ 301\n/impressum /impressum/ 301\n/datenschutz /datenschutz/ 301\n")


if __name__ == "__main__":
    # alte Seiten entfernen, Assets (Schriften, CSS, JS) bleiben
    for d in os.listdir(OUT):
        p = os.path.join(OUT, d)
        if d != "assets" and os.path.isdir(p):
            shutil.rmtree(p)
    build_home()
    build_services()
    build_about()
    build_career()
    build_inquiry()
    build_contact()
    build_legal()
    build_projects()
    build_static()
    print("gebaut:", "LIVE" if LIVE else "Vorschau", "→", OUT)
