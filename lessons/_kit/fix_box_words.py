#!/usr/bin/env python3
"""Answer boxes that are not a plain number sentence: >, < and = boxes, minus signs, fractions and mixed numbers, names and
words, and boxes that kept another problem's number (Tim's thread, 22 Dec; handoff/box-sums/STATUS.md).
box_words.tsv is the list: lesson, words of the question, the boxes before, the boxes now. A slide shows the word, the sign or
the fraction in one wide red box (answer_box_words.wbox); a printed page gets one plain empty box, as wide as it needs.
    python3 lessons/_kit/fix_box_words.py            # fix the slides, sheets and Extra Practice pages
    python3 lessons/_kit/fix_box_words.py --check    # exit 1 if a listed box still holds the old answer
    /tmp/v/bin/python lessons/_kit/fix_box_words.py --pdf   # and print the changed pages again (weasyprint 70.0)"""
import glob, html as H, json, os, re, sys
B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import fix_box_sums as F
LESSONS = os.path.join(B, '..')
NUM = re.compile(r'\d[\d,]*(?:\.\d+)?$|-\d+$')
MIXED = re.compile(r'(?:(\d+) )?(\d+)/(\d+)$')
PLAIN = ('<span class="sbox" style="display:inline-block;width:1.9em;height:1.2em;border:4px solid #111;'
         'border-radius:8px;vertical-align:middle;margin:0 .12em;background:#fff"></span>')


def rows(name='box_words.tsv'):
    out = []
    for l in open(os.path.join(B, name), encoding='utf-8'):
        if l.strip() and not l.startswith('#'):
            s, q, old, new = l.rstrip('\n').split('\t') if name == 'box_words.tsv' else ['', *l.rstrip('\n').split('\t')]
            out.append((s, q if q.startswith('@') else '=' + norm(q[1:]) if q.startswith('=') else norm(q), old, new.split('|')))
    return out


def norm(s):
    s = re.sub(r'[.,](?!\d)|(?<!\d)[.,]', ' ', H.unescape(s).lower())              # a fraction 3/4 reads "3 4" on a page
    return ' ' + re.sub(r'[^a-z0-9+−×÷.,%°-]+', ' ', s).strip() + ' '


def wide(an, b):
    """the slide's box with a word, a sign or a fraction in it."""
    m = MIXED.match(an); e = H.escape(an, quote=False)
    if m:
        w, n, d = m.groups()
        body = (f'<span class="mixw">{w}</span>' if w else '') + f'<span class="sfrac" style="font-size:.72em"><span class="fn">{n}</span><span class="fd">{d}</span></span>'
        size, width = .62, .55 + .36 * len(w or '') + .28 * max(len(n), len(d))
    elif an in '<>=+−×÷':
        body, size, width = e, .72, 1
    else:
        body, size = e, .62 if len(an) < 9 else .52
        width = max(1.2, round(len(an) * size * .62 + .5, 2))
    st = re.search(r'style="[^"]*"', b).group(0)
    cls = 'kd ans' if '"kd ans"' in b else 'kd'                                # an answers slide shows its boxes at once
    return (f'<span class="jbox" data-an="{H.escape(an)}" {st}><span class="jd" style="width:calc(var(--js) * {width:.2f})">'
            f'<span class="{cls}" style="font-size:calc(var(--js) * {size});white-space:nowrap">{body}</span></span></span>')


def blank(an, b):
    """the printed page's plain box: one square for a sign, wider for a word."""
    lab = f' data-an="{H.escape(an)}"' if an else ''
    hw = re.search(r'height:([0-9.]+)mm;width:([0-9.]+)mm', b)
    if not hw: return re.sub(r' data-an="[^"]*"', lab, b)                 # one plain box already, sized by the page
    h, w = map(float, hw.groups())
    w = h if an in ('<', '>', '=', '+', '−', '×', '÷') else max(w, h * min(4, max(1.6, len(an) * .33)))
    return f'<span class="box"{lab} style="width:{w:.2f}mm;height:{h:.2f}mm"></span>'


