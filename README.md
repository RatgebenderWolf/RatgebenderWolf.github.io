> **Hinweis: KI-generierter Code**
>
> Dieses Projekt wurde mit KI (Claude Code von Anthropic) entwickelt. Der
> Quellcode wurde keinem manuellen Code-Review unterzogen, sondern
> ausschließlich durch automatisierte Tests (pytest) und praktische Erprobung
> geprüft. Nutzung auf eigene Verantwortung.

# RatgebenderWolf.github.io

Portfolio-Website von Ralf Hörhager — <https://ratgebenderwolf.github.io/>

Statisches HTML/CSS/JS. Wird von GitHub Pages direkt aus `main` ausgeliefert.

Die Seite gibt es zweisprachig unter getrennten Adressen. Gepflegt wird **je
Seite eine zweisprachige Quelle in `_src/`**, daraus schreibt
`tools/build-pages.py` beide Fassungen:

```
_src/projects.html   ←  hier bearbeitest du
      │
      ├──►  projects.html        https://ralfhoerhager.com/projects.html
      └──►  en/projects.html     https://ralfhoerhager.com/en/projects.html
```

## Struktur

```
_src/               QUELLEN — nur hier von Hand bearbeiten
_src/index.html     Startseite: Hero, Lebenslauf, Projekt-Previews, Kontakt
_src/projects.html  Zeitleiste aller Projekte
_src/projects/      Detailseite je Projekt
_src/gallery.html   Fotogalerie — Bildliste wird eingesetzt, nicht getippt
_src/404.html       Fehlerseite, zeigt beide Sprachen (siehe unten)

tools/build-pages.py    Quellen -> deutsche und englische Seiten + sitemap.xml
tools/build-gallery.py  Galerie bauen (Vorschaubilder + Bildliste)
tools/tag-photos.py     Galerie-Werkzeug: aufnehmen, verschlagworten, bauen
tools/ki_tags.py        KI-Vorschläge für Tags über OpenRouter
tools/dateinamen.py     eindeutige Bildnamen (Datum vorne), genutzt von tag-photos/rename-photos
tools/rename-photos.py  Bestand einmalig auf eindeutige Namen umstellen
tools/serve.py          lokaler Server ohne Browser-Cache

index.html, projects.html, gallery.html, …   ERZEUGT — nicht bearbeiten
en/…                                          ERZEUGT — nicht bearbeiten
sitemap.xml, robots.txt                       ERZEUGT

projekte.md         Quelle aller Projektinhalte — siehe unten
photos.json         Bilddaten: Datum, Ort, Tags, Beschreibungen
styles.css          gesamtes Layout
fonts.css           @font-face-Definitionen für die selbst gehosteten Schriften
fonts/              Archivo, Inter, IBM Plex Mono als woff2 (kein Google-CDN)
gallery.js          Filter, Suche, Seiten (27 Bilder) und Lightbox (nur auf der Galerie)
images/             profile.jpg
images/gallery/thumb/   800 px, für das Raster        (im Repo)
images/gallery/large/   1800 px, für die Lightbox     (im Repo)
originals/          Bild-Originale — NICHT im Repo, siehe .gitignore
cv-*.pdf            Lebenslauf — NICHT im Repo (enthält private Daten)
CNAME               eigene Domain für GitHub Pages
```

> **Die Dateien im Wurzelverzeichnis und in `en/` sind Ausgabe.** Änderungen
> dort überschreibt der nächste Lauf von `build-pages.py`. Alles Inhaltliche
> gehört nach `_src/`.

## Neue Fotos in die Galerie

Alles läuft über das **Galerie-Werkzeug** (`tools/tag-photos.py`, im Startmenü
als „Galerie-Werkzeug“). Ein Terminal ist nicht nötig:

