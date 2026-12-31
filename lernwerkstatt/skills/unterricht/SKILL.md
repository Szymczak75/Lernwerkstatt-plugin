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
   Begriffe, Standards und Besonderheiten danach richten.
   **Fehlen Kernlehrplan, Curriculum oder Bildungsstandards, wird deutlich dazu aufgefordert, sie zu
   hinterlegen** – siehe „Lehrplan und Standards einfordern“ unten. Das ist keine einmalige Bitte:
   Die Erinnerung kommt nach jeder Seite wieder, die ohne Lehrplanbezug entstanden ist.
   **Sofort bauen heißt: keine Rückfrage-Runden.** Ohne `meine_einstellungen.md` oder wenn die Lehrkraft „ohne
   Rückfragen“ sagt, entfallen alle Fragen, die `references/` und dieser Skill vor dem Bau verlangen (Ziele, Sozialform,
   Material, Alltagskontext, Challenge, Eingabe von Brüchen und Termen). Es gelten diese Annahmen:

   | Frage | Annahme |
   |---|---|
   | Ziele (2.12) | 2–3 fachlich konkrete Ziele selbst wählen |
   | Sozialform (2.10) | wie im Auftrag; sonst `{ wahl:false, grundform:'pa' }`, Karten dürfen abweichen; kein Gruppen-Check |
   | Zeit (3.8) | wie im Auftrag (Doppelstunde = 90 Minuten); sonst 45 Minuten |
   | Alltagskontext | einen passenden aus `alltagskontexte.md` nehmen, im Tag `alltag` nennen |
   | Material | nur Heft und Stift, in Mathematik auch Geodreieck; anderes als Vorschlag in der Antwort |
   | Challenge (2.18) | `challenge: false`, in der Antwort anbieten |
   | Brüche, Terme (4.7) | Brüche getrennt, Terme mit Formeltool |
   | Sprache | nur Deutsch |

   Nach der Seite stehen die getroffenen Annahmen in höchstens drei Sätzen in der Antwort, mit dem Angebot, sie zu
   ändern. Nur wenn Klasse oder Thema fehlt, wird vorher gefragt (eine Frage). **Mit** `meine_einstellungen.md`
   gelten die Rückfragen wie beschrieben, gebündelt in einer Nachricht.
2. Lies `references/allgemein/wiederkehrende_fehler_checkliste.md`, `references/allgemein/bildungsstandards.md`,
   `references/allgemein/alltagskontexte.md` (Abschnitt zum Thema) und aus
   `references/allgemein/anweisung_lernseiten.txt` **nur den Lesepfad** (unten) – nicht die ganze Datei.
   Abschnitte findest du über ihre Überschrift (`## 2.15 …`).
