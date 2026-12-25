#!/usr/bin/env python3
"""Übungs-Baukasten (TEIL 2.16): neue Übung anlegen, Engine in Übungen aktualisieren, Kern nachziehen.

Aufrufe (aus dem Ordner _wartung/allgemein oder mit Pfad zu diesem Skript):
  python3 ue_ueberfuehren.py --neu ZIEL_ue.html
        legt eine neue Übung aus baustein_uebung.html an – Kopfdaten und Datenblock UEBUNG als Gerüst mit
        ANPASSEN-Stellen (pruefe.py meldet, solange etwas fehlt).
  python3 ue_ueberfuehren.py --aktualisieren SEITE_ue.html [weitere …]
        setzt die ANPASSEN-Stellen der Seite(n) in die aktuelle Vorlage ein (neue Engine, neuer Seiten-Kern,
        neue Bausteine). Ändert nichts am Inhalt. Danach pruefe.py.
        Sprachfach (<meta name="fach"> deutsch, englisch …): Die Seite bleibt einsprachig, der Sprach-Baustein
        wird weggelassen bzw. entfernt (TEIL 3.9).
  python3 ue_ueberfuehren.py --kern
        zieht die gemeinsamen Bausteine (Seiten-Kern, Formeltool, Zeichenfeld, Dauer-Speicher, Sprache,
        Navigationsleiste, Dino, MathJax-Notfall, Schreibhilfen, CSS) aus baustein_lernseite.html in
        baustein_uebung.html nach (pruefe.py KERNGLEICH). Danach --aktualisieren über alle Baukasten-Übungen.

Bestandsübungen werden beim Überarbeiten von Hand überführt: --neu, dann Inhalte und Aufgaben der alten
Seite als Datenblock schreiben (Karten, Stufen, Wiederholung), nie raten. Der Speicherschlüssel ändert sich –
gespeicherte Stände der SuS beginnen neu.
"""
import io
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import pruefe  # noqa: E402  (ls_teile, ls_einsetzen, UE_VORLAGE, UE_TEILE, KERN_GLEICH)
from ls_ueberfuehren import js  # noqa: E402  (Python-Wert als JS-Literal)


def lies(p):
    return io.open(p, encoding='utf-8').read()


def schreib(p, t):
    io.open(p, 'w', encoding='utf-8').write(t)


def vorlage():
    return lies(pruefe.UE_VORLAGE)


def ersetze_teile(v, neu):
    """neu: dict Name → Inhalt; die übrigen ANPASSEN-Stellen bleiben wie in der Vorlage."""
    t = pruefe.ls_teile(v, pruefe.UE_TEILE)
    out, pos = [], 0
    for name, a, e in t:
        out.append(v[pos:a])
        out.append(neu.get(name, v[a:e]))
        pos = e
    out.append(v[pos:])
    return ''.join(out)


def daten_kommentar(v):
    """Der Erklär-Kommentar über dem Datenblock der Vorlage (bleibt in jeder Seite stehen)."""
    t = pruefe.ls_teile(v, pruefe.UE_TEILE)[3]
    d = v[t[1]:t[2]]
    return d[:d.index('var UEBUNG')]


DATEN_FUSS = '/* ============ ENDE ANPASSEN: Daten der Übung ============ */'


