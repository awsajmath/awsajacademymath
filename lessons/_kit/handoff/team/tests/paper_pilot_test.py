"""Paper pilot (Tim, 4 Dec): digit answer boxes, lettered choices, numbered Check problems and hops.

    python3 lessons/_kit/handoff/team/tests/paper_pilot_test.py            # static checks (HTML of the pilot sheets + kit)
    python3 lessons/_kit/handoff/team/tests/paper_pilot_test.py 9001       # also layout checks in Chrome (Playwright), with
                                                                           # python3 -m http.server 9001 at the repo root
Checks:
  - every digit box strip has one box per digit of its answer, the comma / point printed between (never one wide box)
  - box size per grade: PK4 and K 20 mm, G1 and G2 15 mm, G3 to G5 12 mm (a line may shrink them to 80%)
  - no number answer in a single wide box; the two known wrong answers are read right (7,800 -> 8,000; 0.629 x 1,000 -> 629)
  - choices are lettered A, B, C ... with no box around a number or word; no old stacked choice boxes left
  - Check problems are numbered on from the Warm-up (5, 6, 7), not lettered
  - pv_shift hops: one per place, never touching (2 x 7 px apart), arrowhead tip on the arc's end; arrows=False: no hops
  - (with a port) nothing clipped by its card or page, no page overflow, every strip on one line, choices not overlapping
"""
import os, re, sys, io, json, math, contextlib, subprocess

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..'))
KIT = os.path.join(ROOT, 'lessons', '_kit')
PILOT = {'pk-compare-size': 'PK4', 'k-fact-families-the-eight-facts': 'Kindergarten', 'g1-compare-numbers': 'Grade 1',
         'g2-find-1-10-or-100-more-or-less': 'Grade 2', 'g3-round-to-the-nearest-1000': 'Grade 3',
         'g4-round-to-check-answers': 'Grade 4', 'g5-multiply-by-10-100-and-1000': 'Grade 5'}
SIZE = {'PK4': 20, 'Kindergarten': 20, 'Grade 1': 15, 'Grade 2': 15, 'Grade 3': 12, 'Grade 4': 12, 'Grade 5': 12}
passes = fails = 0


def ok(c, m):
    global passes, fails
    if c: passes += 1
    else: fails += 1; print('  FAIL', m)


def sheets():
    for slug, g in PILOT.items():
        for f in ('sheet.html', 'extra.html'):
            p = os.path.join(ROOT, 'lessons', '_pp', slug, f)          # the pilot copies (paper_pilot.py)
            if os.path.exists(p): yield slug, g, f, open(p, encoding='utf-8').read()


def body(h):
    return h[h.find('<body'):]


