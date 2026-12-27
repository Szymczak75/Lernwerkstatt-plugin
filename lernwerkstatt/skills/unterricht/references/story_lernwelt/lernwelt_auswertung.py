"""Excel-Auswertung einer Lernwelt (Lernseiten-Anweisung TEIL 2.14) – für jede Lernwelt.

Aufruf:  python3 lernwelt_auswertung.py <basislager_lw.html oder welt.js> [ausgabe.xlsx]
Liest den Datenblock `var WELT = {…}` aus dem Basislager oder einer Daten-Datei (braucht node).
Standard-Ausgabe: auswertung_<basislager ohne _lw>.xlsx neben der Eingabe.
Ist die Eingabe das Basislager, entsteht daneben auch die Auswertungsseite <thema>_auswertung.html
(aus baustein_lernwelt_auswertung.html, mit WELT und der leeren Excel-Datei als Vorlage).
Pflicht-Stufen: WELT.pflicht, sonst alle Stufen der Gegenden mit Endung -G, -FA, -FB.
WELT.wahlpflicht (freiwillig, Engine v2.10): aus jeder Gruppe [['AN-FA', 'AN-FB'], …] zählt genau ein Häkchen als Pflicht.

Blätter: Anleitung · Eingabe (je Doppelstunde eine Spalte, Zeilen „Nickname Code“ ungeordnet
hineinkopieren) · Auswertung (Klassenliste, Pflicht x/N je DS mit Farbskala, letzter Stand im
Detail, ⚠ bei falschem Code oder fehlender Zeile) · Rechnung (zerlegt jede Zeile, prüft den Code).
Nur Formeln, keine Makros. Die Prüfrechnung ist dieselbe wie in baustein_lernwelt.html (ab v1.3):
  s = Σ (2i+3)·Zeichencode(Nick[i]);  t = Σ 3^j·Ziffer_j (j von rechts, 3^j mod 529);
  p = (37·s + t + salz) mod 529;  YY = ALPH[p div 23] ALPH[p mod 23]
  (WELT.alterCode: true → wie bis v1.2 mit 11·Wert statt t)
Der Code wächst mit: 5 Zeichen bis 22 Stufen, danach n = kleinste Zahl mit 23^n ≥ 2^Stufen (höchstens 45);
kürzere Codes von früher gelten weiter. Keine MOD-Rechnung mit großen Zahlen (Excel-Grenze 2^27).
Wer neue Stufen an WELT.bits anhängt, lässt das Skript einfach neu laufen.
"""
import io, json, os, re, subprocess, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule
from openpyxl.utils import get_column_letter as CL
from openpyxl.worksheet.formula import ArrayFormula
from openpyxl.worksheet.datavalidation import DataValidation

if len(sys.argv) < 2:
    sys.exit(__doc__)
QUELLE = os.path.abspath(sys.argv[1])
w = io.open(QUELLE, encoding='utf-8').read()

def welt_block(text):
    """Schneidet {…} hinter `var WELT =` heraus (Klammern zählen, Strings und Kommentare überspringen)."""
    i = text.find('var WELT')
    if i < 0:
        sys.exit('Kein Datenblock "var WELT = {…}" in ' + QUELLE)
    i = text.index('{', i)
    tiefe, k, n = 0, i, len(text)
    while k < n:
        c = text[k]
        if c in '\'"`':
            k += 1
            while k < n and text[k] != c:
                k += 2 if text[k] == '\\' else 1
        elif text.startswith('//', k):
            k = text.find('\n', k)
            if k < 0:
                break
        elif text.startswith('/*', k):
            k = text.index('*/', k) + 1
        elif c == '{':
            tiefe += 1
        elif c == '}':
            tiefe -= 1
            if tiefe == 0:
                return text[i:k + 1]
        k += 1
    sys.exit('Datenblock WELT ist nicht geschlossen')

try:
    roh = subprocess.run(['node', '-e', 'process.stdout.write(JSON.stringify(' + welt_block(w) + '))'],
                         capture_output=True, text=True, check=True).stdout
