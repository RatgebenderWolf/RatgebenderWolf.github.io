# Changelog

Was an der Website geändert wurde und warum — neueste Einträge oben.
Gedacht als Einstieg für spätere Arbeitssitzungen (auch für Claude Code):
erst hier lesen, dann `README.md` für den Aufbau.

Grundregel aus der README: **nur `_src/` von Hand bearbeiten**, danach
`python3 tools/build-pages.py`. Die Dateien im Wurzelverzeichnis und in `en/`
sind Ausgabe. Wird doch einmal direkt in der Ausgabe geändert (z. B. schnell
im Browser getestet), die Änderung nach `_src/` übernehmen und neu bauen.

## 2026-12-08

### ARCTA: Link zum öffentlichen Repository
- Das Repository https://github.com/RatgebenderWolf/ARCTA ist jetzt
  öffentlich. Verlinkt auf der Detailseite
  (`_src/projects/arcta-funkprotokoll.html`): Satz am Ende des ersten
  Beschreibungsabsatzes (DE/EN) und neue Zeile „Quellcode“ / „Source code“
  in der Projekt-Infoliste
- „Zuletzt aktualisiert“ der Detailseite (Infoliste und Fußzeile) auf
  08.12.2026

### ARCTA: Titel „Prototyp und Evaluierung“
- Projekt 2 war Aufbau und Evaluierung des ersten ARCTA-Prototyps, nicht
  „ARCTA“ als abgeschlossenes Gesamtsystem (die Arbeit daran geht in der
  Masterarbeit weiter). Der alte Titel „ARCTA — Automated Radio
  Communication Transcription & Analysis“ war daher irreführend
- Neuer Titel „ARCTA — Prototyp und Evaluierung“ / „ARCTA — Prototype and
  Evaluation“: `<h1>`, `<title>`, `og:title` der Detailseite, Zeitleiste
  (`_src/projects.html`) und Karte auf der Startseite
- Kurzbeschreibungen (Zeitleiste, Startseite, `meta description`,
  `og:description`) nennen jetzt den ersten Prototyp; der ausgeschriebene
  Name steht in der Zeitleisten-Beschreibung. Beschreibungstext der
  Detailseite unverändert

### Kopfzeile: seitlicher Abstand auf schmalen Bildschirmen
- Auf dem Handy bzw. in schmalen Fenstern lagen Name und Menü direkt am
  linken Rand, der DE/EN-Schalter am rechten. Ursache: `<nav class="wrap nav">`
  — `.nav{ padding:1.1rem 0 }` (und in der 560-px-Regel `padding:0.9rem 0
  0.6rem`) setzte als Kurzwert den seitlichen Abstand von `.wrap` (1.5rem)
  auf 0. Jetzt nur `padding-top`/`padding-bottom`, die Kopfzeile fluchtet
  wieder mit dem Inhalt darunter
- Gleicher Fehler bei `.notfound` (404-Seite, `wrap notfound`) behoben
- Merkregel: Auf Elementen mit `.wrap` keinen `padding`-Kurzwert verwenden

## 2026-12-07

### Buttons einheitlich, mit „3D“-Effekt
- Alle `.btn` sehen gleich aus wie bisher „Kontakt“: durchsichtig, schwarzer
  Rahmen und Text; beim Hovern schwarz mit heller Schrift. Variante
  `.btn.primary` (schwarz gefüllt) entfernt — CSS und Markup in
  `_src/index.html` und `_src/404.html`
- „3D“: harter Versatzschatten (3 px, schwarz); Hover hebt den Button um
  1 px an, Schatten wird blau; Klick drückt ihn ein (Schatten weg).
  Dazu `background:transparent` und `cursor:pointer` — wichtig für den
  `<button>` „Filter zurücksetzen“ in der Galerie — und ein sichtbarer
  Fokusrahmen für die Tastatur. `prefers-reduced-motion` greift weiter

