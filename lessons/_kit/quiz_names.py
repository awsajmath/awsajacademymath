#!/usr/bin/env python3
"""Names every weekly quiz by what it tests (Tim, 25 Dec): "Week 4 quiz", then "Long division, and dividing by 2-digit numbers".

  /tmp/v/bin/python lessons/_kit/quiz_names.py             name every quiz (only what needs it is written)
  /tmp/v/bin/python lessons/_kit/quiz_names.py --check     exit 1 if a quiz has no name, or a page or list is not up to date
  /tmp/v/bin/python lessons/_kit/quiz_names.py FOLDER ...  only these folders (quiz-g5-standard)

The names are written by hand in assess/quiz_names.json, one for each set of lessons that a quiz asks new questions about, so
a name moves with its lessons when the pacing changes. A quiz with a new set of lessons has no name: it keeps its old line and is
listed here; add its name to the table and run this again.
The name goes in items.json (forms.<week>.topic), weekly-quizzes.json (topic, read by the website), the line under the title of
the quiz and its key (.html), and the same line of the saved PDFs. A PDF is not printed again: only that one line of text is
taken out and written new, in the page's own drawing (never pymupdf's redaction, which writes every word again and loses the white edge of clock numbers). Safe to run again. Needs pymupdf and fonttools for the PDFs.
After it, run publish.py --write: the website reads the quizzes from lessons/bundles/, so the Assign window keeps the old names until then."""
import glob, html as H, json, os, re, sys
from multiprocessing import Pool

B = os.path.dirname(os.path.abspath(__file__))
TESTS = os.path.abspath(os.path.join(B, '..', 'tests'))
FONTS = os.path.join(B, '..', 'player', 'fonts')
TABLE = os.path.join(B, 'assess', 'quiz_names.json')
QSUB = re.compile(r'(<div class="qsub">)(.*?)(</div>)', re.S)
SIZE, MAXW = 12.5, 535


def names():
    return json.load(open(TABLE, encoding='utf-8'))['names']


def key_of(d, form):
    return f"{d['quiz_of']} {d['grade']}: " + ', '.join(sorted({i['source_lesson']['slug'] for i in form['items'] if i['section'] == 'week'}))


def tail(d, form):
    return ' · review day' if d['quiz_of'] == 'pathway' else f" · calendar week {form['week']}"


def dump(x, p):
    with open(p, 'w', encoding='utf-8') as f: json.dump(x, f, ensure_ascii=False, indent=1)


def do_html(p, topic, end, write):
    t = open(p, encoding='utf-8').read()
    n = QSUB.sub(lambda m: f'{m.group(1)}<b style="color:#111">{H.escape(topic, quote=False)}</b>{end}{m.group(3)}', t)
    if n == t: return False
    if write: open(p, 'w', encoding='utf-8').write(n)
    return True


_F = {}
def fonts(chars):
    """Andika regular and bold as TrueType with only these letters, for pymupdf (a whole font adds 10 KB to every PDF)."""
    import io
    import pymupdf
    from fontTools import subset
    from fontTools.ttLib import TTFont
    out = {}
    for k, w in (('b', 700), ('r', 400)):
        c = ''.join(sorted(set(chars[k])))
        if (k, c) not in _F:
            f = TTFont(os.path.join(FONTS, f'andika-latin-{w}-normal.woff')); f.flavor = None
            miss = [x for x in c if ord(x) not in f.getBestCmap()]
            if miss: raise ValueError(f'not in the font: {miss}')
            S = subset.Subsetter(subset.Options(layout_features=[], hinting=False, notdef_outline=True)); S.populate(text=c); S.subset(f)
            o = io.BytesIO(); f.save(o); _F[k, c] = (o.getvalue(), pymupdf.Font(fontbuffer=o.getvalue()))
        out[k] = _F[k, c]
    return out


def qline(page):
    """the line under the quiz title: (its place, its text, the baseline)"""
    if page.rect.width > page.rect.height: return None                       # the teacher's notes of a key
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            if 74 < l['bbox'][1] < 80 and abs(l['spans'][0]['size'] - SIZE) < 2.6 and l['spans'][0]['font'].split('+')[-1].startswith('Andika'):
                return l['bbox'], ''.join(s['text'] for s in l['spans']), l['spans'][0]['origin'][1]
    return None


