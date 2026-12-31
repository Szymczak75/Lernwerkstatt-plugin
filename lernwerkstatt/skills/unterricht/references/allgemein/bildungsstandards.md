# Bildungsstandards und Kompetenzerwartungen (Mathematik, Biologie)

**Gilt für alle Projekte.** Jede Seite nennt, welchen Standard sie bedient – im Meta-Tag `standards`
(`anweisung_lernseiten.txt`, TEIL 0 Nr. 50, TEIL 1.3, TEIL 3.4). Die Kürzel unten sind eine **hausinterne
Kurzschrift**: Die KMK vergibt in Mathematik keine Kürzel, der NRW-Kernlehrplan nur Nummern (Biologie siehe unten). Ändert sich diese
Liste, werden die Tabellen `STANDARDS_…` in `pruefe.py` mitgezogen.

Stand: 18.12.2026. Quellen:
- KMK: Bildungsstandards im Fach Mathematik für den Ersten und den Mittleren Schulabschluss
  (Beschluss vom 23.06.2022) –
  https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2022/2022_06_23-Bista-ESA-MSA-Mathe.pdf
- KMK: Bildungsstandards im Fach Mathematik für die Allgemeine Hochschulreife (Beschluss vom 18.10.2012)
- NRW: Kernlehrplan Mathematik, Gymnasium Sekundarstufe I (G9, 2019) und Kernlehrplan Mathematik
  Sekundarstufe II (gültig bis 31.07.2027; der neue Kernlehrplan vom 07.08.2026 gilt ab 01.08.2027, beginnend
  mit der EF) – https://lehrplannavigator.nrw.de
- NRW: Kernlehrplan Biologie, Gymnasium Sekundarstufe I (G9, 2019) und Kernlehrplan Biologie Sekundarstufe II
  (2026, gilt ab 01.08.2027, beginnend mit der EF; PDF in den Projektdateien unter `standards/`)

**Einzelne Kompetenzerwartungen (z. B. `Fkt-4`) nur aus dem Kernlehrplan selbst nehmen**, nie aus dem
Gedächtnis. Liegt der Kernlehrplan nicht als Upload im Projekt, steht im Tag nur der Bereich (`Fkt`).

---

## Meta-Tag `standards`

```html
<meta name="standards" content="L-SF; Mod, Ope; Fkt">
```

Drei Teile, mit `;` getrennt, innerhalb eines Teils mit `,`:

1. **Leitidee (KMK)** – mindestens eine, die das Thema trägt.
2. **Prozessbezogene Kompetenz** – die 1–3, die die Seite wirklich übt (nicht alle).
3. **Inhaltsfeld (NRW)** – optional mit Nummer der Kompetenzerwartung (`Fkt-4`), wenn der Kernlehrplan
   vorliegt.

Biologie: Kompetenzbereiche statt Leitideen, z. B. `content="E, K; UF2"` (NRW) oder `content="S, E"` (nur KMK).

**Ohne Kernlehrplan genügt der KMK-Teil** (Leitidee und prozessbezogene Kompetenz, z. B. `content="L-GM; Arg"`). Ein
Inhaltsfeld wird dann weggelassen, nicht geraten. In NRW darf der Bereich ohne Nummer stehen (`Geo`), die Nummer
(`Geo-4`) nur aus dem Kernlehrplan.

**Kürzel nur im Meta-Tag und in der Rückfrage an die Lehrkraft**, nie im Schülertext. In Klartext steht der Bezug
in der Planungs-Docx (Zeile „Hinweise für die Lehrkraft“, TEIL 3.8), nicht auf der Seite.

`pruefe.py` meldet `STANDARDS`: fehlendes Tag als Hinweis, unbekannte Kürzel als FEHLER (Kollegen-Fassung:
Hinweis, eigene Kürzel aus dem eigenen Lehrplan sind erlaubt).

---

## Mathematik Sekundarstufe I (Klasse 5–10)

### Leitideen (KMK 2022)

| Kürzel | Leitidee | NRW-Inhaltsfeld (Schwerpunkt) |
|---|---|---|
| `L-ZO` | Zahl und Operation | Arithmetik/Algebra |
| `L-GM` | Größen und Messen | Geometrie, Arithmetik/Algebra |
| `L-SF` | Strukturen und funktionaler Zusammenhang | Funktionen, Arithmetik/Algebra |
| `L-RF` | Raum und Form | Geometrie |
| `L-DZ` | Daten und Zufall | Stochastik |

### Prozessbezogene Kompetenzen

KMK (2022) nennt sieben allgemeine mathematische Kompetenzen, der NRW-Kernlehrplan fünf
prozessbezogene Kompetenzbereiche. Ein Kürzel für beide:

| Kürzel | KMK (2022) | NRW-Kernlehrplan |
|---|---|---|
| `Arg` | Mathematisch argumentieren | Argumentieren |
| `Kom` | Mathematisch kommunizieren | Kommunizieren |
| `Pro` | Probleme mathematisch lösen | Problemlösen |
| `Mod` | Mathematisch modellieren | Modellieren |
| `Dar` | Mathematisch darstellen | (in NRW unter Kommunizieren und Operieren) |
| `Ope` | Mit mathematischen Objekten umgehen | Operieren |
| `Med` | Mit Medien mathematisch arbeiten | (in NRW unter Operieren: Werkzeuge, digitale Mathematikwerkzeuge) |

In NRW zählen `Ope`, `Mod`, `Pro`, `Arg`, `Kom` als Kompetenzbereiche. `Dar` und `Med` sind erlaubt, wenn die
Seite genau das übt (Darstellung wechseln, GeoGebra/Tabellenkalkulation als Werkzeug).

