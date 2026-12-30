"""Answer keys for the lesson student sheet and Extra Practice (Tim, 17 Dec: "for all student sheets ... we need answer keys
and answer key links/printouts"; card: key page, print from the browser, no new PDFs).

Each lesson's sheet.html and extra.html gets, before </body>, one small block:
  <script type="application/json" id="aw-key">{"q": {data-q: answer}, "hw": homework paper json or "", "x": 1 if extra.html, "f": {data-q: what its boxes hold}}</script>
  <script src="../player/sheetkey.js"></script>
The page looks the same as before. Opened with ?key (sheet.html?key), lessons/player/sheetkey.js writes the answers in red,
marks it TEACHER ANSWER KEY and shows a bar: Print or save as PDF, Student sheet key, Extra Practice key, Homework key.

Each answer is compared with the lesson's slides (key_slides.py, 26 Dec): when the data has another problem than the paper, the
slide's answer is printed; when nobody has the paper's problem, or its digit boxes are made for other numbers, the page is
listed and both the write and --check end with 1. An answer worked out by hand goes in key_answers.json.
Answers come from the lesson data (lessons.py): data-q "warm-N" = render_html.warm4(L)[N], "pre-N" = L['prereq'][N],
"ido-N", "wedo-N", "youdo-N", "exit-N" = that list's item N (as render_sheet2 numbers them). "learn" has none.

  python3 add_keys.py            write every lesson (idempotent; run after render_site.py re-renders a lesson)
  python3 add_keys.py --check    exit 1 if any sheet/extra page has no key block, an out-of-date one, or an answer that is
                                 not its slide's, and if a lesson folder has no lesson in the data
  python3 add_keys.py <slug> ... only these lessons
"""
import glob, os, re, sys, json, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
SITE = os.path.abspath(os.path.join(B, '..'))
ROOT = os.path.abspath(os.path.join(SITE, '..'))
import key_slides as KS
BLOCK = re.compile(r'<!--aw-key-->.*?<!--/aw-key-->', re.S)


def plain(s):
    s = re.sub(r'<br\s*/?>', ' ', str(s or ''))
    s = re.sub(r'<(?=[\s\d(−;·,]|$)', '&lt;', s)          # a less than sign, not a tag: "79 < 80 · 100 > 93", "<; >"
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', H.unescape(s).replace('\u00a0', ' ')).strip()


def answers(L):
    """data-q -> (the data's answer, its problem's words, who is right in a Talk first)"""
    import render_html as RH
    lists = {'warm': RH.warm4(L), 'pre': L.get('prereq') or []}
    for k in ('ido', 'wedo', 'youdo', 'exit'): lists[k] = L.get(k) or []
    def get(q):
        m = re.match(r'([a-z]+)-(\d+)$', q)
        none = ('', [], '')
        if not m or m.group(1) not in lists: return none
        lst, i = lists[m.group(1)], int(m.group(2))
        if i >= len(lst) or not isinstance(lst[i], dict): return none
        it = lst[i]
        if 'a' not in it and isinstance(it.get('low'), dict): it = it['low']
        a = plain(it.get('a')); w = [KS.text(' '.join(str(it.get(f) or '') for f in ('q', 'prompt', 'work'))), KS.text(it.get('slide'))]
        talk = ''
        if it.get('talk'):                                # Talk first: who is right
            import talk_first as TF
            t = it['talk']; talk = f" · {TF.right_name(t['slug'], t, TF.words_of(t['slug']))} is right"
        return a, w, talk
    return get


FILLS = os.path.join(B, 'key_fills.json')                             # what goes in the boxes of each problem (key_fill/README.md)


def fills(page, get, F=[]):
    """the fills of a page whose answers are still the ones they were made for, and the problems whose answer changed since"""
    if not F: F.append(json.load(open(FILLS, encoding='utf-8')) if os.path.exists(FILLS) else {})
    P = F[0].get(page) or {}
    return {q: {k: v for k, v in d.items() if k != 'a'} for q, d in P.items() if get.get(q) == d['a']}, [q for q, d in P.items() if get.get(q) != d['a']]


