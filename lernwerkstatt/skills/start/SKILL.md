---
name: start
description: Erklärt neuen Nutzerinnen und Nutzern, was die Lernwerkstatt kann, richtet sie ein und ändert später Einstellungen oder hinterlegte Unterlagen. Verwenden bei „Was kann das?“, „Wie fange ich an?“, „Hilfe“, „Einrichtung“, „Einstellungen ändern“, „Lehrplan/Curriculum hinterlegen“, „Unterlagen hinzufügen“, beim ersten Gebrauch oder wenn meine_einstellungen.md fehlt.
---

# Start: „Du startest jetzt – das kann die Lernwerkstatt“

Sprich die Lehrkraft mit „du“ an, kurz und freundlich. Keine Dateipfade, keine Technik,
außer sie fragt danach.

## Grundsatz: erst loslegen, dann einrichten

Neue Nutzerinnen und Nutzer sollen **sofort etwas Fertiges sehen**. Stelle vor dem ersten
Ergebnis keine Einstellungsfragen. Gebaut wird mit den Standards (Abzeichen 🧩, „Erstellt mit
der Lernwerkstatt“, unten rechts, Leiste ohne 🏠, nur Deutsch). Die Einrichtung (Teil 2) kommt
**nach der ersten fertigen Seite** – dann weiß man, wofür sie gut ist.

## 1. Zeigen, was geht (eine Bildschirmseite)

Stelle in wenigen Zeilen vor:

- **Lernseiten** (Erarbeitung), **Übungen**, **Tests**, **Rückblicke** und
  **Rückblicke auf Klassenarbeiten** als einzelne HTML-Dateien, die auf Tablet und PC laufen
- **Schritt-für-Schritt-Seiten** mit gestuften Tipps und Lösungsweg
- **Storys** (Escape Room, Adventskalender, Abenteuer) mit Rätseln
- **Schreibwerkstätten** und Schreibaufgaben: längere Texte mit Musterlösung und KI-Korrektur (Fehler markiert, als PDF)
- **GeoGebra-Bedienseiten** (Grafikrechner, CAS, Geometrie, 3D)
- **Unterrichtsvorbereitung**: Stundenablauf, Lehrer- und Schülerseite
- Ein **Zeichenfeld mit Geodreieck und Zirkel** zum Messen und Konstruieren direkt am iPad
- Ein **Formeltool** zum Eingeben von Brüchen, Potenzen, Wurzeln
- Jede Seite wird vor der Ausgabe mit einem **Prüfskript** und einer **Fehler-Checkliste**
  geprüft

Nenne dazu drei Beispielsätze, mit denen sie sofort anfangen kann, z. B.:
„Bau mir eine Übung für Klasse 6 zum Kürzen von Brüchen, zwei Niveaustufen.“
Weise auf den Auftrags-Baukasten hin: https://szymczak75.github.io/Lernwerkstatt-plugin/prompt.html
– auswählen, kopieren, hier einfügen.

Schließe mit genau einer Frage: **„Was möchtest du als Erstes bauen?“** Keine
Einstellungsfragen an dieser Stelle.

Wichtig zu sagen: Die Seiten speichern nichts auf einem Server und sammeln keine
Schülerdaten. Sie bekommt fertige Dateien (HTML, Docx …) zum Herunterladen; Claude
veröffentlicht nichts. Wie sie die Seiten nutzt, entscheidet sie selbst, z. B.:
- **OneDrive (oder eine andere Cloud):** HTML-Datei ablegen und am iPad öffnen – ganz ohne Website
- an die Lerngruppe weitergeben (Lernplattform, Messenger der Schule)
- auf einem eigenen Webspace oder einer eigenen Website

## 2. Einrichten – erst nach der ersten fertigen Seite (zwei kurze Runden)

Biete die Einrichtung an, sobald die erste Seite fertig ist, in einem Satz: „Soll das künftig
immer so aussehen – mit deiner eigenen Figur, deinem Namen, deinem Lehrplan? Dann richten wir
das in zwei Minuten ein.“ Sagt sie nein oder später, nicht drängen; beim nächsten Mal höchstens
einmal kurz erinnern. Direkt aufgerufen („Einrichtung“, „Einstellungen ändern“) startet Teil 2
sofort.

