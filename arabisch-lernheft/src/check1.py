import sys
from common import *
units = load_vocab()
tot = sum(len(u['words']) for u in units)
print('Einheiten', len(units), 'Woerter', tot, [len(u['words']) for u in units])
probs = []
for u in units:
    for w in u['words']:
        for k in ('ar',):
            probs += lint(w[k], 'W%d head' % w['id'])
        for a, d in w['s']:
            probs += lint(a, 'W%d s' % w['id'])
        if w['qm']: probs += lint(w['qm'], 'W%d qm' % w['id'])
for p in probs: print('LINT', p)
print('lint:', len(probs))
