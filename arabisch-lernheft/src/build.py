# -*- coding: utf-8 -*-
"""Erzeugt build/schueler.html und build/lehrer.html (Seiten werden danach per Playwright zu PDF)."""
import sys, os
from data import *

OUT = os.path.join(BASE, '..', 'build')
NU = len(UNITS)
SIGLEN = {1: 'leicht', 2: 'mittel', 3: 'anspruchsvoll', 'W': 'Wörter'}

# ------------------------------------------------------------------ Bausteine
TOC = []   # (mode, level, title, id)

class Doc:
    def __init__(self, mode):
        self.mode = mode
        self.h = []
        self.toc = []
    def add(self, s): self.h.append(s)
    def mk(self, id, title, lvl):
        self.toc.append((lvl, title, id))
        return '<span class="mk">@@TOC:%s@@</span>' % id

def wl(n=1, cls=''):
    return ''.join('<div class="wl %s"></div>' % cls for _ in range(n))

def blank(w=26):
    return '<span class="blank" style="min-width:%dmm"></span>' % w

def band(title, sub, letter='', arab=''):
    return ('<div class="band"><div style="display:flex;align-items:center">%s<div><h1>%s</h1><div class="sub">%s</div></div></div>%s</div>'
            % ('<div class="letter">%s</div>' % letter if letter else '', title, sub,
               '<div class="barab">%s</div>' % arab if arab else ''))

def sechead(n, title, arab=''):
    return '<div class="sechead"><span class="n">%s</span><h2>%s</h2>%s</div>' % (n, title, '<span class="arh">%s</span>' % arab if arab else '')

def part_open(cls, extra=''):
    return '<div class="%s brk">' % cls

def namebox():
    return '<div class="nm"><span>Name:</span><span>Klasse / Datum:</span><span>Punkte:</span></div>'

def num_chip(n):
    return '<span class="no">%s</span>' % n

def ar_s(t, cls='ar-m'):
    return '<span class="ar %s">%s</span>' % (cls, t)

def cover(mode):
    teacher = mode == 'T'
    nW, nS = len(WORDS), sum(len(c['rows']) for c in CH)
    facts = [(nW, 'Qurʾān-Wörter mit Beleg'), (nS, 'Lernsätze (Fuṣḥā)'), (len(DICT), 'Diktate in 3 Stufen'), (len(LIST), 'Hörverständnis-Aufgaben')]
    svg = ('<svg class="pat" viewBox="0 0 210 297" preserveAspectRatio="xMidYMid slice"><defs><pattern id="p" width="30" height="30" patternUnits="userSpaceOnUse">'
           '<g fill="none" stroke="#f4e3b5" stroke-opacity=".28" stroke-width=".35"><rect x="6" y="6" width="18" height="18"/>'
           '<rect x="6" y="6" width="18" height="18" transform="rotate(45 15 15)"/><circle cx="15" cy="15" r="3.2"/></g></pattern></defs>'
           '<rect width="210" height="297" fill="url(#p)"/></svg>')
    return ('<div class="cover pgcover">%s<div class="inner"><div class="kicker">Arabisch lernen · Mittelstufe bis Oberstufe</div>'
            '<h1>Arabisch mit dem Wortschatz des Qurʾān</h1>'
            '<div class="arab">اللُّغَةُ الْعَرَبِيَّةُ وَمُفْرَدَاتُ الْقُرْآنِ</div>'
            '<div class="sub">Wortschatz, Lernsätze, Diktate, Hörverständnis, Schreib- und Rechtschreibübungen mit vollständigem Tashkīl – '
            'vom Einfachen zum Anspruchsvollen in 12 Einheiten.</div></div>'
            '<div class="badge">%s</div>'
            '<div class="facts">%s</div></div>'
            % (svg, 'Lehrerheft · Lösungen und Didaktik' if teacher else 'Schülerheft',
               ''.join('<div><b>%s</b><span>%s</span></div>' % f for f in facts)))

def toc_page(doc, title='Inhaltsverzeichnis'):
    return '<div class="pgI brk"><h2>%s</h2><div class="toc">@@TOCLIST@@</div></div>' % title

def render_toc(doc):
    rows = []
    for lvl, t, id in doc.toc:
        if lvl == 0:
            continue
        cls = 't1' if lvl == 1 else 'row l2'
        if lvl == 1:
            rows.append('<div class="t1"><div class="row"><span>%s</span><span class="dots"></span><span class="pg">@@PG:%s@@</span></div></div>' % (t, id))
        else:
            rows.append('<div class="row l2"><span>%s</span><span class="dots"></span><span class="pg">@@PG:%s@@</span></div>' % (t, id))
    return ''.join(rows)

def page_html(body):
    return ('<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Arabisch mit dem Wortschatz des Qurʾān</title>'
            '<link rel="stylesheet" href="style.css"></head><body>%s</body></html>' % body)

def uname(u): return 'Einheit %d · %s' % (u['n'], u['title'])

# ------------------------------------------------------------------ Teil A: Wortschatz
def quran_box(w):
    if not w['qk']:
        return '<div class="quran" style="border-right-color:#c9d5d1;background:#f5f6f5"><div class="qref">Kein Qurʾān-Beleg zu diesem Wort angegeben.</div></div>'
    s, v = w['qk'].split(':')
    v_ = quran_verse(w['qk'])
    txt = v_['uthmani']
    ref = 'Qurʾān · Sure %s (%s), Vers %s' % (sura_name(s), s, v)
    if w['qm']:
        ref += ' · Wort im Vers: <span class="ar">%s</span>' % w['qm']
    if len(txt) > QMAX:
        return '<div class="quran"><div class="qref">%s<br><i>Der Vers ist lang – im Muṣḥaf nachschlagen.</i></div></div>' % ref
    return '<div class="quran"><div class="qar">%s</div><div class="qref">%s</div></div>' % (txt, ref)

def card(w, teacher=False):
    uw = [w]
    root = '' if w['root'] in ('-', '') else 'Wurzel <span class="ar">%s</span>' % esc(w['root'])
    ex = ''.join('<div class="ex"><div class="t">%s</div><div class="a">%s</div></div>' % (esc(de), hl_tokens(a, uw).replace('<mark class="vw">', '<mark class="vw">'))
                 for a, de in w['s'])
    return ('<div class="card"><div class="c-head"><div class="num">%d</div><div class="d">%s</div><div class="r">%s</div><div class="w">%s</div></div>'
            '<div class="expl">%s</div>%s%s</div>'
            % (w['id'], esc(w['de']), root, w['ar'], esc(w['expl']), ex, quran_box(w)))

def unit_list(u):
    return '<div class="unitlist">%s</div>' % ''.join(
        '<div><span class="dd">%d · %s</span><span class="ar">%s</span></div>' % (w['id'], esc(w['de'].split(',')[0]), w['ar'].split(' – ')[0]) for w in u['words'])

def part_A(doc):
    doc.add('<div class="pgA brk">' + doc.mk('A', 'Teil A · Wortschatz (%d Qurʾān-Wörter)' % len(WORDS), 1))
    doc.add('<h2>Teil A · Wortschatz</h2>')
    doc.add('<p>Jede Einheit enthält 11–13 Wörter. Jedes Wort steht auf einer Karte mit <b>Übersetzung</b>, <b>Wurzel</b>, <b>Erklärung</b>, '
            '<b>zwei Beispielsätzen</b> samt Übersetzung und einem <b>Qurʾān-Beleg</b> mit Sure und Vers. Die Beispielsätze sind <b>eigene Übungssätze</b> – '
            'sie sind kein Qurʾān- und kein Hadith-Text. Nur die goldenen Kästen enthalten Qurʾān-Text.</p>')
    first = True
    for u in UNITS:
        doc.add(('<div>' if first else '</div><div class="pgA brk">') + doc.mk('A%d' % u['n'], uname(u), 2))
        first = False
        doc.add(band(esc(u['title']), 'Einheit %d von %d · %d Wörter · Woche %d' % (u['n'], NU, len(u['words']), u['n']), '%02d' % u['n']))
        doc.add('<h4>Die Wörter dieser Einheit auf einen Blick</h4>')
        doc.add(unit_list(u))
        doc.add('<p class="sm mut">Lies zuerst alle Wörter laut. Danach arbeitest du Karte für Karte; unterstrichene Wörter in den Beispielsätzen sind das Lernwort.</p>')
        for w in u['words']:
            doc.add(card(w))
    doc.add('</div></div>')