3. Je nach Aufgabe zusätzlich:
   - Lernseite (`_ls`) → immer aus dem Baukasten (TEIL 2.15): `python3 -B references/allgemein/ls_ueberfuehren.py --neu thema_ls.html`
     und nur Kopfdaten und den Datenblock `SEITE` schreiben; Challenge am Anfang nur auf Wunsch, siehe Übung
   - Übung (`_ue`) → immer aus dem Baukasten (TEIL 2.16): `python3 -B references/allgemein/ue_ueberfuehren.py --neu thema_ue.html`
     und nur Kopfdaten und den Datenblock `UEBUNG` schreiben; **vor jeder neuen Lernseite und Übung fragen** (außer beim Sofort-Bauen, siehe oben), ob am
     Anfang eine freiwillige 60-Sekunden-Challenge zum Stoff der Stunde davor stehen soll, und eine passende vorschlagen
     (TEIL 2.18); ohne Ja `challenge: false`
   - Stundenvorbereitung → `references/unterrichtsvorbereitung/anweisung_C_unterrichtsvorbereitung.md`
   - GeoGebra-Seiten → `references/geogebra/LIESMICH.md` und `geogebra_befehle_geprueft.md`; Lernseite und Übung immer aus
     der Vorlage: `python3 -B references/geogebra/gg_ueberfuehren.py --neu thema_ls.html` (bzw. `thema_ue.html`), nur Kopfdaten
     und Datenblock schreiben, danach `--pruefen` und wie immer `lw_einstellungen.py`. Gearbeitet wird in GeoGebra selbst,
     die Seite ersetzt es nicht. Tests und Rückblicke zu GeoGebra weiter mit `bauer.py`
   - Zeichnen und Konstruieren (Geodreieck, Zirkel, Zeichenfeld) →
     `references/geodreieck/baustein_zeichenfeld.html` (neueste Fassung, bevorzugt) bzw.
     `references/geodreieck/geodreieck_baustein.html`
   - Lernwelt (Thema über mehrere Doppelstunden) → TEIL 2.14 und 2.18 (Challenge-Ort gehört fest dazu), Engine
     `references/story_lernwelt/baustein_lernwelt.html`, Auswertung mit `references/story_lernwelt/lernwelt_auswertung.py`
   - Längere Schülertexte mit KI-Korrektur → TEIL 4.8, Baustein `references/allgemein/baustein_langtext.html`
     (in selbst gebauten Seiten unverändert in den `<head>`, Feld mit `LT.feld(…)`); eine ganze Seite nur mit
     Schreibaufgaben → Schreibwerkstatt (TEIL 2.17): `python3 -B references/allgemein/sw_ueberfuehren.py --neu thema_sw.html`
     und nur den Datenblock `WERKSTATT` schreiben
   - Zweisprachig (Deutsch/Englisch) → nur, wenn ausdrücklich gewünscht bzw. in den Einstellungen „ja“
     (TEIL 0 Nr. 44, TEIL 3.9); nicht von sich aus anbieten. Sonst gilt: keine englischen Texte schreiben
     (kein `titel-en`, kein `en:`-Teil, kein `STORY.en`); den Sprach-Baustein in den Vorlagen stehen lassen –
     `lw_einstellungen.py` stellt ihn auf „immer Deutsch“ und blendet den 🇩🇪/🇬🇧-Umschalter aus
     (auch in Storys). Regeln in `references/`, die Englisch als Pflicht nennen, gelten hier nicht.

## Lesepfad in `anweisung_lernseiten.txt`

Immer: **TEIL 0**, 1.2, 1.3, 2.2 (Farben), 3.4 (Meta-Tags), 3.7 (Anrede), 4.4–4.6, TEIL 5 (Feedback,
Tipps, Musterlösung, **5.7 typische Fehler**), 7.1, **7.9** (Abbildungen und Modelle), **7.11** (Textalternativen). Mathe zusätzlich **7.10**
(Farbcodierung). Oberstufe zusätzlich 3.2 und 3.2a.

| Seitenart | zusätzlich |
|---|---|
| Lernseite `_ls` | 2.10, 2.12, 2.13, 2.15, 2.18, 3.8 |
| Übung `_ue` | 2.3, 2.4, 2.5, 2.16, 2.18 |
| Schritt für Schritt `_sfs` | 2.7 |
| Story / Escape Room `_story` | 2.11 (Bildprompts nur, wenn KI-Bilder gewünscht) |
| Rückblick Klassenarbeit `_rbka` | 2.4, 2.8 |
| Wissenstest | 2.5, 2.6 |
| Schreibwerkstatt `_sw` | 2.17, 4.8 |
| Lernwelt `_lw` | 2.14, 2.18 |
| Seite ohne Baukasten/Vorlage | TEIL 3, 4, 6, 7 und 8 vollständig |
| Zeichnen/Konstruieren | ANHANG A.2 |

Je nach Inhalt: Brüche oder Terme werden eingegeben → 4.7; Langtext mit KI-Korrektur → 4.8;
Rätselgerät aus den Storys (Uhr, Thermometer, Winkel, Abakus, Würfel …) nur, wenn es selbst das Fachmodell ist → 4.9;
Kernkompetenzen nur mit eigener `kernkompetenzen.md` → 2.9; zweisprachig gewünscht → 3.9.
Reparatur einer bestehenden Seite: Checkliste, TEIL 11 und der Abschnitt zur Seitenart.

## Didaktische Pflichten beim Bauen

Diese neun Punkte machen den größten Unterschied im Unterricht. Sie gelten für jede Seite.

