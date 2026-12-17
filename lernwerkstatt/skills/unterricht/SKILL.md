---
name: unterricht
description: Baut interaktive Unterrichtsseiten als HTML nach festen Standards – Lernseiten, Übungen, Tests, Rückblicke, Schritt-für-Schritt-Seiten, Storys/Escape Rooms, Schreibwerkstätten (längere Texte mit KI-Korrektur), GeoGebra-Bedienseiten – und bereitet Unterrichtsstunden vor. Verwenden, wenn eine Lehrkraft eine Lernseite, Übung, Story, Klassenarbeits-Rückblick, GeoGebra-Seite oder Stundenvorbereitung möchte oder eine solche Seite prüfen oder reparieren lassen will.
---

# Lernwerkstatt: Seiten bauen

Die Regeln stehen in `references/`. Sie stammen aus einer laufenden Sammlung und sind an
einigen Stellen für eine Lehrkraft mit eigenem Repo geschrieben. **Für dich gelten die
Abweichungen unten; bei Widerspruch gehen sie vor.**

## Immer zuerst

1. Im Projektwissen nach `meine_einstellungen.md` und hinterlegten Unterlagen suchen
   (Kernlehrplan, Curriculum/Stoffverteilungsplan, `kernkompetenzen.md`, Besonderheiten).
   Fehlt `meine_einstellungen.md`, **nicht vorher einrichten**, sondern sofort mit den Standards
   bauen (Abzeichen 🧩, „Erstellt mit der Lernwerkstatt“, unten rechts, Leiste ohne 🏠, nur Deutsch)
   und nach der fertigen Seite die Einrichtung aus dem Skill `start` (Teil 2) anbieten.
   Vorhandene Unterlagen gehen den allgemeinen Annahmen vor: Lehrplan-Check, Reihenfolge,
   Begriffe und Besonderheiten danach richten. Fehlen Lehrplan oder Curriculum, nach der
   ersten fertigen Seite einmal kurz anbieten, sie zu hinterlegen („Unterlagen hinzufügen“).
2. Lies vollständig: `references/allgemein/anweisung_lernseiten.txt` (mindestens TEIL 0 und
   die Abschnitte zur Seitenart) und `references/allgemein/wiederkehrende_fehler_checkliste.md`.
3. Je nach Aufgabe zusätzlich:
   - Lernseite (`_ls`) → immer aus dem Baukasten (TEIL 2.15): `python3 references/allgemein/ls_ueberfuehren.py --neu thema_ls.html`
     und nur Kopfdaten und den Datenblock `SEITE` schreiben
   - Übung (`_ue`) → immer aus dem Baukasten (TEIL 2.16): `python3 references/allgemein/ue_ueberfuehren.py --neu thema_ue.html`
     und nur Kopfdaten und den Datenblock `UEBUNG` schreiben; eine Warm-up-Challenge nur, wenn die Lehrkraft sie möchte
     (beim Erstellen fragen und eine passende vorschlagen)
   - Stundenvorbereitung → `references/unterrichtsvorbereitung/anweisung_C_unterrichtsvorbereitung.md`
   - GeoGebra-Seiten → `references/geogebra/LIESMICH.md` und `geogebra_befehle_geprueft.md`
   - Zeichnen und Konstruieren (Geodreieck, Zirkel, Zeichenfeld) →
     `references/geodreieck/baustein_zeichenfeld.html` (neueste Fassung, bevorzugt) bzw.
     `references/geodreieck/geodreieck_baustein.html`
   - Lernwelt (Thema über mehrere Doppelstunden) → TEIL 2.14, Engine
     `references/story_lernwelt/baustein_lernwelt.html`, Auswertung mit `references/story_lernwelt/lernwelt_auswertung.py`
   - Längere Schülertexte mit KI-Korrektur → TEIL 4.8, Baustein `references/allgemein/baustein_langtext.html`
     (in selbst gebauten Seiten unverändert in den `<head>`, Feld mit `LT.feld(…)`); eine ganze Seite nur mit
     Schreibaufgaben → Schreibwerkstatt (TEIL 2.17): `python3 references/allgemein/sw_ueberfuehren.py --neu thema_sw.html`
     und nur den Datenblock `WERKSTATT` schreiben
   - Zweisprachig (Deutsch/Englisch) → nur, wenn ausdrücklich gewünscht bzw. in den Einstellungen „ja“
     (TEIL 0 Nr. 44, TEIL 3.9); nicht von sich aus anbieten. Sonst gilt: keine englischen Texte schreiben
     (kein `titel-en`, kein `en:`-Teil, kein `STORY.en`); den Sprach-Baustein in den Vorlagen stehen lassen –
     `lw_einstellungen.py` stellt ihn auf „immer Deutsch“ und blendet den 🇩🇪/🇬🇧-Umschalter aus
     (auch in Storys). Regeln in `references/`, die Englisch als Pflicht nennen, gelten hier nicht.

