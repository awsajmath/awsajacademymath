"""Layout check for student sheets: tests each sheet against the design rules in lessons/README.md ("Design rules").

    python3 check_layout.py [IDS...] [--all] [-j N] [--json out.json] [--pdf OUT_DIR]

With no ids it checks the 7 sample lessons. --all checks every lesson in lessons.py. Exit code 1 on any FAIL.
Each sheet is laid out exactly as render_sheet_weasy.build_pdf does it (that function is called as it is; this file
only keeps the last WeasyPrint document it renders) and every rule is measured on the real boxes, in mm.
Numbers (ANS_H, SQ_GRID) are read from render_sheet2 at run time, so changes there are picked up.

Rules checked (rule name in the report):
  overflow    content past the page or the page body; a planned page that broke in two
  pages       page caps: PK4 2, K 4, G1 to G5 5 (main sheet)
  exit        exit ticket on the last page, in the bottom half, at most half a page, cut line above it,
              practice on the rest of that page
  box-size    answer boxes at least 0.75 x the grade's ANS_H (WARN under 0.9)
  box-shape   answer boxes at least 1.5 x as wide as tall (landscape, FAIL); over 4.5 x (WARN)
  num-size    digits beside boxes: cap height vs box height (WARN under 0.5 or over 1.15)
  center      answer lines and pictures centered in their cell (left and right gaps within 3 mm)
  split       a problem across pages; a sequence (one answer unit) on two lines; an answer line wider than its cell
  space       a page (not the last) whose content ends more than 25% above the bottom; cells over 70% empty with
              no grid or work space (WARN)
  grid        grid paper runs to the sides of its cell (2 mm each side); G4 and G5 squares 8 mm
  text        em dash, banned words, US coin names, UK spellings
  selfcheck   "I can do this." and "I need more practice."
  link        every problem cell has a data-q that matches LESSON.guideProblems (its teacher wording and tools)
  calc        Tim Q3: bare calculations are option A cells (grid edge to edge, at most 35% of the cell not grid,
              squares by grade, large type, no answer box)
  box-fit     a lone answer box is wide enough for its answer (WARN)
  pages       also: the Extra Practice PDF is at most 2 pages
  text        also: money words ($, ¢, cent, dollar, US coin names) FAIL (Qatari money only)
"""
import os, re, sys, json, time
B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)

SAMPLES = ['PK_1_more', 'K_Count_from_50_to_100', 'G1_Count_on_to_120', 'G2_The_3_times_table',
           'G3_Understand_improper_fractions', 'G4_Multiples', 'G5_Solve_multi_step_problems']
PAGE_CAP = {'PK4': 2, 'Kindergarten': 4}           # every other grade: 5
EXTRA_CAP = 2                                      # Extra Practice PDF: at most 2 pages (every grade)
PAGE_W, PAGE_H = 210.0, 297.0
CAP_RATIO = 0.725                                  # Andika cap height / font size (digits are cap height)
CALC_LINE = re.compile(r'^\s*\(?\s*[\d.,]+(?:\s*[+\u2212\-×÷]\s*\(?[\d.,]+\)?)+\s*=\s*□\s*$')
SECTION = {'warm': 'Warm-up', 'pre': 'Check', 'learn': 'Learn', 'ido': 'I Do', 'wedo': 'We Do', 'youdo': 'You Do',
           'exit': 'Exit'}


# ---------------------------------------------------------------- helpers
LINE = {}                                          # id(leaf box) -> id(its line box)
PARENT = {}                                        # id(element) -> parent element (the box tree has no getparent)
def _cls(el):
    return set((el.get('class') or '').split()) if el is not None else set()


def _label(q, cell=None):
    """data-q -> 'You Do 3', 'Check B', 'Warm-up 2★★'."""
    if not q: return ''
    if q == 'warm':
        num = ''
        side = ''
        if cell is not None:
            n = next((c for c in cell.iter() if 'num' in _cls(c)), None)
            num = ''.join(n.itertext()).strip() if n is not None else ''
            par = PARENT.get(id(cell))
            if par is not None:
                kids = [c for c in par if 'cell' in _cls(c)]
                side = '★' * (kids.index(cell) + 1) if cell in kids else ''
        return f'Warm-up {num}{side}'.strip()
    sec, _, i = q.partition('-')
    name = SECTION.get(sec, sec)
    if not i.isdigit(): return name
    return f'{name} {chr(65 + int(i))}' if sec == 'pre' else f'{name} {int(i) + 1}'


class Sheet:
    """Index of the laid-out document: every box by element, with page, ancestors, mm helpers."""
    def __init__(self, RW, doc):
        self.RW, self.mm = RW, RW.PX_PER_MM
        self.pages = []                       # per page: dict page box, pbody box, list of (box, anc)
        self.byel = {}                        # id(el) -> [(page, box, anc)]
        self.els = {}
        PARENT.clear(); LINE.clear()
        for pi, pg in enumerate(doc.pages):
            allb = []
            page = pbody = None
            for b, anc in RW._walk(pg._page_box):
                el = getattr(b, 'element', None)
                if el is None or not hasattr(b, 'border_height'): continue
                c = _cls(el)
                if page is None and 'page' in c: page = b
                if pbody is None and 'pbody' in c: pbody = b
                allb.append((b, anc))
                self.byel.setdefault(id(el), []).append((pi, b, anc))
                if anc: PARENT[id(el)] = anc[-1]
                self.els[id(el)] = el
            self.pages.append({'page': page, 'pbody': pbody, 'boxes': allb})

    def y0(self, pi):
        p = self.pages[pi]['page']
        return p.border_box_y() if p is not None else 0

    def x(self, b): return b.border_box_x() / self.mm
    def w(self, b): return b.border_width() / self.mm
    def h(self, b): return b.border_height() / self.mm
    def top(self, pi, b): return (b.border_box_y() - self.y0(pi)) / self.mm
    def bot(self, pi, b): return self.top(pi, b) + self.h(b)

    def content(self, b):
        """content box (x0, x1) in mm."""
        return b.content_box_x() / self.mm, (b.content_box_x() + b.width) / self.mm

    def cell_of(self, anc, el=None):
        chain = list(anc) + ([el] if el is not None else [])
        for a in reversed(chain):
            if 'cell' in _cls(a) or 'remember' in _cls(a): return a
        return None

    def label(self, anc, el=None):
        chain = list(anc) + ([el] if el is not None else [])
        for a in reversed(chain):
            q = a.get('data-q')
            if q: return _label(q, a)
        for a in reversed(chain):
            c = _cls(a)
            if 'exitblk' in c: return 'Exit ticket'
            if 'p1' in c: return 'Page 1'
        return ''

    def first(self, el):
        v = self.byel.get(id(el))
        return v[0] if v else (None, None, None)

    def leaves(self, box):
        """Ink boxes inside box: text runs, inline blocks (answer boxes), pictures. (x0, x1, y0, y1) in px."""
        out = []
        def rec(b, line):
            t = type(b).__name__
            if t == 'LineBox': line = b
            if t == 'TextBox':
                if (getattr(b, 'text', '') or '').strip(): out.append(b); LINE[id(b)] = id(line)
                return
            if t in ('InlineBlockBox',) or 'Replaced' in t:
                out.append(b); LINE[id(b)] = id(line); return
            for c in getattr(b, 'children', None) or []: rec(c, line)
        rec(box, None)
        return out