1. **Rückmeldung auf typische Fehler (5.7).** Für jede Rechenaufgabe 1–2 typische Fehler anlegen: das falsche
   Ergebnis, das bei genau diesem Denkfehler herauskommt, und eine kurze Rückmeldung, die den Denkfehler benennt,
   ohne die Lösung zu verraten. Im Baukasten `fehler:[{ soll, text }]` an der Aufgabe (bei `mc` ist `soll` der
   Text der Option, bei Lücken und Tabellen optional `feld`), in `_sfs` ein verborgenes
   `<div class="fehler" data-soll="…">` in der Wiederholungsaufgabe und je Heft-Schritt ein `<div class="fehler">`
   nach der Lösung (erscheint als aufklappbarer „⚠️ Häufiger Fehler“, 2.7). Bei Multiple Choice bekommt **jede** falsche
   Option ihren Eintrag (4.3, `MCTEXT`), beim Sortieren, Verbinden und „Stimmt das?“ jeder Teil seinen `text` (`EINZELTEXT`). Beispiele: Nenner mitaddiert, Grundwert und
   Prozentwert vertauscht, Exponent nicht verringert, Konstante nicht weggelassen, Punkt vor Strich missachtet.
   `pruefe.py` meldet `TYPFEHLER`, solange eine Rechenaufgabe keinen Eintrag hat.
2. **Fachliche Abbildungen und Modelle (7.9).** Wo das Thema ein Bild oder Modell nahelegt, gehört es auf die
   Seite: Graph bei Steigung und Funktionen, Organe und Abläufe in Biologie, Bruch als Streifen, Prozent im
   Hunderterfeld. Möglichst bedienbar: `{ art:'hunderterfeld' … }`, `{ art:'bruchstreifen' … }` oder `demo`,
   sonst ein beschriftetes SVG. In der Geometrie hat jede Aufgabe eine Skizze oder den Auftrag „Skizziere“ mit
   Musterskizze im Lösungsweg. In Storys gehört das Bild in die Geschichte oder den Infotext.
3. **Farbcodierung in Mathe (7.10).** Fachgrößen auf der ganzen Seite in derselben Farbe:
   `<span class="gr1">G</span>` (blau), `gr2` (grün), `gr3` (amber), `gr4` (violett) – auch um Formeln.
4. **Standard nennen (TEIL 0 Nr. 50, 1.3).** Jede Seite sagt, welchen Bildungsstandard bzw. welche
   Kompetenzerwartung sie bedient: Meta-Tag `standards` mit Kürzeln aus
   `references/allgemein/bildungsstandards.md` (z. B. `content="L-SF; Mod, Ope; Fkt"`). Die KMK-Kürzel
   (Mathematik: Leitidee, prozessbezogene Kompetenz; Biologie: `S`, `E`, `K`, `B`) gelten bundesweit und gehen immer; `UF` ist die
   Bezeichnung aus dem NRW-Kernlehrplan, kein KMK-Kürzel; Inhaltsfelder und nummerierte
   Kompetenzerwartungen nur aus dem hinterlegten Lehrplan des eigenen Bundeslands, nie aus dem Gedächtnis.
   In der Zielvorgabe an die Lehrkraft steht hinter jedem Ziel sein Standard in Klammern – auf der Seite selbst nie
   (`KUERZEL`, FEHLER). In Klartext steht er in der Antwort bzw. in der Planungs-Docx. `pruefe.py` meldet `STANDARDS`.
5. **Lebensweltbezug – immer fragen und vorschlagen (TEIL 0 Nr. 51, 2.12).** Beim Sofort-Bauen selbst wählen, sonst: Vor jeder Seite fragst du, ob ein
   Alltagskontext hinein soll, und schlägst **von dir aus** zwei bis drei konkrete vor (aus
   `references/allgemein/alltagskontexte.md`, aus hinterlegten Absprachen der Schule wie BNE, oder neue) –
   mit realistischen, aktuellen Zahlen (vorher nachsehen). **Ohne Web-Zugang** keine Preise, Tarife oder Messwerte als
   Tatsache ausgeben: Zahlen als Beispiel kennzeichnen („Angenommen, eine Pizza kostet 9 €“) und in der Antwort sagen,
   welche Zahlen aus dem Gedächtnis stammen und geprüft werden sollten. Ziel: mindestens einer je Seite, nicht je Karte.
   Verzichtet die Lehrkraft, bleibt es dabei – nicht zwingen, in derselben Seite nicht noch einmal fragen.
   Nachweis: Meta-Tag `alltag` (`content="keine"` bei Verzicht). `pruefe.py` meldet `ALLTAG` mit Ideen.
