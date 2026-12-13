# -*- coding: utf-8 -*-
import re, json, os, glob, urllib.request, unicodedata
BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, '..', 'cache')

TASH = set('ًٌٍَُِّْٰٕٓٔ')
def strip_tashkeel(s):
    s = ''.join(c for c in s if c not in TASH and not ('ۖ' <= c <= 'ۭ') and c != 'ـ')
    return s
def norm(s):
    """Normalisierung fuer Vergleiche (ohne Tashkeel, Hamza/Alif vereinheitlicht)."""
    s = strip_tashkeel(s)
    for a in 'أإآٱ': s = s.replace(a, 'ا')
    s = s.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    return s

# ---------------------------------------------------------------- Vokabeln
def load_vocab():
    units = []
    for fn in sorted(glob.glob(os.path.join(BASE, 'vocab_*.txt'))):
        for line in open(fn, encoding='utf-8'):
            line = line.rstrip('\n')
            if not line.strip(): continue
            if line.startswith('## '):
                n, t = [x.strip() for x in line[3:].split('|')]
                units.append({'n': int(n), 'title': t, 'words': []})
                continue
            f = [x.strip() for x in line.split(' | ')]
            assert len(f) == 10, (len(f), line[:60])
            ar, de, root, expl, s1, s1d, s2, s2d, qk, qm = f
            head = ar.split(' – ')[0]
            w = dict(ar=ar, head=head, de=de, root=root, expl=expl,
                     s=[(s1, s1d), (s2, s2d)], qk=None if qk == '-' else qk,
                     qm=None if qm == '-' else qm, unit=units[-1]['n'])
            stem = norm(head)
            if stem.startswith('ال') and len(stem) > 4: stem = stem[2:]
            w['stem'] = stem
            units[-1]['words'].append(w)
    k = 0
    for u in units:
        for w in u['words']:
            k += 1; w['id'] = k
    return units