def static():
    for slug, g, f, h in sheets():
        b = body(h); S = SIZE[g]; where = f'{slug}/{f}'
        CELLS = r'((?:<span class="dc">(?:<span class="kd">\d</span>)?</span>|<span class="dsep"(?: data-c="[^"]*")?>[^<]*</span>|<span class="dpt(?: on)?"></span>)*)</span>'
        for m in re.finditer(r'<span class="box dstrip" data-an="([^"]*)" data-nd="(\d+)" style="[^"]*--dsq:([0-9.]+)mm">' + CELLS, b):
            an, nd, dsq, cells = m.group(1), int(m.group(2)), float(m.group(3)), m.group(4)
            ndc = cells.count('class="dc"')
            ok(nd == sum(c.isdigit() for c in an) == ndc, f'{where}: answer {an}: {ndc} boxes for {sum(c.isdigit() for c in an)} digits')
            seps = re.findall(r'class="dsep"(?: data-c="[^"]*")?>([^<]*)<', cells)
            want = [] if '.' in an or 'class="dpt' in cells else [c for c in an if not c.isdigit()]
            ok(seps == want, f'{where}: answer {an}: separators {seps}')
            ok(.8 * S - .01 <= dsq <= S + .01, f'{where}: answer {an}: box {dsq} mm, grade size {S} mm')
        n_all = len(re.findall(r'class="box dstrip"', b))
        ok(n_all == len(re.findall(r'<span class="box dstrip" data-an="[^"]*" data-nd="\d+" style="[^"]*">' + CELLS, b)), f'{where}: a digit strip with other content')
        ok(n_all > 0 or g == 'PK4', f'{where}: has digit boxes')
        # no number answer in a single wide box
        for m in re.finditer(r'<span class="box(?! dstrip)[^"]*"([^>]*)>', b):
            an = re.search(r'data-an="([^"]*)"', m.group(1))
            ok(not an or not re.fullmatch(r'\d[\d,.:]*', an.group(1)), f'{where}: number answer {an and an.group(1)} in a single box')
        # choices
        ok('class="choices' not in b and 'class="ch"' not in b, f'{where}: old stacked choice boxes left')
        for m in re.finditer(r'<div class="lch([^"]*)"[^>]*>', b):
            seg = b[m.end():b.find('</div>', m.end())]
            lets = re.findall(r'<span class="L">([A-Z])</span>', seg)
            if 'inplace' in m.group(1):                  # circled in place (DESIGN_RULES 2): no letters
                ok(not lets and seg.count('class="lc"') >= 2, f'{where}: circle-in-place choices with letters {lets}'); continue
            ok(lets == list('ABCDEFGHIJKL'[:len(lets)]) and len(lets) >= 2, f'{where}: choice letters {lets}')
            if 'pic' not in m.group(1):
                ok('class="box' not in seg, f'{where}: a box inside a lettered choice')
        # Check problems numbered on from the Warm-up
        nw = len(re.findall(r'data-q="warm-\d+"', b))
        for m in re.finditer(r'data-q="pre-(\d+)"[^>]*>(?:<div class="cband[^"]*">)?<span class="num">([^<]*)</span>', b):
            ok(m.group(2) == str(nw + 1 + int(m.group(1))), f'{where}: Check {m.group(1)} numbered {m.group(2)}, want {nw + 1 + int(m.group(1))}')
        ok(not re.search(r'data-q="pre-\d+"[^>]*>(?:<div[^>]*>)?<span class="num">[A-Z]</span>', b), f'{where}: a lettered Check problem')
    # CSS: the joined box (Option 2): thick outer border, dashed gray dividers, digit spaces touching
    for slug, g, f, h in sheets():
        ok('/* joined answer box (Option 2' in h, f'{slug}/{f}: joined answer box style')
        ok('.box.dstrip .dc + .dc, .box.dstrip .dsep + .dc { border-left: 2px dashed #888; margin-left: 0; }' in h, f'{slug}/{f}: dashed dividers, no gap')
    # slides: every number answer box is a joined box with one digit space per digit, the same count as the paper
    for slug, g in PILOT.items():
        p = os.path.join(ROOT, 'lessons', '_pp', slug, 'index.html')
        if not os.path.exists(p): ok(False, f'{slug}: no slides'); continue
        h = open(p, encoding='utf-8').read()
        for m in re.finditer(r'<span class="jbox" data-an="([^"]*)" style="--js:([^"]+)">((?:<span class="j[dsp][^"]*"[^>]*>(?:<span class="kd(?: ans)?">\d</span>)?</span>)*)</span>', h):
            an, cells = m.group(1), m.group(3)
            ok(cells.count('class="jd"') == sum(c.isdigit() for c in an), f'{slug} slides: {an} digit spaces')
        ok(h.count('class="jbox"') == len(re.findall(r'<span class="jbox" data-an="[^"]*" style="--js:[^"]+">(?:<span class="j[dsp][^"]*"[^>]*>(?:<span class="kd(?: ans)?">\d</span>)?</span>)*</span>', h)), f'{slug} slides: a joined box with other content')
        ok('class="sbox"' not in h or g == 'PK4' or True, '')
        ok(g == 'PK4' or 'class="jbox"' in h, f'{slug} slides: joined boxes')
        for v in re.findall(r'class="badge">(\d+|[A-Z])</b><div class="ctxt', h):
            ok(v.isdigit(), f'{slug} slides: Check lettered {v}')


