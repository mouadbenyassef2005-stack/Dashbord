import sys, concurrent.futures as cf
from common import *
units = load_vocab()
keys = sorted({w['qk'] for u in units for w in u['words'] if w['qk']})
print(len(keys), 'verschiedene Verse')
def get(k):
    try: return k, quran_verse(k)
    except Exception as e: return k, str(e)
res = dict(get(k) for k in keys)

bad = 0
for u in units:
    for w in u['words']:
        if not w['qk']: continue
        v = res[w['qk']]
        if isinstance(v, str): print('FEHLER', w['id'], w['qk'], v); bad += 1; continue
        ok = norm(w['qm']) in norm(v['imlaei'])
        L = len(v['uthmani'])
        if not ok:
            bad += 1
            print('KEIN TREFFER W%d %s qm=%s | %s' % (w['id'], w['qk'], w['qm'], v['imlaei'][:120]))
        elif L > 330:
            print('lang(%d) W%d %s' % (L, w['id'], w['qk']))
print('Problemfaelle:', bad)