# ---------------------------------------------------------------- Saetze
def load_sections(fn):
    """## n | Titel  ->  Zeilen 'ar | de | (optional weitere Felder)'"""
    secs = []
    for line in open(os.path.join(BASE, fn), encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('//'): continue
        if line.startswith('## '):
            n, t = [x.strip() for x in line[3:].split('|', 1)]
            secs.append({'n': n, 'title': t, 'rows': []}); continue
        secs[-1]['rows'].append([x.strip() for x in line.split(' | ')])
    return secs

# ---------------------------------------------------------------- Quran
def api(path):
    url = 'https://api.quran.com/api/v4/' + path
    import subprocess
    out = subprocess.run(['curl', '-s', '-f', '-m', '60', url], capture_output=True)
    if out.returncode != 0: raise RuntimeError('curl %s' % out.returncode)
    return json.loads(out.stdout.decode('utf-8'))
def _fetch_chapter(ch, kind):
    import time
    fn = os.path.join(CACHE, 'c_%s_%s.json' % (kind, ch))
    if os.path.exists(fn): return json.load(open(fn, encoding='utf-8'))
    for attempt in range(6):
        try:
            d = api('quran/verses/%s?chapter_number=%s' % (kind, ch))['verses']
            m = {v['verse_key']: v['text_' + kind] for v in d}
            json.dump(m, open(fn, 'w', encoding='utf-8'), ensure_ascii=False)
            time.sleep(1.0)
            return m
        except Exception as e:
            time.sleep(8 * (attempt + 1))
    raise RuntimeError('Abruf fehlgeschlagen: %s %s' % (kind, ch))
def quran_verse(key):
    ch = key.split(':')[0]
    u = _fetch_chapter(ch, 'uthmani'); i = _fetch_chapter(ch, 'imlaei')
    return {'key': key, 'uthmani': u[key], 'imlaei': i[key]}
SURAS = ("Al-Fātiḥa|Al-Baqara|Āl ʿImrān|An-Nisāʾ|Al-Māʾida|Al-Anʿām|Al-Aʿrāf|Al-Anfāl|At-Tawba|Yūnus|Hūd|Yūsuf|Ar-Raʿd|Ibrāhīm|Al-Ḥijr|An-Naḥl|Al-Isrāʾ|Al-Kahf|Maryam|Ṭā-Hā|"
 "Al-Anbiyāʾ|Al-Ḥajj|Al-Muʾminūn|An-Nūr|Al-Furqān|Ash-Shuʿarāʾ|An-Naml|Al-Qaṣaṣ|Al-ʿAnkabūt|Ar-Rūm|Luqmān|As-Sajda|Al-Aḥzāb|Saba|Fāṭir|Yā-Sīn|Aṣ-Ṣāffāt|Ṣād|Az-Zumar|Ghāfir|"
 "Fuṣṣilat|Ash-Shūrā|Az-Zukhruf|Ad-Dukhān|Al-Jāthiya|Al-Aḥqāf|Muḥammad|Al-Fatḥ|Al-Ḥujurāt|Qāf|Adh-Dhāriyāt|Aṭ-Ṭūr|An-Najm|Al-Qamar|Ar-Raḥmān|Al-Wāqiʿa|Al-Ḥadīd|Al-Mujādila|"
 "Al-Ḥashr|Al-Mumtaḥana|Aṣ-Ṣaff|Al-Jumuʿa|Al-Munāfiqūn|At-Taghābun|Aṭ-Ṭalāq|At-Taḥrīm|Al-Mulk|Al-Qalam|Al-Ḥāqqa|Al-Maʿārij|Nūḥ|Al-Jinn|Al-Muzzammil|Al-Muddaththir|Al-Qiyāma|"
 "Al-Insān|Al-Mursalāt|An-Nabaʾ|An-Nāziʿāt|ʿAbasa|At-Takwīr|Al-Infiṭār|Al-Muṭaffifīn|Al-Inshiqāq|Al-Burūj|Aṭ-Ṭāriq|Al-Aʿlā|Al-Ghāshiya|Al-Fajr|Al-Balad|Ash-Shams|Al-Layl|"
 "Aḍ-Ḍuḥā|Ash-Sharḥ|At-Tīn|Al-ʿAlaq|Al-Qadr|Al-Bayyina|Az-Zalzala|Al-ʿĀdiyāt|Al-Qāriʿa|At-Takāthur|Al-ʿAṣr|Al-Humaza|Al-Fīl|Quraysh|Al-Māʿūn|Al-Kawthar|Al-Kāfirūn|An-Naṣr|"
 "Al-Masad|Al-Ikhlāṣ|Al-Falaq|An-Nās").split('|')
assert len(SURAS) == 114
def sura_name(n): return SURAS[int(n) - 1]

# ---------------------------------------------------------------- Lint
AR = set(chr(c) for c in range(0x0621, 0x064B))
DIAC = set('\u064B\u064C\u064D\u064E\u064F\u0650\u0652')
MARKS = set('\u0651\u064B\u064C\u064D\u064E\u064F\u0650\u0652\u0670\u0653\u0654\u0655')
def cluster_after(t, i):
    k = i + 1; out = ''
    while k < len(t) and t[k] in MARKS:
        out += t[k]; k += 1
    return out
def cluster_before_letter(t, i):
    k = i - 1; out = ''
    while k >= 0 and t[k] in MARKS:
        out += t[k]; k -= 1
    return out
def lint(text, where=''):
    probs = []
    t = text; n = len(t)
    for i, c in enumerate(t):
        if c not in AR or c == 'ـ': continue
        cl = cluster_after(t, i)
        if any(x in DIAC or x == '\u0670' for x in cl): continue
        if c in 'اآٱ': continue
        pv = cluster_before_letter(t, i)
        if c == 'ى' and ('\u064E' in pv or '\u064B' in pv): continue
        if c == 'و' and '\u064F' in pv and '\u0651' not in cl: continue
        if c == 'ي' and '\u0650' in pv and '\u0651' not in cl: continue
        if c == 'ل':
            m = i + 1 + len(cl)
            if m < n and t[m] in AR and '\u0651' in cluster_after(t, m): continue
        probs.append((where, t[max(0, i-8):i+4]))
    return probs
