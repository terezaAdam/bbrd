#!/usr/bin/env python3
"""Erzeugt die Website von bbrd.ch im Hauptordner des Repos.

Einseiter: index.html mit den Abschnitten BBRD, Leistungen, Portfolio, Portrait,
Kontakt (Anker in der Navigation). Dazu impressum.html und datenschutz.html.
Ausführen:  python3 build.py
"""
import hashlib
from pathlib import Path

OUT = Path(__file__).parent  # Web liegt im Repo-Kern (Hosting deployt das ganze Repo)
# Version aus dem CSS-Inhalt: Browser laden nach jeder Änderung das neue CSS
CSS_VERSION = hashlib.sha1((OUT / "css" / "style.css").read_bytes()).hexdigest()[:8]

NAME = "Büro für Baukultur Raumentwicklung und Denkmalschutz"
PHONE = "+41 78 235 59 47"
PHONE_HREF = "+41782355947"
EMAIL = "info@bbrd.ch"
# Web3Forms: öffentlicher Zugangsschlüssel des Formulars (gehört ins HTML, kein Passwort)
WEB3FORMS_KEY = "ad1cd761-f98c-48c7-9843-282d7538f6e6"
STREET = "Seerietweg 2"
CITY = "8051 Zürich"
UID = "CHE-410.488.651"
OWNER = "Dr. Richard Nemec-Tobler, Dipl. RP ETH"

# Einseiter: die Navigation springt zu Ankern auf der Startseite
NAV = [
    ("top", "BBRD"),
    ("leistungen", "Leistungen"),
    ("portfolio", "Portfolio"),
    ("portrait", "Portrait"),
    ("kontakt", "Kontakt"),
]

ICON_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z"/></svg>'
ICON_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'


def header(prefix):
    # prefix "" auf der Startseite, "./" (Startseite ohne «index.html») auf Impressum/Datenschutz
    items = []
    for anchor, label in NAV:
        cls = ' class="home"' if anchor == "top" else ""
        items.append(f'<li><a href="{prefix}#{anchor}"{cls}>{label}</a></li>')
    return f"""<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{prefix}#top" aria-label="BBRD – zum Seitenanfang">
      <img src="img/logo.webp" alt="" width="46" height="46">
      <span>{NAME}</span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Menü öffnen"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Hauptnavigation">
      <ul>{''.join(items)}</ul>
    </nav>
  </div>
</header>"""


def footer():
    return f"""<footer class="site-footer">
  <div class="imprint">
    <div class="wrap">
      <span>© 2027 BBRD – Büro für Baukultur, Raumentwicklung und Denkmalschutz</span><span class="sep">|</span>
      <span>Inhaber und Geschäftsleitung: {OWNER}</span><span class="sep">|</span>
      <span>{STREET}, {CITY}, Schweiz</span><span class="sep">|</span>
      <span><a href="tel:{PHONE_HREF}">{PHONE}</a></span><span class="sep">|</span>
      <span><a href="mailto:{EMAIL}">{EMAIL}</a></span><span class="sep">|</span>
      <span>Firmennummer / UID: {UID}</span><span class="sep">|</span>
      <span><a href="impressum.html">Impressum</a></span><span class="sep">|</span>
      <span><a href="datenschutz.html">Datenschutz</a></span>
    </div>
  </div>
</footer>
<div class="cookie-bar" id="cookie-bar" role="region" aria-label="Hinweis zu Cookies" hidden>
  <p>Diese Website verwendet keine Cookies und keine Analyse- oder Tracking-Dienste. Weitere Informationen finden Sie in der <a href="datenschutz.html#cookies">Datenschutzerklärung</a>.</p>
  <button class="btn" type="button" id="cookie-ok">OK</button>
</div>
<script>
  // Cookie-Hinweis: nur Information; das Schliessen wird im Browser (localStorage) gemerkt, nicht in einem Cookie.
  (function () {{
    var bar = document.getElementById('cookie-bar');
    try {{ if (localStorage.getItem('bbrd-hinweis') === '1') return; }} catch (e) {{}}
    bar.hidden = false;
    document.getElementById('cookie-ok').addEventListener('click', function () {{
      bar.hidden = true;
      try {{ localStorage.setItem('bbrd-hinweis', '1'); }} catch (e) {{}}
    }});
  }})();
</script>
<script>
  (function () {{
    var b = document.querySelector('.nav-toggle'), n = document.getElementById('nav');
    function setOpen(o) {{
      n.classList.toggle('open', o);
      b.setAttribute('aria-expanded', o);
      b.setAttribute('aria-label', o ? 'Menü schliessen' : 'Menü öffnen');
    }}
    b.addEventListener('click', function () {{ setOpen(!n.classList.contains('open')); }});
    // Mobil: Menü nach Klick auf einen Anker schliessen
    n.addEventListener('click', function (e) {{ if (e.target.closest('a')) setOpen(false); }});
    document.addEventListener('click', function (e) {{ if (!e.target.closest('.nav, .nav-toggle')) setOpen(false); }});
    document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape') setOpen(false); }});

    // Aktiven Menüpunkt beim Scrollen markieren
    var links = [].slice.call(n.querySelectorAll('a[href*="#"]'));
    var secs = links.map(function (a) {{ return document.getElementById(a.hash.slice(1)); }});
    if (!secs.every(Boolean)) return;
    function spy() {{
      var y = window.scrollY + 160, cur = 0;
      secs.forEach(function (s, i) {{ if (s.offsetTop <= y) cur = i; }});
      if (window.innerHeight + window.scrollY >= document.body.scrollHeight - 4) cur = secs.length - 1;
      links.forEach(function (a, i) {{ if (i === cur) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }});
    }}
    window.addEventListener('scroll', spy, {{ passive: true }});
    spy();
  }})();
</script>"""


