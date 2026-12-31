#!/usr/bin/env python3
"""Lernseiten-Baukasten (TEIL 2.15): neue Seite anlegen, Bestandsseite überführen, Engine aktualisieren.

Aufrufe (aus dem Ordner _wartung/allgemein oder mit Pfad zu diesem Skript):
  python3 ls_ueberfuehren.py --neu ZIEL_ls.html
        legt eine neue Lernseite aus baustein_lernseite.html an – Kopfdaten und Datenblock als Gerüst
        mit ANPASSEN-Stellen (pruefe.py meldet, solange etwas fehlt).
  python3 ls_ueberfuehren.py --aktualisieren SEITE_ls.html [weitere …]
        setzt die ANPASSEN-Stellen der Seite(n) in die aktuelle Vorlage ein (neue Engine, neue Bausteine).
        Ändert nichts am Inhalt. Danach pruefe.py.
        Sprachfach (<meta name="fach"> deutsch, englisch …): Die Seite bleibt einsprachig, der Sprach-Baustein
        wird weggelassen bzw. entfernt (TEIL 3.9). Neue Sprachfach-Seite: --neu, fach eintragen, SEITE.en
        löschen, dann --aktualisieren.
  python3 ls_ueberfuehren.py ALT_ls.html [ZIEL.html]
        überführt eine frei gebaute Bestandsseite in den Baukasten (Vorgabe für ZIEL: ALT.neu.html daneben):
        - Kopfdaten: <title> und alle Meta-Tags werden übernommen (typ → Lernseite).
        - Ablaufplan: Zeilen mit data-min/data-rest werden zu SEITE.plan, data-stunde zu SEITE.stunde.
        - Karten: Reiter und Abschnitte (section.karte / .card mit id) werden zu SEITE.karten; der feste
          Inhalt einer Karte kommt als Blöcke herein: details.umweg/abkuerzung/profi → umweg/abkuerzung/profi,
          .stand/.merk/.info/.kontext/.beispiel → gleichnamige Blöcke, SVG-Grafiken → Abbildungen
          (<template id="bild-…">), Phasen-Uhren → plan-Verweise, alles andere als html-Block.
        - Interaktive Stellen (leere Container, die das alte Skript füllt; Eingabefelder; MC-Knöpfe) werden
          NICHT geraten: Sie stehen als TODO-Block auf der Karte und im Bericht, mit den Zeilen des alten
          Skripts, die sie erwähnen. Diese Aufgaben schreibt man als { art:'aufgabe', form:'…' } neu.
        Danach: TODOs abarbeiten, pruefe.py, Seite bedienen und neu laden, ?lang=en durchspielen.
        Beim Überführen ändert sich der Speicherschlüssel – gespeicherte Stände der SuS beginnen neu.
"""
import html as html_mod
import io
import json
import os
import re
import sys
from html.parser import HTMLParser

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import pruefe  # noqa: E402  (ls_teile, ls_einsetzen, LS_VORLAGE)


def lies(p):
    return io.open(p, encoding='utf-8').read()


def schreib(p, t):
    io.open(p, 'w', encoding='utf-8').write(t)


def vorlage():
    return lies(pruefe.LS_VORLAGE)


def ersetze_teile(v, neu):
    """neu: dict Name → Inhalt; die übrigen ANPASSEN-Stellen bleiben wie in der Vorlage."""
    t = pruefe.ls_teile(v)
    out, pos = [], 0
    for name, a, e in t:
        out.append(v[pos:a])
        out.append(neu.get(name, v[a:e]))
        pos = e
    out.append(v[pos:])
    return ''.join(out)


def js(x):
    """Python-Wert als JS-Literal (Zeichenketten mit einfachen Anführungszeichen)."""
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


DATEN_KOPF = '''
/* ============================================================
   ANPASSEN: Daten der Lernseite  (nur diesen Block ersetzen)
   Aufbau, Blöcke und Formen: siehe Kommentar in baustein_lernseite.html (gleiche Stelle).
   ============================================================ */
'''
DATEN_FUSS = '\n/* ============ ENDE ANPASSEN: Daten der Lernseite ============ */'


