"""Skripte, Suchindex, Sitemap, llms.txt und die Zählkarte."""

import datetime
import io
import json
import os
import re
import shutil
from data.alts import ALT
from data.more import PAIRS
from data.species import GROUP_FORMS, ROLE, S
from data.vk import MERKMALE, RATGEBER
from data.winter import WINTER
from gtk.components import act_text
from gtk.config import BASE, IS_KEYS, MS, NAMES, OUT, SITE, SP, STAND_ISO, STATIC
from gtk.util import e, write

def copy_static():
    """Kopiert static/ (CSS, JS, Schriften, Fotos, Icons, Downloads) in den Ausgabeordner."""
    shutil.copytree(STATIC, OUT, dirs_exist_ok=True)

def meta_files():
    idx = []
    for s in S:
        looks = " ".join(NAMES[p[2] if p[1] == s["key"] else p[1]] for p in PAIRS if s["key"] in (p[1], p[2]))
        idx.append([s["name"], s["key"], f'{s["name"]} {s["latin"]} {s["alias"]}', looks, f'{s["grp"]} {GROUP_FORMS[s["grp"]]} {ROLE[s["role"]]}|{s["short"]}|{act_text(s)}'])
    write("search.json", json.dumps(idx, ensure_ascii=False))
    urls = ["", "arten/", "ausruestung/", "bildnachweis/", "datenschutz/", "impressum/", "schadbilder/", "unterscheiden/", "gartenjahr/", "merkmale/", "groessen/"] + [f"ratgeber/{r}/" for r in RATGEBER] + [f"ratgeber/{w}/" for w in WINTER] + ["geschenke/", "ueber/", "links/", "insektensommer/"]
    urls += [f"merkmale/{m[0]}/" for m in MERKMALE]
    urls += [f"arten/{s['key']}/" for s in S] + [f"unterscheiden/{p[0]}/" for p in PAIRS] + [f"gartenjahr/{m}/" for m in MS]
    # Fotos, um die es auf der Seite geht, für die Google-Bildersuche
    imgs = {f"arten/{s['key']}/": [s["key"]] for s in S}
    imgs.update({f"unterscheiden/{p[0]}/": [p[1], p[2]] for p in PAIRS})
    imgs.update({f"merkmale/{m[0]}/": [k for k, _ in m[4]] for m in MERKMALE})
    img = lambda u: "".join(f"<image:image><image:loc>{BASE}photos/{k}.webp</image:loc></image:image>" for k in imgs.get(u, []))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{STAND_ISO}</lastmod>{img(u)}</url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    write("site.webmanifest", json.dumps({"name": SITE, "short_name": SITE, "lang": "de", "start_url": "/", "display": "standalone", "background_color": "#fafbf7", "theme_color": "#2c5e38",
           "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}, {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, indent=1))
    write("version.txt", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


def page_llms():
    L = [f"# {SITE}", "", f"> Tiere im Garten erkennen: {len(S)} typische Gartentiere mit Foto, Merkmalen, Rolle im Garten (Nützling, Bestäuber, Schädling) und Vorkommen im Jahresverlauf, {len(PAIRS)} Vergleiche ähnlicher Arten, Schadbilder und Ratgeber für naturnahes Gärtnern ohne Gift. Privates, unabhängiges Angebot von Nico Schober aus Bremen. Fotos von Wikimedia Commons, Steckbriefe abgeglichen mit Bestimmungsliteratur und Wikipedia.", "",
         "Sprache: Deutsch. Angaben zu Vorkommen sind grobe Richtwerte für Deutschland.", "", "## Bestimmen",
         f"- [Alle Arten von A bis Z]({BASE}arten/): Steckbriefe mit Foto und Merkmalen",
         f"- [Nach Farbe und Merkmal]({BASE}merkmale/): z. B. roter Käfer, grüne Raupe, Schnecke",
         f"- [Was frisst an meiner Pflanze?]({BASE}schadbilder/): vom Schadbild zum Verursacher",
         f"- [Ähnliche Tiere unterscheiden]({BASE}unterscheiden/): Doppelgänger im direkten Vergleich",
         f"- [Nach Größe]({BASE}groessen/)", f"- [Gartenjahr]({BASE}gartenjahr/): welche Tiere in welchem Monat aktiv sind", "",
         "## Im Garten",
         *[f"- [{d['title']}]({BASE}ratgeber/{r}/)" for r, d in RATGEBER.items()],
         *[f"- [{d['title']}]({BASE}ratgeber/{w}/)" for w, d in WINTER.items()],
         f"- [Insektensommer: Insekten zählen]({BASE}insektensommer/)", f"- [Ausrüstung]({BASE}ausruestung/)", f"- [Geschenke für Gartenfreunde]({BASE}geschenke/)", "",
         "## Merkmale"] + [f"- [{t}]({BASE}merkmale/{s}/)" for s, t, *_ in MERKMALE] + ["", "## Arten"] + \
        [f"- [{s['name']}]({BASE}arten/{s['key']}/): {s['short']}" for s in sorted(S, key=lambda x: x["name"])] + ["", "## Vergleiche"] + \
        [f"- [{NAMES[p[1]]} oder {NAMES[p[2]]}?]({BASE}unterscheiden/{p[0]}/)" for p in PAIRS] + ["", "## Über die Seite",
         f"- [Über den {SITE}]({BASE}ueber/)", f"- [Bildnachweis]({BASE}bildnachweis/)", f"- [Impressum]({BASE}impressum/)", ""]
    write("llms.txt", "\n".join(L))

def zaehlkarte_html():
    sp = [SP[k] for k in IS_KEYS]
    import base64
    from PIL import Image
    def thumb(k):
        im = Image.open(os.path.join(OUT, "photos", f"{k}-400.webp")).convert("RGB"); im.thumbnail((200, 160)); buf = io.BytesIO(); im.save(buf, "JPEG", quality=72)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    rows = "".join(f'<tr><td class="ph"><img src="{thumb(s["key"])}" alt="{e(ALT[s["key"]])}"></td><th scope="row"><b>{e(s["name"])}</b><br><span>{e(s["marks"][0])}</span></th><td class="box"></td></tr>' for s in sp)
    extra = '<tr class="extra"><td></td><th scope="row"><b>Weitere Art:</b></th><td class="box"></td></tr>'
    css = open(os.path.join(OUT, "assets", "site.css"), encoding="utf-8").read()
    faces = "".join(re.findall(r"@font-face\{[^}]*\}", css)).replace("../fonts/", "fonts/")
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Zählkarte Insektensommer – {SITE}</title><style>{faces}
@page{{size:A4;margin:9mm 14mm}}body{{font-family:"Source Sans 3",sans-serif;color:#22332a;font-size:9.4pt;margin:0}}
h1{{font-family:Literata,serif;font-weight:600;color:#22332a;font-size:19pt;margin:0}}.sub{{margin:2mm 0 3mm;color:#4f6355}}
.meta{{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:3mm;margin:0 0 3mm}}.meta div{{border-bottom:.6pt solid #7d8f78;padding-top:5mm;font-size:8pt;color:#4f6355}}
table{{width:100%;border-collapse:collapse}}thead th{{font-size:8pt;color:#4f6355;text-align:left;padding:0 2mm 1mm;border-bottom:.6pt solid #7d8f78}}thead th:first-child{{padding-left:0}}td,tbody th{{text-align:left;font-weight:400;border-bottom:.5pt solid #dce3d6;padding:.6mm 2mm;vertical-align:middle}}th span{{color:#4f6355;font-size:8.3pt}}
.ph{{width:17mm;padding-left:0}}.ph img{{width:16mm;height:12mm;object-fit:cover;border-radius:1.5mm;display:block}}.box{{width:24mm}}.box::after{{content:"";display:block;height:7mm;border:.8pt solid #2c5e38;border-radius:1.5mm}}
.extra td{{height:9mm}}.foot{{margin-top:3mm;font-size:7.6pt;color:#4f6355;line-height:1.45}}</style></head><body>
<h1>Zählkarte Insektensommer</h1><p class="sub">Eine Stunde lang zählen, im Umkreis von etwa zehn Metern. Pro Art die höchste Zahl eintragen, die du gleichzeitig siehst. Melden auf insektensommer.de</p>
<div class="meta"><div>Datum</div><div>Uhrzeit von – bis</div><div>Ort</div><div>Wetter</div></div>
<table><thead><tr><th scope="col">Foto</th><th scope="col">Art und Merkmal</th><th scope="col">Anzahl</th></tr></thead><tbody>{rows}{extra * 2}</tbody></table>
<p class="foot">Gartentierkompass · gartentierkompass.de/insektensommer · Keine offizielle Zählhilfe des NABU. Den Insektensommer veranstalten NABU und LBV.<br>Fotos: Wikimedia Commons, Urheber und Lizenzen unter gartentierkompass.de/bildnachweis</p></body></html>"""