def page(filename, title, description, body):
    full_title = f"{title} | BBRD" if title else f"BBRD | {NAME}"
    html = f"""<!DOCTYPE html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{description}">
<link rel="preload" href="fonts/poppins-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/open-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css?v={CSS_VERSION}">
<link rel="icon" href="img/logo.webp" type="image/webp">
</head>
<body>
{header("" if filename == "index.html" else "./")}
<main id="inhalt">
{body}
</main>
{footer()}
</body>
</html>
"""
    (OUT / filename).write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- Home
HOME = f"""<section class="hero" id="top">
  <div class="wrap">
    <h1>{NAME}</h1>
  </div>
  <p class="credit">Schutzwürdigkeitsgutachten<br>ETH, Hauptgebäude, Bauabschnitt 3<br>©bbrd 2024, publ. mit Erlaubnis der ETH.</p>
</section>

<section style="padding-bottom:16px">
  <div class="wrap narrow center">
    <h2>Fachliche Grundlagen für anspruchsvolle Entscheidungen</h2>
    <p class="lead">Wir sind auf komplexe Fälle spezialisiert. Unser Leistungsangebot umfasst unabhängige Gutachten und Fachbeurteilungen in den Bereichen Denkmalschutz, Ortsbildschutz, Raumplanung und Baukultur. Damit schaffen wir belastbare Entscheidungsgrundlagen für Kanzleien, Bauherrschaften, Architekturbüros sowie Gemeinden und Kantone in Planungs-, Bewilligungs- und Rechtsverfahren.</p>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="narrow center" style="margin:0 auto">
      <h2>Für wen wir arbeiten</h2>
      <p class="lead">BBRD unterstützt öffentliche und private Auftraggeber und Auftraggeberinnen bei komplexen Fragestellungen an den Schnittstellen zwischen Denkmalschutz, Ortsbildschutz, Raumplanung und Recht.</p>
    </div>
    <div class="cards">
      <a class="card" href="#kanzleien">
        <h3>Kanzleien und Baujuristen</h3>
        <p>Gutachten, Zweitmeinungen und fachliche Stellungnahmen für Rekurs- und Beschwerdeverfahren.</p>
        <span class="more">Mehr erfahren →</span>
      </a>
      <a class="card" href="#bauherrschaften">
        <h3>Bauherrschaften und Architekturbüros</h3>
        <p>Denkmalpflegerische Projektbegleitung, Bauanalysen und Unterstützung in Planungs- und Bewilligungsverfahren.</p>
        <span class="more">Mehr erfahren →</span>
      </a>
      <a class="card" href="#gemeinden">
        <h3>Gemeinden und Kantone</h3>
        <p>Schutzwürdigkeitsgutachten, Inventare und Qualitätssicherung bei ortsbildrelevanten Bauvorhaben.</p>
        <span class="more">Mehr erfahren →</span>
      </a>
    </div>
  </div>
</section>

<section class="cta">
  <div class="wrap">
    <h2>Unabhängige Fachbeurteilung gesucht?</h2>
    <p>Ob Rekursverfahren, Schutzwürdigkeitsfrage, Schutzfähigkeitsabklärung oder Ortsbildbeurteilung: Wir unterstützen Sie mit wissenschaftlich fundierten Analysen und praxistauglichen Empfehlungen.</p>
    <p style="margin-top:1.6em"><a class="btn" href="#kontakt">Projekt unverbindlich besprechen</a></p>
  </div>
</section>"""

