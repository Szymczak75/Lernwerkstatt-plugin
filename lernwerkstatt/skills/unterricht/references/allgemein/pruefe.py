# -*- coding: utf-8 -*-
"""
Prüf-Brille für interaktive Lernseiten
======================================
Statischer Linter zu `wiederkehrende_fehler_checkliste.md` und `anweisung_lernseiten.txt`.
Prüft jede HTML-Lernseite auf die Fehler, die dort als wiederkehrend dokumentiert sind.
Gilt für alle vier Projekte (Unterrichtsvorbereitung, HTML erzeugen, Debugging, GeoGebra)
und wird nur per Pull Request im Repo geändert (anweisung_lernseiten.txt, TEIL 0 Nr. 26).

Aufruf:   python3 pruefe.py [ordner_oder_datei ...]
          python3 pruefe.py ordner/ --kurz           (nur Dateien mit Fehlern)

Ausgabe:  pro Datei die gefundenen Verstöße mit Regel-Kürzel.
          Rückgabewert 1, wenn mindestens ein FEHLER gefunden wurde (0 bei nur Hinweisen).

Was dieser Linter NICHT kann (bleibt Handarbeit bzw. Browsertest):
  - ob eine Rückmeldung die Lösung verrät
  - ob Tipps die Rechnung vorwegnehmen
  - ob die Aufgabenwerte fachlich stimmen
  - ob Zuordnungen nach dem Prüfen sichtbar bleiben (braucht einen echten Klick)
  - ob Beispiele, Platzhalter oder Kontrollbilder die Lösung verraten
  - ob die Seite lehrplankonform ist
  - ob der Stand ein Neuladen wirklich vollständig übersteht (Browsertest: Seite
    bearbeiten, neu laden, vergleichen)

Stand: 31.12.2026: LS_VERSION v7 (Themenbalken, Block wichtig). Hinweise BEISPIEL (Rechenaufgabe, bevor ein vorgemachtes Beispiel stand),
       KURZAUFTRAG (frage mit höchstens drei Wörtern), WORUM (erste Karte ohne info-Kasten), REIHENFOLGE (jede Reihenfolge-Aufgabe zur
       Sichtprüfung), alle TEIL 2.12, 2b. LS: SEITE.thema braucht einen Namen.
Stand: 30.12.2026 (2): SUS – Baukasten-Seiten sprechen mit den Schülern, nicht über sie: „SuS“ im Datenblock oder ein Ziel mit
       „Die Schülerinnen und Schüler …“ / „Students …“ = FEHLER (TEIL 2.12, 3.7).
Stand: 30.12.2026: SKERN_VERSION v24, UE_VERSION v4 – nach dem Lösungsweg neue Zahlen, Pause oder Pflicht-Umweg (TEIL 5.3). neueAufgabe wird
       25-mal ausprobiert (Abbruch, Math.random, id/form = FEHLER); Hinweise NEUZAHLEN, WEGBEISPIEL, UMWEG.
Stand: 27.12.2026 (2): SPRUNG – Link auf eine Karte oder Aufgabe einer anderen Seite (seite.html#k2, TEIL 3.3): Kennung gibt es dort
       nicht → FEHLER; Zielseite noch ohne Sprungziele → Hinweis. Seiten-Kern v21, UE v3, sfs v8.
Stand: 18.12.2026 (7): ALTTEXT – Textalternativen (TEIL 7.11): Baukasten-Block demo ohne beschreibung, bild ohne alt
       (und ohne aria-label im SVG), beschriftete Abbildung (ab 5 Beschriftungen) ohne textfassung; <img> ohne alt;
       Story-Rätsel 'zeigen'/'suchbild' ohne alt; SVG mit role="img" ohne aria-label. TYPFEHLER auch für Heft-Schritte
       der _sfs ohne <div class="fehler"> (Engine v7). Seiten-Kern v13, sfs v7.
Stand: 25.12.2026 (3): Nachtest – Hinweise EINZELTEXT (Sortieren, Paare, Stimmt das?, Mehrfachwahl ohne Rückmeldung je Teil,
       5.7), ZEITBEDARF (Pflichtaufgaben brauchen geschätzt mehr Zeit als der Plan hat, 2.12), MERKVOR (Merkkasten vor der ersten
       Erkundung der Karte, 2.12), VERMUTUNG (notierte Vermutung wird nicht aufgelöst, 2.12); LEHRKRAFT auch ohne kuerzen.
       LS v5, Seiten-Kern v20.
Stand: 30.12.2026 (2): LWELT_VERSION v2.15 (Dreiecke: modus dreieck und kosinus, Typen seiten und messung). LW rechnet nach, ob die Angaben
       ein eindeutiges Dreieck ergeben, und verlangt bei seiten ein alt ohne Seitennamen.
Stand: 30.12.2026: TRENNPUNKT – Lückentext (form luecken, auch en) trennt Angaben mit „·“ statt mit <br> = FEHLER (TEIL 7.1); echte
       Malpunkte vor oder nach einem Feld zählen nicht.
Stand: 29.12.2026 (2): LWELT_VERSION v2.14 (Typ quadratisch, LW rechnet soll und passt nach), FT_VERSION v2.8 (Bruch und Hochzahl unter der Wurzel, ±).
Stand: 29.12.2026: LEHRKRAFT umgedreht – SEITE.lehrkraft (auch unter en) auf der Schülerseite = FEHLER, die Hinweise für die Lehrkraft
       stehen in der Planungs-Docx (3.8). LS v6.
Stand: 27.12.2026 (7): SKERN_VERSION v23. nach darf auf form langtext zeigen (merk, info, kontext, vermutung), nicht auf notiz.
Stand: 27.12.2026 (6): LWELT_VERSION v2.13 (Lösungsweg gesehen: neue Zahlen oder Pause).
Stand: 27.12.2026 (5): LWELT_VERSION v2.12 (Extra-Aufgaben, extra:true).
Stand: 27.12.2026 (4): LWELT_VERSION v2.11, CH_VERSION v2, SKERN_VERSION v22, LWA_MARKE v1.3. LS/UE: nach an merk, info und kontext muss eine
       Aufgabe nennen (2.12); MERKVOR übergeht Merkkästen mit nach; STANDARDS erinnert in der Kollegen-Fassung auch in Biologie.
Stand: 25.12.2026 (2): KUERZEL – Kürzel der Standards im Schülertext (TEIL 1.3) = FEHLER; Hinweise MCTEXT (falsche Option ohne
       eigene Rückmeldung, 5.7), WERTGLEICH (gleiche Lösung in Folge, 4.6), POSITION („die dritte Aussage“ bei gemischten
       Aufgaben, 5.3), LEHRKRAFT (SEITE.lehrkraft fehlt, 3.8); krumme Fehlerwerte ohne tol; STANDARDS meldet in der
       Kollegen-Fassung auch ein Tag ohne Inhaltsfeld; SPRACHMIX übergeht den Text der Figur. LS v4, Seiten-Kern v19.
Stand: 25.12.2026: CHALLENGE, CHGLEICH – Challenge zum Einstieg (TEIL 2.18): fehlt sie auf Lernseite, Übung oder Lernwelt → Hinweis;
       Generator, Lösung unter den Optionen, Häkchen CH und Runden je Gegend → FEHLER. LS v3, UE v2, LWELT v2.6.
Stand: 27.12.2026: KERN_ANZAHL – Klasse 9 hat jetzt eine Liste (K9-1 bis K9-13).
Stand: 24.12.2026: ALLTAG – Vorschläge auch aus kontexte_bne_mathe_bio_5-q2.md (Zeile zu Fach, Klasse und Thema:
       Lebenswelt und BNE); fehlt die Datei, bleibt es bei alltagskontexte.md.
Stand: 27.12.2026 (3): LWELT_VERSION v2.10 – LW für lgs (TEIL 2.14): ohne Formeltool, start nicht linear oder mit anderen Variablen,
       soll passt nicht zu start (nachgerechnet); unbekannte Id in WELT.wahlpflicht, Id in zwei Gruppen, CH in einer Gruppe.
       LWA_MARKE v1.2.
Stand: 27.12.2026: LWELT_VERSION v2.9 – LW für saeulen, boxplot, LW.saeulenHTML und LW.boxplotHTML (TEIL 2.14): fehlendes alt, soll
       außerhalb der Achse oder nicht auf dem Raster, ungeordnete Boxplot-Werte, soll passt nicht zu daten (Quartile nach 2.13).
Stand: 23.12.2026: LWELT_VERSION v2.5 – LW für Graphen der Lernwelt (TEIL 2.14): data-graph ohne Eintrag in graphen, unbekannter
       modus, Graph, punkte, skizze oder LW.graphHTML ohne Textbeschreibung alt. Lernwelt der Oberstufe: ANREDE (data-anrede,
       Du-Formen nur in den Daten, nicht in der Engine) und KENNZ (tags an den Aufgaben).
Stand: 24.12.2026: SKERN_VERSION v18 – Form dreisatz passt aufs Handy; LATEXREST kennt auch \\[…\\].
Stand: 22.12.2026: SKERN_VERSION v17 – „Leeren und neu versuchen“ gibt die Pfeile der Form reihenfolge wieder frei.
Stand: 22.12.2026: WERTE und RUNDUNG – unlösbare Aufgaben (undefined, NaN im Text) und Aufgaben, bei denen eine richtig
       gerundete Antwort als falsch gilt (TEIL 0 Nr. 53, 4.6); „Neue Zahlen“ mit allen 25 Proben. Gilt für Baukasten und _sfs.
Stand: 21.12.2026: SKERN_VERSION v16 – Form kategorien: Tippen auf ein abgelegtes Kärtchen legt das gewählte dazu.
       Davor 19.12.2026: SPRACHMIX – Textstelle in der falschen Sprache (Aufgaben, Texte, Antworten, Knöpfe, Tipps,
       Zwischenschritte, Lösungswege, Rückmeldungen): data-sp-Texte, data-sp-attr, Text ohne data-sp (zweisprachig:
       sprachneutral, sonst deutsch), SP()/T() im Skript, Datenblöcke SEITE/UEBUNG/WERKSTATT deutsch und englisch
       angezeigt (SPRACHE.mische), STORY/STORY.en, WELT/GEGEND (en, enEnde); Funktionswörter-Zählung, deutlich = FEHLER,
       knapp = Hinweis; nicht in Sprachfächern und EXAM (TEIL 3.9, Checkliste Durchgang 9).
       Nachtrag 19.12.2026: Text in einem Element mit lang="en"/"de" (bewusstes Zitat) zählt nicht.
       Davor 18.12.2026 (8): GERAET – Form 'geraet' (Seiten-Kern v14, TEIL 4.9): nur felder, zeit, thermo, kompass, abakus,
       wuerfel, karten; soll Pflicht; mehr als 2 je Seite und Oberstufe = Hinweis. RG: Seite nutzt die Form ohne Baustein
       = FEHLER, Baustein ohne Form = Hinweis (ls_/ue_/sw_ueberfuehren.py --aktualisieren setzt bzw. entfernt ihn); RG v2.
       Davor 18.12.2026 (6): RG/RGALT – Baustein Rätselgeräte (baustein_raetselgeraete.html): Story-Engine v31 braucht ihn
       (RG_BAU), aktuelle Fassung, einmal eingesetzt; Story v31.
       Davor 18.12.2026 (5): STANDARDS – Meta-Tag standards mit Kürzeln aus bildungsstandards.md (Leitidee, Kompetenz,
       Inhaltsfeld; fehlt = Hinweis, unbekannt = FEHLER, Kollegen-Fassung Hinweis); ALLTAG – Meta-Tag alltag je Seite
       (Kontext oder „keine“), Hinweis mit Ideen aus alltagskontexte.md (TEIL 0 Nr. 50/51).
       Davor 18.12.2026 (4): TYPFEHLER – Hinweis bei Rechenaufgaben ohne fehler: [{ soll, text }] (LS/Übung/SW) bzw. ohne
       <div class="fehler"> (sfs); falsch gebaute Einträge = FEHLER. Seiten-Kern v12, sfs v6, Story v29, MathJax-Lader
       (KERN_GLEICH), Blöcke hunderterfeld und bruchstreifen.
       Davor 18.12.2026 (3): LWSZENARIO – Lernwelt-Engine v2.3.1: WELT.szenario als Text oder { vorlage, woerter, icons, orte,
       farbe } – unbekannte Vorlage, Begriffe, Icons, Orte, Farben und Hex-Werte = FEHLER; WELT.farbe gehört ins Szenario;
       eigene Regeln für --lw-akz/--orange auf Lernwelt-Seiten = FEHLER.
       Davor 18.12.2026 (2): LTKI – Hinweis bei langtext ohne korrektur:false außerhalb von _sw: KI-Korrektur nur,
       wenn ausdrücklich gewünscht (TEIL 0 Nr. 47).
       Davor 18.12.2026: LWSZENARIO – Lernwelt-Engine v2.3: WELT.szenario (expedition, inselstamm, burg, sonnensystem,
       urwaldvoegel) und WELT.farbe nur aus den festen Akzentfarben; eigene Regeln für --orange auf Lernwelt-Seiten = FEHLER;
       Akzentfarben der Szenarien in ERLAUBTE_FARBEN (TEIL 2.2/2.14).
       Davor 17.12.2026 (2): Kollegen-Fassung LW_FASSUNG=kollegen – eigene Kernkompetenz-Kürzel ohne KERN_ANZAHL,
       kein STORYORDNER; LW_FIGUR_POS=links; SPRACHE: data-sp in HTML-Kommentaren zählt nicht.
       Davor 17.12.2026 (Kollegen-Fassung: einstellungen_anwenden() – Startseite, Impressum, Feedback, Figur und
       Sprache (LW_IMPRESSUM, LW_FEEDBACK, LW_FIGUR_HTML, LW_ZWEISPRACHIG) setzt lw_einstellungen.py ein; derselbe
       Schritt läuft beim Vergleich mit der Vorlage (LSENGINE/UEENGINE/SWENGINE). titel-en nur bei LW_ZWEISPRACHIG=an.
       In der Werkstatt ändert sich nichts.
       Davor 16.12.2026 (ANREDE: Schreibwerkstatt der Oberstufe – geprüft wird nur der Datenblock, nicht die Engine-Texte;
       16.12.2026 (3): LWEINDEUTIG – je Ordner eine Lernwelt; Basislager-Name, schluessel, kurz, salz
       auf der ganzen Website eindeutig (TEIL 2.14).
       Davor 16.12.2026 (2): SKERN_VERSION v10 – Form punkte mit rasterY, Regler in der Demo-Steuerspalte.
       Davor 16.12.2026: SKERN_VERSION v9 – Formen teilerbau, menge; Häkchen-Zelle; Textfeld term:true.
       Davor 15.12.2026 (3): SKERN_VERSION v8 – Block demo (seiteneigene Erkundung) im Lernseiten-Baukasten, LS prüft id und bau();
       Formen primfaktoren (soll ergibt n) und faktorbaum (n zusammengesetzt).
       Davor 15.12.2026 (2): Hinweise IDTOT (getElementById auf eine Kennung, die die Seite nirgends anlegt),
       TABFLEX (display:flex direkt auf <td>/<th>), TRENNUNG (hyphens:auto ohne overflow-wrap bzw. ohne
       <html lang>), TEIL 7.6;
       15.12.2026 (Langtext und Schreibwerkstatt: LT/LTALT – Baustein baustein_langtext.html (Form 'langtext',
       Erwartungshorizont ≥ 2, Musterlösung), SW/SWENGINE/SWALT – Schreibwerkstatt _sw aus baustein_schreibwerkstatt.html,
       SKERN_VERSION v7, Farbe #f7c6c9 (roter Textmarker), TEIL 2.17/4.8;
       Zusammenführung Übungs-Baukasten + main: SKERN_VERSION v6 = Seiten-Kern v5 des Übungs-Zweigs
       mit dem Fremdstand-Schutz aus main (Kennung, Stand je Form, abgesicherter Bau), LS_VERSION v2;
       ZFALT: Zeichenfeld v3.0 – Leisten links/rechts, Geodreieck und Zirkel immer, Geodreieck in Größenstufen;
       14.12.2026: Übungs-Baukasten: jede _ue aus baustein_uebung.html – UEENGINE, UE, UEALT, UEBAU,
       KERNGLEICH (Seiten-Kern und gemeinsame Bausteine wie im Lernseiten-Baukasten), Zahlen-Generatoren
       werden mit node 25-mal ausprobiert; Story-Engine v28.4: Dezimalpunkt in Skala und Regler bei englischen Storys;
       Story-Engine v28.3: Fahrzeuge 'kanu' und 'haengebruecke', Gelände 'schlucht';
       META/SPRACHE: Meta-Tags werden ohne HTML-Kommentare gelesen – ein Beispiel-Tag in
       einer Bausteinbeschreibung zählt nicht mehr; TREX: auch die Dino-CSS-Variante „-Block im <head>: -->“
       ohne <style> davor; STYLE: zweites <style> in einem Style-Block, </style> fehlt;
       16.12.2026: FTALT: Formeltool v2.5 – im Feld 'gem' sind leere Zähler- und Nennerfelder eine ganze Zahl;
       16.12.2026: LWALT: Lernwelt-Engine v2.2 – Aufgabentyp faerben; FTALT: Formeltool v2.4 – leere Ganze im Feld
       'gem' zählen als 0 Ganze;
       15.12.2026: SKERN_VERSION v3 / LS_VERSION v2 – Zustand mit Seiten-Kennung (fremder Stand bei gleichem
       Dateinamen wird verworfen, Gruppen-Stand gc|<datei> mit), Stand je Aufgabe an die Form gebunden, Bau von
       Blöcken und Aufgaben abgesichert (kein Abbruch der ganzen Seite).
       SKERN_VERSION v2 – Form nullstellen im Lernseiten-Baukasten, LS prüft soll/felder;
       LSENGINE: Baukasten-Seiten eines Sprachfachs ohne Sprach-Baustein – Deutsch bleibt deutsch;
       LWALT: Lernwelt-Engine v2.1.2 – Zuordnen auf liegendes Teil; FTALT: Formeltool v2.3 – getippte
       gemischte Zahl „4 3/4“)
       14.12.2026 (TITEL: Link-Titel wie build_hub.py lesen – Kommentartext oder fehlender <title> = FEHLER;
       13.12.2026: NEULADEN: Neulade-Schutz Stufe 2 v2 – Elementwege ohne Formel-Elemente, ältere Fassung = FEHLER; LWALT: Lernwelt-Engine v2.1.1; LW: Lernwelt-Engine v2.1 – Dezimalzahlen, Ergänzen, Typ bruch braucht das Formeltool; FTALT: Formeltool v2.2 (Taste Periode);
       13.12.2026: NIVEAUORT: Niveaustufen stehen unter den Reitern, nicht darüber – Hinweis, TEIL 2.3;
       12.12.2026 (NIVEAUWAHL: Niveaustufen erst wählen – kein Knopf vorausgewählt, Hinweis
       „Wähle die Schwierigkeitsstufe“ Pflicht, TEIL 2.3; SFSALT: Schritt-für-Schritt-Engine v5;
12.12.2026 (2): NEULADEN kennt baustein_neuladeschutz2.html (Stufe 2 für Bestandsseiten); LATEXREST
       erkennt auch $…$-Formeln;
       12.12.2026: TIPPZU erkennt auch .tipp-box{display:none};
       12.12.2026: FTBRUCH: Zahlenfelder (inputmode="numeric"/"decimal", type=number), Einheitenfelder und zweisprachige Zähler/Nenner-Labels zählen nicht als Freitext;
       12.12.2026: NEULADEN: Stufe-2-Baustein nie zusammen mit eigenem Stand (sessionStorage der Seite, SfS-Engine); MJXGROESSE ignoriert :not(mjx-container…); NAVALT v8.2.
       27.12.2026: NAVALT v8.4 (Fähnchen im Dino, Knöpfe ausgeblendet, solange die Tastatur da ist).
       11.12.2026: WIEDERHOLUNG: Reitertext auch aus data-sp-Spans; NAVALT: Navigationsleiste v8.1 – Dino hält Fähnchen auf zweisprachigen Seiten; SFSALT: Schritt-für-Schritt-Engine v4 zweisprachig;
       ZFALT: Zeichenfeld v2.6, FTALT: Formeltool v2.1 – beide folgen dem Sprach-Baustein;
       hubignore in den ersten 16 KB statt 4096 Byte (Kopf mit Dauer-Speicher und Sprach-Baustein);
       SPRACHE: Sprach-Baustein baustein_sprache.html – unverändert, am Anfang des <head>, nicht auf
       EXAM/Sprachfach, data-sp-Paare, SP() ohne Baustein = FEHLER, einsprachige Seite = Hinweis, TEIL 3.9;
       NAVALT: Navigationsleiste v8 zweisprachig mit Umschalter;
       VORAUS: Basislager einer Lernwelt ohne Meta-Tag voraussetzungen oder umfang = FEHLER, TEIL 2.14;
       Story-Engine v28.2: zeitraum nachEnde 'jaehrlich' + offenBis 'MM-TT' geprüft, ADVENTJAHR =
       Hinweis bei Adventskalender mit Zeitraum, aber nicht jährlich, TEIL 2.11;
       LWA: Auswertungsseite einer Lernwelt – hubignore, Baustein, WELT wie im Basislager, Vorlage;
       LW: Code wächst mit, bis 45 Häkchen, Engine v1.3;
       10.12.2026: LW: Lernwelt _lw aus baustein_lernwelt.html – Engine, hubignore außer Basislager, gleicher
       Datenblock WELT auf allen Seiten, Bit-Reihenfolge, TEIL 2.14;
       09.12.2026: ZFALT: Zeichenfeld v2.4 – Geodreieck mit zwei gegenläufigen Gradskalen; Story-Engine v28.1: 'reihe' mit satzanfang/satzzeichen, Hinweis bei verratenem Satzanfang;
       Kernkompetenzen Deutsch D4-1 … D4-8; STORY: 'konstruktion' in Storys wieder erlaubt; ZFALT: Zeichenfeld v2.3 mit ✋ Verschieben; 08.12.: Zeichenfeld v2 – Geodreieck direkt anfassen, Linie an der Kante sichtbar; NAVALT: Navigationsleiste v7.2 mit ↺ Seite neu beginnen; STORY: 'konstruktion' in Storys vorerst = Fehler; Story-Engine v28: Wegweiser 'kurs'/'wegweiser' – Prüfung STORY: höchstens 4 Arme, Stil,
       lange Armaufschrift = Hinweis; ZF: Zeichenfeld (baustein_zeichenfeld.html) genutzt, aber Block fehlt = FEHLER, alte Fassung = Hinweis
       ZFALT, ANHANG A.2; Story-Engine v27: Konstruktion 'konstruktion' – Prüfung STORY: soll-Elemente, Werkzeuge;
       07.12.2026: DAUER: Dauer-Speicher (baustein_dauerspeicher.html, 7 Tage) fehlt/verändert/nicht am
       Anfang des <head> oder auf einer EXAM-Seite = FEHLER, TEIL 6.2; STORAGE: localStorage nur im Baustein;
       FTBRUCH: Bruchrechnung Klasse 5–10 mit Freitextfeld ohne Formeltool = Hinweis, TEIL 4.7;
       05.12.2026: STORYEN: Story ohne englische Fassung STORY.en bzw. unvollständig = Hinweis, Sprachfach mit STORY.en = Hinweis, TEIL 2.11;
       03.12.2026: VORAUS: Story ohne Meta-Tag voraussetzungen bzw. Adventskalender ohne jahr = FEHLER, TEIL 2.11;
       01.12.2026: KERN: Story ohne Meta-Tag kernkompetenzen = FEHLER, in jedem Fach, TEIL 2.11;
       DOPPELT nur im selben Gültigkeitsbereich, ohne Kommentare/Zeichenketten –
       lokale Hilfsfunktionen gleichen Namens sind kein Fehler mehr; STORAGE ignoriert Kommentare
       („kein localStorage"); Neulade-Schutz TEIL 6.1: NEULADEN nennt Stufe 1/2, Stufe-1-Baustein
       verändert/mehrfach = FEHLER, Hinweis NEULADEN1 bei nur Stufe 1;
       UEBUNG: Übungsseiten ohne Ablaufplan, Sozialform und Methoden, TEIL 0 Nr. 39;
       28.11.2026: Planung: Zeitbudget ≤ 70 % bis zur Präsentation (ZEIT, data-stunde/data-min/
       data-rest), drei Wege Umweg/Abkürzung/Profi auf Lernseiten (DIFF), eigener EA-/PA-Ersatz
       bei Sozialform-Wahl (SOZIAL), TEIL 2.10/2.12/3.8; Gruppen-Baustein v3 (Namen, Rollen,
       Phasen-Uhr gc-uhr), Prüfung GCUHR: Uhr-Zeit passt nicht zum Ablaufplan;
       30.11.2026: Story-Engine v21: Prismen und Würfel 'prisma' (luecke/wort/wuerfel); Prüfung STORY: Modus, Stil,
       Seitenzahl 2–8 (2 = Flipkarte), soll auf einer Seite, Lücken = Prismen, Wort lösbar, Nachbarn gleich viele Seiten,
       drehen: 2 nur bei Würfeln mit 6 Seiten;
       30.11.2026: DOPPELT zählt keine Funktionen in Block-Kommentaren (Vorlage szene() im Story-Baustein);
       30.11.2026: Prüfung STORYKI: KI-Bilder in Storys brauchen Etikett „KI“ und fachlichen Warnhinweis
       in intro und ende (TEIL 2.11);
       Story-Engine v20: Wörter antippen (Schreibhilfe w, Übersetzung + Vorlesen);
       Prüfung STORY: w(…) in Antwortknöpfen;
       Story-Engine v19: Fangspiel mit Vollbild-Knopf;
       Story-Engine v18: Fangspiel mit Formen (form), Legende vor dem Start, Mülleimer (muell); Prüfung STORY: Form, Form+Farbe eindeutig;
       Story-Engine v15: Suchbild 'suchbild' (Stellen im Bild antippen); Prüfung STORY: Bild, Punkte, x/y;
       Story-Engine v14: Fangspiel 'fang' (Teilchen antippen); Prüfung STORY: Sorten, ok-Teilchen, Farbe, Ziel, Zeit;
       27.11.2026: Story-Engine v13: Antwort am Wegende bei 'kurs'/'fahrzeug'; v12: Steinweg 'reihe' und Lückenfelder 'luecken'; Prüfung STORY: Teile/Lösungen, Zeilen;
       Story-Engine v9: falsch gelöstes Rätsel bleibt sichtbar, Umweg mit Banner;
       Story-Engine v8: Symbolwand 'wand' – Runen in Nischen sortieren; Prüfung STORY:
       2–4 Nischen, 3–12 Zeichen, jede Nische gültig, bekannte und verschiedene Runen;
       26.11.2026: Story-Engine v7: Wegwahl 'kurs' – Steuerrad, Personen, Wesen; Prüfung STORY:
       genau eine richtige Option, 2–5 Optionen, bekannte modus/fahrzeug/wesen;
       Story-Engine v6: Fantasy-Stil;
       25.11.2026: Story-Engine v5: Spielzeug-Paket – 8 neue Rätselgeräte;
       Story-Engine v4: Fantasie-Paket – Edelsteine, Uhr mit Minutenring, Hebel,
       Korrekturrunde; Prüfung STORY: Uhr-Bruch muss auf Stunden (≤ 12) und Minuten (≤ 60) passen;
       Story-Engine v3: Rätselgeräte uhr/schloss/steck/felder/schalter,
       Prüfung STORY kennt die neuen Antwortarten und prüft Diamanten-Steckplätze;
       Formeltool v2: Tastenleiste dezent unter dem Feld, nur bei aktivem Feld,
       Prüfung FT/FTALT; Dino-CSS mit Kommentarrest aus dem Baustein, Prüfung TREX;
       22.11.2026: Story-Seiten im Ordner spiele/ der Jahrgangsstufe, Prüfung STORYORDNER;
       Rückblick-KA-Engine v6 und SfS-Engine v3 mit Formeltool, art term;
       Story-Engine v2: Testcode STORY.testcode für SuS-Testgruppen, Prüfung STORY;
       Story-Seiten _story aus baustein_story.html, Prüfung STORY, TEIL 2.11;
       Formeltool baustein_formeltool.html, Prüfung FT, TEIL 4.7;
       21.11.2026: Operatoren nach NRW-Liste: Prüfung OPERATOR meldet die aufgehobene
       Regel „bestimme = kein Rechenweg“, TEIL 3.2a;
       19.11.2026: Ablaufplan oben und aufklappbar, Prüfung ABLAUF, TEIL 3.8;
       EXAM-Seiten _exam aus _wartung/exam/baustein_exam.html: typ Exam, ohne
       Navigationsleiste, MathJax nur bei Formeln, Anrede nur im EXAM-INHALT, Prüfung EXAM;
       Navigationsleiste v7 mit schwebendem QR-Knopf, Prüfung NAV;
       Gruppenarbeit: Baustein Gruppen-Check, Regeln GC/GCALT/GRUPPE, TEIL 2.10;
       Kernkompetenzen: Meta-Tag kernkompetenzen, Prüfung KERN, TEIL 2.9;
       Rückblick-KA-Engine v5: Anrede über data-anrede, Kurswahl für Parallelkurse (KA.kurse);
       Rückblick-KA-Engine v4 mit KA.kern / Karte „Fit bleiben";
       Navigationsleiste v6 mit neutralen Feedback-Texten; Anrede: Oberstufe „Sie", Prüfung ANREDE, TEIL 3.7;
       Rückblick-KA-Engine v2: negative soll-Werte, art 'zeichen';
       Rückblick KA _rbka aus baustein_rueckblick_klassenarbeit.html, TEIL 2.8; neues Suffix
       _kavb für KA-Vorbereitung, TEIL 9; Schritt für Schritt _sfs, TEIL 2.7; Navigationsleiste
       Pflicht, TEIL 3.6; Google Fonts nicht mehr erlaubt, TEIL 8.1)
"""
import io
import os
import re
import sys
import glob
import math
import json
import colorsys
import html
import urllib.parse
from fractions import Fraction
from html.parser import HTMLParser

# ---------------------------------------------------------------- Farbschema
ERLAUBTE_FARBEN = {
    '#22303f', '#ffffff', '#fff', '#1e7d32', '#c1272d',
    '#b8860b', '#fdf3d9', '#96690a',
    '#c97a2e', '#a5611e', '#fbeee0', '#faf7f2', '#e4dcd0',
    '#2f5fa6', '#1f4680', '#e6eefb', '#f6f8fb', '#dbe3ee',
    '#6b7686', '#eef0f3', '#f7f8fa', '#e2e6ec',
    '#f7c6c9',   # roter Textmarker: Korrekturblatt (Langtext, EXAM-Auswertung), seit 15.12.2026
    # Akzentfarben der Lernwelt-Szenarien (Engine v2.3, seit 18.12.2026, TEIL 2.2) – stehen nur im Engine-CSS
    '#1d7f7e', '#135f5e', '#ddf1f0',   # tuerkis
    '#a8384b', '#7f2536', '#f8e4e8',   # bordeaux
    '#3d4f9e', '#2a3878', '#e7eaf7',   # nachtblau
    '#6a7a1c', '#4e5b12', '#eff2da',   # oliv
    '#7a4fa8', '#5a3684', '#f0e8f8',   # violett
}
BEKANNT_FALSCH = {'#e07b1a', '#d98324', '#e8943c', '#1565c0', '#1976d2'}

META_PFLICHT = ['description', 'keywords', 'typ', 'klasse', 'fach', 'oberthema', 'thema']
SUFFIX_TYP = {'_ls': 'Lernseite', '_ue': 'Übung', '_test': 'Test',
              '_rbka': 'Rückblick KA', '_kavb': 'KA-Vorbereitung',
              '_rb': 'Rückblick', '_ka': 'Klassenarbeit',
              '_bonus': 'Bonus', '_sfs': 'Schritt für Schritt', '_exam': 'Exam',
              '_story': 'Story', '_lw': 'Lernwelt', '_sw': 'Schreibwerkstatt'}
ERLAUBTE_HOSTS = ('cdn.jsdelivr.net/npm/mathjax',)   # Google Fonts seit 16.10.2026 nicht mehr

# Schritt-für-Schritt-Engine (baustein_schritt_fuer_schritt.html, TEIL 2.7)
# Niveau-Knöpfe aller bekannten Bauarten (Vorlagen und Bestand), TEIL 2.3
NV_KNOPF = r'nvbtn|stufenbtn|stufbtn|niveau-btn|stufe-btn|lvbtn|lvl-btn'
SFS_TYP = 'Schritt für Schritt'
SFS_VERSION = 'v8'   # v8 (27.12.2026): Sprungziele; v7 (18.12.2026): „Häufiger Fehler“ je Heft-Schritt; v6: .fehler je Wiederholungsaufgabe, Raster einmal oben
SFS_MARKE = 'BAUSTEIN: Schritt-für-Schritt-Engine'

# Rückblick-KA-Engine (baustein_rueckblick_klassenarbeit.html, TEIL 2.8)
RBKA_TYP = 'Rückblick KA'
RBKA_VERSION = 'v6.1'
RBKA_MARKE = 'BAUSTEIN: Rückblick-KA-Engine'

# Story-Engine (baustein_story.html, TEIL 2.11)
STORY_TYP = 'Story'
STORY_VERSION = 'v31'   # v31 (18.12.2026): Rätselgeräte im eigenen Baustein (RG); v30: Zahlenräder, 9 neue Geräte
STORY_MARKE = 'BAUSTEIN: Story-Engine'
STORY_ARTEN = ('zahl', 'bruch', 'term', 'text', 'wahl',                 # v1/v2
               'uhr', 'schloss', 'steck', 'felder', 'schalter',      # v3: Rätselgeräte
               'wuerfel', 'karten', 'abakus', 'thermo', 'zeit',      # v5: Spielzeug-Paket
               'gitter', 'kompass', 'regler',
               'kurs',                                                # v7: Wegwahl
               'wand',                                                # v8: Symbolwand
               'reihe', 'luecken',                                    # v12: Steinweg, Lückenfelder
               'fang',                                                # v14: Fangspiel
               'suchbild',                                            # v15: Suchbild
               'prisma',                                              # v21: Prismen und Würfel
               'pfeil', 'zeigen',                                     # v23: Pfeil und Bogen, Stelle zeigen
               'konstruktion',                                        # v27: Konstruktion (Zeichenfeld)
               'drehschalter', 'tastenfeld', 'kabel', 'sortieren',   # v30: neue Rätselgeräte
               'tresor', 'waage', 'scheibe', 'rohre', 'zahnrad')
STORY_KURS_MODUS = ('fahrzeug', 'gruppe', 'wesen', 'wegweiser')          # v28: Wegweiser
STORY_WEGWEISER_STIL = ('holz', 'schild', 'messing')
STORY_FAHRZEUGE = ('boot', 'uboot', 'floss', 'schlitten', 'kutsche', 'lore', 'ballon', 'rakete',
                   'kanu', 'haengebruecke')                              # v28.3
STORY_GELAENDE = ('wasser', 'tiefsee', 'zelle', 'schnee', 'land', 'himmel', 'weltall', 'schlucht')   # v28.3: schlucht
STORY_RUNEN = ('sonne', 'mond', 'stern', 'auge', 'spirale', 'welle', 'blitz', 'schluessel', 'krone', 'blatt',
               'dreieck', 'raute')
STORY_WESEN = ('eule', 'fuchs', 'drache', 'roboter', 'geist', 'zwerg', 'golem', 'fee', 'troll', 'organell')

STORY_KONSTRUKTION = ('punkt', 'strecke', 'gerade', 'lot', 'parallele', 'kreis', 'bogen')

# Lernwelt (baustein_lernwelt.html, TEIL 2.14): Basislager + Gegenden, gemeinsamer Stand, Fortschritts-Code
LWELT_TYP = 'Lernwelt'
LWELT_VERSION = 'v2.15'         # v2.15 (30.12.2026): Dreiecke (dreieck, kosinus, seiten, messung); v2.14 (29.12.2026): Quadratische Gleichungen (Typ quadratisch); v2.13 (27.12.2026): Sperre nach dem Lösungsweg, neueAufgabe; v2.12 (27.12.2026): Extra-Aufgaben (extra:true); v2.11 (27.12.2026): gezielte Rückmeldung bei rechnen und Termen, mc mit h je Option, Lösungsweg zählt erst mit neuen Zahlen, atelierPause, luecke, stellenwert, lehrkraft; v2.10 (27.12.2026): Lineare Gleichungssysteme (Typ lgs, lw-graph geraden, punkte mit zwei Graphen, WELT.wahlpflicht); v2.9 (27.12.2026): Daten (Typen saeulen und boxplot, LW.saeulenHTML, LW.boxplotHTML); v2.8 (26.12.2026): Parabeln (lw-graph parabel und ergaenzung, Typ parabel, Formen scheitel und nullstellen, lw-schritte); v2.7 (25.12.2026): Figur mit Gimmicks (FIGUREN); v2.6 (25.12.2026): Challenge-Ort; v2.5 (23.12.2026): lw-graph, Typen punkte und skizze, graphHTML, tags, Anrede „Sie“; v2.4 (22.12.2026): Typen term und umformen, rueckblick; v2.3.1 (18.12.2026): Szenario als Vorlage mit Abweichungen, Orte, Akzent --lw-akz; v2.3: Szenario wählbar
# v2.3: Szenarien und feste Akzentfarben – gleich wie SZENARIEN und FARBEN in baustein_lernwelt.html
LWELT_SZENARIEN = ('expedition', 'inselstamm', 'burg', 'sonnensystem', 'urwaldvoegel')
LWELT_FARBEN = ('orange', 'tuerkis', 'bordeaux', 'nachtblau', 'oliv', 'violett')
# v2.3.1: erlaubte Abweichungen in WELT.szenario = { vorlage, woerter, icons, orte, farbe }
LWELT_SZ_FELDER = ('vorlage', 'woerter', 'icons', 'orte', 'farbe')
LWELT_WOERTER = ('im', 'lager', 'zurueck', 'hin', 'name', 'keinName', 'code', 'buch', 'inBuch', 'auftrag', 'bericht',
                 'mehr', 'bibo', 'bereich', 'bereiche')
LWELT_ICONS = ('figur', 'lager', 'code', 'auftrag', 'buch', 'bericht', 'bibo', 'grundlage', 'fortgeschritten', 'profi')
LWELT_ORTE = ('training', 'atelier', 'experten', 'gipfel', 'challenge')
LWELT_ORT_FELDER = ('icon', 'name', 'artikel')


# v2.5: bewegliche Graphen (GEGEND.graphen, data-graph)
LWELT_GRAPH_MODI = ('steigung', 'sekante', 'h', 'tangente', 'rueckwaerts', 'parabel', 'ergaenzung', 'geraden', 'dreieck', 'kosinus')


def _lw_maske(t, texte=True):
    """JS-Text gleicher Länge: Kommentare und (mit texte) Inhalte von Zeichenketten als Leerzeichen; Anführungszeichen bleiben."""
    def leer(m):
        s = m.group(0)
        if s[0] == '/':
            return re.sub(r'[^\n]', ' ', s)
        return s[0] + re.sub(r'[^\n]', ' ', s[1:-1]) + s[-1] if texte else s
    return re.sub(r'/\*.*?\*/|//[^\n]*|\'(?:[^\'\\\n]|\\.)*\'|"(?:[^"\\\n]|\\.)*"|`(?:[^`\\]|\\.)*`', leer, t, flags=re.S)


def _lw_paar(maske, i):
    """Ende (hinter der Klammer) zur öffnenden Klammer an Stelle i des maskierten Textes."""
    tiefe = 0
    for j in range(i, len(maske)):
        if maske[j] in '{[(':
            tiefe += 1
        elif maske[j] in '}])':
            tiefe -= 1
            if tiefe == 0:
                return j + 1
    return len(maske)


def _lw_oben(t, maske, a, e):
    """Oberste Felder des Objekts t[a:e] = {…}: {name: Stelle des Werts}. Verträgt function(x){ … } als Wert."""
    felder, tiefe, j = {}, 0, a
    while j < e:
        c = maske[j]
        if c in '{[(':
            tiefe += 1
        elif c in '}])':
            tiefe -= 1
        if tiefe == 1 and c in '{,':
            m = re.compile(r'\s*(?:([A-Za-z_$][\w$]*)|([\'"])\s*\2)\s*:\s*').match(maske, j + 1)
            if m:
                name = m.group(1) or t[m.start():m.end()].strip().rstrip(':').strip().strip('\'"')
                felder[name] = m.end()
                j = m.end()
                continue
        j += 1
    return felder


def _lw_text(t, i):
    """Zeichenkette ab Stelle i ohne Anführungszeichen; None, wenn dort keine steht (z. B. Funktion oder TX(…))."""
    m = re.compile(r'\'((?:[^\'\\]|\\.)*)\'|"((?:[^"\\]|\\.)*)"').match(t, i)
    return (m.group(1) or m.group(2) or '') if m else None


def lwelt_daten(js):
    """Skripte einer Lernwelt-Seite ohne Engine und ohne die englischen Teile en: {…} – gleiche Grundlage für LW, ANREDE, KENNZ."""
    d = LWELT_ENGINE_BLOCK.sub(' ', js)
    while True:
        maske = _lw_maske(d)
        m = re.search(r'(?<![\w.$])en\s*:\s*\{', maske)
        if not m:
            return d, maske
        d = d[:m.start()] + d[_lw_paar(maske, m.end() - 1):]


def _lw_zahlen(t, maske, i):
    """Zahlenliste […] ab Stelle i; None, wenn dort keine reine Liste aus Zahlen steht."""
    if i is None or maske[i] != '[':
        return None
    try:
        return [float(x) for x in t[i + 1:_lw_paar(maske, i) - 1].split(',') if x.strip()]
    except ValueError:
        return None


def _lw_zahl(t, i, sonst=None):
    m = re.compile(r'-?\d+(?:\.\d+)?(?=\s*[,}\n])').match(t, i) if i is not None else None
    return float(m.group(0)) if m else sonst


def lwelt_kennwerte(daten):
    """Minimum, Quartile, Median, Maximum; bei ungerader Anzahl zählt der Median in den Hälften nicht mit (TEIL 2.13)."""
    s = sorted(daten)
    n = len(s)

    def mitte(t):
        k = len(t)
        return t[k // 2] if k % 2 else (t[k // 2 - 1] + t[k // 2]) / 2
    if n == 1:
        return s * 5
    return [s[0], mitte(s[:n // 2]), mitte(s), mitte(s[n - n // 2:]), s[-1]]


def _lw_daten_funde(d, maske, typ, f):
    """Engine v2.9: Zahlen eines saeulen- bzw. boxplot-Objekts mit den Feldern f prüfen (nur, was als Zahl dasteht)."""
    funde, soll = [], _lw_zahlen(d, maske, f.get('soll'))
    raster = _lw_zahl(d, f.get('raster'), 1.0 if typ == 'saeulen' else 0.5)
    if soll and raster and any(abs(v / raster - round(v / raster)) > 1e-6 for v in soll):
        funde.append('soll liegt nicht auf dem raster %g' % raster)
    if typ == 'saeulen':
        y, wahl = _lw_zahlen(d, maske, f.get('y')), _lw_zahlen(d, maske, f.get('achseWaehlen'))
        if y is None and 'y' not in f:
            funde.append('y fehlt (Achse, z. B. y:[0, 30])')
        if y and y[0] != 0:
            funde.append('die Achse beginnt nicht bei 0')
        if soll and y and (min(soll) < 0 or (max(soll) > y[-1] and not wahl)):
            funde.append('soll liegt außerhalb der Achse y')
        schritt = _lw_zahl(d, f.get('schritt'))
        if soll and y and wahl and schritt:
            n = round(y[-1] / schritt)
            if not any(n * w / 3 <= max(soll) <= n * w for w in wahl):
                funde.append('keine Einteilung in achseWaehlen passt zum größten Wert')
        i = f.get('namen')
        if soll and i is not None and maske[i] == '[':
            k = len(re.findall(r'\'(?:[^\'\\]|\\.)*\'|"(?:[^"\\]|\\.)*"', d[i:_lw_paar(maske, i)]))
            if k and k != len(soll):
                funde.append('%d namen, aber %d Werte in soll' % (k, len(soll)))
    else:
        von, bis, daten = _lw_zahl(d, f.get('von')), _lw_zahl(d, f.get('bis')), _lw_zahlen(d, maske, f.get('daten'))
        if soll and len(soll) != 5:
            funde.append('soll braucht fünf Werte')
        elif soll:
            if soll != sorted(soll):
                funde.append('die fünf Werte in soll sind nicht geordnet')
            if (von is not None and min(soll) < von) or (bis is not None and max(soll) > bis):
                funde.append('soll liegt außerhalb von von … bis')
            if daten and any(abs(a - b) > 1e-6 for a, b in zip(soll, lwelt_kennwerte(daten))):
                funde.append('soll passt nicht zu daten – richtig: %s (Median zählt in den Hälften nicht mit, TEIL 2.13)'
                             % ', '.join('%g' % v for v in lwelt_kennwerte(daten)))
    return funde


def _lw_werte(d, maske, i):
    """Liste ab Stelle i mit Texten und Zahlen als Liste von Texten; None, wenn etwas anderes darin steht."""
    if i is None or maske[i] != '[':
        return None
    innen = d[i + 1:_lw_paar(maske, i) - 1]
    teil = r'\s*(?:\'([^\'\\]*)\'|"([^"\\]*)"|(-?\d+(?:\.\d+)?))\s*'
    if not re.fullmatch(teil + r'(?:,' + teil + r')*,?\s*', innen):
        return None
    return [a or b or c for a, b, c in re.findall(teil, innen)]


def _lgs_seite(text, variablen):
    """Linearer Term → [Koeffizienten …, Zahl] als Brüche. ValueError: nicht lesbar oder nicht linear."""
    t = re.sub(r'\s', '', text)
    for a, b in (('−', '-'), ('–', '-'), ('·', '*'), ('×', '*'), (':', '/'), ('÷', '/'), (',', '.')):
        t = t.replace(a, b)
    tk = re.findall(r'\d+(?:\.\d+)?|.', t)
    n, i = len(variablen), [0]

    def ist(z):
        return i[0] < len(tk) and tk[i[0]] in z

    def mal(a, b):
        if any(a[:n]):
            a, b = b, a
        if any(a[:n]):
            raise ValueError('nicht linear')
        return [a[n] * x for x in b]

    def durch(a, b):
        if any(b[:n]) or not b[n]:
            raise ValueError('nicht linear')
        return [x / b[n] for x in a]

    def summe():
        a = produkt()
        while ist('+-'):
            z = 1 if tk[i[0]] == '+' else -1
            i[0] += 1
            a = [x + z * y for x, y in zip(a, produkt())]
        return a

    def produkt():
        a = faktor()
        while i[0] < len(tk) and tk[i[0]] not in '+-)':
            z = tk[i[0]] if tk[i[0]] in '*/' else ''
            i[0] += len(z)
            a = durch(a, faktor()) if z == '/' else mal(a, faktor())
        return a

    def faktor():
        if i[0] >= len(tk):
            raise ValueError('nicht lesbar')
        z = tk[i[0]]
        i[0] += 1
        if z in '+-':
            return [x if z == '+' else -x for x in faktor()]
        if z == '(':
            a = summe()
            if not ist(')'):
                raise ValueError('nicht lesbar')
            i[0] += 1
            return a
        if z in variablen:
            return [Fraction(v == z) for v in variablen] + [Fraction(0)]
        if not z[0].isdigit():
            raise ValueError('nicht lesbar')
        return [Fraction(0)] * n + [Fraction(z)]

    a = summe()
    if i[0] < len(tk):
        raise ValueError('nicht lesbar')
    return a


def lgs_loesung(start, variablen):
    """Lösung des linearen Gleichungssystems: 'keine', 'unendlich' oder Liste von Brüchen."""
    n, zeilen, stufe = len(variablen), [], 0
    for t in start:
        s = t.split('=')
        if len(s) != 2:
            raise ValueError('nicht lesbar')
        a, b = _lgs_seite(s[0], variablen), _lgs_seite(s[1], variablen)
        zeilen.append([x - y for x, y in zip(a[:n], b[:n])] + [b[n] - a[n]])
    for sp in range(n):
        p = next((k for k in range(stufe, len(zeilen)) if zeilen[k][sp]), None)
        if p is None:
            continue
        zeilen[stufe], zeilen[p] = zeilen[p], zeilen[stufe]
        zeilen[stufe] = [x / zeilen[stufe][sp] for x in zeilen[stufe]]
        for k in range(len(zeilen)):
            if k != stufe:
                zeilen[k] = [x - zeilen[k][sp] * y for x, y in zip(zeilen[k], zeilen[stufe])]
        stufe += 1
    if any(z[n] for z in zeilen[stufe:]):
        return 'keine'
    return 'unendlich' if stufe < n else [z[n] for z in zeilen[:n]]


def _lw_lgs_funde(d, maske, f):
    """Engine v2.10: start und soll einer Aufgabe typ:'lgs' nachrechnen (nur, was als Text oder Zahl dasteht)."""
    if 'start' not in f:
        return [] if 'neu' in f else ['start fehlt']
    start = _lw_werte(d, maske, f['start'])
    v = _lw_werte(d, maske, f['variablen']) if 'variablen' in f else ['x', 'y']
    if start is None or v is None:
        return []
    if len(start) < 2:
        return ['start braucht mindestens zwei Gleichungen']
    try:
        ist = lgs_loesung(start, v)
    except ValueError:
        return ['start %s ist kein lineares Gleichungssystem mit den Variablen %s' % (start, ', '.join(v))]
    if 'soll' not in f:
        return ['soll fehlt']
    text = _lw_text(d, f['soll'])
    soll = [text] if text is not None else _lw_werte(d, maske, f['soll'])
    if soll is None:
        return []
    try:
        passt = text == ist if text is not None else isinstance(ist, list) and [Fraction(x.replace(',', '.')) for x in soll] == ist
    except (ValueError, ZeroDivisionError):
        passt = False
    richtig = ist if isinstance(ist, str) else '(' + ' | '.join(str(x) for x in ist) + ')'
    return [] if passt else ['soll passt nicht zu start – nachgerechnet: ' + richtig]


def _quad_wert(text, x=None):
    """Term mit x, Brüchen, Hochzahlen und Wurzeln als Kommazahl. ValueError: nicht lesbar oder nicht definiert."""
    t = re.sub(r'\s', '', text).replace('²', '^2').replace('³', '^3')
    for a, b in (('−', '-'), ('–', '-'), ('·', '*'), ('×', '*'), (':', '/'), ('÷', '/'), (',', '.')):
        t = t.replace(a, b)
    t = re.sub(r'√(\d+(?:\.\d+)?)', r'√(\1)', t.replace('sqrt', '√'))
    tk, i = re.findall(r'\d+(?:\.\d+)?|.', t), [0]

    def ist(z):
        return i[0] < len(tk) and tk[i[0]] in z

    def summe():
        a = produkt()
        while ist('+-'):
            z = 1 if tk[i[0]] == '+' else -1
            i[0] += 1
            a += z * produkt()
        return a

    def produkt():
        a = faktor()
        while i[0] < len(tk) and tk[i[0]] not in '+-)':
            z = tk[i[0]] if tk[i[0]] in '*/' else ''
            i[0] += len(z)
            b = faktor()
            a = a / b if z == '/' else a * b
        return a

    def faktor():
        if ist('+-'):
            z = 1 if tk[i[0]] == '+' else -1
            i[0] += 1
            return z * faktor()
        a = atom()
        if ist('^'):
            i[0] += 1
            a = a ** faktor()
        return a

    def atom():
        if i[0] >= len(tk):
            raise ValueError('nicht lesbar')
        z = tk[i[0]]
        i[0] += 1
        if z == '√' and ist('('):
            return math.sqrt(atom())
        if z == '(':
            a = summe()
            if not ist(')'):
                raise ValueError('nicht lesbar')
            i[0] += 1
            return a
        if z == 'x' and x is not None:
            return float(x)
        if not z[0].isdigit():
            raise ValueError('nicht lesbar')
        return float(z)

    try:
        a = summe()
    except (ZeroDivisionError, OverflowError):
        raise ValueError('nicht definiert')
    if i[0] < len(tk):
        raise ValueError('nicht lesbar')
    return a


def quad_loesungen(start):
    """Reelle Lösungen einer Gleichung bis Grad 3 in x, aufsteigend. None: so nicht nachrechenbar (x im Nenner, höherer Grad, zerfällt nicht)."""
    s = start.split('=')
    if len(s) != 2:
        raise ValueError('nicht lesbar')

    def f(x):
        return _quad_wert(s[0], x) - _quad_wert(s[1], x)

    f0, f1, fm, f2 = f(0), f(1), f(-1), f(2)
    b = (f1 + fm) / 2 - f0
    a = ((f2 - f0 - 4 * b) / 2 - (f1 - fm) / 2) / 3
    c = (f1 - fm) / 2 - a
    a, b, c = [0.0 if abs(k) < 1e-9 else k for k in (a, b, c)]
    if any(abs(f(x) - (((a * x + b) * x + c) * x + f0)) > 1e-6 for x in (3, -2, 5)):
        return None
    if a:                                         # Grad 3: eine ganzzahlige Lösung suchen und abspalten
        n = next((k for k in range(-50, 51) if abs(f(k)) < 1e-7), None)
        if n is None:
            return None
        return sorted(set([float(n)] + [x for x in _abc(a, b + a * n, c + (b + a * n) * n) if abs(x - n) > 1e-9]))
    return _abc(b, c, f0) if b or c else None


def _abc(a, b, c):
    """Reelle Lösungen von a·x² + b·x + c = 0 (auch a = 0), aufsteigend."""
    if not a:
        return [-c / b] if b else []
    d = b * b - 4 * a * c
    if abs(d) <= 1e-9 * max(1, b * b):
        return [-b / (2 * a)]
    return [] if d < 0 else sorted([(-b - math.sqrt(d)) / (2 * a), (-b + math.sqrt(d)) / (2 * a)])


def _lw_quad_funde(d, maske, f):
    """Engine v2.14: start, soll und passt einer Aufgabe typ:'quadratisch' nachrechnen (nur, was als Text oder Zahl dasteht)."""
    if 'start' not in f:
        return [] if 'neu' in f else ['start fehlt']
    start = _lw_text(d, f['start'])
    v = _lw_text(d, f['variable']) if 'variable' in f else 'x'
    if start is None or v is None:
        return []
    try:
        ist = quad_loesungen(start.replace('sqrt', '√').replace(v, 'x'))
    except ValueError:
        return ['start „%s“ ist keine lesbare Gleichung mit der Variablen %s' % (start, v)]
    if ist is None:
        return []

    def werte(k):                                 # Liste, einzelner Wert oder 'keine'; None: steht nicht als Text oder Zahl da
        t = _lw_text(d, f[k])
        w = ([] if t == 'keine' else [t]) if t is not None else _lw_werte(d, maske, f[k]) if maske[f[k]] == '[' else [_lw_zahl(d, f[k])]
        return None if w is None or None in w else sorted(_quad_wert(str(x)) for x in w)

    def gleich(a, b):
        return len(a) == len(b) and all(abs(x - y) < 1e-7 for x, y in zip(a, b))

    funde, text = [], ' und '.join(('%.6g' % x).replace('.', ',') for x in ist) or 'keine'
    try:
        soll = werte('soll') if 'soll' in f else None
        if soll is not None and not gleich(soll, ist):
            funde.append('soll passt nicht zu start – nachgerechnet: %s (soll:[7, 2] sind hier zwei Lösungen, nicht 7/2)' % text)
        passt = werte('passt') if 'passt' in f else None
        if passt and not all(any(abs(x - y) < 1e-7 for y in ist) for x in passt):
            funde.append('passt nennt einen Wert, der keine Lösung ist – nachgerechnet: %s' % text)
    except ValueError:
        funde.append('soll oder passt ist nicht lesbar – nötig sind Zahlen wie 3, 7/2 oder 2+√3')
    return funde


def lwelt_dreieck(o):
    """Winkel (alpha, beta, gamma) zu den Angaben a, b, c, alpha, beta, gamma – gleicher Rechenweg wie LW.dreieck; None: kein eindeutiges Dreieck."""
    s0, w0 = [o.get(n) for n in ('a', 'b', 'c')], [o.get(n) for n in ('alpha', 'beta', 'gamma')]
    if any(v is not None and v <= 0 for v in s0 + w0) or any(v is not None and v >= 180 for v in w0):
        return None
    if s0 == [None] * 3:
        s0[2] = 10
    s, w, rad = s0[:], w0[:], math.radians

    def cos_satz(p, q, r):
        return math.degrees(math.acos((p * p + q * q - r * r) / (2 * p * q)))

    try:
        for i in list(range(3)) * 6:
            j, k = (i + 1) % 3, (i + 2) % 3
            if w[i] is None and w[j] is not None and w[k] is not None:
                w[i] = 180 - w[j] - w[k]
            if None not in s:
                if w[i] is None:
                    w[i] = cos_satz(s[j], s[k], s[i])
            elif s[i] is None and s[j] is not None and s[k] is not None and w[i] is not None:
                s[i] = math.sqrt(s[j] ** 2 + s[k] ** 2 - 2 * s[j] * s[k] * math.cos(rad(w[i])))
            elif s[i] is not None and w[i] is not None:
                for m in (j, k):
                    if s[m] is None and w[m] is not None:
                        s[m] = s[i] * math.sin(rad(w[m])) / math.sin(rad(w[i]))
                    elif w[m] is None and s[m] is not None:   # zwei Seiten, Winkel nicht dazwischen: nur, wenn eindeutig
                        x = s[m] * math.sin(rad(w[i])) / s[i]
                        if abs(x - 1) < 1e-9:
                            w[m] = 90
                        elif x < 1 and (s[i] >= s[m] or w[i] >= 90):
                            w[m] = math.degrees(math.asin(x))
        if None in s + w or min(s + w) <= 0 or abs(sum(w) - 180) > 0.5:
            return None
        for i in range(3):                        # auch überzählige Angaben müssen passen (gerundete sind erlaubt)
            if abs(cos_satz(s[(i + 1) % 3], s[(i + 2) % 3], s[i]) - w[i]) > 0.5:
                return None
    except (ValueError, ZeroDivisionError):       # Dreiecksungleichung verletzt
        return None
    return tuple(w)


def _lw_dreieck_funde(d, f, typ):
    """Angaben zu LW.dreieckHTML und typ:'seiten' nachrechnen; stehen dort keine reinen Zahlen, wird nicht geprüft."""
    namen, o = [n for n in ('a', 'b', 'c', 'alpha', 'beta', 'gamma') if n in f], {}
    for n in namen:
        o[n] = _lw_zahl(d, f[n])
    funde = []
    if None not in o.values():
        w = lwelt_dreieck(o)
        if w is None:
            return ['Angaben %s ergeben kein eindeutiges Dreieck' % ', '.join('%s:%g' % x for x in o.items())]
        von = _lw_text(d, f['von']) if 'von' in f else 'A' if typ else None
        recht = [e for e, x in zip('ABC', w) if abs(x - 90) < 0.05]
        if typ and not recht:
            funde.append('kein rechter Winkel – Hypotenuse, Ankathete und Gegenkathete gibt es nur im rechtwinkligen Dreieck')
        if von is not None and (von not in ('A', 'B', 'C') or von in recht):
            funde.append('von „%s“ – nötig ist A, B oder C, aber nicht die Ecke mit dem rechten Winkel' % von)
    if typ and 'alt' in f and re.search(r'hypotenuse|kathete', _lw_text(d, f['alt']) or '', re.I):
        funde.append('alt nennt Hypotenuse oder Kathete und verrät damit die Lösung')
    return funde


def lwelt_graph_funde(h, js):
    """LW (Engine v2.5): unbekannte Graph-Ids, unbekannter modus, fehlende Textbeschreibung alt."""
    d, maske = lwelt_daten(js)
    funde, ids, offen = [], set(), False

    def ohne_alt(felder):
        return 'alt' not in felder or _lw_text(d, felder['alt']) == ''

    for m in re.finditer(r'(?<![\w$.])graphen\s*[:=]\s*(\{|[A-Za-z_$][\w$]*)', maske):
        a = m.start(1)
        if maske[a] != '{':                       # graphen: GRAPHEN – Verweis auf var GRAPHEN = {…}
            v = re.search(r'\b%s\s*=\s*\{' % re.escape(m.group(1)), maske)
            if not v:
                offen = True
                continue
            a = v.end() - 1
        for gid, i in _lw_oben(d, maske, a, _lw_paar(maske, a)).items():
            if gid in ids:
                continue
            ids.add(gid)
            if maske[i] != '{':
                continue
            f = _lw_oben(d, maske, i, _lw_paar(maske, i))
            if ohne_alt(f):
                funde.append('Graph „%s“ ohne Textbeschreibung alt' % gid)
            modus = _lw_text(d, f['modus']) if 'modus' in f else None
            if modus is not None and modus not in LWELT_GRAPH_MODI:
                funde.append('Graph „%s“ mit unbekanntem modus „%s“ – erlaubt: %s' % (gid, modus, ', '.join(LWELT_GRAPH_MODI)))
    seite = re.sub(r'<!--.*?-->|<script\b.*?</script>', ' ', h, flags=re.S | re.I)
    for gid in sorted(set(re.findall(r'\bdata-graph\s*=\s*\\?[\'"]([^\'"\\]*)\\?[\'"]', seite + _lw_maske(d, False)))):
        if gid not in ids and not offen:
            funde.append('data-graph="%s" – diesen Graphen gibt es in graphen: {…} nicht' % gid)
    for m in re.finditer(r'(?<![\w$])typ\s*:\s*[\'"]', maske):
        typ = _lw_text(d, m.end() - 1)
        if typ not in ('punkte', 'skizze', 'parabel', 'saeulen', 'boxplot', 'lgs', 'quadratisch', 'seiten'):
            continue
        tiefe, a = 0, m.start()
        while a >= 0 and tiefe >= 0:              # Anfang der Aufgabe { … typ:'punkte' … }
            a -= 1
            tiefe += 1 if maske[a] in '}])' else -1 if maske[a] in '{[(' else 0
        f = _lw_oben(d, maske, a, _lw_paar(maske, a))
        name = _lw_text(d, f['id']) if 'id' in f else None
        wer = '„%s“ ' % name if name else ''
        if typ not in ('lgs', 'quadratisch') and ohne_alt(f):
            funde.append("Aufgabe %styp:'%s' ohne Textbeschreibung alt" % (wer, typ))
        if typ in ('saeulen', 'boxplot'):
            funde += ["Aufgabe %styp:'%s': %s" % (wer, typ, x) for x in _lw_daten_funde(d, maske, typ, f)]
        if typ == 'lgs':
            funde += ["Aufgabe %styp:'lgs': %s" % (wer, x) for x in _lw_lgs_funde(d, maske, f)]
        if typ == 'seiten':
            funde += ["Aufgabe %styp:'seiten': %s" % (wer, x) for x in _lw_dreieck_funde(d, f, typ)]
        if typ == 'quadratisch':
            funde += ["Aufgabe %styp:'quadratisch': %s" % (wer, x) for x in _lw_quad_funde(d, maske, f)]
    ohne = {}
    for m in re.finditer(r'\b(graphHTML|saeulenHTML|boxplotHTML|dreieckHTML)\s*\(\s*\{', maske):
        a, e = m.end() - 1, _lw_paar(maske, m.end() - 1)
        f = _lw_oben(d, maske, a, e)
        if ohne_alt(f):
            ohne[m.group(1)] = ohne.get(m.group(1), 0) + 1
        if m.group(1) == 'dreieckHTML':
            funde += ['LW.dreieckHTML: ' + x for x in _lw_dreieck_funde(d, f, None)]
        if m.group(1) == 'boxplotHTML':
            von, bis = _lw_zahl(d, f.get('von')), _lw_zahl(d, f.get('bis'))
            for w in re.finditer(r'(?<![\w$.])werte\s*:\s*(?=\[)', maske[a:e]):
                z = _lw_zahlen(d, maske, a + w.end())
                if z and (len(z) != 5 or z != sorted(z) or (von is not None and z[0] < von) or (bis is not None and z[-1] > bis)):
                    funde.append('LW.boxplotHTML: werte %s – nötig sind fünf geordnete Werte zwischen von und bis' % [('%g' % v) for v in z])
        elif m.group(1) == 'saeulenHTML':
            z, y = _lw_zahlen(d, maske, f.get('werte')), _lw_zahlen(d, maske, f.get('y'))
            if z and y and max(z) > y[-1]:
                funde.append('LW.saeulenHTML: ein Wert liegt über der Achse y')
    for name, n in sorted(ohne.items()):
        funde.append('LW.%s ohne Textbeschreibung alt (%d ×)' % (name, n))
    return funde


def lwelt_aufgaben(js):
    """(Zahl der Aufgaben in aufgaben: […], Zahl davon ohne tags) aus den Daten einer Lernwelt-Seite."""
    d, maske = lwelt_daten(js)
    alle = ohne = 0
    for m in re.finditer(r'(?<![\w$.])aufgaben\s*:\s*\[', maske):
        e = _lw_paar(maske, m.end() - 1)
        i = maske.find('{', m.end(), e)
        while 0 <= i < e:
            j = _lw_paar(maske, i)
            alle += 1
            ohne += 'tags' not in _lw_oben(d, maske, i, j)
            i = maske.find('{', j, e)
    return alle, ohne


def _lw_block(t, i):
    """Text der Klammer ({…} oder […]) ab Position i, Zeichenketten beachtet."""
    auf = t[i]; zu = '}' if auf == '{' else ']'
    tiefe, q, j = 0, None, i
    while j < len(t):
        c = t[j]
        if q:
            if c == '\\':
                j += 1
            elif c == q:
                q = None
        elif c in '\'"':
            q = c
        elif c in '{[':
            tiefe += 1
        elif c in '}]':
            tiefe -= 1
            if tiefe == 0:
                return t[i:j + 1]
        j += 1
    return t[i:]


def _lw_felder(blk):
    """Oberste Felder eines JS-Objekts {…}: {name: wert-text}."""
    felder, tiefe, q, j = {}, 0, None, 0
    while j < len(blk):
        c = blk[j]
        if q:
            if c == '\\':
                j += 1
            elif c == q:
                q = None
            j += 1
            continue
        if c in '\'"':
            q = c
        elif c in '{[':
            tiefe += 1
        elif c in '}]':
            tiefe -= 1
        elif tiefe == 1:
            m = re.match(r"['\"]?([A-Za-z_]\w*)['\"]?\s*:\s*", blk[j:])
            if m and re.search(r'[{,]\s*$', blk[:j]):
                k = j + m.end()
                if k < len(blk) and blk[k] in '{[':
                    wert = _lw_block(blk, k)
                else:
                    wm = re.match(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"|[^,}\]]*", blk[k:])
                    wert = wm.group(0)
                felder[m.group(1)] = wert.strip()
                j = k + len(wert)
                continue
        j += 1
    return felder


def lwelt_szenario_funde(welt):
    """LWSZENARIO (Engine v2.3.1, TEIL 2.14): WELT.szenario als Text oder { vorlage, woerter, icons, orte, farbe }."""
    funde = []
    a = welt.find('{')
    oben = _lw_felder(_lw_block(welt, a)) if a >= 0 else {}
    if 'farbe' in oben:
        funde.append("WELT.farbe gibt es seit Engine v2.3.1 nicht mehr – die Farbe steht in WELT.szenario: "
                     "{ vorlage:'…', farbe:'…' } (TEIL 2.14)")
    werte = [oben.get('szenario')]
    en = oben.get('en', '')
    if en.startswith('{'):
        werte.append(_lw_felder(en).get('szenario'))
    for wert in werte:
        if not wert:
            continue
        if re.search(r'#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(', wert):
            funde.append('WELT.szenario enthält einen eigenen Farbwert – nur die festen Akzentfarben %s (TEIL 2.2)'
                         % ', '.join(LWELT_FARBEN))
        if wert[0] in '\'"':
            if wert.strip('\'"') not in LWELT_SZENARIEN:
                funde.append("WELT.szenario '%s' gibt es nicht – erlaubt: %s (ohne Angabe: expedition)"
                             % (wert.strip('\'"'), ', '.join(LWELT_SZENARIEN)))
            continue
        if not wert.startswith('{'):
            funde.append("WELT.szenario muss Text sein ('burg') oder ein Objekt { vorlage:'burg', … }")
            continue
        f = _lw_felder(wert)
        for k in f:
            if k not in LWELT_SZ_FELDER:
                funde.append('WELT.szenario.%s gibt es nicht – erlaubt: %s' % (k, ', '.join(LWELT_SZ_FELDER)))
        if 'vorlage' in f and f['vorlage'].strip('\'"') not in LWELT_SZENARIEN:
            funde.append("WELT.szenario.vorlage '%s' gibt es nicht – erlaubt: %s"
                         % (f['vorlage'].strip('\'"'), ', '.join(LWELT_SZENARIEN)))
        if 'farbe' in f and f['farbe'].strip('\'"') not in LWELT_FARBEN:
            funde.append("WELT.szenario.farbe '%s' ist keine der festen Akzentfarben %s (TEIL 2.2)"
                         % (f['farbe'].strip('\'"'), ', '.join(LWELT_FARBEN)))
        for feld, erlaubt in (('woerter', LWELT_WOERTER), ('icons', LWELT_ICONS), ('orte', LWELT_ORTE)):
            if feld not in f:
                continue
            if not f[feld].startswith('{'):
                funde.append('WELT.szenario.%s muss ein Objekt {…} sein' % feld)
                continue
            sub = _lw_felder(f[feld])
            for k in sub:
                if k not in erlaubt:
                    funde.append('WELT.szenario.%s.%s gibt es nicht – erlaubt: %s' % (feld, k, ', '.join(erlaubt)))
                elif feld == 'orte':
                    for o in (_lw_felder(sub[k]) if sub[k].startswith('{') else {'?': ''}):
                        if o not in LWELT_ORT_FELDER:
                            funde.append('WELT.szenario.orte.%s.%s gibt es nicht – erlaubt: %s'
                                         % (k, o, ', '.join(LWELT_ORT_FELDER)))
    return funde
LWELT_CSS_BLOCK = re.compile(r'BAUSTEIN-CSS: Lernwelt.*?ENDE BAUSTEIN-CSS: Lernwelt', re.S)
LWELT_MARKE = 'BAUSTEIN: Lernwelt-Engine'
LWELT_CSS_MARKE = 'BAUSTEIN-CSS: Lernwelt'
LWELT_WELT = re.compile(r'var WELT\s*=\s*\{.*?\n\};', re.S)
LWELT_ENGINE_BLOCK = re.compile(r'BAUSTEIN: Lernwelt-Engine.*?ENDE BAUSTEIN Lernwelt-Engine', re.S)   # v2.1: Engine selbst nennt FT.feld und typ:'bruch'
LWELT_MAX_BITS = 45          # Code wächst mit (v1.3): 10 Zeichen zur Basis 23 → 23^10 > 2^45
LWELT_FELDER = ('basislager', 'schluessel', 'kurz', 'salz')
_LWELT_KENN = {}


def lwelt_kennung(pfad):
    """Kennung einer Lernwelt-Seite: {basislager, schluessel, kurz, salz} aus var WELT (oder None)."""
    pfad = os.path.abspath(pfad)
    if pfad not in _LWELT_KENN:
        k = None
        try:
            m = LWELT_WELT.search(io.open(pfad, encoding='utf-8', errors='replace').read())
        except (IOError, OSError):
            m = None
        if m:
            k = {}
            for f in LWELT_FELDER:
                fm = re.search(r"\b%s\s*:\s*(?:'([^']*)'|(\d+))" % f, m.group(0))
                k[f] = (fm.group(1) if fm.group(1) is not None else fm.group(2)) if fm else ''
        _LWELT_KENN[pfad] = k
    return _LWELT_KENN[pfad]


def lwelt_eindeutig(pfad, kenn):
    """LWEINDEUTIG (seit 16.12.2026, TEIL 2.14): je Ordner eine Lernwelt; Basislager-Name, schluessel, kurz und
    salz auf der ganzen Website eindeutig (Speicher gilt für die ganze Website, Bilder heißen ohne Präfix)."""
    funde = []
    ordner = os.path.dirname(os.path.abspath(pfad))
    andere = set()
    for f in glob.glob(os.path.join(ordner, '*.html')):
        k = lwelt_kennung(f)
        if k and k['basislager'] and k['basislager'] != kenn['basislager']:
            andere.add(k['basislager'])
    for bl in sorted(andere):
        funde.append('Im Ordner liegt noch eine zweite Lernwelt (Basislager %s) – jede Lernwelt braucht einen eigenen '
                     'Ordner, sonst überschreiben sich die Bilder (<thema>/lernwelt_<name>/, TEIL 2.14)' % bl)
    teile = os.path.abspath(pfad).split(os.sep)
    if 'seiten' not in teile:
        return funde
    i = len(teile) - 1 - teile[::-1].index('seiten')
    wurzel = os.sep.join(teile[:i + 1])
    for d, ds, fs in os.walk(wurzel):
        for f in fs:
            q = os.path.join(d, f)
            if not f.endswith('_lw.html') or os.path.dirname(q) == ordner:
                continue
            k = lwelt_kennung(q)
            if not k or k['basislager'] != f:          # nur Basislager anderer Lernwelten vergleichen
                continue
            for feld in LWELT_FELDER:
                if kenn[feld] and kenn[feld] == k[feld]:
                    funde.append('WELT.%s = %s gibt es schon in der Lernwelt %s – auf der ganzen Website eindeutig '
                                 'wählen (gemeinsamer Speicher bzw. Fortschritts-Code, TEIL 2.14)'
                                 % (feld, kenn[feld], os.path.relpath(q, wurzel)))
    return funde

# Langtext (baustein_langtext.html, TEIL 4.8) – steckt in Lernseiten-, Übungs- und Schreibwerkstatt-Baukasten
LT_VERSION = 'v3'
LT_MARKE = 'BAUSTEIN: Langtext-Engine'
# Zeichenfeld (_wartung/geodreieck/baustein_zeichenfeld.html, ANHANG A.2) – steckt auch im Story-Baustein
ZF_VERSION = 'v3.0'
ZF_MARKE = 'BAUSTEIN: Zeichenfeld-Engine'
# Rätselgeräte (baustein_raetselgeraete.html) – seit Story-Engine v31 eigener Baustein, steckt im Story-Baustein
RG_VERSION = 'v2'   # v2 (18.12.2026): stil 'schlicht' für Lernseiten und Übungen
RG_MARKE = 'BAUSTEIN: Rätselgeräte-Engine'
RG_BLOCK = re.compile(r'BAUSTEIN: Rätselgeräte-Engine.*?ENDE BAUSTEIN Rätselgeräte-Engine', re.S)

# Formeltool (baustein_formeltool.html, TEIL 4.7)
FT_VERSION = 'v2.8'   # v2.8 (29.12.2026): Bruch, gemischte Zahl, Hochzahl und Index unter der Wurzel, Tasten pm (±) und quadrat; v2.7 (26.12.2026): Wurzelzeichen aus einem Stück, ohne Lücke zum Strich; v2.6 (22.12.2026): Kästchen so breit wie ihr Text, Hochzahl direkt an der Basis; v2.5 (16.12.2026): Feld 'gem' – leerer Bruchteil = ganze Zahl
FT_MARKE = 'BAUSTEIN: Formeltool-Engine'

# EXAM-Seiten (_wartung/exam/baustein_exam.html, anweisung_exam.md)
EXAM_TYP = 'Exam'
EXAM_VERSION = 'v1'
EXAM_MARKE = 'BAUSTEIN: EXAM-Seite'
EXAM_INHALT = re.compile(r'var EXAM = \{.*?\n\};', re.S)

# Gruppenarbeit & Gruppen-Check (baustein_gruppencheck.html, TEIL 2.10)
GC_VERSION = 'v4'
GC_MARKE = 'BAUSTEIN: Gruppen-Check-Engine'

# Challenge (baustein_challenge.html, TEIL 2.18): steckt in Lernseiten- und Übungs-Baukasten und in der Lernwelt-Engine
CH_VERSION = 'v2'   # v2 (27.12.2026): sichtbare Sperre nach falscher Antwort, hinweis je Aufgabe
CH_VORLAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baustein_challenge.html')

# Lernseiten-Baukasten (baustein_lernseite.html, TEIL 2.15): jede _ls aus der Vorlage, nur ANPASSEN geschrieben.
# LS_VERSION = Lernseiten-Engine, SKERN_VERSION = Seiten-Kern (auch im Übungs-Baukasten).
LS_VERSION = 'v7'   # v7 (31.12.2026): SEITE.thema (Themenbalken), Block wichtig, Klasse begriff; v6 (29.12.2026): SEITE.lehrkraft entfällt (Planungs-Docx); v5 (25.12.2026): lehrkraft.kuerzen; v4 (25.12.2026): Selbsteinschätzung in der Sicherung, SEITE.lehrkraft, feste Sozialform; v3 (25.12.2026): SEITE.challenge oben auf der ersten Karte
LS_MARKE = 'BAUSTEIN: Lernseiten-Engine'
SKERN_VERSION = 'v24'   # v24 (30.12.2026): Sperre nach dem Lösungsweg, neueAufgabe, Pflicht-Umweg, ✔ nur bei richtig; v23 (27.12.2026): nach auf form langtext öffnet nach „Ich bin fertig“; v22 (27.12.2026): Zuordnung erst ab dem zweiten Versuch, Rückmeldung zu jeder falschen Lücke, Zahl mit Einheit, nach an merk; v21 (27.12.2026): Sprungziele seite.html#karte; v20 (25.12.2026): Rückmeldung je falschem Teil, Punkte-Diagnose, Block vermutung; v19 (25.12.2026): gleichwertige Einheiten, Rundungshinweis, tol je Fehler-Eintrag; v18 (24.12.2026): Zu-3-Satz passt aufs Handy; v17 (22.12.2026): Leeren gibt reihenfolge wieder frei; v16 (21.12.2026): kategorien – Tippen auf abgelegtes Kärtchen legt das gewählte dazu; v15 (19.12.2026): Kartenwechsel springt an den Kartenanfang; v14 (18.12.2026): Form geraet (Rätselgeräte); v13: Textalternativen; v12: fehler:[…], Modelle
SKERN_MARKE = 'BAUSTEIN: Seiten-Kern'
LS_VORLAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baustein_lernseite.html')
# Die vier ANPASSEN-Stellen: (Name, Anfangsmarke, Endmarke); alles außerhalb ist Vorlage und bleibt unverändert.
LS_TEILE = [
    ('Kopfdaten', '<!-- ===== ANPASSEN: Kopfdaten ===== -->', '<!-- ===== ENDE ANPASSEN: Kopfdaten ===== -->'),
    ('seiteneigenes CSS', '/* ===== ANPASSEN: seiteneigenes CSS ===== */', '/* ===== ENDE ANPASSEN: seiteneigenes CSS ===== */'),
    ('Abbildungen', '<!-- ===== ANPASSEN: Abbildungen (größere SVGs als <template id="bild-…">) ===== -->',
     '<!-- ===== ENDE ANPASSEN: Abbildungen ===== -->'),
    ('Daten', '\n   ANPASSEN: Daten der Lernseite', '/* ============ ENDE ANPASSEN: Daten der Lernseite ============ */'),
]
# Übungs-Baukasten (baustein_uebung.html, TEIL 2.16): jede _ue aus der Vorlage, nur ANPASSEN geschrieben.
# Seiten-Kern und die übrigen gemeinsamen Bausteine sind Zeichen für Zeichen die aus baustein_lernseite.html
# (KERNGLEICH) – nachziehen mit ue_ueberfuehren.py --kern.
UE_VERSION = 'v4'   # v4 (30.12.2026): Sperre nach dem Lösungsweg auch bei gen und in der Auswertung; v3 (27.12.2026): Sprungziele mit Stufe; v2 (25.12.2026): UEBUNG.challenge oben im Überblick, Challenge-Baustein
UE_MARKE = 'BAUSTEIN: Übungs-Engine'
UE_VORLAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baustein_uebung.html')
UE_TEILE = [
    ('Kopfdaten', '<!-- ===== ANPASSEN: Kopfdaten ===== -->', '<!-- ===== ENDE ANPASSEN: Kopfdaten ===== -->'),
    ('seiteneigenes CSS', '/* ===== ANPASSEN: seiteneigenes CSS ===== */', '/* ===== ENDE ANPASSEN: seiteneigenes CSS ===== */'),
    ('Abbildungen', '<!-- ===== ANPASSEN: Abbildungen (größere SVGs als <template id="bild-…">) ===== -->',
     '<!-- ===== ENDE ANPASSEN: Abbildungen ===== -->'),
    ('Daten', '\n   ANPASSEN: Daten der Übung', '/* ============ ENDE ANPASSEN: Daten der Übung ============ */'),
]
UE_BLOECKE = ('text', 'html', 'stand', 'info', 'kontext', 'merk', 'beispiel', 'bild', 'link', 'aufdecken', 'karteikarten',
              'aufgabe', 'challenge', 'hunderterfeld', 'bruchstreifen')
# Gemeinsame Bausteine von Lernseiten- und Übungs-Baukasten: (Name, Anfang, Ende) – Ende gehört dazu.
KERN_GLEICH = [
    ('Dauer-Speicher', '     BAUSTEIN: Dauer-Speicher  (', '<!-- ============ ENDE BAUSTEIN Dauer-Speicher ============ -->'),
    ('Sprache', '     BAUSTEIN: Sprache  (', '<!-- ============ ENDE BAUSTEIN Sprache ============ -->'),
    ('CSS Seiten-Kern', '/* ===== BAUSTEIN-CSS: Seiten-Kern (', '/* ===== ENDE BAUSTEIN-CSS Seiten-Kern ===== */'),
    ('CSS Challenge', '/* ===== BAUSTEIN-CSS: Challenge (', '/* ===== ENDE BAUSTEIN-CSS Challenge ===== */'),
    ('CSS Dino', '/* ===== BAUSTEIN-CSS: Dino (', '/* ===== ENDE BAUSTEIN-CSS Dino ===== */'),
    ('Formeltool', '     BAUSTEIN: Formeltool  (', '<!-- ============ ENDE BAUSTEIN Formeltool ============ -->'),
    ('Zeichenfeld', '     BAUSTEIN: Zeichenfeld  (', '<!-- ============ ENDE BAUSTEIN Zeichenfeld ============ -->'),
    ('Langtext', '     BAUSTEIN: Langtext  (', '<!-- ============ ENDE BAUSTEIN Langtext ============ -->'),
    ('Schreibhilfen', '   BAUSTEIN: Lernseiten-Schreibhilfen (', '/* ============ ENDE BAUSTEIN Schreibhilfen ============ */'),
    ('Seiten-Kern', '   BAUSTEIN: Seiten-Kern (', '/* ============ ENDE BAUSTEIN Seiten-Kern ============ */'),
    ('Challenge', '   BAUSTEIN: Challenge-Engine (', '/* ============ ENDE BAUSTEIN Challenge-Engine ============ */'),
    ('MathJax-Lader', '   BAUSTEIN: MathJax-Lader  (', '/* ============ ENDE BAUSTEIN MathJax-Lader ============ */'),
    ('MathJax-Notfall', '   BAUSTEIN: MathJax-Notfall-Anzeige', "window.addEventListener('load', function(){ setTimeout(mathNotfall, 3500); });"),
    ('Navigationsleiste', '     BAUSTEIN: Navigationsleiste  (', '<!-- ============ ENDE BAUSTEIN Navigationsleiste ============ -->'),
    ('Dino', '<div class="trex" id="trex">', '</html>'),
]
# Schreibwerkstatt-Baukasten (baustein_schreibwerkstatt.html, TEIL 2.17): jede _sw aus der Vorlage, nur ANPASSEN
# geschrieben; gemeinsame Bausteine wie im Lernseiten-Baukasten (KERNGLEICH) – nachziehen mit sw_ueberfuehren.py --kern.
SW_VERSION = 'v1'
SW_MARKE = 'BAUSTEIN: Schreibwerkstatt-Engine'
SW_TYP = 'Schreibwerkstatt'
SW_VORLAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baustein_schreibwerkstatt.html')
SW_TEILE = [
    ('Kopfdaten', '<!-- ===== ANPASSEN: Kopfdaten ===== -->', '<!-- ===== ENDE ANPASSEN: Kopfdaten ===== -->'),
    ('seiteneigenes CSS', '/* ===== ANPASSEN: seiteneigenes CSS ===== */', '/* ===== ENDE ANPASSEN: seiteneigenes CSS ===== */'),
    ('Abbildungen', '<!-- ===== ANPASSEN: Abbildungen (größere SVGs als <template id="bild-…">) ===== -->',
     '<!-- ===== ENDE ANPASSEN: Abbildungen ===== -->'),
    ('Daten', '\n   ANPASSEN: Daten der Schreibwerkstatt', '/* ============ ENDE ANPASSEN: Daten der Schreibwerkstatt ============ */'),
]
SW_BLOECKE = ('text', 'html', 'stand', 'info', 'kontext', 'merk', 'beispiel', 'bild', 'link', 'aufdecken', 'karteikarten',
              'aufgabe', 'hunderterfeld', 'bruchstreifen')
LS_FORMEN = ('zahl', 'term', 'text', 'luecken', 'tabelle', 'mc', 'wahl', 'mehrfach', 'wf', 'paare', 'kategorien',
             'zuordnen', 'reihenfolge', 'hotspot', 'punkte', 'regler', 'memory', 'selbst', 'notiz', 'konstruktion',
             'rechenbaum', 'raster', 'dreisatz', 'nullstellen', 'netz', 'zahlengerade', 'langtext',
             'primfaktoren', 'faktorbaum', 'teilerbau', 'menge', 'geraet')
# Form 'geraet' (Seiten-Kern v14, TEIL 4.9): freigegebene Rätselgeräte – gleich wie GERAETE_FREI im Seiten-Kern
LS_GERAETE = ('felder', 'zeit', 'thermo', 'kompass', 'abakus', 'wuerfel', 'karten')
LS_GERAETE_MAX = 2
LS_BLOECKE = ('text', 'html', 'stand', 'info', 'kontext', 'merk', 'beispiel', 'heft', 'material', 'bild', 'link',
              'umweg', 'profi', 'abkuerzung', 'aufdecken', 'karteikarten', 'aufgabe', 'auftrag', 'phase', 'uhr',
              'wermitwem', 'ziele', 'demo', 'hunderterfeld', 'bruchstreifen', 'vermutung', 'wichtig')

# Kernkompetenzen (kernkompetenzen.md, TEIL 2.9): Anzahl Kürzel je Jahrgang.
# Ändert sich kernkompetenzen.md, wird diese Tabelle mitgezogen. Klasse 9: Liste seit 27.12.2026.
KERN_ANZAHL = {5: 8, 6: 6, 7: 12, 8: 20, 9: 13, 10: 12}
# Deutsch (seit 08.12.2026): Kürzel D<Jahrgang>-<Nummer>, bisher nur Ende Klasse 4 (Grundschule NRW).
KERN_ANZAHL_DEUTSCH = {4: 8}
KERN_TYPEN = ('Übung', 'Test', 'Rückblick', 'KA-Vorbereitung', 'Rückblick KA', 'Schritt für Schritt', 'Story')
KERN_KUERZEL = re.compile(r'^([KD])(\d{1,2})-(\d{1,2})$')

# Bildungsstandards (bildungsstandards.md, TEIL 0 Nr. 50, TEIL 1.3, seit 18.12.2026): Kürzel im Meta-Tag standards.
# Ändert sich bildungsstandards.md, werden diese Tabellen mitgezogen.
STANDARDS_LEIT_SEK1 = ('L-ZO', 'L-GM', 'L-SF', 'L-RF', 'L-DZ')          # KMK ESA/MSA 2022
STANDARDS_LEIT_OBER = ('L-AZ', 'L-ME', 'L-RF', 'L-FZ', 'L-DZ')          # KMK AHR 2012
STANDARDS_PROZESS = ('Arg', 'Kom', 'Pro', 'Mod', 'Dar', 'Ope', 'Med')    # KMK + NRW (prozessbezogen)
STANDARDS_FELD_SEK1 = ('Ari', 'Fkt', 'Geo', 'Sto')                      # NRW KLP Sek I (G9)
STANDARDS_FELD_OBER = ('Ana', 'AGLA', 'Sto')                            # NRW KLP Sek II
STANDARDS_BIO = re.compile(r'^(?:(UF|E|K|B)\d?|(S|E|K|B)\d{0,2}|IF\d{1,2})$')   # Sek I (UF1 …) und KLP SII 2022/2026 (S1–S8, E1–E17, K1–K14, B1–B12)
STANDARDS_FAECHER = ('mathe', 'bio')

# Lebensweltbezug (TEIL 0 Nr. 51, TEIL 2.12 Nr. 4, seit 18.12.2026): fragen, vorschlagen, mindestens ein Kontext je
# Seite – Meta-Tag alltag (content="keine" = bewusst abgewählt). Ideen aus alltagskontexte.md (gleicher Ordner).
ALLTAG_TYPEN = ('Lernseite', 'Übung', 'Test', 'Schritt für Schritt', 'Rückblick', 'KA-Vorbereitung', 'Schreibwerkstatt')
ALLTAG_DATEI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alltagskontexte.md')
_ALLTAG_IDEEN = None
# Liste je Unterrichtsvorhaben (Mathe/Bio, seit 24.12.2026): Lebensweltkontexte und BNE-Ideen; fehlt sie, entfällt der Teil
KONTEXT_DATEI = os.path.join(os.path.dirname(ALLTAG_DATEI), 'kontexte_bne_mathe_bio_5-q2.md')
# Allerweltswörter in der Spalte Thema, die allein keinen Treffer begründen
KONTEXT_FUELL = ('funkti', 'aufbau', 'zahlen', 'größen', 'schrei', 'allgem', 'bezieh', 'zwisch', 'fortse', 'weiter')
_KONTEXT_ZEILEN = None

# Neulade-Schutz Stufe 1 (baustein_neuladeschutz.html, TEIL 6.1) – nur für Bestandsseiten
NS2_VERSION = 'v2'
NS2_MARKE = 'BAUSTEIN: Neulade-Schutz Stufe 2'
NS2_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Neulade-Schutz Stufe 2.*?ENDE BAUSTEIN Neulade-Schutz Stufe 2 =+ -->', re.S)
NS1_VERSION = 'v1'
NS1_MARKE = 'BAUSTEIN: Neulade-Schutz Stufe 1'
NS1_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Neulade-Schutz Stufe 1.*?ENDE BAUSTEIN Neulade-Schutz Stufe 1 =+ -->',
                       re.S)

# Dauer-Speicher (baustein_dauerspeicher.html, TEIL 6.2): sessionStorage 7 Tage im localStorage sichern
DS_VERSION = 'v1'
DS_MARKE = 'BAUSTEIN: Dauer-Speicher'
DS_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Dauer-Speicher.*?ENDE BAUSTEIN Dauer-Speicher =+ -->', re.S)

# Sprach-Baustein (baustein_sprache.html, TEIL 3.9): Seite zweisprachig Deutsch/Englisch
SP_VERSION = 'v1'
SP_MARKE = 'BAUSTEIN: Sprache'
SP_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Sprache\b.*?ENDE BAUSTEIN Sprache =+ -->', re.S)

# Navigationsleiste (baustein_navigation.html, TEIL 3.6)
NAV_VERSION = 'v8.4'
# Einstellungen der Lehrkraft (Kollegen-Fassung: Werte aus der Ersteinrichtung, per Umgebungsvariable)
#   LW_START       Adresse der Startseite; leer = Seiten ohne Navigationsleiste
#   LW_FIGUR       'an' (Figur/Dino in der Ecke) oder 'aus'
#   LW_FIGUR_TEXT  Text der Sprechblase ("Made by …")
NAV_START = os.environ.get('LW_START', '')
FIGUR_AN = os.environ.get('LW_FIGUR', 'an') != 'aus'
FIGUR_TEXT = os.environ.get('LW_FIGUR_TEXT', 'Erstellt mit der Lernwerkstatt')
PLATZHALTER = ('FIGUR_HTML', 'FIGUR_TEXT', 'STARTSEITE_URL', 'IMPRESSUM_URL', 'FEEDBACK_NAME',
               'FEEDBACK_DOMAIN')
NAV_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Navigationsleiste.*?ENDE BAUSTEIN Navigationsleiste =+ -->',
                       re.S)
# Weitere Einstellungen (seit 17.12.2026, lw_einstellungen.py setzt sie in die Seite ein):
#   LW_IMPRESSUM    Adresse des Impressums; leer = kein Impressum-Link
#   LW_FEEDBACK     Feedback-Adresse name@domain; leer = kein Feedback-Knopf
#   LW_FIGUR_HTML   eigene Figur (HTML); leer = Abzeichen 🧩
#   LW_ZWEISPRACHIG 'an' (Seite folgt der Gerätesprache, TEIL 3.9) oder 'aus' (immer Deutsch, kein Umschalter)
LW_IMPRESSUM = os.environ.get('LW_IMPRESSUM', '').strip()
LW_FEEDBACK = os.environ.get('LW_FEEDBACK', '').strip()
LW_FIGUR_HTML = os.environ.get('LW_FIGUR_HTML', '').strip()
ZWEISPRACHIG = os.environ.get('LW_ZWEISPRACHIG', 'aus') != 'aus'
#   LW_FIGUR_POS    'rechts' (Standard) oder 'links' – Figur unten links
#   LW_FASSUNG      'werkstatt' oder 'kollegen' (Kollegen-Fassung: eigene Kernkompetenz-Liste statt KERN_ANZAHL,
#                   keine Ablageregeln der Website wie spiele/); die Freigabe stellt den Standard auf 'kollegen'
FIGUR_LINKS = os.environ.get('LW_FIGUR_POS', 'rechts') == 'links'
KOLLEGEN = os.environ.get('LW_FASSUNG', 'kollegen') == 'kollegen'
FIGUR_LINKS_CSS = ('<style>.trex,.dino-fahnen{right:auto!important;left:.7rem!important;bottom:calc(.7rem + 52px)!important}'
                   '.trex .bubble,.trex-text,.dino-ecke>:not(.dino-huelle):not(.dino-ikon){right:auto!important;'
                   'left:calc(100% + 6px)!important}</style>')
FIGUR_STANDARD = ('<span class="dino-ikon figur-emoji" role="img" aria-label="Lernwerkstatt" style="display:flex!important;'
                  'align-items:center;justify-content:center;font-size:44px;line-height:1">🧩</span>')
FIGUR_AUS = '<style>.trex,.trex-text,.dino-fahnen{display:none!important}</style>'


def _nav_einstellungen(n):
    """Navigationsleiste mit den Einstellungen der Lehrkraft (nur wo die Platzhalter stehen)."""
    if 'STARTSEITE_URL' in n:
        if NAV_START:
            n = n.replace('STARTSEITE_URL', NAV_START)
        else:   # ohne Startseite: kein 🏠 und keine Start-Links; QR und ↺ rücken nach links
            n = re.sub(r'<a class="dino-home" href="STARTSEITE_URL"[^>]*>.*?</a>\n?', '', n, flags=re.S)
            n = re.sub(r'\s*<a (?:class="dino-nav-start"|id="dino-nav-klasse") href="STARTSEITE_URL"[^>]*>.*?</a>', '',
                       n, flags=re.S)
            n = n.replace("var START = 'STARTSEITE_URL';", "var START = '';")
            for alt, neu in (('.dino-qr{position:fixed;left:calc(.7rem + 52px);', '.dino-qr{position:fixed;left:.7rem;'),
                             ('.dino-neu{position:fixed;left:calc(.7rem + 104px);', '.dino-neu{position:fixed;left:calc(.7rem + 52px);'),
                             ('.dino-sprache{position:fixed;left:calc(.7rem + 156px);',
                              '.dino-sprache{position:fixed;left:calc(.7rem + 104px);'),
                             ("'calc(.7rem + 104px)'", "'calc(.7rem + 52px)'")):
                n = n.replace(alt, neu)
    if 'IMPRESSUM_URL' in n:
        if LW_IMPRESSUM:
            n = n.replace('IMPRESSUM_URL', html.escape(LW_IMPRESSUM, quote=True))
        else:
            n = re.sub(r'\s*<a class="dino-nav-impressum" href="IMPRESSUM_URL"[^>]*>.*?</a>', '', n, flags=re.S)
    if 'FEEDBACK_NAME' in n:
        name, _, domain = LW_FEEDBACK.partition('@')
        if name and domain and re.match(r'^[\w.+-]+$', name) and re.match(r'^[\w.-]+\.[a-z]{2,}$', domain, re.I):
            n = n.replace("'FEEDBACK_NAME'", "'%s'" % name).replace("'FEEDBACK_DOMAIN'", "'%s'" % domain)
        else:   # ohne Adresse: kein Feedback-Knopf (das Fenster bleibt unsichtbar, das Skript bricht ab)
            n = re.sub(r'\s*<button type="button" id="dino-nav-fb"[^>]*>.*?</button>', '', n, flags=re.S)
            n = n.replace("'FEEDBACK_NAME'", "''").replace("'FEEDBACK_DOMAIN'", "''")
    n = re.sub(r'<nav class="dino-nav"[^>]*>\s*<div class="dino-nav-innen">\s*</div>\s*</nav>\n?', '', n)
    return n


def einstellungen_anwenden(h):
    """Kollegen-Fassung: setzt die Einstellungen der Lehrkraft (Umgebungsvariablen LW_…) in eine Seite ein –
    Navigationsleiste, Figur, Sprache. Wirkt nur auf die Platzhalter der Kollegen-Bausteine und, bei
    LW_ZWEISPRACHIG=aus, auf Sprach-Baustein und Story-Engine. In der Werkstatt ändert sich nichts.
    Dieselbe Funktion läuft beim Vergleich mit der Vorlage (LSENGINE/UEENGINE/SWENGINE), damit eingesetzte
    Einstellungen nicht als Änderung an der Engine gelten."""
    if h is None:
        return h
    h = NAV_BLOCK.sub(lambda m: _nav_einstellungen(m.group(0)), h)
    if 'FIGUR_HTML' in h:
        h = re.sub(r'\bFIGUR_HTML\b', lambda m: ((LW_FIGUR_HTML or FIGUR_STANDARD) + (FIGUR_LINKS_CSS if FIGUR_LINKS else ''))
                   if FIGUR_AN else FIGUR_AUS, h)
    if 'FIGUR_TEXT' in h:
        h = re.sub(r'\bFIGUR_TEXT\b', lambda m: html.escape(FIGUR_TEXT, quote=True) if FIGUR_AN else '', h)
    if not ZWEISPRACHIG:
        def nur_de(m):
            s = m.group(0)
            if "sp = 'de';   /* nur Deutsch" not in s:
                s = s.replace('  try { document.documentElement.lang = sp; } catch (e) {}',
                              "  sp = 'de';   /* nur Deutsch (Einstellung LW_ZWEISPRACHIG=aus) */\n"
                              '  try { document.documentElement.lang = sp; } catch (e) {}', 1)
            return s.replace('mische: mische, setze: setze };', 'mische: mische, setze: null };')
        h = SP_BLOCK.sub(nur_de, h)
        h = h.replace('var NUR_DEUTSCH = STORY.umschalter === false ||', 'var NUR_DEUTSCH = true ||')
    return h


def _hex_norm(x):
    x = x.lower()
    if len(x) == 4:
        x = '#' + x[1] * 2 + x[2] * 2 + x[3] * 2
    return x


def _hue(x):
    x = _hex_norm(x)
    r, g, b = (int(x[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360, s, l


def _ohne_code(h):
    """<code>-Inhalte entfernen – dort sind Schrägstriche echte GeoGebra-Eingaben."""
    return re.sub(r'<code>.*?</code>', '<code/>', h, flags=re.S)


def _style_bloecke(h):
    return "\n".join(re.findall(r'<style>(.*?)</style>', h, re.S))


def _skript_bloecke(h):
    return "\n".join(re.findall(r'<script>(.*?)</script>', h, re.S))


def _koerper_text(h):
    """Sichtbarer Text: ohne style, script und code."""
    t = re.sub(r'<style>.*?</style>', ' ', h, flags=re.S)
    t = re.sub(r'<script.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<code>.*?</code>', ' ', t, flags=re.S)
    return t


# Anrede (TEIL 3.7): Du-Formen, die auf Oberstufenseiten nicht vorkommen dürfen
DU_WORT = re.compile(r'\b(?:du|dich|dir|dein(?:e[mnrs]?)?|Du|Dich|Dir|Dein(?:e[mnrs]?)?)\b')
# Du-Imperative am Satzanfang („Bestimme …"), ohne folgendes „Sie"
DU_IMPERATIV = re.compile(
    r'(?:^|[.!?:;>"„(–]\s*|\n\s*)'
    r'(Bestimme|Berechne|Prüfe|Wähle|Gib|Nenne|Zeichne|Löse|Erkläre|Begründe|Ordne|Vergleiche|'
    r'Setze|Schreibe|Trage|Tippe|Ziehe|Überlege|Nutze|Probiere|Lies|Markiere|Ergänze|Beschreibe|'
    r'Untersuche|Skizziere|Gehe|Achte|Versuche|Schau|Hol|Wende|Erkunde|Fülle|Klicke|Öffne|'
    r'Multipliziere|Addiere|Subtrahiere|Dividiere|Rechne|Entscheide|Notiere|Formuliere|Zeige|'
    r'Beweise|Bilde|Leite|Vereinfache|Forme|Kürze|Beobachte|Verändere|Verschiebe|Stelle(?=\s+(?:die|den|das|dem|eine|einen|ein|sie|ihn|es|dir|dich|fest|zuerst|dann|dein\w*))|Teste|'
    r'Denk|Denke|Merke|Sieh|Gib)\b(?!\s+(?:Sie|ich|wir)\b)(?!\()', re.M)   # Wort direkt vor ( ist ein GeoGebra-Befehl
_JS_STR = r"'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\""
# Umschaltstellen „SIE ? 'Sie …' : 'du …'" (GeoGebra-helfer.js) sind kein Verstoß
_SIE_WEICHE = re.compile(r'\bSIE\s*\?\s*(?:%s)\s*:\s*(?:%s)' % (_JS_STR, _JS_STR))


def _du_formen(eigen, js, mit_skript):
    """Du-Formen im sichtbaren Text, in Attributen und (optional) in Skript-Zeichenketten."""
    t = re.sub(r'<!--.*?-->', ' ', eigen, flags=re.S)
    attr = ' '.join(re.findall(r'\b(?:placeholder|aria-label|title|alt|data-(?!anrede|version)[\w-]+)="([^"]*\s[^"]*)"', t))
    t = re.sub(r'<[^>]+>', ' ', _koerper_text(t)) + ' ' + attr
    funde = DU_WORT.findall(t) + DU_IMPERATIV.findall(t)
    if mit_skript:
        j = re.sub(r'/\*.*?\*/', ' ', js, flags=re.S)
        j = re.sub(r'(?<![:\'"\\])//[^\n]*', ' ', j)
        j = _SIE_WEICHE.sub(' ', j)
        for z in re.findall(_JS_STR + r'|`[^`]*`', j):
            z = re.sub(r'<code\b.*?</code>', ' ', z)                # Code (GeoGebra-Eingaben) ist kein Text
            z = re.sub(r'\b(?!placeholder|aria-label|title|alt)[\w-]+=\\?"[^"\\]*\\?"', ' ', z)   # Attributwerte (class="…") sind kein Text
            funde += DU_WORT.findall(z) + DU_IMPERATIV.findall(z[1:-1])
    return funde


def _js_ohne_kommentare(js):
    """JS-Quelltext mit Kommentaren und Zeicheninhalten (Strings, Templates, Regex) als Leerzeichen.
    Klammern und Zeilen bleiben erhalten, damit Gültigkeitsbereiche erkennbar sind."""
    aus = []
    i, n = 0, len(js)
    letztes = ''                          # letztes bedeutsames Zeichen (für Regex-Erkennung)
    while i < n:
        c = js[i]
        z = js[i:i + 2]
        if z == '/*':
            e = js.find('*/', i + 2)
            e = n if e < 0 else e + 2
            aus.append(re.sub(r'[^\n]', ' ', js[i:e]))
            i = e
            continue
        if z == '//':
            e = js.find('\n', i)
            e = n if e < 0 else e
            aus.append(' ' * (e - i))
            i = e
            continue
        if c in '\'"`' or (c == '/' and (letztes == '' or letztes in '(,=:[!&|?{};+-*%<>~^'
                                          or re.search(r'\breturn\s*$', ''.join(aus[-12:])))):
            ende = '/' if c == '/' else c
            j = i + 1
            klasse = False                # [ … ] in Regex: / beendet nicht
            while j < n:
                d = js[j]
                if d == '\\':
                    j += 2
                    continue
                if c == '/' and d == '[':
                    klasse = True
                elif c == '/' and d == ']':
                    klasse = False
                elif d == ende and not klasse:
                    break
                elif d == '\n' and c != '`':
                    break                 # unvollständig – Zeile beenden
                j += 1
            j = min(j + 1, n)
            aus.append(c + re.sub(r'[^\n]', ' ', js[i + 1:j - 1]) + (js[j - 1] if j - 1 > i else ''))
            letztes = 'x'
            i = j
            continue
        aus.append(c)
        if not c.isspace():
            letztes = c
        i += 1
    return ''.join(aus)


def _doppelte_funktionen(js):
    """[(name, anzahl)] für Funktionsdeklarationen, die im selben Block mehrfach stehen.
    Alle <script>-Blöcke teilen sich den globalen Bereich (Tiefe 0)."""
    t = _js_ohne_kommentare(js)
    stapel = [0]                          # Startposition des aktuellen Blocks (0 = global)
    funde = {}
    for m in re.finditer(r'[{}]|(?:^|(?<=[\s;{}]))function\s+([A-Za-z_$][\w$]*)\s*\(', t, re.M):
        g = m.group(0)
        if g == '{':
            stapel.append(m.start() + 1)
        elif g == '}':
            if len(stapel) > 1:
                stapel.pop()
        else:
            # Ausdrücke wie „x = function f(){…}“ oder „(function f(){…})“ sind keine Deklarationen
            davor = t[max(0, m.start() - 80):m.start()].rstrip()
            if davor and davor[-1] in '=(,:?!&|+-*/<>[':
                continue
            schluessel = (stapel[-1], m.group(1))
            funde[schluessel] = funde.get(schluessel, 0) + 1
    gesamt = {}
    for (_, name), anzahl in funde.items():
        if anzahl > 1:
            gesamt[name] = max(gesamt.get(name, 0), anzahl)
    return sorted(gesamt.items())


# v26 (Story zweisprachig): STORY.en vom deutschen Datenblock trennen, damit die Karten-Prüfungen
# nur die deutsche Fassung zählen; die englische Fassung wird eigens geprüft (STORYEN).
SPRACHFAECHER = ('englisch', 'deutsch', 'franz', 'latein', 'spanisch', 'italienisch', 'niederl',
                 'russisch', 'tuerkisch', 'türkisch', 'chinesisch', 'griechisch', 'daf', 'daz')


def _klammer_ende(t, i):
    """Index hinter der zu t[i] ('{' oder '[') passenden Klammer; Zeichenketten und Kommentare zählen nicht."""
    tiefe, q, n = 0, None, len(t)
    while i < n:
        c = t[i]
        if q:
            if c == '\\':
                i += 2
                continue
            if c == q:
                q = None
        elif c in '\'"`':
            q = c
        elif t.startswith('/*', i):
            j = t.find('*/', i + 2)
            i = n if j < 0 else j + 2
            continue
        elif t.startswith('//', i):
            j = t.find('\n', i)
            i = n if j < 0 else j
            continue
        elif c in '{[(':
            tiefe += 1
        elif c in '}])':
            tiefe -= 1
            if tiefe == 0:
                return i + 1
        i += 1
    return n


def _story_ohne_en(d):
    """(deutscher Datenblock ohne en: {…}, Text von en: {…} oder '')."""
    m = re.search(r'(?<![\w.$])en\s*:\s*\{', d)
    if not m:
        return d, ''
    e = _klammer_ende(d, m.end() - 1)
    return d[:m.start()] + d[e:], d[m.end() - 1:e]


def _liste_objekte(t):
    """Die obersten {…}-Einträge einer Liste '[ {…}, {…} ]'."""
    teile, i = [], t.find('[') + 1
    while 0 < i < len(t):
        j = t.find('{', i)
        k = t.find(']', i)
        if j < 0 or (0 <= k < j):
            break
        e = _klammer_ende(t, j)
        teile.append(t[j:e])
        i = e
    return teile


LWA_MARKE = 'BAUSTEIN: Lernwelt-Auswertung  (v1.3'


def pruefe_lw_auswertung(pfad, h):
    """LWA: Auswertungsseite einer Lernwelt – hubignore, aktueller Baustein, WELT wie im Basislager, kein CDN."""
    f = []
    if 'name="hubignore"' not in h[:16384]:
        f.append(('FEHLER', 'LWA', 'Auswertungsseite ohne hubignore – sie gehört nicht auf die Startseite'))
    if LWA_MARKE not in h:
        f.append(('HINWEIS', 'LWA', 'Auswertungsseite nicht aus der aktuellen baustein_lernwelt_auswertung.html – '
                                    'mit lernwelt_auswertung.py neu erzeugen'))
    if re.search(r'<script[^>]+src=', h):
        f.append(('FEHLER', 'LWA', 'Auswertungsseite lädt ein fremdes Skript'))
    if "var VORLAGE = '';" in h:
        f.append(('FEHLER', 'LWA', 'Excel-Vorlage fehlt (VORLAGE leer) – mit lernwelt_auswertung.py erzeugen'))
    wm = LWELT_WELT.search(h)
    bl = re.search(r"\bbasislager\s*:\s*'([^']+)'", wm.group(0)) if wm else None
    if not bl:
        f.append(('FEHLER', 'LWA', 'Datenblock WELT fehlt'))
    else:
        bp = os.path.join(os.path.dirname(os.path.abspath(pfad)), bl.group(1))
        bw = LWELT_WELT.search(io.open(bp, encoding='utf-8', errors='replace').read()) if os.path.isfile(bp) else None
        if not bw:
            f.append(('FEHLER', 'LWA', 'Basislager %s fehlt im selben Ordner' % bl.group(1)))
        elif bw.group(0) != wm.group(0):
            f.append(('FEHLER', 'LWA', 'WELT weicht vom Basislager ab – lernwelt_auswertung.py neu laufen lassen '
                                       '(sonst passen Codes und Stufen nicht)'))
    return f


def ls_teile(h, teile=None):
    """Die ANPASSEN-Stellen einer Baukasten-Seite: Liste [(Name, Anfang, Ende)] als Indizes in h, None wenn eine fehlt.
    Daten: vom <script> vor dem Kommentar „ANPASSEN: Daten der …“ bis hinter dessen ENDE-Marke.
    teile: LS_TEILE (Vorgabe, Lernseite) oder UE_TEILE (Übung)."""
    out = []
    for name, a, e in teile or LS_TEILE:
        i = h.find(a)
        j = h.find(e, i if i >= 0 else 0)
        if i < 0 or j < 0 or h.count(a) != 1 or h.count(e) != 1:
            return None
        if name == 'Daten':
            k = h.rfind('<script>', 0, i)
            if k < 0:
                return None
            out.append((name, k + len('<script>'), j + len(e)))
        else:
            out.append((name, i + len(a), j))
    return out


LS_SP_BLOCK = re.compile(r'<!-- =+\s*\n\s*BAUSTEIN: Sprache .*?<!-- =+ ENDE BAUSTEIN Sprache =+ -->\n', re.S)


def ls_sprachfach(seite):
    """True, wenn die Seite laut <meta name="fach"> ein Sprachfach ist (bleibt einsprachig, TEIL 3.9)."""
    m = re.search(r'<meta\s+name="fach"\s+content="([^"]*)"', re.sub(r'<!--.*?-->', '', seite, flags=re.S))
    return bool(m and m.group(1).strip().lower().startswith(SPRACHFAECHER))


def ls_vorlage_fuer(vorlage, seite):
    """Vorlage passend zur Seite: Sprachfächer (Deutsch, Englisch …) ohne Sprach-Baustein (seit 14.12.2026)."""
    return LS_SP_BLOCK.sub('', vorlage, count=1) if ls_sprachfach(seite) else vorlage


def ls_einsetzen(vorlage, seite, teile=None):
    """Setzt die ANPASSEN-Stellen der Seite in die Vorlage ein (Ergebnis = Seite mit aktueller Vorlage) oder None.
    Nutzt der Datenblock die Form 'geraet', kommt der Baustein Rätselgeräte vor das Formeltool (seit Seiten-Kern v14)."""
    tv, ts = ls_teile(vorlage, teile), ls_teile(seite, teile)
    if not tv or not ts:
        return None
    out, pos = [], 0
    for (_, a, e), (_, a2, e2) in zip(tv, ts):
        out.append(vorlage[pos:a])
        out.append(seite[a2:e2])
        pos = e
    out.append(vorlage[pos:])
    erg = ''.join(out)
    daten = dict((n, (a, e)) for n, a, e in ts).get('Daten')
    if daten and RG_FORM.search(re.sub(r'/\*.*?\*/', ' ', seite[daten[0]:daten[1]], flags=re.S)) and RG_MARKE not in erg:
        rg = rg_baustein()
        i = erg.find(RG_VOR)
        if rg and i >= 0:
            i = erg.rfind('<!--', 0, i)
            erg = erg[:i] + rg + '\n' + erg[i:]
    return erg


RG_FORM = re.compile(r"\bform:\s*['\"]geraet['\"]")


def rg_genutzt(h):
    """True, wenn ein ANPASSEN-Datenblock der Seite (ohne Kommentare) die Form 'geraet' nutzt."""
    for m in re.finditer(r'\n[ \t]*ANPASSEN: Daten der[^\n]*\n(.*?)ENDE ANPASSEN: Daten der', h, re.S):
        if RG_FORM.search(re.sub(r'/\*.*?\*/', ' ', m.group(1), flags=re.S)):
            return True
    return False
RG_VOR = '     BAUSTEIN: Formeltool  ('
_RG_CACHE = []


def rg_baustein():
    """Block des Bausteins Rätselgeräte (vom öffnenden Kommentar bis ENDE BAUSTEIN) aus baustein_raetselgeraete.html."""
    if not _RG_CACHE:
        q = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baustein_raetselgeraete.html')
        blk = None
        if os.path.exists(q):
            t = io.open(q, encoding='utf-8').read()
            a, e = t.find('     BAUSTEIN: Rätselgeräte  ('), t.find('<!-- ============ ENDE BAUSTEIN Rätselgeräte ============ -->')
            if a >= 0 and e > a:
                blk = t[t.rfind('<!--', 0, a):e + len('<!-- ============ ENDE BAUSTEIN Rätselgeräte ============ -->')]
        _RG_CACHE.append(blk)
    return _RG_CACHE[0]


def _ls_block_name(text, i):
    """Name des Bausteins, in dem Position i liegt (letzte BAUSTEIN-Marke davor)."""
    m = None
    for m in re.finditer(r'BAUSTEIN(?:-CSS)?:\s*([^\n(]+?)\s*(?:\(|\n|=)', text[:i]):
        pass
    return m.group(1).strip() if m else 'Seitengerüst'


# Zahlen-Generatoren der Übung (gen) in node ausprobieren: gleiches Werkzeug z wie in der Übungs-Engine.
UE_PROBE_JS = r'''
function __wz(seed){
  var a = seed >>> 0;
  function r(){ a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }
  return { zufall:r, zahl:function(x, y){ return x + Math.floor(r() * (y - x + 1)); }, wahl:function(l){ return l[Math.floor(r() * l.length)]; },
           mische:function(l){ var b = l.slice(); for (var i = b.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), x = b[i]; b[i] = b[j]; b[j] = x; } return b; },
           k:function(x){ return String(Math.round(x * 1e6) / 1e6).replace('.', ','); }, en:false, sie:false, t:function(de){ return de; } };
}
function __probe(liste){
  (liste || []).forEach(function(b){
    if (!b || typeof b !== 'object') return;
    if (typeof b.gen === 'function') {
      var erste = null, fehlerT = null, arten = {}, alle = [];
      for (var n = 0; n < 25; n++) {
        try { var x = b.gen(__wz((n + 1) * 2654435761)); if (!x || typeof x !== 'object') { fehlerT = 'gen liefert kein Objekt'; break; }
              if (!erste) erste = x; arten[JSON.stringify(x)] = 1; alle.push(x);
              if (x.soll !== undefined && (typeof x.soll === 'number' && !isFinite(x.soll))) { fehlerT = 'gen liefert soll = ' + x.soll; break; } }
        catch (e) { fehlerT = String(e && e.message || e); break; }
      }
      b._probe = erste; b._probeFehler = fehlerT; b._probeArten = Object.keys(arten).length; b._proben = alle;
    }
    __probe(b.bloecke); __probe(b.check);
  });
}
/* Seiten-Kern v24: neueAufgabe (neue Zahlen nach dem Lösungsweg) an jeder Aufgabe, überall im Datenblock */
function __probeNeu(o){
  if (!o || typeof o !== 'object') return;
  if (typeof o.neueAufgabe === 'function') {
    var f = null, arten = {}, alle = [], quelle = String(o.neueAufgabe);
    for (var n = 0; n < 25 && !f; n++) {
      try { var x = o.neueAufgabe(__wz((n + 1) * 2654435761));
            if (!x || typeof x !== 'object') { f = 'liefert kein Objekt'; break; }
            if ('id' in x || 'form' in x) f = 'darf id und form nicht ändern';
            if (typeof x.soll === 'number' && !isFinite(x.soll)) f = 'liefert soll = ' + x.soll;
            arten[JSON.stringify(x)] = 1; alle.push(x); }
      catch (e) { f = String(e && e.message || e); }
    }
    if (!f && /Math\.random/.test(quelle)) f = 'nutzt Math.random – Zufall nur aus z, sonst stehen nach dem Neuladen andere Zahlen da';
    o._neuFehler = f; o._neuArten = Object.keys(arten).length; o._neuProben = alle;
  }
  Object.keys(o).forEach(function(k){ if (k !== '_neuProben' && k !== '_proben' && k !== 'en') __probeNeu(o[k]); });
}
'''


def _ls_daten_json(h, teile=None, var='SEITE'):
    """Wertet den Datenblock (SEITE bzw. UEBUNG) mit node aus (dict) – None, wenn node fehlt; (None, Fehlertext) bei
    Fehlern. Übung: jeder Zahlen-Generator (gen) wird 25-mal aufgerufen, Ergebnis in _probe/_proben/_probeFehler/_probeArten."""
    import shutil, subprocess, json
    node = shutil.which('node')
    if not node:
        return None
    t = ls_teile(h, teile)
    if not t:
        return (None, 'ANPASSEN-Stellen nicht gefunden')
    daten = h[t[3][1]:t[3][2]]
    hilfen = re.search(r'<script>\s*(/\*\s*=+\s*\n\s*BAUSTEIN: Lernseiten-Schreibhilfen.*?)</script>', h, re.S)
    probe = ''
    if var == 'UEBUNG':
        probe = (UE_PROBE_JS + '\n(UEBUNG.karten || []).forEach(function(k){ __probe(k.bloecke); if (k.stufen) for (var s in k.stufen) '
                 '__probe(k.stufen[s]); });\nif (UEBUNG.ueberblick) __probe(UEBUNG.ueberblick.bloecke);\n__probe([UEBUNG.challenge]);\n')
    elif var == 'SEITE':
        probe = UE_PROBE_JS + '\n__probe([SEITE.challenge]);\n'
    if probe:
        probe += '__probeNeu(%s.karten);\n' % var
    code = ('var window = {}; var document = {};\n' + (hilfen.group(1) if hilfen else '') + '\n' + daten + '\n' + probe +
            '\nprocess.stdout.write(JSON.stringify(' + var + ', function(k, v){ return typeof v === "function" ? "[Funktion]" : v; }));')
    try:
        r = subprocess.run([node, '-'], input=code.encode('utf-8'), capture_output=True, timeout=20)
    except Exception as e:                      # noqa: BLE001
        return (None, str(e))
    if r.returncode:
        zeile = r.stderr.decode('utf-8', 'replace').strip().splitlines()
        return (None, ' / '.join(z for z in zeile if z.strip())[-300:])
    try:
        return (json.loads(r.stdout.decode('utf-8')), None)
    except ValueError as e:
        return (None, str(e))


def _ls_ohne_html(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(t or ''))).strip()


def pruefe_lernseite(pfad, h, meta, name, fehler, hinweis):
    """Baukasten-Lernseite (TEIL 2.15): Vorlage unverändert und aktuell, Datenblock SEITE stimmig."""
    vorlage_selbst = os.path.abspath(pfad) == os.path.abspath(LS_VORLAGE)
    if vorlage_selbst and not challenge_gleich(h):
        fehler('CHGLEICH', 'Challenge-Blöcke weichen von baustein_challenge.html ab')
    # 1. Versionen
    if '%s (%s,' % (LS_MARKE, LS_VERSION) not in h:
        hinweis('LSALT', 'Lernseiten-Engine ist nicht die aktuelle Fassung %s – mit ls_ueberfuehren.py --aktualisieren '
                         'erneuern (TEIL 2.15)' % LS_VERSION)
    if '%s (%s,' % (SKERN_MARKE, SKERN_VERSION) not in h:
        hinweis('LSALT', 'Seiten-Kern ist nicht die aktuelle Fassung %s – mit ls_ueberfuehren.py --aktualisieren '
                         'erneuern (TEIL 2.15)' % SKERN_VERSION)
    if vorlage_selbst and os.path.exists(UE_VORLAGE):
        diff = kern_unterschiede(h, io.open(UE_VORLAGE, encoding='utf-8').read())
        if diff:
            hinweis('KERNGLEICH', 'Übungs-Baukasten hat andere gemeinsame Bausteine (%s) – nach einer Änderung hier '
                                  'ue_ueberfuehren.py --kern (TEIL 2.16)' % ', '.join(diff))
    teile = ls_teile(h)
    if not teile:
        fehler('LSENGINE', 'ANPASSEN-Stellen der Vorlage fehlen oder sind doppelt (Kopfdaten, seiteneigenes CSS, '
                           'Abbildungen, Daten) – Seite aus baustein_lernseite.html neu aufbauen (TEIL 2.15)')
        return
    # 2. Alles außerhalb der ANPASSEN-Stellen ist Vorlage – Zeichen für Zeichen (nur bei gleicher Version prüfbar)
    if not vorlage_selbst and os.path.exists(LS_VORLAGE):
        v = ls_vorlage_fuer(io.open(LS_VORLAGE, encoding='utf-8').read(), h)
        gleiche_fassung = all(('%s (%s,' % (mk, ver) in h) == ('%s (%s,' % (mk, ver) in v)
                              for mk, ver in ((LS_MARKE, LS_VERSION), (SKERN_MARKE, SKERN_VERSION)))
        if gleiche_fassung:
            soll = einstellungen_anwenden(ls_einsetzen(v, h))
            if soll is None:
                fehler('LSENGINE', 'Vorlage baustein_lernseite.html hat keine lesbaren ANPASSEN-Stellen')
            elif soll != h:
                i = next((k for k in range(min(len(soll), len(h))) if soll[k] != h[k]), min(len(soll), len(h)))
                zeile = h.count('\n', 0, i) + 1
                fehler('LSENGINE', 'außerhalb der ANPASSEN-Stellen verändert (ab Zeile %d, Baustein „%s“) – nur Kopfdaten, '
                                   'seiteneigenes CSS, Abbildungen und Daten schreiben; Fehler in der Vorlage beheben '
                                   '(TEIL 2.15)' % (zeile, _ls_block_name(h, i)))
    # Platzhalter und offene TODOs aus ls_ueberfuehren.py
    kd = h[teile[0][1]:teile[0][2]]
    dt = re.sub(r'/\*.*?\*/', ' ', h[teile[3][1]:teile[3][2]], flags=re.S)
    if 'ANPASSEN' in kd or re.search(r"['\"][^'\"]*ANPASSEN", dt):
        fehler('LS', 'ANPASSEN-Platzhalter stehen noch in Kopfdaten oder Datenblock')
    n_todo = len(re.findall(r'TODO \d+', dt))
    if n_todo:
        fehler('LS', '%d TODO-Stelle(n) aus der Überführung offen – als Aufgaben schreiben (ls_ueberfuehren.py)' % n_todo)
    # 3. Datenblock
    erg = _ls_daten_json(h)
    if erg is None:
        hinweis('LS', 'Datenprüfung übersprungen – node fehlt (Datenblock SEITE nicht ausgewertet)')
        return
    D, err = erg
    if D is None:
        fehler('LS', 'Datenblock SEITE lässt sich nicht auswerten: %s' % err)
        return
    _ls_daten_pruefen(pfad, h, meta, name, D, fehler, hinweis)


def _alltag_abschnitte():
    """Abschnitte aus alltagskontexte.md: Liste (titel, [stichwörter], [ideen]); leer, wenn die Datei fehlt."""
    global _ALLTAG_IDEEN
    if _ALLTAG_IDEEN is None:
        _ALLTAG_IDEEN = []
        try:
            txt = io.open(ALLTAG_DATEI, encoding='utf-8').read()
        except (IOError, OSError):
            txt = ''
        for teil in re.split(r'^## ', txt, flags=re.M)[1:]:
            zeilen = teil.split('\n')
            sw = re.search(r'^Stichwörter:\s*(.+)$', teil, re.M)
            ideen = [z[2:].strip() for z in zeilen if z.startswith('- ')]
            if sw and ideen:
                _ALLTAG_IDEEN.append((zeilen[0].strip(), [s.strip().lower() for s in sw.group(1).split(',') if s.strip()],
                                      ideen))
    return _ALLTAG_IDEEN


def _kontext_zeilen():
    """Zeilen aus KONTEXT_DATEI: Liste (fach, klassen-überschrift, thema, [kontexte], [bne-ideen]); Spalten nach Namen."""
    global _KONTEXT_ZEILEN
    if _KONTEXT_ZEILEN is None:
        _KONTEXT_ZEILEN = []
        try:
            txt = io.open(KONTEXT_DATEI, encoding='utf-8').read()
        except (IOError, OSError):
            txt = ''
        fach = klasse = ''
        kopf = []
        for z in txt.split('\n'):
            if z.startswith('# '):
                fach = {'Mathematik': 'mathe', 'Biologie': 'bio'}.get(z[2:].strip(), '')
            if z.startswith('#'):
                klasse, kopf = z[3:].strip() if z.startswith('## ') else '', []
            elif z.startswith('|') and fach and klasse:
                sp = [s.strip() for s in z.strip().strip('|').split('|')]
                if not kopf:
                    kopf = sp
                elif not sp[0].startswith('--') and len(sp) == len(kopf):
                    d = dict(zip(kopf, sp))
                    welt = re.split(r';(?![^()]*\))', d.get('Lebensweltkontexte', '').replace('**', ''))
                    bne = [b.strip().lstrip('•').strip() for b in d.get('BNE-Ideen', '').split('<br>')]
                    _KONTEXT_ZEILEN.append((fach, klasse, d.get('Thema', ''), [w.strip() for w in welt if w.strip()],
                                            [b for b in bne if len(b) > 3]))
    return _KONTEXT_ZEILEN


def _kontext_treffer(meta, such):
    """Zeile aus KONTEXT_DATEI, die am besten zum Thema passt: bis zu drei Lebensweltkontexte und zwei BNE-Ideen."""
    klasse = meta.get('klasse', '').strip()
    if not klasse:
        return ''
    titel = (meta.get('thema', '') + ' ' + meta.get('oberthema', '')).lower()

    def punkte(text):       # Wortanfänge aus der Liste; Thema und Oberthema zählen mehr als Stichwörter
        return sum(3 if re.search(r'\b' + s, titel) else 1
                   for s in {w[:6] for w in re.findall(r'[a-zäöüß]{5,}', text.lower())}
                   if s not in KONTEXT_FUELL and re.search(r'\b' + s, such))

    best, wert = None, 0
    for zeile in _kontext_zeilen():
        if zeile[0] == meta.get('fach') and re.search(r'\b%s\b' % re.escape(klasse), zeile[1]):
            p = punkte(zeile[2])
            if p > wert:
                best, wert = zeile, p
    if not best:
        return ''
    # BNE-Ideen zu einem Teilthema (*Daten:* …) nach vorn, wenn es das der Seite ist, sonst nach hinten
    def rang(idee):
        m = re.match(r'\*([^*]+):\*', idee)
        return 1 if not m else 0 if punkte(m.group(1)) else 2
    bne = [b.replace('*', '') for b in sorted(best[4], key=rang)[:2]]
    return ' Lebenswelt Kl. %s (%s): %s.%s' % (klasse, best[2], ' · '.join(best[3][:3]),
                                               ' BNE: %s.' % ' · '.join(bne) if bne else '')


def alltag_ideen(meta, pfad, n=3):
    """Ideen zu Thema, Stichwörtern und Datei: kontexte_bne-Liste, dann bis zu n aus alltagskontexte.md."""
    such = ' '.join([meta.get('thema', ''), meta.get('oberthema', ''), meta.get('keywords', ''),
                     os.path.basename(pfad).replace('_', ' ')]).lower()
    if meta.get('fach') == 'bio':
        such += ' bio'
    best, punkte = None, 0
    for titel, sw, ideen in _alltag_abschnitte():
        p = sum(1 for s in sw if s in such)
        if p > punkte:
            best, punkte = (titel, ideen), p
    liste = _kontext_treffer(meta, such)
    if not best:
        return liste
    return '%s Ideen (%s, alltagskontexte.md): %s' % (liste, best[0], ' · '.join(best[1][:n]))


def _alltag_noetig(meta):
    return meta.get('fach') in STANDARDS_FAECHER and meta.get('typ', '') in ALLTAG_TYPEN and \
        meta.get('oberthema') != 'GeoGebra Suite'


def _nach_pruefen(bloecke, aufgaben, art_, fehler):
    """merk, info, kontext, wichtig mit nach:'a7' (TEIL 2.12): Die Aufgabe muss es geben und prüfbar sein
    oder ein längerer Text (Seiten-Kern v23: öffnet nach „Ich bin fertig“)."""
    formen = dict((a[1].get('id'), a[1].get('form')) for a in aufgaben)
    for karte, art, b in bloecke:
        n = b.get('nach') if art in ('merk', 'info', 'kontext', 'wichtig') else None
        if n and (n not in formen or formen[n] == 'notiz'):
            fehler(art_, 'Karte %s: %s mit nach:\'%s\' – diese prüfbare Aufgabe gibt es nicht, der Kasten bliebe für immer verborgen '
                         '(TEIL 2.12)' % (karte, art, n))


def standards_pruefen(meta, fehler, hinweis):
    """Meta-Tag standards (TEIL 0 Nr. 50, 1.3, 3.4): Kürzel aus bildungsstandards.md."""
    fach, typ = meta.get('fach', ''), meta.get('typ', '')
    if fach not in STANDARDS_FAECHER or not typ or typ == 'Bonus':
        return
    unbekannt = hinweis if KOLLEGEN else fehler
    if 'standards' not in meta:
        hinweis('STANDARDS', 'Meta-Tag standards fehlt – welchen Standard bedient die Seite? Kürzel aus '
                             'bildungsstandards.md, z. B. content="L-SF; Mod, Ope; Fkt" (TEIL 0 Nr. 50)' +
                (' – ohne hinterlegten Kernlehrplan nur den KMK-Teil; Lehrplan hinterlegen: Skill start, Runde 2'
                 if KOLLEGEN else ''))
        return
    roh = meta['standards'].strip()
    marken = [x.strip() for x in re.split(r'[;,]', roh) if x.strip()]
    if not marken or 'ANPASSEN' in roh:
        fehler('STANDARDS', 'Meta-Tag standards ist leer bzw. noch nicht ausgefüllt')
        return
    if fach == 'bio':
        if KOLLEGEN and not any(re.match(r'^(UF|E|K|B|S|IF)\d', m) for m in marken):
            hinweis('STANDARDS', 'nur Kompetenzbereiche ohne Nummer, also ohne hinterlegten Kernlehrplan – so in Ordnung, solange '
                                 'keiner vorliegt; Lehrkraft an die Unterlagen erinnern (Skill start, Runde 2)')
        for m in marken:
            if not STANDARDS_BIO.match(m):
                unbekannt('STANDARDS', 'unbekanntes Kürzel im Meta-Tag standards: %s – Biologie: UF (NRW) bzw. S (KMK), E, K, B (mit '
                                       'Nummer, z. B. UF2), Sek II S, E, K, B (z. B. S5, E13) oder IF1 … (bildungsstandards.md)' % m)
        return
    ober = meta.get('klasse') in ('EF', 'Q1', 'Q2')
    leit = STANDARDS_LEIT_OBER if ober else STANDARDS_LEIT_SEK1
    feld = STANDARDS_FELD_OBER if ober else STANDARDS_FELD_SEK1
    hat_leit = hat_proz = hat_feld = False
    for m in marken:
        if m.startswith('L-'):
            if m in leit:
                hat_leit = True
            elif m in STANDARDS_LEIT_SEK1 + STANDARDS_LEIT_OBER:
                unbekannt('STANDARDS', 'Leitidee %s gehört zur %s – hier gelten %s (bildungsstandards.md)'
                          % (m, 'Sek I' if ober else 'Oberstufe', ', '.join(leit)))
            else:
                unbekannt('STANDARDS', 'unbekannte Leitidee im Meta-Tag standards: %s (bildungsstandards.md)' % m)
            continue
        mm = re.match(r'^([A-Za-z]+)(?:-(\d{1,2}))?$', m)
        if mm and mm.group(1) in STANDARDS_PROZESS:
            hat_proz = True
        elif mm and mm.group(1) in feld:
            hat_feld = True
        else:
            hat_feld = hat_feld or KOLLEGEN          # eigenes Kürzel aus dem eigenen Lehrplan
            unbekannt('STANDARDS', 'unbekanntes Kürzel im Meta-Tag standards: %s – erlaubt: Leitidee (%s), Kompetenz '
                                   '(%s), Inhaltsfeld (%s), z. B. Fkt-4 (bildungsstandards.md)'
                      % (m, ', '.join(leit), ', '.join(STANDARDS_PROZESS), ', '.join(feld)))
    if not hat_leit:
        hinweis('STANDARDS', 'Meta-Tag standards ohne Leitidee (%s)' % ', '.join(leit))
    if not hat_proz:
        hinweis('STANDARDS', 'Meta-Tag standards ohne prozessbezogene Kompetenz (%s)' % ', '.join(STANDARDS_PROZESS))
    if KOLLEGEN and not hat_feld:
        hinweis('STANDARDS', 'nur der KMK-Teil, ohne hinterlegten Kernlehrplan – so in Ordnung, solange keiner vorliegt; '
                             'Lehrkraft an die Unterlagen erinnern (Skill start, Runde 2)')


# Kürzel der Standards gehören ins Meta-Tag und in die Rückfrage, nie in den Schülertext (TEIL 1.3)
KUERZEL_LEIT = re.compile(r'(?<![\w-])(?:%s)(?![\w-])' % '|'.join(sorted(set(STANDARDS_LEIT_SEK1 + STANDARDS_LEIT_OBER))))
KUERZEL_REST = re.compile(r'^(?:(?:%s)(?:-\d{1,2})?|UF\d|K\d{1,2}-\d{1,2})$'
                          % '|'.join(sorted(set(STANDARDS_PROZESS + STANDARDS_FELD_SEK1 + STANDARDS_FELD_OBER))))


def _kuerzel_pruefen(D, var, fehler):
    funde = []
    for ort, _, t in _sm_texte(dict((k, v) for k, v in D.items() if k != 'en'), 'de'):
        t = _ls_ohne_html(t)
        treffer = [m.group(0) for m in KUERZEL_LEIT.finditer(t)]
        for m in re.finditer(r'\(([^()]{2,40})\)', t):
            teile = [x.strip() for x in re.split(r'[;,]', m.group(1))]
            if all(KUERZEL_REST.match(x) for x in teile):
                treffer.append(m.group(0))
        if treffer:
            funde.append('%s: %s' % (ort, treffer[0]))
    if funde:
        fehler('KUERZEL', 'Kürzel der Standards im Schülertext von %s (%s%s) – nur ins Meta-Tag standards, ausgeschrieben '
                          'in die Planungs-Docx (TEIL 1.3)' % (var, '; '.join(funde[:3]), ' …' if len(funde) > 3 else ''))


# Schülerseiten sprechen mit den SuS, nicht über sie (TEIL 2.12, 3.7)
UEBER_SUS = re.compile(r'(?:Die )?(?:Schülerinnen|Schüler|Lernenden?)\b|(?:The )?(?:[Ss]tudents|[Pp]upils|[Ll]earners)\b')


def _sus_pruefen(D, var, fehler):
    funde = []
    for ort, _, t in sm_daten(D, var):
        t = _ls_ohne_html(t).strip()
        if re.search(r'\bSuS\b', t) or (re.search(r'\bziele\[\d+\]', ort) and UEBER_SUS.match(t)):
            funde.append('%s: „%s …“' % (ort, t[:40]))
    if funde:
        fehler('SUS', 'Text spricht über die SuS statt mit ihnen (%s%s) – „Du unterscheidest …“, Oberstufe „Sie unterscheiden …“, '
                      'englisch „You …“ (TEIL 2.12, 3.7)' % ('; '.join(funde[:3]), ' …' if len(funde) > 3 else ''))


def _ls_daten_pruefen(pfad, h, meta, name, D, fehler, hinweis):
    _challenge_pruefen(D, 'SEITE', h, fehler, hinweis)
    karten = D.get('karten') or []
    kids = [k.get('id') for k in karten]
    if len(karten) < 2:
        hinweis('LS', 'Lernseite mit nur %d Karte(n)' % len(karten))
    for x in sorted(set(k for k in kids if kids.count(k) > 1)):
        fehler('LS', 'Karten-id „%s“ mehrfach' % x)
    if not str(D.get('titel', '')).strip() or 'ANPASSEN' in str(D.get('titel', '')):
        fehler('LS', 'SEITE.titel fehlt oder ist noch nicht angepasst')
    th = D.get('thema')
    if th is not None and not (isinstance(th, dict) and _ls_ohne_html(th.get('name'))):
        fehler('LS', 'SEITE.thema braucht einen Namen: { name:\'Proportionale Funktionen\', formel:\'y = m · x\' } (TEIL 2.12, 2b)')
    if th is None and any(k.get('thema') for k in karten):
        fehler('LS', 'karte.thema ohne SEITE.thema – der Themenbalken erscheint nicht (TEIL 2.12, 2b)')
    if not isinstance(D.get('version'), int):
        hinweis('LS', 'SEITE.version fehlt (Zahl 1, 2 … für den Speicherschlüssel, TEIL 6)')
    # Blöcke und Aufgaben einsammeln
    aufgaben, bloecke, demo_ids = [], [], []

    def geh(liste, karte, frei, check):
        for b in liste or []:
            if not isinstance(b, dict):
                continue
            art = b.get('art', 'text')
            bloecke.append((karte, art, b, frei))
            if art not in LS_BLOECKE:
                fehler('LS', 'Karte %s: unbekannter Block art:\'%s\'' % (karte, art))
            if art == 'aufgabe':
                aufgaben.append((karte, b, frei, check))
            if art == 'demo':
                if b.get('bau') != '[Funktion]':
                    fehler('LS', 'Karte %s: Block demo ohne bau:function(api){ … } (TEIL 2.15)' % karte)
                if not b.get('id'):
                    fehler('LS', 'Karte %s: Block demo ohne id – der Zustand braucht eine feste id (TEIL 6)' % karte)
                else:
                    demo_ids.append(b.get('id'))
            geh(b.get('bloecke'), karte, frei or art in ('umweg', 'profi', 'abkuerzung'), check)
            geh(b.get('check'), karte, True, check)
    for k in karten:
        geh(k.get('bloecke'), k.get('id'), False, k.get('art') == 'gruppencheck')
        geh(k.get('vorher'), k.get('id'), False, False)
        if k.get('art') not in (None, 'normal', 'gruppencheck', 'teampunkte', 'sicherung'):
            fehler('LS', 'Karte %s: unbekannte Kartenart art:\'%s\'' % (k.get('id'), k.get('art')))
    ids = [b.get('id') for _, b, _, _ in aufgaben] + demo_ids
    _nach_pruefen([x[:3] for x in bloecke], aufgaben, 'LS', fehler)
    for x in sorted(set(i for i in ids if i and ids.count(i) > 1)):
        fehler('LS', 'Aufgaben-id „%s“ mehrfach – jede Aufgabe braucht eine eigene id (Zustand, TEIL 6)' % x)
    ohne_id = [b for _, b, _, _ in aufgaben if not b.get('id')]
    if ohne_id:
        hinweis('LS', '%d Aufgabe(n) ohne id – feste ids (a1, a2 …) halten den Zustand stabil, wenn Karten dazukommen'
                % len(ohne_id))
    # Ablaufplan und Zeitbudget (TEIL 2.12, 3.8)
    plan = D.get('plan') or []
    pids = {}
    for i, z in enumerate(plan):
        pids[z.get('id') or 'p%d' % (i + 1)] = z
        if z.get('karte') and z.get('karte') not in kids:
            fehler('LS', 'Ablaufplan-Zeile „%s“ verweist auf unbekannte Karte %s' % (_ls_ohne_html(z.get('was')), z.get('karte')))
        if not isinstance(z.get('min'), (int, float)) or z.get('min') <= 0:
            fehler('ZEIT', 'Ablaufplan-Zeile „%s“ ohne Minuten (min)' % _ls_ohne_html(z.get('was')))
    if plan:
        std = D.get('stunde')
        if not isinstance(std, (int, float)):
            hinweis('ZEIT', 'Ablaufplan ohne SEITE.stunde (45 oder 90)')
        else:
            arbeit = sum(z.get('min') or 0 for z in plan if not z.get('rest'))
            alle = sum(z.get('min') or 0 for z in plan)
            if arbeit > 0.7 * std + 1e-9:
                fehler('ZEIT', 'Phasen bis zur Präsentation: %g von %d min (%d %%) – höchstens 70 %% (%g min), TEIL 2.12'
                       % (arbeit, std, round(100.0 * arbeit / std), int(0.7 * std)))
            if alle > std + 1e-9:
                fehler('ZEIT', 'Ablaufplan verplant %g min, die Stunde hat %d min' % (alle, std))
            if not any(z.get('rest') for z in plan):
                hinweis('ZEIT', 'keine Zeile mit rest:true – Präsentation, Sicherung und Puffer gehören in den Plan (TEIL 3.8)')
    for k in karten:
        if k.get('plan') and k.get('plan') not in pids:
            fehler('LS', 'Karte %s: plan:\'%s\' steht nicht im Ablaufplan' % (k.get('id'), k.get('plan')))
    for karte, art, b, _ in bloecke:
        if art in ('phase', 'uhr') and b.get('plan') and b.get('plan') not in pids:
            fehler('LS', 'Karte %s: Phase verweist auf plan:\'%s\', der nicht im Ablaufplan steht' % (karte, b.get('plan')))
    # Ziele (TEIL 2.12): 2–4, jedes Ziel auf einer Karte, Sicherung vorhanden
    ziele = D.get('ziele') or []
    if not 2 <= len(ziele) <= 4:
        hinweis('LSZIEL', 'SEITE.ziele: %d Ziel(e) – vorgesehen sind 2–4 fachlich konkrete Ziele (TEIL 2.12)' % len(ziele))
    genutzt = set()
    for k in karten:
        for z in k.get('ziel') or []:
            genutzt.add(z)
            if not (isinstance(z, int) and 1 <= z <= len(ziele)):
                fehler('LSZIEL', 'Karte %s: ziel:%s – es gibt nur %d Ziele' % (k.get('id'), z, len(ziele)))
    for i in range(1, len(ziele) + 1):
        if i not in genutzt:
            hinweis('LSZIEL', 'Ziel %d steht auf keiner Karte (ziel:[%d]) – jedes Ziel wird auf einer Karte erarbeitet (TEIL 2.12)' % (i, i))
    if ziele and not any(k.get('art') == 'sicherung' for k in karten):
        hinweis('LSZIEL', 'keine Karte art:\'sicherung\' – die Ziele stehen am Ende in der Sicherung (TEIL 2.12)')
    # Drei Wege (TEIL 2.12)
    arten = set(a for _, a, _, _ in bloecke)
    fehlt = [n for k, n in (('umweg', '🪜 Umweg'), ('abkuerzung', '⏩ Abkürzung'), ('profi', '🚀 Profi-Material')) if k not in arten]
    if fehlt:
        hinweis('DIFF', 'Lernseite ohne ' + ', '.join(fehlt) + ' (Blöcke umweg / abkuerzung / profi, TEIL 2.12)')
    # Sozialform (TEIL 2.10)
    sf = D.get('sozialform') or {}
    if sf.get('wahl'):
        for k, n in (('ea', 'EA'), ('pa', 'PA')):
            if not any(a == 'auftrag' and b.get(k) for _, a, b, _ in bloecke) and \
               not any(b.get('fuer') in (k,) for _, _, b, _ in bloecke):
                hinweis('SOZIAL', 'Sozialform-Wahl, aber kein eigener %s-Auftrag (auftrag mit %s:\'…\') – EA und PA laufen '
                                  'anders als GA (TEIL 2.10)' % (n, k))
    gcs = [k for k in karten if k.get('art') == 'gruppencheck']
    if gcs and not sf.get('wahl'):
        fehler('GC', 'Gruppen-Check-Karte ohne Sozialform-Wahl (SEITE.sozialform.wahl)')
    if gcs and not any(c for _, _, _, c in aufgaben):
        fehler('GC', 'Gruppen-Check-Karte ohne Aufgaben')
    if gcs and not any(k.get('art') == 'teampunkte' for k in karten):
        hinweis('GC', 'Gruppen-Check ohne Teampunkte-Karte (art:\'teampunkte\')')
    # Aufgaben
    _aufgaben_pruefen(aufgaben, meta, pfad, fehler, hinweis)
    _alttext_pruefen(D, h, hinweis)
    _trennpunkt_pruefen(D, fehler)
    # Weiter (TEIL 3.3)
    _weiter_pruefen(D, kids, pfad, fehler, hinweis, 'SEITE')
    # Hinweise für die Lehrkraft stehen nie auf der Schülerseite (TEIL 3.8, seit 29.12.2026)
    lk = [n for n, d in (('SEITE.lehrkraft', D), ('SEITE.en.lehrkraft', D.get('en'))) if isinstance(d, dict) and 'lehrkraft' in d]
    if lk:
        fehler('LEHRKRAFT', '%s gehört in die Planungs-Docx, nicht auf die Schülerseite – Block löschen (TEIL 3.8)' % ' und '.join(lk))
    _aufbau_pruefen(D, aufgaben, bloecke, fehler, hinweis, 'GEOGEBRA-SCHREIBHILFEN' in h)
    _erklaeren_pruefen(D, meta, aufgaben, bloecke, hinweis, 'GEOGEBRA-SCHREIBHILFEN' in h)
    # Zweisprachig (TEIL 3.9)
    _sprache_pruefen(D, h, meta, karten, fehler, hinweis, 'SEITE')


# Geschätzte Minuten je Pflichtaufgabe (lesen, bearbeiten, prüfen, einmal verbessern) – grob, nur für den Hinweis ZEITBEDARF
ZEIT_FORM = {'zahl': 3, 'term': 3, 'text': 1.5, 'mc': 2, 'wahl': 2, 'mehrfach': 2.5, 'reihenfolge': 2.5, 'punkte': 5, 'regler': 4,
             'notiz': 2, 'langtext': 10, 'selbst': 5, 'hotspot': 2, 'memory': 4, 'konstruktion': 6, 'dreisatz': 4}


def _zeit_aufgabe(b):
    fo = b.get('form')
    if fo in ('luecken', 'tabelle'):
        n = len(b.get('felder') or []) or len([z for r in b.get('zeilen') or [] for z in r if isinstance(z, dict)])
        return 1.5 + 0.5 * min(n, 12)
    if fo in ('wf', 'kategorien', 'zuordnen', 'paare'):
        return 1 + 0.5 * len(b.get('aussagen') or b.get('elemente') or b.get('paare') or [])
    return ZEIT_FORM.get(fo, 3)


def _aufbau_pruefen(D, aufgaben, bloecke, fehler, hinweis, bedienung=False):
    """Zeitbedarf, Reihenfolge Erkunden – Merken und aufgelöste Vermutung einer Lernseite (TEIL 2.12)."""
    karten = D.get('karten') or []
    # Zeitbedarf: Pflichtaufgaben und Lesetext gegen die Minuten der Arbeitsphasen
    std, plan = D.get('stunde'), D.get('plan') or []
    arbeit = sum(z.get('min') or 0 for z in plan if not z.get('rest'))
    je = {}
    for karte, b, frei, _ in aufgaben:
        if not frei:                                       # lesen mit etwa 100 Wörtern je Minute; Kartenwechsel 2 min (TEIL 2.12)
            je[karte] = je.get(karte, 2) + _zeit_aufgabe(b) + len(_ls_ohne_html(b.get('frage')).split()) / 100.0
    for karte, art, b, frei in bloecke:
        if frei or b.get('fuer') or b.get('nur') or art in ('umweg', 'profi', 'abkuerzung', 'aufgabe', 'heft'):
            continue
        text = '%s %s' % (b.get('html') or '', (b.get('alle') or b.get('pa') or b.get('ea') or '') if art == 'auftrag' else '')
        if karte in je:
            je[karte] += len(_ls_ohne_html(text).split()) / 100.0 + (3 if art == 'demo' else 0)
    bedarf = sum(je.values())
    if arbeit and isinstance(std, (int, float)) and bedarf > 1.1 * arbeit:
        titel = dict((k.get('id'), _ls_ohne_html(k.get('kurz') or k.get('titel'))) for k in karten)
        voll = sorted(je.items(), key=lambda x: -x[1])[:3]
        hinweis('ZEITBEDARF', 'Pflichtaufgaben brauchen geschätzt %d min, die Arbeitsphasen haben %g min – Aufgaben streichen oder als '
                              'Profi-Material bzw. Hausaufgabe führen (am vollsten: %s), TEIL 2.12'
                % (round(bedarf), arbeit, ', '.join('%s %d min' % (titel.get(k, k), round(v)) for k, v in voll)))
    # Erst erkunden, dann merken
    zu_frueh = []
    for k in karten if not bedienung else []:              # GeoGebra-Bedienseite: Befehl erst nennen, dann ausprobieren
        if k.get('art') in ('sicherung', 'gruppencheck', 'teampunkte'):
            continue
        for art, b in [(a, b) for kid, a, b, frei in bloecke if kid == k.get('id') and not frei]:
            if art in ('demo', 'beispiel', 'aufdecken', 'hunderterfeld', 'bruchstreifen') or (art == 'aufgabe' and b.get('form') != 'notiz'):
                break
            if art == 'merk' and not b.get('nach') and not re.search(r'vorsicht|achtung', _ls_ohne_html(b.get('titel')), re.I):
                zu_frueh.append(_ls_ohne_html(k.get('kurz') or k.get('titel') or k.get('id')))
                break
    if zu_frueh:
        hinweis('MERKVOR', 'Merkkasten steht vor der ersten Erkundung der Karte (%s) – erst entdecken lassen, dann festhalten (TEIL 2.12)'
                % ', '.join(zu_frueh))
    # Umweg ohne Aufgabe: Er kann nach dem Lösungsweg Pflicht werden (Seiten-Kern v24)
    leer = [_ls_ohne_html(b.get('titel')) or kid for kid, art, b, frei in bloecke
            if art == 'umweg' and '"art": "aufgabe"' not in json.dumps(b, ensure_ascii=False)]
    if leer and not bedienung:
        hinweis('UMWEG', 'Umweg ohne Aufgabe (%s) – er kann Pflicht werden, dann zeigt erst eine gelöste Aufgabe, dass er geholfen hat '
                         '(TEIL 5.3)' % ', '.join(leer[:4]))
    # Vermutungen auflösen
    ids = set(b.get('id') for _, b, _, _ in aufgaben if b.get('form') == 'notiz')
    geloest = set()
    for karte, art, b, _ in bloecke:
        if art != 'vermutung':
            continue
        geloest.add(b.get('zu'))
        if b.get('zu') not in ids:
            fehler('LS', 'Karte %s: Block vermutung mit zu:\'%s\' – es gibt keine Aufgabe form \'notiz\' mit dieser id' % (karte, b.get('zu')))
        if b.get('nach') and b.get('nach') not in [x.get('id') for _, x, _, _ in aufgaben]:
            fehler('LS', 'Karte %s: Block vermutung mit nach:\'%s\' – diese Aufgabe gibt es nicht, die Auflösung erschiene nie' % (karte, b.get('nach')))
        if b.get('nach') and b.get('nach') in ids:
            fehler('LS', 'Karte %s: Block vermutung mit nach:\'%s\' – das ist eine Notiz, die niemand prüft; die Auflösung erschiene nie '
                         '(TEIL 2.12)' % (karte, b.get('nach')))
        if not _ls_ohne_html(b.get('html')):
            fehler('LS', 'Karte %s: Block vermutung ohne html – die Auflösung fehlt (TEIL 2.12)' % karte)
    offen = [b.get('id') or '?' for _, b, _, _ in aufgaben if b.get('form') == 'notiz' and b.get('id') not in geloest and
             re.search(r'vermut', _ls_ohne_html(str(b.get('titel') or '') + ' ' + str(b.get('frage') or '')), re.I)]
    if offen:
        hinweis('VERMUTUNG', 'Vermutung %s wird nicht aufgelöst – Block { art:\'vermutung\', zu:\'…\', html:\'…\' } dort, wo die SuS die '
                             'Antwort gefunden haben (TEIL 2.12)' % ', '.join(offen))


def _erklaeren_pruefen(D, meta, aufgaben, bloecke, hinweis, bedienung=False):
    """Lernseiten erklären verständlich (TEIL 2.12, 2b): BEISPIEL, KURZAUFTRAG, WORUM, REIHENFOLGE – alles Hinweise."""
    karten = D.get('karten') or []

    def namen(l):
        return ', '.join(str(x) for x in l[:6]) + (' …' if len(l) > 6 else '')
    # Vorgemachtes Beispiel: auf derselben Karte (die Erkundung davor darf rechnen) oder auf einer Karte davor.
    # Beispiele in Umweg, Abkürzung und Profi-Material zählen nicht: Die sieht nicht jedes Kind.
    # Nur Rechenfächer: Zahlenlücken in Biologie („Das Herz hat [4] Kammern“) sind keine Verfahren.
    if not bedienung and re.match(r'mathe|physik|chemie|informatik', meta.get('fach', '').strip().lower()):
        mit = set(kid for kid, art, _, frei in bloecke if art == 'beispiel' and not frei)
        gesehen, ohne, rechnet = False, [], False
        for k in karten:
            gesehen = gesehen or k.get('id') in mit
            if re.search(r'rückblick|wiederholung|fit bleiben', _ls_ohne_html('%s %s' % (k.get('titel') or '', k.get('kurz') or '')), re.I):
                continue
            if any(kid == k.get('id') and not frei and (_rechenaufgabe(b, b.get('form')) or b.get('form') in ('dreisatz', 'nullstellen', 'raster'))
                   for kid, b, frei, _ in aufgaben):
                rechnet = True
                if not gesehen:
                    ohne.append(_ls_ohne_html(k.get('kurz') or k.get('titel') or k.get('id')))
        if rechnet and not mit:
            hinweis('BEISPIEL', 'Lernseite mit Rechenaufgaben, aber ohne vorgemachtes Beispiel (Block beispiel) – zu jedem neuen Verfahren '
                                'eins mit anderen Zahlen, nach der Erkundung und vor dem selbstständigen Rechnen (TEIL 2.12, 2b)')
        elif ohne:
            hinweis('BEISPIEL', 'Rechenaufgabe, bevor ein vorgemachtes Beispiel stand (Karte %s) – Block beispiel mit anderen Zahlen auf '
                                'dieselbe Karte oder davor (TEIL 2.12, 2b)' % namen(ohne))
    kurz = []
    for _, b, _, _ in aufgaben:
        worte = _ls_ohne_html(re.sub(r'<svg.*?</svg>', ' ', str(b.get('frage') or ''), flags=re.S)).split()
        if len(worte) <= 3 and not re.search(r'\\\(|\d', ' '.join(worte)):      # „Löse x² = 81.“ als Formel nennt Gegebenes und Gesuchtes
            kurz.append('%s „%s“' % (b.get('id') or '?', ' '.join(worte)))
    if kurz:
        hinweis('KURZAUFTRAG', '%d Aufgabe(n) mit höchstens drei Wörtern in frage (%s) – vollständig sagen, was gegeben und was gesucht ist '
                               '(TEIL 2.12, 2b)' % (len(kurz), namen(kurz)))
    if karten and not any(kid == karten[0].get('id') and art == 'info' and not frei for kid, art, _, frei in bloecke):
        hinweis('WORUM', 'erste Karte ohne info-Kasten „Worum geht es heute?“ – Thema, Nutzen und nötiges Vorwissen (TEIL 2.12, 2b)')
    folge = [b.get('id') or '?' for _, b, _, _ in aufgaben if b.get('form') == 'reihenfolge']
    if folge:
        hinweis('REIHENFOLGE', 'Reihenfolge-Aufgabe zur Sichtprüfung (%s): Ist wirklich nur eine Reihenfolge fachlich richtig? Sonst andere '
                               'Form wählen (TEIL 2.12, 2b)' % namen(folge))


# Trennpunkt zwischen Lücken (TEIL 7.1): „Zinsen: [[0]] € · Preis: [[1]] €“ liest sich wie ein Malzeichen.
_TP_PUNKT = re.compile(r'(?:\s|&nbsp;)·(?:\s|&nbsp;|$)')
_TP_ZEILE = re.compile(r'<br\s*/?>|</(?:p|li|div|td|h\d)>|\n')
_TP_ANFANG = re.compile(                                # so beginnt eine neue Angabe, kein Faktor
    r"\(?(?:\d+|[a-h])\)\s+[\w(€$-]|\d+:\s"            # (2) …, b) …, 3: …
    r"|\d+(?:[.,]\d+)?\s*%\s*(?:=|[A-Za-zÄÖÜäöüß]{2,})"  # 7 % = …, 35 % von …
    r"|[A-Za-z]\w{0,3}\([^)]*\)\s*="                    # f(0) =
    r"|[A-Z]\w{0,2}\([^)]*\|")                           # T( … | … )
_TP_WORT = re.compile(r'(?!(?:sin|cos|tan|log)\b)[A-Za-zÄÖÜäöüß]{3,}')


def _trennpunkte(text):
    """Zeilen eines Lückentexts, in denen „·“ nach einem Feld zwei Angaben trennt. Ein Malpunkt ([[0]] · x) zählt nicht."""
    out = []
    for zeile in _TP_ZEILE.split(str(text or '')):
        roh = re.sub(r'<[^>]+>|\\[()]|[{}\\]', '', zeile).replace('&nbsp;', ' ')
        teile = [x.strip() for x in _TP_PUNKT.split(roh)]
        for li, re_ in zip(teile, teile[1:]):
            m = re.search(r'\[\[\d+\]\]((?:(?!\[\[)[^\d=:+−→])*)$', li)      # nach dem Feld nur noch Einheit oder Klammer
            if not m:
                continue
            if (_TP_ANFANG.match(re_) or (_TP_WORT.match(re_) and '[[' in re_)
                    or (re.match(r'[A-Za-z]\w{0,3}\s*=', re_) and '=' in li)
                    or (re.match(r'\[\[\d+\]\]\s+[A-Za-zÄÖÜäöüß]{3,}', re_) and re.search(r'[A-Za-z€%]', m.group(1)))):
                out.append(re.sub(r'\s+', ' ', roh).strip())
                break
    return out


def _trennpunkt_pruefen(D, fehler):
    """Alle Lückentexte des Datenblocks, auch in der en-Fassung (dort ohne form)."""
    funde = []

    def lauf(x):
        if isinstance(x, dict):
            if isinstance(x.get('text'), str) and '[[' in x['text']:
                funde.extend(z for z in _trennpunkte(x['text']) if z not in funde)
            for v in x.values():
                lauf(v)
        elif isinstance(x, list):
            for v in x:
                lauf(v)
    lauf(D)
    if funde:
        fehler('TRENNPUNKT', '%d Lückentext-Zeile(n) trennen Angaben mit „·“ – sieht aus wie ein Malzeichen; jede Angabe bekommt mit '
                             '<br> eine eigene Zeile (TEIL 7.1): %s' % (len(funde), ' / '.join('„%s“' % z[:70] for z in funde[:3])))


def _alttext_pruefen(D, h, hinweis):
    """Seiten-Kern v13 (TEIL 7.11): Textalternativen zu Abbildungen und Modellen eines Baukasten-Datenblocks."""
    vorlagen = dict(re.findall(r'<template[^>]*\bid="([^"]+)"[^>]*>(.*?)</template>', h, re.S))
    funde = []

    def geh(x, wo):
        if isinstance(x, list):
            for y in x:
                geh(y, wo)
            return
        if not isinstance(x, dict):
            return
        art = x.get('art')
        name = x.get('id') or x.get('vorlage') or x.get('titel') or ('Abbildung auf Karte %s' % wo)
        name = _ls_ohne_html(name)[:40]
        if art == 'demo' and not str(x.get('beschreibung') or '').strip():
            funde.append('demo „%s“ ohne beschreibung' % name)
        if art == 'bild':
            svg = x.get('svg') or vorlagen.get(x.get('vorlage') or '', '')
            gelabelt = re.search(r'<(?:svg|img)\b[^>]*\b(?:aria-label|alt)="[^"]+"', svg or '') or \
                re.search(r'<svg\b[^>]*>\s*<title>', svg or '')
            if not str(x.get('alt') or '').strip() and not gelabelt:
                funde.append('bild „%s“ ohne alt' % name)
            # Beschriftungen = Wörter (keine Skalenzahlen, keine einzelnen Buchstaben wie Achsen- oder Punktnamen)
            worte = [w for w in re.findall(r'<text\b[^>]*>([^<]*)</text>', svg or '')
                     if len(re.sub(r'[^A-Za-zÄÖÜäöüß]', '', w)) >= 3]
            if len(worte) >= 5 and not x.get('textfassung'):
                funde.append('beschriftete Abbildung „%s“ ohne textfassung' % name)
        for k, v in x.items():
            if k != 'en' and isinstance(v, (list, dict)):
                geh(v, wo)
    for k in D.get('karten') or []:
        geh(k, k.get('id') or '?')
    geh((D.get('ueberblick') or {}).get('bloecke'), 'Überblick')
    if funde:
        hinweis('ALTTEXT', '%s – Textalternative ergänzen: bild mit alt:\'ein Satz\' (bei Beschriftungen auch '
                           'textfassung:[…]), demo mit beschreibung:\'ein Satz\' (TEIL 7.11)'
                % ('; '.join(funde[:4]) + (' …' if len(funde) > 4 else '')))


# Formen, deren Antworten gemischt erscheinen – der Lösungsweg darf sich nicht auf die Reihenfolge berufen (TEIL 5.3)
GEMISCHT = ('mc', 'wahl', 'mehrfach', 'wf', 'paare', 'kategorien', 'zuordnen')
POSITION_WORT = re.compile(r'\b(?:erste|zweite|dritte|vierte|fünfte|letzte)[rsnm]?\s+(?:und\s+\w+\s+)?(?:Aussage|Antwort|Option|Möglichkeit|Zeile)|'
                           r'\b(?:Aussage|Antwort|Option)\s+(?:[1-9]|[A-E])\b|^\s*(?:wahr|falsch|stimmt)\b[^.]{0,60},\s*(?:wahr|falsch|stimmt)\b', re.I)


def _aufgaben_pruefen(aufgaben, meta, pfad, fehler, hinweis, k='LS'):
    """Aufgaben (karte, block, frei, check) eines Baukasten-Datenblocks: Formen, ids, Lösungen, Tipps, Kennzeichnung."""
    ober = meta.get('klasse') in ('EF', 'Q1', 'Q2')
    kl = meta.get('klasse', '')
    thema_txt = ' '.join([meta.get('oberthema', ''), meta.get('thema', ''), pfad]).lower()
    bruch = kl.isdigit() and 5 <= int(kl) <= 10 and re.search(r'br[uü]ch', thema_txt)
    ohne_tipp = 0
    ohne_fehler = 0
    n_geraet = 0
    mc_ohne, position, gleich, davor = [], [], [], None
    ohne_neu, weg_loesung = [], []
    einzel_ohne = []
    for karte, b, frei, check in aufgaben:
        fo, aid = b.get('form'), b.get('id') or '?'
        wo = 'Aufgabe %s (Karte %s)' % (aid, karte)
        if fo not in LS_FORMEN:
            fehler(k, '%s: unbekannte form:\'%s\'' % (wo, fo))
            continue
        if not _ls_ohne_html(b.get('frage')) and fo not in ('memory',):
            hinweis(k, '%s ohne frage – jede Aufgabe ist vollständig formuliert (TEIL 3.5)' % wo)
        if ober and not b.get('tags'):
            fehler('KENNZ', '%s: Oberstufe ohne tags:[Hilfsmittel, Lösungsart] (TEIL 3.2)' % wo)
        pruefbar = fo not in ('memory', 'selbst', 'notiz', 'langtext') and not (fo == 'regler' and not b.get('soll'))
        if pruefbar and not b.get('tipps') and not b.get('weg'):
            ohne_tipp += 1
        bm = dict(b)
        if isinstance(b.get('_probe'), dict):            # Übung: gen liefert Felder (auch fehler), erste Probe zählt
            bm.update(b['_probe'])
        _typfehler_pruefen(bm, fo, wo, k, fehler, hinweis)
        _loesbar_pruefen(b, fo, wo, fehler, hinweis)
        if b.get('neueAufgabe') is not None:              # Seiten-Kern v24, TEIL 5.3
            if b['neueAufgabe'] != '[Funktion]':
                fehler(k, '%s: neueAufgabe ist eine Funktion: function(z){ return { frage, soll, … }; } (TEIL 5.3)' % wo)
            elif b.get('_neuFehler'):
                fehler(k, '%s: neueAufgabe %s (TEIL 5.3)' % (wo, b['_neuFehler']))
            else:
                if (b.get('_neuArten') or 0) < 5:
                    hinweis(k, '%s: neueAufgabe liefert nur %d verschiedene Aufgaben – mehr Auswahl anlegen (TEIL 5.3)' % (wo, b.get('_neuArten') or 0))
                _loesbar_pruefen(dict(b, _proben=[dict({'weg': None}, **x) for x in b.get('_neuProben') or []]), fo, wo + ', neueAufgabe', fehler, hinweis)
                if b.get('fehler') and not any('fehler' in x for x in b.get('_neuProben') or []):
                    hinweis(k, '%s: neueAufgabe ohne fehler – die Rückmeldungen gehören noch zu den alten Zahlen (TEIL 5.3)' % wo)
            if fo == 'zahl' and _weg_nennt_loesung(b):
                weg_loesung.append(aid)
        elif _rechenaufgabe(bm, fo) and bm.get('weg') and not check and b.get('gen') is None:
            ohne_neu.append(aid)
        if _rechenaufgabe(bm, fo) and not bm.get('fehler'):
            ohne_fehler += 1
        if fo in ('mc', 'wahl'):
            n_ok = len([o for o in b.get('optionen') or [] if o.get('ok')])
            if n_ok != 1:
                fehler(k, '%s: mc braucht genau eine Option mit ok:true (gefunden %d) – mehrere: form \'mehrfach\'' % (wo, n_ok))
            belegt = [e.get('soll') for e in b.get('fehler') or [] if isinstance(e, dict)]
            if any(not o.get('ok') and o.get('t') not in belegt for o in b.get('optionen') or []):
                mc_ohne.append(aid)
            if len(b.get('optionen') or []) < 3:
                hinweis(k, '%s: mc mit weniger als drei Optionen' % wo)
        teile = {'wf': 'aussagen', 'kategorien': 'elemente', 'zuordnen': 'elemente', 'mehrfach': 'optionen', 'paare': 'paare'}.get(fo)
        if teile:                                          # Seiten-Kern v20: Rückmeldung je falschem Teil
            l = b.get(teile) or []
            if any(not _ls_ohne_html((x[2] if len(x) > 2 else '') if isinstance(x, list) else x.get('text') if isinstance(x, dict) else '') for x in l):
                einzel_ohne.append(aid)
        if fo in GEMISCHT and b.get('mischen') is not False and POSITION_WORT.search(_ls_ohne_html(b.get('weg'))):
            position.append(aid)
        wert = _zahlwert(b.get('soll')) if fo == 'zahl' and not b.get('gen') else None
        if wert is not None and wert == davor:
            gleich.append(aid)
        davor = wert
        if fo == 'geraet':                                # Seiten-Kern v14, TEIL 4.9: nur wenn es passt
            n_geraet += 1
            g = b.get('geraet')
            if g not in LS_GERAETE:
                fehler('GERAET', '%s: geraet:\'%s\' ist auf Lernseiten und Übungen nicht freigegeben – erlaubt: %s; Kurs, Pfeil, '
                                 'Fangspiel, Hebel, Prismen usw. bleiben in Storys (TEIL 4.9)' % (wo, g, ', '.join(LS_GERAETE)))
            elif g == 'karten' and not any(o.get('ok') for o in b.get('blatt') or []):
                fehler('GERAET', '%s: karten ohne Karte mit ok:true' % wo)
            elif g != 'karten' and b.get('soll') in (None, '', []):
                fehler('GERAET', '%s: geraet:\'%s\' ohne soll' % (wo, g))
            if ober:
                hinweis('GERAET', '%s: Rätselgerät in der Oberstufe – nur, wenn die Bedienung fachlich nötig ist (TEIL 4.9)' % wo)
        if fo == 'mehrfach' and not any(o.get('ok') for o in b.get('optionen') or []):
            fehler(k, '%s: mehrfach ohne richtige Option' % wo)
        if fo == 'wf' and any(not isinstance(x.get('ok'), bool) for x in b.get('aussagen') or []):
            fehler(k, '%s: jede Aussage braucht ok:true oder ok:false' % wo)
        if fo == 'kategorien' or fo == 'zuordnen':
            nk = len(b.get('kategorien') or [])
            if any(not isinstance(e.get('k'), int) or not 0 <= e.get('k') < nk for e in b.get('elemente') or []):
                fehler(k, '%s: Element mit k außerhalb der %d Kategorien' % (wo, nk))
        if fo == 'zahlengerade':
            for pk in b.get('punkte') or []:
                if not isinstance(pk.get('soll'), (int, float)) or not (b.get('von', 0) <= pk['soll'] <= b.get('bis', 0)):
                    fehler(k, 'Aufgabe %s (%s): Punkt %s liegt nicht auf der Zahlengeraden (von … bis)' % (b.get('id'), karte, pk.get('name')))
        if fo == 'netz' and not b.get('bauen') and not (isinstance(b.get('netz'), list) and len(b['netz']) == 6):
            fehler(k, 'Aufgabe %s (%s): netz braucht bauen:true oder netz:[6 Felder]' % (b.get('id'), karte))
        if fo == 'luecken':
            n = len(set(re.findall(r'\[\[(\d+)\]\]', str(b.get('text', '')))))
            if n != len(b.get('felder') or []):
                fehler(k, '%s: %d Lücken [[n]] im Text, aber %d felder' % (wo, n, len(b.get('felder') or [])))
        if fo in ('zahl', 'term', 'text') and b.get('soll') in (None, '', []):
            fehler(k, '%s: soll fehlt' % wo)
        if fo == 'zahl' and isinstance(b.get('soll'), list) and (len(b['soll']) != 2 or not b['soll'][1]):
            fehler(k, '%s: soll als Bruch [Zähler, Nenner] mit Nenner ≠ 0' % wo)
        if fo == 'nullstellen':
            ns = b.get('soll')
            if not isinstance(ns, list):
                fehler(k, "%s: nullstellen braucht soll als Liste, z. B. [-1, 0, [7,2]] ([] = keine Nullstelle)" % wo)
            else:
                if b.get('felder') and int(b['felder']) < len(ns):
                    fehler(k, '%s: nullstellen mit weniger felder als Nullstellen in soll' % wo)
                werte = [x[0] / x[1] if isinstance(x, list) and len(x) == 2 and x[1] else x for x in ns]
                if any(not isinstance(x, (int, float)) for x in werte):
                    fehler(k, '%s: nullstellen – jeder Wert in soll ist eine Zahl oder ein Bruch [Zähler, Nenner]' % wo)
                elif len(set(round(x, 9) for x in werte)) != len(werte):
                    fehler(k, '%s: nullstellen – ein Wert steht doppelt in soll (doppelte Nullstelle nur einmal)' % wo)
        if fo == 'primfaktoren':
            n, soll, basen = b.get('n'), b.get('soll'), b.get('basen') or [2, 3, 5, 7, 11, 13]
            if not isinstance(n, int) or not isinstance(soll, dict) or not soll:
                fehler(k, "%s: primfaktoren braucht n (ganze Zahl) und soll, z. B. { 2:2, 3:1, 5:1 }" % wo)
            else:
                prod = 1
                for q, e in soll.items():
                    if int(q) not in basen:
                        fehler(k, '%s: primfaktoren – %s steht nicht in basen, dafür gibt es kein Feld' % (wo, q))
                    prod *= int(q) ** int(e)
                if prod != n:
                    fehler(k, '%s: primfaktoren – soll ergibt %d, nicht n = %d' % (wo, prod, n))
        if fo == 'menge' and not (isinstance(b.get('soll'), list) and b['soll'] and all(isinstance(x, (int, float)) for x in b['soll'])):
            fehler(k, 'Aufgabe %s (%s): menge braucht soll als Liste von Zahlen' % (b.get('id'), karte))
        if fo == 'teilerbau' and not (isinstance(b.get('zahl'), int) and 2 <= b['zahl'] <= 100000):
            fehler(k, 'Aufgabe %s (%s): teilerbau braucht zahl (ganze Zahl ab 2)' % (b.get('id'), karte))
        if fo == 'faktorbaum':
            n = b.get('n')
            if not isinstance(n, int) or n < 4 or all(n % d for d in range(2, int(n ** 0.5) + 1)):
                fehler(k, '%s: faktorbaum braucht n als zusammengesetzte Zahl (keine Primzahl), z. B. 60' % wo)
        if fo == 'langtext':
            erw = b.get('erwartung') or []
            mit_ki = b.get('korrektur') is not False
            if b.get('korrektur') is False and str(pfad).endswith('_sw.html'):
                fehler(k, '%s: korrektur:false in einer Schreibwerkstatt – dort gehört die KI-Korrektur immer dazu (TEIL 2.17)' % wo)
            if mit_ki and not str(pfad).endswith('_sw.html'):
                hinweis('LTKI', '%s: langtext ohne korrektur:false – KI-Korrektur nur, wenn ausdrücklich gewünscht (TEIL 0 Nr. 47)' % wo)
            if mit_ki and len(erw) < 2:
                fehler(k, '%s: langtext mit KI-Korrektur braucht erwartung:[…] mit mindestens 2 Punkten (Erwartungshorizont, TEIL 4.8)' % wo)
            if b.get('check') is not None and not (isinstance(b['check'], list) and len(b['check']) >= 2 and all(isinstance(x, str) and x.strip() for x in b['check'])):
                fehler(k, '%s: langtext check ist die Selbstcheck-Liste – mindestens 2 kurze Texte (TEIL 4.8)' % wo)
            if not _ls_ohne_html(b.get('muster')):
                fehler(k, '%s: langtext ohne muster (Musterlösung in Schülersprache, TEIL 4.8)' % wo)
            if b.get('min') is not None and (not isinstance(b.get('min'), (int, float)) or b['min'] < 10):
                hinweis(k, '%s: langtext min ist die Mindestzahl Wörter – unter 10 lohnt kein Langtext (TEIL 4.8)' % wo)
        if fo == 'dreisatz':
            if b.get('zuordnung') not in ('prop', 'anti'):
                fehler(k, "%s: dreisatz braucht zuordnung:'prop' oder 'anti'" % wo)
            if 1 not in (b.get('zwischen') or [1]):
                hinweis(k, '%s: dreisatz ohne Zwischenzahl 1 – „über die 1 geht es immer“ (TEIL 2.13)' % wo)
        if fo == 'reihenfolge' and len(b.get('elemente') or []) < 3:
            hinweis(k, '%s: reihenfolge mit weniger als drei Elementen' % wo)
        if fo == 'hotspot' and not any(p.get('ok') for p in b.get('punkte') or []):
            fehler(k, '%s: hotspot ohne richtige Stelle (ok:true)' % wo)
        if fo == 'punkte' and not b.get('soll'):
            fehler(k, '%s: punkte ohne soll' % wo)
        if bruch and fo == 'zahl' and not b.get('eingabe') and isinstance(b.get('soll'), list) and b['soll'][1] not in (1, -1):
            hinweis('FTBRUCH', '%s: Bruch als Antwort ohne eingabe:\'getrennt\'|\'gemischt\'|\'formel\' (TEIL 4.7)' % wo)
        if bruch and fo in ('luecken', 'tabelle'):
            felder = b.get('felder') or [z for zeile in b.get('zeilen') or [] for z in zeile if isinstance(z, dict)]
            if any(isinstance(x.get('soll'), list) and not x.get('eingabe') for x in felder):
                hinweis('FTBRUCH', '%s: Bruch-Feld ohne eingabe (TEIL 4.7)' % wo)
    if ohne_neu:
        hinweis('NEUZAHLEN', '%d Rechenaufgabe(n) mit Lösungsweg, aber ohne neueAufgabe (%s) – nach dem Lösungsweg gibt es sonst nur eine '
                             'Pause und dieselben Zahlen (TEIL 5.3)' % (len(ohne_neu), ', '.join(str(x) for x in ohne_neu[:6]) + (' …' if len(ohne_neu) > 6 else '')))
    if weg_loesung:
        hinweis('WEGBEISPIEL', 'Lösungsweg nennt das Ergebnis der Aufgabe (%s) – mit neueAufgabe erklärt er ein Beispiel mit anderen '
                               'Zahlen (TEIL 5.3)' % ', '.join(str(x) for x in weg_loesung[:6]))
    if ohne_tipp:
        hinweis('TIPPS', '%d prüfbare Aufgabe(n) ohne tipps und weg – gestufte Tipps und Lösungsweg (TEIL 5.2, 5.3)' % ohne_tipp)
    def liste(l):
        return ', '.join(str(x) for x in l[:6]) + (' …' if len(l) > 6 else '')
    if mc_ohne:
        hinweis('MCTEXT', '%d Auswahlaufgabe(n) mit falschen Optionen ohne eigene Rückmeldung (%s) – je falscher Option ein '
                          'Eintrag in fehler:[…], der den Denkfehler benennt (TEIL 5.7)' % (len(mc_ohne), liste(mc_ohne)))
    if einzel_ohne:
        hinweis('EINZELTEXT', '%d Aufgabe(n) zum Sortieren, Verbinden oder Beurteilen ohne eigene Rückmeldung je Teil (%s) – text am '
                              'Element, bei paare der dritte Eintrag (TEIL 5.7)' % (len(einzel_ohne), liste(einzel_ohne)))
    if position:
        hinweis('POSITION', 'Lösungsweg nennt Positionen, die Antworten sind aber gemischt (%s) – den Inhalt nennen (TEIL 5.3)' % liste(position))
    if gleich:
        hinweis('WERTGLEICH', 'gleiche Lösung wie in der Aufgabe davor (%s) – Werte variieren (TEIL 4.6)' % liste(gleich))
    if n_geraet > LS_GERAETE_MAX:
        hinweis('GERAET', '%d Rätselgeräte auf der Seite – höchstens %d; sonst die normale Form nehmen (TEIL 4.9)'
                % (n_geraet, LS_GERAETE_MAX))
    if ohne_fehler:
        hinweis('TYPFEHLER', '%d Rechenaufgabe(n) ohne fehler:[…] – je Rechenaufgabe 1–2 typische Fehler mit gezielter '
                             'Rückmeldung anlegen (TEIL 5.7)' % ohne_fehler)


# Lösbarkeit und Rundung (22.12.2026, TEIL 0 Nr. 53, 4.6): fehlende Werte im Aufgabentext, richtig gerundete Antwort zählt
WERT_FEHLT = re.compile(r'\bundefined\b|\bNaN\b|\bInfinity\b|\[object |\[Funktion\]|\$\{')
RUNDUNG_WORT = re.compile(r'\brund(?:e|en|et|ung)?\b|gerundet|nachkommastelle|dezimalstelle|\bstellen? nach dem komma|'
                          r'\bauf (?:ganze|zehntel|hundertstel|tausendstel)|überschlag|überschläg|schätz|ungefähr|näherung|'
                          r'\bca\.|\bcirca\b|\betwa\b|≈|\\approx|ablesen|\blies\b|lesen sie|\bmiss\b|messen', re.I)
RUNDUNG_STELLEN = re.compile(r'\b(eine|einer|zwei|drei|vier|[1-4])\s+(?:nachkomma|dezimal)?stellen?(?:\s+nach dem komma)?|'
                             r'\bauf\s+(?:ein\s+|volle\s+)?(zehntel|hundertstel|tausendstel)\b', re.I)
RUNDUNG_ZAHL = {'eine': 1, 'einer': 1, 'zwei': 2, 'drei': 3, 'vier': 4, 'zehntel': 1, 'hundertstel': 2, 'tausendstel': 3}


def _zahlwert(x):
    if isinstance(x, bool):
        return None
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, list) and len(x) == 2 and all(isinstance(y, (int, float)) for y in x) and x[1]:
        return x[0] / x[1]
    return None


def _rundung_befund(frage, loesung, soll, tol, bruch=False):
    """Fehlertext, wenn eine richtig gerundete Antwort falsch gewertet würde oder die Rundung nicht genannt ist – sonst None.
    frage = sichtbarer Aufgabentext, loesung = Lösungsweg, bruch = Antwort darf bzw. soll ein genauer Bruch sein."""
    w = _zahlwert(soll)
    if w is None or w == int(w):
        return None
    grenze = tol if isinstance(tol, (int, float)) and not isinstance(tol, bool) else 1e-9 * max(1, abs(w))
    grenze += 1e-9 * max(1, abs(w))
    krumm = abs(float('%.5g' % w) - w) > 1e-9 * abs(w) and abs(round(w, 3) - w) > 1e-9 * max(1, abs(w))   # mehr als fünf Ziffern und drei Stellen
    genannt = RUNDUNG_WORT.search(frage)
    st = [x for x in RUNDUNG_STELLEN.finditer(frage) if re.search('stelle', x.group(0), re.I) or RUNDUNG_WORT.search(x.group(0))] if genannt else []
    if len(st) == 1 and not re.search(r'\b(?:eine|zwei|drei|vier|\d)\s+(?:bzw\.|und|oder)\s+(?:eine|zwei|drei|vier|\d)\b', frage):   # mehrere Angaben: nicht eindeutig
        x = (st[0].group(1) or st[0].group(2)).lower()
        n = RUNDUNG_ZAHL.get(x) or int(x)
        if abs(round(w, n) - w) > grenze:
            return ('gerundet auf %d Nachkommastelle(n) ist %s, die Prüfung wertet das als falsch – tol mindestens %s setzen'
                    % (n, ('%.*f' % (n, w)).replace('.', ','), ('%g' % (0.5 * 10 ** -n)).replace('.', ',')))
        return None
    if krumm and not bruch and not genannt:
        return 'Ergebnis geht nicht auf (%s…), aber die Aufgabe nennt keine Rundung – „Runde auf … Nachkommastellen“ und tol ergänzen' \
               % ('%.5f' % w).replace('.', ',')
    if krumm and not bruch and (tol is None or tol < 1e-6):
        return 'Ergebnis geht nicht auf, aber tol fehlt – jede gerundete Antwort gilt als falsch'
    if not genannt and not bruch and re.search(r'≈|\\approx|gerundet', loesung):
        return 'der Lösungsweg rundet (≈), aber die Aufgabe sagt nicht, auf wie viele Nachkommastellen'
    return None


def _loesbar_pruefen(b, fo, wo, fehler, hinweis):
    """Fehlende Werte und Rundung einer Baukasten-Aufgabe; bei „Neue Zahlen“ alle 25 Proben von gen."""
    wert_gemeldet = rund_gemeldet = False
    for probe in (b.get('_proben') or [{}]):
        a = dict(b)
        a.update(probe)
        felder = [(None, a)] if fo == 'zahl' else \
                 [(i, f) for i, f in enumerate(a.get('felder') or [])] if fo == 'luecken' else \
                 [(i, f) for i, f in enumerate(z for zeile in a.get('zeilen') or [] for z in zeile if isinstance(z, dict))] if fo == 'tabelle' else []
        texte = ' '.join(json.dumps(a.get(x), ensure_ascii=False) for x in ('frage', 'text', 'vor', 'nach', 'label', 'kopf', 'zeilen')
                         if a.get(x) not in (None, '[Funktion]'))
        roh = html.unescape(re.sub(r'<[^>]+>', ' ', texte)).replace('\\\\', '\\')
        if WERT_FEHLT.search(roh) and not wert_gemeldet:
            wert_gemeldet = True
            fehler('WERTE', '%s: im Aufgabentext fehlt ein Wert („%s“) – so ist die Aufgabe nicht lösbar (TEIL 0 Nr. 53)'
                   % (wo, WERT_FEHLT.search(roh).group(0)))
        if rund_gemeldet:
            continue
        loesung = html.unescape(json.dumps([a.get('weg'), a.get('muster')], ensure_ascii=False))
        for i, f in felder:
            if i is not None and not _zahlfeld(f):
                continue
            genau = bool(f.get('eingabe') and f.get('eingabe') != 'feld') or \
                bool(re.search(r'bruch|brüche|anteil|gekürzt' if isinstance(f.get('soll'), list) else r'\bbruch\b|\bbrüche\b', roh, re.I))
            m = _rundung_befund(roh, loesung if fo == 'zahl' else '', f.get('soll'), f.get('tol'), genau)
            if m:
                rund_gemeldet = True
                fehler('RUNDUNG', '%s%s: %s (TEIL 4.6)' % (wo, '' if i is None else ', Feld %d' % i, m))
                break


# Seiten-Kern v12 (18.12.2026): Rückmeldung auf typische Fehler – fehler:[{ soll, text }] je Aufgabe (TEIL 5.7)
TYPFEHLER_FORMEN = ('zahl', 'term', 'text', 'luecken', 'tabelle', 'mc', 'wahl', 'punkte')


def _zahlfeld(f):
    """Feld einer luecken-/tabelle-Aufgabe, in das eine Zahl gerechnet wird."""
    if not isinstance(f, dict) or f.get('optionen') or f.get('art') in ('text', 'auswahl', 'haken'):
        return False
    return f.get('art') in ('zahl', 'ft') or isinstance(f.get('soll'), (int, float, list))


def _weg_nennt_loesung(b):
    """Steht das Ergebnis (soll) als eigene Zahl im Lösungsweg? Einstellige Ergebnisse sind zu oft Zufall und zählen nicht."""
    w = _zahlwert(b.get('soll'))
    if w is None or abs(w) < 10:
        return False
    s = ('%g' % round(w, 6)).replace('.', ',')
    return bool(re.search(r'(?<![\d,.])%s(?![\d]|,\d)' % re.escape(s), _ls_ohne_html(b.get('weg')).replace('{,}', ',')))


def _rechenaufgabe(b, fo):
    """Rechenaufgabe im Sinne von TEIL 5.7: zahl, term oder Lücken/Tabelle mit Zahlenfeldern."""
    if fo in ('zahl', 'term'):
        return True
    if fo == 'luecken':
        return any(_zahlfeld(f) for f in b.get('felder') or [])
    if fo == 'tabelle':
        return any(_zahlfeld(z) for zeile in b.get('zeilen') or [] for z in zeile)
    return False


def _typfehler_pruefen(b, fo, wo, k, fehler, hinweis):
    fl = b.get('fehler')
    if fl is None:
        return
    if not isinstance(fl, list) or not all(isinstance(e, dict) and 'soll' in e and _ls_ohne_html(e.get('text')) for e in fl):
        fehler(k, "%s: fehler ist eine Liste [{ soll, text }] – soll = typische falsche Antwort, text = Rückmeldung (TEIL 5.7)" % wo)
        return
    if fo not in TYPFEHLER_FORMEN:
        hinweis(k, '%s: fehler wirkt nur bei zahl, term, text, luecken, tabelle, mc und punkte – hier ohne Wirkung' % wo)
        return
    for e in fl:
        s = e.get('soll')
        if fo in ('zahl', 'text') and (s == b.get('soll') or (isinstance(b.get('soll'), list) and fo == 'text' and s in b['soll'])):
            fehler(k, '%s: fehler-Eintrag mit der richtigen Lösung als soll – er greift nie' % wo)
        w = _zahlwert(s) if fo == 'zahl' and not b.get('eingabe') else None
        if w is not None and not e.get('tol') and not b.get('tol') and abs(round(w, 4) - w) > 1e-9 * max(1, abs(w)):
            hinweis(k, '%s: fehler-Eintrag mit krummem soll ohne tol – gerundet eingetippt greift er nicht (TEIL 5.7)' % wo)
        if fo == 'punkte' and (not isinstance(s, list) or len(s) != 2 or s in (b.get('soll') or [])):
            fehler(k, '%s: fehler-Eintrag bei punkte – soll ist ein falscher Punkt [x, y]' % wo)
        if fo in ('mc', 'wahl'):
            texte = [o.get('t') for o in b.get('optionen') or []]
            if s not in texte:
                fehler(k, '%s: fehler-Eintrag – soll ist bei mc der Text einer Option, genau wie in t' % wo)
            elif any(o.get('ok') and o.get('t') == s for o in b.get('optionen') or []):
                fehler(k, '%s: fehler-Eintrag nennt die richtige Option' % wo)
        if fo in ('luecken', 'tabelle') and 'feld' in e:
            n = len(b.get('felder') or []) if fo == 'luecken' else \
                len([z for zeile in b.get('zeilen') or [] for z in zeile if isinstance(z, dict)])
            if not isinstance(e['feld'], int) or not 0 <= e['feld'] < n:
                fehler(k, '%s: fehler-Eintrag mit feld:%s – es gibt die Felder 0 bis %d' % (wo, e['feld'], n - 1))


def _weiter_pruefen(D, kids, pfad, fehler, hinweis, var):
    wt = D.get('weiter')
    if wt:
        if wt.get('karte') and wt.get('karte') not in kids:
            fehler('WEITER', '%s.weiter zeigt auf unbekannte Karte %s' % (var, wt.get('karte')))
        elif wt.get('href'):
            ziel = wt['href'].split('#')[0].split('?')[0]
            if not re.match(r'https?://', ziel) and not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(pfad)), ziel)):
                hinweis('WEITER', '%s.weiter: Datei %s nicht im selben Ordner (online vorhanden?)' % (var, ziel))
        elif not wt.get('karte'):
            fehler('WEITER', '%s.weiter ohne href oder karte – ohne echtes Ziel weglassen (TEIL 3.3)' % var)


SPRUNG_LINK = re.compile(r'''["']([^"'<>#?\n]*\.html)(?:\?[^"'<>#\n]*)?#([^"'<>\s\\]+)\\?["']''')
WEBSEITE = 'https://SCHUL-WEBSITE/'


def _version_ab(h, marke, ab):
    """True, wenn der Baustein mit dieser Marke mindestens Fassung ab hat; None, wenn er fehlt."""
    m = re.search(re.escape(marke) + r'\s+\(v(\d+)', h)
    return int(m.group(1)) >= ab if m else None


def _sprung_pruefen(h, pfad, fehler, hinweis):
    """Links seite.html#ziel (TEIL 3.3): Karte, Karte:Stufe, aufg-<id>, in _sfs auch data-step/data-id, in Lernwelten die Stufe."""
    ordner = os.path.dirname(os.path.abspath(pfad))
    for datei, ziel in sorted(set(SPRUNG_LINK.findall(re.sub(r'<!--.*?-->', ' ', h, flags=re.S)))):
        datei, ziel = urllib.parse.unquote(datei), urllib.parse.unquote(ziel)
        if datei.startswith(WEBSEITE):
            teile = ordner.replace(os.sep, '/').rsplit('/seiten/', 1)
            if len(teile) < 2:
                continue
            p = os.path.join(teile[0], 'seiten', datei[len(WEBSEITE):])
        elif re.match(r'[a-z]+:|//', datei):
            continue
        else:
            p = os.path.join(ordner, datei)
        if not os.path.isfile(p):
            continue                                       # Seite nur online: hier nicht prüfbar
        z = re.sub(r'<!--.*?-->|/\*.*?\*/', ' ', io.open(p, encoding='utf-8').read(), flags=re.S)
        roh = io.open(p, encoding='utf-8').read()
        kern = _version_ab(roh, SKERN_MARKE, 21)
        kennung = re.sub(r'^aufg-', '', ziel) if kern is not None else ziel
        stufe = re.match(r'(.+):([^:]+)$', kennung) if kern is not None else None
        if stufe:
            kennung = stufe.group(1)
        k = re.escape(kennung)
        da = re.search(r'''(?:\bid|["']id["']|data-step|data-id)\s*[:=]\s*\\?["']%s\\?["']''' % k, z)
        if not da and re.match(r'(?:ue-(?:ueberblick|auswertung)|sw-(?:ueberblick|mappe))$', kennung) and kern is not None:
            da = True                                      # feste Karten der Engines
        if not da and ziel.startswith('aufg-') and re.match(r'a\d+$', kennung):
            hinweis('SPRUNG', 'Link %s#%s: Aufgabe ohne eigene id, die Nummer verschiebt sich beim Überarbeiten – '
                              'der Aufgabe dort eine id geben (TEIL 3.3)' % (datei, ziel))
        elif not da:
            fehler('SPRUNG', 'Link %s#%s: Dort gibt es keine Karte oder Aufgabe „%s“ (TEIL 3.3)' % (datei, ziel, kennung))
        elif stufe and stufe.group(2) not in ('g', 'f', 'p'):
            fehler('SPRUNG', 'Link %s#%s: Stufe nur :g, :f oder :p (TEIL 3.3)' % (datei, ziel))
        elif kern is False or _version_ab(roh, SFS_MARKE, 8) is False:
            hinweis('SPRUNG', 'Link %s#%s: Die Zielseite kennt noch keine Sprungziele – dort zuerst die Engine '
                              'aktualisieren' % (datei, ziel))


def _sprache_pruefen(D, h, meta, karten, fehler, hinweis, var):
    if SP_MARKE in h:
        en = D.get('en')
        sprachfach_ls = meta.get('fach', '').strip().lower().startswith(SPRACHFAECHER)
        if not en and sprachfach_ls:
            pass   # Sprachfach: Seite bleibt deutsch, die Engine schaltet ohne SEITE.en selbst ab (TEIL 3.9)
        elif not en:
            pass
        elif len(en.get('karten') or []) != len(karten):
            hinweis('SPRACHE', '%s.en.karten hat %d Einträge, %s.karten %d – jede Karte braucht ihre englischen Texte'
                    % (var, len(en.get('karten') or []), var, len(karten)))
    _kuerzel_pruefen(D, var, fehler)
    _sus_pruefen(D, var, fehler)
    # Sprachmix (seit 19.12.2026): jede Textstelle des Datenblocks in ihrer Sprache – deutsch und englisch angezeigt
    if not meta.get('fach', '').strip().lower().startswith(SPRACHFAECHER):
        sm_melden(sm_daten(D, var), fehler, hinweis)


# ---------------------------------------------------------------- Sprachmix (SPRACHMIX, seit 19.12.2026)
# Auf deutsch angezeigten Seiten darf kein englischer Text stehen und umgekehrt – Aufgaben, Texte, Antworten,
# Rückmeldungen, Tipps, Zwischenschritte und Lösungswege. Geprüft wird jede Textstelle mit ihrer Sollsprache:
# data-sp-Paare, SP('de', 'en'), T('du', 'Sie', 'en') im Skript, Datenblöcke SEITE/UEBUNG/WERKSTATT (deutsche
# Fassung und – wie SPRACHE.mische – die englisch angezeigte, also auch Felder ohne Übersetzung), STORY/STORY.en,
# WELT/GEGEND mit en. Erkennung über Funktionswörter (der, und, ist … / the, and, is …): ein Text gilt als
# falsch, wenn die andere Sprache klar überwiegt; Einzelwörter nur bei Antwortwörtern (wahr/falsch, true/false).
# Namen, Orte, Einheiten und Formeln stören nicht. Stark = FEHLER, schwach = HINWEIS (TEIL 3.9).
SM_DE = set('''der die das den dem des und ist sind nicht ein eine einen einem einer eines mit von zu zum zur auf für
im ins vom beim sich auch wie wird werden wurde hat haben oder aber wenn dann noch nur schon bei aus nach um über unter
zwischen durch dass ich du wir ihr sie euch uns dir dich mir mich kann können kannst muss musst müssen soll sollst wo
wer warum welche welcher welches welchen jede jeder jedes alle kein keine keinen nein ja wahr falsch richtig stimmt
berechne bestimme gib schreibe zeichne begründe beschreibe erkläre ergänze ordne prüfe wähle tippe trage lies
ergebnis aufgabe lösung schritt tipp hinweis weiter zurück immer genau gleich mehr weniger hier dort diese dieser
dieses deine dein deinen deiner seine ihre gibt ob sehr viel viele ganz zwei drei vier fünf zehn hälfte teil'''.split())
SM_EN = set('''the and is are not of to with from for on at this that these those it its be been were has have
would can could should you your we our they their what which who why how each every all no yes true false
correct wrong calculate determine write draw explain describe complete choose tap enter read answer step solution
task hint check next back than then there here into because if or but do does did more less same always exactly
very many much two three four five ten half part give find use first'''.split())
SM_ANTWORT = {'de': {'ja', 'nein', 'wahr', 'falsch', 'richtig', 'stimmt'},
              'en': {'yes', 'no', 'true', 'false', 'correct', 'wrong'}}
# Schlüssel ohne sichtbaren Text (Kennungen, Formen, Dateien, Farben) – werden nicht gelesen
SM_TECHNIK = {'id', 'form', 'typ', 'art', 'bild', 'src', 'farbe', 'icon', 'href', 'ziel', 'karte', 'klasse', 'modus',
              'datei', 'stil', 'layout', 'schluessel', 'basislager', 'kurz', 'vorschau', 'testcode', 'code',
              'codewort', 'sozialform_id', 'szenario', 'bits', 'pflicht', 'voraus', 'gen'}
SM_STR = r"""'(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*"|`(?:[^`\\]|\\.)*`"""


def sm_klartext(t):
    """Sichtbarer Text ohne HTML, MathJax und Platzhalter ${…}."""
    t = re.sub(r'\$\{[^}]*\}', ' ', str(t or ''))
    t = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]|\$\$.*?\$\$|\$[^$\n]{1,80}\$', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|code)\b.*?</\1>', ' ', t, flags=re.S | re.I)
    # bewusst anderssprachig (Zitat im Englischraum, Fachbegriff): <span lang="en">…</span> bzw. lang="de" zählt nicht
    t = re.sub(r'<(\w+)\b[^>]*\blang="(?:en|de)"[^>]*>.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]*>', ' ', t)
    return re.sub(r'&[a-zA-Z]+;|&#\d+;', ' ', t)


def sm_sprache(t):
    """(Punkte deutsch, Punkte englisch, Wörter klein) eines Textes."""
    wl = [x.lower() for x in re.findall(r"[A-Za-zÄÖÜäöüß]+(?:'[a-z]+)?", sm_klartext(t))]
    de = sum(1 for x in wl if x in SM_DE) + 0.5 * sum(1 for x in wl if x not in SM_DE and re.search('[äöüß]', x))
    en = sum(1 for x in wl if x in SM_EN) + sum(1 for x in wl if re.search(r"'(?:s|t|re|ll|ve|m|d)$", x))
    return de, en, wl


def sm_falsch(t, soll):
    """None, 'stark' oder 'schwach': Text t steht nicht in der Sprache soll ('de'/'en')."""
    de, en, wl = sm_sprache(t)
    eigen, fremd = (de, en) if soll == 'de' else (en, de)
    if len(wl) == 1 and wl[0] in SM_ANTWORT['en' if soll == 'de' else 'de']:
        return 'stark'
    if fremd >= 3 and eigen == 0:
        return 'stark'
    if fremd >= 2 and eigen * 3 <= fremd:
        return 'schwach'
    return None


class _SmParser(HTMLParser):
    """Sammelt den Text jedes äußersten data-sp-Elements (teile) und den Text außerhalb von data-sp je
    Absatz (frei; gilt in beiden Sprachen) – ohne head, script, style, code."""
    LEER = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'wbr', 'area', 'col', 'embed', 'param', 'track'}
    ABSATZ = {'p', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'td', 'th', 'label', 'button', 'summary', 'figcaption',
              'option', 'dt', 'dd', 'div', 'section', 'details', 'blockquote', 'caption', 'legend'}

    def __init__(self):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.stapel, self.teile, self.frei, self.attr, self.aus = [], [], [''], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.LEER:
            return
        a = dict(attrs)
        sp = a.get('data-sp')
        sp = sp if sp in ('de', 'en') else None
        try:
            spa = json.loads(a.get('data-sp-attr') or '{}')    # englische Attribute bzw. Text ("#text")
        except ValueError:
            spa = {}
        for k, v in (spa.items() if isinstance(spa, dict) else []):
            self.attr.append(('data-sp-attr %s' % k, 'en', str(v)))
            if k != '#text' and a.get(k):
                self.attr.append(('Attribut %s' % k, 'de', a[k]))
        if '#text' in spa and not sp:
            sp = 'de'                                 # Elementtext ist die deutsche Fassung
        stumm = tag in ('script', 'style', 'code', 'pre', 'textarea', 'head', 'svg', 'math')
        if tag in self.ABSATZ:
            self.frei.append('')
        if sp and not any(s for _, s, _ in self.stapel):
            self.teile.append([sp, ''])
        self.stapel.append((tag, sp, stumm))
        self.aus += stumm

    def handle_endtag(self, tag):
        for i in range(len(self.stapel) - 1, -1, -1):
            if self.stapel[i][0] == tag:
                self.aus -= sum(1 for _, _, st in self.stapel[i:] if st)
                del self.stapel[i:]
                return

    def handle_data(self, d):
        if self.aus:
            return
        if self.teile and any(s for _, s, _ in self.stapel):
            self.teile[-1][1] += d
        else:
            self.frei[-1] += d


def sm_html(h, zweisprachig):
    """[(ort, sprache, text)] aller data-sp-Abschnitte und des Textes außerhalb von data-sp (ohne Kommentare).
    Text außerhalb steht in beiden Sprachen da: auf zweisprachigen Seiten muss er sprachneutral sein (wird für
    beide Sprachen geprüft), auf deutschen Seiten deutsch."""
    p = _SmParser()
    try:
        p.feed(re.sub(r'<!--.*?-->', ' ', h, flags=re.S))
    except Exception:                           # noqa: BLE001
        return []
    r = [('data-sp="%s"' % s, s, re.sub(r'\s+', ' ', t).strip()) for s, t in p.teile if t.strip()] + p.attr
    for t in p.frei:
        t = re.sub(r'\s+', ' ', t).strip()
        if FIGUR_TEXT and FIGUR_TEXT in t:       # Sprechblase der Figur: Einstellung der Lehrkraft, kein Seitentext
            t = t.replace(FIGUR_TEXT, '').strip()
        if t:
            r += ([('Text ohne data-sp (auch englisch angezeigt)', 'en', t), ('Text ohne data-sp (auch deutsch angezeigt)', 'de', t)]
                  if zweisprachig else [('Seitentext', 'de', t)])
    return r


def sm_js_text(lit):
    s = lit[1:-1]
    s = re.sub(r'\\u\{([0-9a-fA-F]{1,6})\}|\\u([0-9a-fA-F]{4})|\\x([0-9a-fA-F]{2})',
               lambda m: chr(int(m.group(1) or m.group(2) or m.group(3), 16)), s)
    return re.sub(r'\\(.)', r'\1', s)


def sm_skript(js):
    """[(ort, sprache, text)] aus SP('de', 'en') und T('du', 'Sie', 'en') im Skript."""
    r = []
    for m in re.finditer(r'(?<![\w.$])SP\s*\(\s*(%s)\s*,\s*(%s)\s*\)' % (SM_STR, SM_STR), js):
        r += [('SP(…) deutsch', 'de', sm_js_text(m.group(1))), ('SP(…) englisch', 'en', sm_js_text(m.group(2)))]
    for m in re.finditer(r'(?<![\w.$])T\s*\(\s*(%s)\s*,\s*(%s|null)\s*,\s*(%s)\s*\)' % (SM_STR, SM_STR, SM_STR), js):
        r += [('T(…) deutsch', 'de', sm_js_text(m.group(1))), ('T(…) englisch', 'en', sm_js_text(m.group(3)))]
        if m.group(2) != 'null':
            r.append(('T(…) Sie-Form', 'de', sm_js_text(m.group(2))))
    return r


def sm_mische(a, b):
    """Wie SPRACHE.mische im Sprach-Baustein: so sieht der Datenblock auf Englisch aus."""
    if b is None:
        return a
    if isinstance(b, list):
        if not isinstance(a, list) or not any(isinstance(x, dict) for x in b):
            return b
        return [sm_mische(x, b[i] if i < len(b) else None) for i, x in enumerate(a)]
    if isinstance(b, dict) and isinstance(a, dict):
        o = dict((k, v) for k, v in a.items() if k != 'en')
        for k, v in b.items():
            o[k] = sm_mische(a.get(k), v)
        return o
    return b


def _sm_texte(x, sp, pfad=''):
    if isinstance(x, str):
        yield pfad, sp, x
    elif isinstance(x, list):
        for i, v in enumerate(x):
            for t in _sm_texte(v, sp, '%s[%d]' % (pfad, i)):
                yield t
    elif isinstance(x, dict):
        for k, v in x.items():
            if k in SM_TECHNIK or k.startswith('_') or (k == 'en' and not pfad):
                continue
            for t in _sm_texte(v, k if k in ('de', 'en') else sp, '%s.%s' % (pfad, k) if pfad else k):
                yield t


def sm_daten(D, var):
    """[(ort, sprache, text)] eines ausgewerteten Datenblocks: deutsche Fassung und, wenn es D.en gibt,
    die englisch angezeigte (D gemischt mit D.en – nicht übersetzte Felder bleiben dort deutsch)."""
    de = dict((k, v) for k, v in D.items() if k != 'en')
    r = [(var + '.' + p, s, t) for p, s, t in _sm_texte(de, 'de')]
    if isinstance(D.get('en'), dict):
        r += [(var + ' englisch angezeigt: ' + p, s, t) for p, s, t in _sm_texte(sm_mische(de, D['en']), 'en')]
    return r


def sm_js_daten(t, var, sp_fest=None, lose_de=True):
    """[(ort, sprache, text)] der Zeichenketten eines JS-Datenblocks (STORY, WELT, GEGEND): innerhalb von
    en: {…}, en: […] bzw. enEnde: {…} (Lernwelt) englisch, sonst deutsch; SP(…)-Aufrufe und technische Schlüssel ausgenommen.
    lose_de=False: deutsche Zeichenketten ohne Schlüssel überspringen (Lernwelt: Hilfsfunktionen bekommen die englische
    Fassung als Liste, z. B. trainingsStufe(…, ['Round 1', …]))."""
    en_bereiche = []
    for m in [] if sp_fest else re.finditer(r'(?<![\w.$])en(?:[A-Z]\w*)?\s*:\s*[\[{]', t):
        en_bereiche.append((m.end() - 1, _klammer_ende(t, m.end() - 1)))
    sp_bereiche = [(m.start(), m.end()) for m in re.finditer(
        r'(?<![\w.$])(?:SP|T)\s*\(\s*(?:%s)\s*,\s*(?:%s|null)(?:\s*,\s*(?:%s))?\s*\)' % (SM_STR, SM_STR, SM_STR), t)]
    r = []
    for m in re.finditer(r'(?:(\w+)\s*:\s*)?(%s)' % SM_STR, re.sub(r'/\*.*?\*/', lambda x: ' ' * len(x.group(0)), t, flags=re.S)):
        if (m.group(1) or '') in SM_TECHNIK or any(a <= m.start(2) < e for a, e in sp_bereiche):
            continue
        sp = sp_fest or ('en' if any(a <= m.start(2) < e for a, e in en_bereiche) else 'de')
        if sp == 'de' and not lose_de and not m.group(1):
            continue
        r.append(('%s%s %s' % (var, '.en' if sp == 'en' else '', m.group(1) or '…'), sp, sm_js_text(m.group(2))))
    return r


def sm_melden(stellen, fehler, hinweis, schon=None):
    """Meldet Textstellen in der falschen Sprache – je Stärke höchstens 6, dann eine Sammelzeile."""
    schon = schon if schon is not None else set()
    funde = {'stark': [], 'schwach': []}
    for ort, sp, t in stellen:
        f = sm_falsch(t, sp)
        if f and (sp, t) not in schon:
            schon.add((sp, t))
            funde[f].append((ort, sp, t))
    for stufe, melde in (('stark', fehler), ('schwach', hinweis)):
        for ort, sp, t in funde[stufe][:6]:
            kurz = re.sub(r'\s+', ' ', sm_klartext(t)).strip()
            melde('SPRACHMIX', '%s: steht nicht auf %s – „%s“ (TEIL 3.9)'
                  % (ort, 'Deutsch' if sp == 'de' else 'Englisch', kurz[:90] + ('…' if len(kurz) > 90 else '')))
        if len(funde[stufe]) > 6:
            melde('SPRACHMIX', '… und %d weitere Textstelle(n) in der falschen Sprache' % (len(funde[stufe]) - 6))
    return schon


def kern_block(h, anfang, ende):
    """Text eines gemeinsamen Bausteins (KERN_GLEICH) oder None, wenn die Marken fehlen oder nicht eindeutig sind."""
    if h.count(anfang) != 1:
        return None
    i = h.index(anfang)
    j = h.find(ende, i)
    return h[i:j + len(ende)] if j >= 0 else None


# Challenge steckt nicht in der Schreibwerkstatt
KERN_NICHT_SW = ('CSS Challenge', 'Challenge')


def challenge_bloecke(h):
    """CSS- und JS-Block des Challenge-Bausteins aus einer Datei (None, wenn nicht eindeutig vorhanden)."""
    return [kern_block(h, a, e) for n, a, e in KERN_GLEICH if n in KERN_NICHT_SW]


def challenge_gleich(h):
    """CHGLEICH: Blöcke wie in baustein_challenge.html? (True, wenn die Vorlage fehlt)"""
    if not os.path.exists(CH_VORLAGE):
        return True
    return challenge_bloecke(h) == challenge_bloecke(io.open(CH_VORLAGE, encoding='utf-8').read())


def _challenge_block(b, wo, feld, fehler):
    """Ein Challenge-Eintrag nach der Generator-Probe (_ls_daten_json)."""
    if b.get('gen') != '[Funktion]':
        fehler(feld, '%s: Challenge ohne gen:function(z){ return { frage, soll }; } (TEIL 2.18)' % wo)
        return
    if b.get('_probeFehler'):
        fehler(feld, '%s: Challenge-Generator bricht ab: %s' % (wo, b['_probeFehler']))
        return
    for x in b.get('_proben') or []:
        soll = x.get('soll')
        if soll in (None, '', []) or not str(x.get('frage') or '').strip():
            fehler(feld, '%s: Challenge-Generator liefert keine Frage oder kein soll' % wo)
            return
        opt = x.get('optionen')
        if isinstance(opt, list):
            texte = [str(o) for o in opt]
            if not set(str(s) for s in (soll if isinstance(soll, list) else [soll])) <= set(texte):
                fehler(feld, '%s: Challenge zum Antippen – soll steht nicht unter optionen (%s)' % (wo, soll))
                return
            if len(set(texte)) != len(texte):
                fehler(feld, '%s: Challenge zum Antippen – eine Option steht doppelt da (%s)' % (wo, texte))
                return


def _challenge_pruefen(D, var, h, fehler, hinweis):
    """SEITE.challenge / UEBUNG.challenge (TEIL 2.18): einmal am Anfang der Seite, false = bewusst ohne."""
    c = D.get('challenge')
    if c is False or 'GEOGEBRA-CSS (' in h:      # Bedienseiten zu GeoGebra brauchen keine
        return
    if c is None:
        hinweis('CHALLENGE', 'keine Challenge am Anfang – %s.challenge ergänzen (schnelle Runde zum Stoff davor, TEIL 2.18) '
                             'oder challenge:false, wenn bewusst ohne' % var)
    elif isinstance(c, dict):
        _challenge_block(c, var + '.challenge', 'CHALLENGE', fehler)
    else:
        fehler('CHALLENGE', '%s.challenge ist weder { titel, gen } noch false' % var)


def kern_unterschiede(ls, ue):
    """Namen der gemeinsamen Bausteine, die in Lernseiten- und Übungs-Vorlage verschieden sind (KERNGLEICH)."""
    ohne = KERN_NICHT_SW if SW_MARKE in ue else ()
    return [n for n, a, e in KERN_GLEICH if n not in ohne and (kern_block(ls, a, e) is None or kern_block(ls, a, e) != kern_block(ue, a, e))]


def pruefe_uebung(pfad, h, meta, name, fehler, hinweis):
    """Baukasten-Übung (TEIL 2.16): Vorlage unverändert und aktuell, Kern wie im Lernseiten-Baukasten, Datenblock UEBUNG stimmig."""
    vorlage_selbst = os.path.abspath(pfad) == os.path.abspath(UE_VORLAGE)
    if '%s (%s,' % (UE_MARKE, UE_VERSION) not in h:
        hinweis('UEALT', 'Übungs-Engine ist nicht die aktuelle Fassung %s – mit ue_ueberfuehren.py --aktualisieren '
                         'erneuern (TEIL 2.16)' % UE_VERSION)
    if '%s (%s,' % (SKERN_MARKE, SKERN_VERSION) not in h:
        hinweis('UEALT', 'Seiten-Kern ist nicht die aktuelle Fassung %s – mit ue_ueberfuehren.py --aktualisieren '
                         'erneuern (TEIL 2.16)' % SKERN_VERSION)
    if vorlage_selbst and os.path.exists(LS_VORLAGE):
        diff = kern_unterschiede(io.open(LS_VORLAGE, encoding='utf-8').read(), h)
        if diff:
            fehler('KERNGLEICH', 'gemeinsame Bausteine weichen vom Lernseiten-Baukasten ab (%s) – ue_ueberfuehren.py --kern '
                                 '(TEIL 2.16)' % ', '.join(diff))
    teile = ls_teile(h, UE_TEILE)
    if not teile:
        fehler('UEENGINE', 'ANPASSEN-Stellen der Vorlage fehlen oder sind doppelt (Kopfdaten, seiteneigenes CSS, '
                           'Abbildungen, Daten) – Seite aus baustein_uebung.html neu aufbauen (TEIL 2.16)')
        return
    if not vorlage_selbst and os.path.exists(UE_VORLAGE):
        v = ls_vorlage_fuer(io.open(UE_VORLAGE, encoding='utf-8').read(), h)
        gleiche_fassung = all(('%s (%s,' % (mk, ver) in h) == ('%s (%s,' % (mk, ver) in v)
                              for mk, ver in ((UE_MARKE, UE_VERSION), (SKERN_MARKE, SKERN_VERSION)))
        if gleiche_fassung:
            soll = einstellungen_anwenden(ls_einsetzen(v, h, UE_TEILE))
            if soll is None:
                fehler('UEENGINE', 'Vorlage baustein_uebung.html hat keine lesbaren ANPASSEN-Stellen')
            elif soll != h:
                i = next((k for k in range(min(len(soll), len(h))) if soll[k] != h[k]), min(len(soll), len(h)))
                fehler('UEENGINE', 'außerhalb der ANPASSEN-Stellen verändert (ab Zeile %d, Baustein „%s“) – nur Kopfdaten, '
                                   'seiteneigenes CSS, Abbildungen und Daten schreiben; Fehler in der Vorlage beheben '
                                   '(TEIL 2.16)' % (h.count('\n', 0, i) + 1, _ls_block_name(h, i)))
    kd = h[teile[0][1]:teile[0][2]]
    dt = re.sub(r'/\*.*?\*/', ' ', h[teile[3][1]:teile[3][2]], flags=re.S)
    if 'ANPASSEN' in kd or re.search(r"['\"][^'\"]*ANPASSEN", dt):
        fehler('UE', 'ANPASSEN-Platzhalter stehen noch in Kopfdaten oder Datenblock')
    n_todo = len(re.findall(r'TODO \d+', dt))
    if n_todo:
        fehler('UE', '%d TODO-Stelle(n) offen – als Aufgaben schreiben' % n_todo)
    erg = _ls_daten_json(h, UE_TEILE, 'UEBUNG')
    if erg is None:
        hinweis('UE', 'Datenprüfung übersprungen – node fehlt (Datenblock UEBUNG nicht ausgewertet)')
        return
    D, err = erg
    if D is None:
        fehler('UE', 'Datenblock UEBUNG lässt sich nicht auswerten: %s' % err)
        return
    _ue_daten_pruefen(pfad, h, meta, name, D, fehler, hinweis)


def _ue_daten_pruefen(pfad, h, meta, name, D, fehler, hinweis):
    karten = D.get('karten') or []
    kids = [k.get('id') for k in karten]
    for x in sorted(set(k for k in kids if kids.count(k) > 1)):
        fehler('UE', 'Karten-id „%s“ mehrfach' % x)
    for k in karten:
        if not k.get('id') or k.get('id') in ('ue-ueberblick', 'ue-auswertung'):
            fehler('UE', 'Karte ohne eigene id (oder mit der reservierten id %s)' % k.get('id'))
    if not str(D.get('titel', '')).strip():
        fehler('UE', 'UEBUNG.titel fehlt')
    if not isinstance(D.get('version'), int):
        hinweis('UE', 'UEBUNG.version fehlt (Zahl 1, 2 … für den Speicherschlüssel, TEIL 6)')
    # Übung ist rein (TEIL 0 Nr. 39)
    for sch, was in (('plan', 'Ablaufplan'), ('sozialform', 'Sozialform-Wahl'), ('weichen', 'Weichen'), ('ziele', 'Stundenziele')):
        if D.get(sch):
            fehler('UEBUNG', 'UEBUNG.%s (%s) – Übungsseiten sind rein, der Stundenablauf gehört ins Planungs-Docx '
                             '(TEIL 0 Nr. 39); Lernziele als ueberblick.ziele' % (sch, was))
    _challenge_pruefen(D, 'UEBUNG', h, fehler, hinweis)
    ub = D.get('ueberblick') or {}
    if not ub.get('ziele') and not ub.get('bloecke') and not ub.get('html'):
        hinweis('UE', 'Überblick-Karte ohne Inhalt – ueberblick.ziele (Das übst du hier) und ein Merk-Kasten zum Nachschlagen')
    aufgaben, bloecke = [], []

    def geh(liste, karte, stufe):
        for b in liste or []:
            if not isinstance(b, dict):
                continue
            art = b.get('art', 'text')
            bloecke.append((karte, art, b))
            if art not in UE_BLOECKE:
                fehler('UE', 'Karte %s: Block art:\'%s\' gehört nicht auf eine Übung (TEIL 0 Nr. 39, 2.16)' % (karte, art))
            if b.get('fuer') or b.get('nur'):
                fehler('UEBUNG', 'Karte %s: fuer/nur (Sozialform, Weichen) gibt es auf einer Übung nicht' % karte)
            if art == 'aufgabe':
                if b.get('gen') == '[Funktion]':
                    if b.get('_probeFehler'):
                        fehler('UE', 'Aufgabe %s (Karte %s): Zahlen-Generator gen bricht ab: %s' % (b.get('id'), karte, b['_probeFehler']))
                    elif b.get('_probeArten') == 1:
                        hinweis('UE', 'Aufgabe %s (Karte %s): gen liefert 25-mal dieselbe Aufgabe – „Neue Zahlen“ ändert nichts'
                                % (b.get('id'), karte))
                    pb = dict(b)
                    pb.update(b.get('_probe') or {})
                    aufgaben.append((karte, pb, False, False))
                else:
                    aufgaben.append((karte, b, False, False))
            if art == 'challenge':
                _challenge_block(b, 'Karte %s' % karte, 'UE', fehler)
            if b.get('bloecke'):
                geh(b.get('bloecke'), karte, stufe)
    wdh = []
    for i, k in enumerate(karten):
        kid = k.get('id')
        if k.get('art') not in (None, 'normal', 'wiederholung'):
            fehler('UE', 'Karte %s: unbekannte Kartenart art:\'%s\' (nur \'wiederholung\')' % (kid, k.get('art')))
        if k.get('art') == 'wiederholung':
            wdh.append(i)
            if not re.match(r'\s*Wiederholung', str(k.get('titel', ''))):
                hinweis('WIEDERHOLUNG', 'Karte %s: Titel der Wiederholungskarte beginnt nicht mit „Wiederholung“ (2.4)' % kid)
            kern = str(k.get('kern') or '').strip()
            if kern and kern not in re.findall(r'K\w+-\d+', meta.get('kernkompetenzen', '')):
                hinweis('KERN', 'Wiederholungskarte %s: Kernkompetenz %s fehlt im Meta-Tag kernkompetenzen (2.4)' % (kid, kern))
        n_vor = len(aufgaben)
        geh(k.get('bloecke'), kid, None)
        n_frei = len(aufgaben) - n_vor
        st = k.get('stufen')
        if st is not None:
            if not isinstance(st, dict) or any(s not in ('g', 'f', 'p') for s in st):
                fehler('UE', 'Karte %s: stufen nur mit g (Grundlagen), f (Fortgeschritten), p (Profi)' % kid)
                continue
            belegt = [s for s in ('g', 'f', 'p') if st.get(s)]
            if not belegt:
                fehler('UE', 'Karte %s: stufen ohne Aufgaben' % kid)
            elif len(belegt) == 1:
                hinweis('UE', 'Karte %s: nur eine Stufe – dann ohne stufen schreiben (einstufige Karte)' % kid)
            texte = {}
            for s in belegt:
                vor = len(aufgaben)
                geh(st[s], kid, s)
                if len(aufgaben) == vor:
                    fehler('UE', 'Karte %s, Stufe %s ohne Aufgabe' % (kid, s))
                texte[s] = re.sub(r'"id":\s*"[^"]*"', '', json.dumps(st[s], sort_keys=True, ensure_ascii=False))
            if len(set(texte.values())) < len(texte):
                fehler('UE', 'Karte %s: zwei Stufen sind gleich – Stufen müssen sich wirklich unterscheiden (2.3)' % kid)
            if n_frei:
                hinweis('UE', 'Karte %s: %d Aufgabe(n) außerhalb der Stufen – sie zählen in jeder Stufe mit; besser in die Stufen' % (kid, n_frei))
        elif n_frei == 0 and not any(a == 'challenge' for kk, a, _ in bloecke if kk == kid):
            hinweis('UE', 'Karte %s ohne Aufgabe' % kid)
    geh(ub.get('bloecke'), 'Überblick', None)
    if not wdh:
        fehler('WIEDERHOLUNG', 'Übung ohne Wiederholungskarte (art:\'wiederholung\', TEIL 2.4)')
    elif wdh[-1] != len(karten) - 1 or len(wdh) > 1:
        hinweis('WIEDERHOLUNG', 'Wiederholungskarte nicht als letzte Karte im Datenblock – die Engine stellt sie vor die Auswertung (2.4)')
    if len([k for k in karten if k.get('art') != 'wiederholung']) < 1:
        fehler('UE', 'Übung ohne Aufgabenkarte zum Thema')
    if not any(k.get('stufen') for k in karten):
        hinweis('UE', 'keine Karte mit Niveaustufen – eine Übung bietet Grundlagen/Fortgeschritten/Profi an (2.3)')
    ids = [b.get('id') for _, b, _, _ in aufgaben]
    _nach_pruefen(bloecke, aufgaben, 'UE', fehler)
    for x in sorted(set(i for i in ids if i and ids.count(i) > 1)):
        fehler('UE', 'Aufgaben-id „%s“ mehrfach – jede Aufgabe braucht eine eigene id (Zustand, TEIL 6)' % x)
    ohne_id = [b for _, b, _, _ in aufgaben if not b.get('id')]
    if ohne_id:
        fehler('UE', '%d Aufgabe(n) ohne id – in der Übung braucht jede Aufgabe eine feste id (Zustand, Neue Zahlen)' % len(ohne_id))
    _aufgaben_pruefen(aufgaben, meta, pfad, fehler, hinweis, 'UE')
    _alttext_pruefen(D, h, hinweis)
    _trennpunkt_pruefen(D, fehler)
    _weiter_pruefen(D, kids, pfad, fehler, hinweis, 'UEBUNG')
    _sprache_pruefen(D, h, meta, karten, fehler, hinweis, 'UEBUNG')


def pruefe_schreibwerkstatt(pfad, h, meta, name, fehler, hinweis):
    """Baukasten-Schreibwerkstatt (TEIL 2.17): Vorlage unverändert und aktuell, Kern wie im Lernseiten-Baukasten,
    Datenblock WERKSTATT stimmig (Schreibaufgaben mit Erwartungshorizont und Musterlösung)."""
    vorlage_selbst = os.path.abspath(pfad) == os.path.abspath(SW_VORLAGE)
    if '%s (%s,' % (SW_MARKE, SW_VERSION) not in h:
        hinweis('SWALT', 'Schreibwerkstatt-Engine ist nicht die aktuelle Fassung %s – mit sw_ueberfuehren.py --aktualisieren '
                         'erneuern (TEIL 2.17)' % SW_VERSION)
    if '%s (%s,' % (SKERN_MARKE, SKERN_VERSION) not in h:
        hinweis('SWALT', 'Seiten-Kern ist nicht die aktuelle Fassung %s – mit sw_ueberfuehren.py --aktualisieren '
                         'erneuern (TEIL 2.17)' % SKERN_VERSION)
    if vorlage_selbst and os.path.exists(LS_VORLAGE):
        diff = kern_unterschiede(io.open(LS_VORLAGE, encoding='utf-8').read(), h)
        if diff:
            fehler('KERNGLEICH', 'gemeinsame Bausteine weichen vom Lernseiten-Baukasten ab (%s) – sw_ueberfuehren.py --kern '
                                 '(TEIL 2.17)' % ', '.join(diff))
    teile = ls_teile(h, SW_TEILE)
    if not teile:
        fehler('SWENGINE', 'ANPASSEN-Stellen der Vorlage fehlen oder sind doppelt (Kopfdaten, seiteneigenes CSS, '
                           'Abbildungen, Daten) – Seite aus baustein_schreibwerkstatt.html neu aufbauen (TEIL 2.17)')
        return
    if not vorlage_selbst and os.path.exists(SW_VORLAGE):
        v = ls_vorlage_fuer(io.open(SW_VORLAGE, encoding='utf-8').read(), h)
        gleiche_fassung = all(('%s (%s,' % (mk, ver) in h) == ('%s (%s,' % (mk, ver) in v)
                              for mk, ver in ((SW_MARKE, SW_VERSION), (SKERN_MARKE, SKERN_VERSION)))
        if gleiche_fassung:
            soll = einstellungen_anwenden(ls_einsetzen(v, h, SW_TEILE))
            if soll is None:
                fehler('SWENGINE', 'Vorlage baustein_schreibwerkstatt.html hat keine lesbaren ANPASSEN-Stellen')
            elif soll != h:
                i = next((k for k in range(min(len(soll), len(h))) if soll[k] != h[k]), min(len(soll), len(h)))
                fehler('SWENGINE', 'außerhalb der ANPASSEN-Stellen verändert (ab Zeile %d, Baustein „%s“) – nur Kopfdaten, '
                                   'seiteneigenes CSS, Abbildungen und Daten schreiben; Fehler in der Vorlage beheben '
                                   '(TEIL 2.17)' % (h.count('\n', 0, i) + 1, _ls_block_name(h, i)))
    kd = h[teile[0][1]:teile[0][2]]
    dt = re.sub(r'/\*.*?\*/', ' ', h[teile[3][1]:teile[3][2]], flags=re.S)
    if 'ANPASSEN' in kd or re.search(r"['\"][^'\"]*ANPASSEN", dt):
        fehler('SW', 'ANPASSEN-Platzhalter stehen noch in Kopfdaten oder Datenblock')
    erg = _ls_daten_json(h, SW_TEILE, 'WERKSTATT')
    if erg is None:
        hinweis('SW', 'Datenprüfung übersprungen – node fehlt (Datenblock WERKSTATT nicht ausgewertet)')
        return
    D, err = erg
    if D is None:
        fehler('SW', 'Datenblock WERKSTATT lässt sich nicht auswerten: %s' % err)
        return
    karten = D.get('karten') or []
    kids = [k.get('id') for k in karten]
    for x in sorted(set(k for k in kids if kids.count(k) > 1)):
        fehler('SW', 'Karten-id „%s“ mehrfach' % x)
    for k in karten:
        if not k.get('id') or k.get('id') in ('sw-ueberblick', 'sw-mappe'):
            fehler('SW', 'Karte ohne eigene id (oder mit der reservierten id %s)' % k.get('id'))
        if k.get('art') not in (None, 'normal'):
            fehler('SW', 'Karte %s: Kartenart art:\'%s\' gibt es in der Schreibwerkstatt nicht' % (k.get('id'), k.get('art')))
        if k.get('stufen'):
            fehler('SW', 'Karte %s: Niveaustufen gibt es in der Schreibwerkstatt nicht – je Karte eine Schreibaufgabe' % k.get('id'))
    if not str(D.get('titel', '')).strip():
        fehler('SW', 'WERKSTATT.titel fehlt')
    if not isinstance(D.get('version'), int):
        hinweis('SW', 'WERKSTATT.version fehlt (Zahl 1, 2 … für den Speicherschlüssel, TEIL 6)')
    for sch, was in (('plan', 'Ablaufplan'), ('sozialform', 'Sozialform-Wahl'), ('weichen', 'Weichen')):
        if D.get(sch):
            fehler('SW', 'WERKSTATT.%s (%s) – gibt es in der Schreibwerkstatt nicht (TEIL 2.17)' % (sch, was))
    ub = D.get('ueberblick') or {}
    if not ub.get('ziele'):
        hinweis('SW', 'Überblick ohne ueberblick.ziele (Das schreibst du hier)')
    aufgaben = []

    def geh(liste, karte):
        for b in liste or []:
            if not isinstance(b, dict):
                continue
            art = b.get('art', 'text')
            if art not in SW_BLOECKE:
                fehler('SW', 'Karte %s: Block art:\'%s\' gehört nicht in die Schreibwerkstatt (TEIL 2.17)' % (karte, art))
            if b.get('fuer') or b.get('nur'):
                fehler('SW', 'Karte %s: fuer/nur (Sozialform, Weichen) gibt es in der Schreibwerkstatt nicht' % karte)
            if art == 'aufgabe':
                aufgaben.append((karte, b, False, False))
            if b.get('bloecke'):
                geh(b.get('bloecke'), karte)
    for k in karten:
        vor = len(aufgaben)
        geh(k.get('bloecke'), k.get('id'))
        if not any(b.get('form') == 'langtext' for _, b, _, _ in aufgaben[vor:]):
            hinweis('SW', 'Karte %s ohne Schreibaufgabe (form:\'langtext\')' % k.get('id'))
    geh(ub.get('bloecke'), 'Überblick')
    if not any(b.get('form') == 'langtext' for _, b, _, _ in aufgaben):
        fehler('SW', 'Schreibwerkstatt ohne Schreibaufgabe (form:\'langtext\', TEIL 2.17)')
    ids = [b.get('id') for _, b, _, _ in aufgaben]
    for x in sorted(set(i for i in ids if i and ids.count(i) > 1)):
        fehler('SW', 'Aufgaben-id „%s“ mehrfach – jede Aufgabe braucht eine eigene id (Zustand, TEIL 6)' % x)
    if any(not b.get('id') for _, b, _, _ in aufgaben):
        fehler('SW', 'Aufgabe ohne id – jede Aufgabe braucht eine feste id (Zustand, TEIL 6)')
    _aufgaben_pruefen(aufgaben, meta, pfad, fehler, hinweis, 'SW')
    _alttext_pruefen(D, h, hinweis)
    _trennpunkt_pruefen(D, fehler)
    _weiter_pruefen(D, kids, pfad, fehler, hinweis, 'WERKSTATT')
    _sprache_pruefen(D, h, meta, karten, fehler, hinweis, 'WERKSTATT')


def pruefe(pfad):
    """Gibt eine Liste (stufe, kuerzel, meldung) zurück. stufe: 'FEHLER' | 'HINWEIS'."""
    h = io.open(pfad, encoding='utf-8').read()
    name = os.path.basename(pfad)
    # Seiteneigener Teil ohne den Navigations-Baustein: dessen Skript und Feedback-Textfeld
    # gehören nicht zur Aufgabenlogik (sonst Fehlalarme bei DOPPELT und NEULADEN).
    # Reine Weiterleitung einer umbenannten Seite (hubignore + refresh) ist keine Lernseite.
    if 'name="hubignore"' in h and 'http-equiv="refresh"' in h:
        return []
    # Hinweise für die Lehrkraft zu einer Lernwelt (WELT.lehrkraft, TEIL 2.14) – keine Lernseite
    if 'name="werkzeug" content="lernwelt-lehrkraft"' in h:
        f = []
        if 'name="hubignore"' not in h:
            f.append(('FEHLER', 'LWA', 'Hinweise für die Lehrkraft ohne hubignore – sie gehören nicht auf die Startseite'))
        for z in sorted(set(re.findall(r'href="([^"#:]+\.html)"', h))):
            if not os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(pfad)), z)):
                f.append(('FEHLER', 'DATEI', 'verweist auf nicht vorhandene Datei: ' + z))
        return f
    # Auswertungsseite einer Lernwelt (nur Lehrkraft, aus baustein_lernwelt_auswertung.html) – keine Lernseite
    if 'name="werkzeug" content="lernwelt-auswertung"' in h:
        return pruefe_lw_auswertung(pfad, h)
    eigen = SP_BLOCK.sub(' ', DS_BLOCK.sub(' ', NAV_BLOCK.sub(' ', h)))
    css = _style_bloecke(h)
    js = _skript_bloecke(eigen)
    text = _koerper_text(h)
    ohne_code = _ohne_code(h)
    f = []

    def fehler(k, m):
        f.append(('FEHLER', k, m))

    def hinweis(k, m):
        f.append(('HINWEIS', k, m))

    # ---------------------------------------------------- 1 Kopf & Meta
    meta = {}
    # Nur echte Tags: Kommentare (z. B. die Bausteinbeschreibung des Sprach-Bausteins mit einem
    # Beispiel-Tag titel-en) vorher entfernen – sonst fällt ein fehlendes Meta-Tag nicht auf (14.12.2026).
    for m in re.finditer(r'<meta\s+name="([^"]+)"\s+content="([^"]*)"', re.sub(r'<!--.*?-->', '', h, flags=re.S)):
        meta[m.group(1)] = m.group(2)
    for schluessel in META_PFLICHT:
        if schluessel not in meta:
            fehler('META', 'Meta-Tag fehlt: %s' % schluessel)
        elif not meta[schluessel].strip():
            fehler('META', 'Meta-Tag leer: %s' % schluessel)
    # Link-Titel so lesen wie build_hub.py: erstes <title…> bis zum nächsten </title>.
    # Steht vorher ein wörtliches „<title>“ (z. B. in einem Kommentar), landet Kommentartext auf der Startseite.
    tm = re.search(r'<title[^>]*>(.*?)</title>', h, re.I | re.S)
    if not tm:
        fehler('TITEL', 'kein <title> – die Startseite zeigt dann nur den Dateinamen')
    elif re.search(r'[<>]', tm.group(1)) or len(re.sub(r'\s+', ' ', tm.group(1)).strip()) > 160:
        fehler('TITEL', 'Startseite liest als Titel „%s …“ – vor dem echten <title> steht ein weiteres '
                        '„<title>“ (oft in einem Kommentar); dort umformulieren' % re.sub(r'\s+', ' ', tm.group(1)).strip()[:60])

    basis = name[:-5] if name.endswith('.html') else name
    suffix = next((s for s in sorted(SUFFIX_TYP, key=len, reverse=True) if basis.endswith(s)), None)
    if suffix and 'typ' in meta and meta['typ'] != SUFFIX_TYP[suffix]:
        fehler('TYP', 'Suffix %s erwartet typ="%s", gesetzt ist typ="%s"'
               % (suffix, SUFFIX_TYP[suffix], meta['typ']))
    if suffix is None:
        hinweis('TYP', 'Dateiname trägt kein bekanntes Suffix')

    exam = EXAM_MARKE in h
    exam_inhalt = EXAM_INHALT.search(h)
    exam_inhalt = exam_inhalt.group(0) if exam_inhalt else ''
    if exam and '\\(' not in exam_inhalt and '\\[' not in exam_inhalt:
        pass                                   # EXAM ohne Formeln braucht kein MathJax
    elif 'tex-svg.js' not in h:
        fehler('MATHJAX', 'MathJax nicht eingebunden')
    elif 'inlineMath' not in h:
        fehler('MATHJAX', 'MathJax-Konfiguration (inlineMath) fehlt')

    # Nur nachgeladene Ressourcen zählen (src=…, <link href=…>). Ein normaler Link <a href=…>
    # (Startseite, Video-Link-Karte, TEIL 8.2) lädt nichts nach.
    for m in re.finditer(r'<(\w+)\b[^>]*?\b(?:src|href)="(https?://[^"]+)"', h):
        if m.group(1).lower() == 'a':
            continue
        url = m.group(2)
        if not any(g in url for g in ERLAUBTE_HOSTS):
            if 'fonts.googleapis.com' in url or 'fonts.gstatic.com' in url:
                fehler('EXTERN', 'Google Fonts nicht mehr erlaubt (Datenschutz) – Link '
                                 'entfernen, Systemschrift genügt (TEIL 8.1)')
            else:
                fehler('EXTERN', 'nicht erlaubte externe Ressource: %s' % url[:70])
    if '@import' in h and 'fonts.googleapis.com' in h:
        fehler('EXTERN', 'Google Fonts per @import – entfernen, Systemschrift genügt (TEIL 8.1)')

    ordner = os.path.dirname(os.path.abspath(pfad))
    # Linkziel nur in der Schule vorhanden? Werkstatt-Pfad seiten/<rel> ↔ Schule-Pfad <rel>.
    # Schule-Klon: Umgebungsvariable SCHULE_PFAD, sonst Nachbarordner „schule“ neben der Werkstatt.
    schule_ordner = None
    teile = os.path.abspath(pfad).split(os.sep)
    if 'seiten' in teile:
        i = len(teile) - 1 - teile[::-1].index('seiten')
        wurzel = os.sep.join(teile[:i])
        schule = os.environ.get('SCHULE_PFAD') or os.path.join(os.path.dirname(wurzel), 'schule')
        if os.path.isdir(schule):
            schule_ordner = os.path.join(schule, *teile[i + 1:-1])
    for m in re.finditer(r'(?:src|href)="(?!https?://|#|data:|mailto:)([^"]+)"', h):
        # Ordner mit Leerzeichen stehen als %20 im Link; #karte und ?lang=… gehören nicht zum Dateinamen (SPRUNG prüft das Ziel)
        ziel = urllib.parse.unquote(re.split(r'[?#]', m.group(1))[0])
        if not os.path.exists(os.path.join(ordner, ziel)):
            if schule_ordner and os.path.exists(os.path.normpath(os.path.join(schule_ordner, ziel))):
                hinweis('DATEI', 'Linkziel nur im Schule-Repo vorhanden (online in Ordnung): %s' % ziel)
            else:
                fehler('DATEI', 'verweist auf nicht vorhandene Datei: %s' % ziel)

    # ---------------------------------------------------- 2 Farben & Typografie
    # Story-Engine v6: der Fantasy-Stil der Rätselgeräte (Messing, Holz, Pergament …) hat eigene Töne
    css_farben = re.sub(r'/\* v6: Fantasy-Stil der Rätselgeräte \*/.*?(?=@media \(prefers-reduced-motion)', '', css, flags=re.S)
    # Rätselgeräte v2 (schlicht): Attribut-Selektoren nennen die Fantasy-Töne nur, um sie zu überschreiben
    css_farben = re.sub(r'\[(?:fill|stroke)="#[0-9a-fA-F]{3,6}"\]', '', css_farben)
    for hexw in set(re.findall(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', css_farben)):
        nh = _hex_norm(hexw)
        if nh in BEKANNT_FALSCH:
            fehler('FARBE', 'bekannt falscher Ton: %s' % hexw)
            continue
        if nh in ERLAUBTE_FARBEN:
            continue
        grad, saettigung, helligkeit = _hue(nh)
        if saettigung > 0.35 and (18 <= grad <= 48 or 195 <= grad <= 250):
            hinweis('FARBE', 'eigener Orange-/Blauton außerhalb des Schemas: %s' % hexw)

    for m in re.finditer(r'font-size:\s*([0-9.]+)(rem|px|em)', css):
        wert, einheit = float(m.group(1)), m.group(2)
        if (einheit == 'rem' and wert < 1) or (einheit == 'px' and wert < 16):
            fehler('SCHRIFT', 'font-size unter 16px: %s%s' % (m.group(1), einheit))
    em_ketten = [m for m in re.findall(r'font-size:\s*([0-9.]+)em', css) if float(m) != 1]
    if len(em_ketten) > 2:
        hinweis('SCHRIFT', 'mehrere em-Schriftgrößen (%d) – Gefahr multiplizierter Ketten'
                % len(em_ketten))

    # ---------------------------------------------------- 6 Formeln & Rendering
    if re.search(r'(?:^|[};])\s*svg\s*\{', css):
        fehler('SVGGLOBAL', 'globale svg-Regel – bläht MathJax-Formeln auf')
    for m in re.finditer(r'([.#][\w-]+)\s+svg\s*\{', css):
        fehler('SVGNACHFAHRE',
               '%s svg{…} ist ein Nachfahren-Selektor: trifft auch MathJax-SVGs im '
               'selben Container. Auf "%s > svg" ändern.' % (m.group(1), m.group(1)))
    for m in re.finditer(r'mjx-container[^{]*\{([^}]*)\}', re.sub(r':not\(mjx-container[^)]*\)', '', css)):   # svg:not(mjx-container svg) schützt MathJax
        inhalt = m.group(1)
        rest = re.sub(r'max-width:\s*100%;?|overflow-x:\s*auto;?|\s', '', inhalt)
        if re.search(r'(width|height|font-size|transform)', rest):
            fehler('MJXGROESSE', 'Größenregel auf mjx-container: %s' % inhalt.strip()[:60])
    if re.search(r'\.frac\s+span', css):
        fehler('FRAC', '.frac span ist ein Nachfahren-Selektor – erzeugt Doppelbrüche')
    if re.search(r'>\s*\d+\s*/\s*\d+\s*<', ohne_code):
        fehler('BRUCH', 'Bruch mit Schrägstrich außerhalb von <code>')
    for rest in re.findall(r'\\(?:;|quad|qquad|,)', re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)|(?<!\\)\$[^$\n]+?(?<!\\)\$', ' ', text, flags=re.S)):   # \(…\) und $…$ (MathJax-Konfiguration erlaubt beides)
        fehler('LATEXREST', 'LaTeX-Abstandsbefehl außerhalb von \\(…\\): %s' % rest)
        break
    if 'tex-svg.js' in h and 'mathNotfall' not in h and 'MATHJAX-FALLBACK' not in h:
        hinweis('NOTFALL', 'MathJax-Notfall-Anzeige fehlt (baustein_mathjax_notfall.js)')
    for m in re.finditer(r'MathJax\.typesetPromise\(', js):
        davor = js[max(0, m.start() - 160):m.start()]
        if 'window.MathJax' not in davor and 'try' not in davor:
            fehler('TYPESET', 'MathJax.typesetPromise ohne Absicherung '
                              '(if(window.MathJax …) + try/catch)')
            break
    # Nur Funktionen im SELBEN Gültigkeitsbereich zählen (01.12.2026): gleichnamige lokale
    # Hilfsfunktionen in verschiedenen Funktionen/IIFEs (z. B. malen() je Aufgabentyp) sind korrekt.
    # Kommentare und Zeichenketten zählen nicht (Vorlage szene() im Story-Baustein).
    for n, anzahl in _doppelte_funktionen(js):
        fehler('DOPPELT', 'Funktion %s() ist %d-mal im selben Gültigkeitsbereich definiert – '
                          'die letzte gewinnt stillschweigend' % (n, anzahl))
    if '\\color{' in h:
        fehler('COLORCMD', '\\color{…} in einer Formel – zieht eine CDN-Extension nach')
    if re.search(r'textContent\s*=\s*[\'"`][^\'"`]*\\\(', js):
        fehler('TEXTCONTENT', 'Formel per textContent gesetzt – bleibt Rohtext')

    # ---------------------------------------------------- 3 Kartengerüst
    typ = meta.get('typ', '')
    # Lernseiten-Baukasten (TEIL 2.15): Vorlage unverändert, Datenblock stimmig; sonst Bestandsseite
    ls = LS_MARKE in h
    ue = UE_MARKE in h
    sw = SW_MARKE in h
    if sw:
        if typ != SW_TYP:
            fehler('TYP', 'Seite nutzt die Schreibwerkstatt-Engine, trägt aber typ="%s" – richtig ist typ="%s" und Suffix _sw'
                   % (typ, SW_TYP))
        pruefe_schreibwerkstatt(pfad, h, meta, name, fehler, hinweis)
    if ue:
        if typ != 'Übung':
            fehler('TYP', 'Seite nutzt die Übungs-Engine, trägt aber typ="%s" – richtig ist typ="Übung" und Suffix _ue' % typ)
        pruefe_uebung(pfad, h, meta, name, fehler, hinweis)
    elif typ == 'Übung' and not name.startswith('baustein_') and meta.get('oberthema') != 'GeoGebra Suite':
        hinweis('UEBAU', 'Übung nicht aus baustein_uebung.html – beim Überarbeiten in den Baukasten überführen '
                         '(TEIL 2.16); neue Übungen immer aus dem Baukasten')
        pass
    if ls:
        if typ != 'Lernseite':
            fehler('TYP', 'Seite nutzt die Lernseiten-Engine, trägt aber typ="%s" – richtig ist typ="Lernseite" und Suffix _ls' % typ)
        pruefe_lernseite(pfad, h, meta, name, fehler, hinweis)
    elif typ == 'Lernseite' and not name.startswith('baustein_'):
        hinweis('LSBAU', 'Lernseite nicht aus baustein_lernseite.html – beim Überarbeiten mit ls_ueberfuehren.py in den '
                         'Baukasten überführen (TEIL 2.15); neue Lernseiten immer aus dem Baukasten')
        pass
    # Bildungsstandards und Lebensweltbezug (TEIL 0 Nr. 50/51, seit 18.12.2026)
    if not name.startswith('baustein_'):
        standards_pruefen(meta, fehler, hinweis)
        if _alltag_noetig(meta) and not meta.get('alltag', '').strip():
            hinweis('ALLTAG', 'Meta-Tag alltag fehlt – nach einem Alltagskontext gefragt und Vorschläge gemacht? '
                              'Mindestens einer je Seite, oder content="keine", wenn die Lehrkraft verzichtet hat '
                              '(TEIL 0 Nr. 51, 3.4).%s' % alltag_ideen(meta, pfad))
    # Reiter-Knöpfe; „ka“ = Auswertung auf einigen Klasse-5-Seiten. Nur echte <button>, nicht JS-Selektoren.
    tabs = [re.sub(r'<[^>]+>', ' ', t) for t in
            re.findall(r'<button[^>]*data-ziel="k(?:\d+|a)"[^>]*>(.*?)</button>', h, re.S)]   # zweisprachige Reiter: Text aus allen Spans
    # TEIL 0 Nr. 39 (01.12.2026): Übungsseiten sind rein – kein Ablaufplan, keine Sozialform/Methode
    if typ == 'Übung':
        teile = [n for n, mu in [('Ablaufplan', r'<details[^>]*class="plan'), ('Phasen-Uhr', r'data-phasen='),
                                  ('Sozialform-Wahl/Gruppen-Check', r'class="gc-|BAUSTEIN: Gruppen-Check'),
                                  ('Lerntempoduett', r'class="duett'), ('Partnerkontrolle', r'class="partner'),
                                  ('Plakat-/Museumsgang-Auftrag', r'class="plakat')] if re.search(mu, h)]
        if teile:
            hinweis('UEBUNG', 'Übungsseite mit %s – Übungsseiten sind rein, der Stundenablauf gehört ins '
                              'Planungs-Docx (TEIL 0 Nr. 39)' % ', '.join(teile))
    # Niveaustufen (TEIL 2.3, seit 12.12.2026): erst wählen, dann Aufgaben – nichts vorausgewählt
    # echte Knöpfe: im HTML oder per Skript erzeugt (className = '…'); reine CSS-Reste zählen nicht
    nv_da = re.search(r'<button\b[^>]*class="[^"]*\b(?:%s)\b|className\s*=\s*[\'"](?:%s)\b' % (NV_KNOPF, NV_KNOPF), h)
    if nv_da and typ != 'Exam':
        vorab = [m.group(0) for m in re.finditer(r'<button\b[^>]*class="[^"]*\b(?:%s)\b[^"]*"[^>]*>' % NV_KNOPF, h)
                 if re.search(r'class="[^"]*\b(?:active|aktiv)\b', m.group(0))]
        if vorab:
            fehler('NIVEAUWAHL', '%d Niveau-Knopf/Knöpfe im HTML vorausgewählt (active/aktiv) – beim '
                                 'ersten Öffnen ist keine Stufe gewählt (TEIL 2.3)' % len(vorab))
        if 'Schwierigkeitsstufe' not in h:
            fehler('NIVEAUWAHL', 'Niveaustufen ohne Hinweis „👇 Wähle die Schwierigkeitsstufe.“ – Aufgaben '
                                 'erst nach der Wahl einblenden (TEIL 2.3)')
    # Reihenfolge (TEIL 2.3, seit 13.12.2026): oben die Reiter (Bereich), darunter die Niveaustufen.
    # Nur Hinweis – Bestandsseiten werden beim Debuggen/Überarbeiten angeglichen.
    nur_html = re.sub(r'<script\b.*?</script>', '', h, flags=re.S | re.I)
    m_reiter = re.search(r'<button\b[^>]*(?:class="[^"]*\btabs?\b|data-(?:ziel|card|tab|karte)="k(?:\d+|a)")', nur_html)
    m_stufe = re.search(r'<button\b[^>]*class="[^"]*\b(?:%s|lvlbtn|levelbtn|nv-btn|stufe)\b(?!-)'
                        r'|<button\b[^>]*>(?:(?!</button>).){0,200}?\b(?:Grundlagen|Basis)\b' % NV_KNOPF, nur_html, re.S)
    if m_reiter and m_stufe and m_stufe.start() < m_reiter.start() and typ != 'Exam':
        hinweis('NIVEAUORT', 'Niveaustufen stehen über den Reitern – oben zuerst den Bereich wählen, '
                             'darunter die Niveaustufe (TEIL 2.3); beim Überarbeiten angleichen')
    if typ in ('Übung', 'Test', 'Rückblick', 'KA-Vorbereitung', SFS_TYP):
        if not re.search(r'Auswertung', h):
            fehler('AUSWERTUNG', '%s ohne Auswertungskarte' % typ)
        if not re.search(r'Wiederholung', h):
            fehler('WIEDERHOLUNG', '%s ohne Wiederholungskarte' % typ)
        elif len(tabs) >= 2 and 'Wiederholung' not in tabs[-2]:
            hinweis('WIEDERHOLUNG',
                    'Wiederholungskarte ist nicht die vorletzte Karte (vorletzte: %s)'
                    % tabs[-2].strip())
    # Kernkompetenzen (TEIL 2.9): Meta-Tag mit Kürzeln, keine aus späteren Jahrgängen
    kern_meta, kern_modus = [], 'ja'      # Abfrage TEIL 2.9: ja | passend | nein
    kl = meta.get('klasse', '')
    kl_zahl = int(kl) if kl.isdigit() else None
    if 'kernkompetenzen' in meta:
        roh = meta['kernkompetenzen'].strip()
        if roh.lower() == 'keine':
            kern_modus, roh = 'nein', ''
        elif roh.lower().startswith('passend:'):
            kern_modus, roh = 'passend', roh.split(':', 1)[1].strip()
        if kern_modus == 'nein':
            pass
        elif not roh or 'ANPASSEN' in roh:
            fehler('KERN', 'Meta-Tag kernkompetenzen ist leer bzw. noch nicht ausgefüllt')
        else:
            for k in [x.strip() for x in roh.split(',') if x.strip()]:
                km = KERN_KUERZEL.match(k)
                tabelle = KERN_ANZAHL_DEUTSCH if km and km.group(1) == 'D' else KERN_ANZAHL
                if not km or (not KOLLEGEN and (int(km.group(2)) not in tabelle or
                              not 1 <= int(km.group(3)) <= tabelle[int(km.group(2))])):
                    fehler('KERN', 'unbekanntes Kürzel im Meta-Tag kernkompetenzen: %s '
                                   '(siehe kernkompetenzen.md)' % k)
                    continue
                kern_meta.append(k)
                if kl_zahl is not None and int(km.group(2)) > kl_zahl:
                    fehler('KERN', '%s stammt aus Klasse %s – auf einer Seite der Klasse %s ist das '
                                   'Vorgriff, keine Wiederholung (TEIL 2.9)' % (k, km.group(2), kl))
    elif typ == STORY_TYP:
        fehler('KERN', 'Story ohne Meta-Tag kernkompetenzen – Kürzel, „passend: …“ oder „keine“ '
                       'eintragen; die Startseite zeigt sie im Mouseover und in der Suche (TEIL 2.11)')
    elif meta.get('fach') == 'mathe' and typ in KERN_TYPEN and \
            meta.get('oberthema') != 'GeoGebra Suite':
        hinweis('KERN', 'Meta-Tag kernkompetenzen fehlt – welche Kernkompetenzen nutzt die Seite? '
                        '(TEIL 2.9, beim Debuggen nachtragen)')
    if meta.get('fach') == 'mathe' and typ in ('Rückblick', 'KA-Vorbereitung') and kern_modus == 'ja' and \
            meta.get('oberthema') != 'GeoGebra Suite':
        if not any('Kernkompetenz' in t for t in tabs) and \
                not re.search(r'Wiederholung\s*(?:·|&middot;)\s*Kernkompetenzen', h):
            hinweis('KERN', '%s ohne Karte „Wiederholung · Kernkompetenzen" (TEIL 2.9)' % typ)
        elif len(kern_meta) < 3:
            hinweis('KERN', '%s: Kernkompetenz-Karte soll mindestens drei Kürzel mischen '
                            '(im Meta-Tag stehen %d)' % (typ, len(kern_meta)))

    # Schritt für Schritt (TEIL 2.7): Engine-Baustein, jeder Schritt mit Lösung, eindeutige Schritt-IDs
    ohne_kommentar = re.sub(r'<!--.*?-->', ' ', h, flags=re.S)
    if typ == SFS_TYP:
        if SFS_MARKE not in h:
            fehler('SFS', 'typ="%s" ohne Engine aus baustein_schritt_fuer_schritt.html' % SFS_TYP)
        elif '%s  (%s' % (SFS_MARKE, SFS_VERSION) not in h:
            hinweis('SFSALT', 'Schritt-für-Schritt-Engine ist nicht die aktuelle Fassung %s – '
                              'Baustein ersetzen' % SFS_VERSION)
        n_schritt = len(re.findall(r'class="schritt"', ohne_kommentar))
        n_loes = len(re.findall(r'class="loesung"', ohne_kommentar))
        if n_schritt == 0:
            fehler('SFS', 'Schritt-für-Schritt-Seite ohne Schritte (div class="schritt")')
        elif n_loes < n_schritt:
            fehler('SFS', '%d Schritte, aber nur %d Lösungen (div class="loesung")' % (n_schritt, n_loes))
        ids = re.findall(r'data-step="([^"]+)"', ohne_kommentar)
        for d in sorted(set(i for i in ids if ids.count(i) > 1)):
            fehler('SFS', 'data-step="%s" mehrfach vergeben – Stände überschreiben sich' % d)
        if 'data-auswertung' not in ohne_kommentar:
            fehler('SFS', 'Auswertungskarte ohne data-auswertung – die Engine füllt sie nicht')
        # v6 (18.12.2026): Rechenaufgaben der Wiederholung mit typischen Fehlern (TEIL 5.7)
        tasks = re.split(r'<div class="task"', ohne_kommentar)[1:]
        ohne = len([x for x in tasks if re.match(r'[^>]*data-type="num"', x) and 'class="fehler"' not in x.split('<div class="task"')[0]])
        if ohne:
            hinweis('TYPFEHLER', '%d Rechenaufgabe(n) der Wiederholung ohne <div class="fehler" data-soll="…"> – '
                                 '1–2 typische Fehler mit gezielter Rückmeldung anlegen (TEIL 2.7, 5.7)' % ohne)
        # Rundung und fehlende Werte in der Wiederholung (22.12.2026, TEIL 0 Nr. 53, 4.6)
        for nr, x in enumerate(re.split(r'(?=<div\b[^>]*\bclass="task")', ohne_kommentar)[1:], 1):
            if not re.match(r'<div\b[^>]*\bdata-type="num"', x):
                continue
            sicht = html.unescape(re.sub(r'<[^>]+>', ' ', re.split(r'<div class="(?:fehler|hilfe|tipp|weg|loesung)', x)[0]))
            if WERT_FEHLT.search(sicht):
                fehler('WERTE', 'Wiederholungsaufgabe %d: im Aufgabentext fehlt ein Wert („%s“) – so nicht lösbar (TEIL 0 Nr. 53)'
                       % (nr, WERT_FEHLT.search(sicht).group(0)))
            for tag in re.findall(r'<[^>]*\bdata-ans="[^"]*"[^>]*>', x):
                ans = re.search(r'data-ans="([^"]*)"', tag).group(1).strip().replace(',', '.').replace('−', '-')
                tol = re.search(r'data-tol="([\d.]+)"', tag)
                bm = re.match(r'^(-?\d+(?:\.\d+)?)/(\d+(?:\.\d+)?)$', ans)
                try:
                    soll = [float(bm.group(1)), float(bm.group(2))] if bm else float(ans)
                except ValueError:
                    continue
                m = _rundung_befund(sicht, '', soll, float(tol.group(1)) if tol else None, 'ftfeld' in tag or bool(bm))
                if m:
                    fehler('RUNDUNG', 'Wiederholungsaufgabe %d: %s (TEIL 4.6)' % (nr, m))
                    break
        # v7 (18.12.2026): „Häufiger Fehler“ je Heft-Schritt (TEIL 2.7, 5.7)
        schritte = [re.split(r'<div class="task"|<section\b|<div class="weg"', x)[0]
                    for x in re.split(r'<div class="schritt"', ohne_kommentar)[1:]]
        ohne_s = len([x for x in schritte if 'class="fehler"' not in x])
        if schritte and ohne_s:
            hinweis('TYPFEHLER', '%d von %d Heft-Schritten ohne <div class="fehler"> – je Rechenschritt den häufigsten Fehler '
                                 'nennen, die Engine zeigt ihn nach dem Aufdecken als „⚠️ Häufiger Fehler“ (TEIL 2.7, 5.7)'
                    % (ohne_s, len(schritte)))
    elif SFS_MARKE in h:
        fehler('TYP', 'Seite nutzt die Schritt-für-Schritt-Engine, trägt aber typ="%s" – '
                      'richtig ist typ="%s" und Suffix _sfs' % (typ, SFS_TYP))
    else:
        titel = re.search(r'<title>(.*?)</title>', h, re.S)
        if titel and re.search(r'schritt\s*f(?:ü|ue)r\s*schritt', titel.group(1), re.I):
            hinweis('SFS', 'Titel nennt „Schritt für Schritt“ – gehört die Seite als _sfs auf '
                           'baustein_schritt_fuer_schritt.html (TEIL 2.7)?')

    # Gruppenarbeit & Gruppen-Check (TEIL 2.10)
    if ('id="gc-box"' in h or GC_MARKE in h) and not ls:     # Baukasten-Lernseiten: in pruefe_lernseite
        if GC_MARKE not in h:
            fehler('GC', 'Teile von baustein_gruppencheck.html ohne dessen Engine')
        else:
            if '%s (%s' % (GC_MARKE, GC_VERSION) not in h:
                hinweis('GCALT', 'Gruppen-Check-Engine ist nicht die aktuelle Fassung %s – '
                                 'Baustein ersetzen' % GC_VERSION)
            gd = re.search(r'var GRUPPE\s*=(.*?)ENDE ANPASSEN', h, re.S)
            if not gd:
                fehler('GC', 'Datenblock var GRUPPE fehlt')
            else:
                if 'ANPASSEN' in gd.group(1):
                    fehler('GC', 'Datenblock GRUPPE noch nicht angepasst (key)')
                checks = re.findall(r"'([^']+)'", (re.search(r'checks:\s*\[(.*?)\]', gd.group(1), re.S)
                                                   or re.search('()', '')).group(1))
                if checks and 'gc-codebox' not in h:
                    fehler('GC', 'GRUPPE.checks gesetzt, aber Codebox (TEIL B) fehlt')
                ohne_kommentar = re.sub(r'<!--.*?-->', '', h, flags=re.S)
                if checks and not re.search(r'GC\.melde\(', ohne_kommentar):
                    fehler('GC', 'Gruppen-Check ohne GC.melde(…) in der Aufgaben-Engine – Sterne werden nie gezählt')
                if checks and 'gc-re-erg' not in h:
                    hinweis('GC', 'Gruppen-Check ohne Teampunkte-Karte (TEIL C)')
            if 'id="gc-box"' in h and 'data-gr="3"' not in h:
                fehler('GC', 'Sozialform-Wahl ohne Gruppengröße 3–7')
    elif not ls and re.search(r'Teampunkte berechnen|id="re-erg"', h) and \
            not re.search(r'von\s*(?:\'\s*\+\s*\w+\s*\+\s*\'\s*)?m(?:ö|oe|&ouml;)glichen', h):
        hinweis('GRUPPE', 'Gruppenergebnis ohne Vergleich mit der Höchstpunktzahl („x von max möglichen“, TEIL 2.10)')

    # Rückblick KA (TEIL 2.8): Engine-Baustein, je Teilaufgabe genau zwei Übungen mit soll + 2 Tipps
    if typ == RBKA_TYP:
        if RBKA_MARKE not in h:
            # Oberstufe: ältere Klausur-Rückblicke mit eigenem Aufbau bleiben (PROJEKT-LANDKARTE)
            (hinweis if not KOLLEGEN and meta.get('klasse', '').strip().upper() in ('EF', 'Q1', 'Q2') else fehler)(
                'RBKA', 'typ="%s" ohne Engine aus baustein_rueckblick_klassenarbeit.html' % RBKA_TYP)
        else:
            if '%s (%s' % (RBKA_MARKE, RBKA_VERSION) not in h:
                hinweis('RBKAALT', 'Rückblick-KA-Engine ist nicht die aktuelle Fassung %s – '
                                   'Baustein ersetzen' % RBKA_VERSION)
            daten = re.search(r'var KA\s*=(.*?)ENDE ANPASSEN', h, re.S)
            if not daten:
                fehler('RBKA', 'Datenblock „ANPASSEN: Daten der Klassenarbeit" (var KA = …) fehlt')
            else:
                d = daten.group(1)
                kern_m = re.search(r'\n\s*kern\s*:\s*\[', d)
                kern_d = d[kern_m.end():] if kern_m else ''
                if kern_m:
                    d = d[:kern_m.start()]
                    eintraege = re.split(r"\{\s*kk:\s*'", kern_d)[1:]
                    if not 2 <= len(eintraege) <= 4:
                        hinweis('KERN', 'KA.kern hat %d Kernkompetenzen – vorgesehen sind 2 bis 4 (TEIL 2.8)'
                                % len(eintraege))
                    for e in eintraege:
                        kid = e.split("'", 1)[0]
                        n_ueb = len(re.findall(r'\bfrage:', e))
                        if n_ueb not in (1, 2):
                            fehler('KERN', 'KA.kern %s hat %d Aufgaben statt 1 oder 2' % (kid, n_ueb))
                        n_soll = len(re.findall(r'\bsoll:\s*\[\s*-?\d+\s*,\s*[1-9]\d*\s*\]', e)) + \
                                 len(re.findall(r"\bart:\s*'zeichen'[^}]*?\bsoll:\s*'[<>=]'", e)) + \
                         len(re.findall(r"\bsoll:\s*'(?![<>=]')[^']+'", e))   # art 'term' (v6)
                        if n_soll < n_ueb:
                            fehler('KERN', 'KA.kern %s: nicht jede Aufgabe hat einen gültigen soll-Wert' % kid)
                        if len(re.findall(r'\btipps:\s*\[', e)) < n_ueb:
                            fehler('KERN', 'KA.kern %s: nicht jede Aufgabe hat tipps' % kid)
                        if kid not in kern_meta:
                            hinweis('KERN', 'KA.kern %s steht nicht im Meta-Tag kernkompetenzen' % kid)
                elif meta.get('fach') == 'mathe':
                    hinweis('KERN', 'Rückblick KA ohne KA.kern – Karte „Fit bleiben" fehlt (TEIL 2.8/2.9)')
                ids = re.findall(r"\bid:\s*'([^']+)'", d)
                for x in sorted(set(i for i in ids if ids.count(i) > 1)):
                    fehler('RBKA', 'Teilaufgabe id="%s" mehrfach vergeben' % x)
                teile = re.split(r"\{\s*id:\s*'", d)[1:]
                for t in teile:
                    tid = t.split("'", 1)[0]
                    n_ueb = len(re.findall(r'\bfrage:', t))
                    if n_ueb != 2:
                        fehler('RBKA', 'Teilaufgabe %s hat %d ähnliche Aufgaben statt genau 2' % (tid, n_ueb))
                    n_soll = len(re.findall(r'\bsoll:\s*\[\s*-?\d+\s*,\s*[1-9]\d*\s*\]', t)) + \
                             len(re.findall(r"\bart:\s*'zeichen'[^}]*?\bsoll:\s*'[<>=]'", t)) + \
                         len(re.findall(r"\bsoll:\s*'(?![<>=]')[^']+'", t))   # art 'term' (v6)
                    if n_soll < n_ueb:
                        fehler('RBKA', 'Teilaufgabe %s: nicht jede Übung hat soll: [Zähler, Nenner] '
                                       'bzw. bei art \'zeichen\' soll: \'<\'|\'>\'|\'=\'' % tid)
                    if len(re.findall(r'\btipps:\s*\[', t)) < n_ueb:
                        fehler('RBKA', 'Teilaufgabe %s: nicht jede Übung hat tipps' % tid)
                    if not re.search(r"\bname:\s*'[^']*[A-Za-zÄÖÜäöü]{3}", t) or \
                       re.search(r"\bname:\s*'(Aufgabe|Teilaufgabe)\s*\d", t):
                        hinweis('RBKA', 'Teilaufgabe %s: Kartentitel soll den Rechentyp beschreiben' % tid)
    elif RBKA_MARKE in h:
        fehler('TYP', 'Seite nutzt die Rückblick-KA-Engine, trägt aber typ="%s" – '
                      'richtig ist typ="%s" und Suffix _rbka' % (typ, RBKA_TYP))


    # Story (TEIL 2.11): Engine-Baustein, je Karte Haupträtsel + genau zwei Umwege, Codewörter
    story = STORY_MARKE in h
    story_daten = re.search(r'var STORY\s*=(.*?)ENDE ANPASSEN', h, re.S)
    story_daten = story_daten.group(1) if story_daten else ''
    story_daten, story_en = _story_ohne_en(story_daten)   # v26: englische Fassung getrennt prüfen
    if typ == STORY_TYP:
        if not story:
            fehler('STORY', 'typ="Story" ohne Engine aus baustein_story.html')
        elif '%s (%s' % (STORY_MARKE, STORY_VERSION) not in h:
            hinweis('STORYALT', 'Story-Engine ist nicht die aktuelle Fassung %s – Baustein ersetzen'
                    % STORY_VERSION)
        if (not name.startswith('baustein_') and not KOLLEGEN
                and os.path.basename(os.path.dirname(os.path.abspath(pfad))) != 'spiele'):
            hinweis('STORYORDNER', 'Story-Seite liegt nicht im Ordner spiele/ der Jahrgangsstufe '
                    '(<fach>/<klassenordner>/spiele/, TEIL 2.11)')
        # Voraussetzungen und Jahr (seit 03.12.2026, TEIL 2.11): Übersichten storys.html/adventskalender.html
        vor = meta.get('voraussetzungen', '').strip()
        if (not vor or 'ANPASSEN' in vor) and not name.startswith('baustein_'):
            fehler('VORAUS', 'Story ohne ausgefülltes Meta-Tag voraussetzungen – Stichpunkte mit Semikolon, '
                             'was für die Rätsel gebraucht wird (TEIL 2.11, Übersicht storys.html)')
        if (meta.get('oberthema', '').strip().lower() == 'adventskalender'
                or name.lower().startswith('adventskalender')) and not name.startswith('baustein_'):
            if not re.fullmatch(r'\d{4}', meta.get('jahr', '').strip()):
                fehler('VORAUS', 'Adventskalender ohne Meta-Tag jahr (z. B. content="2027") – '
                                 'die Übersicht adventskalender.html sortiert danach (TEIL 2.11)')
        # KI-Bilder (seit 30.11.2026, TEIL 2.11): Etikett „KI“ + fachlicher Warnhinweis in intro und ende
        anp = re.search(r'\n[ \t]*ANPASSEN: Daten der Story(.*?)ENDE ANPASSEN', h, re.S)   # ab Zeilenanfang (Story v31: nicht ab dem Kopfkommentar)
        anp = re.sub(r'[A-Za-z0-9+/=]{300,}', '', anp.group(1)) if anp else ''
        anp, anp_en = _story_ohne_en(anp)
        roh = re.search(r'\n[ \t]*ANPASSEN: Daten der Story(.*?)ENDE ANPASSEN', h, re.S)   # ab Zeilenanfang (Story v31: nicht ab dem Kopfkommentar)
        raster = roh and re.search(r'data:image/(?:webp|png|jpe?g|gif)|[\'"](?:UklGR|iVBORw0KGgo|/9j/)', roh.group(1))
        if raster and not name.startswith('baustein_') and 'KEINE KI-BILDER' not in anp:
            warn = r'KI.{0,400}?fachlich|fachlich.{0,400}?\bKI\b'
            if not re.search(r'KI-Bild|>KI<', anp):
                fehler('STORYKI', 'KI-Bilder ohne Kennzeichnung – Etikett „KI“ an jedem Bild, Alt-Text „(KI-Bild)“ '
                                  '(TEIL 2.11; sonst /* KEINE KI-BILDER */)')
            ip, kp = anp.find('intro:'), anp.find('karten:')
            if ip < 0 or kp < ip or not re.search(warn, anp[ip:kp], re.S):
                fehler('STORYKI', 'Startkarte (intro) ohne Hinweis, dass KI-Bilder fachlich ungenau/falsch sein können '
                                  '(TEIL 2.11)')
            ep = anp.rfind('ende:')
            if ep < 0 or not re.search(warn, anp[ep:], re.S):
                fehler('STORYKI', 'Abspann (ende) ohne Hinweis, dass KI-Bilder fachlich ungenau/falsch sein können '
                                  '(TEIL 2.11)')
            if anp_en and not re.search(r'\bAI\b.{0,400}?(?:inaccurate|incorrect|wrong)|(?:inaccurate|incorrect|wrong).{0,400}?\bAI\b',
                                        anp_en, re.S | re.I):
                hinweis('STORYEN', 'STORY.en ohne englischen Hinweis auf KI-Bilder (z. B. „AI pictures … can be '
                                   'inaccurate or wrong“) in intro und ende (TEIL 2.11)')
        if not story_daten:
            fehler('STORY', 'Datenblock „ANPASSEN: Daten der Story" (var STORY = …) fehlt')
        else:
            d = story_daten
            kp = d.find('karten:')
            karten = re.split(r"\{\s*id:\s*'", d[kp:] if kp >= 0 else '')[1:]
            if len(karten) < 2:
                hinweis('STORY', 'Story mit nur %d Karte(n)' % len(karten))
            codes, n_kk = [], 0
            # v20: w(…) gehört nicht in Antwortknöpfe – dort wählt das Antippen die Antwort
            if re.search(r"\{\s*(?:rune:\s*'[^']*',\s*)?t:\s*(?:'[^']*'\s*\+\s*)?w\(", d):
                hinweis('STORY', "w(…) steht in einer Antwort (optionen/blatt/schalter/zeichen) – "
                                 "Antippen wählt dort die Antwort, die Übersetzung erscheint nicht (TEIL 2.11)")
            for t in karten:
                kid = t.split("'", 1)[0]
                n_r = len(re.findall(r'\braetsel:\s*\{', t))
                if n_r != 3:
                    fehler('STORY', 'Karte %s hat %d Rätsel – vorgesehen sind Haupträtsel + genau zwei '
                                    'Umwege' % (kid, n_r))
                if len(re.findall(r'\bgeschichte:', t)) < 3:
                    fehler('STORY', 'Karte %s: Karte und beide Umwege brauchen eine geschichte' % kid)
                if not re.search(r'\bgeschafft:', t):
                    fehler('STORY', 'Karte %s ohne geschafft-Text' % kid)
                n_soll = len(re.findall(r'\bsoll:\s*(?:\[\s*-?\d+\s*,\s*[1-9]\d*\s*\]|\'[^\']+\'|\[\s*\')', t)) + \
                         len(re.findall(r'\boptionen:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r'\bschalter:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r'\bsteine:\s*\[\s*\{', t)) + \
                         len(re.findall(r'\bblatt:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r'\bsterne:\s*\[\s*\[', t)) + \
                         len(re.findall(r'\bzeichen:\s*\[\s*\{', t)) + \
                         len(re.findall(r'\bteilchen:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r"\bart:\s*'suchbild'", t)) + \
                         len(re.findall(r'\bziele:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r'\bstellen:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r"\bwort:\s*['\[]", t)) + \
                         len(re.findall(r"\bsoll:\s*\[\s*\{\s*typ:", t)) + \
                         len(re.findall(r"\bart:\s*'(?:kabel|sortieren|tresor|waage|scheibe|rohre|zahnrad)'", t))   # v30
                # v3: Antwortarten und Rätselgeräte
                for a in re.findall(r"\bart:\s*'([^']*)'", t):
                    if a not in STORY_ARTEN:
                        fehler('STORY', "Karte %s: unbekannte Antwortart '%s'" % (kid, a))
                for um in re.finditer(r"art:\s*'uhr'[^}]*?\bsoll:\s*\[\s*(\d+)\s*,\s*(\d+)\s*\]", t):
                    kl, gr = sorted((int(um.group(1)), int(um.group(2))))
                    if kl < 1 or kl > 12 or gr > 60:
                        fehler('STORY', 'Karte %s: Bruch-Uhr kann %s/%s nicht zeigen – ein Wert höchstens 12 '
                                        '(Stunden), der andere höchstens 60 (Minuten)' % (kid, um.group(1), um.group(2)))
                # v30: neue Rätselgeräte – Pflichtangaben
                for gm in re.finditer(r"\bart:\s*'(drehschalter|tastenfeld|kabel|sortieren|tresor|waage|scheibe|rohre|zahnrad)'", t):
                    anf = t.rfind('raetsel:', 0, gm.start())
                    end = t.find('tipps:', gm.end())
                    seg = t[anf if anf >= 0 else gm.start():end if end >= 0 else len(t)]
                    g = gm.group(1)
                    pflicht = {'drehschalter': r'\b(?:knoepfe|positionen):', 'tastenfeld': r'\bsoll:',
                               'kabel': r'\bpaare:\s*\[', 'sortieren': r'\bkisten:\s*\[[\s\S]*\bkarten:\s*\[',
                               'tresor': r'\bsoll:\s*\[', 'waage': r'\blinks:\s*\[[\s\S]*\bgewichte:\s*\[',
                               'scheibe': r'\bringe:\s*\[\s*\[', 'rohre': r'\bstufen:\s*\[',
                               'zahnrad': r'\bantrieb:[\s\S]*\braeder:\s*\[[\s\S]*\bsoll:'}[g]
                    if not re.search(pflicht, seg):
                        fehler('STORY', "Karte %s: '%s' ohne Pflichtangaben (Lernseiten-Anweisung TEIL 2.11, Doku im "
                                        "Story-Baustein)" % (kid, g))
                    if g == 'zahnrad':
                        zm = re.search(r'\braeder:\s*\[([^\]]*)\][\s\S]*?\bsoll:\s*(\d+)', seg)
                        if zm and zm.group(2) not in re.findall(r'\d+', zm.group(1)):
                            fehler('STORY', "Karte %s: 'zahnrad' – soll %s steht nicht in raeder" % (kid, zm.group(2)))
                    if g == 'rohre':
                        for so in re.finditer(r'\boptionen:\s*\[(.*?)\]\s*\}', seg, re.S):
                            if len(re.findall(r'\bok:\s*true', so.group(1))) != 1:
                                fehler('STORY', "Karte %s: 'rohre' – jede Station braucht genau ein Rohr mit ok: true" % kid)
                for sm in re.finditer(r"\bstrahl:\s*\{\s*bis:\s*(\d+)\s*,\s*teile:\s*(\d+)\s*\}", t):
                    bis, teile = int(sm.group(1)), int(sm.group(2))
                    rest = t[sm.end():]
                    rest = rest[:rest.find('tipps:')] if 'tipps:' in rest else rest
                    for wz, wn in re.findall(r'\bw:\s*\[\s*(\d+)\s*,\s*(\d+)\s*\]', rest):
                        if (int(wz) * teile) % (int(wn) * bis) or int(wz) > int(wn) * bis:
                            fehler('STORY', 'Karte %s: Diamant %s/%s liegt auf keinem Steckplatz des Zahlenstrahls '
                                            '(0 bis %d, %d Teile)' % (kid, wz, wn, bis, teile))
                # v7: Wegwahl – genau eine richtige Option, 2 bis 5 Optionen, bekannte Kennwörter
                for km in re.finditer(r"\bart:\s*'kurs'", t):
                    anf = t.rfind('raetsel:', 0, km.start())
                    end = t.find('tipps:', km.end())
                    seg = t[anf if anf >= 0 else km.start():end if end >= 0 else len(t)]
                    opt = re.search(r'\boptionen:\s*\[(.*?)\]\s*,', seg, re.S)
                    if not opt:
                        fehler('STORY', "Karte %s: 'kurs' ohne optionen" % kid)
                    else:
                        n_opt = len(re.findall(r'\{\s*t:', opt.group(1)))
                        n_ok = len(re.findall(r'\bok:\s*true', opt.group(1)))
                        if n_ok != 1:
                            fehler('STORY', "Karte %s: 'kurs' braucht genau eine richtige Option (ok: true), "
                                            "gefunden %d – mehrere richtige: 'schalter' oder 'karten' mit mehr" % (kid, n_ok))
                        if not 2 <= n_opt <= 5:
                            fehler('STORY', "Karte %s: 'kurs' mit %d Optionen – vorgesehen sind 2 bis 5" % (kid, n_opt))
                        # v13: beim Fahrzeug stehen die Antworten als Schilder am Wegende – lange Sätze passen dort nicht
                        mo = re.search(r"\bmodus:\s*'([^']*)'", seg)
                        if (not mo or mo.group(1) == 'fahrzeug'):
                            texte = re.findall(r"\bt:\s*'((?:[^'\\]|\\.)*)'", opt.group(1))
                            lang = [x for x in texte if len(re.sub(r'\\\(.*?\\\)|<[^>]*>', 'XXXX', x)) > 60]
                            # Formeln brechen nicht um: bei 4–5 Wegen wird eine Spalte am Handy (≈ 90 px) zu schmal
                            breit = [x for x in re.findall(r"\bm\('((?:[^'\\]|\\.)*)'\)", opt.group(1)) if len(x.replace(' ', '')) > 9]
                            if breit and n_opt >= 4:
                                hinweis('STORY', "Karte %s: 'kurs'/'fahrzeug' mit %d Wegen und breiter Formel (%s) – am Handy zu schmal; "
                                                 "höchstens 3 Wege oder kürzere Terme" % (kid, n_opt, breit[0]))
                            if lang:
                                hinweis('STORY', "Karte %s: 'kurs'/'fahrzeug' mit langer Antwort (%d Zeichen) – die Antworten "
                                                 "stehen seit v13 als Schilder am Wegende; kurz fassen oder modus 'gruppe'"
                                        % (kid, max(len(x) for x in lang)))
                    for feld, erlaubt in (('modus', STORY_KURS_MODUS), ('fahrzeug', STORY_FAHRZEUGE),
                                          ('gelaende', STORY_GELAENDE)):
                        fm = re.search(r"\b%s:\s*'([^']*)'" % feld, seg)
                        if fm and fm.group(1) not in erlaubt:
                            fehler('STORY', "Karte %s: unbekannter Wert %s '%s' bei 'kurs'" % (kid, feld, fm.group(1)))
                    # v28: Wegweiser – höchstens 4 Arme, kurze Texte, bekannter Stil
                    if re.search(r"\bmodus:\s*'wegweiser'", seg):
                        if opt and len(re.findall(r'\{\s*t:', opt.group(1))) > 4:
                            fehler('STORY', "Karte %s: 'kurs'/'wegweiser' mit mehr als 4 Armen – höchstens 4" % kid)
                        if opt:
                            lang = [x for x in re.findall(r"\bt:\s*'((?:[^'\\]|\\.)*)'", opt.group(1))
                                    if len(re.sub(r'\\\(.*?\\\)|<[^>]*>', 'XXXX', x)) > 50]
                            if lang:
                                hinweis('STORY', "Karte %s: 'kurs'/'wegweiser' mit langer Armaufschrift (%d Zeichen) – "
                                                 "auf einem Arm höchstens etwa 50 Zeichen" % (kid, max(len(x) for x in lang)))
                        sm2 = re.search(r"\bstil:\s*'([^']*)'", seg)
                        if sm2 and sm2.group(1) not in STORY_WEGWEISER_STIL:
                            fehler('STORY', "Karte %s: 'kurs'/'wegweiser' mit unbekanntem stil '%s' (holz, schild, messing)" % (kid, sm2.group(1)))
                    wm = re.search(r'\bwesen:\s*\[([^\]]*)\]', seg)
                    if wm:
                        for w in re.findall(r"'([^']*)'", wm.group(1)):
                            if w not in STORY_WESEN:
                                fehler('STORY', "Karte %s: unbekanntes Wesen '%s' bei 'kurs'" % (kid, w))
                # v22: Regler verrät sonst beim Schieben die Lösung (sichtbare Zielsterne)
                n_offen = 0
                for rm in re.finditer(r"\bart:\s*'regler'", t):
                    anf = t.rfind('raetsel:', 0, rm.start())
                    end = t.find('tipps:', rm.end())
                    seg = t[anf if anf >= 0 else rm.start():end if end >= 0 else len(t)]
                    if not re.search(r'\bverdeckt:\s*(?:true|false)', seg):
                        n_offen += 1
                if n_offen:
                    hinweis('STORY', "Karte %s: %d× 'regler' ohne verdeckt – sichtbare Sterne verraten beim Schieben die "
                                     "Lösung; verdeckt: true setzen (Punkte in die Frage) oder bewusst verdeckt: false "
                                     "(TEIL 2.11, Engine v22)" % (kid, n_offen))
                # v13: Skala (thermo) – 'marke' ist ein Wert; zu grob gewählt, steht keine Zahl an der Skala
                for sm in re.finditer(r"skala:\s*\{\s*von:\s*(-?[\d.]+),\s*bis:\s*(-?[\d.]+),\s*schritt:\s*\[\s*(\d+)\s*,\s*(\d+)\s*\]"
                                      r"(?:,\s*marke:\s*([\d.]+))?", t):
                    von, bis, sa, sb = float(sm.group(1)), float(sm.group(2)), int(sm.group(3)), int(sm.group(4))
                    mk = float(sm.group(5) or 1)
                    n_mk = sum(1 for i in range(int(round((bis - von) * sb / sa)) + 1)
                               if abs((von + i * sa / sb) / mk - round((von + i * sa / sb) / mk)) < 1e-9)
                    if n_mk < 3:
                        hinweis('STORY', "Karte %s: Skala von %g bis %g mit marke %g – nur %d beschriftete Marke(n); "
                                         "'marke' ist ein Wert (z. B. 0.1), keine Schrittzahl" % (kid, von, bis, mk, n_mk))
                # v8: Symbolwand – 2 bis 4 Nischen, 3 bis 12 Zeichen, jede Nische gültig, Runen bekannt und verschieden
                for wm in re.finditer(r"\bart:\s*'wand'", t):
                    anf = t.rfind('raetsel:', 0, wm.start())
                    end = t.find('tipps:', wm.end())
                    seg = t[anf if anf >= 0 else wm.start():end if end >= 0 else len(t)]
                    ni = re.search(r'\bnischen:\s*\[(.*?)\]\s*,', seg, re.S)
                    n_ni = len(re.findall(r"'(?:[^'\\]|\\.)*'", ni.group(1))) if ni else 0
                    if not 2 <= n_ni <= 4:
                        fehler('STORY', "Karte %s: 'wand' mit %d Nischen – vorgesehen sind 2 bis 4" % (kid, n_ni))
                    ns = [int(x) for x in re.findall(r'\bn:\s*(\d+)', seg)]
                    if not 3 <= len(ns) <= 12:
                        fehler('STORY', "Karte %s: 'wand' mit %d Zeichen (je mit n:) – vorgesehen sind 3 bis 12" % (kid, len(ns)))
                    if any(x >= n_ni for x in ns):
                        fehler('STORY', "Karte %s: 'wand' – ein Zeichen verweist auf eine Nische, die es nicht gibt" % kid)
                    ru = re.findall(r"\brune:\s*'([^']*)'", seg)
                    for x in ru:
                        if x not in STORY_RUNEN:
                            fehler('STORY', "Karte %s: unbekannte Rune '%s' bei 'wand'" % (kid, x))
                    if len(set(ru)) < len(ru):
                        fehler('STORY', "Karte %s: 'wand' – eine Rune ist mehrfach vergeben" % kid)
                # v12: Steinweg – 2 bis 14 Teile, jede Lösung besteht genau aus allen Teilen
                for rm in re.finditer(r"\bart:\s*'reihe'", t):
                    anf = t.rfind('raetsel:', 0, rm.start())
                    end = t.find('tipps:', rm.end())
                    seg = t[anf if anf >= 0 else rm.start():end if end >= 0 else len(t)]
                    te = re.search(r'\bteile:\s*\[(.*?)\]', seg, re.S)
                    teile = re.findall(r"'((?:[^'\\]|\\.)*)'", te.group(1)) if te else []
                    if not 2 <= len(teile) <= 14:
                        fehler('STORY', "Karte %s: 'reihe' mit %d Teilen – vorgesehen sind 2 bis 14" % (kid, len(teile)))
                    so = re.search(r'\bsoll:\s*\[(.*?)\]', seg, re.S)
                    loes = re.findall(r"'((?:[^'\\]|\\.)*)'", so.group(1)) if so else []
                    if not loes:
                        fehler('STORY', "Karte %s: 'reihe' ohne soll (alle richtigen Reihenfolgen als Text)" % kid)
                    def _buchst(x):
                        x = x.upper().replace('Ä', 'AE').replace('Ö', 'OE').replace('Ü', 'UE').replace('ß', 'SS')
                        return sorted(re.sub(r'[^A-Z0-9]', '', x))
                    alle = _buchst(''.join(teile))
                    for x in loes:
                        if _buchst(x) != alle:
                            fehler('STORY', "Karte %s: 'reihe' – die Lösung „%s“ besteht nicht genau aus den Teilen" % (kid, x))
                    # v28.1: satzzeichen nur . ? ! – und Satzanfang nicht schon durch einen Großbuchstaben verraten
                    sz = re.search(r"\bsatzzeichen:\s*'([^']*)'", seg)
                    if sz and sz.group(1) not in ('.', '?', '!'):
                        fehler('STORY', "Karte %s: 'reihe' – satzzeichen „%s“ unbekannt (nur . ? !)" % (kid, sz.group(1)))
                    if not re.search(r'\bsatzanfang:\s*true', seg) and teile and loes:
                        def _n(x): return re.sub(r'[^a-zäöüß0-9]', '', x.lower())
                        erste = set(t2 for t2 in teile for x in loes if _n(x).startswith(_n(t2)))
                        gross = set(t2 for t2 in teile if t2[:1].isupper())
                        if gross and gross <= erste:
                            hinweis('STORY', "Karte %s: 'reihe' – nur das Anfangsteil ist großgeschrieben und verrät den "
                                             "Satzanfang; Teile klein schreiben und satzanfang: true setzen (v28.1)" % kid)
                # v23: Pfeil und Bogen / Stelle zeigen – genau eine richtige Antwort, sinnvolle Anzahl
                for am, feld, lo, hi in (('pfeil', 'ziele', 2, 6), ('zeigen', 'stellen', 2, 12)):
                    for gm in re.finditer(r"\bart:\s*'%s'" % am, t):
                        anf = t.rfind('raetsel:', 0, gm.start()); end = t.find('tipps:', gm.end())
                        seg = t[anf if anf >= 0 else gm.start():end if end >= 0 else len(t)]
                        lm = re.search(r'\b%s:\s*\[(.*?)\]\s*,' % feld, seg, re.S)
                        eintr = re.findall(r'\{[^{}]*\}', lm.group(1)) if lm else []
                        if not lo <= len(eintr) <= hi:
                            fehler('STORY', "Karte %s: '%s' mit %d Einträgen in %s – vorgesehen sind %d bis %d"
                                   % (kid, am, len(eintr), feld, lo, hi))
                        if sum(1 for e in eintr if re.search(r'\bok:\s*true', e)) != 1:
                            fehler('STORY', "Karte %s: '%s' braucht genau eine richtige Antwort (ok: true)" % (kid, am))
                        if am == 'zeigen' and not re.search(r'\bbild:', seg):
                            fehler('STORY', "Karte %s: 'zeigen' ohne bild" % kid)
                        if am == 'zeigen' and not re.search(r'\balt:', seg):
                            hinweis('ALTTEXT', "Karte %s: 'zeigen' ohne alt – ein Satz, was auf dem Bild zu sehen ist (TEIL 7.11)" % kid)
                for gm in re.finditer(r"\bart:\s*'suchbild'", t):
                    anf = t.rfind('raetsel:', 0, gm.start()); end = t.find('tipps:', gm.end())
                    seg = t[anf if anf >= 0 else gm.start():end if end >= 0 else len(t)]
                    if not re.search(r'\balt:', seg):
                        hinweis('ALTTEXT', "Karte %s: 'suchbild' ohne alt – ein Satz, was auf dem Bild zu sehen ist (TEIL 7.11)" % kid)
                # v21: Prismen und Würfel – Modus, Stil, 3 bis 8 Seiten, Lösung muss einstellbar sein
                for pm in re.finditer(r"\bart:\s*'prisma'", t):
                    anf = t.rfind('raetsel:', 0, pm.start())
                    end = t.find('tipps:', pm.end())
                    seg = t[anf if anf >= 0 else pm.start():end if end >= 0 else len(t)]
                    def _q(x):
                        return re.findall(r"'((?:[^'\\]|\\.)*)'", x)
                    mo = re.search(r"\bmodus:\s*'([^']*)'", seg)
                    modus = mo.group(1) if mo else ('luecke' if re.search(r'\bsatz:', seg) else 'wort')
                    if modus not in ('luecke', 'wort', 'wuerfel'):
                        fehler('STORY', "Karte %s: 'prisma' mit unbekanntem modus '%s' (luecke, wort, wuerfel)" % (kid, modus))
                        continue
                    sm = re.search(r"\bstil:\s*'([^']*)'", seg)
                    if sm and sm.group(1) not in ('kristall', 'messing', 'stein', 'holz'):
                        fehler('STORY', "Karte %s: 'prisma' mit unbekanntem stil '%s' (kristall, messing, stein, holz)" % (kid, sm.group(1)))
                    pr = re.search(r'\bprismen:\s*\[(.*)\]', seg, re.S)
                    prismen = []
                    if pr:
                        for pb in re.findall(r'\{([^{}]*)\}', pr.group(1)):
                            se = re.search(r'\bseiten:\s*\[(.*?)\]', pb, re.S)
                            so = re.search(r"\bsoll:\s*'((?:[^'\\]|\\.)*)'", pb)
                            prismen.append((_q(se.group(1)) if se else [], so.group(1) if so else None))
                    wm = re.search(r"\bwort:\s*(?:'((?:[^'\\]|\\.)*)'|\[(.*?)\])", seg, re.S)
                    wort = None
                    if wm:
                        wort = list(wm.group(1)) if wm.group(1) is not None else _q(wm.group(2))
                    if not prismen and wort is not None:          # Kurzform: jedes Prisma trägt alle Buchstaben
                        menge = []
                        ex = re.search(r"\bextra:\s*'([^']*)'", seg)
                        for c in ''.join(wort).upper() + (ex.group(1).upper() if ex else ''):
                            if c.strip() and c not in menge:
                                menge.append(c)
                        if len(menge) > 8:
                            fehler('STORY', "Karte %s: 'prisma' – das Wort hat %d verschiedene Zeichen, ein Prisma hat "
                                            "höchstens 8 Seiten (kürzeres Wort oder prismen angeben)" % (kid, len(menge)))
                        continue
                    if not prismen:
                        fehler('STORY', "Karte %s: 'prisma' ohne prismen (bzw. wort)" % kid)
                        continue
                    dm = re.search(r'\bdrehen:\s*(\d+)', seg)
                    if dm and dm.group(1) not in ('1', '2'):
                        fehler('STORY', "Karte %s: 'prisma' – drehen: %s, erlaubt sind 1 und 2" % (kid, dm.group(1)))
                    zwei = bool(dm and dm.group(1) == '2')
                    if zwei and modus != 'wuerfel':
                        fehler('STORY', "Karte %s: 'prisma' – drehen: 2 gibt es nur bei modus 'wuerfel'" % kid)
                    if zwei and any(len(se) != 6 for se, so in prismen):
                        fehler('STORY', "Karte %s: 'prisma' – Würfel mit drehen: 2 brauchen genau 6 seiten "
                                        "(vorne, unten, hinten, oben, links, rechts)" % kid)
                    if re.search(r'\baufrecht:\s*true', seg) and not zwei:
                        hinweis('STORY', "Karte %s: 'prisma' – aufrecht: true wirkt nur bei Würfeln mit drehen: 2" % kid)
                    if modus in ('wort', 'wuerfel') and len(set(len(se) for se, so in prismen)) > 1:
                        fehler('STORY', "Karte %s: 'prisma' – benachbarte Prismen brauchen gleich viele Seiten (%s)"
                                        % (kid, ', '.join(str(len(se)) for se, so in prismen)))
                    for k, (se, so) in enumerate(prismen):
                        if not 2 <= len(se) <= 8:
                            fehler('STORY', "Karte %s: 'prisma' – Prisma %d hat %d Seiten, vorgesehen sind 2 (Flipkarte) bis 8" % (kid, k + 1, len(se)))
                        elif len(se) == 2 and modus == 'wuerfel':
                            fehler('STORY', "Karte %s: 'prisma' – ein Würfel braucht mindestens 3 Seiten (2 Seiten = Flipkarte, "
                                            "nur bei 'luecke' und 'wort')" % (kid,))
                        if len(set(se)) < len(se):
                            hinweis('STORY', "Karte %s: 'prisma' – Prisma %d hat doppelte Seiten" % (kid, k + 1))
                    if modus == 'luecke':
                        sz = re.search(r"\bsatz:\s*'((?:[^'\\]|\\.)*)'", seg)
                        n_l = sz.group(1).count('{}') if sz else 0
                        if n_l != len(prismen):
                            fehler('STORY', "Karte %s: 'prisma' (luecke) – %d Lücken {} im satz, aber %d Prismen" % (kid, n_l, len(prismen)))
                    if wort is None:
                        if modus == 'wuerfel':
                            fehler('STORY', "Karte %s: 'prisma' (wuerfel) braucht wort (was vorne stehen soll)" % kid)
                        for k, (se, so) in enumerate(prismen):
                            if so is None:
                                fehler('STORY', "Karte %s: 'prisma' – Prisma %d ohne soll" % (kid, k + 1))
                            elif so not in se:
                                fehler('STORY', "Karte %s: 'prisma' – soll '%s' steht auf keiner Seite von Prisma %d" % (kid, so, k + 1))
                        continue
                    if len(wort) != len(prismen):
                        fehler('STORY', "Karte %s: 'prisma' – das Wort hat %d Stellen, aber es gibt %d Prismen" % (kid, len(wort), len(prismen)))
                        continue
                    gl = (lambda a, b: a == b) if modus == 'luecke' else (lambda a, b: a.upper() == b.upper())
                    if modus == 'wuerfel':                          # jede Stelle braucht einen eigenen Würfel mit dem Zeichen
                        frei = {}
                        def _pass(stelle, besucht):
                            for k, (se, so) in enumerate(prismen):
                                if k in besucht or not any(gl(x, wort[stelle]) for x in se):
                                    continue
                                besucht.add(k)
                                if k not in frei or _pass(frei[k], besucht):
                                    frei[k] = stelle
                                    return True
                            return False
                        if not all(_pass(st, set()) for st in range(len(wort))):
                            fehler('STORY', "Karte %s: 'prisma' (wuerfel) – mit diesen Würfeln lässt sich '%s' nicht legen"
                                            % (kid, ''.join(wort)))
                        if len(prismen) < 2:
                            hinweis('STORY', "Karte %s: 'prisma' (wuerfel) mit nur einem Würfel – nichts zu ordnen" % kid)
                    else:
                        for k, (se, so) in enumerate(prismen):
                            if not any(gl(x, wort[k]) for x in se):
                                fehler('STORY', "Karte %s: 'prisma' – Prisma %d hat keine Seite '%s'" % (kid, k + 1, wort[k]))
                # v12: Lückenfelder – 2 bis 6 Zeilen, jede mit soll
                for lm in re.finditer(r"\bart:\s*'luecken'", t):
                    end = t.find('tipps:', lm.end())
                    seg = t[lm.start():end if end >= 0 else len(t)]
                    n_z = len(re.findall(r'\{\s*(?:vor:[^{}]*?)?soll:\s*\[', seg))
                    if not 2 <= n_z <= 6:
                        fehler('STORY', "Karte %s: 'luecken' mit %d Zeilen (je mit soll) – vorgesehen sind 2 bis 6" % (kid, n_z))
                # v14: Fangspiel – 2 bis 6 Sorten, mindestens eine mit ok: true, Ziel und Zeit im Rahmen
                for fm in re.finditer(r"\bart:\s*'fang'", t):
                    anf = t.rfind('raetsel:', 0, fm.start())
                    end = t.find('tipps:', fm.end())
                    seg = t[anf if anf >= 0 else fm.start():end if end >= 0 else len(t)]
                    te = re.search(r'\bteilchen:\s*\[(.*?)\]', seg, re.S)
                    sorten = re.findall(r'\{[^{}]*\}', te.group(1)) if te else []
                    if not 2 <= len(sorten) <= 6:
                        fehler('STORY', "Karte %s: 'fang' mit %d Teilchen-Sorten – vorgesehen sind 2 bis 6" % (kid, len(sorten)))
                    if not any(re.search(r'\bok:\s*true', x) for x in sorten):
                        fehler('STORY', "Karte %s: 'fang' ohne Teilchen mit ok: true" % kid)
                    formen = [re.search(r"\bform:\s*'([^']*)'", x) for x in sorten]
                    for fo in formen:
                        if fo and fo.group(1) not in ('stern', 'kreis', 'dreieck', 'quadrat', 'raute', 'sechseck', 'ypsilon'):
                            fehler('STORY', "Karte %s: 'fang' – unbekannte form '%s'" % (kid, fo.group(1)))
                    if any(formen):                                    # v18: Formen – jede Sorte braucht Form und Farbe, keine doppelt
                        paare = [(re.search(r"\bform:\s*'([^']*)'", x) or [None, ''])[1] + '/' +
                                 (re.search(r"\bfarbe:\s*'([^']*)'", x) or [None, ''])[1] for x in sorten]
                        if not all(formen):
                            fehler('STORY', "Karte %s: 'fang' – bei Formen braucht jede Teilchen-Sorte eine form" % kid)
                        elif len(set(paare)) < len(paare):
                            fehler('STORY', "Karte %s: 'fang' – zwei Sorten mit gleicher Form und Farbe (%s)" % (kid, ', '.join(paare)))
                    for x in sorten:
                        fb = re.search(r"\bfarbe:\s*'([^']*)'", x)
                        if fb and fb.group(1) not in ('violett', 'gruen', 'blau', 'rot', 'gold', 'grau', 'orange'):
                            fehler('STORY', "Karte %s: 'fang' – unbekannte farbe '%s'" % (kid, fb.group(1)))
                    zm = re.search(r'\bziel:\s*(\d+)', seg)
                    if zm and not 3 <= int(zm.group(1)) <= 30:
                        fehler('STORY', "Karte %s: 'fang' mit ziel %s – vorgesehen sind 3 bis 30" % (kid, zm.group(1)))
                    zt = re.search(r'\bzeit:\s*(\d+)', seg)
                    if zt and not 15 <= int(zt.group(1)) <= 90:
                        fehler('STORY', "Karte %s: 'fang' mit zeit %s s – vorgesehen sind 15 bis 90" % (kid, zt.group(1)))
                # v27: Konstruktion – bekannte Soll-Typen, passende Werkzeuge (Kreis/Bogen → Zirkel,
                # Lot/Parallele/Gerade/Strecke → Geodreieck)
                for km2 in re.finditer(r"\bart:\s*'konstruktion'", t):
                    anf = t.rfind('raetsel:', 0, km2.start())
                    end = t.find('tipps:', km2.end())
                    seg = t[anf if anf >= 0 else km2.start():end if end >= 0 else len(t)]
                    typen = re.findall(r"\btyp:\s*'([^']*)'", seg)
                    if not typen:
                        fehler('STORY', "Karte %s: 'konstruktion' ohne soll-Elemente ({ typ: … })" % kid)
                    for ty in typen:
                        if ty not in STORY_KONSTRUKTION:
                            fehler('STORY', "Karte %s: 'konstruktion' mit unbekanntem Soll-Typ '%s'" % (kid, ty))
                    wzm = re.search(r'\bwerkzeuge:\s*\[([^\]]*)\]', seg)
                    wzl = re.findall(r"'([^']*)'", wzm.group(1)) if wzm else ['geodreieck', 'zirkel']
                    if any(ty in ('kreis', 'bogen') for ty in typen) and 'zirkel' not in wzl:
                        fehler('STORY', "Karte %s: 'konstruktion' verlangt Kreis/Bogen, aber werkzeuge ohne 'zirkel'" % kid)
                    if any(ty in ('lot', 'parallele', 'gerade', 'strecke') for ty in typen) and 'geodreieck' not in wzl:
                        fehler('STORY', "Karte %s: 'konstruktion' verlangt Linien, aber werkzeuge ohne 'geodreieck'" % kid)
                # v15: Suchbild – Bild, 1 bis 12 Punkte mit x und y zwischen 0 und 100
                for sm2 in re.finditer(r"\bart:\s*'suchbild'", t):
                    anf = t.rfind('raetsel:', 0, sm2.start())
                    end = t.find('tipps:', sm2.end())
                    seg = t[anf if anf >= 0 else sm2.start():end if end >= 0 else len(t)]
                    if not re.search(r'\bbild:', seg):
                        fehler('STORY', "Karte %s: 'suchbild' ohne bild" % kid)
                    pu = re.search(r'\bpunkte:\s*\[(.*?)\]', seg, re.S)
                    pk = re.findall(r'\{[^{}]*\}', pu.group(1)) if pu else []
                    if not 1 <= len(pk) <= 12:
                        fehler('STORY', "Karte %s: 'suchbild' mit %d Punkten – vorgesehen sind 1 bis 12" % (kid, len(pk)))
                    for x in pk:
                        xy = re.search(r'\bx:\s*([\d.]+)\s*,\s*y:\s*([\d.]+)', x)
                        if not xy or not (0 <= float(xy.group(1)) <= 100 and 0 <= float(xy.group(2)) <= 100):
                            fehler('STORY', "Karte %s: 'suchbild' – Punkt ohne gültige x/y-Angabe (0 bis 100): %s" % (kid, x[:40]))
                if n_soll < n_r:
                    fehler('STORY', 'Karte %s: nicht jedes Rätsel hat soll (bzw. eine Option mit ok: true)' % kid)
                if len(re.findall(r'\btipps:\s*\[', t)) < n_r:
                    fehler('STORY', 'Karte %s: nicht jedes Rätsel hat tipps' % kid)
                if len(re.findall(r'\bweg:', t)) < n_r:
                    fehler('STORY', 'Karte %s: nicht jedes Rätsel hat einen Lösungsweg (weg)' % kid)
                for e in re.findall(r"\beingabe:\s*'([^']*)'", t):
                    if e not in ('formel', 'getrennt', 'gemischt', 'linear'):
                        fehler('STORY', "Karte %s: unbekannte eingabe '%s'" % (kid, e))
                c = re.search(r"\bcode:\s*'([^']*)'", t)
                if not c or not re.sub(r'[^A-Za-z0-9ÄÖÜäöüß]', '', c.group(1)):
                    fehler('STORY', 'Karte %s ohne Codewort (code)' % kid)
                else:
                    codes.append(re.sub(r'[^A-Z0-9ÄÖÜß]', '', c.group(1).upper()))
                haupt = t.split('umwege:', 1)[0]
                if re.search(r"\bkk:\s*'K", haupt):
                    n_kk += 1
            for c in sorted(set(x for x in codes if codes.count(x) > 1)):
                fehler('STORY', 'Codewort %s mehrfach vergeben' % c)
            if meta.get('fach') == 'mathe' and karten and kern_modus == 'ja':
                soll_kk = max(2, -(-len(karten) // 3))
                if n_kk < min(soll_kk, len(karten)):
                    hinweis('KERN', 'Story: %d von %d Haupträtseln mit Kernkompetenz (kk) – vorgesehen ist '
                                    'mindestens ein Drittel, mindestens zwei (TEIL 2.11)' % (n_kk, len(karten)))
                for k in sorted(set(re.findall(r"\bkk:\s*'([^']+)'", d))):
                    if k not in kern_meta:
                        hinweis('KERN', 'Story-kk %s steht nicht im Meta-Tag kernkompetenzen' % k)
            zr = re.search(r'zeitraum:\s*\{([^}]*)\}', d)
            if zr:
                von = re.search(r"von:\s*'([^']*)'", zr.group(1))
                bis = re.search(r"bis:\s*'([^']*)'", zr.group(1))
                for w in (von, bis):
                    if w and not re.match(r'^\d{4}-\d{2}-\d{2}$', w.group(1)):
                        fehler('STORY', "Datum '%s' nicht im Format JJJJ-MM-TT" % w.group(1))
                if von and bis and von.group(1) > bis.group(1):
                    fehler('STORY', 'Zeitraum: von liegt nach bis')
                # v28: nachEnde 'jaehrlich' mit offenBis 'MM-TT'
                ne = re.search(r"nachEnde:\s*'([^']*)'", zr.group(1))
                ob = re.search(r"offenBis:\s*'([^']*)'", zr.group(1))
                if ne and ne.group(1) not in ('sperren', 'offen', 'jaehrlich'):
                    fehler('STORY', "Zeitraum: nachEnde '%s' unbekannt – 'sperren', 'offen' oder 'jaehrlich'" % ne.group(1))
                if ob and not re.match(r'^(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$', ob.group(1)):
                    fehler('STORY', "Zeitraum: offenBis '%s' nicht im Format MM-TT (z. B. '01-10')" % ob.group(1))
                if ob and not (ne and ne.group(1) == 'jaehrlich'):
                    hinweis('STORY', "Zeitraum: offenBis wirkt nur mit nachEnde: 'jaehrlich'")
                if (re.search(r"\bart:\s*'advent'", d) and not name.startswith('baustein_')
                        and not (ne and ne.group(1) == 'jaehrlich')):
                    hinweis('ADVENTJAHR', "Adventskalender mit Zeitraum, aber nicht jährlich – Vorgabe ist "
                                          "nachEnde: 'jaehrlich', offenBis: '01-10' (TEIL 2.11)")
                for w in re.findall(r"\bab:\s*'([^']*)'", d):
                    if not re.match(r'^\d{4}-\d{2}-\d{2}$', w):
                        fehler('STORY', "Freischalttag '%s' nicht im Format JJJJ-MM-TT" % w)
                if not re.search(r"\bvorschau:\s*'[^']+'", d):
                    fehler('STORY', 'Zeitraum ohne Freischaltcode (vorschau) – die Lehrkraft kann die Story '
                                    'nicht jederzeit testen (TEIL 2.11)')
            # v26: englische Fassung (STORY.en) – Pflicht für neue Storys außer in Sprachfächern
            sf = re.search(r'\bsprachfach:\s*(true|false)', d)
            sprachfach = (sf.group(1) == 'true') if sf else \
                meta.get('fach', '').strip().lower().startswith(SPRACHFAECHER)
            if not name.startswith('baustein_'):
                if story_en and not sprachfach and not meta.get('titel-en', '').strip():
                    hinweis('STORYEN', 'Meta-Tag titel-en fehlt – englischer Titel für die Startseite (TEIL 3.9)')
                if sprachfach and story_en:
                    hinweis('STORYEN', 'Sprachfach: STORY.en wird nicht benutzt (dort schaltet nur die Bedienung um) '
                                       '– entfernen (TEIL 2.11)')
                elif not sprachfach and not story_en:
                    pass
                elif not sprachfach:
                    km = re.search(r'\bkarten\s*:\s*\[', story_en)
                    en_k = _liste_objekte(story_en[km.end() - 1:_klammer_ende(story_en, km.end() - 1)]) if km else []
                    if len(en_k) != len(karten):
                        hinweis('STORYEN', 'STORY.en hat %d Karte(n), STORY hat %d – gleiche Reihenfolge, je Karte ein '
                                           'Eintrag' % (len(en_k), len(karten)))
                    for nr, (tk, te) in enumerate(zip(karten, en_k), 1):
                        fehlt = [fn for fn, mind in (('titel', 1), ('geschichte', 3), ('frage', 3), ('geschafft', 1))
                                 if len(re.findall(r'\b%s\s*:' % fn, te)) < mind]
                        if re.search(r"\bart:\s*'(?:text|luecken)'", tk) and not re.search(r'\b(?:soll|zeilen)\s*:', te):
                            fehlt.append('soll (Text-Antwort)')
                        if fehlt:
                            hinweis('STORYEN', 'STORY.en, Karte %d: fehlt %s (Karte und beide Umwege)'
                                    % (nr, ', '.join(fehlt)))
                    def _ohne_karten(t):
                        m = re.search(r'\bkarten\s*:\s*\[', t)
                        return t if not m else t[:m.start()] + t[_klammer_ende(t, m.end() - 1):]
                    oben_de, oben_en = _ohne_karten(d), _ohne_karten(story_en)
                    for feld in ('titel', 'untertitel', 'intro', 'ende'):
                        if re.search(r'(?<![\w.])%s\s*:' % feld, oben_de) and not re.search(r'(?<![\w.])%s\s*:' % feld, oben_en):
                            hinweis('STORYEN', 'STORY.en ohne %s' % feld)
            fc = re.search(r"\bvorschau:\s*'([^']+)'", d)
            if fc and re.sub(r'[^A-Z0-9ÄÖÜß]', '', fc.group(1).upper()) in codes:
                fehler('STORY', 'Freischaltcode ist zugleich Codewort einer Karte')
            tc = re.search(r"\btestcode:\s*'([^']+)'", d)
            if tc and any(c + 'S' in codes for c in codes):
                fehler('STORY', 'Ein Codewort ist ein anderes Codewort + S – mit Testcode nicht eindeutig '
                                '(Test-Codewörter enden auf S)')
            if tc:
                tcn = re.sub(r'[^A-Z0-9ÄÖÜß]', '', tc.group(1).upper())
                if tcn in codes:
                    fehler('STORY', 'Testcode ist zugleich Codewort einer Karte')
                if fc and tcn == re.sub(r'[^A-Z0-9ÄÖÜß]', '', fc.group(1).upper()):
                    fehler('STORY', 'Testcode und Freischaltcode der Lehrkraft sind gleich')
            if re.search(r"\b(?:kktag|Kernkompetenz\s*·)", h):
                fehler('STORY', 'Kernkompetenzen werden den SuS angezeigt – nur im Meta-Tag/Datenblock (TEIL 2.11)')
    elif story:
        fehler('TYP', 'Seite nutzt die Story-Engine, trägt aber typ="%s" – richtig ist typ="Story" '
                      'und Suffix _story' % typ)

    # Lernwelt (TEIL 2.14, seit 10.12.2026): Engine aus dem Baustein, nur das Basislager auf der Startseite,
    # Datenblock WELT auf allen Seiten gleich (Bit-Reihenfolge = Codes der Kinder)
    lwelt = LWELT_MARKE in h
    if typ == LWELT_TYP and not name.startswith('baustein_'):
        if not lwelt or LWELT_CSS_MARKE not in h:
            fehler('LW', 'typ="Lernwelt" ohne Engine (CSS- und JS-Teil) aus baustein_lernwelt.html')
        elif '%s  (%s' % (LWELT_MARKE, LWELT_VERSION) not in h:
            hinweis('LWALT', 'Lernwelt-Engine ist nicht die aktuelle Fassung %s – mit bauen.py neu setzen' % LWELT_VERSION)
        wm = LWELT_WELT.search(h)
        welt = wm.group(0) if wm else ''
        if not welt:
            fehler('LW', 'Datenblock var WELT = {…}; fehlt')
        else:
            bm = re.search(r'\bbits\s*:\s*\[(.*?)\]', welt, re.S)
            bits = re.findall(r"'([^']+)'", bm.group(1)) if bm else []
            if not bits:
                fehler('LW', 'WELT.bits fehlt oder ist leer')
            if len(bits) != len(set(bits)):
                fehler('LW', 'WELT.bits enthält eine Stufe doppelt')
            # Challenge-Ort (Engine v2.6, TEIL 2.18): jede Lernwelt hat einen, sein Häkchen steht in bits und nie in pflicht
            if not challenge_gleich(h):
                fehler('CHGLEICH', 'Challenge-Blöcke der Lernwelt-Engine weichen von baustein_challenge.html ab')
            if not re.search(r"id\s*:\s*'challenge'", welt):
                hinweis('CHALLENGE', 'Lernwelt ohne Challenge-Ort – WELT.orte mit id challenge, Seite mit LW.challenge (TEIL 2.18)')
            elif 'CH' not in bits:
                fehler('CHALLENGE', "Challenge-Ort ohne Häkchen – 'CH' hinten an WELT.bits anhängen (TEIL 2.18)")
            pm = re.search(r'\bpflicht\s*:\s*\[(.*?)\]', welt, re.S)
            if pm and "'CH'" in pm.group(1):
                fehler('CHALLENGE', "'CH' steht in WELT.pflicht – die Challenge ist immer freiwillig (TEIL 2.18)")
            # Engine v2.10: wahlpflicht = [['AN-FA', 'AN-FB'], …] – aus jeder Gruppe zählt ein Häkchen
            wp = re.search(r'\bwahlpflicht\s*:\s*\[((?:\s*\[[^\]]*\]\s*,?)*)\s*\]', welt)
            if re.search(r'\bwahlpflicht\s*:', welt) and not wp:
                fehler('LW', "WELT.wahlpflicht ist keine Liste von Gruppen – richtig: [['AN-FA', 'AN-FB'], …]")
            da = set()
            for gr in re.findall(r'\[([^\]]*)\]', wp.group(1)) if wp else []:
                ids = re.findall(r"['\"]([^'\"]+)['\"]", gr)
                if len(ids) < 2:
                    fehler('LW', 'WELT.wahlpflicht: die Gruppe [%s] hat keine zwei Stufen zur Wahl' % ', '.join(ids))
                for k in ids:
                    if k == 'CH':
                        fehler('CHALLENGE', "'CH' steht in WELT.wahlpflicht – die Challenge ist immer freiwillig (TEIL 2.18)")
                    elif bits and k not in bits:
                        fehler('LW', 'WELT.wahlpflicht nennt %s, das nicht in WELT.bits steht' % k)
                    if k in da:
                        fehler('LW', 'WELT.wahlpflicht nennt %s zweimal' % k)
                    da.add(k)
            cm = re.search(r'\nvar CHALLENGE = \{.*?\n\};', h, re.S)
            if cm:
                gm = re.search(r'\n  gegenden\s*:\s*\[(.*?)\n  \]', welt, re.S)
                soll_ids = re.findall(r"\{ id:'([^']+)'", gm.group(1)) if gm else []
                ist_ids = re.findall(r"\n    \{ id:'([^']+)'", cm.group(0))
                if soll_ids != ist_ids:
                    fehler('CHALLENGE', 'Challenge-Runden (%s) passen nicht zu den Bereichen in WELT.gegenden (%s)'
                           % (', '.join(ist_ids), ', '.join(soll_ids)))
            if len(bits) > LWELT_MAX_BITS:
                fehler('LW', 'WELT.bits hat %d Häkchen – der Code fasst höchstens %d' % (len(bits), LWELT_MAX_BITS))
            for feld in ('voraus', 'namen'):
                fm = re.search(r'\b%s\s*:\s*\{(.*?)\n\s*\}' % feld, welt, re.S)
                for k in re.findall(r"'([A-Z0-9-]+)'\s*:", fm.group(1) if fm else ''):
                    if bits and k not in bits:
                        fehler('LW', 'WELT.%s nennt %s, das nicht in WELT.bits steht' % (feld, k))
            for k in re.findall(r"stufen\s*:\s*\[([^\]]*)\]", welt):
                for s in re.findall(r"'([^']+)'", k):
                    if bits and s not in bits:
                        fehler('LW', 'WELT.gegenden bzw. WELT.orte nennt die Stufe %s, die nicht in WELT.bits steht' % s)
            # v2.4: rueckblick an einer Stufe – Ids aus WELT.bits, mit Namen und einer Seite (Gegend oder Ort mit stufen)
            wn = re.search(r'\bnamen\s*:\s*\{(.*?)\n?\s*\}', welt, re.S)
            namen = re.findall(r"['\"]([\w-]+)['\"]\s*:", wn.group(1)) if wn else []
            seiten_stufen = set(re.findall(r"['\"]([^'\"]+)['\"]", ' '.join(re.findall(r'\bstufen\s*:\s*\[([^\]]*)\]', welt))))
            rohdaten = re.sub(r'/\*.*?\*/|^\s*//[^\n]*', ' ', LWELT_ENGINE_BLOCK.sub(' ', js), flags=re.S | re.M)
            for r in sorted(set(re.findall(r"['\"]([^'\"]+)['\"]", ' '.join(re.findall(r'\brueckblick[\'"]?\s*:\s*\[([^\]]*)\]', rohdaten))))):
                if r not in bits:
                    fehler('LW', 'rueckblick nennt %s, das nicht in WELT.bits steht' % r)
                elif r not in namen:
                    fehler('LW', 'rueckblick nennt %s, das in WELT.namen keinen Namen hat' % r)
                elif r not in seiten_stufen:
                    hinweis('LW', 'rueckblick nennt %s, aber kein Ort in WELT.orte hat es in stufen – der Hinweis bleibt ohne Link' % r)
            ordner = os.path.dirname(os.path.abspath(pfad))
            bl = re.search(r"\bbasislager\s*:\s*'([^']+)'", welt)
            bl = bl.group(1) if bl else ''
            hub = 'name="hubignore"' in h[:16384]
            if not bl:
                fehler('LW', 'WELT.basislager fehlt')
            elif bl == name:
                kenn = lwelt_kennung(pfad)
                for meldung in (lwelt_eindeutig(pfad, kenn) if kenn else []):
                    fehler('LWEINDEUTIG', meldung)
                for feld in ('schluessel', 'kurz', 'salz'):
                    if kenn and not kenn[feld]:
                        fehler('LWEINDEUTIG', 'WELT.%s fehlt' % feld)
                if hub:
                    fehler('LW', 'Basislager trägt hubignore – es ist die einzige Seite der Lernwelt auf der Startseite')
                # Übersicht lernwelten.html (seit 11.12.2026, TEIL 2.14): Voraussetzungen und Umfang im Basislager
                vor = meta.get('voraussetzungen', '').strip()
                if not vor or 'ANPASSEN' in vor:
                    fehler('VORAUS', 'Basislager ohne ausgefülltes Meta-Tag voraussetzungen – Stichpunkte mit Semikolon, '
                                     'was die Kinder mitbringen müssen (TEIL 2.14, Übersicht lernwelten.html)')
                if not meta.get('umfang', '').strip():
                    fehler('VORAUS', 'Basislager ohne Meta-Tag umfang (z. B. content="6 Doppelstunden") – '
                                     'steht auf der Übersicht lernwelten.html (TEIL 2.14)')
            else:
                if not hub:
                    fehler('LW', 'Seite der Lernwelt ohne <meta name="hubignore"> in den ersten 16 KB – '
                                 'nur das Basislager erscheint auf der Startseite')
                bp = os.path.join(ordner, bl)
                if not os.path.isfile(bp):
                    fehler('LW', 'Basislager %s fehlt im selben Ordner' % bl)
                else:
                    bw = LWELT_WELT.search(io.open(bp, encoding='utf-8', errors='replace').read())
                    if not bw or bw.group(0) != welt:
                        fehler('LW', 'Datenblock WELT weicht vom Basislager ab – Bit-Reihenfolge und Freischalten '
                                     'müssen auf allen Seiten gleich sein (bauen.py neu laufen lassen)')
            for s in re.findall(r"\bseite\s*:\s*'([^']+)'", welt):
                if not os.path.isfile(os.path.join(ordner, s)):
                    hinweis('LW', 'WELT verweist auf %s – Datei fehlt im Ordner der Lernwelt' % s)
            # v2.3/v2.3.1 (seit 18.12.2026, TEIL 2.14): Szenario nur aus den festen Vorlagen, Abweichungen nur bekannte Felder
            for meldung in lwelt_szenario_funde(welt):
                fehler('LWSZENARIO', meldung)
        if re.search(r'--(?:orange|lw-akz)(?:-dark|-light|-dunkel|-hell)?\s*:', LWELT_CSS_BLOCK.sub(' ', css)) or \
                re.search(r"setProperty\(\s*['\"]--(?:orange|lw-akz)|data-lw-farbe", LWELT_ENGINE_BLOCK.sub(' ', js)):
            fehler('LWSZENARIO', 'Lernwelt-Seite setzt Farben der Engine selbst (--lw-akz, --orange …) – der Akzent kommt nur '
                                 'aus WELT.szenario (Engine v2.3.1, TEIL 2.2/2.14)')
        if 'sessionStorage' not in h or re.search(r'\blocalStorage\b', _js_ohne_kommentare(js)):
            fehler('LW', 'Lernwelt speichert nicht nur im sessionStorage (TEIL 6)')
        # Engine v2.1: Aufgabentyp bruch, v2.4: term und umformen, v2.10: lgs brauchen das Formeltool (TEIL 4.7)
        # Engine v2.5: Graphen – Ids, modus und Textbeschreibungen
        for meldung in lwelt_graph_funde(h, js):
            fehler('LW', meldung + ' (TEIL 2.14, Engine ab v2.5)')
        if re.search(r"typ\s*:\s*['\"](?:bruch|term|umformen|quadratisch|lgs)['\"]|dezimal\s*:\s*true", LWELT_ENGINE_BLOCK.sub(' ', h)) and FT_MARKE not in h:
            fehler('LW', "Aufgabe typ:'bruch', 'term', 'umformen', 'quadratisch' oder 'lgs' oder Division mit dezimal:true ohne Formeltool – baustein_formeltool.html "
                         "in den <head> (bauen.py, TEIL 2.14/4.7)")
    elif lwelt and not name.startswith('baustein_'):
        fehler('TYP', 'Seite nutzt die Lernwelt-Engine, trägt aber typ="%s" – richtig ist typ="Lernwelt" '
                      'und Suffix _lw' % typ)

    # Zeichenfeld (ANHANG A.2): nur aus dem Baustein, aktuelle Fassung, einmal
    if ZF_MARKE in h:
        if '%s (%s' % (ZF_MARKE, ZF_VERSION) not in h:
            hinweis('ZFALT', 'Zeichenfeld ist nicht die aktuelle Fassung %s – Baustein ersetzen (ANHANG A.2)' % ZF_VERSION)
        if h.count(ZF_MARKE) != 1:
            fehler('ZF', 'Zeichenfeld-Baustein mehrfach eingesetzt – einmal unverändert in den <head> (ANHANG A.2)')
    elif (re.search(r'\bZF\.feld\(|\bmountZeichenfeld\(', RG_BLOCK.sub(' ', js))   # Rätselgeräte: ZF nur bei 'konstruktion'
          or re.search(r"\bart:\s*'konstruktion'", h)):
        fehler('ZF', 'Zeichenfeld genutzt, aber baustein_zeichenfeld.html fehlt – Block unverändert in den <head> setzen '
                     '(ANHANG A.2; Story: Engine v27)')

    # Rätselgeräte (seit Story-Engine v31): nur aus dem Baustein, aktuelle Fassung, einmal
    if RG_MARKE in h:
        if '%s (%s' % (RG_MARKE, RG_VERSION) not in h:
            hinweis('RGALT', 'Rätselgeräte sind nicht die aktuelle Fassung %s – Baustein ersetzen '
                             '(baustein_raetselgeraete.html)' % RG_VERSION)
        if h.count(RG_MARKE) != 1:
            fehler('RG', 'Rätselgeräte-Baustein mehrfach eingesetzt – einmal unverändert in den <head>')
    if RG_MARKE in h and not rg_genutzt(h) and 'BAUSTEIN: Story-Engine' not in h \
            and not os.path.basename(pfad).startswith('baustein_'):
        hinweis('RG', 'Baustein Rätselgeräte steht in der Seite, aber keine Aufgabe nutzt form:\'geraet\' – rund 360 KB umsonst; '
                      'ls_/ue_ueberfuehren.py --aktualisieren entfernt ihn')
    if RG_MARKE not in h and rg_genutzt(h) and not os.path.basename(pfad).startswith('baustein_'):
        fehler('RG', 'form:\'geraet\' ohne Baustein Rätselgeräte – ls_ueberfuehren.py bzw. ue_/sw_ueberfuehren.py '
                     '--aktualisieren setzt ihn ein (TEIL 4.9)')
    elif RG_MARKE not in h and re.search(r'\bvar\s+RG\s*=\s*RG_BAU\(', js):
        fehler('RG', 'Rätselgeräte genutzt (RG_BAU), aber baustein_raetselgeraete.html fehlt – Block unverändert in den '
                     '<head> setzen (Story: nachruesten_vorlage.py --story)')

    # Formeltool (TEIL 4.7): nur aus dem Baustein, aktuelle Fassung
    if FT_MARKE in h:
        if '%s (%s' % (FT_MARKE, FT_VERSION) not in h:
            hinweis('FTALT', 'Formeltool ist nicht die aktuelle Fassung %s – Baustein ersetzen' % FT_VERSION)
    elif re.search(r'\bFT\.feld\(', LWELT_ENGINE_BLOCK.sub(' ', js)) or 'class="ft-zeile"' in h:
        fehler('FT', 'Formeltool genutzt, aber baustein_formeltool.html fehlt – unverändert in den <head> setzen')

    # Langtext (TEIL 4.8): nur aus dem Baustein, aktuelle Fassung, einmal
    if LT_MARKE in h:
        if '%s (%s' % (LT_MARKE, LT_VERSION) not in h:
            hinweis('LTALT', 'Langtext-Baustein ist nicht die aktuelle Fassung %s – Baustein ersetzen bzw. Seite mit dem '
                             'Überführungs-Skript aktualisieren (TEIL 4.8)' % LT_VERSION)
        if h.count(LT_MARKE) != 1:
            fehler('LT', 'Langtext-Baustein mehrfach eingesetzt – einmal unverändert in den <head> (TEIL 4.8)')
    elif re.search(r'\bLT\.feld\(', js) or re.search(r"\bform:\s*'langtext'", h):
        fehler('LT', 'Langtext genutzt, aber baustein_langtext.html fehlt – Block unverändert in den <head> setzen (TEIL 4.8)')

    # Bruchrechnung Klasse 5–10 (TEIL 4.7, seit 07.12.2026): kein Freitextfeld ohne Formeltool –
    # Brüche nur in getrennte Felder oder ins Formeltool. Nur HINWEIS: Bestand wird nicht von
    # selbst umgestellt, beim Debuggen fragt Claude.
    # Bruch-Thema: Oberthema, Thema oder Pfad (Stichwörter allein zählen nicht – zu breit);
    # GeoGebra-Seiten nicht: dort wird in GeoGebra eingegeben.
    thema_txt = ' '.join([meta.get('oberthema', ''), meta.get('thema', ''), pfad]).lower()
    if (kl_zahl is not None and 5 <= kl_zahl <= 10 and re.search(r'br[uü]ch', thema_txt)
            and typ != EXAM_TYP and meta.get('oberthema') != 'GeoGebra Suite'):
        frei = 0
        ohne_kom = re.sub(r'<!--.*?-->', ' ', eigen, flags=re.S)
        html_ohne_js = re.sub(r'<script.*?</script>', ' ', ohne_kom, flags=re.S)
        js_ok = _js_ohne_kommentare(js)
        if FT_MARKE not in h:
            # auch <input …> in JS-Zeichenketten; getrennte Zähler/Nenner-Felder zählen nicht
            frei += len([m for m in re.finditer(r'<input\b[^>]*>', ohne_kom)
                         if not re.search(r'type="(?:checkbox|radio|button|submit|range|hidden|color|number)"'
                                          r'|inputmode="(?:numeric|decimal)"|class="unit"|placeholder="Einheit"'
                                          r'|aria-label="(?:\'\+SP\(\'|\$\{SP\(`)?(?:Zähler|Nenner|Ganze|Numerator|Denominator)', m.group(0))])
            frei += len(re.findall(r'createElement\([\'"]input[\'"]\)', js_ok))
        else:
            # Engines (Rückblick KA, Story): art 'bruch'/'zahl' ohne eingabe = einfaches Textfeld
            for m in re.finditer(r"\bart:\s*'(?:bruch|zahl)'", js_ok):
                a = js_ok.rfind('{', 0, m.start())
                b = js_ok.find('}', m.end())
                if 'eingabe:' not in js_ok[a:b] and 'schloss:' not in js_ok[a:b]:
                    frei += 1
            # Schritt für Schritt: Wiederholung mit input.in statt span.ftfeld
            frei += len([t for t in re.findall(r'<input\b[^>]*class="in\b[^>]*>', html_ohne_js) if not re.search(r'inputmode="(?:numeric|decimal)"', t)])
        if frei:
            hinweis('FTBRUCH', 'Bruchrechnung (Klasse 5–10): %d Freitextfeld(er) ohne Formeltool – '
                               'Brüche nur in getrennte Felder oder ins Formeltool (TEIL 4.7); '
                               'bei bestehenden Seiten nachfragen, ob umgestellt wird' % frei)

    if typ == 'Test' and 'TESTZEIT_MIN' not in js:
        fehler('TIMER', 'Wissenstest ohne Orientierungstimer-Konstante TESTZEIT_MIN')

    # Operatoren (TEIL 3.2a): die aufgehobene Hausregel „bestimme = kein Rechenweg“ darf
    # auf keiner Seite mehr erklärt werden – bestimmen/ermitteln verlangen das Vorgehen.
    alt_op = re.search(r'(?:[Bb]estimm|[Ee]rmittl)\w*[^.!?<]{0,80}?(?:kein(?:en)?\s+Rechenweg|ohne\s+Rechenweg)',
                       text)
    if alt_op:
        fehler('OPERATOR', '„%s" – aufgehobene Regel: bei bestimmen/ermitteln ist das Vorgehen '
                           'darzustellen, nur der Weg ist frei (TEIL 3.2a)' % alt_op.group(0).strip()[:90])

    if meta.get('klasse') in ('EF', 'Q1', 'Q2'):
        aufgaben = len(re.findall(r'class="aufgabe"', h))
        kennz = len(re.findall(r'class="(?:kennz|op-tags)"', h))
        if kennz == 0 and aufgaben:
            fehler('KENNZ', 'Oberstufe ohne Kennzeichnung (Hilfsmittel/Lösungsart)')
        elif aufgaben and kennz < aufgaben:
            hinweis('KENNZ', '%d Aufgaben-Blöcke, aber nur %d Kennzeichnungs-Zeilen – '
                             'prüfen, ob jede Aufgabenkarte eine hat' % (aufgaben, kennz))
        if lwelt:
            alle, ohne = lwelt_aufgaben(js)
            if alle and ohne == alle:
                fehler('KENNZ', "Lernwelt der Oberstufe ohne Kennzeichnung – tags:['ohne Hilfsmittel', 'rechnerisch'] an jeder Aufgabe (TEIL 3.2)")
            elif ohne:
                hinweis('KENNZ', '%d von %d Aufgaben der Lernwelt ohne tags (Hilfsmittel, Lösungsart)' % (ohne, alle))
            if not re.search(r'<body\b[^>]*data-anrede="sie"', h, re.I):
                fehler('ANREDE', 'Lernwelt der Oberstufe ohne <body data-anrede="sie"> (TEIL 3.7)')
        sfs = SFS_MARKE in h
        if sfs and 'data-anrede="sie"' not in h:
            fehler('ANREDE', 'Schritt-für-Schritt-Seite der Oberstufe ohne <body data-anrede="sie"> (TEIL 3.7)')
        if story and not re.search(r'<body\b[^>]*data-anrede="sie"', h):
            fehler('ANREDE', 'Story der Oberstufe ohne <body data-anrede="sie"> (TEIL 3.7)')
        if story:
            # Engine-Texte schalten über data-anrede um; geprüft werden Seitentext und Datenblock
            du = _du_formen(re.sub(r'<script>.*?</script>', ' ', eigen, flags=re.S), story_daten, True)
        elif lwelt:
            # Lernwelt (Engine v2.5): Engine-Texte schalten über data-anrede um; geprüft werden Seitentext und deutsche Daten
            # (Zeichenfeld-Engine ebenso: Sie über data-anrede)
            ld = re.sub(re.escape(ZF_MARKE) + r'.*?ENDE BAUSTEIN Zeichenfeld-Engine', ' ', js, flags=re.S)
            du = _du_formen(re.sub(r'<script\b.*?</script>', ' ', eigen, flags=re.S), lwelt_daten(ld)[0], True)
        elif ls:
            # Engine-Texte schalten über data-anrede um; geprüft wird nur der deutsche Datenblock
            lt = ls_teile(h)
            ld = _story_ohne_en(h[lt[3][1]:lt[3][2]])[0] if lt else ''
            du = _du_formen('', ld, True)
        elif ue:
            # Übungs-Engine: Texte schalten über data-anrede um; geprüft wird nur der Datenblock ohne Kommentare
            ut = ls_teile(h, UE_TEILE)
            ud = re.sub(r'/\*.*?\*/', ' ', _story_ohne_en(h[ut[3][1]:ut[3][2]])[0], flags=re.S) if ut else ''
            du = _du_formen('', ud, True)
        elif sw:
            # Schreibwerkstatt-Engine: Anrede folgt der Klasse (Engine setzt data-anrede); geprüft wird nur der
            # deutsche Datenblock ohne Kommentare und ohne die Hinweise an die KI (ki: …, an die KI gerichtet)
            st = ls_teile(h, SW_TEILE)
            sd = re.sub(r'/\*.*?\*/', ' ', _story_ohne_en(h[st[3][1]:st[3][2]])[0], flags=re.S) if st else ''
            sd = re.sub(r'"ki"\s*:\s*"(?:[^"\\]|\\.)*"|\bki\s*:\s*\'(?:[^\'\\]|\\.)*\'', ' ', sd)
            du = _du_formen('', sd, True)
        elif exam:
            du = _du_formen('', exam_inhalt, True)
            if not re.search(r"\banrede:\s*'sie'", exam_inhalt):
                fehler('ANREDE', "EXAM der Oberstufe ohne anrede: 'sie' im EXAM-INHALT (TEIL 3.7)")
        else:
            du = _du_formen(eigen, js, not sfs)
        if du:
            zahl = {}
            for w in du:
                zahl[w] = zahl.get(w, 0) + 1
            fehler('ANREDE', 'Oberstufe wird gesiezt (TEIL 3.7) – Du-Formen gefunden: ' +
                   ', '.join('„%s" ×%d' % (w, n) for w, n in sorted(zahl.items(), key=lambda x: -x[1])))

    # Ablaufplan (TEIL 3.8): eingeklappter <details class="plan"> über der Reiterleiste
    koerper = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
    koerper = koerper[koerper.find('<body'):] if '<body' in koerper else koerper
    # Als Ablaufplan gilt eine Tabelle mit Zeit-/Dauer-Spalte oder der Wortlaut „Ablaufplan“ –
    # nicht jede Tabelle mit der CSS-Klasse ablauf (Merk-Tabellen). Ausgenommen sind Lehrerseiten
    # und Seiten ohne <meta name="typ"> (Orga-/Workshop-Skripte): dort ist der Plan Inhalt eines
    # eigenen Reiters.
    zeitplan = any(re.search(r'<th>\s*(?:Zeit|Dauer)\s*</th>', t)
                   for t in re.findall(r'<table\b.*?</table>', koerper, re.S))
    if 'lehrer' not in name.lower() and '<meta name="typ"' in text and (
            zeitplan or re.search(r'Ablaufplan|So läuft die (?:Doppel)?[Ss]tunde', koerper)):
        plan = re.search(r'<details\b[^>]*class="[^"]*\bplan\b[^"]*"[^>]*>', koerper)
        reiter = re.search(r'<(?:nav|div)\b[^>]*(?:class="[^"]*\btabs\b|role="tablist")', koerper)
        karte = re.search(r'<(?:section|div)\b[^>]*class="[^"]*\bcard\b', koerper)
        oben = min([m.start() for m in (reiter, karte) if m] or [len(koerper)])
        if not plan:
            fehler('ABLAUF', 'Ablaufplan nicht aufklappbar oben – als <details class="plan"> '
                             'über die Reiterleiste setzen (TEIL 3.8)')
        elif plan.start() > oben:
            fehler('ABLAUF', 'Ablaufplan steht unter der Reiterleiste bzw. in einer Karte – '
                             'gehört über die Reiterleiste (TEIL 3.8)')
        elif re.search(r'\sopen\b', plan.group(0)):
            hinweis('ABLAUF', 'Ablaufplan startet aufgeklappt – eingeklappt beginnen (TEIL 3.8)')

    # Zeitbudget (TEIL 2.12, 3.8): Phasen bis zur Präsentation höchstens 70 % der Stunde
    plan_m = re.search(r'<details\b[^>]*class="[^"]*\bplan\b[^"]*"[^>]*>.*?</details>', koerper, re.S)
    if plan_m and 'lehrer' not in name.lower() and '<meta name="typ"' in text:
        plan_kopf = re.match(r'<details\b[^>]*>', plan_m.group(0)).group(0)
        stunde = re.search(r'data-stunde="(\d+)"', plan_kopf)
        zeilen = []
        for attr in re.findall(r'<tr\b([^>]*)>', plan_m.group(0)):
            dm = re.search(r'data-min="(\d+(?:[.,]\d+)?)"', attr)
            if dm:
                zeilen.append((float(dm.group(1).replace(',', '.')),
                               bool(re.search(r'\bdata-rest\b', attr))))
        if not stunde or not zeilen:
            hinweis('ZEIT', 'Ablaufplan ohne Zeitbudget – data-stunde am <details class="plan"> und '
                            'data-min je Zeile (data-rest ab der Präsentation), TEIL 3.8')
        else:
            gesamt = int(stunde.group(1))
            arbeit = sum(m for m, r in zeilen if not r)
            alle = sum(m for m, r in zeilen)
            if arbeit > 0.7 * gesamt + 1e-9:
                fehler('ZEIT', 'Phasen bis zur Präsentation: %g von %d min (%d %%) – höchstens 70 %% '
                               '(%g min), TEIL 2.12' % (arbeit, gesamt, round(100.0 * arbeit / gesamt),
                                                        int(0.7 * gesamt)))
            if alle > gesamt + 1e-9:
                fehler('ZEIT', 'Ablaufplan verplant %g min, die Stunde hat %d min' % (alle, gesamt))
            if not any(r for m, r in zeilen):
                hinweis('ZEIT', 'keine Zeile mit data-rest – Präsentation, Sicherung und Puffer '
                                'gehören in den Plan (TEIL 3.8)')

    # Phasen-Uhren des Gruppen-Bausteins (v3) übernehmen die Zeiten des Ablaufplans (TEIL 3.8)
    uhren = re.findall(r'<div\b[^>]*class="gc-uhr"[^>]*>', eigen)
    if uhren and plan_m:
        plan_min = set(re.findall(r'data-min="(\d+(?:[.,]\d+)?)"', plan_m.group(0)))
        for u in uhren:
            um = re.search(r'data-min="(\d+(?:[.,]\d+)?)"', u)
            if not um:
                fehler('GCUHR', 'Phasen-Uhr ohne data-min: %s' % u[:60])
            elif plan_min and um.group(1) not in plan_min:
                hinweis('GCUHR', 'Phasen-Uhr mit %s min – im Ablaufplan gibt es keine Phase mit dieser '
                                 'Dauer (TEIL 3.8)' % um.group(1))
    if 'data-titel="ANPASSEN' in eigen:
        fehler('GCUHR', 'Phasen-Uhr noch mit Platzhalter-Titel „ANPASSEN“')

    # Drei Wege auf Lernseiten (TEIL 2.12): Umweg, Abkürzung, Profi-Material
    if typ == 'Lernseite' and not ls:
        fehlt = [n for k, n in (('umweg', '🪜 Umweg'), ('abkuerzung', '⏩ Abkürzung'),
                                ('profi', '🚀 Profi-Material'))
                 if not re.search(r'class="[^"]*\b%s\b' % k, eigen)]
        if fehlt:
            hinweis('DIFF', 'Lernseite ohne ' + ', '.join(fehlt) + ' (class="umweg" / "abkuerzung" / '
                            '"profi", TEIL 2.12)')

    # EA/PA als eigene Aufträge (TEIL 2.10): außerhalb der Baustein-Texte
    if 'id="gc-box"' in h:
        rest = re.sub(r'<section\b[^>]*id="gc-box".*?</section>', ' ', eigen, flags=re.S)
        rest = re.sub(r'<p class="gc-nur-ea"><b>Allein:</b> Die Teampunkte entfallen.*?</p>', ' ', rest, flags=re.S)
        rest = re.sub(r'<!--.*?-->', ' ', rest, flags=re.S)
        for k, n in (('gc-nur-ea', 'EA'), ('gc-nur-pa', 'PA')):
            if not re.search(r'class="[^"]*\b%s\b' % k, rest):
                hinweis('SOZIAL', 'Sozialform-Wahl, aber kein eigener %s-Auftrag (.%s) auf den Karten – '
                                  'EA und PA laufen anders als GA (TEIL 2.10)' % (n, k))

    _sprung_pruefen(eigen, pfad, fehler, hinweis)
    if 'href="#"' in h or "location.href='#'" in h or 'location.href="#"' in h:
        fehler('WEITER', 'toter Weiter-Button (Ziel "#")')

    # ---------------------------------------------------- 4 Antwortlogik
    if 'mcwahl' in h or 'data-ok' in h:
        if not re.search(r'(?:mische|shuffle)\w*\(', js, re.I) and 'Fisher' not in js:
            fehler('MCMISCHEN', 'MC-Optionen werden nicht gemischt')
        if re.search(r"dataset\.(?:ok|c)\s*===?\s*['\"]0['\"]", js):
            fehler('DATAOK', 'data-ok invertiert und im Prüf-Code kompensiert')
        if re.search(r'(?:wahl|antwort|index)\s*===?\s*0\b', js):
            hinweis('MCINDEX', 'Auswertung könnte an einem festen Index hängen')
    if 'btn-pruefen' in h and 'btn-leeren' not in h:
        fehler('LEEREN', 'Prüfen-Button ohne Leeren-Button')
    if re.search(r'class="(?:stufen-tipps|tipp-box)"', h) and \
       not re.search(r'\.(?:stufen-tipps|tipp-inhalt|tipp-box)\s*\{[^}]*display:\s*none', css):
        hinweis('TIPPZU', 'Tipp-Block ist womöglich schon vor dem Prüfen offen')
    # Tote Verweise (15.12.2026): getElementById('x') im Seitencode, aber nirgends wird id x angelegt –
    # meist Rest eines entfernten Elements. Ungeschützt bricht das Skript an dieser Stelle ab.
    # Nur der seiteneigene Code (ohne Bausteine), nur wörtliche Kennungen; Kommentare zählen nicht.
    js_ohne_komm = re.sub(r'/\*.*?\*/', ' ', js, flags=re.S)
    js_ohne_komm = re.sub(r'(?<![:\'"\\])//[^\n]*', ' ', js_ohne_komm)
    h_ohne_komm = re.sub(r'<!--.*?-->', ' ', h, flags=re.S)
    tot = []
    # Kennungen, die das Skript zusammensetzt (c.id = 'karte_' + k.id, id="tab_${k}"): nur der feste Anfang zählt
    praefixe = [x for x in re.findall(r'\bid\s*[=:]\s*\\?["\'`]([\w\-:.]+)(?:\\?["\']\s*\+|\$\{)', h_ohne_komm)]
    for i in sorted(set(re.findall(r'getElementById\(\s*[\'"]([\w\-:.]+)[\'"]\s*\)', js_ohne_komm))):
        e = re.escape(i)
        if any(i.startswith(x) for x in praefixe):
            continue
        if not (re.search(r'\bid\s*=\s*\\?["\']%s\\?["\']' % e, h_ohne_komm)
                or re.search(r'\bid\s*:\s*["\']%s["\']' % e, h_ohne_komm)
                or re.search(r'\.id\s*=\s*["\']%s["\']' % e, h_ohne_komm)
                or re.search(r'setAttribute\(\s*["\']id["\']\s*,\s*["\']%s["\']' % e, h_ohne_komm)):
            tot.append(i)
    if tot:
        hinweis('IDTOT', 'getElementById auf Kennungen, die die Seite nirgends anlegt: %s – Rest eines '
                         'entfernten Elements? Verweis mit entfernen (Checkliste Durchgang 4)'
                % (', '.join(tot[:6]) + (' …' if len(tot) > 6 else '')))

    # ---------------------------------------------------- 7 Grafiken
    for m in re.finditer(r'<svg[^>]*role="img"[^>]*>(.*?)</svg>', h, re.S):
        inhalt = m.group(1)
        label = re.search(r'aria-label="([^"]*)"', m.group(0))
        label = label.group(1) if label else '(ohne Beschriftung)'
        if not inhalt.strip():
            hinweis('SVGLEER', 'SVG wird erst per JavaScript gefüllt (%s) – Achsen, '
                                'Einheiten und Pfeile nur im Browser prüfbar' % label[:45])
            continue
        # Als Koordinatensystem gilt nur, was Achsennamen x und y beschriftet hat.
        beschriftungen = re.findall(r'<text[^>]*>([^<]*)</text>', inhalt)
        istkoord = 'x' in beschriftungen and 'y' in beschriftungen
        if istkoord:
            if '<polygon' not in inhalt:
                fehler('KOORD', 'Koordinatensystem ohne Pfeilspitzen: %s' % label[:45])
            # Skalenzahlen aus einer JS-Schablone (${fmt(x)}) oder JS-Verkettung ('+fmt(x)+') zählen ebenfalls
            zahlen = [t for t in beschriftungen if re.match(r'^[−-]?\d', t) or '${' in t or "'+" in t]
            if len(zahlen) < 2:
                fehler('KOORD', 'Koordinatensystem ohne beschriftete Einheiten: %s' % label[:45])
    for m in re.finditer(r'<svg(?![^>]*(?:role=|aria-hidden=))', h):   # aria-hidden: nur Schmuck (v26)
        hinweis('SVGLABEL', 'SVG ohne role="img"/aria-label')
        break
    # Textalternativen (18.12.2026, TEIL 7.11): festes <img> ohne alt, SVG-Abbildung ohne Beschriftung
    h_ohne_k = re.sub(r'<!--.*?-->', ' ', h, flags=re.S)
    ohne_alt = len(re.findall(r'<img\b(?![^>]*\balt=)[^>]*>', h_ohne_k))
    ohne_lab = len([1 for m in re.finditer(r'<svg\b[^>]*\brole="img"[^>]*>', h_ohne_k)
                    if not re.search(r'\baria-label(?:ledby)?=', m.group(0))
                    and not re.match(r'\s*<title>', h_ohne_k[m.end():m.end() + 40])])
    if ohne_alt or ohne_lab:
        hinweis('ALTTEXT', '%s – je Abbildung ein Satz, was zu sehen ist (alt bzw. aria-label), bei beschrifteten Plänen '
                           'zusätzlich die Beschriftungen als Liste (TEIL 7.11)'
                % ', '.join(x for x in ('%d <img> ohne alt' % ohne_alt if ohne_alt else '',
                                        '%d SVG mit role="img" ohne aria-label' % ohne_lab if ohne_lab else '') if x))

    # ---------------------------------------------------- 8 Layout & Abschluss
    # Tabellen und Silbentrennung (15.12.2026, TEIL 7.6)
    css_ohne_komm = re.sub(r'/\*.*?\*/', ' ', css, flags=re.S)
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', css_ohne_komm):
        sel, koerper = m.group(1), m.group(2)
        letzte = [t.strip().split()[-1] if t.strip() else '' for t in sel.split(',')]
        if re.search(r'display\s*:\s*(?:inline-)?flex', koerper) and \
                any(re.match(r'^(?:td|th)(?![\w-])', x) for x in letzte):
            hinweis('TABFLEX', 'display:flex direkt auf <td>/<th> (%s) – mit colspan rechnet Chromium die Breiten '
                               'falsch; inneres <div> mit flex verwenden (TEIL 7.6)' % sel.strip()[:50])
            break
    else:
        if re.search(r'<t[dh]\b[^>]*style="[^"]*display\s*:\s*(?:inline-)?flex', h):
            hinweis('TABFLEX', 'display:flex direkt auf <td>/<th> (style-Attribut) – mit colspan rechnet '
                               'Chromium die Breiten falsch; inneres <div> mit flex verwenden (TEIL 7.6)')
    if re.search(r'hyphens\s*:\s*auto', css):
        if not re.search(r'(?:overflow-wrap|word-wrap)\s*:\s*(?:break-word|anywhere)', css):
            hinweis('TRENNUNG', 'hyphens:auto ohne overflow-wrap:break-word – lange Wörter laufen sonst in '
                                'schmalen Spalten über (TEIL 7.6)')
        html_tag = re.search(r'<html\b[^>]*>', h, re.I)
        if not html_tag or 'lang=' not in html_tag.group(0):
            hinweis('TRENNUNG', 'hyphens:auto, aber <html> ohne lang – ohne Sprache trennt der Browser nicht '
                                '(TEIL 7.6)')
    # Zustand (TEIL 6): nur sessionStorage, jeder Zugriff in try/catch.
    # Kommentare zählen nicht („kein localStorage" im Kopfkommentar ist kein Verstoß, 01.12.2026)
    # Nur Skriptcode zählt (ein Datenschutztext darf das Wort nennen, 07.12.2026)
    ohne_komm = re.sub(r'<!--.*?-->', ' ', _skript_bloecke(DS_BLOCK.sub(' ', h)), flags=re.S)
    ohne_komm = re.sub(r'/\*.*?\*/', ' ', ohne_komm, flags=re.S)
    ohne_komm = re.sub(r'(?<![:\'"\\])//[^\n]*', ' ', ohne_komm)
    if 'localStorage' in ohne_komm:
        fehler('STORAGE', 'localStorage im Seitencode – erlaubt ist nur sessionStorage; die '
                          'Sicherung über 7 Tage macht allein baustein_dauerspeicher.html (TEIL 6.2)')
    if re.search(r'document\.cookie', js):
        fehler('STORAGE', 'Cookies verwendet – erlaubt ist nur sessionStorage (TEIL 6)')
    for m in re.finditer(r'sessionStorage\s*\.\s*(?:getItem|setItem|removeItem|clear)\s*\(', js):
        davor = js[max(0, m.start() - 200):m.start()]
        if 'try' not in davor:
            fehler('SPEICHERTRY', 'sessionStorage-Zugriff ohne try/catch – bei blockiertem '
                                  'Speicher bricht das Skript ab (TEIL 6)')
            break
    interaktiv = ('btn-pruefen' in eigen or 'mcwahl' in eigen or 'data-ok' in eigen
                  or re.search(r'<input|<textarea', eigen))
    # Neulade-Schutz (TEIL 6.1): Stufe 2 = eigener Status-Speicher (Pflicht für neue Seiten),
    # Stufe 1 = baustein_neuladeschutz.html (nur Nachrüstung für Bestandsseiten).
    n1 = NS1_BLOCK.findall(h)
    if interaktiv and 'sessionStorage' not in js:
        hinweis('NEULADEN', 'interaktive Seite ohne sessionStorage – der Stand geht beim '
                            'Neuladen verloren. Neue/überarbeitete Seite: Status-Objekt (Stufe 2); '
                            'Bestandsseite: baustein_neuladeschutz.html (Stufe 1) einsetzen (TEIL 6.1)')
    if NS1_MARKE in h:
        if len(n1) != 1 or h.count(NS1_MARKE) != 1:
            fehler('NEULADEN', 'Neulade-Schutz Stufe 1 unvollständig oder mehrfach – Baustein '
                               'baustein_neuladeschutz.html einmal unverändert einsetzen (TEIL 6.1)')
        elif 'Neulade-Schutz Stufe 1  (%s' % NS1_VERSION not in n1[0] or 'var SCHLUESSEL' not in n1[0]:
            fehler('NEULADEN', 'Neulade-Schutz Stufe 1 verändert oder alte Fassung – Baustein '
                               'neu einsetzen (TEIL 6.1)')
        elif not re.search(r'sessionStorage\s*\.\s*setItem', _skript_bloecke(NS1_BLOCK.sub(' ', eigen))):
            hinweis('NEULADEN1', 'nur Neulade-Schutz Stufe 1 (Prüfergebnisse kommen nach dem Neuladen '
                                 'nicht zurück) – beim Überarbeiten auf Stufe 2 umstellen (TEIL 6.1)')
    # Neulade-Schutz Stufe 2 als Baustein (Klick-Protokoll, nur Bestandsseiten, TEIL 6.1)
    if NS2_MARKE in h:
        n2 = NS2_BLOCK.findall(h)
        if len(n2) != 1 or h.count(NS2_MARKE) != 1:
            fehler('NEULADEN', 'Neulade-Schutz Stufe 2 unvollständig oder mehrfach – baustein_neuladeschutz2.html '
                               'einmal unverändert einsetzen (TEIL 6.1)')
        elif 'Neulade-Schutz Stufe 2  (%s' % NS2_VERSION not in n2[0] or 'NEULADESCHUTZ2' not in n2[0]:
            fehler('NEULADEN', 'Neulade-Schutz Stufe 2 verändert oder alte Fassung – Baustein neu einsetzen (TEIL 6.1)')
        if NS1_MARKE in h:
            fehler('NEULADEN', 'Neulade-Schutz Stufe 1 und 2 zugleich – Stufe 1 entfernen (TEIL 6.1)')
        if h.find(NS2_MARKE) > h.find('</head>'):
            fehler('NEULADEN', 'Neulade-Schutz Stufe 2 gehört in den <head> (nach Dauer-Speicher/Sprache), vor jedes Seitenskript (TEIL 6.1)')
        # 12.12.2026: nie zusammen mit eigenem Stand der Seite (doppeltes Wiederherstellen beim Neuladen)
        _ohne = re.sub(r'<!--\s*=+\s*\n?\s*BAUSTEIN:.*?ENDE BAUSTEIN[^>]*-->', '', h, flags=re.S)
        if 'BAUSTEIN: Schritt-für-Schritt-Engine' in h or len(re.findall(r'sessionStorage', _ohne)) > 1:
            fehler('NEULADEN', 'Neulade-Schutz Stufe 2 in einer Seite mit eigenem Stand (eigenes sessionStorage bzw. '
                               'SfS-Engine) – Baustein entfernen, die Seite stellt sich selbst wieder her (TEIL 6.1)')
    # Dauer-Speicher (TEIL 6.2): jede Seite mit sessionStorage, direkt nach <meta charset>, nie EXAM
    ds = DS_BLOCK.findall(h)
    if exam or typ == EXAM_TYP or '/intern/EXAM/' in os.path.abspath(pfad).replace('\\', '/'):
        if DS_MARKE in h:
            fehler('DAUER', 'Dauer-Speicher auf einer EXAM-Seite – dort nie einsetzen (TEIL 6.2)')
    elif 'sessionStorage' in js or DS_MARKE in h:
        if not ds:
            fehler('DAUER', 'Seite speichert im sessionStorage, aber baustein_dauerspeicher.html fehlt – '
                            'nach dem iPad-Neustart von Safari wäre der Stand weg (TEIL 6.2, '
                            'nachruesten_dauerspeicher.py)')
        elif len(ds) != 1 or h.count(DS_MARKE) != 1:
            fehler('DAUER', 'Dauer-Speicher mehrfach oder unvollständig – Baustein einmal unverändert '
                            'einsetzen (TEIL 6.2)')
        elif ('Dauer-Speicher  (%s' % DS_VERSION not in ds[0] or "'lw7|'" not in ds[0]
              or 'DAUER = 7 * 24 * 3600 * 1000' not in ds[0]):
            fehler('DAUER', 'Dauer-Speicher verändert oder alte Fassung – Baustein neu einsetzen (TEIL 6.2)')
        else:
            vorher = re.sub(r'<!--.*?-->', ' ', h[:h.find(DS_MARKE)], flags=re.S)
            if '<head' not in vorher.lower() or re.search(r'<script\b', vorher, re.I):
                fehler('DAUER', 'Dauer-Speicher steht nicht am Anfang des <head> – direkt nach '
                                '<meta charset> setzen, vor jedes andere Skript (TEIL 6.2)')
    # Zweisprachig (TEIL 3.9, seit 11.12.2026): Sprach-Baustein auf jeder neuen Seite außer Sprachfach/EXAM;
    # Storys schalten mit der eigenen Engine um (STORYEN), Lernwelten über die Engine ab v2.
    sp = SP_BLOCK.findall(h)
    sprachseite = meta.get('fach', '').strip().lower().startswith(SPRACHFAECHER)
    ist_exam = exam or typ == EXAM_TYP or '/intern/EXAM/' in os.path.abspath(pfad).replace('\\', '/')
    if sp or SP_MARKE in h:
        if len(sp) != 1 or h.count(SP_MARKE) != 1:
            fehler('SPRACHE', 'Sprach-Baustein mehrfach oder unvollständig – einmal unverändert einsetzen (TEIL 3.9)')
        elif ('Sprache  (%s' % SP_VERSION not in sp[0] or "'lw:sprache'" not in sp[0]
              or 'window.SPRACHE' not in sp[0]):
            fehler('SPRACHE', 'Sprach-Baustein verändert oder alte Fassung – neu einsetzen (TEIL 3.9)')
        else:
            vorher = re.sub(r'<!--.*?-->', ' ', DS_BLOCK.sub(' ', h[:h.find(SP_MARKE)]), flags=re.S)
            if '<head' not in vorher.lower() or re.search(r'<script\b', vorher, re.I):
                fehler('SPRACHE', 'Sprach-Baustein steht nicht am Anfang des <head> – direkt nach dem '
                                  'Dauer-Speicher (sonst nach <meta charset>), vor jedes andere Skript (TEIL 3.9)')
        if ist_exam:
            fehler('SPRACHE', 'Sprach-Baustein auf einer EXAM-Seite – Tests bleiben deutsch (TEIL 3.9)')
        elif sprachseite:
            hinweis('SPRACHE', 'Sprachfach: Seite bleibt einsprachig – Sprach-Baustein entfernen (TEIL 3.9)')
        if ZWEISPRACHIG and not ist_exam and not sprachseite and not meta.get('titel-en', '').strip():
            fehler('SPRACHE', 'Meta-Tag titel-en fehlt – englischer Titel für Tab und Startseite (TEIL 3.9)')
        nde = len(re.findall(r'\bdata-sp="de"', h)); nen = len(re.findall(r'\bdata-sp="en"', h))
        if nde != nen:
            hinweis('SPRACHE', 'data-sp="de" %d-mal, data-sp="en" %d-mal – jeder deutsche Text braucht sein '
                               'englisches Gegenstück (TEIL 3.9)' % (nde, nen))
    else:
        if re.search(r'\bdata-sp="(de|en)"', re.sub(r'<!--.*?-->', ' ', h, flags=re.S)):
            fehler('SPRACHE', 'data-sp-Texte ohne Sprach-Baustein – beide Sprachen stehen gleichzeitig da (TEIL 3.9)')
        if re.search(r'(?<![\w.])SP\s*\(', js) or re.search(r'(?<![\w.])SPRACHE\.', js):
            fehler('SPRACHE', 'SP(…) bzw. SPRACHE.… ohne Sprach-Baustein – Seite bricht ab (TEIL 3.9)')
        if (not ist_exam and not sprachseite and STORY_MARKE not in h and LWELT_MARKE not in h
                and not name.startswith('baustein_') and 'name="hubignore"' not in h[:16384]):
            pass
    # Sprachmix (seit 19.12.2026, TEIL 3.9): data-sp-Texte, SP(…) und T(…) im Skript, Datenblöcke von Story und
    # Lernwelt je in ihrer Sprache – auf deutsch angezeigten Seiten kein Englisch, auf englisch angezeigten kein Deutsch.
    # Die Datenblöcke der Baukästen prüft _sprache_pruefen (sm_daten). Sprachfächer und EXAM bleiben außen vor.
    if not ist_exam and not sprachseite:
        sm_stellen = sm_html(eigen, SP_MARKE in h) + sm_skript(js)
        if STORY_MARKE in h and not re.search(r'\bsprachfach:\s*true', story_daten):
            sm_stellen += sm_js_daten(story_daten, 'STORY', 'de')
            if story_en:
                sm_stellen += sm_js_daten(story_en, 'STORY.en', 'en')
        if LWELT_MARKE in h:
            for sm_var in ('WELT', 'GEGEND'):
                sm_m = re.search(r'var %s\s*=\s*\{' % sm_var, h)
                if sm_m:
                    sm_stellen += sm_js_daten(h[sm_m.end() - 1:_klammer_ende(h, sm_m.end() - 1)], sm_var, lose_de=False)
        sm_melden(sm_stellen, fehler, hinweis)
    for ph in PLATZHALTER:
        if re.search(r'\b%s\b' % ph, h):
            fehler('PLATZHALTER', 'Platzhalter %s steht noch in der Seite – durch die Einstellung '
                                  'der Lehrkraft ersetzen' % ph)
    if meta.get('rahmen') == 'ohne' or not FIGUR_AN:
        pass   # ohne Rahmen (fremde Websites, TEIL 3.6) oder Figur ausgeschaltet
    elif 'dino-ikon' not in h:
        if re.search(r'''(?:id|class)="[^"]*\b(?:t?rex|dino)\b[^"]*"[^>]*>\s*(?:\U0001F996|&#129430;)''', h):
            hinweis('TREX', 'altes 🦖-Emoji statt Dino-Baustein – nachruesten_dino.py '
                            'laufen lassen (8.3)')
        else:
            fehler('TREX', 'Dino fehlt – baustein_dino.html einsetzen (8.3)')
    elif FIGUR_TEXT and FIGUR_TEXT not in h and html.escape(FIGUR_TEXT, quote=True) not in h:
        fehler('TREX', 'Figur ohne Hinweis „%s“' % FIGUR_TEXT)
    # Zwei Fassungen des Kopierfehlers (13.11.2026): „<style>-Block im <head>: -->“ und – ohne
    # „<style>“ davor – „-Block im <head>: -->“ mit einem zweiten <style> mitten im Style-Block.
    ohne_komm = re.sub(r'<!--.*?-->|/\*.*?\*/', '', h, flags=re.S)
    if re.search(r'<style[^>]*>(?:(?!</style>).)*<style[\s>]', ohne_komm, re.S) and 'Block im <head>' not in h:
        fehler('STYLE', '<style> mitten in einem Style-Block (ein </style> fehlt) – die folgende CSS-Regel wird '
                        'ungültig und fällt weg')
    if 'Block im <head>' in h:
        fehler('TREX', 'Dino-CSS samt Kommentarzeile aus baustein_dino.html übernommen – die Regel '
                       '.trex{position:fixed…} wird ungültig, der Dino rutscht ans Seitenende (8.3)')
    if 'backface-visibility' in css and 'min-height' not in css:
        fehler('FLIP', 'Flip-Card ohne min-height')
    # iPad: disabled-Textfelder werden nach dem Wieder-Einblenden blass gezeichnet (18.11.2026)
    if (re.search(r'\.disabled\s*=[^=]', js) and re.search(r'<input|createElement\([\'"]input', h)
            and 'BAUSTEIN: iPad-Feldsperre' not in h and 'readOnly' not in js):
        hinweis('IPADSPERRE', 'Eingabefelder werden per disabled gesperrt – am iPad verblassen die '
                              'Zahlen nach einem Kartenwechsel; readOnly + .zu verwenden oder '
                              'baustein_ipad_feldsperre.html einsetzen')

    # EXAM-Seiten (anweisung_exam.md): Engine unverändert, keine Leiste, kein Lösungsblock
    if exam or typ == EXAM_TYP:
        if not exam:
            fehler('EXAM', 'typ="Exam" ohne EXAM-Engine – Seite aus _wartung/exam/baustein_exam.html bauen')
        else:
            if typ != EXAM_TYP:
                fehler('TYP', 'Seite nutzt die EXAM-Engine, trägt aber typ="%s" – richtig ist typ="Exam" '
                              'und Suffix _exam' % typ)
            if 'EXAM-Seite  (%s' % EXAM_VERSION not in h:
                hinweis('EXAM', 'EXAM-Engine ist nicht die aktuelle Fassung %s' % EXAM_VERSION)
            if 'noindex' not in h:
                fehler('EXAM', 'EXAM-Seite ohne <meta name="robots" content="noindex, nofollow">')
            if not exam_inhalt:
                fehler('EXAM', 'Block „var EXAM = {…};" fehlt oder ist verändert')
            ids = re.findall(r"\bid:\s*'([^']+)'\s*,\s*typ:", exam_inhalt)
            for x in sorted(set(i for i in ids if ids.count(i) > 1)):
                fehler('EXAM', 'Teil-Kennung id="%s" mehrfach vergeben' % x)
            if re.search(r'\b(?:loesung|lösung|richtig|korrekt)\w*\s*:', exam_inhalt, re.I):
                fehler('EXAM', 'Lösungsangaben im EXAM-INHALT – Lösungen gehören nur in den Erwartungshorizont')
            if NAV_BLOCK.search(h):
                fehler('EXAM', 'Navigationsleiste auf einer EXAM-Seite – jeder Link nach draußen sperrt den Test')
            n_aufg = len(re.findall(r"\bkurz:\s*'", exam_inhalt))
            n_pkt = len(re.findall(r"\bpunkte:\s*\d", exam_inhalt))
            if n_pkt < n_aufg:
                hinweis('EXAM', 'Nicht jede Aufgabe hat punkte: (Höchstpunkte, wie im Schlüssel)')
            teile_pfad = os.path.normpath(pfad).replace(os.sep, '/').split('/')
            if 'EXAM' in teile_pfad and 'intern' in teile_pfad:
                kl = meta.get('klasse', '')
                kl_ordner = 'klasseQ1_Q2' if kl in ('Q1', 'Q2') else 'klasse' + kl
                soll = '/'.join(['intern', 'EXAM', meta.get('fach', ''), kl_ordner])
                ist = '/'.join(teile_pfad[teile_pfad.index('intern'):-1])
                if ist != soll and not ist.startswith('intern/EXAM/probe'):
                    hinweis('EXAM', 'Ablage: EXAM-Seite gehört nach %s/ (liegt in %s/)' % (soll, ist))
            if 'localStorage' in exam_inhalt:
                fehler('STORAGE', 'localStorage im EXAM-INHALT')

    # Navigationsleiste (TEIL 3.6) – nicht auf Ordner-Übersichten/Weiterleitungen (hubignore)
    if meta.get('rahmen') == 'ohne':
        if 'class="dino-home"' in h or '<nav class="dino-nav"' in h or 'id="trex"' in h:
            fehler('NAV', 'rahmen="ohne", aber 🏠-Knopf, Leiste oder Dino stehen noch in der Seite '
                          '(QR-Knopf und Feedback-Mailknopf dürfen bleiben, TEIL 3.6)')
        if 'id="dino-fb"' in h and 'id="dino-nav-fb"' not in h:
            fehler('NAV', 'rahmen="ohne": Feedback-Fenster ohne Knopf (id="dino-nav-fb") – Knopf ergänzen oder Fenster entfernen (TEIL 3.6)')
    elif 'name="hubignore"' not in h and not exam and NAV_START:
        nav = NAV_BLOCK.search(h)
        if not nav:
            fehler('NAV', 'Navigationsleiste fehlt – baustein_navigation.html unverändert vor '
                          'dem T-Rex bzw. vor </body> einfügen (TEIL 3.6)')
        else:
            n = nav.group(0)
            if ('class="dino-nav"' not in n or 'class="dino-home"' not in n
                    or NAV_START not in n or 'dino-nav-fb' not in n):
                fehler('NAV', 'Navigationsleiste unvollständig oder verändert – Baustein neu '
                              'einsetzen (TEIL 3.6)')
            elif 'Navigationsleiste  (v7' in n and ('id="dino-qr"' not in n or 'function dinoQr' not in n):
                fehler('NAV', 'Navigationsleiste v7 ohne QR-Knopf – Baustein neu einsetzen (TEIL 3.6)')
            elif 'Navigationsleiste  (%s' % NAV_VERSION not in n:
                hinweis('NAVALT', 'Navigationsleiste ist nicht die aktuelle Fassung %s – '
                                  'Baustein ersetzen' % NAV_VERSION)
            if len(NAV_BLOCK.findall(h)) > 1:
                fehler('NAV', 'Navigationsleiste steht mehrfach in der Seite')
            if re.search(r'<main\b', h) and h.find('</main>') > nav.start():
                fehler('NAV', 'Navigationsleiste steht innerhalb von <main> – gehört ans '
                              'Seitenende vor den T-Rex')

    return f


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    kurz = '--kurz' in sys.argv
    ziele = []
    for a in (args or ['.']):
        if os.path.isdir(a):
            ziele += sorted(glob.glob(os.path.join(a, '*.html')))
        else:
            ziele.append(a)

    gesamt_f = gesamt_h = 0
    zaehler = {}
    sauber = []
    for pfad in ziele:
        funde = pruefe(pfad)
        fs = [x for x in funde if x[0] == 'FEHLER']
        hs = [x for x in funde if x[0] == 'HINWEIS']
        gesamt_f += len(fs)
        gesamt_h += len(hs)
        for stufe, k, _ in funde:
            zaehler[k] = zaehler.get(k, 0) + 1
        if not funde:
            sauber.append(os.path.basename(pfad))
            continue
        if kurz and not fs:
            continue
        print('\n%s' % os.path.basename(pfad))
        for stufe, k, m in funde:
            print('   %-8s [%s] %s' % ('FEHLER' if stufe == 'FEHLER' else 'Hinweis', k, m))

    print('\n' + '=' * 70)
    print('%d Dateien geprüft · %d Fehler · %d Hinweise · %d ohne Befund'
          % (len(ziele), gesamt_f, gesamt_h, len(sauber)))
    if zaehler:
        print('\nnach Regel:')
        for k, n in sorted(zaehler.items(), key=lambda x: -x[1]):
            print('   %-14s %d' % (k, n))
    return 1 if gesamt_f else 0


if __name__ == '__main__':
    sys.exit(main())
