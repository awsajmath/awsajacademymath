"""Students say scripts (Tim, 11 Dec, D0-2): one two-line script per problem, the key idea and then the answer.
It replaces the problem's ELL frame (Guide D "ELL access") and the old "Students say" line. On slides it shows in the
blue Students say strip, in the PDF view as a card in the Guide panel (lessons/player/stems.js, guide3.js).

Script form (house words, US spelling, no em dashes; see handoff/teacher-wording/STUDENTS_SAY_GUIDE.md):
    19 is 1 ten and 9 ones. The *ten stays*. | 9 − 4 = [5], so 19 − 4 = [15].
  " | " splits the idea line from the answer line; *word* is the key word (bold); [x] is an answer (a blank until
  Show answer).

Data: lessons/_kit/students_say/<slug>.json  {"slug": ..., "scripts": {"<key>": "<script>", ...}}
A key names one problem: the same problem on two slides (a warm-up and its answers slide) has one key.

    python3 lessons/_kit/students_say.py dump <slug> [...]    the problems of a lesson, one JSON line each, for writers
    python3 lessons/_kit/students_say.py apply [<slug> ...]   write the scripts into the lessons (all with a data file)
    python3 lessons/_kit/students_say.py check [<slug> ...]   every problem has a script; form checks
"""
import glob, hashlib, html, json, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(KIT, '..', '..')
DATA = os.path.join(KIT, 'students_say')
DEC = json.JSONDecoder()
BLOCK = re.compile(r'<div class="gq">')


def field(t, name):
    """(start, end, value) of a window.LESSON field in the page"""
    i = t.find('"%s":' % name)
    if i < 0: return None
    j = i + len(name) + 3
    while t[j] == ' ': j += 1
    v, end = DEC.raw_decode(t[j:])
    return j, j + end, v


def load(slug):
    p = os.path.join(ROOT, 'lessons', slug, 'index.html')
    t = open(p, encoding='utf-8').read()
    j, e, v = field(t, 'guideSlides')
    return p, t, j, e - j, v


def plain(h): return html.unescape(re.sub(r'<[^>]+>', ' ', h)).replace(' ', ' ').strip()


def sections(b):
    return {m.group(1): plain(m.group(2)) for m in re.finditer(r'<h4>(.*?)</h4>(.*?)(?=<h4>|<details|$)', b, re.S)}


def blocks(s):
    """(start, end, html) of each problem in a slide note"""
    idx = [m.start() for m in BLOCK.finditer(s)]
    if not idx: return [(0, len(s), s)] if 'ELL access' in s else []      # a one-problem note (guideProblems html)
    return [(a, b, s[a:b]) for a, b in zip(idx, idx[1:] + [len(s)])]


def key(b):
    """the problem's own note (its Introduce, How to do it and Teaching point): the same in guideSlides and guideProblems"""
    sec = sections(b)
    src = '|'.join([sec.get('Introduce', ''), sec.get('How to do it', ''), sec.get('Teaching point', '')])
    return hashlib.sha1(src.encode()).hexdigest()[:10]


def problems(slug):
    _, _, _, _, gs = load(slug)
    try: g3 = {e['n']: e for e in json.load(open(os.path.join(ROOT, 'lessons', 'guide3', slug + '.json')))['slides']}
    except Exception: g3 = {}
    out = {}
    for n, s in enumerate(gs, 1):
        if not s: continue
        for _, _, b in blocks(s):
            k = key(b); sec = sections(b); head = re.search(r'<div class="gqh">(.*?)</div>', b)
            if k in out: out[k]['slides'].append(n); continue
            lf = g3.get(n, {}).get('look_for') or {}
            out[k] = {'key': k, 'slides': [n], 'label': plain(head.group(1)) if head else '',
                      'intro': sec.get('Introduce', ''), 'point': sec.get('Teaching point', ''), 'how': sec.get('How to do it', ''),
                      'ell': sec.get('ELL access', ''), 'tier': sec.get('Tier 2-3 access', ''), 'students_say': sec.get('Students say', ''),
                      'slide_answer': lf.get('right', ''), 'say': g3.get(n, {}).get('say', '')}
    return list(out.values())


