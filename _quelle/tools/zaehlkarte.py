"""Erzeugt static/downloads/zaehlkarte-insektensommer.pdf (A4) aus gtk.meta.zaehlkarte_html().

Aufruf aus _quelle/ nach einem Build:  python3 -m tools.zaehlkarte
Braucht WeasyPrint ab Version 70 (pip install weasyprint). Das PDF ist nach PDF/UA-1 ausgezeichnet: Struktur, Sprache, Titel
und Alternativtexte für Screenreader. Danach build.py erneut laufen lassen, damit es in dist/ landet.
"""
import os
from weasyprint import HTML
from gtk.config import OUT, STATIC
from gtk.meta import zaehlkarte_html


def main():
    dst = os.path.join(STATIC, "downloads", "zaehlkarte-insektensommer.pdf")
    pdf = HTML(string=zaehlkarte_html(), base_url=os.path.abspath(OUT) + "/").render(pdf_variant="pdf/ua-1")   # base_url: fonts/ relativ
    pdf.write_pdf(dst, pdf_variant="pdf/ua-1")
    print(f"PDF: {dst}, {len(pdf.pages)} Seite(n)")


if __name__ == "__main__":
    main()
