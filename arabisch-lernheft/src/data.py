# -*- coding: utf-8 -*-
"""Laedt alle Inhalte und berechnet abgeleitete Uebungen (gemeinsam fuer Schueler- und Lehrerheft)."""
import re
from common import *
from lib import *
import grammar_data as GD

QMAX = 330

UNITS = load_vocab()
WORDS = [w for u in UNITS for w in u['words']]
for w in WORDS:
    w['stems'] = word_stems(w)
BYID = {w['id']: w for w in WORDS}

# ---- Saetze
CH = load_sections('sentences.txt')           # n, title, rows [ar, de]
for c in CH:
    c['n'] = int(c['n'])
SENT = {}                                      # (kap, nr) -> (ar, de)
for c in CH:
    for i, r in enumerate(c['rows'], 1):
        SENT[(c['n'], i)] = (r[0], r[1])

# ---- Diktate
DK = {s['n']: s for s in load_sections('dictation.txt')}
DICT = []                                      # (nr, stufe, ar, de, hint)
_k = 0
for key, stufe in (('1W', 'W'), ('1S', 1), ('2', 2), ('3', 3)):
    for r in DK[key]['rows']:
        _k += 1
        DICT.append(dict(nr=_k, stufe=stufe, ar=r[0], de=r[1], hint=r[2] if len(r) > 2 else ''))

# ---- Hoerverstehen
LIST = []
for line in open(os.path.join(BASE, 'listening.txt'), encoding='utf-8'):
    line = line.rstrip('\n')
    if not line.strip() or line.startswith('//'):
        continue
    f = [x.strip() for x in line.split(' | ')]
    kap, nr = [int(x) for x in f[0].split('.')]
    ar_, de_ = SENT[(kap, nr)]
    LIST.append(dict(nr=len(LIST) + 1, kap=kap, snr=nr, ar=ar_, de=de_, f1=f[1], f2=f[2], q=f[3], a=f[4]))

# ---- Uebersetzung DE->AR
TR = load_sections('translate.txt')
TRANS = []
for c in TR:
    for r in c['rows']:
        TRANS.append(dict(nr=len(TRANS) + 1, kap=int(c['n']), de=r[0], ar=r[1]))

# ---- Rechtschreibung
SPELL = []
for line in open(os.path.join(BASE, 'spelling.txt'), encoding='utf-8'):
    line = line.rstrip('\n')
    if not line.strip() or line.startswith('//'):
        continue
    f = [x.strip() for x in line.split(' | ')]
    m = re.search(r'\{([^>]*)>>([^}]*)\}', f[0])
    wrong, right = m.group(1), m.group(2)
    SPELL.append(dict(nr=len(SPELL) + 1, wrong=wrong, right=right,
                      pre=f[0][:m.start()], post=f[0][m.end():], de=f[1], rule=f[2] if len(f) > 2 else ''))

# ---------------------------------------------------------------- Hilfen
def hl_tokens(text, words):
    """Markiert Token, die zu einer der Vokabeln passen."""
    out = []
    for t in tokens(text):
        if any(match_word(w, t) for w in words):
            out.append('<mark class="vw">%s</mark>' % esc(t))
        else:
            out.append(esc(t))
    return ' '.join(out)

def stripped_head(w):
    h = w['head']
    if h.startswith('ال'):
        h = h[2:]
        if h[:1] == 'ْ':
            h = h[1:]
    return h

# Luecken-Uebung: Sätze 6 und 9 je Kapitel
def gap_items():
    items = []
    for c in CH:
        uw = UNITS[c['n'] - 1]['words']
        for snr in (6, 9):
            ar_, de_ = SENT[(c['n'], snr)]
            toks = tokens(ar_)
            best, bl = None, -1
            for i, t in enumerate(toks):
                sc = (3 if any(match_word(w, t) for w in uw) else 0) + len(norm(clean_tok(t))) * 0.1
                if sc > bl:
                    best, bl = i, sc
            tk = toks[best]
            core = clean_tok(tk)
            tail = tk[len(tk.rstrip(PUNCT)):] if tk != tk.rstrip(PUNCT) else ''
            items.append(dict(nr=len(items) + 1, kap=c['n'], snr=snr, toks=toks, gap=best, core=core,
                              tail=tail, de=de_, ar=ar_))
    return items