### Startseite: Masterarbeit in „Aktuelle Arbeiten“
- Vorschau-Karte zur Masterarbeit (verlinkt) ersetzt die Anomalieerkennung
  bei Industrieöfen. Reihenfolge chronologisch nach Beginn, neueste zuerst:
  Masterarbeit (11.2026), ARCTA (03.2026), AI Plywood (02.2026)
- Hero: Zeile „stand 04.10.2026“ über dem Namen entfernt (Klartext, kein
  `<time>` — war beim Datums-Update übersehen worden). Datumsangaben der
  Startseite jetzt nur noch: „Stand“ beim Lebenslauf und „Zuletzt
  aktualisiert“ in der Fußzeile, beide 07.12.2026

### Masterarbeit als neues Projekt, Studientext angepasst, KI-Hinweis
- Neue Detailseite `_src/projects/masterarbeit-asr-llm-funk.html`
  („Evaluating Knowledge-Based LLM Post-Correction for Automatic Speech
  Recognition of Dialectal Fire Department Radio Communications in Lower
  Austria“), Status laufend, Beginn 11.2026 mit Einreichung des Exposés.
  Überblick statt Volltext: Problem, Forschungsfragen, Vorgehen
  (Ablation, Bootstrap-Konfidenzintervalle, Entitäten-Fehlerrate), eigener
  Datensatz (2×2: Dialekt/Hochdeutsch × Mikrofon/Funk), Wissensbasis
  (Bezirk Melk), Zeitplan, Abgrenzung. Verweist auf die ARCTA-Seite
- Inhalte aus dem Exposé (`Exposé_v2.1_EN.pdf`) übernommen, die PDF danach
  aus dem Projekt gelöscht. **Bewusst nicht übernommen:** Matrikelnummer,
  Namen der Betreuer, Literaturliste, Hypothesen im Detail
- Zeitleiste (`_src/projects.html`): Eintrag ganz oben, verlinkt; Stand und
  Meta-Beschreibung aktualisiert
- Startseite, Lebenslauf: Beschreibung des Masterstudiums neu — „Akademisches
  Masterprogramm rund um Konzeption, Design, Entwicklung und Test von
  Systemen für die Industrie der Zukunft“ (DE/EN); Stand aktualisiert
- `README.md`: Hinweis „KI-generierter Code“ an den Anfang gestellt

### Galerie bauen ohne vollständiges `originals/`
- Anlass: frischer Clone, `originals/` fehlt auf diesem Rechner. Bisher hätte
  `build-gallery.py` dann alle Einträge ohne Originaldatei als verwaist aus
  `photos.json` gelöscht — beim Hinzufügen neuer Bilder wären alle 82
  bisherigen Fotos samt Tags aus der Galerie verschwunden
- Jetzt: Einträge ohne Original bleiben, solange `thumb/` und `large/`
  vorhanden sind; ihr `exif`-Block wird nicht angefasst. Gelöscht wird nur,
  wenn auch die Ableitungen fehlen (passt zu „Bild entfernen“ in
  `tag-photos.py`, das die Ableitungen mitlöscht). Fehlender Ordner
  `originals/` ist kein Abbruchgrund mehr
- Geprüft: Lauf ohne `originals/` ändert weder `photos.json` noch
  `_src/gallery.html`; in einer Kopie ein Testbild ergänzt → 83 Bilder
- Hinweis: Die Originale liegen nicht auf diesem Rechner — Backup prüfen

### Eindeutige Dateinamen beim Hinzufügen von Bildern
- Anlass: Die Kamera nummeriert `IMG_0000` … und wiederholt Namen. Bisher
  wurde ein gleichnamiges Bild übersprungen — oder, ohne Originale auf dem
  Rechner, hätte es das veröffentlichte Bild samt Tags ersetzt
- `tools/tag-photos.py`, „Bilder hinzufügen …“: neuer Name
  `YYYY-MM-DD_<alter Name>` (Aufnahmedatum aus EXIF `DateTimeOriginal`, sonst
  `DateTime`, sonst Dateidatum), bei Kollision `_2`, `_3` … Belegte Namen
  aus `originals/` (inkl. `_ausgeblendet/`), `photos.json`, `thumb/`, `large/`.
  Hat ein Name schon ein Datum vorne, kommt keins dazu