except FileNotFoundError:
    sys.exit('node fehlt – wird zum Lesen von WELT gebraucht')
except subprocess.CalledProcessError as e:
    sys.exit('WELT ließ sich nicht lesen: ' + e.stderr.strip()[:300])
WELT = json.loads(roh)
KURZ = WELT['kurz']
SALZ = int(WELT['salz'])
BASIS = WELT['basislager']
BITS = list(WELT['bits'])
NAMEN = dict(WELT.get('namen', {}))
GEGENDEN = [(g['id'], g['name'], g.get('icon', ''), [b for b in g.get('stufen', []) if b in BITS])
            for g in WELT.get('gegenden', [])]
if WELT.get('pflicht'):
    PFLICHT = [b for b in WELT['pflicht'] if b in BITS]
else:
    PFLICHT = [b for (_, _, _, st) in GEGENDEN for b in st if re.search(r'-(G|FA|FB)$', b)]
WAHL = [g for g in ([b for b in gr if b in BITS] for gr in WELT.get('wahlpflicht') or []) if g]
FEST = [b for b in PFLICHT if not any(b in g for g in WAHL)]     # ohne Wahlpflicht: gleich PFLICHT
PFLICHT = FEST + [b for g in WAHL for b in g]
NP = len(FEST) + len(WAHL)
UEBRIG = [b for b in BITS if not any(b in st for (_, _, _, st) in GEGENDEN)]
ALTER = bool(WELT.get('alterCode'))
WELT_START, WELT_ENDE = '/* ===== WELT-START (von lernwelt_auswertung.py gesetzt) ===== */', '/* ===== WELT-ENDE ===== */'
_wm = re.search(r'var WELT\s*=\s*\{.*?\n\};', w, re.S)   # wortgleich wie im Basislager (pruefe.py vergleicht)
WELT_TEXT = _wm.group(0) if _wm else 'var WELT = ' + welt_block(w) + ';'
SEITE_NAME = BASIS.replace('_lw.html', '') + '_auswertung.html'
SEITE = os.path.join(os.path.dirname(QUELLE), SEITE_NAME)
NST = 5
while 23 ** NST < 2 ** len(BITS):
    NST += 1
if len(BITS) > 45:
    sys.exit('Höchstens 45 Stufen in WELT.bits')
AUS = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(QUELLE),
                                                         'auswertung_%s.xlsx' % BASIS.replace('_lw.html', ''))

DS = 10         # Doppelstunden
ZEILEN = 60     # Abgabezeilen je Doppelstunde
KLASSE = 36     # Plätze in der Klassenliste
ALPH = 'ABCDEFGHJKMNPQRSTUVWXYZ'
ERLAUBT = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'

F = 'Arial'
fett = Font(name=F, bold=True)
norm = Font(name=F)
klein = Font(name=F, size=9, color='666666')
weiss = Font(name=F, bold=True, color='FFFFFF')
blau = Font(name=F, color='0000FF')
KOPF = PatternFill('solid', fgColor='C2410C')       # Orange wie die Lernwelt-Kopfzeile
HELL = PatternFill('solid', fgColor='FFF7ED')
GELB = PatternFill('solid', fgColor='FFFF00')
GRAU = PatternFill('solid', fgColor='F3F4F6')
duenn = Side(style='thin', color='D1D5DB')
RAHMEN = Border(left=duenn, right=duenn, top=duenn, bottom=duenn)
MITTE = Alignment(horizontal='center', vertical='center')
UMBR = Alignment(wrap_text=True, vertical='top')

wb = Workbook()

