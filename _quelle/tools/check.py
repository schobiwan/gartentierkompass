"""Prüft den gebauten Ausgabeordner: interne Links, JSON-LD, doppelte Titel, Titellänge,
Dateien im Stylesheet (Schriften), Größentafel, Überschriften- und Link-Regeln (siehe README, Abschnitt „Redaktionsregeln“).

Aufruf aus src/:  python3 -m tools.check
"""
import glob, json, os, re, sys
from gtk.config import OUT, PLATE, SP
from gtk.util import FAMILY


def policy(rel, h):
    """Überschriften: genau eine h1, keine übersprungene Ebene. Links: extern -> neues Fenster mit Hinweis,
    Schwesterseiten im selben Fenster, Amazon-Partnerlinks mit rel=sponsored nofollow."""
    out = []
    levels = [int(x) for x in re.findall(r"<h([1-6])[\s>]", h)]
    if levels.count(1) != 1:
        out.append(f"{rel}: {levels.count(1)} h1-Überschriften")
    for a, b in zip(levels, levels[1:]):
        if b > a + 1:
            out.append(f"{rel}: Überschrift springt von h{a} auf h{b}")
    for attrs, inner in re.findall(r"<a\s([^>]*)>(.*?)</a>", h, re.S):
        href = (re.search(r'href="([^"]*)"', attrs) or [None, ""])[1]
        if not href.startswith("http"):
            continue
        dom = re.sub(r"^https?://(www\.)?", "", href).split("/")[0]
        partner = "amazon." in dom and "tag=" in href
        if partner and not ("sponsored" in attrs and "nofollow" in attrs):
            out.append(f"{rel}: Partnerlink ohne rel=sponsored nofollow -> {href[:60]}")
        if dom in FAMILY:
            if 'target="_blank"' in attrs:
                out.append(f"{rel}: Schwesterseite öffnet neues Fenster -> {dom}")
        elif 'target="_blank"' not in attrs:
            out.append(f"{rel}: externer Link ohne neues Fenster -> {dom}")
        elif "neuem Fenster" not in inner and "neuem Fenster" not in attrs:
            out.append(f"{rel}: neues Fenster ohne Hinweis -> {dom}")
    return out


def assets():
    """Stylesheet: jede url(...) zeigt auf eine vorhandene Datei (Schriften, Bilder)."""
    css_path = os.path.join(OUT, "assets", "site.css")
    css = open(css_path, encoding="utf-8").read()
    return [f"site.css: Datei fehlt -> {u}" for u in re.findall(r"""url\(["']?([^)"']+)["']?\)""", css)
            if not u.startswith(("data:", "http", "#")) and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(css_path), u)))]


def plate():
    """Größentafel: nur bekannte Arten, von klein nach groß."""
    out = [f"PLATE: unbekannte Art {k}" for k in PLATE if k not in SP]
    mids = [SP[k]["mid"] for k in PLATE if k in SP]
    if mids != sorted(mids):
        out.append("PLATE: Arten sind nicht von klein nach groß sortiert")
    return out


MIN_INBOUND = 5   # Merkmal- und Vergleichsseiten brauchen mehrere interne Links auf sich (Auffindbarkeit, Ranking)


def inbound():
    """Zählt je Merkmal- und Vergleichsseite, wie viele andere Seiten auf sie verlinken."""
    pages = {os.path.relpath(f, OUT): open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)}
    out = []
    for rel in sorted(pages):
        d = os.path.dirname(rel).replace(os.sep, "/")
        if rel.count("/") != 2 or d.split("/")[0] not in ("merkmale", "unterscheiden"):
            continue
        n = 0
        for other, h in pages.items():
            if other == rel:
                continue
            base = os.path.dirname(other)
            for u in re.findall(r'href="([^"#?]+)', h):
                if not u.startswith(("http", "mailto")) and os.path.normpath(os.path.join(base, u)).rstrip("/").removesuffix("/index.html") == d:
                    n += 1
                    break
        if n < MIN_INBOUND:
            out.append(f"{rel}: nur {n} Seiten verlinken hierher (mindestens {MIN_INBOUND})")
    return out


def main():
    bad, titles, errors = set(), {}, []
    for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        h = open(f, encoding="utf-8").read()
        rel = os.path.relpath(f, OUT)
        for u in re.findall(r'(?:href|src)="([^"#?]+)', h):
            base = OUT if u.startswith("/") else os.path.dirname(f)   # 404.html verlinkt ab der Wurzel
            if not u.startswith(("http", "mailto", "data:")) and not os.path.exists(os.path.normpath(os.path.join(base, u.lstrip("/") or ".")) + (os.sep + "index.html" if u.endswith("/") or u in (".", "./") else "")):
                bad.add((rel, u))
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try:
                json.loads(m)
            except ValueError as ex:
                errors.append(f"{rel}: JSON-LD {ex}")
        errors += policy(rel, h)
        t = re.search(r"<title>(.*?)</title>", h)
        if t:
            titles.setdefault(t.group(1), []).append(rel)
    errors += assets() + plate() + inbound()
    for rel, u in sorted(bad):
        errors.append(f"{rel}: Link ins Leere -> {u}")
    errors += [f"Titel doppelt: {t} ({', '.join(v)})" for t, v in titles.items() if len(v) > 1]
    long = [t for t in titles if len(t) > 70]
    print(f"{len(titles)} Seiten geprüft, {len(errors)} Fehler, {len(long)} Titel über 70 Zeichen")
    for x in errors:
        print(" -", x)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