def cut(doc, page, text, memo):
    """take the line out of the page's drawing: the text commands that write exactly this line, and no others"""
    import sheet_lines as SL
    want = re.sub(r'\s+', '', text); fonts = {x[4]: SL.cmap(doc, x[0], memo) for x in page.get_fonts(full=True)}
    for xr in page.get_contents() + [x[0] for x in page.get_xobjects()]:
        s = doc.xref_stream(xr)
        for m in re.finditer(rb'\bBT\b.*?\bET\b', s, re.S):
            font, ops, got = None, [], ''
            for t in SL.TJ.finditer(m.group(0)):
                if t.group(1): font = t.group(1).decode('latin1'); continue
                body = t.group(2) if t.group(2) is not None else b'<' + t.group(3) + b'>'
                c = ''.join(fonts.get(font, {}).get(int(h[i:i + 4], 16), '') for h in re.findall(rb'<([0-9A-Fa-f]*)>', body) for i in range(0, len(h), 4))
                ops.append((got, c, t.start(), t.end())); got += re.sub(r'\s+', '', c)
            i = got.find(want)
            if i < 0: continue
            L = [o for o in ops if len(o[0]) >= i and len(o[0]) + len(re.sub(r'\s+', '', o[1])) <= i + len(want) and o[1].strip()]
            if ''.join(re.sub(r'\s+', '', o[1]) for o in L) != want: continue
            b = m.group(0)
            for o in reversed(L): b = b[:o[2]] + b'[] TJ' + b[o[3]:]
            doc.update_stream(xr, s[:m.start()] + b + s[m.end():]); return True
    return False


def do_pdf(job):
    p, topic, end, write = job
    import pymupdf
    want, doc, hit, memo = topic + end, pymupdf.open(p), 0, {}
    for page in doc:
        q = qline(page)
        if not q:
            if page.rect.width < page.rect.height: return p, 'no line under the title'
            continue
        if re.sub(r'\s+', '', q[1]) == re.sub(r'\s+', '', want): continue
        hit += 1
        if not write: continue
        F = fonts({'b': topic, 'r': end}); x0, y0, x1, y1 = q[0]
        if not cut(doc, page, q[1], memo): return p, 'the line under the title was not found in the page\'s drawing'
        w = F['b'][1].text_length(topic, SIZE) + F['r'][1].text_length(end, SIZE)
        s = SIZE * min(1, MAXW / w); w *= s / SIZE; x = (page.rect.width - w) / 2
        for k, t, c in (('b', topic, 0x11 / 255), ('r', end, 0x33 / 255)):
            page.insert_font(fontname='Qn' + k, fontbuffer=F[k][0])
            page.insert_text((x, q[2]), t, fontname='Qn' + k, fontsize=s, color=(c, c, c)); x += F[k][1].text_length(t, s)
    if hit and write:
        doc.save(p + '.tmp', garbage=3, deflate=True, use_objstms=1); doc.close(); os.replace(p + '.tmp', p)
    return p, 'changed' if hit else ''


def main(only=(), write=True, pool=True):
    N, none, ch, jobs, topics = names(), [], [], [], {}
    for jf in sorted(glob.glob(os.path.join(TESTS, 'quiz-*', 'items.json'))):
        slug = os.path.basename(os.path.dirname(jf))
        if only and slug not in only: continue
        d, new = json.load(open(jf, encoding='utf-8')), False
        for v in d['versions'].values():
            for w, f in v['forms'].items():
                t = N.get(key_of(d, f))
                if not t: none.append(f'{slug}/{w}: no name for "{key_of(d, f)}"'); continue
                topics[f['paper']] = t; end = tail(d, f)
                if f.get('topic') != t: f['topic'] = t; new = True
                for k in ('html', 'key_html'):
                    if do_html(os.path.join(TESTS, f[k]), t, end, write): ch.append(f[k])
                jobs += [(os.path.join(TESTS, f[k]), t, end, write) for k in ('paper', 'key')]
        if new:
            ch.append(f'{slug}/items.json')
            if write: dump(d, jf)
    wq = os.path.join(TESTS, 'weekly-quizzes.json'); W = json.load(open(wq, encoding='utf-8')); new = False
    for q in W['quizzes']:
        t = topics.get(q['files']['paper'].replace('lessons/tests/', ''))
        if t and q.get('topic') != t: q['topic'] = t; new = True
    if new:
        ch.append('weekly-quizzes.json')
        if write: dump(W, wq)
    if pool:
        with Pool() as P: R = P.map(do_pdf, jobs, 16)
    else: R = [do_pdf(j) for j in jobs]
    bad = [f'{os.path.relpath(p, TESTS)}: {r}' for p, r in R if r and r != 'changed']
    ch += [os.path.relpath(p, TESTS) for p, r in R if r == 'changed']
    return none + bad, ch


if __name__ == '__main__':
    check = '--check' in sys.argv
    bad, ch = main([a for a in sys.argv[1:] if not a.startswith('-')], not check)
    print(*bad, sep='\n')
    if check: print(*ch[:20], sep='\n')
    print(len(ch), 'files', 'to change' if check else 'changed', '·', len(bad), 'problems')
    sys.exit(1 if bad or (check and ch) else 0)