1. **Bilder hinzufügen …** — Dateien wählen; sie werden nach `originals/`
   kopiert, danach baut das Werkzeug die Galerie und springt zum ersten neuen
   Bild. Die KI wird dabei **nicht** gefragt — erst per Knopf.
   Jedes Bild bekommt dabei einen **eindeutigen Namen**: das Aufnahmedatum
   aus dem EXIF (ohne EXIF: Dateidatum) kommt vorne dran, aus `IMG_0001.JPG`
   wird `2026-12-05_IMG_0001.JPG`; ist der Name schon vergeben, folgt `_2`,
   `_3` … Geprüft wird gegen `originals/`, `photos.json` und die
   veröffentlichten Bilder — so überschreibt ein neues `IMG_0001` nie ein
   altes, auch wenn die Originale nicht auf diesem Rechner liegen. Dasselbe
   Bild ein zweites Mal hinzuzufügen wird am Inhalt erkannt und übersprungen
   (soweit das Original hier in `originals/` liegt). Der ursprüngliche
   Kameraname bleibt in `photos.json` im Feld `"original"` erhalten und
   steht im Werkzeug neben dem Dateinamen
2. Ort, Tags, Beschreibung prüfen bzw. ergänzen, **Speichern**.
3. **Galerie bauen** — `build-gallery.py` + `build-pages.py`, Ausgabe im
   Protokollfenster. Ungespeichertes wird vorher gespeichert.
4. **Vorschau im Browser** — startet `tools/serve.py` und öffnet die Galerie.
5. Commit und Push von Hand.

Dasselbe von Hand:

```bash
cp ~/fotos/*.jpg originals/       # 1. Originale ablegen
python3 tools/build-gallery.py    # 2. Ableitungen + EXIF
python3 tools/tag-photos.py       # 3. Ort, Tags, Beschreibung ergänzen
python3 tools/build-gallery.py    # 4. Bildliste in _src/gallery.html
python3 tools/build-pages.py      # 5. beide Sprachfassungen schreiben
```

### Tag-Feld

Die Tags eines Bildes stehen als Kästchen in einem Eingabefeld:

- tippen → darunter erscheinen passende Tags („bau“ → „Baum (19)“), häufigste
  zuerst; gesucht wird in der deutschen Bezeichnung, am Wortanfang auch in der
  englischen
- **Tab** oder **Enter** übernimmt den markierten Vorschlag, **↑/↓** wählt
- passt keiner: „+ neuen Tag … anlegen“ — öffnet den Dialog, Deutsch ist
  ausgefüllt, nur noch die englische Bezeichnung eintragen
- **×** am Kästchen oder **Rücktaste** im leeren Feld entfernt einen Tag
- alle Tags umbenennen, übersetzen oder löschen: **Tags verwalten …**

### KI-Vorschläge für Tags