# ------------------------------------------------------------------ Teil B: Lernsätze
def part_B(doc):
    doc.add('<div class="pgB brk">' + doc.mk('B', 'Teil B · Lernsätze (%d Sätze in 12 Kapiteln)' % sum(len(c['rows']) for c in CH), 1))
    doc.add('<h2>Teil B · Lernsätze</h2>')
    doc.add('<p>%d kurze Sätze (3–10 Wörter) mit vollständigem Tashkīl in Fuṣḥā. Sie sind nach 12 Themen geordnet und innerhalb jedes Kapitels '
            'von <b>leicht</b> (★) über <b>mittel</b> (★★) zu <b>anspruchsvoll</b> (★★★) sortiert. Wörter der passenden Wortschatz-Einheit sind '
            '<mark class="vw">hervorgehoben</mark>; sie kehren in mehreren Sätzen wieder.</p>' % sum(len(c['rows']) for c in CH))
    doc.add('<div class="tip"><b class="t">So übst du:</b> 1) Satz laut lesen. 2) Arabische Zeile abdecken und aus dem Deutschen übersetzen. '
            '3) Haken setzen, wenn du den Satz sicher kannst.<br><b class="t">Wichtig:</b> Alle Sätze sind <b>eigene Übungssätze</b> und '
            'keine Zitate aus Qurʾān oder Hadith.</div>')
    doc.add('</div>')
    for c in CH:
        uw = UNITS[c['n'] - 1]['words']
        doc.add('<div class="pgB brk">' + doc.mk('B%d' % c['n'], 'Kapitel %d · %s' % (c['n'], c['title']), 2))
        doc.add(sechead('%d' % c['n'], esc(c['title'])))
        rows = []
        for i, r in enumerate(c['rows'], 1):
            lv = '' if False else '<div class="lvl">%s</div>' % STARS[level_of(i, len(c['rows']))]
            rows.append('<div class="srow"><div class="n">%d%s</div><div class="t">%s</div><div class="a">%s</div><div class="chk"></div></div>'
                        % (i, lv, esc(r[1]), hl_tokens(r[0], uw)))
        doc.add(''.join(rows))
        doc.add('</div>')

# ------------------------------------------------------------------ Teil C: Diktate
STUFE_INFO = {
    'W': ('Stufe 1a · Wörter', 'Schadda, Sukūn, Tāʾ marbūṭa und lange Vokale in einzelnen Wörtern.'),
    1: ('Stufe 1b · einfache Sätze', 'Kurze Sätze (3–5 Wörter): Dehnungsbuchstaben, Schadda, Tanwīn.'),
    2: ('Stufe 2 · mittlere Sätze', 'Hamza, Alif maqṣūra, Tāʾ marbūṭa, Lām-Assimilation und Wortverbindungen.'),
    3: ('Stufe 3 · anspruchsvolle Sätze', 'Hamza in allen Positionen, ähnlich aussehende Wörter, Schadda und Sukūn im ganzen Satz.'),
}