- Exakte Duplikate (SHA-256) gegen `originals/` und innerhalb der Auswahl
  werden übersprungen
- Hilfsfunktionen liegen in `tools/dateinamen.py` (auch für das Skript unten)
- Ursprünglicher Kameraname bleibt in `photos.json` im neuen Feld
  `"original"`; das Werkzeug legt den Eintrag dafür schon beim Hinzufügen an
  und zeigt „(Original: IMG_0001.JPG)“ neben dem Dateinamen.
  `build-gallery.py` setzt `"original"` auch bei von Hand nach `originals/`
  kopierten Bildern
- Bestand umbenennen: `tools/rename-photos.py` (ohne Option nur Vorschau,
  `--ausfuehren` benennt `photos.json`-Eintrag, `thumb/`, `large/` und ggf.
  das Original um und baut danach Galerie und Seiten). Datum aus `datum`,
  sonst `exif.datum`; Bilder ohne Datum bleiben unverändert
- **Ausgeführt:** 87 von 88 Bildern umbenannt (inkl. 6 neuer vom 11.10.2026),
  alle mit `"original"`. Offen: `IMG_4018_bearbeitet.JPG` hat kein Datum —
  Datum eintragen, dann `rename-photos.py --ausfuehren` erneut

## 2026-10-08

### Datenschutzerklärung geprüft, Fehler im Build-Skript behoben
- Datenschutzerklärung gegen den aktuellen Stand geprüft — alle Aussagen
  stimmen weiter, **kein Textänderungsbedarf**: keine Ressourcen von fremden
  Hosts (Schriften liegen unter `fonts/`), keine Cookies / kein
  `localStorage` (die Galerie-Seiten stehen nur im URL-Hash), kein
  Kontaktformular (das `<form>` der Galerie ist nur die Filterleiste),
  Domain zeigt auf GitHub Pages (185.199.108–111.153), veröffentlichte
  Bilder ohne EXIF. Die KI-Verschlagwortung betrifft nur eigene Fotos auf
  dem eigenen Rechner, keine Besucherdaten
- `tools/build-pages.py`: verschachtelte `<span>` in Sprach-Hüllen wurden
  falsch geschlossen — das `</span>` eines inneren `<span class="mono">`
  schloss die Hülle, der Folgetext lief in Mono weiter. Jetzt kommt jedes
  `<span>` auf den `unwrap`-Stapel. Betroffen waren `datenschutz.html` und
  `projects/arcta-funkprotokoll.html` (je DE/EN)

### Hinweisbanner „Seite im Aufbau“ abgeschaltet
- Block `<div class="disclaimer" role="note">` aus allen 15 Quellen in
  `_src/` entfernt, Seiten neu gebaut
- CSS `.disclaimer` in `styles.css` bleibt (mit Kommentar), damit das Banner
  sich schnell wieder einschalten lässt. Markup zum Wiedereinsetzen, direkt
  nach dem Skip-Link:
  ```html
  <div class="disclaimer" role="note">
    <span class="lang-de" lang="de"><strong>Hinweis</strong> Diese Website befindet sich im Aufbau. Angaben können unvollständig, veraltet oder fehlerhaft sein.</span>
    <span class="lang-en" lang="en"><strong>Note</strong> This website is still under construction. Information may be incomplete, outdated or incorrect.</span>
  </div>
  ```

### Galerie-Werkzeug: Tag-Feld statt Ankreuzliste, KI nur auf Knopfdruck
Rückmeldung des Nutzers nach dem ersten Test.

- „Bilder hinzufügen …“ fragt die KI **nicht** mehr automatisch (vorher
  Rückfrage + Versand) — nur noch Hinweis in der Statuszeile