def form_errors(sc):
    e = []
    if sc.count('|') != 1: e.append('needs one " | " (idea | answer)')
    if not re.search(r'\[[^\]]+\]', sc.split('|')[-1]): e.append('answer line has no [answer]')
    if '___' in sc: e.append('no blanks: write the answer in [ ]')
    if '—' in sc: e.append('em dash')
    if re.search(r'\b(swap|regroup|minus|colour|centre|metre|litre)\b', sc, re.I): e.append('house word / US spelling')
    if len(sc.replace('*', '').replace('[', '').replace(']', '')) > 175: e.append('too long (175 characters)')
    # Class echo (Tim, 11 Dec): the teacher says a chunk, the class echoes it, so each chunk is short; " / " splits a line
    for line in sc.split('|'):
        chunks = re.split(r'\s+/\s+', line.strip())
        # the last chunk may be the problem's whole sum after the steps ("7 + 6 = [13]."; Tim, 27 Dec: the line finishes with the full answer)
        whole = 2 if re.match(r'= \[[^\]]+\]\.?$', chunks[-1]) or len(chunks) > 4 else 1
        if len(chunks) > 3 + (whole if '=' in chunks[-1] else 0): e.append('more than 3 echo chunks on a line')
        for c in chunks:
            n = len(re.findall(r"[A-Za-z]+(?:'[a-z]+)?|\d+(?:[.,/]\d+)*|[+−×÷=<>]", re.sub(r'[*\[\]]', '', c)))
            if n > 7: e.append(f'echo chunk too long ({n} words, max 7): {c.strip()}')
    return e


def write_blocks(s, sc):
    """the problem blocks of one note with their scripts written in; (new note, blocks changed)"""
    parts, last, done = [], 0, 0
    for a, b, blk in blocks(s):
        k = key(blk)
        if sc.get(k):
            q = html.escape(sc[k], quote=False)
            flat = html.escape(re.sub(r'\s+/\s+', ' ', re.sub(r'[*\[\]]', '', sc[k])).replace(' | ', ' '), quote=False)

            def ell(m):
                old = plain(m.group(2))
                if old.startswith('Students say:'):   # written before: keep the teacher tip after the script
                    t = old.rsplit('”', 1)[-1].strip() if '”' in old else ''
                    tip = ' ' + html.escape(t, quote=False) if t else ''
                else:
                    tip = '' if re.search(r'[“"]', old) else ' ' + html.escape(old, quote=False)   # a teacher tip with no frame stays
                return f'{m.group(1)}<p>Students say: “{q}”{tip}</p>'
            blk2 = re.sub(r'(<h4>ELL access</h4>)<p>(.*?)</p>', ell, blk, count=1, flags=re.S)
            blk2 = re.sub(r'(<h4>Students say</h4>)<p>(.*?)</p>', lambda m: f'{m.group(1)}<p>“{flat}”</p>', blk2, count=1, flags=re.S)
            done += blk2 != blk; blk = blk2
        parts.append(s[last:a]); parts.append(blk); last = b
    parts.append(s[last:])
    return ''.join(parts), done


def apply(slug, write=True):
    f = os.path.join(DATA, slug + '.json')
    if not os.path.exists(f): return 0, 0
    sc = json.load(open(f, encoding='utf-8'))['scripts']
    p = os.path.join(ROOT, 'lessons', slug, 'index.html'); t = open(p, encoding='utf-8').read()
    done = 0
    # the slide notes (slides) and the problem notes (the PDF view): both carry the ELL line
    for name in ('guideProblems', 'guideSlides'):
        fl = field(t, name)
        if not fl: continue
        j, e, v = fl
        if isinstance(v, list): nv = [write_blocks(x, sc) if isinstance(x, str) else (x, 0) for x in v]; done += sum(d for _, d in nv); nv = [x for x, _ in nv]
        else:
            nv = {}
            for k, o in v.items():
                o = dict(o)
                if isinstance(o.get('html'), str): o['html'], d = write_blocks(o['html'], sc); done += d
                nv[k] = o
        if nv != v: t = t[:j] + json.dumps(nv, ensure_ascii=False) + t[e:]
    if write: open(p, 'w', encoding='utf-8').write(t)
    return done, len(problems(slug))


def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return
    cmd, slugs = a[0], a[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(DATA, '*.json')))
    if cmd == 'dump':
        for s in slugs:
            for pr in problems(s): print(json.dumps(pr, ensure_ascii=False))
    elif cmd == 'apply':
        for s in slugs: d, n = apply(s); print(f'{s}: {d} problem blocks written ({n} problems)')
    elif cmd == 'check':
        bad = 0
        for s in slugs:
            f = os.path.join(DATA, s + '.json'); sc = json.load(open(f))['scripts'] if os.path.exists(f) else {}
            for pr in problems(s):
                v = sc.get(pr['key'])
                errs = form_errors(v) if v else ['no script']
                if errs: bad += 1; print(f"{s} {pr['key']} s{pr['slides'][0]} {pr['label']}: {'; '.join(errs)}")
        print('problems with a fault:', bad); sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
