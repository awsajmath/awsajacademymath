"""Answer keys for the lesson student sheet and Extra Practice (Tim, 17 Dec: "for all student sheets ... we need answer keys
and answer key links/printouts"; card: key page, print from the browser, no new PDFs).

Each lesson's sheet.html and extra.html gets, before </body>, one small block:
  <script type="application/json" id="aw-key">{"q": {data-q: answer}, "hw": homework paper json or "", "x": 1 if extra.html}</script>
  <script src="../player/sheetkey.js"></script>
The page looks the same as before. Opened with ?key (sheet.html?key), lessons/player/sheetkey.js writes the answers in red,
marks it TEACHER ANSWER KEY and shows a bar: Print or save as PDF, Student sheet key, Extra Practice key, Homework key.

Answers come from the lesson data (lessons.py): data-q "warm-N" = render_html.warm4(L)[N], "pre-N" = L['prereq'][N],
"ido-N", "wedo-N", "youdo-N", "exit-N" = that list's item N (as render_sheet2 numbers them). "learn" has none.

  python3 add_keys.py            write every lesson (idempotent; run after render_site.py re-renders a lesson)
  python3 add_keys.py --check    exit 1 if any sheet/extra page has no key block or an out-of-date one
  python3 add_keys.py <slug> ... only these lessons
"""
import os, re, sys, json, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
SITE = os.path.abspath(os.path.join(B, '..'))
ROOT = os.path.abspath(os.path.join(SITE, '..'))
BLOCK = re.compile(r'<!--aw-key-->.*?<!--/aw-key-->', re.S)


def plain(s):
    s = re.sub(r'<br\s*/?>', ' ', str(s or ''))
    s = re.sub(r'<(?=[\s\d(−;·,]|$)', '&lt;', s)          # a less than sign, not a tag: "79 < 80 · 100 > 93", "<; >"
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', H.unescape(s).replace('\u00a0', ' ')).strip()


def answers(L):
    import render_html as RH
    lists = {'warm': RH.warm4(L), 'pre': L.get('prereq') or []}
    for k in ('ido', 'wedo', 'youdo', 'exit'): lists[k] = L.get(k) or []
    def get(q):
        m = re.match(r'([a-z]+)-(\d+)$', q)
        if not m or m.group(1) not in lists: return ''
        lst, i = lists[m.group(1)], int(m.group(2))
        if i >= len(lst) or not isinstance(lst[i], dict): return ''
        it = lst[i]
        if 'a' not in it and isinstance(it.get('low'), dict): it = it['low']
        a = plain(it.get('a'))
        if it.get('talk'):                                # Talk first: who is right
            import talk_first as TF
            t = it['talk']; a += f" · {TF.right_name(t['slug'], t, TF.words_of(t['slug']))} is right"
        return a
    return get


def block(qs, get, hw, x):
    d = {'q': {q: get(q) for q in qs if get(q)}, 'hw': hw, 'x': x}
    j = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'<!--aw-key--><script type="application/json" id="aw-key">{j}</script><script src="../player/sheetkey.js"></script><!--/aw-key-->'


def main(argv):
    check = '--check' in argv
    only = [a for a in argv if not a.startswith('--')]
    from lessons import LESSONS
    from render_site import slug
    hwi = json.load(open(os.path.join(ROOT, 'home', 'hw_index.json'))).get('hw', {})
    bad, wrote, n = [], 0, 0
    for L in LESSONS:
        s = slug(L)
        if only and s not in only: continue
        files = [os.path.join(SITE, s, f) for f in ('sheet.html', 'extra.html')]
        files = [f for f in files if os.path.exists(f)]
        if not files: continue
        get = answers(L)
        for f in files:
            t = open(f, encoding='utf-8').read()
            qs = re.findall(r'data-q="([^"]+)"', t)
            nb = block(qs, get, hwi.get(s, ''), 1 if os.path.exists(os.path.join(SITE, s, 'extra.html')) else 0)
            old = BLOCK.search(t)
            if old and old.group(0) == nb: continue
            if check: bad.append(os.path.relpath(f, ROOT)); continue
            t = BLOCK.sub('', t)
            t = t.replace('</body>', nb + '</body>', 1) if '</body>' in t else t + nb
            open(f, 'w', encoding='utf-8').write(t); wrote += 1
        n += 1
    if check:
        print(f'answer keys: {len(bad)} pages out of date' + (f', e.g. {bad[0]}: run lessons/_kit/add_keys.py' if bad else ''))
        return 1 if bad else 0
    print(f'answer keys: {n} lessons, {wrote} pages written')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