# ---------------- Anleitung ----------------
an = wb.active
an.title = 'Anleitung'
an.column_dimensions['A'].width = 100
zeilen = [
    ('Auswertung der Lernwelt – Fortschritts-Codes (Kürzel %s)' % KURZ, Font(name=F, bold=True, size=14)),
    ('', norm),
    ('So geht es', fett),
    ('1. Blatt „Auswertung“: Nicknames der Klasse einmal in die gelben Zellen von Spalte A schreiben (wie die Kinder sie eingeben; Groß-/Kleinschreibung, Leerzeichen und Umlaute egal).', norm),
    ('2. Am Ende jeder Doppelstunde schicken die Kinder ihre Abgabezeile „Nickname Code“ aus dem Basislager.', norm),
    ('3. Blatt „Eingabe“: in Zeile 3 das Datum, darunter alle Zeilen dieser Doppelstunde ungeordnet in die Spalte der Doppelstunde kopieren (eine Zeile je Zelle, Spalte „DS 1“ … „DS %d“, je bis zu %d Zeilen).' % (DS, ZEILEN), norm),
    ('Bequemer: die Auswertungsseite %s im Browser öffnen, diese Datei dort laden, Zeilen einfügen und die Datei wieder herunterladen. Sie zeigt die Klasse auch als Übersicht und Verlauf.' % SEITE_NAME, norm),
    ('4. Blatt „Auswertung“ zeigt je Doppelstunde den Pflicht-Fortschritt (x/%d) mit Farbskala und rechts den letzten Stand im Detail.' % NP, norm),
    ('', norm),
    ('Beispiel für eine Abgabezeile:   Mia7 %s-AAAAB-…   (Nickname, Leerzeichen, Code)' % KURZ, blau),
    ('', norm),
    ('Zeichen in der Auswertung', fett),
    ('Zahl (0–%d): erledigte Pflicht-Stufen%s' % (NP, '. Wahlpflicht: Aus jeder dieser Gruppen zählt eine Stufe: %s.' % ' · '.join(
        ' oder '.join(NAMEN.get(b, b).replace(' · ', ' ') for b in g) for g in WAHL) if WAHL
        else ' = Grundlage + beide Fortgeschritten-Zweige in jeder Gegend.'), norm),
    ('⚠ Code: Es gibt eine Zeile mit diesem Nickname, aber der Code passt nicht (vertippt oder fremder Code).', norm),
    ('⚠ fehlt: In dieser Doppelstunde wurden Zeilen eingetragen, aber keine für dieses Kind.', norm),
    ('leer: Für diese Doppelstunde ist noch nichts eingetragen.', norm),
    ('✓ rechts: Stufe laut letztem gültigem Code geschafft. Schickt ein Kind mehrere Zeilen, zählt der größte gültige Stand.', norm),
    ('Blatt „Rechnung“ zeigt jede Zeile zerlegt – dort stehen auch Zeilen, deren Nickname nicht in der Klassenliste steht („nicht in Liste“).', norm),
    ('', norm),
    ('Hinweise', fett),
    ('Nur Formeln, keine Makros. Benötigt Excel 2019 oder Microsoft 365 (Funktionen TEXTVERKETTEN und MAXWENNS).', norm),
    ('Die Prüfrechnung ist dieselbe wie auf den Seiten der Lernwelt (Salz %d, Alphabet %s). Ein Code gehört immer zu genau einem Nickname.' % (SALZ, ALPH), norm),
    ('Erzeugt mit lernwelt_auswertung.py aus dem Datenblock WELT – nicht von Hand umbauen; bei neuen Stufen das Skript neu laufen lassen.', klein),
]
for i, (t, f) in enumerate(zeilen, 1):
    c = an.cell(row=i, column=1, value=t)
    c.font = f
    c.alignment = Alignment(wrap_text=True, vertical='top')

# ---------------- Eingabe ----------------
ei = wb.create_sheet('Eingabe')
ei['A1'] = 'Zeile 3: Datum der Doppelstunde. Darunter die Abgabezeilen „Nickname Code“ ungeordnet hineinkopieren (eine Zeile je Zelle).'
ei['A1'].font = fett
for d in range(DS):
    c = ei.cell(row=2, column=d + 1, value='DS %d' % (d + 1))
    c.font, c.fill, c.alignment = weiss, KOPF, MITTE
    ei.column_dimensions[CL(d + 1)].width = 26
    z = ei.cell(row=3, column=d + 1)               # Datum der Doppelstunde
    z.fill, z.font, z.border, z.number_format, z.alignment = GELB, Font(name=F, bold=True, color='0000FF'), RAHMEN, 'DD.MM.YYYY', MITTE
    for r in range(4, 4 + ZEILEN):
        z = ei.cell(row=r, column=d + 1)
        z.fill, z.font, z.border = GELB, blau, RAHMEN