def draw(an, b, grade):
    slide = 'jbox' in b
    if not an: return PLAIN if slide else blank('', b)
    if NUM.match(an) and (slide or an[0] != '-'): return F.swap(b, an, grade)
    if slide and re.match(r'\d+:\d\d$', an): return F.swap(b, an, grade)
    return wide(an, b) if slide else blank(an, b)


def answer(h, a, z, keys, q):
    """the answer the page gives for the problem at h[a:z]: the slide's answer line, the answers list or the sheet's key."""
    m = re.search(r'<div class="answer[^>]*>(.*?)</div>|<span class="a">(.*?)</span></li>', h[a:z], re.S)
    t = (m.group(1) or m.group(2) or '') if m else str(keys.get(q.group(1), '')) if q else ''
    return re.sub(r'^\s*Answer:', '', re.sub(r'<[^>]+>', ' ', re.sub(r'(\d)</span>\s*<span class="dp">\.</span>\s*(\d)', r'\1.\2', t)))


def fix_page(h, slug, part, table):
    import answer_boxes as AB, render_html as RH
    m = re.match(r'(pk|k|g[1-5])-', slug); grade = AB.GRADE_OF.get(m.group(1)) if m else None
    if grade: RH.GRADE = grade
    done, slides = [], part == 'index'
    mine = [r for r in table if slug.startswith(r[0])]
    keys = json.loads((re.search(r'id="aw-key">(.*?)</script>', h) or [0, '{}'])[1]).get('q', {})
    for a, z in reversed(F.cells(h, slides)):
        c = h[a:z]
        bs = [m for m in F.BOX.finditer(F.SVG.sub(lambda m: ' ' * len(m.group(0)), c)) if F.val(m.group(0))]
        if not bs: continue
        old, w = '|'.join(H.unescape(F.val(m.group(0))) for m in bs), norm(F.words(c))
        q = re.match(r'<div data-q="([^"]*)"', c)
        ans = norm(answer(h, a, z, keys, q))
        hit = next((r for r in mine if r[2] == old and len(r[3]) == len(bs) and
                    (r[1] == f'@{part}:{q.group(1) if q else ""}' if r[1][0] == '@' else
                     ans.startswith(r[1][1:]) if r[1][0] == '=' else r[1] in w)), None)
        if not hit: continue
        for m, an in reversed(list(zip(bs, hit[3]))):
            if H.unescape(F.val(m.group(0))) != an:
                c = c[:m.start()] + draw(an, m.group(0), grade) + c[m.end():]
        done.append((hit, old, w[-90:], ans, q.group(1) if q else ''))
        h = h[:a] + c + h[z:]
    return h, done


# ---------- quizzes, unit tests, domain exams and step checks: the key, its blank page and the online answer ----------
ANY = re.compile(r'<span (?:data-an="[^"]*" )?class="box(?: [^"]*)?"[^>]*>(?:<span class="kan">.*?</span>|(?:<span class="d[^"]*"[^>]*>(?:<span class="kd[^"]*"[^>]*>[^<]*</span>|[^<]*)</span>)*)</span>')


def boxes(c):
    return list(ANY.finditer(F.SVG.sub(lambda m: ' ' * len(m.group(0)), c)))