# ---------------------------------------------------------------- Leistungen
SERVICES = [
    ("kanzleien", "Kanzleien und Baujuristen", [
        ("Rekurs- und Beschwerdeverfahren: Zweitmeinung einholen",
         "Sind in einem Rekurs- oder Beschwerdeverfahren denkmalpflegerische oder ortsbildbezogene Fragestellungen gemäss RPG, NHG oder PBG relevant? Wir sind auf komplexe Fälle spezialisiert und erarbeiten fristgerecht wissenschaftlich fundierte Stellungnahmen sowie Gegengutachten. Dabei prüfen wir Gutachten, behördliche Beurteilungen und Entscheide sowie Einsprachen von Privatpersonen und rekursberechtigten Organisationen (RBO) auf Plausibilität und Schlüssigkeit."),
        ("Schutzfähigkeit – Schutzwürdigkeit – Schutzumfang",
         "Ist die Schutzwürdigkeit eines Gebäudes oder einer Baugruppe gemäss § 203 PBG umstritten? Besteht Klärungsbedarf hinsichtlich der Schutzfähigkeit, des Schutzumfangs oder der erforderlichen Schutzmassnahmen? Wir ermitteln anhand bauhistorischer Recherchen und wissenschaftlicher Analysen die massgebenden kulturgeschichtlichen Zeugniswerte, beurteilen den Eigenwert und Situationswert des Objekts, begründen den Schutzumfang und prüfen die Möglichkeiten baulicher Veränderungen. Damit schaffen wir eine wissenschaftlich fundierte Grundlage für Ihre Rekurs- oder Beschwerdeschrift."),
        ("Ortsbildschutz und Gestaltung",
         "Wird die Gestaltung eines Bauvorhabens in einer Kernzone oder innerhalb eines schutzwürdigen Ortsbildes mit Verweis auf die erhöhten Anforderungen gemäss § 238 PBG infrage gestellt? Hat Ihre Mandantschaft Einsprache gegen ein Bauprojekt erhoben? Wir analysieren die städtebauliche Setzung, Körnigkeit und Volumetrie des Projekts. Auf dieser Grundlage beurteilen wir seine Auswirkungen auf das Ortsbild und die Umgebung und schaffen eine belastbare Grundlage für eine Interessenabwägung."),
    ]),
    ("bauherrschaften", "Bauherrenvertretung und Architekturbüros", [
        ("Bauherrschaft und Baumanagement",
         "Planen Sie den Umbau oder die Sanierung eines historischen Gebäudes? Verzögert sich das Baubewilligungsverfahren aufgrund denkmalpflegerischer oder ortsbildbezogener Anforderungen? Gibt es Konflikte mit den Behörden oder der Nachbarschaft? Wir klären die fachlichen Anforderungen, erarbeiten fundierte Entscheidungsgrundlagen für Ihr Baumanagement und schaffen so eine solide Basis für die jeweiligen SIA-Projektphasen."),
        ("Denkmalpflegerische Projektbegleitung und Ortsbildverträglichkeit",
         "Lassen sich denkmalpflegerische und ortsbildbezogene Anforderungen mit Ihren Projektzielen vereinbaren? Hat die Behörde Einwände gegen Ihr Bauvorhaben oder Teile davon erhoben oder ein Hinderungsschreiben zugestellt? Wir analysieren Zielkonflikte, entwickeln denkmal- und ortsbildverträgliche Lösungen und unterstützen Sie bei deren Abstimmung mit den Behörden. Für Bauvorhaben in Kernzonen erarbeiten wir Ortsbildanalysen und Rendering-Dossiers zur ortsbaulichen und architektonischen Einordnung."),
        ("Baudokumentationen und Massnahmenkonzepte",
         "Benötigen Sie eine umfassende oder punktuelle Bestandsaufnahme, eine quellengestützte bauhistorische Untersuchung oder ein Massnahmenkonzept? Wir analysieren die Baugeschichte sowie die Bausubstanz einschliesslich einzelner Bauteile und Bauphasen, erstellen Baudokumentationen und Hausanalysen, konzipieren geeignete Massnahmen und schaffen damit eine fachlich fundierte Grundlage für Ihre weitere Projektierung."),
    ]),
    ("gemeinden", "Gemeinden und Kantone", [
        ("Schutzwürdigkeitsgutachten bei Provokationsbegehren",
         "Liegt Ihrer Gemeinde ein Provokationsbegehren vor, das eine Klärung der Schutzwürdigkeit und möglicher Schutzmassnahmen für ein Gebäude oder eine Baugruppe gemäss PBG erfordert? Verlangen Grundeigentümer einen Entscheid? Wir erstellen speditiv wissenschaftlich fundierte Gutachten zur Schutzwürdigkeit und zum Schutzumfang als Grundlage behördlicher Entscheide und Schutzverträge."),
        ("Ortsplanungsrevisionen und Inventare",
         "Verzögert sich die Ortsplanungsrevision aufgrund ungeklärter Fragen des Ortsbildschutzes oder Denkmalschutzes oder wegen fehlender Schutzinventare? Wir überprüfen die vorhandenen Planungsgrundlagen phasenweise, berücksichtigen Ortsbilder von nationaler, regionaler und lokaler Bedeutung und erarbeiten Schutzinventare sowie Grundlagen für die kommunale Nutzungsplanung."),
        ("Qualitätssicherung in Kernzonen",
         "Benötigen Sie eine unabhängige Beurteilung von Bauvorhaben, für die erhöhte Gestaltungsanforderungen gelten? Wir überprüfen die Einhaltung der Kernzonenvorschriften (BZO/BNO) und beurteilen die ortsbauliche und architektonische Einordnung, Materialisierung und Farbgebung sowie den Umgang mit ortsbildprägenden Freiräumen. Hierzu erarbeiten wir Stadt- und Ortsanalysen als Grundlage behördlicher Entscheide."),
    ]),
]

