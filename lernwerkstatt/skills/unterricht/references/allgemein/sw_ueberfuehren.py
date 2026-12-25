#!/usr/bin/env python3
"""Schreibwerkstatt-Baukasten (TEIL 2.17): neue Schreibwerkstatt anlegen, Engine in Seiten aktualisieren, Kern nachziehen.

Aufrufe (aus dem Ordner _wartung/allgemein oder mit Pfad zu diesem Skript):
  python3 sw_ueberfuehren.py --neu ZIEL_sw.html
        legt eine neue Schreibwerkstatt aus baustein_schreibwerkstatt.html an – Kopfdaten und Datenblock WERKSTATT
        als Gerüst mit ANPASSEN-Stellen (pruefe.py meldet, solange etwas fehlt).
  python3 sw_ueberfuehren.py --aktualisieren SEITE_sw.html [weitere …]
        setzt die ANPASSEN-Stellen der Seite(n) in die aktuelle Vorlage ein (neue Engine, neuer Seiten-Kern,
        neue Bausteine wie Langtext). Ändert nichts am Inhalt. Danach pruefe.py.
        Sprachfach (<meta name="fach"> deutsch, englisch …): Die Seite bleibt einsprachig (TEIL 3.9).
  python3 sw_ueberfuehren.py --kern
        zieht die gemeinsamen Bausteine (Seiten-Kern, Langtext, Formeltool, Zeichenfeld, Dauer-Speicher, Sprache,
        Navigationsleiste, Dino, MathJax-Notfall, Schreibhilfen, CSS) aus baustein_lernseite.html in
        baustein_schreibwerkstatt.html nach (pruefe.py KERNGLEICH). Danach --aktualisieren über alle _sw-Seiten.
"""

import io
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import pruefe  # noqa: E402  (ls_teile, ls_einsetzen, SW_VORLAGE, SW_TEILE, KERN_GLEICH)
import json  # noqa: E402
import re  # noqa: E402


def js(x):
    """Python-Wert als JS-Literal (wie in ls_ueberfuehren.py; hier eigen, weil das Kollegen-Plug-in den
    Lernseiten-Baukasten noch nicht enthält)."""
    if isinstance(x, str):
        return "'" + x.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '\\n').replace('</script', '<\\/script') + "'"
    if isinstance(x, bool):
        return 'true' if x else 'false'
    if x is None:
        return 'null'
    if isinstance(x, (int, float)):
        return json.dumps(x)
    if isinstance(x, list):
        return '[ ' + ', '.join(js(e) for e in x) + ' ]'
    if isinstance(x, dict):
        return '{ ' + ', '.join('%s: %s' % (k if re.match(r'^[A-Za-z_]\w*$', k) else js(k), js(v)) for k, v in x.items()) + ' }'
    raise TypeError(type(x))


def lies(p):
    return io.open(p, encoding='utf-8').read()


def schreib(p, t):
    io.open(p, 'w', encoding='utf-8').write(t)


def vorlage():
    return lies(pruefe.SW_VORLAGE)


def ersetze_teile(v, neu):
    """neu: dict Name → Inhalt; die übrigen ANPASSEN-Stellen bleiben wie in der Vorlage."""
    t = pruefe.ls_teile(v, pruefe.SW_TEILE)
    out, pos = [], 0
    for name, a, e in t:
        out.append(v[pos:a])
        out.append(neu.get(name, v[a:e]))
        pos = e
    out.append(v[pos:])
    return ''.join(out)


def daten_kommentar(v):
    """Der Erklär-Kommentar über dem Datenblock der Vorlage (bleibt in jeder Seite stehen)."""
    t = pruefe.ls_teile(v, pruefe.SW_TEILE)[3]
    d = v[t[1]:t[2]]
    return d[:d.index('var WERKSTATT')]


DATEN_FUSS = '/* ============ ENDE ANPASSEN: Daten der Schreibwerkstatt ============ */'