def test_box(an, b, grade, key):
    """a test's box for the answer an, filled on the key and empty on the student's page."""
    if NUM.match(an) and 'dstrip' in b and an[0] != '-':
        b = F.swap(b if key else re.sub(r'<span class="dc"></span>', '<span class="dc"><span class="kd"></span></span>', b), an, grade)
        return b if key else re.sub(r'<span class="kd">[^<]*</span>', '', b)
    fill = f'<span class="kan">{H.escape(an, quote=False)}</span>' if key else ''
    if 'dstrip' not in b:                                                  # a plain box already: wider for a long answer
        st = re.search(r'style="width:max\(([\d.]+)em', b)
        if st and len(an) * .62 + .4 > float(st.group(1)): b = b.replace(st.group(0), f'style="width:max({len(an) * .62 + .4:.2f}em')
        b = re.sub(r'data-an="[^"]*"', f'data-an="{H.escape(an)}"', b)
        return re.match(r'<span [^>]*>', b).group(0) + fill + '</span>'
    h, w = map(float, re.search(r'height:([0-9.]+)mm;width:([0-9.]+)mm', b).groups())
    w = h if an in '<>=+−' else max(w, h * min(5.5, max(1.6, len(an) * .36)))
    em = f'max({w:.2f}mm, {len(an) * .6 + .5:.2f}em)' if len(an) > 1 else f'{w:.2f}mm'      # as wide as the word at the line's own size
    return f'<span class="box" style="width:{em};height:{h:.2f}mm">{fill}</span>'


def fix_tests(write=True, only='*'):
    """only: one test folder (fix_test_keys.fix_built passes the one just built)."""
    import answer_boxes as AB
    table, used, changed = rows('box_words_tests.tsv'), set(), []
    for kf in sorted(glob.glob(os.path.join(LESSONS, 'tests', only, '*-key.html'))):
        d, form = os.path.basename(os.path.dirname(kf)), os.path.basename(kf)[:-9]
        h = open(kf, encoding='utf-8').read(); hits = {}
        m = re.search(r'<body class="[^"]*\b(pk|k|g[1-5])\b', h); grade = AB.GRADE_OF.get(m.group(1)) if m else None
        for a, z in reversed(F.cells(h, False)):
            c = re.split(r'<div class="(?:pfoot|knotes|phead)|<style', h[a:z])[0]; q = re.match(r'<div data-q="([^"]*)"', c)
            bs = boxes(c); vals = [H.unescape(F.val(m.group(0))) for m in bs]; old = '|'.join(v for v in vals if v)
            if not q or not old: continue
            w = norm(F.words(c)); hit = next((r for r in table if r[2] == old and (r[1] == f'@{d}/{form}:{q.group(1)}' if r[1][0] == '@' else r[1] in w)), None)
            if not hit: continue
            it = iter(hit[3]); new = [next(it) if v else '' for v in vals]
            hits[q.group(1)] = (old, new, vals, w); used.add(id(hit))
            for m, v, n in reversed(list(zip(bs, vals, new))):
                if n and n != v: c = c[:m.start()] + test_box(n, m.group(0), grade, True) + c[m.end():]
            h = h[:a] + c + h[a + len(re.split(r'<div class="(?:pfoot|knotes|phead)|<style', h[a:z])[0]):]
        if not hits: continue
        bf = kf.replace('-key.html', '.html'); g = open(bf, encoding='utf-8').read()
        for a, z in reversed(F.cells(g, False)):
            q = re.match(r'<div data-q="([^"]*)"', g[a:z])
            if not q or q.group(1) not in hits: continue
            old, new, vals, _ = hits[q.group(1)]; c = g[a:z]; bs = boxes(c)[:len(vals)]
            if len(bs) != len(vals): raise ValueError(f'{bf} {q.group(1)}: {len(bs)} boxes, the key has {len(vals)}')
            for m, v, n in reversed(list(zip(bs, vals, new))):
                if n and n != v: c = c[:m.start()] + test_box(n, m.group(0), grade, False) + c[m.end():]
            g = g[:a] + c + g[z:]
        jf = os.path.join(LESSONS, 'tests', d, 'items.json'); s = open(jf, encoding='utf-8').read(); J = json.loads(s); n = 0
        for q, (old, new, vals, w) in hits.items():
            ans = '; '.join(x for x in new if x); os_ = items(J, form, int(q.split('-')[1]) + 1, w, new)
            if '-v' in sys.argv: print(f'{d}/{form} {q} [{old}] -> [{"|".join(new)}] ‖', *([f'{o["id"]} {o.get("answer_full")} ‖ online {o.get("answer")!r} -> {ans!r}' for o in os_] or ['no online item']))
            for o in os_:
                if 'Type 1 if right' not in str(o.get('form_prompt')) and o['answer'] != ans:
                    o['answer'] = ans; o['accept'] = accept(new); n += 1
        for p, t in ((kf, h), (bf, g)):
            if write: open(p, 'w', encoding='utf-8').write(t)
            changed.append(os.path.relpath(p, F.ROOT))
        if n and write:
            m = re.match(r'\{\n( +)', s)
            open(jf, 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=len(m.group(1)) if m else None, separators=None if m or '": ' in s[:200] else (',', ':')) + ('\n' if s.endswith('\n') else ''))
    if '-v' in sys.argv:
        for r in table:
            if id(r) not in used: print('UNUSED', r)
    print(f'{len(changed)} test pages')
    return changed