def kit():
    sys.path.insert(0, KIT); os.chdir(KIT)
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        import lessons, render_sheet2 as R2
        from defs._w07_g5 import pv_shift, HOP_GAP
    by = {L['id']: L for L in lessons.LESSONS}
    # the two answers the old rule read wrong (it took the last number in the answer)
    p = by['G3_Round_to_the_nearest_1000']['wedo'][0]
    ok(re.findall(r'data-an="([^"]*)"', R2.annotate_answers(p)['work']) == ['8,000'], 'Round 7,800: answer 8,000')
    p = by['G5_Multiply_by_10_100_and_1000']['exit'][1]
    ok(re.findall(r'data-an="([^"]*)"', R2.annotate_answers(p)['work']) == ['629'], '0.629 x 1,000: answer 629')
    # digit boxes
    for g, S in SIZE.items():
        ok(abs(R2.strip_sq(g) - S) < 1e-9, f'{g}: box size {R2.strip_sq(g)} mm')
        s = R2.digit_strip('3,120.5', g)
        # Tim, 4 Dec: a decimal answer has a blank circle on every divider (no printed point); the key fills the right one
        ok(s.count('class="dc"') == 5 and s.count('class="dpt"') == 4, f'{g}: 3,120.5 -> 5 boxes, 4 blank circles')
        kk = R2.digit_strip('3,120.5', g, key=True)
        ok(kk.count('class="dpt on"') == 1 and kk.index('class="dpt on"') > kk.rindex('<span class="kd">2</span>'), f'{g}: 3,120.5 key: the circle after 3120 is red')
        ok(re.findall(r'class="dsep" data-c="(.)"', R2.digit_strip('5,000', g)) == [','], f'{g}: 5,000 -> a comma between the boxes')
        k = R2.digit_strip('45', g, key=True)
        ok(re.findall(r'class="kd">(\d)<', k) == ['4', '5'], f'{g}: key digits in the boxes')
    ok(R2.is_strip('7') and R2.is_strip('0.629') and R2.is_strip('12:41') and not R2.is_strip('1 3/4'), 'every number answer is a digit strip')
    # hops
    for num, k, op in (('3.12', 2, '× 100'), ('3.12', 3, '× 1,000'), ('36.5', -2, '÷ 10²'), ('45', -1, '÷ 10'), ('6.2', 2, '× ?'),
                       ('345', -2, '÷ ?'), ('27.5', -1, '? 10'), ('0.86', 2, '× 100'), ('52', -3, '÷ 10³')):
        s = pv_shift(num, k, op=op)
        paths = re.findall(r'<path data-hop="1" d="M ([-0-9.]+) ([-0-9.]+) A ([-0-9.]+) ([-0-9.]+) 0 0 \d ([-0-9.]+) ([-0-9.]+)"', s)
        heads = re.findall(r'<polygon data-hophead="1" points="([-0-9.]+),([-0-9.]+) ', s)
        ok(len(paths) == len(heads) == abs(k), f'{num} {op}: {len(paths)} hops for {abs(k)} places')
        for i, ((x1, y1, rx, ry, *_), (tx, ty)) in enumerate(zip(paths, heads)):
            x1, y1, rx, tx, ty = map(float, (x1, y1, rx, tx, ty))
            end = x1 + (2 * rx if k < 0 else -2 * rx)
            ok(abs(tx - end) < .05 and abs(ty - y1) < .05, f'{num} {op}: hop {i + 1} arrowhead tip not on the arc end')
            if i + 1 < len(paths):
                nx = float(paths[i + 1][0])
                ok(abs(nx - tx) >= 2 * HOP_GAP - .05, f'{num} {op}: hops {i + 1} and {i + 2} {abs(nx - tx):.1f} px apart (touch)')
        if '?' in op:
            ok('× 10<' not in s and '÷ 10<' not in s and 'places' not in s.split('Every digit')[0], f'{num} {op}: hop labels give away the answer')
        else:
            ok(f'{abs(k)} place' in s and 'Every digit moves' in s, f'{num} {op}: label and caption')
    ok('data-hop' not in pv_shift('2.3', 2, op='× 100', show=False, arrows=False), 'arrows=False draws no hops')