jump = "".join(f'<li><a href="#{sid}">{title}</a></li>' for sid, title, _ in SERVICES)
groups = ""
for sid, title, items in SERVICES:
    svc = "".join(f'<div class="service"><h3>{h}</h3><p>{t}</p></div>' for h, t in items)
    groups += f"""<section class="service-group" id="{sid}">
  <div class="wrap"><div class="box">
    <h2>{title}</h2>
    {svc}
    <a class="back-top" href="#leistungen">↑ Zur Übersicht Leistungen</a>
  </div></div>
</section>
"""
LEISTUNGEN = f"""<div class="page-head" id="leistungen">
  <div class="wrap">
    <h2 class="section-title">Leistungen</h2>
    <p style="margin-bottom:1.4em">Wählen Sie Ihren Bereich:</p>
    <ul class="jump">{jump}</ul>
  </div>
</div>
{groups}"""

# ---------------------------------------------------------------- Portfolio
# Auftraggeberschaft in drei Gruppen (Reihenfolge gemäss Kunde, Stand 12/2026)
CLIENT_GROUPS = [
    ("Kanzleien", [
        "Protekta Rechtsschutz-Versicherung AG",
        "Rechtskanzlei Raum &amp; Recht AG",
        "Rechtskanzlei Wolfer &amp; Frey Rechtsanwälte",
        "Rechtskanzlei weberlegal | Attorney at Law",
        "RA Hans-Beat Keller",
        "RA Tobias Hobi",
    ]),
    ("Bauherrschaften und Architekturbüros", [
        "Genico Family Office AG",
        "IMAG Gruppe (IM Baumanagement AG)",
        "Winklmann Bauherrenvertretung GmbH",
        "XANIA Real Estate AG, Zürich",
        "Architekturbüro Altorfer Architekten",
        "Architekturbüro mépp ag",
        "Architekturbüro NE.AA GmbH, Basel",
        "HypothekenZentrum AG, Zürich",
        "Stiftung Geschichte Kloster Muri",
    ]),
    ("Gemeinden und Kantone", [
        "Gemeinde Männedorf",
        "Gemeinde Zumikon",
        "Gemeinde Hausen am Albis",
        "Gemeinde Dietlikon",
        "Stadt Wetzikon",
        "Kanton Zürich",
        "Kanton Thurgau",
    ]),
]
client_groups = "".join(
    f'<div class="client-group"><h3>{title}</h3><ul>{"".join(f"<li>{c}</li>" for c in items)}</ul></div>'
    for title, items in CLIENT_GROUPS
)
PORTFOLIO = f"""<div class="page-head" id="portfolio">
  <div class="wrap">
    <h2 class="section-title">Portfolio</h2>
  </div>
</div>
<section>
  <div class="wrap">
    <h2>Auftraggeberschaft und aktuelle Mandate</h2>
    <div class="client-groups">{client_groups}</div>
  </div>
</section>"""