# ---------------------------------------------------------------- the checks
def check_sheet(L, RW, R2, doc, rep, html, extra=False):
    G = L.get('grade', '')
    S = Sheet(RW, doc)
    F = []
    def add(level, pi, label, rule, msg):
        F.append({'level': level, 'page': (pi + 1) if pi is not None else 0, 'label': label, 'rule': rule, 'msg': msg})
    npages = len(doc.pages)

    # ---- overflow
    for p in rep.get('overflow') or []:
        add('FAIL', p - 1, '', 'overflow', 'content runs past the page body (renderer report)')
    for pi, P in enumerate(S.pages):
        pb = P['pbody']
        if pb is None: continue
        bx0, bx1 = S.x(pb), S.x(pb) + S.w(pb)
        bbot = S.bot(pi, pb)
        seen = set()
        for b, anc in P['boxes']:
            if pb.element not in anc: continue
            el = b.element
            c = _cls(el)
            if not ({'cell', 'blk', 'remember'} & c): continue
            lab = S.label(anc, el)
            bottom = (S.RW._bottom(b) - S.y0(pi)) / S.mm
            if bottom > bbot + 1 and (lab, 'v') not in seen:
                seen.add((lab, 'v'))
                add('FAIL', pi, lab, 'overflow', f'{"problem" if "cell" in c else "block"} ends {bottom - bbot:.1f} mm below the page body')
            if S.x(b) + S.w(b) > bx1 + 1 or S.x(b) < bx0 - 1:
                if (lab, 'h') not in seen:
                    seen.add((lab, 'h')); add('FAIL', pi, lab, 'overflow', 'problem runs past the side of the page')

    # ---- page caps
    cap = RW.page_cap(L) if hasattr(RW, 'page_cap') else PAGE_CAP.get(G, 5)
    if not extra and npages > cap:
        add('FAIL', None, '', 'pages', f'{npages} pages, cap for {G} is {cap} (move the rest to Extra Practice)')

    # ---- exit ticket
    ex = [(pi, b, anc) for pi, P in enumerate(S.pages) for b, anc in P['boxes'] if 'exitblk' in _cls(b.element)]
    if extra:
        txt = ' '.join(b.text for P in S.pages for b, _ in P['boxes'] if type(b).__name__ == 'TextBox')
        if 'Extra Practice' not in txt: add('WARN', 0, '', 'exit', 'Extra Practice sheet does not say "Extra Practice"')
    elif not ex:
        add('FAIL', None, 'Exit ticket', 'exit', 'no exit ticket found')
    else:
        pages_ex = sorted({pi for pi, _, _ in ex})
        pi, b, anc = ex[0]
        if len(pages_ex) > 1: add('FAIL', pi, 'Exit ticket', 'exit', f'exit ticket split over pages {pages_ex}')
        if pi != npages - 1: add('FAIL', pi, 'Exit ticket', 'exit', f'exit ticket on page {pi + 1}, not the last page ({npages})')
        top, hh = S.top(pi, b), S.h(b)
        # ink height: from the cut line to the bottom of the self-check (the block may be stretched to fill the page)
        ink = [x for x in S.pages[pi]['boxes'] if b.element in x[1] and ({'cut', 'selfcheck'} & _cls(x[0].element) or 'cell' in _cls(x[0].element))]
        if hh > PAGE_H / 2 + 0.5:
            add('FAIL', pi, 'Exit ticket', 'exit', f'exit ticket is {hh:.0f} mm tall, more than half a page ({PAGE_H / 2:.1f} mm)')
        if top < PAGE_H / 2 - 1 and G != 'PK4':          # PK4 (2 pages): the exit keeps its own height
            add('FAIL', pi, 'Exit ticket', 'exit', f'exit ticket starts {top:.0f} mm from the top, not in the bottom half (from {PAGE_H / 2:.1f} mm)')
        cut = [x for x in ink if 'cut' in _cls(x[0].element)]
        bar = [x for x in S.pages[pi]['boxes'] if b.element in x[1] and 'sec-exit' in _cls(x[0].element)]
        cells = [x for x in ink if 'cell' in _cls(x[0].element)]
        if not cut: add('FAIL', pi, 'Exit ticket', 'exit', 'no cut line')
        else:
            cb = S.bot(pi, cut[0][0])
            first = min([S.top(pi, x[0]) for x in bar + cells] or [cb])
            if cb > first + 0.5: add('FAIL', pi, 'Exit ticket', 'exit', 'cut line is not above the exit ticket')
        # the other half of that page is practice
        prac = [x for x in S.pages[pi]['boxes'] if (x[0].element.get('data-q') or '').split('-')[0] in ('youdo', 'wedo', 'ido')]
        if not prac:
            add('WARN', pi, 'Exit ticket', 'exit', 'no practice problems above the exit ticket on its page')

    # ---- answer boxes, number size
    H_ = R2.ANS_H.get(G)
    box_seen = {}
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            if 'box' not in _cls(el) or el.tag != 'span': continue
            if type(b).__name__ == 'LineBox': continue
            h, w = S.h(b), S.w(b)
            if h < 1 or w < 1: continue
            lab = S.label(anc, el)
            if 'dstrip' in _cls(el):         # request 10: a digit strip, one square per digit (9 mm G3-5, 11 mm K-2 at least)
                sq = R2.CH_MM.get(G, 9)
                if h < sq - .3: add('FAIL', pi, lab, 'box-size', f'digit strip squares {h:.1f} mm, want at least {sq} mm')
                continue
            key = (pi, lab)
            box_seen.setdefault(key, []).append((h, w))
    for (pi, lab), hw in box_seen.items():
        if H_:
            hmin = min(h for h, _ in hw)
            if hmin < .9 * H_:          # Tim, Q4: boxes are tall, at least the grade's box height
                add('FAIL', pi, lab, 'box-size', f'answer box {hmin:.1f} mm tall, needs at least {.9 * H_:.1f} (0.9 x {H_} mm); {len(hw)} box(es)')
            elif hmin < .98 * H_:
                add('WARN', pi, lab, 'box-size', f'answer box {hmin:.1f} mm tall, under the grade box height {H_} mm')
        # Tim (Q4 change): landscape boxes like a picture frame, width at least 1.5 x height (PASS at 1.5 or more)
        narrow = [(h, w) for h, w in hw if w < 1.5 * h - .3]
        if narrow:
            h, w = min(narrow, key=lambda t: t[1] / t[0])
            add('FAIL', pi, lab, 'box-shape', f'answer box {w:.0f} x {h:.0f} mm is only {w / h:.2f} x as wide as tall (want 1.5 or more)')
        wide = [(h, w) for h, w in hw if w > 4.5 * h]
        if wide:
            h, w = max(wide, key=lambda t: t[1] / t[0])
            add('WARN', pi, lab, 'box-shape', f'answer box {w:.0f} x {h:.0f} mm is {w / h:.1f} x wider than tall (over 4.5)')
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            if 'ans' not in _cls(el) or el.tag != 'p' or type(b).__name__ == 'LineBox': continue
            if S.first(el)[1] is not b: continue
            # numbers inside a sentence stay the sentence's size (teacher): only bare number sentences are measured
            leaves = [x for x in S.leaves(b) if not any(({'wd', 'sw'} & _cls(q)) for q in S.byel.get(id(getattr(x, 'element', None)), [(0, 0, ())])[0][2] + ((getattr(x, 'element', None),) if getattr(x, 'element', None) is not None else ()))]
            boxes = [S.h(x) for x in leaves if 'box' in _cls(getattr(x, 'element', None))]
            nums = [x.style['font_size'] / S.mm for x in leaves if type(x).__name__ == 'TextBox'
                    and re.search(r'(?<![A-Za-z\d])\d[\d,.]*(?![A-Za-z\d])', x.text or '')]   # numbers, not "3s" or "5th"
            if not boxes or not nums: continue
            boxes.sort(); bh = boxes[len(boxes) // 2]
            r = CAP_RATIO * min(nums) / bh
            lab = S.label(anc, el)
            if r < .47: add('FAIL', pi, lab, 'num-size', f'digits {CAP_RATIO * min(nums):.1f} mm tall beside {bh:.1f} mm boxes (ratio {r:.2f}, want 0.5 or more)')
            elif r > 1.15: add('WARN', pi, lab, 'num-size', f'digits {CAP_RATIO * min(nums):.1f} mm tall beside {bh:.1f} mm boxes (ratio {r:.2f}): boxes too small')

    # ---- centering: answer lines and pictures
    def ref_box(anc, el):
        """the box an answer line or picture should be centered in: .pwork / .mleft (multi-step problem beside its work grid) / .vis of a wide problem, else the cell."""
        chain = list(anc)
        for a in reversed(chain):
            c = _cls(a)
            if 'gwrap' in c: return None, None
            if 'mleft' in c: return a, 'part'                 # a multi-step cell: the problem part on its own
            if 'pwork' in c or ('vis' in c and 'pw' in _cls(PARENT.get(id(a)))): return a, 'part'
            if 'mleft' in c: return a, 'part'                  # multi-step cell: center in the problem column beside the grid
            if 'cell' in c: return a, 'cell'
            if 'remember' in c: return None, None
        return None, None
    cen_seen = set()
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            c = _cls(el)
            is_ans = 'ans' in c and el.tag == 'p'
            is_pic = (el.tag == 'img' or str(el.tag).endswith('svg')) and 'Replaced' in type(b).__name__
            if not (is_ans or is_pic) or type(b).__name__ == 'LineBox': continue
            if is_pic and any('ans' in _cls(a) or 'box' in _cls(a) for a in anc): continue
            ref, kind = ref_box(anc, el)
            if ref is None: continue
            rbs = [x[1] for x in S.byel.get(id(ref), []) if x[0] == pi]
            if not rbs: continue
            c0, c1 = S.content(rbs[0])
            lab = S.label(anc, el)
            if is_ans:
                rows = []                                       # printed lines: leaves whose heights overlap
                for x in sorted(S.leaves(b), key=lambda x: x.border_box_y()):
                    y0, y1 = x.border_box_y(), x.border_box_y() + x.border_height()
                    seg = (S.x(x), S.x(x) + S.w(x))
                    r = next((r for r in rows if y0 < r[1] - .3 * (y1 - y0) and y1 > r[0]), None)
                    if r: r[0], r[1] = min(r[0], y0), max(r[1], y1); r[2].append(seg)
                    else: rows.append([y0, y1, [seg]])
                worst = None
                for _, _, segs in rows:
                    l, r = min(s[0] for s in segs) - c0, c1 - max(s[1] for s in segs)
                    if worst is None or abs(l - r) > abs(worst[0] - worst[1]): worst = (l, r)
                if worst and abs(worst[0] - worst[1]) > 3 and (pi, lab, 'a') not in cen_seen:
                    cen_seen.add((pi, lab, 'a'))
                    add('FAIL', pi, lab, 'center', f'answer line off center: {worst[0]:.1f} mm left, {worst[1]:.1f} mm right')
            else:
                l, r = S.x(b) - c0, c1 - (S.x(b) + S.w(b))
                # pictures side by side in one cell: judge the row they make together
                row = [x for x, a in P['boxes'] if x is not b and 'Replaced' in type(x).__name__ and ref in a
                       and abs(x.position_y - b.position_y) < x.height and not any('ans' in _cls(q) for q in a)]
                if row:
                    l = min([S.x(x) for x in row] + [S.x(b)]) - c0
                    r = c1 - max([S.x(x) + S.w(x) for x in row] + [S.x(b) + S.w(b)])
                if abs(l - r) > 3 and (pi, lab, 'p') not in cen_seen:
                    cen_seen.add((pi, lab, 'p'))
                    add('FAIL', pi, lab, 'center', f'picture off center: {l:.1f} mm left, {r:.1f} mm right')

    # ---- splits
    for el_id, lst in S.byel.items():
        el = S.els[el_id]
        if 'cell' not in _cls(el): continue
        pgs = sorted({pi for pi, _, _ in lst})
        if len(pgs) > 1: add('FAIL', pgs[0], S.label(lst[0][2], el), 'split', f'problem split over pages {[p + 1 for p in pgs]}')
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            c = _cls(el)
            if type(b).__name__ == 'LineBox': continue
            if 'u' in c and el.tag == 'span' and S.first(el)[1] is b:
                lab = S.label(anc, el)
                lv = S.leaves(b)
                ys = {LINE.get(id(x)) for x in lv}
                if 'wd' not in c and len(ys) > 1:
                    if any('u' in _cls(d) for d in el.iter() if d is not el):
                        add('WARN', pi, lab, 'split', f'answer line HTML has a unit inside a unit ({len(ys)} lines in one unit): _answers split it inside a span')
                    else:
                        add('FAIL', pi, lab, 'split', 'an answer unit (sequence or number sentence) is on more than one line')
                ans = next((a for a in reversed(anc) if 'ans' in _cls(a)), None)
                ab = S.first(ans)[1] if ans is not None else None
                if ab is not None and lv:
                    a0, a1 = S.content(ab)
                    x0, x1 = min(S.x(x) for x in lv), max(S.x(x) + S.w(x) for x in lv)
                    if x0 < a0 - 1 or x1 > a1 + 1:
                        add('FAIL', pi, lab, 'split', f'answer line {x1 - x0:.0f} mm wide, its cell has {a1 - a0:.0f} mm: it runs out of the box')
            if 'nw' in c and el.tag == 'span' and S.first(el)[1] is b:
                boxes = S.byel.get(id(el), [])
                # the line boxes its words and boxes sit in (a 2 mm rounding grid on their tops split 106.9 / 107.1 mm
                # into two lines, and a tall box beside small words has a different top on the same line)
                ys = {LINE.get(id(x)) for f in boxes if f[0] == pi for x in S.leaves(f[1])}
                if len(ys) > 1:
                    add('FAIL', pi, S.label(anc, el), 'split', 'an answer box sits on a different line from its words')

    # ---- unused space
    for pi, P in enumerate(S.pages[:-1]):
        pb = P['pbody']
        if pb is None: continue
        blks = [b for b, anc in P['boxes'] if 'blk' in _cls(b.element) and anc and anc[-1] is pb.element]
        if not blks: continue
        end = max(S.bot(pi, b) for b in blks)
        free = S.bot(pi, pb) - end
        if free > .25 * S.h(pb):
            add('WARN', pi, '', 'space', f'page content ends {free:.0f} mm above the bottom ({free / S.h(pb):.0%} of the page body empty)')
    # ---- grid paper
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            if 'gridpad' not in _cls(el): continue
            lab = S.label(anc, el)
            try: sq = b.style['background_size'][0][0].value / S.mm
            except Exception: sq = None
            if G in ('Grade 4', 'Grade 5') and sq:
                if sq < 7.5: add('FAIL', pi, lab, 'grid', f'grid squares {sq:.1f} mm, G4 and G5 squares are 8 mm')
                elif sq > 8.5: add('WARN', pi, lab, 'grid', f'grid squares {sq:.1f} mm, G4 and G5 squares are 8 mm')
            compact = any('gwrap' in _cls(a) for a in anc)
            cell0 = S.cell_of(anc)
            cb0 = [x[1] for x in S.byel.get(id(cell0), []) if x[0] == pi] if cell0 is not None else []
            if cb0 and not compact and sq:
                below = (cb0[0].border_box_y() + cb0[0].border_height() - b.border_box_y() - b.border_height()) / S.mm
                sides = (S.x(b) - S.x(cb0[0]), S.x(cb0[0]) + S.w(cb0[0]) - S.x(b) - S.w(b))
                if below > sq + .5: add('FAIL', pi, lab, 'grid', f'grid paper stops {below:.0f} mm above the bottom of its cell (more than one square)')
                if max(sides) > sq + .5: add('FAIL', pi, lab, 'grid', f'grid paper leaves {max(sides):.0f} mm blank at the side of its cell (more than one square)')
            cell = S.cell_of(anc)
            cb = [x[1] for x in S.byel.get(id(cell), []) if x[0] == pi] if cell is not None else []
            if not cb: continue
            c0, c1 = S.content(cb[0])
            l, r = S.x(b) - c0, c1 - (S.x(b) + S.w(b))
            if l > 2 or r > 2:
                add('WARN' if compact else 'FAIL', pi, lab, 'grid',
                    f'grid paper stops short of the cell sides: {l:.1f} mm left, {r:.1f} mm right (want 2 mm or less)'
                    + (' (page 1, beside the sum)' if compact else ''))

    # ---- option A calculation cells (Tim, Q3) and empty share (35%)
    H_ = R2.ANS_H.get(G) or 15
    sqA = getattr(R2, 'CALC_SQ', {}).get(G, 8)
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            c = _cls(el)
            if 'cell' not in c or S.first(el)[1] is not b or not b.height: continue
            lab = S.label(anc, el)
            if 'calcA' in c:
                gs = [x for x, a in P['boxes'] if el in a and 'cgrid' in _cls(x.element)]
                g = gs[0] if gs else None
                q = next((x for x, a in P['boxes'] if el in a and 'cq' in _cls(x.element) and type(x).__name__ != 'LineBox'), None)
                if g is None: add('FAIL', pi, lab, 'calc', 'option A cell has no grid paper'); continue
                share = 1 - S.h(g) / S.h(b)
                if share > .35: add('FAIL', pi, lab, 'calc', f'option A cell: {share:.0%} of the cell is not grid paper (over 35%)')
                if abs(sum(S.w(x) for x in gs) - S.w(b)) > 1.5 + 0.5 * len(gs): add('FAIL', pi, lab, 'calc', 'option A grid does not run edge to edge')
                try: sq = g.style['background_size'][0][0].value / S.mm
                except Exception: sq = None
                if sq and abs(sq - sqA) > .6: add('FAIL', pi, lab, 'calc', f'option A grid squares {sq:.1f} mm, want {sqA} mm')
                if S.h(g) < 2.5 * sqA: add('FAIL', pi, lab, 'calc', f'option A grid only {S.h(g):.0f} mm tall (under 2.5 squares)')
                if q is not None:
                    fs = q.style['font_size'] / S.mm
                    if fs < .35 * H_ - .15: add('FAIL', pi, lab, 'calc', f'problem type {fs:.1f} mm, want at least {.35 * H_:.1f} mm (large)')
                if any('box' in _cls(d) for d in el.iter()): add('FAIL', pi, lab, 'calc', 'option A cell has an answer box (the answer goes on the grid)')
                continue
            # a bare calculation that is not an option A cell
            nbox = sum(1 for d in el.iter() if 'box' in _cls(d) and d.tag == 'span')
            if nbox == 1 and not any(d.tag in ('svg', 'img') or str(d.tag).endswith('svg') for d in el.iter()):
                t = ' '.join(''.join(d.itertext()) if 'box' not in _cls(d) else ' □ ' for d in el
                             if not ({'num', 'dtag', 'stars'} & _cls(d)))
                t = re.sub(r'\s+', ' ', t.replace('\xa0', ' ')).strip()
                if CALC_LINE.match(t): add('FAIL', pi, lab, 'calc', f'bare calculation "{t}" is not an option A grid cell')
            # empty share (teacher, 24 Nov): no large empty bands in any cell; pictures scale up to fill the cell.
            # WARN when more than 35% of a cell is empty; FAIL when a picture uses under 50% of the free height.
            if any(({'gridpad', 'drawbox', 'nline', 'wline', 'cgrid', 'mgrid'} & _cls(d)) for d in el.iter()): continue
            def union(sp):
                sp = sorted(sp); cov, cur = 0, None
                for y0, y1 in sp:
                    if cur and y0 <= cur[1]: cur[1] = max(cur[1], y1)
                    else:
                        if cur: cov += cur[1] - cur[0]
                        cur = [y0, y1]
                return cov + (cur[1] - cur[0] if cur else 0)
            pics, other = [], []
            for x, a in P['boxes']:
                if el not in a: continue
                tn = type(x).__name__
                sp = (x.border_box_y(), x.border_box_y() + x.border_height())
                if 'Replaced' in tn and not any('box' in _cls(q) for q in a): pics.append(sp)
                elif tn == 'InlineBlockBox' or (tn == 'TextBox' and (getattr(x, 'text', '') or '').strip()):
                    if not any((q.tag == 'svg' or str(q.tag).endswith('svg')) for q in a): other.append(sp)
            if not b.height: continue
            ch = b.height
            empty = 1 - union(pics + other) / ch
            if empty > .35:
                add('WARN', pi, lab, 'space', f'{S.h(b):.0f} mm box is {empty:.0%} empty (aim for 35% or less)')
            if pics:
                ph, free = union(pics), ch - union(other)
                pw = max((x.border_width() for x, a in P['boxes'] if el in a and 'Replaced' in type(x).__name__), default=0)
                lim = b.width                                     # multi-step cell: the picture sits in the problem column
                ml = [x for x, a in P['boxes'] if el in a and 'mleft' in _cls(x.element) and x.element in el.iter()]
                if ml: lim = ml[0].width
                vs = [x for x, a in P['boxes'] if el in a and 'vis' in _cls(x.element) and 'pw' in _cls(PARENT.get(id(x.element)))]
                if vs: lim = min(x.width for x in vs)   # side by side (with another picture or the work): limited by its own column
                if free > 0 and ph < .5 * free and S.h(b) > 30 and pw < .85 * lim:   # not when the width is what limits it
                    add('FAIL', pi, lab, 'space', f'picture uses {ph / free:.0%} of the free height in its cell ({ph / S.mm:.0f} of {free / S.mm:.0f} mm): scale it up')

    # ---- box fit: a lone answer box is wide enough for its answer (Tim, Q4: width fitted to the answer)
    ans = {}
    for k in ('prereq', 'ido', 'wedo', 'youdo', 'exit'):
        for i, p in enumerate(L.get(k, [])): ans[f'{"pre" if k == "prereq" else k}-{i}'] = p.get('a', '')
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            q = el.get('data-q')
            if not q or q not in ans or S.first(el)[1] is not b: continue
            bx = [x for x, a in P['boxes'] if el in a and 'box' in _cls(x.element) and x.element.tag == 'span' and type(x).__name__ != 'LineBox']
            if len(bx) != 1: continue
            a = re.sub(r'[^\d.,/]', '', str(ans[q]).split(' ')[0])
            if not a: continue
            need = len(a) * .55 * .7 * S.h(bx[0]) + 2          # handwritten digits about 0.7 of the box tall, 0.55 wide
            if S.w(bx[0]) < .8 * need:
                add('WARN', pi, S.label(anc, el), 'box-fit', f'answer box {S.w(bx[0]):.0f} mm wide, answer "{ans[q]}" needs about {need:.0f} mm')

    # ---- write-in boxes drawn inside pictures (white outlined rects, not number tracks): landscape too (WARN)
    seen_svg = set()
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            if not str(el.tag).endswith('svg') or 'Replaced' not in type(b).__name__ or id(el) in seen_svg: continue
            seen_svg.add(id(el))
            try:
                import xml.etree.ElementTree as ET
                vb = [float(v) for v in re.split(r'[ ,]+', (el.get('viewBox') or '').strip()) if v]
                if len(vb) != 4 or not vb[3]: continue
                sc = S.h(b) / vb[3]
                allr = [r for r in el.iter() if str(r.tag).endswith('rect')]
                if any(r.get('data-cell') == '1' for r in allr): rects = [r for r in allr if r.get('data-cell') == '1']
                elif el.get('data-write'): continue           # a picture students write on: only marked cells count
                else: rects = [r for r in allr if (r.get('fill') or '').lower() in ('white', '#fff', '#ffffff') and r.get('stroke')]
                sz = [(float(r.get('width') or 0) * sc, float(r.get('height') or 0) * sc) for r in rects]
                sz = [(w, h) for w, h in sz if 5 < h < 40 and 5 < w < 60]
                if len(sz) >= 4: continue                    # a number track or chart: square cells
                bad = [(w, h) for w, h in sz if w < 1.5 * h - .5]
                if bad:
                    w, h = bad[0]
                    add('WARN', pi, S.label(anc, el), 'box-shape', f'write-in box in the picture {w:.0f} x {h:.0f} mm (want width 1.5 x height)')
            except Exception: pass

    # ---- nothing crosses its cell's edge; operators as big as the digits (teacher, 24 Nov)
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            if 'cell' not in _cls(el) or S.first(el)[1] is not b: continue
            x0, x1 = S.x(b), S.x(b) + S.w(b)
            y1 = (b.border_box_y() + b.border_height()) / S.mm
            worst = None
            for x in S.leaves(b):
                if any(str(a.tag).endswith('svg') for a in [getattr(x, 'element', None)] if a is not None) and 'Replaced' not in type(x).__name__: continue
                lx0, lx1 = S.x(x), S.x(x) + S.w(x)
                ly1 = (x.border_box_y() + x.border_height()) / S.mm
                d = max(x0 - lx0, lx1 - x1, ly1 - y1)
                if d > .5 and (worst is None or d > worst): worst, wx = d, x
            if worst:
                e_ = getattr(wx, 'element', None)
                what = '' if e_ is None else f' ({e_.tag.split("}")[-1]}.{".".join(sorted(_cls(e_)))} "{"".join(e_.itertext())[:30].strip()}")'
                add('FAIL', pi, S.label(anc, el), 'overflow', f'part of the problem crosses its cell edge by {worst:.1f} mm{what if os.environ.get("CL_DEBUG") else ""}')
            for pa, a2 in P['boxes']:
                if el not in a2 or 'ans' not in _cls(pa.element) or S.first(pa.element)[1] is not pa: continue
                lv = [x for x in S.leaves(pa) if type(x).__name__ == 'TextBox'
                      and not any(({'wd', 'sw'} & _cls(q)) for q in S.byel.get(id(x.element), [(0, 0, ())])[0][2] + (x.element,))]
                dig = [x.style['font_size'] for x in lv if re.search(r'(?<![A-Za-z])\d', x.text or '')]
                ops = [x.style['font_size'] for x in lv if re.fullmatch(r'\s*[+\u2212×÷=<>-]\s*', x.text or '')]
                if dig and ops and min(ops) < .8 * max(dig):
                    add('FAIL', pi, S.label(anc, el), 'num-size', f'operator {min(ops) / S.mm:.1f} mm beside {max(dig) / S.mm:.1f} mm digits (want at least 0.8 x)')

    # ---- multi-step problems have a grid working area of at least 40% of their row (teacher, 24 Nov)
    try:
        import render_html as _RH2
        W4 = _RH2.warm4(L)
    except Exception: W4 = []
    def prob_of(q):
        kind, _, i = (q or '').partition('-')
        try:
            if kind == 'warm': return W4[int(i)]
            return L[{'pre': 'prereq'}.get(kind, kind)][int(i)]
        except (KeyError, ValueError, IndexError): return None
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            if 'cell' not in _cls(el) or S.first(el)[1] is not b: continue
            pr = prob_of(el.get('data-q'))
            if pr is None or not R2.is_multistep(dict(pr)): continue
            gw = sum(S.w(x) for x, a in P['boxes'] if el in a and ({'mgrid', 'gridpad', 'cgrid'} & _cls(x.element)))
            row = S.w(b) if 'full' in _cls(el) else S.w(P['pbody']) if P['pbody'] is not None else S.w(b)
            if gw < .4 * row - 1: add('FAIL', pi, S.label(anc, el), 'grid', f'multi-step problem has {gw:.0f} mm of grid working space, needs 40% of its row ({.4 * row:.0f} mm)')

    # ---- every problem links to its own teacher wording and tools (player guide: LESSON.guideProblems[data-q])
    try:
        import render_html as _RH
        nw = len(_RH.warm4(L))
    except Exception: nw = 4
    keys = {f'warm-{i}' for i in range(nw)} | {'warm', 'learn'}
    for k, pre in (('prereq', 'pre'), ('ido', 'ido'), ('wedo', 'wedo'), ('youdo', 'youdo'), ('exit', 'exit')):
        keys |= {f'{pre}-{i}' for i in range(len(L.get(k, [])))}
    def guide_of(q):
        kind, _, i = q.partition('-')
        if kind == 'warm': return L.get('warm_guide', '')
        src = {'pre': 'prereq'}.get(kind, kind)
        try: return L[src][int(i)].get('guide', '')
        except (KeyError, ValueError, IndexError): return ''
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            if 'cell' not in _cls(el) or S.first(el)[1] is not b: continue
            q = el.get('data-q')
            if not q: add('FAIL', pi, S.label(anc, el) or 'problem', 'link', 'problem has no data-q (no teacher wording or tools in the player)')
            elif q not in keys: add('FAIL', pi, S.label(anc, el), 'link', f'data-q "{q}" has no guideProblems entry')
            elif not guide_of(q) and not q.startswith('warm'): add('WARN', pi, S.label(anc, el), 'link', f'"{q}" has no teacher note (Guide D) yet')

    # ---- problem numbers: 1, 2, 3 ... in order within each section (and A, B, C on the check)
    seq = {}
    for pi, P in enumerate(S.pages):
        for b, anc in P['boxes']:
            el = b.element
            if 'cell' not in _cls(el) or S.first(el)[1] is not b: continue
            q = el.get('data-q') or ''
            sec = q.split('-')[0]
            if not sec or sec in ('warm', 'pre', 'learn'): continue
            num = next((''.join(d.itertext()).strip() for d in el.iter() if 'num' in _cls(d)), '')
            seq.setdefault('extra' if extra else sec, []).append((pi, S.label(anc, el), num))   # Extra Practice: one run 1, 2, 3 ...
    for sec, lst in seq.items():
        for k, (pi, lab, num) in enumerate(lst):
            if num != str(k + 1):
                add('FAIL', pi, lab, 'numbers', f'problem number badge reads "{num}", expected {k + 1} in {SECTION.get(sec, sec)}'); break

    # ---- self-check
    sc = [S.els[k] for k in S.byel if 'selfcheck' in _cls(S.els[k])]
    if extra: pass
    elif not sc: add('FAIL', npages - 1, 'Exit ticket', 'selfcheck', 'no self-check')
    else:
        t = re.sub(r'\s+', ' ', ''.join(sc[0].itertext())).strip()
        for want in ('I can do this.', 'I need more practice.'):
            if want not in t: add('FAIL', npages - 1, 'Exit ticket', 'selfcheck', f'self-check is missing "{want}" (reads "{t}")')

    # ---- text
    if html:                       # the lesson and step titles keep the site's (White Rose) spelling for now
        for t in (L.get('title'), L.get('wrm')):
            if t: html = html.replace(t, ' ')
        F.extend(check_text(html, rep))
    return F


BANNED = re.compile(r'\b(pigs?|piglets?|hogs?|hams?|pork|lard|sows?|bacon)\b', re.I)
COINS = re.compile(r'\b(penny|pennies|nickels?|dimes?)\b', re.I)
QUARTER_COIN = re.compile(r'\bquarters?\b(?=[^.]{0,30}(¢|cents?|coins?|money|\$))|(coins?|¢|cents?)[^.]{0,30}\bquarters?\b', re.I)
SLASH_FRAC = re.compile(r'(?<![\w/.:])\d+\s*/\s*\d+(?![\w/])|[½⅓⅔¼¾⅕⅖⅗⅘⅙⅚⅐⅛⅜⅝⅞⅑⅒]')
MONEY = re.compile(r'[$¢]|\b(?:cents?|dollars?|quarters? coin|half[- ]dollar)\b', re.I)   # Tim, Q7-Q8: no US money at all
UK = re.compile(r'\b(\w*(?:colour|centre|litre|metre|favourite|neighbour|behaviour|honour|labour|organis|recognis|realis|memoris|'
                r'summaris|categoris|emphasis(?:e|ed|es|ing)\b|visualis|apologis|criticis|prioritis|maximis|minimis|utilis|finalis|'
                r'analys(?:e|ed|es|ing)\b|practis)\w*|greys?)\b', re.I)


def check_text(html, rep):
    """Words on the sheet (HTML text and picture labels), labelled with the problem they sit in."""
    out = []
    body = html[html.index('<body'):] if '<body' in html else html
    body = re.sub(r'<(script|style)\b.*?</\1>', ' ', body, flags=re.S)
    qpage = {m['q']: m['p'] for m in rep.get('map', [])}
    marks = [(m.start(), m.group(1)) for m in re.finditer(r'data-q="([^"]+)"', body)]
    segs = [(0, '')] + marks
    for k, (pos, q) in enumerate(segs):
        end = segs[k + 1][0] if k + 1 < len(segs) else len(body)
        chunk = body[pos:end]
        raw = chunk
        text = re.sub(r'<[^>]+>', ' ', chunk).replace('&nbsp;', ' ')
        text = re.sub(r'\s+', ' ', text)
        lab, pg = _label(q) if q else 'Sheet', qpage.get(q, -1)
        def add(level, msg):
            out.append({'level': level, 'page': pg + 1 if pg >= 0 else 0, 'label': lab, 'rule': 'text', 'msg': msg})
        if '\u2014' in raw or '&mdash;' in raw or '&#8212;' in raw: add('FAIL', 'em dash')
        vis_text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<svg\b.*?</svg>', ' ', raw, flags=re.S)))
        for fr in sorted(set(SLASH_FRAC.findall(vis_text))): add('WARN', f'slash fraction "{fr}" (fractions are always stacked)')
        for w in sorted({m.group(0).lower() for m in BANNED.finditer(text)}): add('FAIL', f'banned word "{w}"')
        for w in sorted({m.group(0).lower() for m in COINS.finditer(text)}): add('FAIL', f'US coin name "{w}"')
        if QUARTER_COIN.search(text): add('FAIL', 'US coin name "quarter" (as a coin)')
        for w in sorted({m.group(0).lower() for m in MONEY.finditer(text)}): add('FAIL', f'money word "{w}" (Qatari money only: QR notes, dh coins)')
        for w in sorted({m.group(0).lower() for m in UK.finditer(text)}): add('FAIL', f'UK spelling "{w}" (use US spelling)')
    # dedupe (the same word in several chunks of one label)
    seen, ded = set(), []
    for f in out:
        k = (f['label'], f['msg'])
        if k not in seen: seen.add(k); ded.append(f)
    return ded


# ---------------------------------------------------------------- run one lesson
def run_one(args):
    lid, pdf_dir = args
    import render_sheet_weasy as RW
    import render_sheet2 as R2
    from weasyprint.document import Document
    from lessons import LESSONS
    L = next((L for L in LESSONS if L['id'] == lid), None)
    if L is None: return {'id': lid, 'grade': '', 'error': 'no such lesson'}
    t0 = time.time()
    written = {}                                  # path -> the Document build_pdf printed there
    orig = Document.write_pdf
    def keep(self, target=None, *a, **kw):
        written[target] = self
        if pdf_dir: return orig(self, target, *a, **kw)
    Document.write_pdf = keep
    try:
        main = os.path.join(pdf_dir or '/nonexistent-check-layout', f'{lid}.pdf')
        extra = main[:-4] + '_extra.pdf'
        try: rep = RW.build_pdf(L, main, extra)
        except TypeError: rep = RW.build_pdf(L, main)          # an older build_pdf with no Extra Practice sheet
        html = R2.build_html(L)
        doc = written[main]
        F = check_sheet(L, RW, R2, doc, rep, html)
        if rep.get('overCap'): F.append({'level': 'FAIL', 'page': 0, 'label': '', 'rule': 'pages',
                                         'msg': 'renderer could not keep the sheet within its page cap'})
        xdoc = written.get(extra)
        if xdoc is not None and len(xdoc.pages) > EXTRA_CAP:
            F.append({'level': 'FAIL', 'page': 0, 'label': 'Extra Practice', 'rule': 'pages',
                      'msg': f'Extra Practice sheet is {len(xdoc.pages)} pages, cap is {EXTRA_CAP}'})
        if xdoc is not None:                      # the Extra Practice sheet: same layout rules, no cap, no exit ticket
            xr = {'overflow': rep.get('extraOverflow') or [], 'map': []}
            for f in check_sheet(L, RW, R2, xdoc, xr, '', extra=True):
                f['label'] = ('Extra ' + f['label']).strip(); F.append(f)
    except Exception as e:
        import traceback
        return {'id': lid, 'grade': L.get('grade', ''), 'error': f'{type(e).__name__}: {e}', 'trace': traceback.format_exc()}
    finally:
        Document.write_pdf = orig
    return {'id': lid, 'grade': L.get('grade', ''), 'pages': len(doc.pages), 'level': rep.get('level'),
            'extraPages': len(xdoc.pages) if xdoc is not None else 0, 'cap': rep.get('cap') or PAGE_CAP.get(L.get('grade'), 5),
            'findings': F, 'secs': round(time.time() - t0, 1)}


ORDER = {'FAIL': 0, 'WARN': 1}


def _merge(F):
    """one line per (level, page, label, rule, msg); count repeats."""
    out, idx = [], {}
    for f in F:
        k = (f['level'], f['page'], f['label'], f['rule'], f['msg'])
        if k in idx: idx[k]['n'] += 1
        else: idx[k] = dict(f, n=1); out.append(idx[k])
    out.sort(key=lambda f: (ORDER.get(f['level'], 2), f['page'], f['rule'], f['label']))
    return out


def report(res):
    lines = []
    if 'error' in res:
        return f"{res['id']} ({res['grade']})  ERROR  {res['error']}"
    F = _merge(res['findings'])
    nf = sum(1 for f in F if f['level'] == 'FAIL'); nw = len(F) - nf
    st = 'FAIL' if nf else ('WARN' if nw else 'PASS')
    xp = f" + {res['extraPages']} Extra Practice" if res.get('extraPages') else ''
    lines.append(f"{st}  {res['id']}  ({res['grade']}, {res['pages']}/{res['cap']} pages{xp}, level {res['level']})  {nf} FAIL, {nw} WARN  [{res['secs']}s]")
    for f in F:
        pg = (f"x{f['page']}" if f['label'].startswith('Extra') else f"p{f['page']}") if f['page'] else '  '
        n = f"  (x{f['n']})" if f['n'] > 1 else ''
        lines.append(f"  {f['level']:<4}  {pg:<3}  {f['rule']:<9}  {f['label'] or '-':<14}  {f['msg']}{n}")
    return '\n'.join(lines)


def scan_fractions():
    """List every lesson def that still writes a slash fraction ("4/6", "1 1/4", "¾") in student text (q, prompt, work,
    slide, a, frames). The renderers stack them anyway, but the defs should be fixed too. SVG pictures are listed
    separately (their <text> labels need a stacked drawing in svg.py)."""
    from lessons import LESSONS
    import inspect
    n = 0
    for L in LESSONS:
        hits, svg_hits = [], []
        items = [('warm4', w) for w in L.get('warm4', [])] + [(f'warm{i}', r[sd]) for i, r in enumerate(L.get('warm', [])) for sd in ('low', 'high') if sd in r]
        for k in ('prereq', 'ido', 'wedo', 'youdo', 'exit'):
            items += [(f'{k}{i + 1}', p) for i, p in enumerate(L.get(k, []))]
        for lab, p in items:
            for f in ('q', 'prompt', 'work', 'slide', 'a'):
                v = str(p.get(f, '') or '')
                txt = re.sub(r'<[^>]+>', ' ', re.sub(r'<svg\b.*?</svg>', ' ', v, flags=re.S))
                for fr in SLASH_FRAC.findall(txt): hits.append(f'{lab}.{f}: {fr}')
                for t in re.findall(r'<text\b[^>]*>([^<]*)</text>', v):
                    if SLASH_FRAC.search(t): svg_hits.append(f'{lab}.{f} svg: {t.strip()}')
        if hits or svg_hits:
            n += 1
            print(f"{L['id']} ({L.get('grade')}): {len(hits)} in text, {len(svg_hits)} in pictures")
            for h in (hits + svg_hits)[:12]: print('   ', h)
    print(f'{n} lessons still write slash fractions')
    return 0


def main(argv):
    args = list(argv)
    jobs, jpath, pdf_dir, allx = 4, None, None, False
    def opt(name):
        if name in args:
            k = args.index(name); v = args[k + 1]; del args[k:k + 2]; return v
    v = opt('-j'); jobs = int(v) if v else jobs
    jpath = opt('--json'); pdf_dir = opt('--pdf')
    if '--all' in args: args.remove('--all'); allx = True
    if '--scan-fractions' in args: return scan_fractions()
    from lessons import LESSONS
    ids = [L['id'] for L in LESSONS] if allx else (args or SAMPLES)
    if pdf_dir: os.makedirs(pdf_dir, exist_ok=True)
    t0 = time.time()
    work = [(i, pdf_dir) for i in ids]
    if jobs > 1 and len(ids) > 1:
        import multiprocessing as mp
        with mp.Pool(min(jobs, len(ids))) as pool: results = pool.map(run_one, work, chunksize=1)
    else:
        results = [run_one(w) for w in work]
    for r in results:
        print(report(r)); print(flush=True)
    nf = sum(1 for r in results if 'error' in r or any(f['level'] == 'FAIL' for f in r['findings']))
    nw = sum(1 for r in results if 'error' not in r and not any(f['level'] == 'FAIL' for f in r['findings']) and r['findings'])
    print(f'{len(results)} sheets: {len(results) - nf - nw} PASS, {nw} WARN only, {nf} FAIL  ({time.time() - t0:.0f}s)')
    if jpath:
        for r in results:
            if 'findings' in r: r['findings'] = _merge(r['findings'])
        json.dump(results, open(jpath, 'w'), indent=1, ensure_ascii=False)
    return 1 if nf else 0


if __name__ == '__main__':
    import warnings, logging
    warnings.filterwarnings('ignore'); logging.getLogger('weasyprint').setLevel(logging.ERROR)
    sys.exit(main(sys.argv[1:]))
