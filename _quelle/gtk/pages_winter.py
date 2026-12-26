"""Winterseiten: Igel im Winter, Überwinterung von Insekten, Marienkäfer im Haus, Tiere im Weihnachtsbaum, Eichhörnchen füttern, Fledermaus im Haus (Quellen: siehe data/winter.py)."""

from data.winter import QUELLEN_STAND, WINTER
from gtk.config import AUTHOR, ORG_ID, SITE, SP, STAND_DE, STAND_ISO
from gtk.layout import ADNOTE, NEWWIN, crumbs, footer, head, nav
from gtk.util import amazon, e, fit_title, write

PUBLISHED = "2026-12-09"


def _section(R, sid, h2, intro, kind, content, note):
    out = f'<section class="block" id="{sid}" aria-labelledby="h-{sid}"> <div class="wrap"> <h2 id="h-{sid}">{e(h2)}</h2>'
    if intro:
        out += f' <p class="intro">{e(intro)}</p>'
    if kind == "cols":
        cols = "".join(f'<div><h3>{e(h)}</h3><ul class="marks">{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>' for h, items in content)
        out += f' <div class="rcols">{cols}</div>'
    elif kind == "tips":
        out += f' <ul class="tips">{"".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in content)}</ul>'
    elif kind == "table":
        head_, rows = content
        th = "".join(f'<th scope="col">{e(h)}</th>' for h in head_) + '<th scope="col">Passende Arten</th>'
        trs = "".join(f'<tr><th scope="row">{e(g)}</th><td data-label="{e(head_[1])}">{e(txt)}</td><td data-label="Passende Arten">'
                      + ", ".join(f'<a href="{R}arten/{k}/index.html">{e(SP[k]["name"])}</a>' for k in keys) + "</td></tr>" for g, txt, keys in rows)
        out += (f' <div class="cmp-wrap" tabindex="0" role="region" aria-label="Überwinterung nach Gruppe, seitlich scrollbar"><table class="cmp"> '
                f'<thead><tr>{th}</tr></thead> <tbody>{trs}</tbody> </table></div>')
    if note:
        out += f' <p class="yeartext">{e(note)}</p>'
    return out + " </div> </section> "


def _ad(ad):
    """Werbung als reine Textlinks, nach den Ratschlägen (Ratgeber vor Produkt)."""
    if not ad:
        return ""
    h2, intro, links = ad
    lis = "".join(f'<p class="yeartext">Werbelink: <a href="{e(amazon(q))}" target="_blank" rel="sponsored nofollow noopener">{e(t)}<span aria-hidden="true">*</span>'
                  '<span class="sr-only"> (Werbelink, öffnet in neuem Fenster)</span></a></p>' for t, q in links)
    return f'<section class="block" aria-labelledby="h-kauf"> <div class="wrap"> <h2 id="h-kauf">{e(h2)}</h2> <p class="intro">{e(intro)}</p> {lis} {ADNOTE} </div> </section> '


def page_winter():
    R = "../../"
    for slug, d in WINTER.items():
        toc = "".join(f'<a href="#{s[0]}">{e(s[1])}</a>' for s in d["sections"]) + '<a href="#fragen">Fragen</a><a href="#quellen">Quellen</a>'
        secs = "".join(_section(R, s[0], s[1], s[2], s[3], s[4], s[5]) for s in d["sections"])
        faq = "".join(f'<details class="fold faqi" open data-fold><summary><h3>{e(q)}</h3></summary><p>{e(a)}</p></details>' for q, a in d["faq"])
        more = "".join(f'<li><a href="{h if h.startswith("https://") else R + h + "index.html"}"><b>{e(t)}</b><span>{e(x)}</span></a></li>' for h, t, x in d["more"])
        src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}{NEWWIN}</a></li>' for t, u in d["sources"])
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": d["title"], "inLanguage": "de-DE", "author": AUTHOR, "publisher": {"@id": ORG_ID},
               "datePublished": d.get("published", PUBLISHED), "dateModified": STAND_ISO, "citation": [u for _, u in d["sources"]]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]
        body = (head(R, fit_title(d.get("title_tag", d["title"])), d["desc"], f"ratgeber/{slug}/", "article", ld=ld) + nav(R, "garten") +
                '<main id="main" tabindex="-1"> ' + crumbs(R, [("Im Garten", "ratgeber/nuetzlinge/"), (d["nav"], f"ratgeber/{slug}/")]) +
                f'<section class="block page"> <div class="wrap"> <h1>{e(d["title"])}</h1> <p class="intro">{e(d["intro"])}</p> '
                f'<p class="merksatz"><b>Kurz gesagt:</b> {e(d["kurz"])}</p> <nav class="toc" aria-label="Auf dieser Seite">{toc}</nav> </div> </section> '
                f'{secs}{_ad(d.get("ad"))}'
                f'<section class="block" id="fragen" aria-labelledby="h-faq"> <div class="wrap"> <h2 id="h-faq">Häufige Fragen</h2> <div class="faq">{faq}</div> </div> </section> '
                f'<section class="block" aria-labelledby="h-mehr"> <div class="wrap"> <h2 id="h-mehr">Mehr dazu</h2> <ul class="explore">{more}</ul> </div> </section> '
                f'<section class="block" id="quellen" aria-labelledby="h-quellen"> <div class="wrap"> <h2 id="h-quellen">Quellen</h2> <ul class="morelinks">{src}</ul> '
                f'<p class="stand">Quellen abgerufen am {d.get("abgerufen", QUELLEN_STAND)}. Von <a href="{R}ueber/index.html" rel="author">Nico Schober</a> · Stand: {STAND_DE}. {e(d.get("hinweis", ""))}</p> </div> </section> </main> ' + footer(R))
        write(f"ratgeber/{slug}/index.html", body)
