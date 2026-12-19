# -*- coding: utf-8 -*-
import html, random, re
from common import *

def esc(s): return html.escape(s, quote=False)
def ar(s, cls=''): return '<span class="ar %s">%s</span>' % (cls, s)
def arb(s, cls=''): return '<div class="arb %s">%s</div>' % (cls, s)

PUNCT = '.،؟:!“”„"«»,;()'
def tokens(s):
    return [t for t in re.split(r'\s+', s.strip()) if t]
def clean_tok(t): return t.strip(PUNCT)

PRE = ['وال','فال','بال','كال','ولل','لل','وب','ول','وس','فس','فب','فل','وك','ال','و','ف','ب','ل','ك','س','']
SUF = ['ها','هم','هن','نا','كم','كن','تم','تن','ك','ه','ي','ت','ون','ين','ان','ات','وا','ا','ة','']
def forms(tok):
    t = norm(clean_tok(tok)); out = set()
    for p in PRE:
        if t.startswith(p):
            r = t[len(p):]
            for s in SUF:
                if s == '': out.add(r)
                elif r.endswith(s) and len(r) - len(s) >= 2: out.add(r[:-len(s)])
    return out

def word_stems(w):
    st = set()
    h = norm(w['head'])
    if h.startswith('ال') and len(h) > 3: h = h[2:]
    st.add(h)
    r = norm(w['root'].replace('-', '').replace(' ', ''))
    if len(r) >= 3 and r != '':
        st.add(r)
        if r[1] in 'وي': st.add(r[0] + r[2])
        if r[2] in 'وي': st.add(r[:2])
    if ' – ' in w['ar']:
        imp = norm(w['ar'].split(' – ')[1])
        if len(imp) > 3: st.add(imp[1:])
    return st

def match_word(w, tok):
    fs = forms(tok)
    for st in w['stems']:
        if len(st) < 3:
            if st in fs: return True
        else:
            for f in fs:
                if st in f and len(f) <= len(st) + 4: return True
    return False

def words_in(text, allwords):
    """IDs der Vokabeln, die in text vorkommen."""
    res = set()
    for t in tokens(text):
        for w in allwords:
            if match_word(w, t): res.add(w['id'])
    return res

def det_shuffle(items, seed):
    r = random.Random(seed); a = list(items)
    for _ in range(20):
        r.shuffle(a)
        if a != list(items): break
    return a

STARS = ['★', '★★', '★★★']
def level_of(i, n):  # i 1-basiert
    return 0 if i <= 4 else (1 if i <= 9 else 2)
