#!/usr/bin/env python3
"""GeoGebra-Baukasten: neue GeoGebra-Seite anlegen, Seiten aktualisieren, prüfen, Vorlagen nachziehen.

Die beiden Vorlagen baustein_geogebra_ls.html (Lernseite) und baustein_geogebra_ue.html (Übung) sind normale
Seiten des Lernseiten- bzw. Übungs-Baukastens (_wartung/allgemein). Dazu kommen zwei markierte Blöcke in den
ANPASSEN-Stellen: das GEOGEBRA-CSS und die GEOGEBRA-SCHREIBHILFEN (eingaben, bauen, einstellung, werkzeug,
kontrollbild). Quelle dieser beiden Blöcke ist baustein_geogebra_ls.html.

Aufrufe:
  python3 gg_ueberfuehren.py --neu ZIEL_ls.html | ZIEL_ue.html
        neue Seite als Gerüst; der Dateiname entscheidet, ob Lernseite oder Übung.
  python3 gg_ueberfuehren.py --aktualisieren SEITE.html [weitere …]
        neue Engine aus dem allgemeinen Baukasten und neue GeoGebra-Blöcke einsetzen; der Inhalt bleibt.
  python3 gg_ueberfuehren.py --pruefen SEITE.html [weitere …]
        GeoGebra-Regeln, die pruefe.py nicht kennt (GeoGebra-Blöcke aktuell, keine Ersatz-Werkzeuge, jede Karte mit
        „Wo wir gerade stehen“, nur geprüfte Befehle, keine Links). Danach immer auch ../allgemein/pruefe.py.
  python3 gg_ueberfuehren.py --kern
        nach Änderungen am allgemeinen Baukasten oder an den GeoGebra-Blöcken: beide Vorlagen nachziehen.
"""
import io
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', 'allgemein'))
import pruefe  # noqa: E402

VORLAGEN = {'ls': os.path.join(HIER, 'baustein_geogebra_ls.html'), 'ue': os.path.join(HIER, 'baustein_geogebra_ue.html')}
ALLGEMEIN = {'ls': (pruefe.LS_VORLAGE, pruefe.LS_TEILE), 'ue': (pruefe.UE_VORLAGE, pruefe.UE_TEILE)}
BLOECKE = [('GeoGebra-CSS', '/* ===== GEOGEBRA-CSS (', '/* ===== ENDE GEOGEBRA-CSS ===== */'),
           ('GeoGebra-Schreibhilfen', '/* ===== GEOGEBRA-SCHREIBHILFEN (', '/* ===== ENDE GEOGEBRA-SCHREIBHILFEN ===== */')]
BEFEHLE = os.path.join(HIER, 'geogebra_befehle_geprueft.md')
ERSATZ_BLOECKE = ('demo', 'hunderterfeld', 'bruchstreifen')
ERSATZ_FORMEN = ('regler', 'punkte', 'konstruktion', 'geraet')


def lies(p):
    return io.open(p, encoding='utf-8').read()


def schreib(p, t):
    io.open(p, 'w', encoding='utf-8').write(t)


def art_von(h):
    """'ls' oder 'ue' für eine Seite des GeoGebra-Baukastens, sonst None."""
    if any(h.count(a) != 1 or h.count(e) != 1 for _, a, e in BLOECKE):
        return None
    return 'ls' if pruefe.LS_MARKE in h else 'ue' if pruefe.UE_MARKE in h else None


def block(h, a, e):
    i = h.index(a)
    return h[i:h.index(e, i) + len(e)]


def aktuell(h, art):
    """Seite mit der aktuellen Engine und den aktuellen GeoGebra-Blöcken; None, wenn ANPASSEN-Stellen fehlen."""
    quelle = lies(VORLAGEN['ls'])
    pfad, teile = ALLGEMEIN[art]
    neu_h = pruefe.ls_einsetzen(lies(pfad), h, teile)
    if neu_h is None:
        return None
    for _, a, e in BLOECKE:
        neu_h = neu_h.replace(block(neu_h, a, e), block(quelle, a, e), 1)
    return neu_h