`tools/ki_tags.py` schickt das **Vorschaubild** (800 px, ohne Metadaten — die
Datei, die ohnehin online steht) mit der Tag-Liste, dem Ort und den
Aufnahmedaten an ein Bildmodell über [OpenRouter](https://openrouter.ai).

- **✦ KI-Vorschlag (Strg+K)** — für das aktuelle Bild. Passende vorhandene
  Tags kommen ins Tag-Feld, blau mit ✦ markiert; eigene Tags bleiben stehen.
  Die KI soll mindestens drei Tags liefern (vorhandene + neue).
- **Neue Tags** erscheinen als Knopf „+ Brücke“. Erst der Klick legt sie an —
  im gewohnten Dialog, deutsche und englische Bezeichnung schon ausgefüllt.
- **KI für alle ohne Tags …** — geht alle Bilder ohne Tags durch.
- Gespeichert wird wie immer erst mit **Speichern**. Die Statuszeile zeigt
  die Kosten (Standardmodell `google/gemini-2.5-flash-lite`: rund 0,02 Cent
  pro Bild).

Schlüssel und Modell unter **KI-Einstellungen …**; abgelegt in
`~/.config/ralf-galerie/openrouter.json` (außerhalb des Repos, nur für den
eigenen Benutzer lesbar). Die Umgebungsvariable `OPENROUTER_API_KEY` hat
Vorrang. Zum Ausprobieren ohne Oberfläche:
`python3 tools/ki_tags.py images/gallery/thumb/<bild>.webp`

### `originals/` liegt bewusst außerhalb von Git

Dort gehören die vollen Auflösungen hin (6000x4000, ~20 MB). `.gitignore`
schließt den Ordner aus, ins Repo kommen nur die Ableitungen unter
`images/gallery/thumb/` und `.../large/`. `build-gallery.py` bricht ab, falls
die Regel fehlt oder doch eine Originaldatei von Git erfasst wurde.

> **Backup nicht vergessen.** Bis jetzt war das Repo die zweite Kopie deiner
> Bilder. Das ist es nicht mehr — `originals/` existiert nur auf diesem Rechner
> und braucht eine eigene Sicherung (externe Platte oder Cloud).

### Welches Format für die Originale?

**Am besten die Kamera-JPEG oder ein TIFF, nicht PNG.** PNG transportiert die
EXIF-Daten unzuverlässig: ein Bild mit 9 EXIF-Feldern behält nach dem PNG-Export
oft **null** davon — damit fällt die automatische Übernahme von Aufnahmedatum
und Kameramodell aus. TIFF ist bei 6000x4000 nicht größer und behält alles.

Verarbeitet werden `.jpg`, `.jpeg`, `.tif`, `.tiff`, `.png` und `.webp`. Fehlt
EXIF, bleiben die Felder leer und lassen sich in `tag-photos.py` eintragen.

### Was `build-gallery.py` erledigt

- erzeugt fehlende Vorschaubilder; vorhandene und aktuelle werden übersprungen
- korrigiert die Ausrichtung nach EXIF (Hochformat wird richtig gedreht)
- entfernt alle Metadaten aus den veröffentlichten Fassungen — Kameramodell,
  Aufnahmezeit und potenziell GPS bleiben in den Originalen und gehen nicht online
- liest Datum, Kamera, Objektiv, Brennweite, Blende, Belichtungszeit und ISO aus
  und trägt sie ein — **immer nur in leere Felder**, eigene Angaben bleiben stehen
- fehlt zu einem Eintrag das Original (z. B. auf einem frisch geklonten
  Rechner ohne `originals/`), **bleibt das Bild auf der Seite**, solange
  Vorschau und Großbild unter `images/gallery/` liegen; seine EXIF-Angaben
  bleiben unverändert. Neue Bilder lassen sich so auch ohne die alten
  Originale hinzufügen. Entfernt wird ein Eintrag erst, wenn auch die
  Ableitungen fehlen — so wie nach „Bild entfernen“
- ordnet über den Dateistamm zu: ersetzt du `foo.webp` durch `foo.png`, behält
  das Bild seine Tags und Beschreibungen
- schreibt Kamera und Aufnahmedaten als `data-cam` / `data-exif` ins Markup —
  daraus baut die Lightbox ihre Unterschrift
- schreibt die Bildliste in `gallery.html` zwischen die `GALLERY`-Marker
- listet auf, wo noch Angaben fehlen

**Wichtig:** `_src/gallery.html` zwischen den `GALLERY`-Markern nicht von Hand
bearbeiten, der nächste Lauf überschreibt das. Inhalte gehören in `photos.json`.

### Verschlagworten mit `tag-photos.py`

Öffnet ein Fenster und geht die Bilder der Reihe nach durch:

- Vorschau, darunter Dateiname und die EXIF-Zeile
- Gepflegt werden **Datum, Ort, Kamera und Tags**; die Beschreibung ist optional
- Datum mit Formatprüfung, Ort als Auswahlliste aller bisherigen Orte
- Tags als Ankreuzfelder, **die häufigsten zuerst**, mit Nennungszahl
- neue Tags anlegen — fragt die englische Bezeichnung ab
- **„Tags verwalten …"** — Kennung und Bezeichnungen ändern oder einen Tag
  löschen. Beim Umbenennen ziehen alle Bilder automatisch mit, beim Löschen
  wird vorher angezeigt, wie viele Bilder betroffen sind
- **„Bild entfernen …"** — siehe unten
- Kamera aus dem EXIF, überschreibbar; daneben steht, ob der Wert abweicht
- **„Ort + Tags übernehmen" (Strg+D)** kopiert Ort und Tags vom zuvor bearbeiteten Bild — spart bei einer Serie aus einem
  Shooting die meiste Arbeit. Das **Datum bleibt stehen**: es stammt aus dem EXIF
  des jeweiligen Bildes und wäre sonst überschrieben
- „Nächstes unvollständiges" springt gezielt zu den Lücken
- **Geschrieben wird nur auf Knopfdruck** (oder Strg+S). Blättern, Filtern und
  Tag-Änderungen bleiben bis dahin im Arbeitsspeicher; oben zeigt
  „● ungespeichert" an, dass etwas aussteht. Beim Schließen wird nachgefragt

Die Kamera erscheint danach in der Galerie am Ende der Tag-Zeile und ist über
die Freitextsuche auffindbar („canon", „55-250").

### Beschreibung ist optional

Die Felder `de` und `en` dürfen leer bleiben — ein Bild gilt auch ohne sie als
vollständig. Ist eine Beschreibung eingetragen, wird sie als Alt-Text und
Bildunterschrift verwendet. Ist sie leer, entsteht der Text beim Bauen aus Tags,
Ort und Datum:

```
mit Beschreibung:  alt="Blick über die Donau kurz nach Sonnenuntergang"
ohne:              alt="Donau, HDR, Landschaft, Sonnenuntergang · Ybbs · 22.08.2026"
```

Die Oberfläche zeigt unter den Feldern an, welcher Rückfalltext greifen würde.
Die Kamera steht nur in der sichtbaren Unterschrift, nicht im Alt-Text — sie
beschreibt nicht den Bildinhalt.

### Wo welcher Text erscheint

| | Raster | Lightbox |
|---|---|---|
| Datum und Ort | ✓ | — |
| Tags | ✓ | — |
| Kamera | ✓ | Zeile 1 |
| Blende, Zeit, Brennweite, ISO | — | Zeile 1 |
| Position (z. B. `6/31`) | — | Zeile 2 |
| Beschreibung | Alt-Text | Alt-Text |

Die Unterschrift im geöffneten Bild hat also zwei Zeilen:

```
Canon EOS 2000D · ƒ/5,6 · 1/400 · 194 mm · ISO 200
6/31
```

Aufbau der ersten Zeile wie im Info-Feld gängiger Foto-Programme: ƒ-Zeichen,
Belichtungszeit ohne Einheit, Dezimalkomma. Sie wird **nicht** übersetzt — sie
besteht nur aus Zahlen und Einheiten. Fehlt das EXIF (etwa bei einem
GIMP-PNG-Export), bleibt nur die Kamera stehen; fehlt auch die, entfällt die
Zeile ganz.

### Bilder entfernen

Über **„Bild entfernen …"** in der Oberfläche, mit zwei Möglichkeiten:

| | was passiert |
|---|---|
| **Nur von der Seite nehmen** | Original wandert nach `originals/_ausgeblendet/`, Eintrag und Vorschaubilder verschwinden. Zum Zurückholen die Datei eine Ebene hoch verschieben und neu bauen. |
| **Endgültig löschen** | Original wird von der Platte entfernt. Zweite Rückfrage, kein Zurück. |

Nur den Eintrag zu löschen würde nicht reichen: `build-gallery.py` liest den
Ordner `originals/` und nähme das Bild beim nächsten Lauf wieder auf. Deshalb
muss die Datei mit weg — Unterordner werden beim Bauen übersprungen.

### photos.json

Zwei Blöcke. Oben die **Tag-Tabelle** — jede Kennung einmal mit ihren
Bezeichnungen:

```json
"tags": {
  "motorsport": { "de": "Motorsport", "en": "Motorsport" },
  "naesse":     { "de": "Nässe",      "en": "Wet" }
}
```

Darunter die **Bilder**, die nur noch auf die Kennungen verweisen:

```json
{
  "datei":  "IMG_7224.JPG",
  "datum":  "2026-08-15",
  "ort":    "Melk",
  "kamera": "Canon EOS 2000D",
  "tags":   ["auto", "driften"],
  "de":     "",
  "en":     "",

  "exif": {
    "datum": "2026-08-15", "kamera": "Canon EOS 2000D",
    "objektiv": "EF-S55-250mm f/4-5.6 IS STM",
    "brennweite": "194 mm", "blende": "f/5.6",
    "belichtung": "1/400 s", "iso": "200"
  }
}
```

**Der Block `exif` gehört dem Skript, alles darüber dir.**

`exif` spiegelt, was in der Bilddatei steht, und wird bei jedem Lauf neu
geschrieben — Änderungen dort gehen verloren. `datum` und `kamera` daneben sind
das, was auf der Seite erscheint: beim ersten Lauf aus dem EXIF übernommen,
danach nie wieder angefasst.

Dadurch bleibt der Originalwert erhalten, und die Oberfläche zeigt neben beiden
Feldern an, ob du sie geändert hast:

```
DATUM   [2026-08-11]   geändert · EXIF: 2026-08-04   [↺]
KAMERA  [Canon EOS 2000D]   = EXIF
```

Der Knopf ↺ setzt das Feld auf den EXIF-Wert zurück. Hat die Datei keine
Metadaten, steht dort „kein EXIF-Wert".

`datum` und `ort` dürfen leer bleiben — die Filter zeigen solche Bilder dann
unter „ohne Datum" bzw. „ohne Ortsangabe". Die Jahres- und Orts-Auswahllisten
bauen sich selbst aus den vorhandenen Werten auf; neue Orte erscheinen also
automatisch im Filter.

Neue Tags brauchen einmalig eine Übersetzung im Block `"tags"` oben in der
Datei. Fehlt sie, warnt das Build-Skript und zeigt den Tag-Namen unübersetzt an.

## Zweisprachigkeit

In der Quelle stehen beide Sprachen nebeneinander, je in einem `<span>`:

```html
<span class="lang-de" lang="de">Projekte</span><span class="lang-en" lang="en">Projects</span>
```

`build-pages.py` schreibt daraus zwei Seiten: in der deutschen bleibt der
Inhalt der `lang-de`-Hülle und die `lang-en`-Hülle verschwindet samt Text,
in der englischen umgekehrt. **Die Hülle selbst fällt weg** — im Ergebnis steht
nur noch `Projekte` bzw. `Projects`.

Trägt die Hülle weitere Klassen (`class="tag mono lang-de"`), bleibt das
Element erhalten und verliert nur die `lang-de`-Klasse.

**Beim Ergänzen von Inhalten immer beide Sprachen pflegen** — sonst fehlt der
Text in einer der beiden Fassungen ersatzlos.

### Angaben, die kein Element umschließen kann

`<title>` und `<meta>` haben keinen Inhalt zum Umhüllen. Dort steht die
Übersetzung in `data-en`:

```html
<title data-en="Projects — Ralf Hörhager">Projekte — Ralf Hörhager</title>
<meta name="description" content="Projekte von …" data-en="Projects by …">
```

Fehlt `data-en`, meldet das Build-Skript die Datei am Ende seines Laufs. Ohne
die Angabe bekäme die englische Seite einen deutschen Suchmaschinen-Text.

Dasselbe Muster für Attribute in der Galerie: `data-alt-de`/`data-alt-en` und
`data-ph-de`/`data-ph-en` werden beim Bauen zu `alt` bzw. `placeholder`
zusammengezogen.

### Warum getrennte Adressen

Früher lagen beide Sprachen in derselben Datei und ein Umschalter blendete eine
davon per CSS aus, gemerkt im `localStorage`. Das hatte drei Nachteile:

- **Suchmaschinen sahen nur Deutsch.** Die englische Fassung hatte keine eigene
  Adresse und war damit nicht auffindbar.
- **Nicht teilbar.** Ein Link führte immer zur deutschen Ansicht.
- **Über `file://` kaputt.** Beim Öffnen per Doppelklick gibt der Browser jeder
  Datei einen eigenen `localStorage`, die Sprachwahl galt also nur für die
  eine Seite.

Jetzt steht die Sprache in der Adresse, `<html lang>` stimmt, und beide
Fassungen verweisen per `hreflang` aufeinander. Es gibt kein JavaScript für
die Sprachwahl mehr und **nichts wird auf dem Gerät gespeichert** — weder
Cookie noch `localStorage`.

### Verweise

Der Generator macht alle internen Verweise site-absolut: aus `../fonts.css`
wird `/fonts.css`, aus `projects.html` wird `/projects.html` bzw.
`/en/projects.html`. So muss niemand nachrechnen, dass die englischen Seiten
eine Ebene tiefer liegen. Gemeinsame Dateien (CSS, Bilder, PDF) bekommen nie
ein `/en` davor.

### `404.html`

GitHub Pages nutzt für die gesamte Website nur die eine Datei im
Wurzelverzeichnis — ein `en/404.html` würde nie ausgeliefert. Diese Seite wird
deshalb einmal gebaut und zeigt beide Sprachen untereinander, ohne Umschalter.

## Projekte

`projekte.md` ist die Quelle der Projektinhalte. Die Regel dahinter:

> **Auf den Projektseiten steht nur, was in `projekte.md` steht.**

Damit gibt es genau eine Stelle, an der entschieden wird, was öffentlich ist —
gerade bei Arbeiten mit Sperrfrist oder Firmenbezug. Alles, was dort fehlt
(Zahlen, Werkzeuge, Firmennamen, Zeitpunkte), gehört auch nicht auf die Seite.
Anders als bei der Galerie gibt es dafür **kein Skript**: `projects/*.html` wird
von Hand gepflegt, `projekte.md` ist die inhaltliche Vorgabe, nicht der Input
eines Generators.

Reihenfolge auf der Zeitleiste = Reihenfolge in `projekte.md` (neueste zuerst).

### Neues Projekt hinzufügen

1. Abschnitt in `projekte.md` ergänzen — an der chronologisch richtigen Stelle.
2. Eine bestehende Datei in `_src/projects/` als Vorlage kopieren.
3. `<title>` und `meta description` anpassen — **beide Sprachen**, englisch über
   `data-en`. `canonical`, `og:url` und `hreflang` setzt das Build-Skript selbst.
4. Eintrag in der Zeitleiste in `_src/projects.html` ergänzen (neueste zuerst).
5. `detail-nav` (vorheriges/nächstes Projekt) der **beiden** Nachbarseiten anpassen.
6. Gegebenenfalls eine Preview-Karte in `_src/index.html` ergänzen — dort stehen
   die drei neuesten Projekte.
7. `python3 tools/build-pages.py` — schreibt die Seiten und die `sitemap.xml`.

Englische Texte sind Übersetzungen der deutschen Angaben aus `projekte.md` —
beim Ergänzen also immer beide Sprachen schreiben, siehe *Zweisprachigkeit*.

## Aktualitätsstempel

Jede Seite zeigt im Fuß, wann sie zuletzt aktualisiert wurde. Zusätzlich steht
das Datum dort, wo es am ehesten jemanden interessiert:

| Quelle | zusätzlich |
|---|---|
| `_src/index.html` | Zeile „Stand …" unter der Überschrift *Lebenslauf* |
| `_src/projects.html` | Zeile „Stand …" unter *Zeitleiste* |
| `_src/projects/*.html` | Zeile *Zuletzt aktualisiert* in der Angabenliste |
| `_src/datenschutz.html` | „Stand …" am Ende des Textes |

Das Datum wird **von Hand** gepflegt — es gibt kein Skript dafür. Beim Ändern
einer Seite also das `<time datetime="JJJJ-MM-TT">` mitziehen; es steht in jeder
Datei einmal im Fuß und gegebenenfalls einmal im Inhalt. Alle Stellen finden:

```bash
grep -rn 'datetime="20' _src/
```

## Lokal ansehen

```bash
python3 tools/build-pages.py
python3 tools/serve.py
```

Dann <http://localhost:8000> öffnen — die englische Fassung unter
<http://localhost:8000/en/>.

**Nicht per Doppelklick öffnen.** Über `file://` funktionieren die
site-absoluten Verweise (`/styles.css`) nicht, die Seite käme ohne Layout.