# --------------------------------------------------------------------------- --neu
def neu(ziel):
    v = vorlage()
    kopf = '\n'.join([
        '<title>ANPASSEN Thema – Übung (Klasse …)</title>',
        '<meta name="description" content="ANPASSEN: 1–2 Sätze, was geübt wird.">',
        '<meta name="keywords" content="ANPASSEN">',
        '<meta name="typ" content="Übung">',
        '<meta name="klasse" content="ANPASSEN">',
        '<meta name="fach" content="mathe">',
        '<meta name="oberthema" content="ANPASSEN">',
        '<meta name="thema" content="ANPASSEN">',
        '<meta name="standards" content="ANPASSEN">',   # bildungsstandards.md, z. B. L-RF; Arg; Geo
        '<meta name="alltag" content="ANPASSEN">',      # Kontext der Seite oder: keine
        '<meta name="titel-en" content="ANPASSEN English title">',
        '<meta name="kernkompetenzen" content="ANPASSEN">'])
    if not pruefe.ZWEISPRACHIG:   # LW_ZWEISPRACHIG=aus: nur Deutsch, kein titel-en, kein en-Teil
        kopf = kopf.replace('\n<meta name="titel-en" content="ANPASSEN English title">', '')
    k = [
        {'id': 'k1', 'titel': 'ANPASSEN Karte 1', 'kurz': 'ANPASSEN', 'bloecke': [], 'stufen': {'g': [], 'f': [], 'p': []}},
        {'id': 'kw', 'art': 'wiederholung', 'titel': 'Wiederholung · ANPASSEN', 'kurz': 'Wiederholung', 'kern': '',
         'stufen': {'g': [], 'f': []}},
    ]
    zeilen = ['var UEBUNG = {', '  version: 1,', "  titel: 'ANPASSEN Titel',", "  untertitel: '',",
              "  challenge: { titel: 'ANPASSEN', sek: 60, gen: function(z){ return { frage: 'ANPASSEN', soll: 0 }; } },   // Stoff der Stunde davor (TEIL 2.18); ohne: challenge: false",
              "  ueberblick: { ziele: [ 'ANPASSEN' ], bloecke: [ { art: 'merk', html: '<p>ANPASSEN</p>' } ] },",
              '  karten: [']
    zeilen += ['    ' + js(x) + (',' if i < len(k) - 1 else '') for i, x in enumerate(k)]
    zeilen += ['  ],', "  en: { titel: 'ANPASSEN', ueberblick: { ziele: [ 'ANPASSEN' ], bloecke: [ {} ] },",
               "        karten: [ { titel: 'ANPASSEN', kurz: 'ANPASSEN' }, { titel: 'Review · ANPASSEN', kurz: 'Review' } ] }",
               '};', '']
    if not pruefe.ZWEISPRACHIG:
        zeilen = zeilen[:zeilen.index('  ],') + 1] + ['};', '']
    t = ersetze_teile(v, {'Kopfdaten': '\n' + kopf + '\n',
                          'seiteneigenes CSS': '\n', 'Abbildungen': '\n',
                          'Daten': daten_kommentar(v) + '\n'.join(zeilen) + DATEN_FUSS})
    schreib(ziel, t)
    print('angelegt: %s (Datenblock und Kopfdaten ausfüllen, dann pruefe.py)' % ziel)


# --------------------------------------------------------------------------- --aktualisieren
def aktualisieren(pfade):
    v = vorlage()
    for p in pfade:
        h = lies(p)
        if pruefe.UE_MARKE not in h:
            print('übersprungen (keine Baukasten-Übung): %s' % p)
            continue
        neu_h = pruefe.ls_einsetzen(pruefe.ls_vorlage_fuer(v, h), h, pruefe.UE_TEILE)   # Sprachfach: ohne Sprach-Baustein
        if neu_h is None:
            print('FEHLER: ANPASSEN-Stellen nicht lesbar: %s' % p)
            continue
        if neu_h == h:
            print('aktuell: %s' % p)
        else:
            schreib(p, neu_h)
            print('aktualisiert: %s' % p)


# --------------------------------------------------------------------------- --kern
def kern():
    ls, ue = lies(pruefe.LS_VORLAGE), vorlage()
    neu_ue = ue
    for name, a, e in pruefe.KERN_GLEICH:
        quelle, ziel = pruefe.kern_block(ls, a, e), pruefe.kern_block(neu_ue, a, e)
        if quelle is None or ziel is None:
            print('FEHLER: Baustein %s nicht eindeutig gefunden (%s)' % (name, 'Lernseite' if quelle is None else 'Übung'))
            return 1
        if quelle != ziel:
            neu_ue = neu_ue.replace(ziel, quelle, 1)
            print('nachgezogen: %s' % name)
    if neu_ue == ue:
        print('Übungs-Baukasten hat schon den aktuellen Kern.')
    else:
        schreib(pruefe.UE_VORLAGE, neu_ue)
        print('geschrieben: %s – jetzt --aktualisieren über alle Baukasten-Übungen, dann pruefe.py' % pruefe.UE_VORLAGE)
    return 0


def main():
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if a[0] == '--neu' and len(a) == 2:
        neu(a[1])
    elif a[0] == '--aktualisieren' and len(a) >= 2:
        aktualisieren(a[1:])
    elif a[0] == '--kern' and len(a) == 1:
        return kern()
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
