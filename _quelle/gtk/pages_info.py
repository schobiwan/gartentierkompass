"""Info-Seiten: Impressum, Datenschutz, Bildnachweis, Über, Links."""

from data.more import PAIRS, PRODUCTS
from data.species import EXTRA, S
from data.vk import LINKS
from gtk.config import AUTHOR, BASE, ORG_ID, NAMES, PHOTOS, PPHOTOS, SISTERS, SITE, SP
from gtk.layout import crumbs, footer, head, nav, NEWWIN
from gtk.util import e, ext_link, write

def prose_page(path, title, crumb, inner, desc, full_title=None, ld=None):
    R = "../"
    body = (head(R, full_title or f"{title} · {SITE}", desc, path, ld=ld) + nav(R, "") + '<main id="main" tabindex="-1"> ' + crumbs(R, [(crumb, path)]) +
            f'<section class="block page"> <div class="wrap prose"> {inner} </div> </section> </main> ' + footer(R))
    write(path + "index.html", body)

def legal_pages():
    prose_page("impressum/", "Impressum", "Impressum", f'''<h1>Impressum</h1> <h2>Angaben gemäß § 5 DDG und § 18 Abs. 1 MStV</h2> <p>Nico Schober<br>Herzogin-Cecilie-Allee 10<br>28217 Bremen<br>Deutschland</p> <h2>Kontakt</h2> <p>E-Mail: <a href="mailto:info@nicoschober.com">info@nicoschober.com</a><br>Website: <a href="https://www.nicoschober.com/" target="_blank" rel="me noopener">nicoschober.com<span class="sr-only"> (öffnet in neuem Fenster)</span></a></p> <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2> <p>Nico Schober, Anschrift wie oben.</p> <h2>Art des Angebots</h2> <p>Der {SITE} ist ein privates Informationsangebot. Er verkauft selbst keine Waren oder Dienstleistungen. Einige Seiten enthalten gekennzeichnete Werbelinks zum Amazon-Partnerprogramm; kaufst du über einen solchen Link ein, erhält der Betreiber eine Provision. Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.</p> <h2>Haftung für Inhalte</h2> <p>Die Inhalte wurden mit Sorgfalt erstellt. Für Richtigkeit, Vollständigkeit und Aktualität kann jedoch keine Gewähr übernommen werden. Angaben zu Aktivitätszeiten und Verbreitung sind grobe Richtwerte und können regional abweichen. Die Seite ersetzt keine fachliche Pflanzenschutzberatung. Hinweise zu Pflanzenschutz- und Nützlingsprodukten ersetzen nicht die Gebrauchsanleitung des Herstellers.</p> <h2>Haftung für Links</h2> <p>Diese Seite enthält Links zu externen Websites, auf deren Inhalte kein Einfluss besteht. Für diese Inhalte ist der jeweilige Anbieter verantwortlich. Zum Zeitpunkt der Verlinkung waren keine Rechtsverstöße erkennbar. Werden Rechtsverletzungen bekannt, wird der betreffende Link umgehend entfernt.</p> <h2>Urheberrecht</h2> <p>Texte, Illustrationen, Zeichnungen und Gestaltung dieser Seite stammen vom Betreiber. Fotos Dritter stehen unter freien Lizenzen; Urheber und Lizenzen sind aufgeführt unter <a href="../bildnachweis/index.html">Bildnachweis und Lizenzen</a>.</p>''', f"Impressum des {SITE}: Anbieter Nico Schober aus Bremen, Kontakt per E-Mail, Hinweise zu Haftung, Links und Urheberrecht.")
    prose_page("datenschutz/", "Datenschutz", "Datenschutz", f'''<h1>Datenschutzerklärung</h1> <p class="stand">Stand: November 2026</p> <h2>1. Verantwortlicher</h2> <p>Verantwortlich für die Datenverarbeitung auf dieser Website ist der im <a href="../impressum/index.html">Impressum</a> genannte Betreiber.</p> <h2>2. Das Wichtigste in Kürze</h2> <ul> <li>Es gibt keine Registrierung, keine Cookies, kein Tracking und keine Reichweitenmessung. Werbung gibt es nur in Form gekennzeichneter Links zu Amazon, die erst beim Anklicken eine Verbindung aufbauen.</li> <li>Die Seite speichert nichts in deinem Browser.</li> <li>Schriftarten, Bilder und Zeichnungen werden vom selben Server geladen wie die Seite selbst. Es findet keine Verbindung zu Google Fonts oder anderen Drittanbietern statt.</li> </ul> <h2>3. Hosting und Server-Protokolle</h2> <p>Diese Website wird bei statichost.eu gehostet, einem Dienst von Variable Object Assignment, c/o Knackeriet, Svartmangatan 9, 111 29 Stockholm, Schweden. Die Server stehen nach Angaben des Anbieters in der Europäischen Union; eine Übermittlung in Drittländer findet nicht statt.</p> <p>Beim Aufruf der Seite verarbeitet der Anbieter deine IP-Adresse sowie technisch notwendige Angaben zur Anfrage (abgerufene Datei, Zeitpunkt, Browser), um dir die Seite ausliefern zu können. Nach Angaben des Anbieters wird die IP-Adresse dabei nur für die Dauer der Anfrage im Arbeitsspeicher verarbeitet und nicht protokolliert. Für die Abrechnung werden technische Protokolle ohne personenbezogene Daten (vor allem die übertragene Datenmenge) höchstens sieben Tage aufbewahrt. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; das berechtigte Interesse liegt in der zuverlässigen und sicheren Bereitstellung der Website. statichost.eu ist Auftragsverarbeiter im Sinne von Art. 28 DSGVO; der Anbieter stellt dafür einen eigenen Vertrag zur Auftragsverarbeitung bereit. Weitere Informationen: <a href="https://www.statichost.eu/privacy/" target="_blank" rel="noopener">Datenschutzerklärung von statichost.eu{NEWWIN}</a>.</p> <h2>4. Werbelinks zum Amazon-Partnerprogramm</h2> <p>Einige Seiten enthalten mit einem Sternchen gekennzeichnete Links zu Produkten bei Amazon.de. Der Betreiber nimmt am Partnerprogramm von Amazon Europe Core S.à r.l. teil und erhält eine Provision, wenn du über einen solchen Link einkaufst. Auf dieser Website werden dafür keine Skripte, Bilder oder Cookies von Amazon geladen. Erst wenn du einen Werbelink anklickst, wirst du zu Amazon weitergeleitet; Amazon kann dann Cookies setzen, um die Herkunft der Bestellung zuzuordnen. Einzelheiten findest du in der <a href="https://www.amazon.de/gp/help/customer/display.html?nodeId=201909010" target="_blank" rel="noopener">Datenschutzerklärung von Amazon{NEWWIN}</a>.</p> <h2>5. Externe Links</h2> <p>Die Seite verlinkt auf externe Angebote wie Wikipedia oder die Schwesterseiten Vogelkompass, Waldtierkompass und Meereskompass. Erst wenn du einen solchen Link anklickst, wird eine Verbindung zum jeweiligen Anbieter aufgebaut.</p> <h2>6. Kontakt per E-Mail</h2> <p>Wenn du mir eine E-Mail schreibst, verarbeite ich deine Adresse und den Inhalt der Nachricht, um dir zu antworten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Die Nachricht wird gelöscht, sobald dein Anliegen erledigt ist und keine gesetzlichen Aufbewahrungspflichten entgegenstehen.</p> <h2>7. Deine Rechte</h2> <p>Du hast das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch (Art. 21). Wende dich dafür an die im Impressum genannte Adresse. Außerdem kannst du dich bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO). Für den Betreiber zuständig ist die Landesbeauftragte für Datenschutz und Informationsfreiheit der Freien Hansestadt Bremen.</p>''', f"Datenschutz beim {SITE}: keine Cookies, kein Tracking, Hosting in der EU bei statichost.eu und deine Rechte nach der DSGVO.")
    # Bildnachweis
    keys = sorted(list(SP) + list(EXTRA), key=lambda k: NAMES[k])
    rows = []
    for k in keys:
        if k in PHOTOS:
            a, lic, lurl, src = PHOTOS[k]
            licc = f'<a href="{lurl}" target="_blank" rel="noopener license">{e(lic)}<span class="sr-only"> (Lizenztext, öffnet in neuem Fenster)</span></a>' if lurl else e(lic)
            rows.append(f'<tr id="f-{k}"><th scope="row">{e(NAMES[k])}</th><td>{e(a)}</td><td>{licc}</td><td><a href="{src}" target="_blank" rel="noopener">Quelle{NEWWIN}</a></td></tr>')
        else:
            rows.append(f'<tr id="f-{k}"><th scope="row">{e(NAMES[k])}</th><td>Gartentierkompass</td><td>eigene Illustration</td><td>–</td></tr>')
    for k in PRODUCTS:
        if k in PPHOTOS:
            a, lic, lurl, src = PPHOTOS[k]
            licc = f'<a href="{lurl}" target="_blank" rel="noopener license">{e(lic)}<span class="sr-only"> (Lizenztext, öffnet in neuem Fenster)</span></a>' if lurl else e(lic)
            rows.append(f'<tr id="p-{k}"><th scope="row">{e(PRODUCTS[k][1])} (Beispielfoto)</th><td>{e(a)}</td><td>{licc}</td><td><a href="{src}" target="_blank" rel="noopener">Quelle{NEWWIN}</a></td></tr>')
    photos_intro = ("Die Fotos stammen von Wikimedia Commons und stehen unter den genannten freien Lizenzen. Für die Seite wurden sie verkleinert und zugeschnitten. Bearbeitete Fotos unter einer Share-alike-Lizenz (BY-SA) stehen unter derselben Lizenz wie das Original. "
                    if PHOTOS else "") + "Wo noch kein Foto vorhanden ist, zeigt die Seite eine eigene, vereinfachte Illustration der Tiergruppe."
    R = "../"
    body = (head(R, f"Bildnachweis und Lizenzen · {SITE}", f"Bildnachweis, Fotolizenzen und Schriftlizenzen des {SITE}.", "bildnachweis/") + nav(R, "") + '<main id="main" tabindex="-1"> ' + crumbs(R, [("Bildnachweis", "bildnachweis/")]) +
            f'<section class="block page"> <div class="wrap prose"> <h1>Bildnachweis und Lizenzen</h1> <h2>Bilder</h2> <p>{photos_intro}</p> </div> '
            f'<div class="wrap"><div class="cmp-wrap" tabindex="0" role="region" aria-label="Bildnachweis der Tierbilder"><table class="cmp"><thead><tr><th scope="col">Art</th><th scope="col">Urheber</th><th scope="col">Lizenz</th><th scope="col">Quelle</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div></div> '
            '<div class="wrap prose"> <h2>Zeichnungen und Symbole</h2> <p>Logo, Schadbild-Zeichnungen, Produktsymbole und Illustrationen sind eigene Grafiken des Betreibers. Produktfotos sind Beispielbilder von Wikimedia Commons und zeigen nicht das konkrete Angebot; wo kein Foto vorhanden ist, steht ein neutrales Symbol. Das konkrete Angebot siehst du bei Amazon.</p> '
            '<h2>Schriften</h2> <p>Literata (Copyright 2017 The Literata Project Authors) und Source Sans 3 (Copyright 2010–2020 Adobe, mit reserviertem Schriftnamen „Source“) stehen unter der SIL Open Font License 1.1. Die Lizenztexte: <a href="../fonts/LICENSE-Literata.txt">Literata</a>, <a href="../fonts/LICENSE-SourceSans3.txt">Source Sans 3</a>.</p> </div> </section> </main> ' + footer(R))
    write("bildnachweis/index.html", body)