# --------------------------------------------------------------------------- --neu
KOPF = '''
<title>ANPASSEN Titel</title>
<meta name="description" content="ANPASSEN: 1–2 Sätze, welche Bedienung die Seite erklärt.">
<meta name="keywords" content="GeoGebra, ANPASSEN">
<meta name="typ" content="%s">
<meta name="klasse" content="ANPASSEN">
<meta name="fach" content="mathe">
<meta name="oberthema" content="GeoGebra Suite">
<meta name="thema" content="ANPASSEN">
<meta name="titel-en" content="ANPASSEN English title">
<meta name="kernkompetenzen" content="ANPASSEN">
<meta name="standards" content="ANPASSEN">
<meta name="alltag" content="ANPASSEN">
'''
STAND = "{ art: 'stand', html: 'ANPASSEN' }"
BAUEN = "bauen('ANPASSEN', [ 'ANPASSEN' ])"
DATEN = {'ls': '''var SEITE = {
  version: 1,
  titel: 'ANPASSEN Titel',
  untertitel: 'ANPASSEN',
  ziele: [ 'ANPASSEN Ziel 1', 'ANPASSEN Ziel 2' ],
  karten: [
    { id: 'k1', titel: 'ANPASSEN', kurz: 'ANPASSEN', ziel: [ 1 ], bloecke: [ @S, @B ] },
    { id: 'k2', titel: 'ANPASSEN', kurz: 'ANPASSEN', ziel: [ 1 ], bloecke: [ @S, @B ] },
    { id: 'k3', titel: 'ANPASSEN', kurz: 'ANPASSEN', ziel: [ 2 ], bloecke: [ @S, @B ] },
    { id: 'k4', titel: 'Überprüfe dich', kurz: 'Überprüfe dich', art: 'sicherung', bloecke: [ @S ] }
  ],
  en: {
    titel: 'ANPASSEN', untertitel: 'ANPASSEN', ziele: [ 'ANPASSEN', 'ANPASSEN' ],
    karten: [
      { titel: 'ANPASSEN', kurz: 'ANPASSEN', bloecke: [ @S, @B ] },
      { titel: 'ANPASSEN', kurz: 'ANPASSEN', bloecke: [ @S, @B ] },
      { titel: 'ANPASSEN', kurz: 'ANPASSEN', bloecke: [ @S, @B ] },
      { titel: 'Check yourself', kurz: 'Check yourself', bloecke: [ @S ] }
    ]
  }
};
''', 'ue': '''var UEBUNG = {
  version: 1,
  titel: 'ANPASSEN Titel',
  untertitel: 'ANPASSEN',
  ueberblick: { ziele: [ 'ANPASSEN' ], bloecke: [ @S, eingaben([ [ 'ANPASSEN', 'ANPASSEN' ] ]) ] },
  karten: [
    { id: 'k1', titel: 'ANPASSEN', kurz: 'ANPASSEN', bloecke: [ @S, @B ], stufen: { g: [], f: [], p: [] } },
    { id: 'k2', titel: 'ANPASSEN', kurz: 'ANPASSEN', bloecke: [ @S ], stufen: { g: [], f: [], p: [] } },
    { id: 'kw', art: 'wiederholung', titel: 'Wiederholung · ANPASSEN', kurz: 'Wiederholung', kern: '', bloecke: [ @S ], stufen: { g: [], f: [] } }
  ],
  en: {
    titel: 'ANPASSEN', untertitel: 'ANPASSEN', ueberblick: { ziele: [ 'ANPASSEN' ], bloecke: [ @S, eingaben([ [ 'ANPASSEN', 'ANPASSEN' ] ]) ] },
    karten: [
      { titel: 'ANPASSEN', kurz: 'ANPASSEN', bloecke: [ @S, @B ] },
      { titel: 'ANPASSEN', kurz: 'ANPASSEN', bloecke: [ @S ] },
      { titel: 'Review · ANPASSEN', kurz: 'Review', bloecke: [ @S ] }
    ]
  }
};
'''}


def ohne_englisch(kopf, daten):
    """Gerüst ohne englischen Teil (Kollegen-Fassung: zweisprachig nur auf Wunsch, LW_ZWEISPRACHIG=an)."""
    kopf = kopf.replace('<meta name="titel-en" content="ANPASSEN English title">\n', '')
    return kopf, re.sub(r',\n  en: \{.*\n  \}\n\};\n$', '\n};\n', daten, flags=re.S)


def neu(ziel):
    art = 'ls' if ziel.endswith('_ls.html') else 'ue' if ziel.endswith('_ue.html') else None
    if not art:
        print('FEHLER: Der Dateiname muss auf _ls.html oder _ue.html enden (TEIL 9).')
        return 1
    if os.path.exists(ziel):
        print('FEHLER: %s gibt es schon.' % ziel)
        return 1
    v = lies(VORLAGEN[art])
    teile = ALLGEMEIN[art][1]
    (_, ka, ke), (_, ca, ce), (_, aa, ae), (_, da, de) = pruefe.ls_teile(v, teile)
    daten = v[da:de]
    kopf, fuss = daten[:daten.index('\nvar ')], teile[3][2]
    inhalt = DATEN[art].replace('@S', STAND).replace('@B', BAUEN)
    meta = KOPF
    if not pruefe.ZWEISPRACHIG:
        meta, inhalt = ohne_englisch(meta, inhalt)
    schreib(ziel, v[:ka] + meta % ('Lernseite' if art == 'ls' else 'Übung') + v[ke:aa] + '\n' + v[ae:da] +
            kopf + '\n' + inhalt + fuss + v[de:])
    print('angelegt: %s (Kopfdaten und Daten ausfüllen, dann --pruefen und pruefe.py)' % ziel)
    return 0


# --------------------------------------------------------------------------- --aktualisieren
def aktualisieren(pfade):
    schlecht = 0
    for p in pfade:
        h = lies(p)
        art = art_von(h)
        neu_h = aktuell(h, art) if art else None
        if neu_h is None:
            print('übersprungen (keine Seite des GeoGebra-Baukastens): %s' % p)
            schlecht = 1
        elif neu_h == h:
            print('aktuell: %s' % p)
        else:
            schreib(p, neu_h)
            print('aktualisiert: %s' % p)
    return schlecht