ei.freeze_panes = 'A4'

# ---------------- Rechnung ----------------
re_ = wb.create_sheet('Rechnung')
re_['A1'] = 'Einstellungen (aus WELT)'
re_['A1'].font = fett
for i, (k, v) in enumerate([('Kürzel', KURZ), ('Salz', SALZ), ('Alphabet', ALPH), ('Stufen', len(BITS))], 2):
    re_.cell(row=i, column=1, value=k).font = norm
    c = re_.cell(row=i, column=2, value=v)
    c.font = blau
K, S, A, N = 'Rechnung!$B$2', 'Rechnung!$B$3', 'Rechnung!$B$4', 'Rechnung!$B$5'
START = 8      # erste Datenzeile der Rechnung
SP = 6         # Spalten je Doppelstunde: Text, Nick, Zeichen, Wert, Prüf, Status
re_.cell(row=START - 2, column=1, value='Jede Zeile der Eingabe zerlegt und geprüft – nichts eintragen.').font = klein

def nickformel(x):
    """Nickname wie normNick(): groß, Umlaute ausgeschrieben, nur A–Z/0–9, höchstens 12 Zeichen."""
    u = 'SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(UPPER(%s),"Ä","AE"),"Ö","OE"),"Ü","UE"),"ß","SS"),"ẞ","SS")' % x
    return ('LEFT(_xlfn.TEXTJOIN("",TRUE,IF(ISNUMBER(FIND(MID(%s,ROW(INDIRECT("1:40")),1),"%s")),'
            'MID(%s,ROW(INDIRECT("1:40")),1),"")),12)' % (u, ERLAUBT, u))