# ---------------------------------------------------------------- Portrait
PORTRAIT = f"""<section class="portrait-band" id="portrait" aria-labelledby="portrait-title">
  <div class="wrap">
    <blockquote>
      <h2 class="section-title" id="portrait-title">Portrait</h2>
      <p>Im Spannungsfeld von Bauinteressen und Denkmalschutz müssen beide Seiten in den Blick genommen werden. Nur so gelingt es, den jeweiligen Anforderungen gerecht zu werden.</p>
      <p>Meinen Schwerpunkt sehe ich darin, «<em>eine sachliche, auf wissenschaftliche Kriterien abgestützte Gesamtbeurteilung</em>» <cite>(BGE 120 Ia 270 E. 4a)</cite> vorzubereiten. Erst sie zeigt, ob ein Ausgleich möglich ist und wie er aussehen kann.</p>
    </blockquote>
    <img src="img/portrait.webp" alt="Dr. Richard Nemec-Tobler" width="800" height="1004">
  </div>
</section>
<section>
  <div class="wrap narrow cv">
    <p class="person-name">{OWNER}</p>
    <h2>Berufliche Erfahrung</h2>
    <p>Die Arbeit von BBRD basiert auf einer langjährigen Tätigkeit in den Bereichen Denkmalpflege, Ortsbildschutz, Raumplanung, Baubewilligung und Baukultur. In Führungs- und Fachfunktionen konnten breite Erfahrungen sowohl in Verwaltung und Baukommissionen als auch in Forschung, Lehre und Planungspraxis gewonnen werden.</p>
    <h2>Ausgewählte Stationen</h2>
    <ul>
      <li><strong>Kanton Thurgau, Denkmalpflege</strong> – Geschäftsleitung, Abteilungsleiter Inventarisation und Dokumentation</li>
      <li><strong>Stadt Baden (AG)</strong> – Leitungsteam, Bereichsleiter Rechtsetzung und Baubewilligung</li>
      <li><strong>CSD Ingenieure AG, Bern</strong> – Kaderfunktion im Bereich klimaangepasste Raum- und Siedlungsentwicklung</li>
      <li><strong>Universität Bern, Architekturgeschichte und Denkmalpflege</strong> – Dozent und Projektleiter</li>
      <li><strong>Bayerisches Landesamt für Denkmalpflege</strong> – Leiter Pressereferat, Bauberater und Inventarisator</li>
    </ul>
    <h2>Ausbildung</h2>
    <ul>
      <li><strong>ETH Zürich</strong> – Dipl. Raumplanung (Schwerpunkt Baukultur, Raumplanung und Baurecht)</li>
      <li><strong>Universität Bern</strong> – Architekturgeschichte und Denkmalpflege</li>
      <li><strong>Albert-Ludwigs-Universität Freiburg i. Br.</strong> – Promotion in Kunst- und Architekturgeschichte</li>
      <li>Studien an den Universitäten Basel, Prag, Leipzig und Berlin</li>
    </ul>
    <h2>Ausgewählte Publikationen</h2>
    <p>Verfasser mehrerer Monografien, Herausgeber wissenschaftlicher Publikationen und Autor zahlreicher wissenschaftlicher Aufsätze. Meine Forschungen verbinden Architekturgeschichte mit Stadt-, Territorial- und Kulturlandschaftsforschung sowie bauhistorischer und denkmalpflegerischer Analyse unter Einbezug schriftlicher Quellen. Preisträger des DAM Architectural Book Award 2020.</p>
  </div>
</section>"""