- Tag-Ankreuzliste (alle 27+ Tags) ersetzt durch ein **Tag-Feld**: gesetzte
  Tags als Kästchen mit ×, dahinter Eingabe mit Vorschlagsliste
  (Präfix-Treffer zuerst, nach Häufigkeit), Tab/Enter übernimmt, ↑/↓ wählt,
  Rücktaste im leeren Feld entfernt den letzten Tag, unbekannter Text →
  „+ neuen Tag anlegen“ (Dialog, Fokus gleich auf Englisch)
  Technik: `tk.Text` mit eingebetteten Frames (bricht von selbst um);
  beim Neuzeichnen nur bis zum Eingabefeld löschen, sonst zerstört Tk es.
  Zustand in `self.gesetzt` statt `self.tag_vars`
- Eingabezeile „Tag anlegen“ entfällt; „Tags verwalten …“ sitzt jetzt neben
  dem Tag-Feld
- `ki_tags.py`: Anweisung verlangt **mindestens 3 Tags** (`MIN_TAGS`),
  notfalls mit neuen ergänzt

### Galerie-Werkzeug: KI-Tags und Werkzeugleiste
Ziel: Tags per KI vorschlagen lassen und kein Terminal mehr für die Galerie.
Entscheidungen des Nutzers: Cloud erlaubt, Anbieter **OpenRouter**, KI darf
neue Tags vorschlagen (jeder Tag DE/EN), Oberfläche bleibt Tkinter, Commit
und Push bleiben **manuell** (nicht ins Werkzeug).

- `tools/ki_tags.py` (neu): OpenRouter-Aufruf nur mit Standardbibliothek
  (`urllib`). Schickt das 800-px-Vorschaubild + Tag-Liste + Ort + EXIF-Zeile,
  erwartet JSON `{"tags": [...], "neue_tags": [{"de","en"}]}`. Filtert
  unbekannte Kennungen, max. 3 neue Tags, liest `usage.cost`.
  Konfiguration: `~/.config/ralf-galerie/openrouter.json` (chmod 600) oder
  `OPENROUTER_API_KEY`. Standardmodell `google/gemini-2.5-flash-lite`
- `tools/tag-photos.py`: Werkzeugleiste (Bilder hinzufügen, Galerie bauen,
  Vorschau, KI für alle ohne Tags, KI-Einstellungen), Knopf „✦ KI-Vorschlag“
  (Strg+K), ✦-Markierung, Knöpfe für neue Tag-Vorschläge,
  Protokollfenster. KI und Skripte laufen in Threads; während eines Builds
  ist das Fenster gesperrt (`grab_set`), danach wird `photos.json` neu
  geladen. KI ergänzt Tags nur, wählt nie ab; gespeichert wird nur per Knopf
- `tools/serve.py` (neu): lokaler Server mit `Cache-Control: no-store`
- Startmenü-Eintrag `~/.local/share/applications/galerie-werkzeug.desktop`
  (außerhalb des Repos)
- Getestet: KI-Ablauf mit simulierter API-Antwort auf einer Kopie von
  `photos.json`, „Galerie bauen“ aus dem Fenster. **Noch nicht** gegen die
  echte OpenRouter-API getestet (Schlüssel lag nicht vor)

### Galerie: Seiten mit je 27 Bildern
Bei 75 Bildern wurden alle Vorschaubilder auf einmal geladen.

- `gallery.js`: nach Filter und Sortierung werden nur 27 Treffer je Seite
  angezeigt (`PER_PAGE`). Ausgeblendete Bilder haben `loading="lazy"` und
  werden deshalb gar nicht geladen
- Seite steht in der Adresse: `#seite-2` (DE) bzw. `#page-2` (EN) —
  Zurück-Taste, Neuladen und Links funktionieren; Seite 1 ohne Hash
- Filter/Suche/Sortierung ändern → zurück auf Seite 1; Zähler zeigt
  „75 Bilder · Seite 2 von 3“
- Lightbox blättert weiter durch **alle** Treffer, über Seitengrenzen
  hinweg; beim Schließen springt das Raster auf die Seite des letzten Bildes