# --------------------------------------------------------------------------- --pruefen
def _alle(x):
    """Alle Blöcke und Aufgaben eines Datenblocks, ohne die englische Fassung."""
    if isinstance(x, list):
        for y in x:
            yield from _alle(y)
    elif isinstance(x, dict):
        yield x
        for k, v in x.items():
            if k != 'en':
                yield from _alle(v)


def pruefen_seite(p):
    h = lies(p)
    art = art_von(h)
    if not art:
        return ['keine Seite des GeoGebra-Baukastens (Blöcke GEOGEBRA-CSS und GEOGEBRA-SCHREIBHILFEN fehlen oder sind doppelt)']
    funde = []
    quelle = lies(VORLAGEN['ls'])
    for name, a, e in BLOECKE:
        if block(h, a, e) != block(quelle, a, e):
            funde.append('%s weicht von der Vorlage ab – gg_ueberfuehren.py --aktualisieren' % name)
    if '<meta name="oberthema" content="GeoGebra Suite">' not in h:
        funde.append('oberthema ist nicht „GeoGebra Suite“')
    erg = pruefe._ls_daten_json(h, ALLGEMEIN[art][1], 'SEITE' if art == 'ls' else 'UEBUNG')
    if not erg or erg[0] is None:
        return funde + ['Datenblock nicht auswertbar: %s' % (erg[1] if erg else 'node fehlt')]
    D = erg[0]
    if D.get('weiter'):
        funde.append('Weiter-Knopf – GeoGebra-Seiten verlinken sich nicht untereinander')
    for b in _alle(D):
        if b.get('art') in ERSATZ_BLOECKE:
            funde.append('Block %s ersetzt die Arbeit in GeoGebra' % b['art'])
        if b.get('art') == 'aufgabe' and b.get('form') in ERSATZ_FORMEN:
            funde.append('Aufgabe %s: Form %s ersetzt die Arbeit in GeoGebra' % (b.get('id'), b['form']))
        if b.get('art') == 'link':
            funde.append('Link-Block – GeoGebra-Seiten verlinken sich nicht untereinander')
    for k in D.get('karten') or []:
        if ((k.get('bloecke') or [{}])[0] or {}).get('art') != 'stand':
            funde.append('Karte %s beginnt nicht mit „Wo wir gerade stehen“ (art:\'stand\')' % k.get('id'))
    # Befehle: großgeschriebenes Wort direkt vor einer Klammer in <code>
    codes = re.findall(r'<code>(.*?)</code>', re.sub(r'\\"', '"', _texte(D)), re.S)
    namen = set(n for c in codes for n in re.findall(r'(?<![\wÄÖÜäöüß])([A-ZÄÖÜ][a-zäöüß]\w*)\s*\(', c))
    bekannt = set(re.findall(r'(?<![\wÄÖÜäöüß])([A-ZÄÖÜ][a-zäöüß]\w*)\s*\(', lies(BEFEHLE)))
    for n in sorted(namen - bekannt):
        funde.append('Befehl %s( steht nicht in geogebra_befehle_geprueft.md – im Handbuch nachschlagen und eintragen' % n)
    return funde


def _texte(x):
    if isinstance(x, str):
        return x + '\n'
    if isinstance(x, list):
        return ''.join(_texte(y) for y in x)
    if isinstance(x, dict):
        return ''.join(_texte(v) for k, v in x.items() if k != 'en')
    return ''


def pruefen(pfade):
    summe = 0
    for p in pfade:
        funde = pruefen_seite(p)
        summe += len(funde)
        print('%s: %s' % (os.path.basename(p), 'ohne Befund' if not funde else '%d Befund(e)' % len(funde)))
        for f in funde:
            print('   - ' + f)
    return 1 if summe else 0


# --------------------------------------------------------------------------- --kern
def kern():
    fehler = 0
    for art, p in VORLAGEN.items():
        h = lies(p)
        neu_h = aktuell(h, art)
        if neu_h is None:
            print('FEHLER: ANPASSEN-Stellen nicht lesbar: %s' % os.path.basename(p))
            fehler = 1
        elif neu_h == h:
            print('aktuell: %s' % os.path.basename(p))
        else:
            schreib(p, neu_h)
            print('nachgezogen: %s – jetzt --aktualisieren über alle Seiten des GeoGebra-Baukastens' % os.path.basename(p))
    return fehler


def main():
    a = sys.argv[1:]
    if a and a[0] == '--neu' and len(a) == 2:
        return neu(a[1])
    if a and a[0] == '--aktualisieren' and len(a) > 1:
        return aktualisieren(a[1:])
    if a and a[0] == '--pruefen' and len(a) > 1:
        return pruefen(a[1:])
    if a == ['--kern']:
        return kern()
    print(__doc__)
    return 0 if not a or a[0] in ('-h', '--help') else 2


if __name__ == '__main__':
    sys.exit(main())