# ---------------------------------------------------------------- Kontakt
KONTAKT = f"""<section class="contact-section" id="kontakt">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <h2 class="section-title">Kontakt</h2>
      <p class="org">{NAME}</p>
      <p>Geschäftsleitung {OWNER}</p>
      <p>Firmennummer: {UID}</p>
      <ul class="contact-list">
        <li>{ICON_PHONE}<a href="tel:{PHONE_HREF}">{PHONE}</a></li>
        <li>{ICON_MAIL}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ICON_PIN}<span>{STREET}<br>{CITY}</span></li>
      </ul>
    </div>
    <form class="form" id="kontaktformular" action="https://api.web3forms.com/submit" method="post">
      <input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
      <input type="hidden" name="subject" value="Neue Anfrage über bbrd.ch">
      <input type="hidden" name="from_name" value="BBRD Website">
      <div id="form-msg" class="form-msg" role="status" hidden></div>
      <label for="f-name">Name</label>
      <input id="f-name" name="name" autocomplete="name" required>
      <label for="f-tel">Telefonnummer</label>
      <input id="f-tel" name="telefon" type="tel" autocomplete="tel">
      <label for="f-mail">E-Mail</label>
      <input id="f-mail" name="email" type="email" autocomplete="email" required>
      <label for="f-msg">Nachricht</label>
      <textarea id="f-msg" name="nachricht" required></textarea>
      <div class="hp" aria-hidden="true"><label for="f-bot">Bitte nicht ausfüllen</label><input id="f-bot" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></div>
      <p class="note">Ihre Angaben verwenden wir nur zur Beantwortung Ihrer Anfrage (siehe <a href="datenschutz.html">Datenschutz</a>).</p>
      <button class="btn" type="submit">Absenden</button>
    </form>
  </div>
</section>
<script>
  // Versand über Web3Forms (ohne Seitenwechsel); ohne JavaScript sendet das Formular direkt an Web3Forms.
  (function () {{
    var f = document.getElementById('kontaktformular'), m = document.getElementById('form-msg'), b = f.querySelector('button');
    function show(ok) {{
      m.textContent = ok ? 'Vielen Dank! Ihre Nachricht wurde gesendet. Wir melden uns in Kürze.'
                         : 'Die Nachricht konnte nicht gesendet werden. Bitte schreiben Sie uns an {EMAIL}.';
      m.className = 'form-msg ' + (ok ? 'ok' : 'err');
      m.hidden = false;
      m.scrollIntoView({{ block: 'center' }});
    }}
    f.addEventListener('submit', function (e) {{
      e.preventDefault();
      b.disabled = true; b.textContent = 'Wird gesendet …';
      fetch(f.action, {{ method: 'POST', headers: {{ Accept: 'application/json' }}, body: new FormData(f) }})
        .then(function (r) {{ return r.json(); }})
        .then(function (d) {{ show(!!d.success); if (d.success) f.reset(); }})
        .catch(function () {{ show(false); }})
        .then(function () {{ b.disabled = false; b.textContent = 'Absenden'; }});
    }});
  }})();
</script>"""