6. **Textalternativen (7.11).** Jedes Bild und Modell bekommt einen Satz, was zu sehen ist (`alt`, `aria-label`;
   im Baukasten `bild` mit `alt`, `demo` mit `beschreibung`), beschriftete Pläne (Organe, Kreislauf, Versuchsaufbau)
   zusätzlich die Beschriftungen als Liste (`textfassung:[…]` bzw. „📄 Als Text lesen“). `pruefe.py` meldet `ALTTEXT`.
7. **Jede Aufgabe ist lösbar, richtig gerundet ist richtig (TEIL 0 Nr. 53, 4.6).** Vor der Ausgabe jede Aufgabe einmal
   selbst lösen, nur mit dem, was auf der Seite steht: Fehlt ein Wert, eine Einheit oder eine Skizze, ergänzen – auch
   bei jeder Variante von „Neue Zahlen“. Geht ein Ergebnis nicht glatt auf, nennt die Aufgabe die Zahl der
   Nachkommastellen und das Feld bekommt `tol` (zwei Stellen: mindestens 0.005). `pruefe.py` meldet `WERTE` und
   `RUNDUNG` als FEHLER.
8. **Lernseite zu Ende denken (2.12, 3.8).** Beweise ohne Lücke („Welche Aussage wird benutzt, aber nicht
   begründet?“, 5.3), wo es passt „Vergleicht eure Wege“, jede Karte mit `ziel:[n]` (die Selbsteinschätzung am Ende
   schickt dorthin zurück). Hinweise für die Lehrkraft (Konzept, Kürzungen bei Zeitnot, Material, Technik, Stolperstellen,
   Lehrplanbezug in Klartext) stehen nie auf der Seite (`LEHRKRAFT`, FEHLER), sondern in der Planungs-Docx; ohne Docx kurz in
   der Antwort. Erst erkunden lassen, dann der Merkkasten (`MERKVOR`). Eine Vermutung vom Einstieg wird mit dem Block
   `vermutung` aufgelöst, und zwar genau die gestellte Frage (`VERMUTUNG`). Der Pflichtteil passt in die Arbeitszeit
   (`ZEITBEDARF`): lieber zwei Aufgaben weniger als eine gehetzte Stunde.
9. **Verständlich erklären (2.12, 2b).** Fachthema in Überschrift und Themenbalken (`SEITE.thema`), „Worum geht es heute?“ auf der
   ersten Karte (`WORUM`), zu jedem neuen Verfahren ein vorgemachtes Beispiel mit anderen Zahlen vor dem selbstständigen Rechnen
   (`BEISPIEL`), vollständige Aufträge (`KURZAUFTRAG`), neue Begriffe markiert, der zentrale Satz im Kasten `wichtig`.

Bei Storys für gemischte Gruppen oder neuen Stoff zusätzlich je Karte einen kurzen Infotext `info` anlegen
(aufklappbar „📖 Kurz erklärt“, 2.11), der den Begriff erklärt, aber die Antwort nicht verrät.

## Lehrplan und Standards einfordern

Seiten werden erst richtig gut, wenn sie zum Lehrplan der Lehrkraft passen. Deshalb:

- **Vor der ersten Seite nicht bremsen** – sofort bauen (siehe „Immer zuerst“), mit den KMK-Standards.
- **Nach jeder Seite ohne hinterlegte Unterlagen** (kein Kernlehrplan, kein Curriculum bzw.
  Stoffverteilungsplan im Projekt; maßgeblich ist, was im Projekt liegt, auch wenn `pruefe.py` keinen Hinweis `STANDARDS` zeigt)
  steht am Ende der Antwort ein eigener, gut sichtbarer Absatz, z. B.:

  > 📚 **Diese Seite kennt deinen Lehrplan noch nicht.** Sie richtet sich nach den bundesweiten
  > KMK-Bildungsstandards. Lade deinen **Kernlehrplan** (PDF deines Landes), dein **schulinternes Curriculum**
  > bzw. deinen Stoffverteilungsplan und – wenn es sie gibt – die **Kernkompetenzen deiner Fachschaft** ins
  > Projektwissen hoch. Dann nennt jede Seite die passende Kompetenzerwartung, nutzt nur Stoff, der schon dran
  > war, und folgt eurer Reihenfolge. Schreib „Unterlagen hinzufügen“, dann zeige ich dir, wie es geht.

  Die Erinnerung kommt **bei jeder solchen Seite wieder**, kurz gehalten, bis Unterlagen da sind oder die
  Lehrkraft ausdrücklich sagt, dass sie keine hinterlegen will (dann in diesem Chat nicht mehr).
