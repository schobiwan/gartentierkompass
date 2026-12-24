"""AVIF-Fassungen der Fotos: rund ein Drittel kleiner als WebP.
Aufruf in _quelle/ nach neuen oder geänderten Fotos: python3 -m tools.avif
Qualität 60 ist im Vergleich mit doppelter Vergrößerung nicht von der WebP-Vorlage zu unterscheiden."""
from pathlib import Path

from PIL import Image

from gtk.config import STATIC

for src in sorted(Path(STATIC, "photos").glob("*.webp")):
    Image.open(src).convert("RGB").save(src.with_suffix(".avif"), quality=60, speed=4)
