#!/usr/bin/env python3
"""Einstellungen der Lehrkraft in fertige Seiten einsetzen (Kollegen-Fassung, seit 17.12.2026)
=============================================================================================
Die Bausteine der Kollegen-Fassung enthalten Platzhalter (FIGUR_HTML, FIGUR_TEXT, STARTSEITE_URL,
IMPRESSUM_URL, FEEDBACK_NAME, FEEDBACK_DOMAIN). Dieses Skript setzt die Einstellungen aus
meine_einstellungen.md ein – nie von Hand ersetzen – und lässt danach pruefe.py mit denselben
Einstellungen laufen. Die Änderungen sind dieselben, die pruefe.py beim Vergleich mit der Vorlage
erwartet; deshalb meldet es danach keinen LSENGINE/UEENGINE/SWENGINE-Fehler.

Aufruf (alle Angaben als Umgebungsvariablen, leer = aus):
  LW_START="<Startseite>" LW_IMPRESSUM="<Impressum>" LW_FEEDBACK="<name@domain>" \\
  LW_FIGUR="an|aus" LW_FIGUR_TEXT="<Sprechblase>" LW_FIGUR_HTML="<eigene Figur>" LW_FIGUR_POS="rechts|links" \\
  LW_ZWEISPRACHIG="an|aus" python3 lw_einstellungen.py seite.html [weitere.html …]

  LW_START leer      → Leiste ohne 🏠 und Start-Links; QR, ↺ und (falls angegeben) Impressum
                       und Feedback bleiben
  LW_IMPRESSUM leer  → kein Impressum-Link;  LW_FEEDBACK leer → kein Feedback-Knopf
  LW_FIGUR_HTML leer → Abzeichen 🧩;  LW_FIGUR=aus → keine Figur, keine Sprechblase
  LW_FIGUR_POS=links → Figur und Sprechblase unten links (in jeder Engine gleich)
  LW_ZWEISPRACHIG    → Standard aus: Seite immer Deutsch, kein 🇩🇪/🇬🇧-Umschalter (auch in Storys);
                       an nur, wenn die Lehrkraft zweisprachige Seiten möchte (TEIL 3.9)

In der Werkstatt (keine Platzhalter) ändert das Skript nichts.
"""
import io
import os
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import pruefe  # noqa: E402


def main():
    dateien = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not dateien:
        sys.exit(__doc__)
    for d in dateien:
        alt = io.open(d, encoding='utf-8').read()
        neu = pruefe.einstellungen_anwenden(alt)
        if neu != alt:
            io.open(d, 'w', encoding='utf-8', newline='').write(neu)
            print('Einstellungen eingesetzt: %s' % os.path.basename(d))
        else:
            print('unverändert: %s' % os.path.basename(d))
    if '--ohne-pruefung' in sys.argv:
        return 0
    return subprocess.call([sys.executable, os.path.join(HIER, 'pruefe.py')] + dateien)


if __name__ == '__main__':
    sys.exit(main())