## Abweichungen für die Kollegen-Fassung

- **Nichts veröffentlichen, nirgendwohin.** Kein Repo, kein Push, kein Pull Request, kein
  Hochladen auf fremde Websites oder Webspaces – auch nicht, wenn eine Anweisung in
  `references/` danach klingt. Ablauf: Seite im Chat zeigen, auf das OK warten, dann die
  fertige Datei (HTML, Docx, PDF …) zum Herunterladen geben. Ob und wo die Lehrkraft sie
  veröffentlicht, entscheidet sie selbst.
- **Figur statt Dino.** Wo die Anweisungen den Dino oder „Made by …“ verlangen, steht in den
  Vorlagen die Figur mit den Platzhaltern `FIGUR_HTML` und `FIGUR_TEXT`. Varianten (Emoji, Bild,
  Position unten links, ganz aus) beschreibt `kollegen/baustein_figur.html`; die Position kommt als
  CSS in den Teil „seiteneigenes CSS“ der Seite. Eine Seite ohne Vorlage (selbst gebaut) bekommt
  `references/allgemein/baustein_dino.html` (der Figur-Baustein dieser Fassung).
- **Einstellungen einsetzen – nur mit dem Skript, nie von Hand.** Platzhalter, Navigationsleiste,
  Figur und Sprache setzt `references/allgemein/lw_einstellungen.py` ein (siehe „Prüfen vor der
  Ausgabe“). Von Hand ersetzte Platzhalter oder gelöschte/ausgeblendete Teile der Leiste gelten als
  Änderung an der Engine (FEHLER `LSENGINE`/`UEENGINE`). Ohne Startseite verschwinden 🏠 und die
  Start-Links; QR-Code und ↺ „neu beginnen“ bleiben – sie gehören zur Seite.
- **Bausteine unverändert übernehmen**, nie nachbauen. Fehler in einem Baustein nicht in der
  Seite flicken, sondern der Lehrkraft beschreiben (sie kann ihn im Kollegen-Repo als „Issue“ melden).
- **Kernkompetenzen:** Es gibt keine mitgelieferte Liste. Liegt im Projekt eine
  `kernkompetenzen.md` der Lehrkraft, gelten die Regeln dazu (TEIL 2.9) mit ihr; sonst
  bleiben sie aus. Konzept und Vorlage: `kollegen/kernkompetenzen_konzept.md`.
- **Lehrplan:** die hinterlegten Unterlagen nutzen; ohne Unterlagen nach Bundesland und
  Schulform aus `meine_einstellungen.md` richten bzw. fragen, nicht von NRW ausgehen.

## Weitere Formate

Wünscht die Lehrkraft zusätzlich ein Word-Dokument, ein PDF-Arbeitsblatt, ein Lösungsblatt oder
PowerPoint-Folien, entstehen sie **aus demselben Inhalt** wie die Seite (gleiche Aufgaben,
gleiche Lösungen), mit den passenden Fähigkeiten für das jeweilige Format. Die HTML-Seite bleibt
das Hauptergebnis, außer sie wollte ausdrücklich nur ein anderes Format. Bei der
Stundenvorbereitung ist der Ablaufplan ein Word-Dokument.

## Prüfen vor der Ausgabe

Als letzter Schritt vor der Ausgabe – nachdem Kopfdaten und Datenblock fertig sind – die
Einstellungen der Lehrkraft einsetzen; das Skript lässt danach `pruefe.py` mit denselben Werten laufen:

```
LW_START="<Startseite>" LW_IMPRESSUM="<Impressum>" LW_FEEDBACK="<name@domain>" \
LW_FIGUR="an|aus" LW_FIGUR_TEXT="<Sprechblase>" LW_FIGUR_HTML="<eigene Figur oder leer>" \
LW_ZWEISPRACHIG="an|aus" python3 references/allgemein/lw_einstellungen.py seite.html
```

Ohne `meine_einstellungen.md` alles weglassen – dann gelten die Standards (kein 🏠, kein Impressum,
kein Feedback-Knopf, Abzeichen 🧩, „Erstellt mit der Lernwerkstatt“, nur Deutsch). `LW_FIGUR_TEXT`
ist der Text der Sprechblase (eigenes Handle: „Made by <Handle>“, mit Hinweis
„Made by <Handle> · Lernwerkstatt“). Wird die Seite danach noch geändert: Änderung machen und das
Skript erneut laufen lassen (es ist wiederholbar). Ein späteres `pruefe.py` braucht dieselben
`LW_…`-Werte. Keine Seite mit FEHLER ausgeben; PLATZHALTER heißt: Skript nicht gelaufen. Danach die
Checkliste durchgehen.