def page_about():
    n_pairs = len(PAIRS)
    sis = "".join(f'<li>{ext_link(u, e(t.split(":")[0]))}: {e(t.split(": ", 1)[1])}</li>' for u, t in SISTERS)
    inner = (f'<h1>Über den {SITE}</h1> <p class="intro">Der {SITE} hilft dir, die Tiere zu erkennen, die in deinem Garten leben: Nützlinge, Bestäuber, Schädlinge und Gäste wie Igel oder Erdkröte. Er zeigt {len(S)} typische Arten mit Foto und Merkmalen, erklärt in {n_pairs} Vergleichen die häufigsten Verwechslungen und führt vom Schadbild zum Verursacher.</p> '
             f'<h2>Wer den {SITE} macht</h2> <p>Den {SITE} betreibt Nico Schober aus Bremen als privates, unabhängiges Angebot. Texte, Auswahl der Arten und Gestaltung stammen von ihm. Die Seite gehört zu keinem Verband und keinem Hersteller. Die Kontaktdaten stehen im <a href="../impressum/index.html">Impressum</a>. Mehr über ihn erfährst du auf seiner Website <a href="https://www.nicoschober.com/" target="_blank" rel="me noopener">nicoschober.com<span class="sr-only"> (öffnet in neuem Fenster)</span></a>.</p> '
             '<h2>Woher die Inhalte stammen</h2> <ul> <li><b>Steckbriefe:</b> Merkmale, Größe, Nahrung und Lebensweise sind mit gängigen Bestimmungsliteratur und der deutschsprachigen Wikipedia abgeglichen. Jede Artseite verlinkt weiterführende Quellen unter „Mehr erfahren“. Gute Anlaufstellen zum Weiterlesen stehen unter <a href="../links/index.html">Weiterführende Websites</a>.</li> '
             '<li><b>Jahreszeiten:</b> Die Angaben, wann eine Art zu sehen ist, sind grobe Richtwerte für Deutschland. Je nach Region und Wetter weichen sie ab.</li> '
             '<li><b>Fotos:</b> von Wikimedia Commons, unter freien Lizenzen, mit Namen der Fotografinnen und Fotografen an jedem Bild.</li> </ul> '
             '<p>Alle Urheber und Lizenzen stehen gesammelt unter <a href="../bildnachweis/index.html">Bildnachweis und Lizenzen</a>.</p> '
             f'<h2>Wie sich die Seite finanziert</h2> <p>Der {SITE} ist kostenlos und ohne Anmeldung nutzbar. Einige Seiten empfehlen Nisthilfen, Schneckenzäune oder Bücher mit Werbelinks zu Amazon, die mit * gekennzeichnet sind. Kaufst du über einen solchen Link, erhält der Betreiber eine kleine Provision, für dich ändert sich am Preis nichts. Die Empfehlungen sind nicht selbst getestet, wenn es nicht ausdrücklich dabeisteht, und Hersteller haben keinen Einfluss auf die Auswahl.</p> '
             f'<h2>Deine Daten</h2> <p>Der {SITE} setzt keine Tracking-Cookies und speichert nichts in deinem Browser. Mehr dazu in der <a href="../datenschutz/index.html">Datenschutzerklärung</a>.</p> '
             '<h2>Fehler gefunden?</h2> <p>Wenn dir eine falsche Angabe oder ein falsch zugeordnetes Foto auffällt, schreib gern an <a href="mailto:info@nicoschober.com">info@nicoschober.com</a>. Hinweise werden geprüft und eingearbeitet.</p> '
             f'<h2>Schwesterseiten</h2> <ul>{sis}</ul>')
    prose_page("ueber/", f"Über den {SITE}", "Über", inner,
               f"Wer den {SITE} macht, woher Fotos, Steckbriefe und Schadbilder stammen, wie sich die Seite finanziert und wie du Fehler meldest.",
               full_title=f"Über den {SITE}: Macher, Quellen, Finanzierung",
               ld=[{"@context": "https://schema.org", "@type": "AboutPage", "name": f"Über den {SITE}", "url": BASE + "ueber/", "inLanguage": "de-DE",
                    "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": ORG_ID},
                    "mainEntity": {**AUTHOR, "address": {"@type": "PostalAddress", "addressLocality": "Bremen", "addressCountry": "DE"}}}])