# ---------------------------------------------------------------- Impressum / Datenschutz
IMPRESSUM = f"""<div class="page-head"><div class="wrap"><h1 class="section-title">Impressum</h1></div></div>
<section>
  <div class="wrap narrow legal">
    <h2>Verantwortlich für den Inhalt</h2>
    <p>BBRD – {NAME}<br>{STREET}<br>{CITY}<br>Schweiz</p>
    <p>Inhaber und Geschäftsleitung: {OWNER}</p>
    <p>Telefon: <a href="tel:{PHONE_HREF}">{PHONE}</a><br>E-Mail: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p>Firmennummer / UID: {UID}</p>
    <h2>Haftungsausschluss</h2>
    <p>Die Inhalte dieser Website wurden mit grösster Sorgfalt erstellt. Für die Richtigkeit, Vollständigkeit und Aktualität der Inhalte wird jedoch keine Gewähr übernommen. Haftungsansprüche wegen Schäden materieller oder immaterieller Art, die aus dem Zugriff oder der Nutzung bzw. Nichtnutzung der veröffentlichten Informationen entstanden sind, werden ausgeschlossen.</p>
    <h2>Haftung für Links</h2>
    <p>Verweise und Links auf Websites Dritter liegen ausserhalb unseres Verantwortungsbereichs. Der Zugriff und die Nutzung solcher Websites erfolgen auf eigene Gefahr.</p>
    <h2>Urheberrechte</h2>
    <p>Die Urheber- und alle anderen Rechte an Inhalten, Bildern und Dateien auf dieser Website gehören ausschliesslich BBRD oder den speziell genannten Rechteinhabern. Für die Reproduktion jeglicher Elemente ist die schriftliche Zustimmung der Rechteinhaber im Voraus einzuholen. Bildnachweise: siehe jeweilige Bildlegende (u. a. StAZH, StALU, StAAG, SGKM, ETH Zürich).</p>
  </div>
</section>"""

DATENSCHUTZ = f"""<div class="page-head"><div class="wrap"><h1 class="section-title">Datenschutz</h1></div></div>
<section>
  <div class="wrap narrow legal">
    <h2>Verantwortliche Stelle</h2>
    <p>BBRD – {NAME}, {OWNER}, {STREET}, {CITY}, <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <h2>Grundsatz</h2>
    <p>Wir bearbeiten Personendaten im Einklang mit dem Schweizerischen Datenschutzgesetz (DSG). Personendaten werden nur erhoben, soweit dies für den Betrieb dieser Website und die Beantwortung Ihrer Anfragen erforderlich ist.</p>
    <h2>Kontaktformular und E-Mail</h2>
    <p>Wenn Sie uns über das Kontaktformular oder per E-Mail kontaktieren, bearbeiten wir die von Ihnen angegebenen Daten (Name, E-Mail-Adresse, Telefonnummer, Nachricht) ausschliesslich zur Bearbeitung Ihrer Anfrage. Für die Übermittlung der Formularangaben per E-Mail nutzen wir den Dienst Web3Forms (web3forms.com); die Angaben werden dabei über dessen Server an uns weitergeleitet. Eine weitere Weitergabe an Dritte erfolgt nicht.</p>
    <h2 id="cookies">Cookies und Tracking</h2>
    <p>Diese Website verwendet keine Cookies und setzt keine Analyse-, Tracking- oder Werbedienste ein. Schriften und Bilder werden direkt von unserem Server geladen. Damit der Hinweis zu Cookies nicht bei jedem Besuch erneut erscheint, wird nach dem Klick auf «OK» lediglich ein entsprechender Vermerk im lokalen Speicher Ihres Browsers (localStorage) abgelegt; dieser wird nicht an uns übermittelt und kann jederzeit in den Browsereinstellungen gelöscht werden.</p>
    <h2>Server-Logfiles</h2>
    <p>Beim Aufruf dieser Website werden durch den Hosting-Anbieter technisch notwendige Daten (z. B. IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browsertyp) in Logfiles gespeichert. Diese Daten dienen der Sicherheit und dem stabilen Betrieb der Website.</p>
    <h2>Cookies und Tracking</h2>
    <p>Diese Website verwendet keine Cookies zu Analyse- oder Werbezwecken und bindet keine Inhalte Dritter (z. B. externe Schriften) ein.</p>
    <h2>Ihre Rechte</h2>
    <p>Sie haben das Recht auf Auskunft über Ihre bei uns bearbeiteten Personendaten sowie auf deren Berichtigung oder Löschung. Wenden Sie sich dazu an <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</section>"""


if __name__ == "__main__":
    page("index.html", None,
         "Unabhängige Gutachten und Fachbeurteilungen in Denkmalschutz, Ortsbildschutz, Raumplanung und Baukultur – für Kanzleien, Bauherrschaften, Architekturbüros, Gemeinden und Kantone.",
         "\n".join([HOME, LEISTUNGEN, PORTFOLIO, PORTRAIT, KONTAKT]))
    page("impressum.html", "Impressum", "Impressum von BBRD.", IMPRESSUM)
    page("datenschutz.html", "Datenschutz", "Datenschutzerklärung von BBRD.", DATENSCHUTZ)
    print("OK – Seiten in", OUT)