for d in range(DS):
    c0 = 1 + d * SP
    re_.merge_cells(start_row=START - 1, start_column=c0, end_row=START - 1, end_column=c0 + SP - 1)
    h = re_.cell(row=START - 1, column=c0, value='DS %d' % (d + 1))
    h.font, h.fill, h.alignment = weiss, KOPF, MITTE
    for j, t in enumerate(['Zeile', 'Nickname', 'Code-Zeichen', 'Wert', 'Prüf', 'Status']):
        c = re_.cell(row=START, column=c0 + j, value=t)
        c.font, c.fill = fett, HELL
    for j, b in enumerate([10, 12, 12, 9, 6, 15]):
        re_.column_dimensions[CL(c0 + j)].width = b
    for r in range(ZEILEN):
        er = 4 + r                     # Zeile im Blatt Eingabe (Zeile 3 = Datum)
        rr = START + 1 + r             # Zeile in der Rechnung
        T, Nk, Z, W, P, St = [CL(c0 + j) + str(rr) for j in range(SP)]
        quelle = 'Eingabe!%s%d' % (CL(d + 1), er)
        re_[T] = '=TRIM(SUBSTITUTE(%s,CHAR(9)," "))' % quelle
        # Nickname = alles vor dem letzten Leerzeichen
        letzt = 'FIND("§",SUBSTITUTE(%s," ","§",LEN(%s)-LEN(SUBSTITUTE(%s," ",""))))' % (T, T, T)
        re_[Nk] = ArrayFormula(Nk, '=IFERROR(%s,"")' % nickformel('LEFT(%s,%s-1)' % (T, letzt)))
        re_[Z] = ArrayFormula(Z, '=IFERROR(_xlfn.TEXTJOIN("",TRUE,IF(ISNUMBER(FIND(MID(UPPER(MID(%s,%s+1,99)),ROW(INDIRECT("1:40")),1),"%s")),'
                                 'MID(UPPER(MID(%s,%s+1,99)),ROW(INDIRECT("1:40")),1),"")),"")' % (T, letzt, ERLAUBT, T, letzt))
        # Wert: 5 bis NST Zeichen nach dem Kürzel zur Basis 23; Ziffer j von rechts (vor den 2 Prüfzeichen)
        m = '(LEN(%s)-LEN(%s)-2)' % (Z, K)
        def ziffer(j):
            return '(FIND(MID(%s,LEN(%s)-2-%d,1),%s)-1)' % (Z, Z, j, A)
        def summe(gew):
            return '+'.join(('%s*%d' % (ziffer(j), gew(j))) if j < 5 else
                            'IF(%s>%d,%s*%d,0)' % (m, j, ziffer(j), gew(j)) for j in range(NST))
        re_[W] = ('=IF(AND(LEFT(%s,LEN(%s))=%s,%s>=5,%s<=%d),IFERROR(%s,""),"")'
                  % (Z, K, K, m, m, NST, summe(lambda j: 23 ** j)))
        # Prüfzeichen: s = Σ (2i+3)·Code(Nick[i]) (Leerzeichen zählen 0)
        s = ('SUMPRODUCT((2*(ROW(INDIRECT("1:12"))-1)+3)*(ROW(INDIRECT("1:12"))<=LEN(%s))'
             '*CODE(MID(%s&REPT(" ",12),ROW(INDIRECT("1:12")),1)))' % (Nk, Nk))
        x = ('(37*%s+11*%s+%s)' % (s, W, S)) if ALTER else ('(37*%s+%s+%s)' % (s, summe(lambda j: pow(3, j, 529)), S))
        p = '(%s-529*INT(%s/529))' % (x, x)          # statt MOD: Excel-Grenze bei großen Zahlen
        re_[P] = '=IF(%s="","",MID(%s,INT(%s/23)+1,1)&MID(%s,MOD(%s,23)+1,1))' % (W, A, p, A, p)
        re_[St] = ('=IF(%s="","",IF(%s="","Format?",IF(%s="","Code falsch",'
                   'IF(OR(%s>=2^%s,RIGHT(%s,2)<>%s),"Code falsch",'
                   'IF(COUNTIF(Auswertung!$B$%d:$B$%d,%s)=0,"nicht in Liste","OK")))))'
                   % (T, Nk, W, W, N, Z, P, 6, 5 + KLASSE, Nk))
        for j in range(SP):
            re_.cell(row=rr, column=c0 + j).font = norm
re_.freeze_panes = re_.cell(row=START + 1, column=1)
ende = START + ZEILEN
for d in range(DS):
    st = '%s%d:%s%d' % (CL(1 + d * SP + 5), START + 1, CL(1 + d * SP + 5), ende)
    re_.conditional_formatting.add(st, FormulaRule(formula=['%s%d="OK"' % (CL(1 + d * SP + 5), START + 1)],
                                                   fill=PatternFill('solid', fgColor='DCFCE7')))
    re_.conditional_formatting.add(st, FormulaRule(formula=['AND(%s%d<>"",%s%d<>"OK")' % (CL(1 + d * SP + 5), START + 1, CL(1 + d * SP + 5), START + 1)],
                                                   fill=PatternFill('solid', fgColor='FED7AA')))