GAP = gap_items()

# Woerter ordnen: Saetze 5 und 10 je Kapitel
def scr_items():
    items = []
    for c in CH:
        for snr in (5, 10):
            ar_, de_ = SENT[(c['n'], snr)]
            toks = [t.strip(PUNCT) if i == len(tokens(ar_)) - 1 else t for i, t in enumerate(tokens(ar_))]
            toks = [clean_tok(t) for t in tokens(ar_)]
            sh = det_shuffle(toks, 100 + c['n'] * 10 + snr)
            items.append(dict(nr=len(items) + 1, kap=c['n'], snr=snr, ar=ar_, de=de_, chips=sh))
    return items
SCR = scr_items()

# Buchstaben -> Wort
def letter_items():
    items = []
    for w in WORDS:
        if w['id'] % 6 != 0: continue
        h = stripped_head(w)
        if ' ' in h: continue
        letters = [c for c in strip_tashkeel(h) if c in AR]
        if not (3 <= len(letters) <= 7): continue
        sh = det_shuffle(letters, 700 + w['id'])
        items.append(dict(nr=len(items) + 1, w=w, solved=h, letters=sh))
    return items[:24]
LET = letter_items()

# Hoerverstehen: Optionen & Wortbank
def build_listening():
    for it in LIST:
        opts = det_shuffle([it['de'], it['f1'], it['f2']], 500 + it['nr'])
        it['opts'] = opts
        it['ok'] = 'ABC'[opts.index(it['de'])]
        toks = [clean_tok(t) for t in tokens(it['ar'])]
        cand = sorted(range(len(toks)), key=lambda i: (-len(norm(toks[i])), i))
        pick = sorted(cand[:3])
        right = [toks[i] for i in pick]
        others = []
        for (k, n), (a2, d2) in SENT.items():
            if k == it['kap'] and (k, n) != (it['kap'], it['snr']):
                for t in tokens(a2):
                    t = clean_tok(t)
                    if norm(t) not in [norm(x) for x in toks] and norm(t) not in [norm(x) for x in others] and len(norm(t)) >= 3:
                        others.append(t)
        wrong = det_shuffle(others, 900 + it['nr'])[:3]
        it['right'] = right
        it['bank'] = det_shuffle(right + wrong, 300 + it['nr'])
build_listening()

# ---------------------------------------------------------------- Abdeckung
def covered(texts):
    ids = {}
    for t in texts:
        for i in words_in(t, WORDS):
            ids[i] = ids.get(i, 0) + 1
    return ids
COV_S = covered([r[0] for c in CH for r in c['rows']])
COV_D = covered([d['ar'] for d in DICT])
COV_T = covered([t['ar'] for t in TRANS])
COV_E = covered([g['ar'] for g in GAP] + [s['ar'] for s in SCR] + [l['ar'] for l in LIST]
                + [s['pre'] + s['right'] + s['post'] for s in SPELL])

if __name__ == '__main__':
    print(len(WORDS), 'Woerter;', len(SENT), 'Saetze;', len(DICT), 'Diktate;', len(LIST), 'Hoer;', len(TRANS), 'Uebers;',
          len(SPELL), 'Spell;', len(GAP), len(SCR), len(LET))
    z = [w for w in WORDS if COV_S.get(w['id'], 0) == 0]
    print('ohne Satz:', len(z), [w['head'] for w in z])
    print('S<2:', len([w for w in WORDS if COV_S.get(w['id'], 0) < 2]))
    print('ohne Diktat:', len([w for w in WORDS if COV_D.get(w['id'], 0) == 0]))
    print('ohne Uebers:', len([w for w in WORDS if COV_T.get(w['id'], 0) == 0]))
    print('ohne E:', len([w for w in WORDS if COV_E.get(w['id'], 0) == 0]))