# --------------------------------------------------------------------------- --neu
def neu(ziel):
    v = vorlage()
    kopf = '\n'.join([
        '<title>ANPASSEN Thema – Schreibwerkstatt (Klasse …)</title>',
        '<meta name="description" content="ANPASSEN: 1–2 Sätze, was geschrieben wird.">',
        '<meta name="keywords" content="ANPASSEN">',
        '<meta name="typ" content="Schreibwerkstatt">',
        '<meta name="klasse" content="ANPASSEN">',
        '<meta name="fach" content="ANPASSEN">',
        '<meta name="oberthema" content="ANPASSEN">',
        '<meta name="thema" content="ANPASSEN">',
        '<meta name="standards" content="ANPASSEN">',   # bildungsstandards.md, z. B. L-RF; Arg; Geo
        '<meta name="alltag" content="ANPASSEN">',      # Kontext der Seite oder: keine
        '<meta name="titel-en" content="ANPASSEN English title">'])
    if not pruefe.ZWEISPRACHIG:   # LW_ZWEISPRACHIG=aus: nur Deutsch, kein titel-en, kein en-Teil
        kopf = kopf.replace('\n<meta name="titel-en" content="ANPASSEN English title">', '')
    k = [
        {'id': 'k1', 'titel': 'ANPASSEN Karte 1', 'kurz': 'ANPASSEN', 'bloecke': [
            {'art': 'info', 'html': '<p>ANPASSEN Material</p>'},
            {'art': 'aufgabe', 'id': 'a1', 'titel': 'ANPASSEN', 'form': 'langtext', 'min': 40, 'kontext': True,
             'frage': 'ANPASSEN Operator …', 'erwartung': ['ANPASSEN', 'ANPASSEN'], 'muster': '<p>ANPASSEN</p>'}]},
    ]
    zeilen = ['var WERKSTATT = {', '  version: 1,', "  titel: 'ANPASSEN Titel',", "  untertitel: '',",
              "  ueberblick: { ziele: [ 'ANPASSEN' ] },", '  karten: [']
    zeilen += ['    ' + js(x) + (',' if i < len(k) - 1 else '') for i, x in enumerate(k)]
    zeilen += ['  ],', "  en: { titel: 'ANPASSEN', ueberblick: { ziele: [ 'ANPASSEN' ] },",
               "        karten: [ { titel: 'ANPASSEN', kurz: 'ANPASSEN', bloecke: [ { html: '<p>ANPASSEN</p>' }, "
               "{ titel: 'ANPASSEN', frage: 'ANPASSEN', erwartung: [ 'ANPASSEN', 'ANPASSEN' ], muster: '<p>ANPASSEN</p>' } ] } ] }",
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
        if pruefe.SW_MARKE not in h:
            print('übersprungen (keine Baukasten-Schreibwerkstatt): %s' % p)
            continue
        neu_h = pruefe.ls_einsetzen(pruefe.ls_vorlage_fuer(v, h), h, pruefe.SW_TEILE)   # Sprachfach: ohne Sprach-Baustein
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
        if name in pruefe.KERN_NICHT_SW:
            continue
        quelle, ziel = pruefe.kern_block(ls, a, e), pruefe.kern_block(neu_ue, a, e)
        if quelle is None or ziel is None:
            print('FEHLER: Baustein %s nicht eindeutig gefunden (%s)' % (name, 'Lernseite' if quelle is None else 'Schreibwerkstatt'))
            return 1
        if quelle != ziel:
            neu_ue = neu_ue.replace(ziel, quelle, 1)
            print('nachgezogen: %s' % name)
    if neu_ue == ue:
        print('Schreibwerkstatt-Baukasten hat schon den aktuellen Kern.')
    else:
        schreib(pruefe.SW_VORLAGE, neu_ue)
        print('geschrieben: %s – jetzt --aktualisieren über alle _sw-Seiten, dann pruefe.py' % pruefe.SW_VORLAGE)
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