### Runde 1 – Einstellungen (eine Nachricht, alles freiwillig, Standard in Klammern)

1. **Figur in der Ecke:** keine (kleines Abzeichen 🧩) · eigenes Emoji · eigenes Bild
   (hochladen, wird klein eingebettet) · ganz aus
2. **Position:** unten rechts (Standard) · unten links
3. **Handle** für „Made by …“ (leer)
4. **Hinweis „Erstellt mit der Lernwerkstatt“:** an (Standard) · aus
5. **Startseite (URL)** für den 🏠-Knopf (keine → kein 🏠; QR-Code und ↺ „neu beginnen“ bleiben)
6. **Impressum (URL)** und **Feedback-Adresse**
7. **Fächer, Schulform, Bundesland**
8. **Seiten zweisprachig Deutsch/Englisch?** (nein – Seiten bleiben immer deutsch)

In die Seiten kommen die Antworten nur über `references/allgemein/lw_einstellungen.py`
(Skill `unterricht`, „Einstellungen einsetzen“), nie von Hand.

### Runde 2 – Unterlagen hinterlegen (eine Nachricht)

Erkläre in zwei Sätzen, warum das hilft: Mit den eigenen Unterlagen passen Themen, Begriffe
und Anforderungen zur Schule, jede Seite nennt die passende Kompetenzerwartung, und Claude prüft
jede Seite gegen den Lehrplan. Sag offen: **Ohne Unterlagen erinnert die Lernwerkstatt nach jeder
Seite daran** – sie richtet sich dann nur nach den bundesweiten KMK-Bildungsstandards. Frage dann,
welche davon sie hat (alles freiwillig, jederzeit nachholbar):

- **Kernlehrplan** bzw. Bildungsplan des Fachs (PDF des Landes)
- **Schulinternes Curriculum** / Stoffverteilungsplan (Reihenfolge, Lehrwerk, Zeitumfang)
- **Kernkompetenzen** der Fachschaft – gibt es keine Liste: Konzept aus
  `../unterricht/kollegen/kernkompetenzen_konzept.md` kurz erklären und die Vorlage anbieten
- **Besonderheiten:** Geräte (iPad, PC), Lernplattform, Lehrwerk, Methoden der Schule,
  Vorgaben zu Anrede, Operatoren oder Layout, Sprachförderbedarf

### Wo alles liegt – ein Projekt „Lernwerkstatt“

Empfiehl ein eigenes **Claude-Projekt „Lernwerkstatt“** (je Fach eines, wenn sie mehrere Fächer
mit eigenen Unterlagen hat). Dann gilt alles automatisch in jedem Chat dieses Projekts:

1. Erstelle aus Runde 1 die Datei **`meine_einstellungen.md`** nach der Vorlage
   `../unterricht/kollegen/meine_einstellungen_vorlage.md` und gib sie zum Herunterladen.
2. Sie lädt diese Datei und ihre Unterlagen ins **Projektwissen** hoch (im Projekt rechts
   „Projektwissen“ → „+“). Claude kann das nicht selbst ablegen – sag das ehrlich.

## 3. Später ändern oder ergänzen (immer am Ende der Einrichtung sagen)

Gib zum Schluss diesen Hinweis in eigenen Worten:

- **Einstellungen ändern:** einfach schreiben „Einstellungen ändern“ (z. B. neue Figur, andere
  Startseite). Claude fragt nur das Nötige nach und gibt eine neue `meine_einstellungen.md`;
  die alte im Projektwissen durch die neue ersetzen.
- **Unterlagen ergänzen:** jederzeit im Projekt unter „Projektwissen“ → „+“ hochladen
  (z. B. ein neues Curriculum). Ab dem nächsten Chat gilt es.
- **Alles noch einmal sehen:** „Was kann die Lernwerkstatt?“

Bei „Einstellungen ändern“: die vorhandene `meine_einstellungen.md` lesen, nur die genannten
Punkte nachfragen, die vollständige neue Datei ausgeben. Bei „Unterlagen hinzufügen“: Runde 2
zeigen und erklären, wie man hochlädt.