def block(qs, get, hw, x, f=None):
    d = {'q': {q: get[q] for q in qs if get.get(q)}, 'hw': hw, 'x': x}
    if f: d['f'] = f
    j = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'<!--aw-key--><script type="application/json" id="aw-key">{j}</script><script src="../player/sheetkey.js"></script><!--/aw-key-->'


def main(argv):
    check = '--check' in argv
    only = [a for a in argv if not a.startswith('--')]
    from lessons import LESSONS
    from render_site import slug
    hwi = json.load(open(os.path.join(ROOT, 'home', 'hw_index.json'))).get('hw', {})
    bad, wrong, wrote, n, seen, old_fills = [], [], 0, 0, set(), []
    for L in LESSONS:
        s = slug(L)
        if only and s not in only: continue
        files = [os.path.join(SITE, s, f) for f in ('sheet.html', 'extra.html')]
        files = [f for f in files if os.path.exists(f)]
        if not files: continue
        seen.add(s); data = answers(L); S = KS.slides(open(os.path.join(SITE, s, 'index.html'), encoding='utf-8').read())
        for f in files:
            t = open(f, encoding='utf-8').read()
            P, get = KS.paper(t), {}
            for q, p in P.items():
                if q == 'learn': continue
                a, w, talk = data(q); where = f'{s}/{os.path.basename(f)[:-5]}/{q}'
                a, why = KS.answer(where, q, p, w, a, S)
                get[q] = a + talk if a else ''
                if why or not a: wrong.append(f"{where}: {why or 'no answer'}")
            qs = re.findall(r'data-q="([^"]+)"', t)
            fl, stale = fills(f'{s}/{os.path.basename(f)[:-5]}', get); old_fills += [f'{s}/{os.path.basename(f)[:-5]}/{q}' for q in stale]
            nb = block(qs, get, hwi.get(s, ''), 1 if os.path.exists(os.path.join(SITE, s, 'extra.html')) else 0, fl)
            old = BLOCK.search(t)
            if old and old.group(0) == nb: continue
            if check: bad.append(os.path.relpath(f, ROOT)); continue
            t = BLOCK.sub('', t)
            t = t.replace('</body>', nb + '</body>', 1) if '</body>' in t else t + nb
            open(f, 'w', encoding='utf-8').write(t); wrote += 1
        n += 1
    for s in sorted(os.listdir(SITE)):                                 # a folder that is not in the data keeps the answers it has; its fills are kept in step
        for f in glob.glob(os.path.join(SITE, s, '*.html')) if s not in seen and (not only or s in only) else []:
            t = open(f, encoding='utf-8').read(); old = BLOCK.search(t)
            if not old: continue
            d = json.loads(re.search(r'<script[^>]*>(.*?)</script>', old.group(0), re.S).group(1)); fl, stale = fills(f'{s}/{os.path.basename(f)[:-5]}', d['q'])
            nb = block(list(d['q']), d['q'], d['hw'], d['x'], fl)
            if old.group(0) == nb: continue
            if check: bad.append(os.path.relpath(f, ROOT)); continue
            open(f, 'w', encoding='utf-8').write(t.replace(old.group(0), nb, 1)); wrote += 1
    if not only:
        wrong += [f'{s}: no lesson in the data has this folder (FOLDERS in lessons.py)' for s in sorted(os.listdir(SITE))
                  if os.path.exists(os.path.join(SITE, s, 'sheet.html')) and s not in seen]
    for w in wrong: print('  ' + w)
    if wrong: print(f'answer keys: {len(wrong)} answers to look at; put the right answer in lessons/_kit/key_answers.json')
    if old_fills: print(f'answer keys: {len(old_fills)} problems have a new answer, so their boxes stay empty on the key and the red line says it, e.g. {old_fills[0]}: run key_fill/ again (README.md)')
    if check:
        print(f'answer keys: {len(bad)} pages out of date' + (f', e.g. {bad[0]}: run lessons/_kit/add_keys.py' if bad else ''))
        return 1 if bad or wrong else 0
    print(f'answer keys: {n} lessons, {wrote} pages written')
    return 1 if wrong else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