### Inhaltsfelder (NRW, G9 2019)

| Kürzel | Inhaltsfeld |
|---|---|
| `Ari` | Arithmetik/Algebra |
| `Fkt` | Funktionen |
| `Geo` | Geometrie |
| `Sto` | Stochastik |

Die Kompetenzerwartungen sind im Kernlehrplan je Inhaltsfeld für zwei Stufen nummeriert (bis Ende der
Erprobungsstufe, bis Ende der Sek I). Zitiert wird wie in den schulinternen Lehrplänen: `Ari-3`, `Ope-9`.
Die Stufe ergibt sich aus `klasse` der Seite (5/6 → Erprobungsstufe, 7–10 → Ende Sek I).

### Anforderungsbereiche (KMK)

I Reproduzieren · II Zusammenhänge herstellen · III Verallgemeinern und Reflektieren. Nicht im Tag; sie stecken
in den Niveaustufen (TEIL 2.3) und Operatoren (TEIL 3.2a).

---

## Mathematik Oberstufe (EF, Q1, Q2)

### Leitideen (KMK, Allgemeine Hochschulreife 2012)

| Kürzel | Leitidee |
|---|---|
| `L-AZ` | Algorithmus und Zahl |
| `L-ME` | Messen |
| `L-RF` | Raum und Form |
| `L-FZ` | Funktionaler Zusammenhang |
| `L-DZ` | Daten und Zufall |

### Prozessbezogene Kompetenzen

KMK (2012): K1 argumentieren → `Arg`, K2 Probleme lösen → `Pro`, K3 modellieren → `Mod`, K4 Darstellungen
verwenden → `Dar`, K5 mit symbolischen, formalen und technischen Elementen umgehen → `Ope`, K6 kommunizieren →
`Kom`. NRW-Kernlehrplan Sek II: Operieren, Modellieren, Problemlösen, Argumentieren, Kommunizieren (wie Sek I).

### Inhaltsfelder (NRW, Sek II)

| Kürzel | Inhaltsfeld |
|---|---|
| `Ana` | Funktionen und Analysis |
| `AGLA` | Analytische Geometrie und Lineare Algebra |
| `Sto` | Stochastik |

Nummern der Kompetenzerwartungen nur aus dem vorliegenden Kernlehrplan, mit Kursart, wenn sie sich unterscheidet:
`Ana-7` (EF), im Zweifel nur `Ana`.

---

## Biologie Sekundarstufe I

| Kürzel | NRW-Kompetenzbereich | KMK-Kompetenzbereich |
|---|---|---|
| `UF` | Umgang mit Fachwissen | Sachkompetenz (früher Fachwissen) |
| `E` | Erkenntnisgewinnung | Erkenntnisgewinnung |
| `K` | Kommunikation | Kommunikation |
| `B` | Bewertung | Bewertung |

Mit Nummer der Teilkompetenz aus dem Kernlehrplan (`UF2`, `E4`, `K1`, `B3`), sonst nur der Bereich.
**`UF` ist kein KMK-Kürzel**, sondern die Bezeichnung aus dem NRW-Kernlehrplan. Die KMK nennt den Bereich in den weiterentwickelten
Bildungsstandards Biologie (MSA, Beschluss vom 16.12.2004 i. d. F. vom 13.06.2024) **Sachkompetenz (S)**, dazu Erkenntnisgewinnungs- (E),
Kommunikations- (K) und Bewertungskompetenz (B): https://www.iqb.hu-berlin.de/bista/subject/2024_06_13WeBiS_.pdf
Außerhalb von NRW steht deshalb `S` statt `UF` im Tag. Im Klartext immer mit Quelle: „Umgang mit Fachwissen (Kernlehrplan NRW 2019)“ oder
„Sachkompetenz (KMK 2024)“.
Inhaltsfelder als `IF1`, `IF2` … nach der Nummerierung im Kernlehrplan.

---

## Biologie Sekundarstufe II (EF, Q1, Q2; Kernlehrplan 2026)

| Kürzel | Kompetenzbereich (NRW SII 2026) | Nummern |
|---|---|---|
| `S` | Sachkompetenz | `S1` … `S8` (EF: `S1` … `S7`) |
| `E` | Erkenntnisgewinnungskompetenz | `E1` … `E17` |
| `K` | Kommunikationskompetenz | `K1` … `K14` |
| `B` | Bewertungskompetenz | `B1` … `B12` |

Inhaltsfelder: `IF1` Zellbiologie (EF), `IF2` Neurobiologie, `IF3` Stoffwechselphysiologie, `IF4` Ökologie,
`IF5` Genetik und Evolution. Die Nummern der übergeordneten Kompetenzerwartungen stehen hinter den
konkretisierten Kompetenzerwartungen in Klammern, z. B. „(S5, E7, E8, E13, K10)“. Beispiel:
`content="S, E, K; S5, E7, E8, E13, K10; IF1"`.

---

## So wird es benutzt

- **Zielvorgabe an die Lehrkraft (TEIL 2.12):** Hinter jedem vorgeschlagenen Ziel steht in Klammern der Standard,
  z. B. „… begründen den Verlauf mit dem gleichbleibenden Produkt (L-SF; Arg; Fkt)“.
- **Seite:** Meta-Tag `standards` mit allen Kürzeln der vereinbarten Ziele; im sichtbaren Text keine Kürzel (`KUERZEL`).
- **Planungs-Docx (Unterrichtsvorbereitung):** „Ziel der Stunde“ nennt dieselben Kürzel, ausgeschrieben.
- **Kernkompetenzen (`kernkompetenzen.md`)** sind etwas anderes: Fachschaftsliste für das Wiederholen, eigenes Tag.