# ---------------- Auswertung ----------------
au = wb.create_sheet('Auswertung', 1)
au['A1'] = 'Auswertung Lernwelt (%s) – Pflicht = %d Stufen' % (KURZ, NP)
au['A1'].font = Font(name=F, bold=True, size=14)
au['A2'] = 'Gelb: Nicknames der Klasse eintragen. Alles andere rechnet von selbst.'
au['A2'].font = klein
ER = 6                         # erste Kind-Zeile
LZ = ER + KLASSE - 1           # letzte
# Spalten: A Nickname, B normiert (grau), C..I DS (Pflicht), J leer, K letzter Wert (grau), L Pflicht, M Stufen, dann Bits
cDS = 3
cLW = cDS + DS + 1
cPf, cSt, cB0 = cLW + 1, cLW + 2, cLW + 3
ORTE = dict((m.group(1), m.group(2)) for m in re.finditer(r"name:'([^']+)',\s*icon:'([^']*)'", w))
gruppen = [(g[1], g[2], g[3]) for g in GEGENDEN]
for b in UEBRIG:                      # übrige Stufen nach ihrem Ort gruppieren (Name vor „ · “)
    ort = NAMEN.get(b, b).split(' · ')[0]
    if gruppen[-1][0] == ort:
        gruppen[-1][2].append(b)
    else:
        gruppen.append((ort, ORTE.get(ort, '⭐'), [b]))
reihenfolge = [b for (_, _, st) in gruppen for b in st]
for (t, c) in [('Nickname', 1), ('normiert', 2), ('letzter Wert', cLW), ('Pflicht', cPf), ('alle Stufen', cSt)]:
    z = au.cell(row=5, column=c, value=t)
    z.font, z.fill, z.alignment = weiss, KOPF, MITTE
au.merge_cells(start_row=4, start_column=cDS, end_row=4, end_column=cDS + DS - 1)
z = au.cell(row=4, column=cDS, value='Pflicht-Fortschritt je Doppelstunde (x/%d)' % NP)
z.font, z.fill, z.alignment = weiss, KOPF, MITTE
au.merge_cells(start_row=4, start_column=cLW, end_row=4, end_column=cSt)
z = au.cell(row=4, column=cLW, value='Letzter Stand')
z.font, z.fill, z.alignment = weiss, KOPF, MITTE
for d in range(DS):
    dz = 'Eingabe!$%s$3' % CL(d + 1)     # Datum ohne TEXT() – dessen Formatcodes hängen von der Sprache ab
    z = au.cell(row=5, column=cDS + d, value='="DS %d"&IF(ISNUMBER(%s),CHAR(10)&DAY(%s)&"."&MONTH(%s)&".","")' % (d + 1, dz, dz, dz))
    z.font, z.fill = weiss, KOPF
    z.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    au.column_dimensions[CL(cDS + d)].width = 8
col = cB0
for (name, icon, st) in gruppen:
    au.merge_cells(start_row=4, start_column=col, end_row=4, end_column=col + len(st) - 1)
    z = au.cell(row=4, column=col, value='%s %s' % (icon, name))
    z.font, z.fill, z.alignment = fett, HELL, MITTE
    for b in st:
        kurz = b.split('-', 1)[-1]
        z = au.cell(row=5, column=col, value=NAMEN.get(b, b).split(' · ')[-1] if b in UEBRIG else kurz)
        z.font, z.fill, z.alignment = fett, (HELL if b not in PFLICHT else PatternFill('solid', fgColor='FED7AA')), MITTE
        au.column_dimensions[CL(col)].width = 11 if b in UEBRIG else 5
        col += 1
cEnde = col - 1
au.column_dimensions['A'].width = 18
au.column_dimensions['B'].width = 12
au.column_dimensions[CL(cLW)].width = 9
au.column_dimensions[CL(cPf)].width = 9
au.column_dimensions[CL(cSt)].width = 10
au.row_dimensions[4].height = 30
au.row_dimensions[5].height = 30
for c in range(1, cEnde + 1):
    au.cell(row=4, column=c).alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)

def bitsumme(wert, idx):
    return 'SUMPRODUCT(INT(%s/2^{%s})-2*INT(%s/2^{%s}))' % (wert, ','.join(str(i) for i in idx), wert, ','.join(str(i + 1) for i in idx))

def pflichtsumme(wert):
    """Zahl der Pflicht-Häkchen: feste Stufen, dazu je Wahlpflicht-Gruppe höchstens eins."""
    teile = [bitsumme(wert, [BITS.index(b) for b in FEST])] if FEST else []
    teile += ['MIN(1,%s)' % bitsumme(wert, [BITS.index(b) for b in g]) for g in WAHL]
    return '+'.join(teile)