def accept(new):
    """the typed answers that count as right."""
    new = [x for x in new if x]; ans = '; '.join(new); out = [ans]
    if len(new) > 1: out.append(', '.join(new))
    m = re.match(r'(\d+) × (\(.*\))$', ans)
    if m: out += [f'{m[1]} x {m[2]}', f'{m[2]} × {m[1]}', f'{m[2]} x {m[1]}'] + [f'{m[1]}{m[2]}']
    if ans.startswith('subtract '): out += ['− ' + ans[9:], '-' + ans[9:], '- ' + ans[9:], 'take away ' + ans[9:]]
    if ans == '1 1/5': out.append('6/5')
    if ans == '1 1/8': out.append('9/8')
    return out


def items(o, form, n, w, new):
    """the online items of a question: the one with its number, or those with its words (a test's Part 1 is counted on its own)."""
    L, abc = [], lambda t: ' '.join(re.findall('[a-z]+', t))                       # (a fraction is typed in more than one way)
    def walk(o):
        if isinstance(o, dict):
            if 'answer' in o and abc(norm(str(o.get('prompt')))) in abc(w): L.append(o)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(o)
    nums = lambda t: set(re.findall(r'\d\d+', t))
    fits = lambda o: not set(new) & set('<>=') or nums(w) <= nums(str(o.get('answer_full')))
    mine = [o for o in L if re.search(rf'[-_]{re.escape(form)}-', str(o.get('id')))]
    one = [o for o in mine if str(o['id']).endswith(f'-{n}')] or (mine if len(mine) == 1 and fits(mine[0]) else [])
    return one or [o for o in L if '-part1-' in str(o['id']) and (len(L) == 1 and not set(new) & set('<>=') or fits(o))]


def main(write=True, only=()):
    """only: lesson slugs to look at (render_site.py passes the lesson it just rendered); empty = every lesson."""
    table, used, changed, n = rows(), set(), [], 0
    for f in sorted(glob.glob(os.path.join(LESSONS, '*', '*.html'))):
        part = os.path.basename(f)[:-5]; slug = os.path.basename(os.path.dirname(f))
        if part not in ('index', 'sheet', 'extra') or only and slug not in only: continue
        if not any(slug.startswith(r[0]) for r in table): continue
        h = open(f, encoding='utf-8').read(); g, done = fix_page(h, slug, part, table)
        if not done: continue
        n += len(done); changed.append(os.path.relpath(f, F.ROOT))
        key = json.loads((re.search(r'id="aw-key">(.*?)</script>', h) or [0, '{}'])[1]).get('q', {})
        for r, old, w, a, q in done:
            used.add(id(r))
            if '-v' in sys.argv: print(f'{part[0]} {slug[:30]} {q} [{old}] -> [{"|".join(r[3])}] ‖ {(a or key.get(q, ""))[:80]} | {w}')
        if write: open(f, 'w', encoding='utf-8').write(g)
    if '-v' in sys.argv:
        for r in table:
            if id(r) not in used: print('UNUSED', r)
    print(f'{n} problems, {len(changed)} pages')
    return changed


if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if main(False) + fix_tests(False) else 0)
    ch = main() + fix_tests()
    if '--pdf' in sys.argv: F.reprint([f for f in ch if not f.endswith('index.html')])