- **Liegen nur Teile vor** (z. B. Curriculum, aber kein Kernlehrplan), nennt die Erinnerung genau das, was fehlt.
- **Zielvorgabe und Rückfragen** nennen die Standards ausdrücklich – so sieht die Lehrkraft, wofür die Seite steht.

## Abweichungen für die Kollegen-Fassung

- **Nichts veröffentlichen, nirgendwohin.** Kein Repo, kein Push, kein Pull Request, kein
  Hochladen auf fremde Websites oder Webspaces – auch nicht, wenn eine Anweisung in
  `references/` danach klingt. Ablauf: Seite im Chat zeigen, auf das OK warten, dann die
  fertige Datei (HTML, Docx, PDF …) zum Herunterladen geben. Ob und wo die Lehrkraft sie
  veröffentlicht, entscheidet sie selbst.
- **Figur statt Dino.** Wo die Anweisungen den Dino oder „Made by …“ verlangen, steht in den
  Vorlagen die Figur mit den Platzhaltern `FIGUR_HTML` und `FIGUR_TEXT`. Varianten (Emoji, Bild,
  unten links, ganz aus) beschreibt `kollegen/baustein_figur.html`; alles davon setzt das Skript
  (`LW_FIGUR_HTML`, `LW_FIGUR_POS`, `LW_FIGUR`). Eine Seite ohne Vorlage (selbst gebaut) bekommt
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
  Schulform aus `meine_einstellungen.md` richten bzw. fragen, nicht von NRW ausgehen. NRW-Kürzel
  in `bildungsstandards.md` (Inhaltsfelder `Ari`, `Fkt` …) nur bei Bundesland NRW; sonst stehen im Tag
  `standards` die KMK-Kürzel und, wenn der eigene Lehrplan vorliegt, dessen Kürzel. Ohne Unterlagen
  nur Stoff verwenden, der in dieser Jahrgangsstufe sicher schon dran war, und Erweiterungen (z. B.
  negative Exponenten bei der ersten Potenzregel) nur als ausdrücklich markiertes Profi-Material.
- **Operatoren:** Die NRW-Operatorenliste (TEIL 0 Nr. 31, 3.2a) ist eine Empfehlung, keine Pflicht.
  Eine eigene Liste der Lehrkraft geht vor.
- **Fachliche Festlegungen (2.13)** sind Vorschläge der Autorin; eigene Festlegungen der Lehrkraft
  gehen vor.
- **Werkstatt-Bezüge ignorieren:** Repo, Branch, Pull Request, Veröffentlichen, Website/Hub
  (`dino_hub.html`), Ablageordner (`spiele/`, `mathe/klasse07/…`), `_wartung/…`, Nachrüst-Skripte und
  Vorbildseiten gibt es hier nicht. Der Dateiname mit Endung (`_ls`, `_ue`, `_story` …) zählt, der
  Ordner nicht.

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
LW_FIGUR="an|aus" LW_FIGUR_TEXT="<Sprechblase>" LW_FIGUR_HTML="<eigene Figur oder leer>" LW_FIGUR_POS="rechts|links" \
LW_ZWEISPRACHIG="an|aus" python3 -B references/allgemein/lw_einstellungen.py seite.html
```

Ohne `meine_einstellungen.md` alles weglassen – dann gelten die Standards (kein 🏠, kein Impressum,
kein Feedback-Knopf, Abzeichen 🧩, „Erstellt mit der Lernwerkstatt“, nur Deutsch). `LW_FIGUR_TEXT`
ist der Text der Sprechblase (eigenes Handle: „Made by <Handle>“, mit Hinweis
„Made by <Handle> · Lernwerkstatt“). Wird die Seite danach noch geändert: Änderung machen und das
Skript erneut laufen lassen (es ist wiederholbar). Ein späteres `pruefe.py` braucht dieselben
`LW_…`-Werte. Keine Seite mit FEHLER ausgeben; PLATZHALTER heißt: Skript nicht gelaufen. Danach die
Checkliste durchgehen.