def daten_block(seite, todo_js=''):
    zeilen = ['var SEITE = {']
    for k, v in seite.items():
        if k == 'karten':
            zeilen.append('  karten: [')
            for i, kt in enumerate(v):
                zeilen.append('    ' + js(kt) + (',' if i < len(v) - 1 else ''))
            zeilen.append('  ],')
        elif k == 'plan':
            zeilen.append('  plan: [')
            for i, z in enumerate(v):
                zeilen.append('    ' + js(z) + (',' if i < len(v) - 1 else ''))
            zeilen.append('  ],')
        else:
            zeilen.append('  %s: %s,' % (k, js(v)))
    zeilen[-1] = zeilen[-1].rstrip(',')
    zeilen.append('};')
    return DATEN_KOPF + (todo_js + '\n' if todo_js else '') + '\n'.join(zeilen) + DATEN_FUSS


# --------------------------------------------------------------------------- --neu
def neu(ziel):
    name = os.path.splitext(os.path.basename(ziel))[0]
    kopf = '\n'.join([
        '<title>ANPASSEN Titel</title>',
        '<meta name="description" content="ANPASSEN: 1–2 Sätze, was auf der Seite passiert.">',
        '<meta name="keywords" content="ANPASSEN">',
        '<meta name="typ" content="Lernseite">',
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
    seite = {'version': 1, 'titel': 'ANPASSEN Titel', 'untertitel': '', 'thema': {'name': 'ANPASSEN Fachthema', 'formel': ''}, 'stunde': 45,
             'ziele': ['ANPASSEN Ziel 1', 'ANPASSEN Ziel 2'], 'sozialform': None,
             'plan': [], 'karten': [{'id': 'k1', 'titel': 'ANPASSEN', 'thema': 'Darum geht es heute', 'kurz': 'Start', 'ziel': [1],
                                     'bloecke': [{'art': 'info', 'titel': 'Worum geht es heute?', 'html': '<p>ANPASSEN: Thema, wozu man es braucht, nötiges Vorwissen</p>'}]},
                                    {'id': 'k2', 'titel': 'Das steht am Ende im Heft', 'kurz': 'Hefteintrag', 'art': 'sicherung', 'bloecke': []}],
             'en': {'titel': 'ANPASSEN', 'thema': {'name': 'ANPASSEN topic'},
                    'karten': [{'titel': 'ANPASSEN', 'thema': 'What today is about', 'kurz': 'Start',
                                'bloecke': [{'titel': 'What is today about?', 'html': '<p>ANPASSEN</p>'}]}, {'titel': 'What goes in your book', 'kurz': 'Notes'}]}}
    if not pruefe.ZWEISPRACHIG:
        del seite['en']
    daten = daten_block(seite)
    # Challenge oben auf der ersten Karte (TEIL 2.18): Stoff der Stunde davor; ohne: challenge: false
    daten = re.sub(r"(var SEITE = \{\s*version: 1,)", lambda m: m.group(1) + "\n  challenge: { titel: 'ANPASSEN', sek: 60, "
                   "gen: function(z){ return { frage: 'ANPASSEN', soll: 0 }; } },", daten, count=1)
    if pruefe.KOLLEGEN:           # Kollegen-Fassung: Challenge nur auf Wunsch
        daten = re.sub(r"\n  challenge: \{ titel: 'ANPASSEN'.*", "\n  challenge: false,", daten, count=1)
    t = ersetze_teile(vorlage(), {'Kopfdaten': '\n' + kopf + '\n', 'seiteneigenes CSS': '\n', 'Abbildungen': '\n',
                                  'Daten': daten})
    schreib(ziel, t)
    print('angelegt: %s (Datenblock und Kopfdaten ausfüllen, dann pruefe.py)' % ziel)


# --------------------------------------------------------------------------- --aktualisieren
def aktualisieren(pfade):
    v = vorlage()
    for p in pfade:
        h = lies(p)
        if pruefe.LS_MARKE not in h:
            print('übersprungen (keine Baukasten-Seite): %s' % p)
            continue
        neu_h = pruefe.ls_einsetzen(pruefe.ls_vorlage_fuer(v, h), h)   # Sprachfach: ohne Sprach-Baustein
        if neu_h is None:
            print('FEHLER: ANPASSEN-Stellen nicht lesbar: %s' % p)
            continue
        if neu_h == h:
            print('aktuell: %s' % p)
        else:
            schreib(p, neu_h)
            print('aktualisiert: %s' % p)


# --------------------------------------------------------------------------- Überführen
class Baum(HTMLParser):
    """Sehr einfacher DOM-Baum (Tag, Attribute, Kinder, Text) für die Bestandsseite."""
    LEER = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.wurzel = {'tag': '#root', 'a': {}, 'k': []}
        self.stapel = [self.wurzel]

    def handle_starttag(self, tag, attrs):
        k = {'tag': tag, 'a': dict(attrs), 'k': [], 'roh': self.get_starttag_text()}
        self.stapel[-1]['k'].append(k)
        if tag not in self.LEER:
            self.stapel.append(k)

    def handle_startendtag(self, tag, attrs):
        self.stapel[-1]['k'].append({'tag': tag, 'a': dict(attrs), 'k': [], 'roh': self.get_starttag_text(), 'zu': True})

    def handle_endtag(self, tag):
        for i in range(len(self.stapel) - 1, 0, -1):
            if self.stapel[i]['tag'] == tag:
                del self.stapel[i:]
                return

    def handle_data(self, d):
        self.stapel[-1]['k'].append(d)

    def handle_entityref(self, n):
        self.stapel[-1]['k'].append('&%s;' % n)

    def handle_charref(self, n):
        self.stapel[-1]['k'].append('&#%s;' % n)

    def handle_comment(self, d):
        pass


def html_von(k):
    if isinstance(k, str):
        return k
    if k.get('zu'):
        return k['roh']
    innen = ''.join(html_von(x) for x in k['k'])
    if k['tag'] in Baum.LEER:
        return k['roh']
    return '%s%s</%s>' % (k['roh'], innen, k['tag'])


def text_von(k):
    if isinstance(k, str):
        return k
    return ''.join(text_von(x) for x in k['k'])


def klassen(k):
    return (k.get('a', {}).get('class') or '').split() if isinstance(k, dict) else []


def finde(k, bed, out=None):
    out = [] if out is None else out
    if isinstance(k, dict):
        if bed(k):
            out.append(k)
        for x in k['k']:
            finde(x, bed, out)
    return out


def kurztext(t, n=80):
    t = re.sub(r'<span class="(?:gc-name|sf|auf-hinweis)[^"]*"[^>]*>.*?</span>', ' ', t, flags=re.S)
    t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).strip()
    t = html_mod.unescape(t)
    return t[:n]


def ohne_nummer(t):
    return re.sub(r'^\s*\d+\s*[·.:]\s*', '', t)


def ohne_symbol(t):
    return re.sub(r'^[^\wÄÖÜäöü(„"]+', '', t).strip()


def ueberfuehren(alt, ziel):
    h = lies(alt)
    name = os.path.splitext(os.path.basename(alt))[0]
    bericht, bilder, todo_js = [], [], []
    # Kopfdaten
    titel = re.search(r'<title>(.*?)</title>', h, re.S)
    metas = re.findall(r'<meta\s+name="(?!viewport)([^"]+)"\s+content="([^"]*)"\s*/?>', h)
    kopf = ['<title>%s</title>' % (titel.group(1).strip() if titel else 'ANPASSEN')]
    gesehen = set()
    for n, c in metas:
        if n in gesehen:
            continue
        gesehen.add(n)
        if n == 'typ':
            c = 'Lernseite'
        kopf.append('<meta name="%s" content="%s">' % (n, c))
    if 'titel-en' not in gesehen and not pruefe.ls_sprachfach(h) and pruefe.ZWEISPRACHIG:
        kopf.append('<meta name="titel-en" content="ANPASSEN English title">')
        bericht.append('Meta-Tag titel-en fehlte – ANPASSEN eingesetzt.')
    # Körper parsen (ohne Skripte, Styles, Bausteine)
    koerper = h[h.find('<body'):] if '<body' in h else h
    skripte = '\n'.join(re.findall(r'<script\b[^>]*>(.*?)</script>', koerper, re.S))
    SKRIPT_IDS.update(re.findall(r'''(?:getElementById\(|aufgabe\(|\$\()\s*['"]([\w-]+)['"]''', skripte))
    koerper = re.sub(r'<!-- =+\s*BAUSTEIN:.*?ENDE BAUSTEIN[^>]*-->', ' ', koerper, flags=re.S)
    koerper = re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<template\b.*?</template>', ' ', koerper, flags=re.S)
    b = Baum()
    b.feed(koerper)
    W = b.wurzel
    h1 = finde(W, lambda k: k['tag'] == 'h1')
    seite = {'version': 1, 'titel': kurztext(html_von(h1[0]), 200) if h1 else 'ANPASSEN', 'untertitel': ''}
    # Ablaufplan
    plan_d = finde(W, lambda k: k['tag'] == 'details' and 'plan' in klassen(k))
    plan, karte_von_uhr = [], {}
    if plan_d:
        std = plan_d[0]['a'].get('data-stunde')
        if std and std.isdigit():
            seite['stunde'] = int(std)
        for i, tr in enumerate(finde(plan_d[0], lambda k: k['tag'] == 'tr' and 'data-min' in k['a'])):
            zellen = [kurztext(html_von(td), 120) for td in tr['k'] if isinstance(td, dict) and td['tag'] in ('td', 'th')]
            z = {'id': 'p%d' % (i + 1), 'was': zellen[1] if len(zellen) > 1 else '', 'min': float(tr['a']['data-min'].replace(',', '.'))}
            if z['min'] == int(z['min']):
                z['min'] = int(z['min'])
            if zellen and zellen[0].strip().isdigit():
                z['karte'] = 'k%s' % zellen[0].strip()
            if len(zellen) > 4:
                sf = zellen[4].lower()
                z['sf'] = 'ga' if 'grupp' in sf else 'pa' if 'zweit' in sf or 'pa' in sf else 'ea' if 'allein' in sf or 'ea' in sf else 'alle'
            if len(zellen) > 5:
                z['auftrag'] = zellen[5]
            if 'data-rest' in tr['a']:
                z['rest'] = True
            plan.append(z)
        seite['plan'] = plan
        bericht.append('Ablaufplan: %d Zeilen übernommen (Karte/Sozialform aus den Spalten geraten – prüfen).' % len(plan))
    else:
        seite['stunde'] = 45
    # Sozialform-Wahl
    if finde(W, lambda k: k['a'].get('id') in ('gc-box',) or 'sozial' in klassen(k)):
        seite['sozialform'] = {'wahl': True, 'grundform': 'ga', 'methode': 'ANPASSEN', 'praesentation': True}
        bericht.append('Sozialform-Wahl gefunden – SEITE.sozialform gesetzt (Methode, Rollen, Gruppen-Check prüfen).')
    else:
        seite['sozialform'] = None
    seite['ziele'] = ['ANPASSEN Ziel 1', 'ANPASSEN Ziel 2']
    # Reiter → Kurznamen
    kurz = {}
    for t in finde(W, lambda k: k['tag'] == 'button' and any(x in k['a'] for x in ('data-ziel', 'data-k', 'data-card', 'data-tab'))):
        z = t['a'].get('data-ziel') or t['a'].get('data-k') or t['a'].get('data-card') or t['a'].get('data-tab')
        kurz[z] = ohne_nummer(kurztext(html_von(t), 60))
    # Karten
    sek = finde(W, lambda k: k['tag'] in ('section', 'div') and k['a'].get('id') and
                (('karte' in klassen(k)) or ('card' in klassen(k)) or re.match(r'^k\d+$', k['a'].get('id', ''))))
    sek = [s for s in sek if not any(s is not o and s in finde(o, lambda k: True) for o in sek)]
    karten = []
    for ki, s in enumerate(sek):
        kid = 'k%d' % (ki + 1)
        h2 = finde(s, lambda k: k['tag'] in ('h2',))
        karte = {'id': kid, 'titel': ohne_nummer(kurztext(html_von(h2[0]), 200)) if h2 else kurz.get(s['a']['id'], 'Karte %d' % (ki + 1)),
                 'kurz': kurz.get(s['a']['id'], '') or kurz.get(kid, ''), 'bloecke': []}
        karte['bloecke'] = bloecke_aus(s, kid, h2[0] if h2 else None, bilder, todo_js, skripte, bericht, plan)
        uhren = finde(s, lambda k: 'gc-uhr' in klassen(k))
        for u in uhren:
            m = u['a'].get('data-min')
            treffer = [z for z in plan if str(z['min']) == m and z.get('karte') in (kid, None)]
            if treffer:
                karte_von_uhr.setdefault(kid, treffer[0]['id'])
        if kid in karte_von_uhr:
            karte['plan'] = karte_von_uhr[kid]
        karten.append(karte)
    seite['karten'] = karten
    sprachfach = pruefe.ls_sprachfach(h)          # Deutsch, Englisch …: einsprachig, ohne SEITE.en (TEIL 3.9)
    if not sprachfach:
        seite['en'] = {'titel': 'ANPASSEN', 'karten': [{'titel': 'ANPASSEN'} for _ in karten]}
    bericht.insert(0, '%d Karten, %d Abbildungen übernommen.' % (len(karten), len(bilder)))
    v = pruefe.ls_vorlage_fuer(vorlage(), h)
    neu_h = ersetze_teile(v, {'Kopfdaten': '\n' + '\n'.join(kopf) + '\n', 'seiteneigenes CSS': '\n',
                              'Abbildungen': '\n' + '\n'.join(bilder) + ('\n' if bilder else ''),
                              'Daten': daten_block(seite, '\n'.join(todo_js))})
    schreib(ziel, neu_h)
    print('überführt: %s → %s' % (alt, ziel))
    for z in bericht:
        print('  - ' + z)
    print('Nächste Schritte: TODO-Blöcke als Aufgaben schreiben (form …), Ziele eintragen, en-Texte, dann pruefe.py, '
          'Seite bedienen und neu laden, ?lang=en.')


BLOCK_KLASSE = {'stand': 'stand', 'merk': 'merk', 'merke': 'merk', 'info': 'info', 'kontext': 'kontext',
                'beispiel': 'beispiel', 'heftbox': 'heft', 'heft': 'heft'}
WEG_KLASSE = {'umweg': 'umweg', 'abkuerzung': 'abkuerzung', 'profi': 'profi'}


def bloecke_aus(s, kid, h2, bilder, todo_js, skripte, bericht, plan):
    out, puffer = [], []

    def leeren():
        if out and out[-1].get('_offen') and not (puffer and not ''.join(puffer).strip()):
            pass
        t = ''.join(puffer).strip()
        if re.sub(r'<[^>]+>|\s|&nbsp;', '', t):
            out.append({'art': 'html', 'html': t})
        puffer.clear()

    for x in s['k']:
        if x is h2:
            continue
        if isinstance(x, str):
            puffer.append(x)
            continue
        kl = klassen(x)
        tag = x['tag']
        if tag == 'svg':
            leeren()
            bid = 'bild-%s-%d' % (kid, len(bilder) + 1)
            bilder.append('<template id="%s">%s</template>' % (bid, html_von(x)))
            out.append({'art': 'bild', 'vorlage': bid})
            continue
        if 'gc-uhr' in kl:
            continue
        sfk = next((c[7:] for c in kl if c in ('gc-nur-ea', 'gc-nur-pa', 'gc-nur-ga')), None)
        if tag == 'details' and 'sozbox' in kl and sfk:
            leeren()
            summ = finde(x, lambda k: k['tag'] == 'summary')
            kinder = [k for k in x['k'] if k is not (summ[0] if summ else None)]
            elem = [k for k in kinder if isinstance(k, dict)]
            if len(elem) == 1 and 'dinhalt' in klassen(elem[0]):
                kinder = elem[0]['k']
            inhalt = ''.join(html_von(k) for k in kinder).strip()
            if out and out[-1].get('art') == 'auftrag' and sfk not in out[-1] and out[-1].get('_offen'):
                out[-1][sfk] = inhalt
            else:
                out.append({'art': 'auftrag', sfk: inhalt, '_offen': True})
            continue
        weg = next((WEG_KLASSE[c] for c in kl if c in WEG_KLASSE), None)
        if tag == 'details' and weg:
            leeren()
            summ = finde(x, lambda k: k['tag'] == 'summary')
            titel = ohne_symbol(kurztext(html_von(summ[0]), 160)) if summ else ''
            kinder = [k for k in x['k'] if k is not (summ[0] if summ else None)]
            elem = [k for k in kinder if isinstance(k, dict)]
            if len(elem) == 1 and set(klassen(elem[0])) & {'dinhalt', 'innen'}:
                kinder = elem[0]['k']
            innen = {'tag': 'div', 'a': {}, 'k': kinder, 'roh': '<div>'}
            b = {'art': weg, 'titel': titel, 'bloecke': bloecke_aus(innen, kid, None, bilder, todo_js, skripte, bericht, plan)}
            if weg == 'abkuerzung':
                b['check'] = b.pop('bloecke')
                b['sprung'] = 'ANPASSEN'
            out.append(b)
            continue
        art = next((BLOCK_KLASSE[c] for c in kl if c in BLOCK_KLASSE), None)
        if art and not interaktiv(x):
            leeren()
            kinder = list(x['k'])
            erst = next((k for k in kinder if not (isinstance(k, str) and not k.strip())), None)
            titel = None
            if isinstance(erst, dict) and erst['tag'] in ('h3', 'h4') and art != 'stand':
                titel = ''.join(html_von(k) for k in erst['k']).strip()
                kinder.remove(erst)
            inhalt = ''.join(html_von(k) for k in kinder).strip()
            if art == 'stand':
                inhalt = re.sub(r'^\s*<p>\s*<b>\s*Wo wir gerade stehen:?\s*</b>\s*', '<p>', inhalt)
            blk = {'art': art, 'html': inhalt}
            if titel is not None:
                blk['titel'] = titel
            out.append(blk)
            continue
        if interaktiv(x):
            leeren()
            ids = [k['a']['id'] for k in finde(x, lambda k: k['a'].get('id'))] or [x['a'].get('id', '?')]
            titel = finde(x, lambda k: k['tag'] == 'h3')
            zeilen = []
            for i in ids:
                for z in skripte.splitlines():
                    if re.search(r"['\"#]%s['\"]" % re.escape(i), z) and len(zeilen) < 12:
                        zeilen.append(z.strip()[:220])
            nr = len(todo_js) + 1
            todo_js.append('/* TODO %d (Karte %s, „%s“): interaktive Stelle %s – als { art:\'aufgabe\', id, frage, form, … } neu schreiben.\n   Altes Skript:\n     %s */'
                           % (nr, kid, kurztext(html_von(titel[0]), 60) if titel else '', ', '.join('#' + i for i in ids[:6]),
                              '\n     '.join(z.replace('*/', '* /') for z in zeilen) or '(keine Zeile gefunden)'))
            out.append({'art': 'html', 'html': '<p class="lk-fehlt">TODO %d: Aufgabe „%s“ neu als Aufgabe schreiben.</p>' % (nr, kurztext(text_von(x), 70))})
            bericht.append('Karte %s: TODO %d – interaktive Stelle (%s)' % (kid, nr, kurztext(text_von(x), 50)))
            continue
        puffer.append(html_von(x))
    leeren()
    for blk in out:
        blk.pop('_offen', None)
    return out


SKRIPT_IDS = set()


def interaktiv(k):
    """Eingaben, MC-Knöpfe, Aufgaben-Blöcke oder leere Container, die das alte Skript füllt."""
    if not isinstance(k, dict):
        return False
    return bool(finde(k, lambda x: x['tag'] in ('input', 'select', 'textarea') or 'data-ok' in x['a'] or
                      'btn-pruefen' in klassen(x) or 'aufgabe' in klassen(x) or
                      (x['a'].get('id') in SKRIPT_IDS and not text_von(x).strip())))


def main():
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if a[0] == '--neu' and len(a) == 2:
        neu(a[1])
    elif a[0] == '--aktualisieren' and len(a) >= 2:
        aktualisieren(a[1:])
    elif not a[0].startswith('--'):
        alt = a[0]
        ziel = a[1] if len(a) > 1 else os.path.splitext(alt)[0] + '.neu.html'
        ueberfuehren(alt, ziel)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