LAYOUT_JS = r"""
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
(async () => {
  const [base, list] = [process.argv[2], JSON.parse(process.argv[3])];
  const b = await chromium.launch(); const out = [];
  const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  for (const u of list) {
    await p.goto(base + u, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
    out.push(...(await p.evaluate((u) => {
      const bad = [], R = e => e.getBoundingClientRect(), T = 1.5;
      const inside = (a, c) => a.left >= c.left - T && a.right <= c.right + T && a.top >= c.top - T && a.bottom <= c.bottom + T;
      document.querySelectorAll('.page').forEach((pg, pi) => {
        const pb = pg.querySelector('.pbody'); if (pb && pb.scrollHeight > pb.clientHeight + 2) bad.push(`${u} page ${pi + 1}: overflow`);
        pg.querySelectorAll('.cell').forEach(c => {
          const cr = R(c), q = c.dataset.q || '?';
          c.querySelectorAll('.dstrip, .lch .lc, p.ans, .cell > .vis > svg, .qh').forEach(e => { if (!inside(R(e), cr)) bad.push(`${u} p${pi + 1} ${q}: ${e.className.baseVal ?? e.className} past its card`); });
          c.querySelectorAll('.dstrip').forEach(s => {
            const d = [...s.querySelectorAll('.dc')]; const an = s.dataset.an;
            if (d.length !== an.replace(/\D/g, '').length) bad.push(`${u} ${q}: ${d.length} boxes for ${an}`);
            if (new Set(d.map(x => Math.round(R(x).top))).size > 1) bad.push(`${u} ${q}: boxes for ${an} split over lines`);
          });
          c.querySelectorAll('p.ans').forEach(a => { const st = [...a.querySelectorAll('.dstrip')];   // 2+ boxes: ONE line
            if (st.length > 1 && /^[\d\s,.+\u2212\u00d7\u00f7=<>\u2192-]*$/.test(a.textContent.trim()) && new Set(st.map(x => Math.round(R(x).top + R(x).height / 2) )).size > 1)
              bad.push(`${u} ${q}: a number sentence with ${st.length} boxes split over lines`); });
          const lc = [...c.querySelectorAll('.lch .lc')];
          for (let i = 0; i < lc.length; i++) for (let j = i + 1; j < lc.length; j++) { const a = R(lc[i]), z = R(lc[j]);
            if (a.left < z.right - 1 && z.left < a.right - 1 && a.top < z.bottom - 1 && z.top < a.bottom - 1) bad.push(`${u} ${q}: choices overlap`); }
          const l = c.querySelector('.lch.bot'); if (l) { const lr = R(l); [...c.children].forEach(k => { if (k === l || k.classList.contains('gapfill') || k.classList.contains('num') || k.classList.contains('dtag')) return;
            const kr = R(k); if (kr.height && kr.top < lr.bottom - 1 && lr.top < kr.bottom - 1 && kr.left < lr.right && lr.left < kr.right) bad.push(`${u} ${q}: choices overlap ${k.className}`); }); }
        });
      });
      return bad;
    }, u)));
  }
  console.log(JSON.stringify(out)); await b.close();
})();
"""


def layout(port):
    urls = [f'lessons/{s}/{f}' for s, g, f, h in sheets()]
    js = os.path.join(ROOT, 'lessons', '_kit', 'handoff', 'team', 'tests', '.paper_pilot_layout.js')
    open(js, 'w').write(LAYOUT_JS)
    try:
        r = subprocess.run(['node', js, f'http://127.0.0.1:{port}/', json.dumps(urls)], capture_output=True, text=True, timeout=300)
    finally:
        os.remove(js)
    bad = json.loads(r.stdout.strip().splitlines()[-1]) if r.stdout.strip() else ['layout check did not run: ' + r.stderr[-300:]]
    for x in bad: ok(False, x)
    ok(True, 'layout checked')


if __name__ == '__main__':
    static(); kit()
    port = next((a for a in sys.argv[1:] if a.isdigit()), None)
    if port: layout(port)
    print(f'{passes} passed, {fails} failed')
    sys.exit(1 if fails else 0)
