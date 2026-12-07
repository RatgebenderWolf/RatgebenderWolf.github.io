#!/usr/bin/env python3
"""Bestehende Galeriebilder einmalig auf eindeutige Namen umstellen.

    IMG_8020.JPG  ->  2026-08-22_IMG_8020.JPG      (Datum = Aufnahmedatum)

Der alte Name bleibt in photos.json im Feld "original" erhalten. Umbenannt
werden der Eintrag in photos.json, die Ableitungen unter images/gallery/thumb/
und .../large/ sowie das Original in originals/, falls es hier liegt.

Datum: Feld "datum" des Eintrags, sonst exif.datum. Bilder ganz ohne Datum
bleiben wie sie sind (werden aufgelistet). Namen, die schon mit einem Datum
beginnen, bleiben ebenfalls.

    python3 tools/rename-photos.py              # nur anzeigen, nichts aendern
    python3 tools/rename-photos.py --ausfuehren # umbenennen, danach Galerie bauen

Vorher das Galerie-Werkzeug (tag-photos.py) schliessen — es haelt photos.json
im Speicher und wuerde beim Speichern die alten Namen zurueckschreiben.
"""

import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dateinamen import (ROOT, THUMB, LARGE, ORIG, DATUM_PRAEFIX_RE, DATUM_RE,
                        vergebene_staemme, name_mit_datum)

DATA = os.path.join(ROOT, "photos.json")
TOOLS = os.path.dirname(os.path.abspath(__file__))


def stamm(name):
    return os.path.splitext(name)[0]


def plan_erstellen(photos):
    belegt = vergebene_staemme(photos)
    plan, ohne_datum = [], []
    for p in photos:
        alt = p["datei"]
        if DATUM_PRAEFIX_RE.match(alt):
            continue
        datum = p.get("datum") or p.get("exif", {}).get("datum") or ""
        if not DATUM_RE.match(datum):
            ohne_datum.append(alt)
            continue
        belegt.discard(stamm(alt))          # der eigene alte Name zaehlt nicht
        neu = name_mit_datum(alt, datum, belegt)
        belegt.add(stamm(alt))              # bis zum Umbenennen noch belegt
        belegt.add(stamm(neu))
        plan.append((p, alt, neu))
    return plan, ohne_datum


def umbenennen(von, nach):
    if os.path.exists(nach):
        sys.exit(f"ABBRUCH: Ziel existiert schon: {nach}")
    os.rename(von, nach)


def main():
    ausfuehren = "--ausfuehren" in sys.argv[1:]

    with open(DATA, encoding="utf-8") as fh:
        daten = json.load(fh)
    photos = daten.get("photos", [])

    plan, ohne_datum = plan_erstellen(photos)

    for _, alt, neu in plan:
        print(f"  {alt:32} ->  {neu}")
    print(f"\n{len(plan)} Bild(er) umzubenennen.")
    if ohne_datum:
        print("Ohne Datum, bleiben unveraendert (Datum eintragen und erneut laufen lassen):")
        for x in ohne_datum:
            print("   ", x)
    if not plan:
        return
    if not ausfuehren:
        print("\nNur Vorschau. Umbenennen mit:  python3 tools/rename-photos.py --ausfuehren")
        return

    # Erst alle Dateien pruefen, dann umbenennen — kein halber Zustand
    for _, alt, neu in plan:
        for ordner in (THUMB, LARGE):
            ziel = os.path.join(ordner, stamm(neu) + ".webp")
            if os.path.exists(ziel):
                sys.exit(f"ABBRUCH: Ziel existiert schon: {ziel}")
        if os.path.exists(os.path.join(ORIG, neu)):
            sys.exit(f"ABBRUCH: Ziel existiert schon: {os.path.join(ORIG, neu)}")

    for p, alt, neu in plan:
        for ordner in (THUMB, LARGE):
            quelle = os.path.join(ordner, stamm(alt) + ".webp")
            if os.path.exists(quelle):
                umbenennen(quelle, os.path.join(ordner, stamm(neu) + ".webp"))
        # Original: gleicher Stamm, Endung kann abweichen (build-gallery ordnet ueber den Stamm)
        if os.path.isdir(ORIG):
            for f in os.listdir(ORIG):
                if os.path.isfile(os.path.join(ORIG, f)) and stamm(f) == stamm(alt):
                    umbenennen(os.path.join(ORIG, f),
                               os.path.join(ORIG, stamm(neu) + os.path.splitext(f)[1]))
        p.setdefault("original", alt)
        p["datei"] = neu

    tmp = DATA + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(daten, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, DATA)
    print(f"\n{len(plan)} Bild(er) umbenannt, photos.json gespeichert. Baue die Galerie …\n")

    for skript in ("build-gallery.py", "build-pages.py"):
        r = subprocess.run([sys.executable, os.path.join(TOOLS, skript)], cwd=ROOT)
        if r.returncode:
            sys.exit(f"{skript} ist fehlgeschlagen (Code {r.returncode}).")


if __name__ == "__main__":
    main()