def page_links():
    groups = "".join(f'<div class="lg"><h2 class="h3">{e(t)}</h2><ul class="weblist">' + "".join(f'<li>{ext_link(u, e(n))}<span>{e(d)}</span></li>' for u, n, d in items) + "</ul></div>" for t, items in LINKS)
    R = "../"
    body = (head(R, f"Weiterführende Websites · {SITE}", "Seriöse Anlaufstellen zum Bestimmen von Gartentieren, für naturnahes Gärtnern und zum Mitmachen.", "links/") + nav(R, "") +
            '<main id="main" tabindex="-1"> ' + crumbs(R, [("Links", "links/")]) +
            f'<section class="block page legal"> <div class="wrap"> <h1>Weiterführende Websites</h1> <p class="intro">Seriöse Anlaufstellen zum Bestimmen, Mitmachen und Weiterlesen. Alle Links öffnen sich in einem neuen Fenster.</p> <div class="linkgroups">{groups}</div> </div> </section> </main> ' + footer(R))
    write("links/index.html", body)

def page_404():
    """Fehlerseite: statichost liefert dist/404.html bei unbekannten Adressen, deshalb alle Wege ab der Wurzel."""
    R = "/"
    ways = [("index.html", "Zur Startseite", "Tier suchen und nach Gruppe filtern"), ("arten/index.html", f"Alle {len(S)} Arten", "Steckbriefe von A bis Z"),
            ("schadbilder/index.html", "Fraßspuren", "Vom Schadbild zum Verursacher"), ("gartenjahr/index.html", "Gartenjahr", "Wer gerade im Garten unterwegs ist")]
    links = "".join(f'<li><a href="{R}{h}">{e(t)}</a><span>{e(d)}</span></li>' for h, t, d in ways)
    top = head(R, f"Seite nicht gefunden · {SITE}", "Diese Seite gibt es nicht.", "404.html")
    top = top.replace(f'<link rel="canonical" href="{BASE}404.html">', "").replace('content="max-image-preview:large"', 'content="noindex"')
    write("404.html", top + nav(R, "") + '<main id="main" tabindex="-1"> <section class="block page legal"> <div class="wrap"> <h1>Hier ist kein Tier</h1> '
          f'<p class="intro">Die Seite, die du suchst, gibt es nicht oder nicht mehr. Vielleicht hilft dir einer dieser Wege weiter:</p> <ul class="weblist">{links}</ul> </div> </section> </main> ' + footer(R))
