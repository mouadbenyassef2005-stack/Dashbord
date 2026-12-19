# -*- coding: utf-8 -*-
import os, re, subprocess, json, sys
BASE = os.path.dirname(os.path.abspath(__file__))
B = os.path.abspath(os.path.join(BASE, '..', 'build'))
OUTD = os.path.abspath(os.path.join(BASE, '..', 'output'))
os.makedirs(OUTD, exist_ok=True)

def pdf(inp, out):
    r = subprocess.run(['node', os.path.join(B, 'pdf.js'), inp, out], capture_output=True, text=True, cwd=B)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

def pages_of(out):
    txt = subprocess.run(['pdftotext', '-raw', out, '-'], capture_output=True, text=True).stdout
    pg = txt.split('\f')
    return pg

def run(name, final):
    raw = open(os.path.join(B, name + '.raw.html'), encoding='utf-8').read()
    p1 = re.sub(r'@@PG:[A-Za-z0-9_]+@@', '000', raw)
    open(os.path.join(B, name + '.p1.html'), 'w', encoding='utf-8').write(p1)
    out1 = os.path.join(B, name + '.p1.pdf')
    pdf(os.path.join(B, name + '.p1.html'), out1)
    pg = pages_of(out1)
    where = {}
    for i, t in enumerate(pg, 1):
        for m in re.findall(r'@@TOC:([A-Za-z0-9_]+)@@', t):
            where.setdefault(m, i)
    ids = set(re.findall(r'@@PG:([A-Za-z0-9_]+)@@', raw))
    missing = [i for i in ids if i not in where]
    if missing: print('fehlende Marker:', missing)
    p2 = re.sub(r'@@PG:([A-Za-z0-9_]+)@@', lambda m: str(where.get(m.group(1), '?')), raw)
    p2 = re.sub(r'@@TOC:[A-Za-z0-9_]+@@', '.', p2)
    open(os.path.join(B, name + '.html'), 'w', encoding='utf-8').write(p2)
    pdf(os.path.join(B, name + '.html'), final)
    n2 = len([x for x in pages_of(final) if x.strip()])
    print(name, 'Seiten pass1', len([x for x in pg if x.strip()]), 'final', n2)

if __name__ == '__main__':
    names = sys.argv[1:] or ['schueler', 'lehrer']
    for n in names:
        run(n, os.path.join(OUTD, {'schueler': 'Schuelerheft.pdf', 'lehrer': 'Lehrerheft.pdf'}[n]))