for k in range(KLASSE):
    r = ER + k
    a = au.cell(row=r, column=1)
    a.fill, a.font, a.border = GELB, blau, RAHMEN
    au.cell(row=r, column=2, value=ArrayFormula('B%d' % r, '=IF(A%d="","",%s)' % (r, nickformel('A%d' % r)))).font = klein
    for d in range(DS):
        c0 = 1 + d * SP
        Nr = 'Rechnung!$%s$%d:$%s$%d' % (CL(c0 + 1), START + 1, CL(c0 + 1), ende)
        Wr = 'Rechnung!$%s$%d:$%s$%d' % (CL(c0 + 3), START + 1, CL(c0 + 3), ende)
        Sr = 'Rechnung!$%s$%d:$%s$%d' % (CL(c0 + 5), START + 1, CL(c0 + 5), ende)
        Er = 'Eingabe!$%s$4:$%s$%d' % (CL(d + 1), CL(d + 1), 3 + ZEILEN)
        # Wert dieses Kindes in dieser DS (größter gültiger) → Pflichtzahl; sonst ⚠
        wert = '_xlfn.MAXIFS(%s,%s,$B%d,%s,"OK")' % (Wr, Nr, r, Sr)
        z = au.cell(row=r, column=cDS + d,
                    value='=IF(OR($B%d="",COUNTA(%s)=0),"",IF(COUNTIFS(%s,$B%d,%s,"OK")>0,%s,IF(COUNTIF(%s,$B%d)>0,"⚠ Code","⚠ fehlt")))'
                          % (r, Er, Nr, r, Sr, pflichtsumme(wert), Nr, r))
        z.font, z.alignment, z.border = norm, MITTE, RAHMEN
    # letzter gültiger Wert: aus der rechtesten DS mit gültigem Code
    teile = []
    for d in reversed(range(DS)):
        c0 = 1 + d * SP
        Nr = 'Rechnung!$%s$%d:$%s$%d' % (CL(c0 + 1), START + 1, CL(c0 + 1), ende)
        Wr = 'Rechnung!$%s$%d:$%s$%d' % (CL(c0 + 3), START + 1, CL(c0 + 3), ende)
        Sr = 'Rechnung!$%s$%d:$%s$%d' % (CL(c0 + 5), START + 1, CL(c0 + 5), ende)
        teile.append(('COUNTIFS(%s,$B%d,%s,"OK")>0' % (Nr, r, Sr), '_xlfn.MAXIFS(%s,%s,$B%d,%s,"OK")' % (Wr, Nr, r, Sr)))
    f = '""'
    for bed, wert in reversed(teile):
        f = 'IF(%s,%s,%s)' % (bed, wert, f)
    z = au.cell(row=r, column=cLW, value='=IF($B%d="","",%s)' % (r, f))
    z.font, z.alignment = klein, MITTE
    L = '$%s%d' % (CL(cLW), r)
    z = au.cell(row=r, column=cPf, value='=IF(%s="","",%s)' % (L, pflichtsumme(L)))
    z.font, z.alignment, z.border = fett, MITTE, RAHMEN
    z = au.cell(row=r, column=cSt, value='=IF(%s="","",%s&"/%d")' % (L, bitsumme(L, range(len(BITS))), len(BITS)))
    z.font, z.alignment, z.border = norm, MITTE, RAHMEN
    for j, b in enumerate(reihenfolge):
        z = au.cell(row=r, column=cB0 + j, value='=IF(%s="","",IF(INT(%s/2^%d)-2*INT(%s/2^%d)=1,"✓",""))' % (L, L, BITS.index(b), L, BITS.index(b) + 1))
        z.font, z.alignment, z.border = Font(name=F, bold=True, color='15803D'), MITTE, RAHMEN

