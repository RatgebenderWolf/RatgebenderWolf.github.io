"""Eindeutige Dateinamen fuer Galeriebilder.

Kameras zaehlen IMG_0001 … IMG_9999 und fangen dann wieder von vorn an, zwei
Kameras erzeugen ohnehin dieselben Namen. Fuer build-gallery.py ist der
Dateistamm aber die Kennung eines Bildes (gleicher Stamm = Bild ersetzen).
Deshalb bekommt jedes Bild das Aufnahmedatum vorne dran und notfalls _2, _3 …
hinten:  IMG_0001.JPG  ->  2026-12-05_IMG_0001.JPG

Der urspruengliche Name bleibt in photos.json im Feld "original" erhalten.

Genutzt von tag-photos.py ("Bilder hinzufuegen …") und rename-photos.py
(einmaliges Umbenennen des Bestands).
"""

import datetime
import hashlib
import os
import re

from PIL import Image

ROOT  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THUMB = os.path.join(ROOT, "images", "gallery", "thumb")
LARGE = os.path.join(ROOT, "images", "gallery", "large")
ORIG  = os.path.join(ROOT, "originals")
AUSGEBLENDET = "_ausgeblendet"

DATUM_PRAEFIX_RE = re.compile(r"^\d{4}-\d{2}-\d{2}_")
DATUM_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def aufnahmedatum(pfad):
    """YYYY-MM-DD aus dem EXIF (DateTimeOriginal, sonst DateTime), sonst Dateidatum."""
    try:
        with Image.open(pfad) as im:
            ex = im.getexif()
            wert = ex.get_ifd(0x8769).get(36867) or ex.get(306) or ""
        if isinstance(wert, bytes):
            wert = wert.decode("ascii", "ignore")
        m = re.match(r"(\d{4}):(\d{2}):(\d{2})", str(wert).strip())
        if m and m.group(1) != "0000":
            return "-".join(m.groups())
    except Exception:
        pass
    return datetime.date.fromtimestamp(os.path.getmtime(pfad)).isoformat()


def vergebene_staemme(photos):
    """Alle Dateistaemme, die schon belegt sind — auch ohne Original auf diesem Rechner."""
    staemme = {os.path.splitext(p["datei"])[0] for p in photos}
    for ordner in (ORIG, os.path.join(ORIG, AUSGEBLENDET), THUMB, LARGE):
        if os.path.isdir(ordner):
            staemme.update(os.path.splitext(f)[0] for f in os.listdir(ordner))
    return staemme


def name_mit_datum(name, datum, belegt):
    """IMG_0001.JPG + 2026-12-05 -> 2026-12-05_IMG_0001.JPG, bei Kollision …_2.JPG.

    Hat der Name schon ein Datum vorne, kommt keins dazu.
    """
    stamm, endung = os.path.splitext(name)
    if not DATUM_PRAEFIX_RE.match(stamm):
        stamm = f"{datum}_{stamm}"
    kandidat, n = stamm, 2
    while kandidat in belegt:
        kandidat = f"{stamm}_{n}"
        n += 1
    return kandidat + endung


def eindeutiger_name(quelle, belegt):
    """Neuer Name fuer eine Datei, die gerade hinzugefuegt wird."""
    return name_mit_datum(os.path.basename(quelle), aufnahmedatum(quelle), belegt)


def datei_hash(pfad):
    h = hashlib.sha256()
    with open(pfad, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()