- `_src/gallery.html`: `<nav class="pager" id="fPager">` nach der Bildliste
  (außerhalb der `GALLERY`-Marker, `build-gallery.py` überschreibt sie also
  nicht); ohne JavaScript bleibt sie leer und alle Bilder stehen untereinander
- `styles.css`: Abschnitt `gallery pages` (`.pager`, `.pager-btn`)

### Startseite und 404 überarbeitet
Die Änderungen wurden zuerst direkt in `index.html` / `404.html` gemacht und
dann nach `_src/` übernommen, mit englischer Übersetzung.

- Rolle: „Masterstudent Interactive Technologies und Projekttechniker bei der
  Firma Doka“; Einleitung jetzt zur Arbeit bei Doka (Werkzeuge, Prozesse,
  Anlagen zum Thema Schalung)
- Master-Eintrag: „University of Applied Sciences St. Pölten“ (EN: „St. Pölten
  University of Applied Sciences“). Der Bachelor-Eintrag heißt noch
  „Fachhochschule St. Pölten“ — offen, ob angleichen
- Doka-Eintrag: „Projektmanagement“ → „Projektleitung“
- Skills: „Large Language Models (LLM)“, „Computer-Aided Design (CAD)“, neu
  „Projektmanagement“ / „Project management“
- Projekt-Previews: WER-Zahlen (ARCTA) und One-Class-Zusatz (Industrieöfen)
  entfernt
- Kontakt: Überschrift „Fragen?“, Anrede jetzt **Sie** („Schreiben Sie mir
  gerne eine E-Mail.“); Buttons GitHub und „Lebenslauf anfragen“ entfernt
  (GitHub bleibt im Fuß verlinkt)
- `404.html`: deutscher Block entfernt, die Seite ist jetzt nur englisch

### Projektseiten deaktiviert — außer ARCTA
Gewünscht: Seiten bleiben im Repo, sind aber nicht mehr verlinkt.

- `_src/projects.html`: alle Einträge außer ARCTA von `<a class="timeline-item">`
  zu `<div class="timeline-item">`, „→ Details ansehen“ entfernt
- `_src/index.html`: Preview-Karten Plywood und Industrieöfen von `<a>` zu `<div>`
- `_src/projects/arcta-funkprotokoll.html`: „Nächstes Projekt“ entfernt
  (zeigte auf Plywood)
- alle anderen `_src/projects/*.html` bekommen
  `<meta name="robots" content="noindex">` — `build-pages.py` lässt solche
  Seiten automatisch aus der `sitemap.xml` weg
- `styles.css`: Hover-Effekte nur noch für `a.preview-card` / `a.timeline-item`,
  damit nicht verlinkte Karten nicht klickbar wirken

**Wieder aktivieren:** `<div>` zurück zu `<a href="projects/….html">`,
„Details ansehen“-Zeile wieder einsetzen, `noindex` aus der Projektseite
entfernen, `detail-nav` der Nachbarseiten prüfen, neu bauen.

### Sonstiges
- Galerie: 12 weitere Bilder (`photos.json`, `_src/gallery.html`, `images/gallery/`)
- `projekte.md` gelöscht (vom Nutzer). Die README beschreibt sie noch als
  Quelle der Projektinhalte — Abschnitt *Projekte* dort ist damit veraltet
- `CHANGELOG.md` und `CLAUDE.md` angelegt und in `_config.yml` von der
  Veröffentlichung ausgenommen

## Frühere Stände (aus der Git-History)

- **2026-10-04** — Skills auf der Startseite zu einem Block zusammengefasst;
  Galerie +32 Bilder; Angabenliste der Projektseiten: Überlauf behoben,
  Beschriftung mit eigener Klasse
- **2026-08-24** — eigene Adressen je Sprache (`/en/` mit `hreflang`, Generator
  `build-pages.py`), Domain korrigiert; Projektseiten aus `projekte.md`,
  Aktualitätsstempel, Feinschliff für Handy; `CNAME`
- **2026-08-22** — Portfolio überarbeitet: Projekte, Galerie, Impressum/Datenschutz
- **2026-08-19** — erste Fassung