def dictation_student(doc):
    doc.add('<div class="pgC brk">' + doc.mk('C', 'Teil C · Diktate (%d Aufgaben)' % len(DICT), 1))
    doc.add('<h2>Teil C · Diktate</h2>')
    doc.add('<p>Die Lehrkraft liest vor, du schreibst. <b>Schreibe immer mit vollständigem Tashkīl</b> (Kurzvokale, Schadda, Sukūn, Tanwīn). '
            'Es gibt Wortschatzdiktate pro Einheit (13 Wörter) und Satzdiktate in drei Stufen.</p>')
    doc.add('<div class="flowline"><div><b>1 · Hören</b>Die Lehrkraft liest den Satz einmal ganz vor.</div>'
            '<div><b>2 · Schreiben</b>Zweite Lesung in Sinnabschnitten – schreibe mit.</div>'
            '<div><b>3 · Prüfen</b>Dritte Lesung: kontrolliere Hamza, Schadda, Sukūn, Tāʾ marbūṭa.</div>'
            '<div><b>4 · Vergleichen</b>Mit der Vorlage vergleichen, Fehler zählen und notieren.</div></div>')
    doc.add('<div class="tip"><b class="t">Fehlerzähler:</b> Trage unter jedem Satz ein, wie viele Fehler du hattest. Schreibe falsche Wörter danach dreimal richtig ab.</div>')
    doc.add('</div>')
    # Wortschatzdiktat: je 4 Einheiten pro Seite
    for g in range(0, NU, 4):
        grp = UNITS[g:g + 4]
        doc.add('<div class="pgC brk">' + doc.mk('C1_%d' % (g // 4 + 1), 'Wortschatzdiktate Einheit %d–%d' % (grp[0]['n'], grp[-1]['n']), 2))
        doc.add(sechead('C1', 'Wortschatzdiktat · Einheit %d–%d' % (grp[0]['n'], grp[-1]['n'])))
        doc.add('<p class="sm mut">Die Lehrkraft sagt die Wörter der Einheit, du schreibst sie mit vollständigem Tashkīl (bei Verben: Perfekt – Imperfekt).</p>')
        doc.add('<div class="cols2">')
        for u in grp:
            doc.add('<div class="box" style="padding:1.6mm 2.4mm"><div style="font-weight:700;color:var(--g);font-size:8.5pt">Einheit %d · %s <span class="pts">__ / %d</span></div>%s</div>'
                    % (u['n'], esc(u['title']), len(u['words']),
                       ''.join('<div style="display:flex;gap:2mm;align-items:flex-end"><span class="hint" style="width:5mm">%d</span><div class="wl" style="flex:1;height:7.3mm"></div></div>' % (i + 1) for i in range(len(u['words'])))))
        doc.add('</div></div>')
    # Satzdiktate
    for stufe in ('W', 1, 2, 3):
        its = [d for d in DICT if d['stufe'] == stufe]
        t, focus = STUFE_INFO[stufe]
        doc.add('<div class="pgC brk">' + doc.mk('C_s%s' % stufe, 'Diktat %s' % t, 2))
        doc.add(sechead('C%s' % ({'W': 2, 1: 3, 2: 4, 3: 5}[stufe]), t))
        doc.add('<p class="sm mut">Schwerpunkt: %s · Diktat Nr. %d–%d</p>' % (focus, its[0]['nr'], its[-1]['nr']))
        for i, d in enumerate(its):
            doc.add('<div class="item"><div class="hd">%s<span class="q">&nbsp;</span><span class="hint">Fehler: ____</span></div>%s</div>'
                    % (num_chip(d['nr']), wl(1, 'l')))
        doc.add('</div>')

# ------------------------------------------------------------------ Teil D: Hörverständnis
def listening_student(doc):
    doc.add('<div class="pgD brk">' + doc.mk('D', 'Teil D · Hörverständnis (%d Aufgaben)' % len(LIST), 1))
    doc.add('<h2>Teil D · Hörverständnis</h2>')
    doc.add('<p>Die Lehrkraft liest jeden Satz <b>dreimal</b> langsam vor. Du löst vier Teilaufgaben:</p>')
    doc.add('<div class="flowline"><div><b>a) Bedeutung <span class="pill">1 P.</span></b>Kreuze die richtige deutsche Bedeutung an.</div>'
            '<div><b>b) Frage <span class="pill">2 P.</span></b>Beantworte die Frage zum Satz auf Deutsch.</div>'
            '<div><b>c) Wörter <span class="pill">3 P.</span></b>Kreuze die drei Wörter an, die du gehört hast.</div>'
            '<div><b>d) Schreiben <span class="pill">4 P.</span></b>Schreibe den Satz arabisch mit Tashkīl.</div></div>')
    doc.add('<p class="sm mut">Pro Aufgabe sind 10 Punkte möglich, insgesamt %d Punkte.</p>' % (10 * len(LIST)))
    for k, it in enumerate(LIST):
        if k >= 2 and (k - 2) % 3 == 0:
            doc.add('</div><div class="pgD brk">')
        doc.add('<div class="box" style="padding:2.4mm 3mm"><div class="item" style="border:0;padding:0"><div class="hd">%s<span class="q"><b>Hörsatz</b> · Kapitel %d <span class="pts">__ / 10</span></span></div></div>'
                % (num_chip(it['nr']), it['kap']))
        doc.add('<div style="margin-top:1mm"><b>a)</b> Was bedeutet der Satz?<br>%s</div>'
                % '<br>'.join('<span style="margin-left:5mm">☐ <b>%s</b> %s</span>' % ('ABC'[i], esc(o)) for i, o in enumerate(it['opts'])))
        doc.add('<div style="margin-top:1.4mm"><b>b)</b> %s<div class="wl s"></div></div>' % esc(it['q']))
        doc.add('<div style="margin-top:1.4mm"><b>c)</b> Welche Wörter hast du gehört? <span class="hint">(3 richtige)</span><br>%s</div>'
                % ''.join('<span class="chip sm">☐ %s</span>' % t for t in it['bank']))
        doc.add('<div style="margin-top:1mm"><b>d)</b> Schreibe den Satz:<div class="wl l"></div></div></div>')
    doc.add('</div>')

# ------------------------------------------------------------------ Teil E: Schreibübungen
def write_student(doc):
    doc.add('<div class="pgE brk">' + doc.mk('E', 'Teil E · Schreibübungen', 1))
    doc.add('<h2>Teil E · Schreibübungen</h2>')
    doc.add('<p>In Teil E schreibst du selbst: Du übersetzt, ergänzt, ordnest, korrigierst und bildest eigene Sätze. Schreibe <b>mit vollständigem Tashkīl</b>.</p>')
    doc.add('<div class="flowline"><div><b>E1 Übersetzen</b>Deutsch → Arabisch (36 Sätze)</div><div><b>E2 Lückentext</b>Wort aus der Bank einsetzen</div>'
            '<div><b>E3 Wörter ordnen</b>Satz richtig zusammensetzen</div><div><b>E4 Buchstaben</b>Wort aus Buchstaben bilden</div></div>')
    doc.add('<div class="flowline"><div><b>E5 Korrigieren</b>Rechtschreibfehler finden</div><div><b>E6 Eigene Sätze</b>Mit jedem Wort einen Satz</div><div></div><div></div></div>')
    # E1
    doc.add(doc.mk('E1', 'E1 · Übersetzung Deutsch → Arabisch', 2))
    doc.add(sechead('E1', 'Übersetze ins Arabische'))
    doc.add('<p class="sm mut">Je 3 Sätze pro Thema (Kapitel 1–12). Benutze die Wörter der passenden Einheit.</p>')
    for i, t in enumerate(TRANS):
        doc.add('<div class="item"><div class="hd">%s<span class="q">%s <span class="mut sm">(Kap. %d)</span></span></div>%s</div>' % (num_chip(t['nr']), esc(t['de']), t['kap'], wl(1)))
    doc.add('</div>')
    # E2 Luecken
    doc.add('<div class="pgE brk">' + doc.mk('E2', 'E2 · Lückentext', 2))
    doc.add(sechead('E2', 'Setze das passende Wort ein'))
    for g in range(0, len(GAP), 8):
        grp = GAP[g:g + 8]
        bank = det_shuffle([x['core'] for x in grp], 40 + g)
        doc.add('<div class="bank"><b class="sm">Wortbank:</b> %s</div>' % ''.join('<span class="chip">%s</span>' % b for b in bank))
        for x in grp:
            toks = list(x['toks'])
            toks[x['gap']] = blank(24) + esc(x['tail'])
            doc.add('<div class="item"><div class="hd">%s<span class="q" style="flex:1"><span class="hint">%s</span></span>'
                    '<span class="ar ar-m" style="min-width:90mm">%s</span></div></div>' % (num_chip(x['nr']), esc(x['de']), ' '.join(toks)))
        if g + 8 < len(GAP):
            doc.add('<div style="height:2mm"></div>')
    doc.add('</div>')
    # E3 Ordnen
    doc.add('<div class="pgE brk">' + doc.mk('E3', 'E3 · Wörter ordnen', 2))
    doc.add(sechead('E3', 'Ordne die Wörter zu einem Satz'))
    for i, x in enumerate(SCR):
        doc.add('<div class="item"><div class="hd">%s<span class="q hint">%s</span></div><div style="margin:1mm 0 0">%s</div>%s</div>'
                % (num_chip(x['nr']), esc(x['de']), ''.join('<span class="chip">%s</span>' % c for c in x['chips']), wl(1)))
    doc.add('</div>')
    # E4 Buchstaben
    doc.add('<div class="pgE brk">' + doc.mk('E4', 'E4 · Buchstaben → Wort', 2))
    doc.add(sechead('E4', 'Bilde aus den Buchstaben ein Wort'))
    doc.add('<p class="sm mut">Die Buchstaben sind durcheinander. Bilde das Wort <b>ohne Artikel</b> und schreibe es mit vollständigem Tashkīl.</p>')
    for x in LET:
        doc.add('<div class="item"><div class="hd">%s<span class="q">%s</span><span class="letters">%s</span></div>%s</div>'
                % (num_chip(x['nr']), esc(x['w']['de']), ''.join('<span>%s</span>' % c for c in x['letters']), wl(1, 's')))
    doc.add('</div>')
    # E5 Korrigieren
    doc.add('<div class="pgE brk">' + doc.mk('E5', 'E5 · Rechtschreibung korrigieren', 2))
    doc.add(sechead('E5', 'Finde und verbessere den Fehler'))
    doc.add('<p class="sm mut">In jedem Satz ist ein Wort <span class="err">rot</span> markiert und falsch geschrieben. Schreibe es richtig (mit Tashkīl) und nenne die Regel.</p>')
    for i, s in enumerate(SPELL):
        sent = '%s <span class="err">%s</span>%s' % (s['pre'], s['wrong'], s['post'])
        doc.add('<div class="item"><div class="hd">%s<span class="q hint">%s</span></div><div class="arb ar-m" style="font-size:15pt">%s</div>'
                '<div style="display:flex;gap:4mm"><div class="wl s" style="flex:1"></div><div class="wl s" style="flex:1.6"></div></div>'
                '<div class="hint" style="display:flex;gap:4mm"><span style="flex:1">richtiges Wort</span><span style="flex:1.6">Regel</span></div></div>'
                % (num_chip(s['nr']), esc(s['de']), sent))
    doc.add('</div>')
    # E6 Eigene Saetze
    for u in UNITS:
        doc.add('<div class="pgE brk">' + doc.mk('E6_%d' % u['n'], 'E6 · Eigene Sätze – Einheit %d' % u['n'], 2))
        doc.add(sechead('E6', 'Eigene Sätze · Einheit %d · %s' % (u['n'], esc(u['title']))))
        doc.add('<p class="sm mut">Schreibe mit <b>jedem</b> Wort einen eigenen kurzen Satz (mit Tashkīl).</p>')
        for w in u['words']:
            doc.add('<div style="break-inside:avoid;margin-bottom:.5mm"><div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:0">'
                    '<span class="hint">%d · %s</span><span class="ar ar-s" style="color:var(--g);font-weight:700">%s</span></div><div class="wl s"></div></div>'
                    % (w['id'], esc(w['de']), w['ar'].split(' – ')[0]))
        doc.add('</div>')

# ------------------------------------------------------------------ Teil F: Grammatik
def grammar(doc, teacher):
    mods = GD.ordered()
    doc.add('<div class="pgF brk">' + doc.mk('F', 'Teil F · Grammatik und Rechtschreibung' if not teacher else 'Lösungen Teil F · Grammatik', 1))
    if not teacher:
        doc.add('<h2>Teil F · Grammatik und Rechtschreibung</h2>')
        doc.add('<p>Neun kurze Module begleiten die 12 Wochen. Jedes Modul erklärt eine Regel und bietet Übungen. Hier die empfohlene Reihenfolge:</p>')
        doc.add('<table><tr><th>Modul</th><th>Thema</th><th>Woche</th></tr>%s</table>'
                % ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (m['key'], m['title'], m['week']) for m in mods))
        doc.add('<div class="tip"><b class="t">Hinweis:</b> In manchen Übungen steht das Wort bewusst <b>ohne</b> Kurzvokale, '
                'weil Tashkīl die Lösung verraten würde (z. B. Schadda, Hamza). Die Lösung schreibst du immer vollständig vokalisiert.</div>')
    else:
        doc.add('<h2>Lösungen Teil F · Grammatik und Rechtschreibung</h2>')
    doc.add('</div>')
    for m in mods:
        doc.add('<div class="pgF brk">' + doc.mk('F_' + m['key'], '%s · %s' % (m['key'], m['title']), 2))
        doc.add(sechead(m['key'], m['title'], m['arab']) if not teacher else sechead(m['key'], m['title']))
        if not teacher:
            doc.add('<p class="sm mut">Empfohlen in Woche %s</p>' % m['week'])
            doc.add(m['intro'])
        for ei, e in enumerate(m['ex'], 1):
            doc.add('<div class="avoid"><h3>Übung %s.%d · %s <span class="pts">%s</span></h3><p class="sm">%s</p>' % (m['key'], ei, e['title'], e['pts'], e['instr']))
            cols = e['cols']
            cells = []
            for k, (p, sol) in enumerate(e['items'], 1):
                if teacher:
                    body = '<div style="display:flex;gap:2mm;align-items:baseline"><span class="hint">%d.</span><span>%s</span><span class="mut">→</span>' \
                           '<span class="ok" style="font-weight:600;background:none">%s</span></div>' % (k, p, sol)
                else:
                    ans = '<div class="wl s"></div>' if cols == 1 else blank(18 if cols == 3 else 26)
                    body = '<div style="display:flex;gap:2mm;align-items:baseline;border-bottom:.2mm dotted var(--line);padding:.6mm 0"><span class="hint">%d.</span><span>%s</span>%s</div>' % (k, p, ans if cols > 1 else '')
                    if cols == 1:
                        body = '<div style="padding:.6mm 0"><div style="display:flex;gap:2mm"><span class="hint">%d.</span><span>%s</span></div>%s</div>' % (k, p, ans)
                cells.append('<div style="break-inside:avoid">%s</div>' % body)
            gc = 'cols2' if cols == 2 else ('cols3' if cols == 3 else '')
            doc.add('<div class="%s" style="margin-bottom:3mm">%s</div></div>' % (gc, ''.join(cells)))
        doc.add('</div>')

# ------------------------------------------------------------------ Teil G: Wiederholung
TESTS = [(1, 3), (4, 6), (7, 9), (10, 12)]

def review_student(doc):
    doc.add('<div class="pgG brk">' + doc.mk('G', 'Teil G · Wiederholung und Lernstand', 1))
    doc.add('<h2>Teil G · Wiederholung und Lernstand</h2>')
    doc.add('<p>Hier trägst du deinen Lernfortschritt ein. Nach den Wochen 3, 6, 9 und 12 schreibst du einen <b>Wiederholungstest</b> (R1–R4) über die letzten drei Einheiten.</p>')
    doc.add('<h3>Lernstandsbogen</h3><table class="tbl-c"><tr><th>Woche</th><th>Einheit / Kapitel</th><th>Wörter gelernt</th><th>Sätze gelesen</th><th>Diktat Fehler</th><th>Hören Punkte</th><th>Übungen Punkte</th></tr>%s</table>'
            % ''.join('<tr><td>%d</td><td style="text-align:left">%s</td><td>☐</td><td>☐</td><td></td><td></td><td></td></tr>' % (u['n'], esc(u['title'][:40])) for u in UNITS))
    doc.add('<div class="tip"><b class="t">Wiederholungsregel:</b> Wörter, die du im Test nicht wusstest, schreibst du dreimal mit einem eigenen Satz auf und prüfst sie nach einer Woche erneut.</div>')
    doc.add('</div>')
    for ti, (a, b) in enumerate(TESTS, 1):
        ws = [w for u in UNITS[a - 1:b] for w in u['words']]
        doc.add('<div class="pgG brk">' + doc.mk('R%d' % ti, 'Test R%d · Einheit %d–%d' % (ti, a, b), 2))
        doc.add(sechead('R%d' % ti, 'Wiederholungstest R%d · Einheit %d–%d' % (ti, a, b)))
        doc.add(namebox())
        doc.add('<h3>Teil 1 · Arabisch → Deutsch <span class="pts">__ / %d</span></h3>' % len(ws))
        half = (len(ws) + 1) // 2
        cols = []
        for part in (ws[:half], ws[half:]):
            rows = ''.join('<div style="display:flex;gap:2mm;align-items:flex-end;margin-bottom:.4mm"><span class="hint" style="width:6mm">%d</span><span class="ar ar-m" style="min-width:30mm">%s</span><div class="wl s" style="flex:1"></div></div>'
                           % (w['id'], w['ar'].split(' – ')[0]) for w in part)
            cols.append('<div>%s</div>' % rows)
        doc.add('<div class="cols2">%s</div></div>' % ''.join(cols))
        doc.add('<div class="pgG brk"><h3>Teil 2 · Deutsch → Arabisch (mit Tashkīl) <span class="pts">__ / %d</span></h3>' % len(ws))
        sh = det_shuffle(ws, 1000 + ti)
        cols = []
        for part in (sh[:half], sh[half:]):
            rows = ''.join('<div style="display:flex;gap:2mm;align-items:flex-end;margin-bottom:.4mm"><span class="hint" style="width:6mm">%d</span><span style="min-width:34mm;font-size:8.6pt">%s</span><div class="wl s" style="flex:1"></div></div>'
                           % (w['id'], esc(w['de'].split(',')[0])) for w in part)
            cols.append('<div>%s</div>' % rows)
        doc.add('<div class="cols2">%s</div>' % ''.join(cols))
        doc.add('<div class="box" style="margin-top:4mm"><b>Auswertung:</b> Teil 1: ___ / %d · Teil 2: ___ / %d · Gesamt: ___ / %d · Note: ______</div></div>'
                % (len(ws), len(ws), 2 * len(ws)))

# ------------------------------------------------------------------ Einführung (Schüler)
WEEKTAB = lambda doc, link: ''.join(
    '<tr><td><b>%d</b></td><td style="text-align:left">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' %
    (u['n'], esc(u['title'][:44]), '@@PG:A%d@@' % u['n'], '@@PG:B%d@@' % u['n'], '@@PG:E6_%d@@' % u['n']) for u in UNITS)

def intro_student(doc):
    s = []
    s.append('<div class="pgI brk">' + doc.mk('I', 'So arbeitest du mit diesem Heft', 1))
    s.append('<h2>So arbeitest du mit diesem Heft</h2>')
    s.append('<p>Dieses Heft führt dich in <b>12 Wochen</b> durch den Wortschatz des Qurʾān. Jede Woche hat ein Thema. '
             'Du lernst Wörter, liest und schreibst Sätze, übst Rechtschreibung und Grammatik – und wiederholst regelmäßig.</p>')
    s.append('<div class="flowline"><div><b>1 · Entdecken</b>Wörter lesen und verstehen (Teil A, Teil B).</div>'
             '<div><b>2 · Hören und Schreiben</b>Diktate und Hörverständnis (Teil C, D).</div>'
             '<div><b>3 · Anwenden</b>Übersetzen, ergänzen, eigene Sätze (Teil E).</div>'
             '<div><b>4 · Festigen</b>Grammatik und Tests (Teil F, G).</div></div>')
    s.append('<h3>Lernprogression</h3><ul><li><b>Woche 1–4:</b> Schriftbild sichern – Schadda, Sukūn, lange und kurze Vokale, Tāʾ marbūṭa, Alif maqṣūra.</li>'
             '<li><b>Woche 5–8:</b> Sätze bauen – Nominal- und Verbalsatz, Hamza, Maskulinum und Femininum.</li>'
             '<li><b>Woche 9–12:</b> Formen sicher anwenden – Plural, Perfekt und Imperfekt, freies Schreiben, Gesamtwiederholung.</li></ul>')
    s.append('<h3>Wochenplan</h3><table class="tbl-c"><tr><th>Woche</th><th>Thema (Einheit und Kapitel)</th><th>Wortschatz S.</th><th>Sätze S.</th><th>Eigene Sätze S.</th></tr>%s</table>' % WEEKTAB(doc, True))
    s.append('<p class="sm mut">Woche 12 ist zugleich Gesamtwiederholung; Tests R1–R4: nach Woche 3, 6, 9 und 12 (ab S. @@PG:R1@@).</p>')
    s.append('</div>')
    s.append('<div class="pgI brk">' + doc.mk('I2', 'Zeichen, Buchstaben und wichtige Hinweise', 1))
    s.append('<h2>Zeichen, Buchstaben und wichtige Hinweise</h2>')
    marks = [('َ', 'Fatḥa', 'kurzes a', 'بَ ba'), ('ُ', 'Ḍamma', 'kurzes u', 'بُ bu'), ('ِ', 'Kasra', 'kurzes i', 'بِ bi'), ('ْ', 'Sukūn', 'kein Vokal', 'بْ b'),
             ('ّ', 'Schadda', 'Verdopplung', 'بَّ bba'), ('ً', 'Tanwīn', 'Endung -an / -un / -in', 'بًا · بٌ · بٍ'), ('ٰ', 'Dolch-Alif', 'langes ā', 'هٰذَا hādhā'),
             ('ٓ', 'Madda', 'langes ʾā', 'آمَنَ āmana')]
    s.append('<table class="tbl-c"><tr><th>Zeichen</th><th>Name</th><th>Bedeutung</th><th>Beispiel</th></tr>%s</table>'
             % ''.join('<tr><td class="ar" style="font-size:22pt;text-align:center;line-height:1.35;padding-top:2.5mm">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (('آ' if b == 'Madda' else ('ه' if b == 'Dolch-Alif' else 'ب') + a) if b != 'Tanwīn' else 'بً', b, c, '<span class="ar ar-m">%s</span>' % d.split(' ')[0] + ' ' + ' '.join(d.split(' ')[1:])) for a, b, c, d in marks))
    s.append('<div class="cols2"><div class="tip"><b class="t">Sonnenbuchstaben</b> (Lām des Artikels wird angeglichen):<br><span class="ar ar-m">ت ث د ذ ر ز س ش ص ض ط ظ ل ن</span></div>'
             '<div class="tip"><b class="t">Mondbuchstaben</b> (Lām bleibt hörbar):<br><span class="ar ar-m">ا ب ج ح خ ع غ ف ق ك م ه و ي</span></div></div>')
    s.append('<h3>Wichtige Hinweise</h3><ul>'
             '<li><b>Qurʾān-Zitate:</b> Der Text der Verse (goldene Kästen) wurde aus einer digitalen Muṣḥaf-Ausgabe (Quran.com, Uthmānī-Schrift) übernommen; Sure und Vers sind angegeben. '
             'Es wird <b>keine deutsche Qurʾān-Übersetzung</b> abgedruckt, um keine ungenaue Wiedergabe als Offenbarungstext erscheinen zu lassen. Die Lehrkraft erklärt die Verse mit einer anerkannten Übersetzung.</li>'
             '<li><b>Eigene Sätze:</b> Alle Beispiel-, Lern- und Diktatsätze sind <b>eigene Übungssätze</b> und keine Zitate aus Qurʾān oder Sunna. Hadithe werden in diesem Heft nicht zitiert.</li>'
             '<li><b>Umschrift:</b> ʾ = Hamza (Knacklaut), ʿ = ʿAin; ḥ ṣ ḍ ṭ ẓ sind emphatische Laute, ā ī ū lange Vokale.</li>'
             '<li><b>Übungen ohne Tashkīl:</b> Wo Vokalzeichen die Lösung verraten würden, stehen Wörter bewusst unvokalisiert; deine Antwort schreibst du trotzdem vollständig.</li></ul>')
    s.append('<h3>Stufen</h3><p>★ leicht · ★★ mittel · ★★★ anspruchsvoll &nbsp;&nbsp; | &nbsp;&nbsp; <span class="pill">Zahl im Kreis</span> = Nummer des Wortes in der Gesamtliste (1–%d).</p>' % len(WORDS))
    s.append('</div>')
    doc.add(''.join(s))

# ------------------------------------------------------------------ Lehrerheft
def intro_teacher(doc):
    s = []
    s.append('<div class="pgT brk">' + doc.mk('T1', 'Didaktisches Konzept', 1))
    s.append('<h2>Didaktisches Konzept</h2>')
    s.append('<p>Das Lehrerheft gehört zum <b>Schülerheft</b> (gleiche Nummerierung). Es enthält alle Lösungen, die vollständig vokalisierten Diktatvorlagen, '
             'deutsche Übersetzungen, Korrekturhinweise und Bewertungsvorschläge.</p>')
    s.append('<div class="flowline"><div><b>Einführen</b>Wörter in Kontext und Qurʾān-Beleg (Teil A, B)</div><div><b>Hören &amp; Schreiben</b>Diktate, Hörverstehen (C, D)</div>'
             '<div><b>Anwenden</b>Übersetzen, Lücken, Ordnen (E)</div><div><b>Festigen</b>Grammatik, Tests (F, G)</div></div>')
    s.append('<h3>Wiederholungssystem</h3><p>Jedes Wort wird sechsfach begegnet: (1) Karte in Teil A, (2) mindestens zwei Lernsätze in Teil B, '
             '(3) Wortschatzdiktat C1 und – wo es vorkommt – Satzdiktat, (4) Übersetzungs- oder Verwendungsaufgabe in Teil E, (5) eigener Satz in E6, '
             '(6) Wiederholungstest R1–R4 (Arabisch → Deutsch und Deutsch → Arabisch). Die Matrix auf S. @@PG:T_M@@ weist das für jedes Wort nach.</p>')
    s.append('<h3>Ablauf einer Einheit (ca. 3–4 Unterrichtsstunden)</h3><ol>'
             '<li>Wörter vorlesen, chorisch nachsprechen, Karten und Qurʾān-Belege besprechen (Verse mit anerkannter Übersetzung erklären).</li>'
             '<li>Lernsätze lesen, übersetzen, abdecken und nachsprechen.</li>'
             '<li>Wortschatzdiktat der Vorwoche kontrollieren, neues Diktat (3 Lesungen).</li>'
             '<li>Hörverständnis (2 Sätze pro Woche) – Satz dreimal langsam vorlesen.</li>'
             '<li>Schreibübungen E1–E6 und das Grammatikmodul der Woche; Hausaufgabe: E6 und eigene Wortschatzkontrolle.</li></ol>')
    s.append('<h3>Hinweise zu Quellen und Qualitätssicherung</h3><ul>'
             '<li>Alle <b>%d Qurʾān-Belege</b> wurden maschinell gegen den Text einer digitalen Muṣḥaf-Ausgabe geprüft: Das zitierte Wort kommt im angegebenen Vers vor (Prüfung ohne Fehler). Eine inhaltliche Durchsicht durch eine sachkundige Person vor Drucklegung wird dennoch empfohlen.</li>'
             '<li>Lern-, Diktat- und Beispielsätze sind <b>eigene Sätze</b> (Fuṣḥā). Sie imitieren absichtlich keine Verse und keine Hadithe und sind nirgends als religiöse Originaltexte ausgegeben. Es werden keine Hadithe zitiert.</li>'
             '<li>Vollständiger Tashkīl wurde mit einem Prüfskript auf fehlende Vokalzeichen kontrolliert (in allen Übungssätzen: keine Treffer). Absichtlich falsche Schreibungen (E5) und unvokalisierte Grammatikbeispiele sind ausgenommen.</li></ul>'
             % sum(1 for w in WORDS if w['qk']))
    s.append('</div>')
    # 12-Wochenplan
    s.append('<div class="pgT brk">' + doc.mk('T2', '12-Wochen-Plan', 1))
    s.append('<h2>12-Wochen-Plan</h2>')
    dn = {1: '1–5', 2: '6–10', 3: '11–15', 4: '16–20', 5: '21–25', 6: '26–32', 7: '33–39', 8: '40–45', 9: '46–52', 10: '53–58', 11: '59–65', 12: 'Wiederholung'}
    gram = {}
    for m in GD.MODULES:
        gram.setdefault(m['week'], []).append(m['key'])
    rows = []
    gk = {}
    for m in GD.MODULES:
        for wk in re.findall(r'\d+', str(m['week'])):
            gk.setdefault(int(wk), []).append(m['key'])
    tst = {3: 'R1', 6: 'R2', 9: 'R3', 12: 'R4'}
    for u in UNITS:
        n = u['n']
        rows.append('<tr><td><b>%d</b></td><td style="text-align:left">%s</td><td>%s</td><td>%d–%d</td><td>%d–%d</td><td>%s</td><td>%s</td></tr>'
                    % (n, esc(u['title'][:36]), dn[n], 2 * n - 1, 2 * n, 3 * n - 2, 3 * n, ', '.join(gk.get(n, [])) or '–', tst.get(n, '')))
    s.append('<table class="tbl-c"><tr><th>Woche</th><th>Einheit = Kapitel</th><th>Diktat Nr.</th><th>Hören Nr.</th><th>E1 Nr.</th><th>Grammatik</th><th>Test</th></tr>%s</table>' % ''.join(rows))
    s.append('<p class="sm mut">Tests R1–R4 nach Woche 3, 6, 9 und 12. Hören Nr. = zwei Aufgaben pro Woche; E1 Nr. = drei Übersetzungssätze pro Woche (Kapitel = Einheit).</p>')
    s.append('<h3>Verwendung der Teile</h3><table><tr><th>Teil</th><th>Ziel</th><th>Hinweis</th></tr>'
             '<tr><td>A</td><td>Wortschatz verstehen</td><td>Wörter vorlesen; Beleg-Verse nur mit Übersetzung erklären.</td></tr>'
             '<tr><td>B</td><td>Satzbau, Wiederholung</td><td>Abdecken und übersetzen lassen; Haken setzen.</td></tr>'
             '<tr><td>C</td><td>Rechtschreibung</td><td>Drei Lesungen; Vorlagen siehe Lösungsteil.</td></tr>'
             '<tr><td>D</td><td>Hörverstehen</td><td>Satz 3× langsam sprechen; Punkte 1/2/3/4.</td></tr>'
             '<tr><td>E</td><td>Schreiben</td><td>E1–E6 nach Lösungsteil korrigieren.</td></tr>'
             '<tr><td>F, G</td><td>Grammatik und Test</td><td>Lösungen mit Punkten im Lösungsteil.</td></tr></table>')
    s.append('</div>')
    # Bewertung
    s.append('<div class="pgT brk">' + doc.mk('T3', 'Korrektur und Bewertung', 1))
    s.append('<h2>Korrektur und Bewertung</h2>')
    s.append('<h3>Fehlergewichtung bei Diktaten</h3><table><tr><th>Fehlerart</th><th>Abzug</th><th>Beispiel</th></tr>'
             '<tr><td>Konsonant falsch oder fehlend, Wort falsch oder fehlend</td><td>1</td><td>سبر statt صبر</td></tr>'
             '<tr><td>Hamza (Sitz/fehlend), Tāʾ marbūṭa/Hāʾ, Alif maqṣūra/Yāʾ</td><td>1</td><td>رحمه statt رحمة</td></tr>'
             '<tr><td>Schadda oder Tanwīn fehlt/falsch</td><td>1</td><td>الصبر statt الصَّبْر</td></tr>'
             '<tr><td>Dehnungsbuchstabe fehlt oder zu viel (Kurz-/Langvokal)</td><td>1</td><td>كتب statt كتاب</td></tr>'
             '<tr><td>Kurzer Vokal (Fatḥa/Ḍamma/Kasra) oder Sukūn fehlt/falsch</td><td>0,5</td><td>رَبُّنَا statt رَبِّنَا</td></tr>'
             '<tr><td>Folgefehler (derselbe Fehler im selben Wort mehrfach)</td><td>nur einmal</td><td></td></tr></table>')
    s.append('<p>Prozentwert = 100 − (Fehlerpunkte ÷ Wortzahl × 100). Die Wortzahl steht in der Spalte „Wörter“ der Diktatvorlagen.</p>')
    s.append('<table class="tbl-c"><tr><th>Prozent</th><th>≥ 95</th><th>≥ 85</th><th>≥ 70</th><th>≥ 55</th><th>≥ 40</th><th>&lt; 40</th></tr><tr><td><b>Note</b></td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td></tr></table>')
    s.append('<h3>Korrekturzeichen</h3><table><tr><th>Zeichen</th><th>Bedeutung</th></tr>'
             '<tr><td><b>R</b></td><td>Rechtschreibfehler im Konsonantengerüst</td></tr><tr><td><b>H</b></td><td>Hamza falsch oder fehlend</td></tr>'
             '<tr><td><b>T</b></td><td>Tāʾ marbūṭa / Hāʾ / Alif maqṣūra / Yāʾ</td></tr><tr><td><b>Sch</b></td><td>Schadda oder Sukūn</td></tr>'
             '<tr><td><b>V</b></td><td>Kurzvokal oder Tanwīn falsch</td></tr><tr><td><b>L</b></td><td>Lang-/Kurzvokal verwechselt</td></tr>'
             '<tr><td><b>G</b></td><td>Grammatikfehler (Kasus, Genus, Zahl)</td></tr><tr><td><b>W</b></td><td>falsches oder fehlendes Wort</td></tr></table>')
    s.append('<h3>Punkte der anderen Teile</h3><ul><li><b>Hörverstehen:</b> je Aufgabe 10 Punkte (a 1, b 2, c 3, d 4). d wird wie ein Diktat gewichtet.</li>'
             '<li><b>E1–E6:</b> Übersetzung 4 Punkte je Satz (Inhalt 2, Wortform 1, Tashkīl 1), Lücken, Ordnen und Buchstaben 1–2 Punkte, Korrektur 2 Punkte (Wort 1, Regel 1).</li>'
             '<li><b>F und G:</b> Punkte stehen bei der jeweiligen Übung.</li></ul>')
    s.append('</div>')
    doc.add(''.join(s))

def dict_teacher(doc):
    doc.add('<div class="pgC brk">' + doc.mk('L_C', 'Lösungen Teil C · Diktatvorlagen', 1))
    doc.add('<h2>Teil C · Diktatvorlagen (vollständiger Tashkīl)</h2>')
    doc.add('<p>Lesen Sie jeden Satz in drei Lesungen vor: (1) ganz, (2) in Sinnabschnitten mit Pausen, (3) ganz zur Kontrolle. Die Spalte „Wörter“ dient der Prozentberechnung.</p>')
    doc.add('<h3>Wortschatzdiktate pro Einheit</h3><p class="sm mut">Die Wörter stehen in Teil A (Einheitsübersicht). Vorlage:</p>')
    for u in UNITS:
        doc.add('<div class="box avoid" style="padding:1.4mm 2.4mm"><b style="color:var(--g)">Einheit %d</b> · %s' % (u['n'], unit_list(u).replace('class="unitlist"', 'class="unitlist" style="border:0;padding:1mm 0;margin:0;background:none"')))
        doc.add('</div>')
    for stufe in ('W', 1, 2, 3):
        its = [d for d in DICT if d['stufe'] == stufe]
        doc.add('<div class="pgC brk">' + doc.mk('L_C_%s' % stufe, STUFE_INFO[stufe][0], 2))
        doc.add('<h3>%s</h3><p class="sm mut">Schwerpunkt: %s</p>' % (STUFE_INFO[stufe][0], STUFE_INFO[stufe][1]))
        doc.add('<table style="table-layout:fixed"><colgroup><col style="width:9mm"><col style="width:74mm"><col style="width:40mm"><col style="width:12mm"><col></colgroup><tr><th>Nr.</th><th style="text-align:right">Vorlage</th><th>Deutsch</th><th>Wörter</th><th>Korrekturhinweis</th></tr>%s</table>'
                % ''.join('<tr style="break-inside:avoid"><td><b>%d</b></td><td class="ar" style="font-size:16pt">%s</td><td>%s</td><td class="center">%d</td><td class="sm">%s</td></tr>'
                          % (d['nr'], d['ar'], esc(d['de']), len(tokens(d['ar'])), esc(d['hint'])) for d in its))
        doc.add('</div>')

def listening_teacher(doc):
    doc.add('<div class="pgD brk">' + doc.mk('L_D', 'Lösungen Teil D · Hörverständnis', 1))
    doc.add('<h2>Teil D · Hörverständnis – Vorlesetexte und Lösungen</h2>')
    doc.add('<table><tr><th>Nr.</th><th style="text-align:right">Vorlesetext</th><th>Bedeutung</th><th>Frage → Antwort</th><th>Wörter (c)</th></tr>%s</table>'
            % ''.join('<tr style="break-inside:avoid"><td><b>%d</b></td><td class="ar" style="font-size:15pt">%s</td><td class="sm">a) <b>%s</b>: %s</td><td class="sm"><i>%s</i><br>→ %s</td><td class="ar" style="font-size:12pt;text-align:right">%s</td></tr>'
                      % (it['nr'], it['ar'], it['ok'], esc(it['de']), esc(it['q']), esc(it['a']), '  '.join(it['right'])) for it in LIST))
    doc.add('<p class="sm mut">Bewertung: a) 1 Punkt · b) 2 Punkte (Inhalt, vollständige Antwort) · c) 3 Punkte (1 je richtigem Wort, Abzug für falsche Kreuze) · d) 4 Punkte (nach Diktat-Gewichtung).</p></div>')

def write_teacher(doc):
    doc.add('<div class="pgE brk">' + doc.mk('L_E', 'Lösungen Teil E · Schreibübungen', 1))
    doc.add('<h2>Teil E · Schreibübungen – Lösungen</h2>')
    doc.add('<h3>E1 · Übersetzung (Musterlösung)</h3><table><tr><th>Nr.</th><th>Deutsch</th><th style="text-align:right">Arabisch</th></tr>%s</table>'
            % ''.join('<tr style="break-inside:avoid"><td><b>%d</b></td><td class="sm">%s</td><td class="ar" style="font-size:15pt">%s</td></tr>' % (t['nr'], esc(t['de']), t['ar']) for t in TRANS))
    doc.add('<p class="sm mut">Gleichwertige Varianten (Wortstellung, Synonym aus der Einheit) sind zulässig, wenn Grammatik und Tashkīl stimmen.</p></div>')
    doc.add('<div class="pgE brk"><h3>E2 · Lückentext</h3><table><tr><th>Nr.</th><th>Fehlendes Wort</th><th style="text-align:right">Vollständiger Satz</th></tr>%s</table>'
            % ''.join('<tr style="break-inside:avoid"><td><b>%d</b></td><td class="ar" style="font-size:15pt;text-align:center">%s</td><td class="ar" style="font-size:15pt">%s</td></tr>' % (x['nr'], x['core'], x['ar']) for x in GAP))
    doc.add('<h3>E3 · Wörter ordnen</h3><table><tr><th>Nr.</th><th>Deutsch</th><th style="text-align:right">Satz</th></tr>%s</table></div>'
            % ''.join('<tr style="break-inside:avoid"><td><b>%d</b></td><td class="sm">%s</td><td class="ar" style="font-size:15pt">%s</td></tr>' % (x['nr'], esc(x['de']), x['ar']) for x in SCR))
    doc.add('<div class="pgE brk"><h3>E4 · Buchstaben → Wort</h3><table><tr><th>Nr.</th><th>Deutsch</th><th style="text-align:right">Lösung (mit Tashkīl)</th></tr>%s</table>'
            % ''.join('<tr><td><b>%d</b></td><td class="sm">%s</td><td class="ar" style="font-size:15pt">%s</td></tr>' % (x['nr'], esc(x['w']['de']), x['solved']) for x in LET))
    doc.add('<h3>E5 · Rechtschreibung korrigieren</h3><table><tr><th>Nr.</th><th>Falsch → richtig</th><th>Satz</th><th>Regel</th></tr>%s</table></div>'
            % ''.join('<tr style="break-inside:avoid"><td><b>%d</b></td><td class="ar" style="font-size:13.5pt"><span class="err">%s</span> → <span class="ok">%s</span></td><td class="ar" style="font-size:13pt">%s%s%s</td><td class="sm">%s</td></tr>'
                      % (s['nr'], s['wrong'], s['right'], s['pre'], s['right'], s['post'], esc(s['rule'])) for s in SPELL))
    doc.add('<div class="pgE brk">' + doc.mk('L_E6', 'E6 · Erwartungshorizont eigene Sätze', 2))
    doc.add('<h3>E6 · Eigene Sätze – Erwartungshorizont und Mustersätze</h3><p class="sm">Bewertung je Satz (3 Punkte): Wort korrekt verwendet (1), Satz grammatisch und orthographisch richtig (1), Tashkīl vollständig (1). '
            'Als Muster dient der erste Beispielsatz der Wortkarte.</p>')
    for u in UNITS:
        doc.add('<h4>Einheit %d</h4><table>%s</table>' % (u['n'], ''.join('<tr style="break-inside:avoid"><td style="width:8mm"><b>%d</b></td><td class="ar" style="font-size:14pt;width:30mm;text-align:center">%s</td><td class="ar" style="font-size:14pt">%s</td><td class="sm">%s</td></tr>'
                                                                              % (w['id'], w['ar'].split(' – ')[0], w['s'][0][0], esc(w['s'][0][1])) for w in u['words'])))
        if u['n'] % 2 == 0 and u['n'] < NU:
            doc.add('</div><div class="pgE brk">')
    doc.add('</div>')

def review_teacher(doc):
    doc.add('<div class="pgG brk">' + doc.mk('L_G', 'Lösungen Teil G · Wiederholungstests', 1))
    doc.add('<h2>Teil G · Wiederholungstests – Lösungen</h2><p class="sm">Teil 1 (Arabisch → Deutsch): 1 Punkt je Wort. Teil 2 (Deutsch → Arabisch): 1 Punkt je Wort bei richtiger Schreibung und vollständigem Tashkīl (0,5 bei kleinem Vokalfehler).</p>')
    for ti, (a, b) in enumerate(TESTS, 1):
        ws = [w for u in UNITS[a - 1:b] for w in u['words']]
        half = (len(ws) + 1) // 2
        doc.add('<h3>R%d · Einheit %d–%d (%d Wörter, gesamt %d Punkte)</h3>' % (ti, a, b, len(ws), 2 * len(ws)))
        cols = ''.join('<table class="tbl-c" style="margin-bottom:0">%s</table>' % ''.join(
            '<tr style="break-inside:avoid"><td style="width:6mm"><b>%d</b></td><td class="ar" style="font-size:14pt;width:34mm;text-align:right">%s</td><td style="text-align:left;font-size:8.4pt">%s</td></tr>' % (w['id'], w['ar'], esc(w['de'])) for w in part)
            for part in (ws[:half], ws[half:]))
        doc.add('<div class="cols2">%s</div>' % cols)
    doc.add('</div>')

def matrix_teacher(doc):
    doc.add('<div class="pgT brk">' + doc.mk('T_M', 'Wiederholungsmatrix und Qualitätsnachweis', 1))
    doc.add('<h2>Wiederholungsmatrix</h2>')
    nS = sum(1 for w in WORDS if COV_S.get(w['id'], 0) >= 2)
    nD = sum(1 for w in WORDS if COV_D.get(w['id'], 0) >= 1)
    doc.add('<p>Spalten: <b>A</b> Wortkarte · <b>S</b> Anzahl der Lernsätze in Teil B, in denen das Wort vorkommt · <b>D</b> Wortschatzdiktat C1 (✓) / Satzdiktate C2–C5 · '
            '<b>Ü</b> Satzübersetzung E1 / Anwendung E2–E5 · <b>E6</b> eigener Satz · <b>R</b> Wiederholungstest. '
            'Ergebnis: Jedes der %d Wörter steht auf einer Karte, im Wortschatzdiktat, im eigenen Schreiben (E6) und in beiden Richtungen des Wiederholungstests. '
            '%d Wörter kommen in mindestens zwei Lernsätzen vor (alle), %d zusätzlich in einem Satzdiktat. Die Zuordnung der Sätze beruht auf einer automatischen Wortformerkennung; Abweichungen (z. B. bei Dual- oder Pluralformen) sind möglich.</p>' % (len(WORDS), nS, nD))
    half = 51
    def row(w):
        i = w['id']
        return ('<tr><td style="width:7mm"><b>%d</b></td><td class="ar" style="font-size:12pt;text-align:right;width:28mm">%s</td><td>✓</td><td>%d</td><td>%s</td><td>%s</td><td>✓</td><td>✓</td></tr>'
                % (i, w['ar'].split(' – ')[0], COV_S.get(i, 0), '✓' + (' +%d' % COV_D[i] if COV_D.get(i) else ''), '%d / %d' % (COV_T.get(i, 0), COV_E.get(i, 0))))
    hd = '<tr><th>Nr.</th><th style="text-align:right">Wort</th><th>A</th><th>S</th><th>D</th><th>Ü</th><th>E6</th><th>R</th></tr>'
    for g in range(0, len(WORDS), 102):
        chunk = WORDS[g:g + 102]
        t1 = '<table class="tbl-c" style="font-size:8pt">%s%s</table>' % (hd, ''.join(row(w) for w in chunk[:51]))
        t2 = '<table class="tbl-c" style="font-size:8pt">%s%s</table>' % (hd, ''.join(row(w) for w in chunk[51:])) if len(chunk) > 51 else ''
        doc.add('<div class="cols2">%s%s</div>' % (t1, t2))
        if g + 102 < len(WORDS):
            doc.add('</div><div class="pgT brk">')
    doc.add('</div>')

def verse_index(doc):
    doc.add('<div class="pgT brk">' + doc.mk('T_V', 'Index der zitierten Qurʾān-Verse', 1))
    doc.add('<h2>Index der zitierten Qurʾān-Verse</h2><p class="sm">Alle Verse stammen aus den goldenen Kästen von Teil A. Das Wort im Vers wurde gegen den Verstext geprüft. Verse über %d Zeichen sind nur als Verweis abgedruckt.</p>' % QMAX)
    rows = []
    for w in WORDS:
        if not w['qk']: continue
        s, v = w['qk'].split(':')
        txt = quran_verse(w['qk'])['uthmani']
        rows.append('<tr style="break-inside:avoid"><td><b>%d</b></td><td class="ar" style="font-size:13pt;text-align:right">%s</td><td>%s %s:%s</td><td class="ar" style="font-size:13pt;text-align:right">%s</td><td class="sm">%s</td></tr>'
                    % (w['id'], w['ar'].split(' – ')[0], sura_name(s), s, v, w['qm'] or '', 'nur Verweis' if len(txt) > QMAX else 'Text abgedruckt'))
    doc.add('<table class="tbl-c"><tr><th>Nr.</th><th style="text-align:right">Lernwort</th><th>Sure Vers</th><th style="text-align:right">Wort im Vers</th><th>Abdruck</th></tr>%s</table></div>' % ''.join(rows))

# ------------------------------------------------------------------ Aufbau
def build_student():
    d = Doc('S')
    d.add(cover('S'))
    d.add(toc_page(d))
    intro_student(d)
    part_A(d)
    part_B(d)
    dictation_student(d)
    listening_student(d)
    write_student(d)
    grammar(d, False)
    review_student(d)
    html = ''.join(d.h)
    return d, html

def build_teacher():
    d = Doc('T')
    d.add(cover('T'))
    d.add(toc_page(d))
    intro_teacher(d)
    dict_teacher(d)
    listening_teacher(d)
    write_teacher(d)
    grammar(d, True)
    review_teacher(d)
    matrix_teacher(d)
    verse_index(d)
    return d, ''.join(d.h)

if __name__ == '__main__':
    for name, fn in (('schueler', build_student), ('lehrer', build_teacher)):
        d, html = fn()
        html = html.replace('@@TOCLIST@@', render_toc(d))
        import json
        json.dump(d.toc, open(os.path.join(OUT, name + '.toc.json'), 'w'), ensure_ascii=False)
        open(os.path.join(OUT, name + '.raw.html'), 'w', encoding='utf-8').write(page_html(html))
        print(name, len(html) // 1000, 'kB', len(d.toc), 'TOC')