# Farbskala Pflicht (0 rot → Hälfte gelb → alles grün) und ⚠ orange
for rng in ['%s%d:%s%d' % (CL(cDS), ER, CL(cDS + DS - 1), LZ), '%s%d:%s%d' % (CL(cPf), ER, CL(cPf), LZ)]:
    au.conditional_formatting.add(rng, FormulaRule(formula=['LEFT(%s,1)="⚠"' % rng.split(':')[0]],
                                                   fill=PatternFill('solid', fgColor='FDBA74'), font=Font(name=F, bold=True, color='9A3412')))
    au.conditional_formatting.add(rng, ColorScaleRule(start_type='num', start_value=0, start_color='FCA5A5',
                                                      mid_type='num', mid_value=NP / 2, mid_color='FDE68A',
                                                      end_type='num', end_value=NP, end_color='86EFAC'))
# Pflicht-Spalten in der Detailansicht leicht hinterlegt
for j, b in enumerate(reihenfolge):
    if b in PFLICHT:
        for r in range(ER, LZ + 1):
            au.cell(row=r, column=cB0 + j).fill = HELL
# Zeilen mit Code, aber nicht in Liste
au.cell(row=ER + KLASSE + 1, column=1, value='Zeilen mit gültigem Code, deren Nickname nicht in der Liste steht:').font = klein
au.cell(row=ER + KLASSE + 1, column=cDS,
        value='=COUNTIF(Rechnung!$A$%d:$%s$%d,"nicht in Liste")' % (START + 1, CL(DS * SP), ende)).font = fett
au.cell(row=ER + KLASSE + 2, column=1, value='Legende: Zahl = erledigte Pflicht-Stufen · ⚠ Code = Code passt nicht zum Nickname · ⚠ fehlt = keine Zeile · orange Spalten rechts = Pflicht%s' % (' (Wahlpflicht: aus jeder Gruppe zählt eine)' if WAHL else '')).font = klein
au.freeze_panes = au.cell(row=ER, column=3)
au.column_dimensions['B'].hidden = True
au.column_dimensions[CL(cLW)].hidden = True
for ws in wb.worksheets:
    ws.sheet_view.showGridLines = ws.title != 'Anleitung'

wb.save(AUS)
print('ok', AUS, '| Stufen', len(BITS), '| Pflicht', NP, FEST + [' oder '.join(g) for g in WAHL])

# ---------------- Auswertungsseite (nur wenn die Eingabe ein Basislager ist) ----------------
if QUELLE.endswith('.html'):
    import base64
    bs = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baustein_lernwelt_auswertung.html'),
                 encoding='utf-8').read()
    a, e = bs.index(WELT_START), bs.index(WELT_ENDE) + len(WELT_ENDE)
    titel = re.search(r'<title>(.*?)</title>', w, re.S)
    titel = re.sub(r'\s+', ' ', titel.group(1)).strip() if titel else KURZ
    titel = re.sub(r'\s*[–-]\s*Basislager\s*$', '', titel)
    vorlage = base64.b64encode(open(AUS, 'rb').read()).decode('ascii')
    xl = 'var XL = { ds:%d, zeilen:%d, klasseAb:%d, klasse:%d, datei:%s, seite:%s };' % (
        DS, ZEILEN, ER, KLASSE, json.dumps(os.path.basename(AUS)), json.dumps(SEITE_NAME))
    neu = (bs[:a] + WELT_START + '\n' + WELT_TEXT + '\n' + xl + '\n' + WELT_ENDE + bs[e:])
    neu = neu.replace('<title>Baustein: Lernwelt-Auswertung</title>', '<title>Auswertung · %s</title>' % titel)
    neu = neu.replace('var VORLAGE = \'\';', 'var VORLAGE = \'%s\';' % vorlage)
    neu = neu.replace('<!--WERKZEUG-META-->', '<meta name="hubignore" content="ja">\n'
                      '<meta name="werkzeug" content="lernwelt-auswertung">')
    neu = neu.replace('Baustein: Lernwelt-Auswertung</h1>', 'Auswertung · ' + titel + '</h1>')
    io.open(SEITE, 'w', encoding='utf-8').write(neu)
    print('ok', SEITE)
