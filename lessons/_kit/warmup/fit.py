"""One page, every paper (Tim, 4 Dec): does a warm-up or homework paper fit ONE printed page in the paper player?

The paper player (lessons/paper/paper.js, printPage and fitPrint) lays the paper out on a 210 x 279 mm page; this module
models that layout from the paper's JSON (render.paper_json, what the player reads), so the scheduler can swap a card
before a paper spills onto a second page. What it follows from paper.js:
  * the page: 9/9/8 mm padding, the name line, the title line (its small line wraps), the footer; the body between them
    holds the section bars, the card grids and (homework, student paper) the upside-down answer strip, 2 mm apart;
  * a card is a quick fact (data-fact 1) when it has no drawing or choices and a short answer line (and its prompt is
    not "Fill in the box." or "Write <, > or =."), or 2 when it has one of those prompts and its answer line is longer; a
    grid of 3 or more quick facts is the facts grid (.gf), 4 to a row or 3 (best() tries both; PK4 and K: 3), a data-fact
    2 card spanning 2 columns, each card at or after the one before (from 5 Dec; it was packed densely, which could
    read 1, 2, 3, 5 then 4, 6), so the scheduler orders the facts to pack well (gf_orders) and gf_order_errors checks
    that every facts grid reads in number order;
  * every other grid is laid out 2 or 3 to a row (every mix is tried, as best() does), a card taking the full row when
    its drawings' minimum width does not fit a column, a card left alone at the end of a row taking the rest of it;
  * a card's widest line (Card.min_width: the number and the prompt's longest unbreakable run, the widest answer box or
    word) decides its span too: a quick fact wider than its column spans 2 (or the row), a review card the full row
    (paper.js lay(), from 5 Dec: before that a 4-digit box in a quarter-width card printed past its border);
  * a card: number and prompt (Andika 700 15 pt, PK4 and K 17 pt, line-height 1.2, wrapped at ordinary spaces at the
    card's width with the font's own advance widths, fit_fonts.json), each drawing at its minimum height (15 mm, a clock
    45 mm, its labels at 3.5 mm), picture choices at 2.5 cm wide (paper.js counts every <svg> in the choices, nested ones
    too until 7f699cee1, the outer ones now), the answer line at 17 pt (PK4 and K 19 pt), words to circle at 1.6 times
    that, lettered choices, the joined digit box at the grade's size, a fraction's stacked boxes (frac_boxes); a quick
    fact's picture (count dots, Support ten frames) with pic_mm is drawn that tall and the card stays a quick fact
    (paper.js .pp-fpic, spanning 2 columns when wider than one): PK4 to G2 (from 5 Dec, CAL fside) the prompt on its own
    line, then the picture and the answer box side by side when the picture, the gap and the box fit the card's width
    (a 20 mm dot card beside a 20 mm box in a third-width card: 34.5 mm tall, it was 55.3), else, and always in G3 to G5,
    the picture on its own line above the answer; a fact with pic_span 2 (PK4 and K from 5 Dec, scheduler._arrange_facts;
    paper.js data-span) spans at least 2 columns, its picture and box side by side 8 mm apart; without pic_mm (as landed at 7c536cfe4) it is an ordinary drawing, so
    the card is not a quick fact and its block is not the facts grid;
  * a Support choice that is a picture with its number (base-ten blocks or a ten frame, <div><svg>..</svg><span>83</span>
    </div>; paper.js picFace, from 5 Dec, before which only the number printed): the picture 12 mm tall (PIC_MM) at its
    own width, the number under or over it at the answer line's size (line-height 1.15), 1 mm apart, 1 mm padding each
    side, the choices side by side 2 mm apart; the card needs the pictures' width on one line (minw);
  * a work item's words between its blocks (5 Dec, paper.js workParts; before, the player dropped them, and a fraction or
    a box outside a block lost its element): its run-on words before the first block with no box in them ("Write 7
    tenths" <br> "as a decimal.") are on the question line, a <br> starting a line of it, a stacked fraction making its
    line about 5 mm taller (not yet measured in a browser); any other run ("<box> sides.") is an answer line of its own;
    a choice that is one mixed number given as data-v round its .frac is drawn stacked like data-fr (paper.js frOf);
  * paper.js measures each card's height in its grid row, so a card counts at its row's height (CAL stretch): a drawing
    adds its height on top of the row's tallest card without drawings, not on top of its own card;
  * the paper goes onto 2 pages when no mix of columns fits (need > room + 1 mm) or a drawing is too narrow to keep its
    labels readable. A paper over one page reports its smallest need (best() keeps the mix that needs least).
Checked against the 1,684 G1 to G3 papers measured in a browser at e2cc3a63a (handoff/warmups-all/pagecount-g1-all.txt,
-g2-all.txt, -g3-all.txt), with the spans and flow as the player had them then (CAL minc 0, dense 1): one page or two agrees on 1,659
(98.5%; before this round 1,530, 90.9%), need minus room is off by 1.5 mm on average (before: 11.2 mm). Of the 401
papers the browser put within 10 mm of the page or over it, the model is under by 3 mm or more on 16, by 10 mm or more
on 10, so the scheduler keeps LEAN mm to spare: at 5 mm, 3 of the 1,363 papers it would accept spilled (at 8 mm still 3).
Then, unchanged, against the measured G4 and G5 papers (pagecount-g4-all.txt, -g5-all.txt): 1,126 of 1,140 agree (98.8%),
off by 1.9 mm on average, 1 spilled paper predicted to fit; and the 476 K papers (pagecount-k-all.txt), once a card took
the young fonts: 473 agree (99.4%; at the older fonts 452, 95.0%), off by 2.1 mm (5.8), none spilled that it calls fit.
Round 4 (5 Dec), against all 2,824 G1 to G5 papers measured at 3bd3bcda4 (pagecount-g1-all.txt ... -g5-all.txt), four
misses found in the player's CSS and fixed: (1) a stacked fraction choice (paper.js frFace) is 12 mm wider than its digits,
because .pp-circle span {padding: 0 2mm} pads the choice, its .pp-fr and its .frac span alike, so three fraction choices
wrap onto 2 lines in a third-width card; (2) a word choice wider than the card wraps 4 mm inside it (the span's padding);
(3) a line may break after a hyphen ("seventy-|four"), so a number in words is narrower and a quick fact keeps 1 column;
(4) a digit box's dashed cell lines are inside its cells (box-sizing: border-box), so a 7-digit box fits a half-width card;
and an answer line's box with 0 boxes is one cell (digitBox), not the wide box. need minus room, model less browser:
before, mean +0.93 mm, mean |error| 1.71, 14 of the 248 spilled papers predicted 10 mm or more under (worst 21.9 under);
after (margin -3.75), mean +0.07, mean |error| 1.23, no spilled paper predicted more than 1.3 mm under; one page or two
agrees on 2,812 (was 2,797). PK4 and K, unchanged papers: PK4 the same, K agrees on 475 of 476 (was 471).

G1 to G5 one-page round (5 Dec; PK4 and K unchanged, their papers byte-identical), followed in paper.js:
  * a quick fact's answer line may be up to 24 long (fitPrint's count; PK4 and K still 18), so a 5- or 6-digit box stays a
    quick fact (spanning 2 columns when wider than one) and is no longer a full-width card;
  * a "Fill in the box." fact (data-fact 2) puts its sentence beside the prompt when both fit on one line (CAL fill1);
  * a card that is the question line, one drawing and one answer (an answer line, a fraction's boxes, lettered choices in
    words, words to circle) puts the drawing beside the answer (paper.js .pbside, Card.beside, CAL bside) when the drawing
    at its smallest (15 mm, a clock 45 mm, labels 3.5 mm) fits beside the answer kept on one line; the drawing then adds
    only what it is taller than the answer (the figs' third value, _fadd). Not yet measured in a browser.
score(paper) is the scheduler's measure for G1 to G5: need minus room for the mix of columns the player chooses (paper_fit,
best()), not the tightest mix, a paper still on 2 pages above every one that fits.

paper_fit(paper) -> {'need', 'room', 'over' (need - room, mm; over 0 = a second page), 'narrow', 'cols', 'fits'};
over_mm(paper), tightness(paper) and score(paper) for the scheduler. fit_fonts.json is written by fit_fonts.py from the player's fonts.

The pilot HTML pages (render.warm_page, home_page) still size their rows with the older fixed-width model at the end of
this file (warm_rows, home_rows, share); the one-page decision uses paper_fit.
"""
import html as _html
import json
import math
import os
import re
from html.parser import HTMLParser

PT = 25.4 / 72                                  # mm per point
PX = 25.4 / 96                                  # mm per CSS px
_FONTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fit_fonts.json'), encoding='utf-8'))
_W = {k: dict(zip(v['chars'], v['w'])) for k, v in _FONTS.items()}
_LH = {k: v['lh'] for k, v in _FONTS.items()}

COL_MM = {'G2': 12}                             # a column problem's digit size where it differs (Tim, 5 Dec)
DIGIT_MM = {'PK': 20, 'K': 20, 'G1': 15, 'G2': 15, 'G3': 12, 'G4': 12, 'G5': 12}

# calibration (mm): the layout's constants, and knobs (all at 0, or 1 for the factors) swept against the measured papers
CAL = dict(
    room=262 - 10 - 6.33 - 13.31,               # page less padding, name line, footer, title line (before its small line)
    small_line=9 * 1.25 * PT,                   # each line of the title's small line (Lexend 9 pt)
    sbar=11 * 1.25 * PT + 2,                    # a section bar
    gap=2,                                      # between the body's blocks, and between grid rows and columns
    text=1.0,                                   # text widths x this (kerning, rounding)
    margin=-3.75,                               # added to every paper's need (G1 to G5 at 3bd3bcda4, 2,824 papers: -3.75)
    stretch=1, minc=1,                          # grid rows stretch (paper.js measures a card at its row's height); widest-line spans
    dense=0,                                    # the facts grid's flow: sparse from 5 Dec (1: dense, as measured at e2cc3a63a)
    young_font=1, nest=0,                       # PK4 and K fonts (0: as G1 to G5); picture choices counted with nested SVGs (1)
    fill1=1,                                    # G1 to G5: a Fill in the box fact's sentence beside the words when it fits (0: under them, as before 5 Dec)
    bside=1,                                    # G1 to G5: a card's one drawing beside its one answer line when both fit (0: above it, as before 5 Dec)
    cell_border=0,                              # a digit box's dashed cell lines outside the cells' width (1: as before 5 Dec)
    chart=1, column=1,                          # main (5 Dec): a chart or grid beside the question (.pp-side), long sums as columns (.pp-column)
    fside=1,                                    # PK4 to G2: a quick fact's picture beside its answer box when both fit (0: above it, as before 5 Dec)
    pcx_rest=0.0, gf_add=0.0, card_add=0.0, fig_add=0.0, circ_lh=1.0, ol_add=0.0, frac_add=0.0, strip_add=0.0, fact1_add=0.0,
)

BODY_W = 192                                    # the page's content width (210 less 2 x 9 mm)


# ------------------------------------------------------------------------------------------------ text
def tw(s, font='andika-700', pt=15):
    """Width (mm) of s on one line."""
    w = _W[font]
    return sum(w.get(c, .6) for c in s) * pt * PT * CAL['text']


def lh(font, pt):
    return _LH[font] * pt * PT


_WS = re.compile(r'[ \t\n\r\f]+')


def words(s):
    """s split where a line may break: at ordinary spaces only (a no-break space keeps "70 − 10 =" together)."""
    return [w for w in _WS.split(s or '') if w]


_HY = re.compile(r'(?<=[^\s-])-(?=[^\d\s-])')


def segs(s):
    """s cut where the browser may break a line: [(piece, a space before it)]. At ordinary spaces, and after a hyphen
    between letters ("seventy-|four"; Chrome breaks there, UAX 14 class HY, but not before a digit: "-5")."""
    out = []
    for w in words(s):
        for i, p in enumerate(_HY.sub('-\0', w).split('\0')):
            out.append((p, bool(out) and i == 0))
    return out


def pieces(s):
    """The pieces of s no line break can split (the min-content runs)."""
    return [p for p, _ in segs(s)]


def nlines(s, width, font='andika-700', pt=15):
    """Lines s takes when wrapped at width mm (breaks at spaces and after a hyphen; a piece longer than a line takes a
    line of its own)."""
    sg = segs(s)
    if not sg: return 1
    sp = tw(' ', font, pt)
    n, cur = 1, 0.0
    for p, space in sg:
        ww = tw(p, font, pt); g = sp if space else 0
        if cur and cur + g + ww > width + .01: n += 1; cur = ww
        else: cur = (cur + g if cur else 0) + ww
    return n


# ------------------------------------------------------------------------------------------------ a small DOM
class _Node:
    __slots__ = ('tag', 'attrs', 'kids', 'text')

    def __init__(self, tag, attrs=None, text=None):
        self.tag, self.attrs, self.kids, self.text = tag, dict(attrs or {}), [], text

    def cls(self): return (self.attrs.get('class') or '').split()

    def textc(self):
        return self.text if self.tag is None else ''.join(k.textc() for k in self.kids)

    def find(self, pred):
        out = []
        for k in self.kids:
            if k.tag is None: continue
            if pred(k): out.append(k)
            out += k.find(pred)
        return out


_VOID = {'br', 'img', 'hr', 'input', 'meta', 'link', 'wbr'}


class _Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = _Node('root'); self.st = [self.root]

    def handle_starttag(self, tag, attrs):
        n = _Node(tag, attrs); self.st[-1].kids.append(n)
        if tag not in _VOID: self.st.append(n)

    def handle_startendtag(self, tag, attrs):
        self.st[-1].kids.append(_Node(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.st) - 1, 0, -1):
            if self.st[i].tag == tag: del self.st[i:]; return

    def handle_data(self, d):
        self.st[-1].kids.append(_Node(None, text=d))


def dom(h):
    t = _Tree(); t.feed(h or ''); t.close(); return t.root


def plain(x):
    """paper.js plain0: the tags stripped; &nbsp; &lt; &gt;, character references (&#8202;) and &amp; read as characters."""
    s = re.sub(r'</?[a-zA-Z][^>]*>', '', str(x if x is not None else '')).replace('&nbsp;', ' ').replace('&lt;', '<').replace('&gt;', '>')
    s = re.sub(r'&#(\d+);', lambda m: chr(int(m.group(1))), s)
    s = re.sub(r'&#x([0-9a-fA-F]+);', lambda m: chr(int(m.group(1), 16)), s)
    return s.replace('&amp;', '&').strip()


def fr_of(x):
    """paper.js frOf: the value of a choice that is ONE stacked fraction (data-fr="3/4"; a mixed number may come as
    data-v="1 4/8" round its .frac, 5 Dec), else ''. frFace draws it stacked."""
    x = str(x if x is not None else '')
    m = re.search(r'data-fr="([^"]+)"', x) or ('class="frac"' in x and re.search(r'data-v="((?:\d+ )?\d+/\d+)"', x))
    return m.group(1) if m else ''


def plain_ch(x):
    """paper.js plain: a choice's words; one stacked fraction reads 1/2, not 12."""
    t, fr = plain(x), fr_of(x)
    return fr if fr and re.sub(r'\s', '', t) == re.sub(r'[\s/]', '', fr) else t


def fr_face(x):
    """paper.js frFace: (whole, top, bottom) of a choice drawn as a stacked fraction, else None."""
    m = re.match(r'(?:(\d+) )?(\d+)/(\d+)$', fr_of(x))
    return (m.group(1) or '', m.group(2), m.group(3)) if m else None


def is_svg(x): return bool(re.match(r'^\s*<svg[\s>]', str(x or ''), re.I))


def is_pic_ch(x):
    """paper.js isPicCh: a Support choice that is a picture with its number (<div ..><svg>..</svg><span>83</span></div>)."""
    return not is_svg(x) and bool(re.match(r'^\s*<div\b[^>]*>[\s\S]*<svg[\s>]', str(x or ''), re.I))


def pic_face(x):
    """paper.js picFace: the choice's parts in order, ('pic', aspect) for each <svg>, ('num', words) for the words."""
    body = re.sub(r'^\s*<div\b[^>]*>|</div>\s*$', '', str(x), flags=re.I)
    out = []
    for p in re.split(r'(<svg\b[\s\S]*?</svg>)', body, flags=re.I):
        if re.match(r'<svg', p, re.I):
            m = re.match(r'<svg\b[^>]*?\bwidth="([\d.]+)"[^>]*?\bheight="([\d.]+)"', p)
            out.append(('pic', float(m.group(1)) / float(m.group(2)) if m and float(m.group(2)) else 1))
        elif plain(p): out.append(('num', plain(p)))
    return out


PIC_MM = 12                                     # paper.js .pp-cpic > svg: a picture with its number, 12 mm tall


def is_clock(h): return '<circle' in h and all(f'>{n}<' in h for n in ('12', '3', '6', '9'))


# ------------------------------------------------------------------------------------------------ drawings
def _svg_info(sv):
    """(aspect, label height in drawing units / font size) of an <svg> string, as paper.js fitSvg and fitPrint read it."""
    m = re.match(r'<svg\b[^>]*>', sv)
    head = m.group(0) if m else ''
    vb = re.search(r'viewBox="([^"]*)"', head)
    vb = [float(x) for x in re.split(r'[\s,]+', vb.group(1).strip()) if x] if vb else []
    if len(vb) == 4 and vb[2] > 0: w, h = vb[2], vb[3]
    else:
        g = lambda k: (lambda z: float(z.group(1)) if z else 0)(re.search(rf'\b{k}="([\d.]+)', head))
        w, h = g('width'), g('height'); vb = [0, 0, w, h]
        if not (w > 0 and h > 0): return None
    fs = 0
    for t in re.findall(r'<text\b[^>]*>', sv):
        a = re.search(r'\bfont-size="([\d.]+)', t)
        s_ = re.search(r'style="[^"]*font-size:\s*([\d.]+)', t)
        v = float(a.group(1)) if a else float(s_.group(1)) if s_ else 0
        fs = max(fs, v)
    return {'ar': w / (h or 1), 'lab': vb[3] / fs if fs else 0}


CLOCK = {'ar': 1.0, 'lab': 200 / 24, 'clock': True}       # the shared clock (lessons/paper/clock.js): 200 x 200, numbers 24


def fig_of(sv, replace_clock=True):
    if replace_clock and is_clock(sv) and 'class="aclock"' not in sv: return dict(CLOCK)
    f = _svg_info(sv)
    if not f: return None
    f['clock'] = is_clock(sv); return f


_LINE = re.compile(r'<line\b[^>]*>')
_COL = re.compile(r'^\s*(\d{1,3}(?:,\d{3})+|\d{3,})\s*([+\-\u2212\u2013])\s*(\d{1,3}(?:,\d{3})+|\d{3,})\s*=\s*\??\s*$')


def is_chart(sv, prompt):
    """paper.js chartSvg(): a chart or a grid drawn beside the question (.pp-side): two long dark axes and bars, light grid
    lines or a prompt about a graph or chart; or, with no axes, a table chart (tally, pictogram) the prompt is about."""
    if not CAL['chart'] or not re.match(r'^\s*<svg[\s>]', sv or '', re.I) or is_clock(sv): return False
    def num(t, k):
        m = re.search(rf'\b{k}="(-?[\d.]+)', t); return float(m.group(1)) if m else float('nan')
    def stroke(t):
        m = re.search(r'\bstroke="([^"]*)"', t); return m.group(1) if m else ''
    ls = _LINE.findall(sv)
    dark = [t for t in ls if re.match(r'^#(222|000|111|333)', stroke(t), re.I) and num(t, 'stroke-width') >= 1.8]
    hx = [t for t in dark if abs(num(t, 'y1') - num(t, 'y2')) < .5 and abs(num(t, 'x2') - num(t, 'x1')) > 60]
    vy = [t for t in dark if abs(num(t, 'x1') - num(t, 'x2')) < .5 and abs(num(t, 'y2') - num(t, 'y1')) > 60]
    light = sum(1 for t in ls if re.search(r'#c9d3de|#ccc|#ddd|#d0d7e1', stroke(t), re.I))
    bars = len(re.findall(r'<rect\b', sv))
    about = bool(re.search(r'graph|chart|chose|pictogram|tally|table', prompt or '', re.I)) and not re.search(r'place.value', prompt or '', re.I)
    if not hx or not vy: return about and bars >= 2
    return light >= 6 or bars >= 2 or about


def fig_min(f, cw):
    """(minimum height, full height, too narrow) of a drawing in a card cw mm wide (its clientWidth): paper.js want()."""
    ar = f['ar'] or 1
    w = min((cw - 8) / ar, 75)
    mn = 45 if f['clock'] else 15
    m = min(mn, w)
    lab = f['lab'] * 3.5
    narrow = lab > (cw - 8) / ar + PX or (cw - 8) / ar < 10
    return max(45 if f['clock'] else m, lab), max(w, 45 if f['clock'] else 0, lab), narrow


def fig_minw(f):
    hmin = max(45 if f['clock'] else 15, f['lab'] * 3.5)
    return min(hmin * f['ar'], 186)


# ------------------------------------------------------------------------------------------------ flex rows
def flow(items, width, gx, gy):
    """Height of flex-wrapped items [(w, h, text, font, pt)] in width mm: each item goes on the line if it fits, else on a
    new line; a text item wider than a line wraps inside it."""
    lines, cur_w, cur_h = [], 0.0, 0.0
    for w, h, txt, font, pt in items:
        if cur_w and cur_w + gx + w > width + .01:
            lines.append(cur_h); cur_w, cur_h = 0.0, 0.0
        if w > width + .01 and txt is not None:
            h = nlines(txt, width, font, pt) * lh(font, pt); w = width
        cur_w = (cur_w + gx if cur_w else 0) + w; cur_h = max(cur_h, h)
    lines.append(cur_h)
    return sum(lines) + gy * (len(lines) - 1)


def _text_item(s, font='andika-400', pt=17):
    s = ' '.join(words(s))
    return (tw(s, font, pt), lh(font, pt), s, font, pt) if s else None


# M13 (Tim, 10 Dec, option B): a sequence with a missing number keeps its answer box in the missing place, on one line with
# the numbers (paper.js SEQ_RUN, seqSplit, seqFact): the run of numbers and blanks is one unbreakable piece (.pp-seq)
_SEQ_TOK = r'(?:\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?|_{3,})'
_SEQ_RUN = re.compile(_SEQ_TOK + r'(?:\s*,\s*' + _SEQ_TOK + r')+(?:\s*,)?')


def seq_split(line):
    """[(text, a sequence run with a blank in it)], as paper.js seqSplit (no space between a blank and its comma)."""
    out, at = [], 0
    for m in _SEQ_RUN.finditer(line or ''):
        if '___' not in m.group(0): continue
        if m.start() > at: out.append((line[at:m.start()], False))
        out.append((re.sub(r'(_{3,})\s+(?=,)', r'\1', m.group(0)), True)); at = m.end()
    if at < len(line or ''): out.append((line[at:], False))
    return out


_SEQ_NUM = r'(?:\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)'
_SEQ_BEFORE = re.compile(r'(?:' + _SEQ_NUM + r'\s*,\s*)+$')
_SEQ_AFTER = re.compile(r'^(?:\s*,\s*' + _SEQ_NUM + r')+(?:\s*,)?')


def _seq_items(items):
    """A work line's items with each sequence run round a box ("2, 4, 6, <box>", "20, <box>, 40") made one ('seq', toks)
    item, as paper.js seqWrapDom wraps it in a no-wrap span."""
    out, i = list(items), 0
    while i < len(out):
        if out[i][0] != 'box': i += 1; continue
        j = i                                            # boxes in a row with ", " between them
        while j + 2 < len(out) and out[j + 1][0] == 't' and re.fullmatch(r'\s*,\s*', out[j + 1][1]) and out[j + 2][0] == 'box': j += 2
        pre = out[i - 1] if i and out[i - 1][0] == 't' else None
        post = out[j + 1] if j + 1 < len(out) and out[j + 1][0] == 't' else None
        mb = _SEQ_BEFORE.search(pre[1]) if pre else None
        ma = _SEQ_AFTER.match(post[1]) if post else None
        if not mb and not ma: i = j + 1; continue
        toks = ([('t', mb.group(0))] if mb else []) + [('box', x[1]) if x[0] == 'box' else ('t', x[1].lstrip()) for x in out[i:j + 1]] \
            + ([('t', ma.group(0).lstrip())] if ma else [])
        new = ([('t', pre[1][:mb.start()])] if mb else []) + [('seq', toks)] + ([('t', post[1][ma.end():])] if ma else [])
        a, b = (i - 1 if mb else i), (j + 2 if ma else j + 1)
        out[a:b] = new; i = a + len(new)
    return out


def seq_fact(it):
    """A quick fact that is a sequence with its blank at the end ("20, 30, 40,"; warmup/render.py form seq): its line with
    the blank, drawn in the question line (paper.js seqFact); else ''."""
    if it.get('choices') or it.get('svg') or it.get('image') or it.get('work') is not None and isinstance(it.get('work'), str) \
            or it.get('kind') == 'fraction':
        return ''
    al, pr = it.get('answer_line') or '', plain(it.get('prompt'))
    if it.get('display') == 'seq' and '___' in al: return al
    if not al and re.fullmatch(r'(?:\d[\d,.]*\s*,\s*){2,}', pr): return pr + ' ___'
    return ''


# ------------------------------------------------------------------------------------------------ one card
class Card:
    """A question card as paper.js card() draws it, ready to be measured at any width."""

    def __init__(self, it, grade, sec=''):
        self.g = grade
        self.chart = False        # a chart or grid beside the question (paper.js .pp-side): the full row
        self.col = 0              # a column addition or subtraction (paper.js .pp-column): its digit columns
        self.dw = DIGIT_MM.get(grade, 12)
        young = grade in ('PK', 'K') and CAL['young_font']   # paper.js --pf and --lf: 17 and 19 pt for PK4 and K, else 15 and 17
        self.pf, self.lf = (17, 19) if young else (15, 17)
        self.prompt = plain(it.get('prompt'))
        # the question line (paper.js .pp-pr): the prompt and the work's run-on words (workParts lead), as its lines (a
        # <br> starts a line; a stacked fraction is its wider number); head_x: a stacked fraction makes its line taller
        self.head, self.head_x, self.head_text = [self.prompt], 0.0, self.prompt
        self.figs = []            # [fig]
        self.fpic = None          # a quick fact's small picture: (height mm, aspect)
        self.span = 1             # columns of the facts grid the fact takes at least (item pic_span, with a picture only)
        self.side = bool(CAL['fside']) and grade in ('PK', 'K', 'G1', 'G2')   # paper.js body.pfside: picture beside the box
        self.ans = []             # answer blocks: ('aline', [items...]) ('frac', fb) ('ol', [texts]) ('circle', [faces]) ('pcx', info) ('clk', n) ('wl',) ('cpic', [parts])
        self.line = 0             # the answer line's length as fitPrint counts it (text + 4 per digit space)
        self.order = []           # the card's blocks after the question line, in order: 'fig' or an answer block's kind
        work = it.get('work') if isinstance(it.get('work'), str) else None
        svg = it.get('svg') or ''
        # a sequence fact (M13): its line with the box is the question line, no answer line under it
        sq = seq_fact(it)
        self.seqf = re.sub(r'(_{3,})\s+(?=,)', r'\1', sq) if sq else ''
        try: self.seqn = max(int(float(it.get('boxes') or 0)), 1) if not isinstance(it.get('boxes'), list) else 1
        except (TypeError, ValueError): self.seqn = 1
        if sq:
            self.head = [self.seqf]
        elif work is not None:
            self._work(svg, work)
        else:
            ph = float(it.get('pic_mm') or 0)
            if svg and ph:                            # a quick fact's picture (paper.js .pp-fpic): ph mm tall, above the answer
                m = re.match(r'<svg\b[^>]*?\bwidth="([\d.]+)"[^>]*?\bheight="([\d.]+)"', svg)
                self.fpic = (ph, float(m.group(1)) / float(m.group(2)) if m else 1)
                # pic_span 2 (5 Dec): the fact takes 2 columns of the facts grid, so a wide picture (a ten frame, a long
                # dot row) has its answer box beside it (paper.js data-span, lay() gfSpan)
                try: self.span = max(int(it.get('pic_span') or 1), 1)
                except (TypeError, ValueError): self.span = 1
            elif svg:
                f = fig_of(svg)
                if f: self.figs.append(f); self.chart = is_chart(svg, self.prompt)
            ch = it.get('choices') if isinstance(it.get('choices'), list) else []
            m = _COL.match(self.prompt) if CAL['column'] and grade in ('G2', 'G3', 'G4', 'G5') and not svg and not it.get('image') \
                and not ch and not re.search('fact', sec or '', re.I) and not it.get('fluency') else None
            a_, b_ = (m.group(1).replace(',', ''), m.group(3).replace(',', '')) if m else ('', '')
            if m and len(a_) >= 3 and len(b_) >= 3:
                # paper.js columnOf(): "Add." or "Subtract.", the numbers in place value columns, the answer row under a line
                try: nb = int(float(it.get('boxes') or 0)) if not isinstance(it.get('boxes'), list) else 0
                except (TypeError, ValueError): nb = 0
                self.col = max(len(a_), len(b_), nb)
                self.prompt = self.head_text = 'Add.' if '+' in m.group(2) else 'Subtract.'; self.head = [self.prompt]
                self.ans.append(('col', self.col))
            else:
                self._answer(it)
            self.order = ['fig'] * len(self.figs) + [a[0] for a in self.ans]
        self.plain = not self.figs and not any(a[0] in ('ol', 'circle', 'pcx', 'clk', 'wl', 'chs', 'cpic', 'col') for a in self.ans)
        fill = self.head_text in ('Fill in the box.', 'Write <, > or =.')
        # paper.js data-fact: a quick fact's answer line up to 24 (a 6-digit box; 5 Dec), PK4 and K up to 18 (2 digits)
        lmax = 18 if grade in ('PK', 'K') else 24
        self.fact = 1 if self.plain and not fill and self.line <= lmax else 2 if self.plain and fill and self.line <= 40 else 0
        w = 0
        for f in self.figs: w = max(w, fig_minw(f))
        for a in self.ans:
            if a[0] == 'pcx':
                p = a[1]; n = p['nc']                 # paper.js minw: the choices themselves (.pp-chsvg)
                w = max(w, 40 if p['kind'] == 'stack' else 2 * 20 + 3 if p['kind'] == 'p2' else n * 25 + (n - 1) * 3)
            elif a[0] == 'clk':
                n = a[1]; w = max(w, n * 45 + (n - 1) + 3 - 6)
            elif a[0] == 'cpic':                      # paper.js minw: the pictures side by side, 1 mm padding each, 2 mm apart
                pw = [max([PIC_MM * v for k, v in f if k == 'pic'] or [0]) + 2 for f in a[1]]
                w = max(w, min(sum(pw) + (len(pw) - 1) * 2, 186))
        if self.chart: w = max(w, 150)                # paper.js: question left, drawing right, the full row
        self.minw = math.ceil(w + 6) if w else 0

    # the answer of an item with no paper HTML (card(), not o.parts)
    def _answer(self, it):
        kind, ch = it.get('kind') or '', it.get('choices') if isinstance(it.get('choices'), list) else []
        fb = it.get('frac_boxes') if isinstance(it.get('frac_boxes'), list) else None
        if kind == 'fraction' and fb:
            self.ans.append(('frac', fb)); self.line = 4 * (fb[0] + fb[1] + fb[2])
        elif kind == 'circle':
            self._circle(ch)
        elif ch:
            self.ans.append(('ol', ch))
        else:
            # paper.js digitBox(o.boxes): at least one cell (0 or no boxes: one cell, never the wide box a work's data-n 0 is)
            try: n = max(int(float(it.get('boxes') or 0)), 1)
            except (TypeError, ValueError): n = 1
            al = it.get('answer_line') or ''
            sg = seq_split(al) if al else []
            if any(q for _, q in sg):
                # a sequence with its box in the missing place (M13): the run is one unbreakable item (paper.js .pp-seq)
                items, k = [], 0
                for t, q in sg:
                    if not q:
                        if t.strip(): items.append(('t', t))
                        continue
                    toks = []
                    for j, x in enumerate(re.split(r'(_{3,})', t)):
                        if j % 2: toks.append(('box', n if k == 0 else 1)); k += 1
                        elif x: toks.append(('t', x))
                    items.append(('seq', toks))
                self.ans.append(('aline', items))
                self.line = len(re.sub(r'_{3,}', '', al)) + 4 * (max(n, 1) + max(k - 1, 0))
            elif al:
                parts = re.split(r'_{3,}', al, maxsplit=1)
                items = []
                if parts[0].strip(): items.append(('t', parts[0]))
                if len(parts) > 1:
                    items.append(('box', n))
                    if parts[1].strip(): items.append(('t', parts[1]))
                self.ans.append(('aline', items))
                self.line = len(''.join(parts)) + 4 * max(n, 1)
            else:
                self.ans.append(('aline', [('box', n)])); self.line = 4 * max(n, 1)

    def _circle(self, ch):
        if any(is_pic_ch(c) for c in ch):            # pictures with their numbers (paper.js picFace)
            self.ans.append(('cpic', [pic_face(c) if is_pic_ch(c) else [('num', plain(c))] for c in ch])); return
        svgs = [c for c in ch if is_svg(c)]
        if svgs:
            body = ''.join(ch)
            if is_clock(body):
                self.ans.append(('clk', len(svgs))); return
            ars = [(_svg_info(s) or {'ar': 1})['ar'] for s in svgs]
            # paper.js counts the choices' outer <svg>s (from 7f699cee1; before, nested ones too: CAL nest 1)
            ar = max(ars); n = sum(s.count('<svg') for s in svgs) if CAL['nest'] else len(svgs)
            kind = 'stack' if ar > 4 else 'p2' if n >= 4 and ar <= 1.6 else 'side'
            self.ans.append(('pcx', {'n': n, 'nc': len(svgs), 'ar': ar, 'kind': kind}))
        else:
            self.ans.append(('circle', ch))

    def _work(self, svg, work):
        root = dom((f'<div class="vis">{svg}</div>' if svg else '') + work)
        for el in self._blocks(root, root.kids[0] if svg and root.kids else None):
            if 'vis' in el.cls() or el.tag == 'svg':
                svs = [el] if el.tag == 'svg' else self._top_svgs(el)
                for sv in svs:
                    f = fig_of(self._ser(sv), replace_clock=False)
                    if f: self.figs.append(f); self.order.append('fig')
                continue
            if 'choices' in el.cls():
                self.ans.append(('chs', [x.textc().strip() for x in el.find(lambda k: 'ch' in k.cls())])); self.order.append('chs'); continue
            if 'wline' in el.cls():
                self.ans.append(('wl',)); self.order.append('wl'); continue
            items, txt, cells = [], [], 0
            for k in el.kids:
                if k.tag is None: txt.append(k.text); continue
                c = k.cls()
                if 'box' in c:
                    n = int(k.attrs.get('data-n') or 0); items.append(('box', n)); cells += max(n, 1); continue
                if txt: items.append(('t', ''.join(txt))); txt = []
                if 'pick' in c: items.append(('pick', k.textc()))
                elif k.tag == 'svg':
                    f = _svg_info(self._ser(k)) or {'ar': 1}; items.append(('isvg', f['ar']))
                elif k.tag == 'p': items.append(('p', k.textc()))
                elif 'sfrac' in c:                            # a lesson-data fraction (paper.js .sfrac, 5 Dec): top over bottom
                    parts = []
                    for part in [z for z in k.kids if z.tag is not None]:
                        bs = [int(b.attrs.get('data-n') or 0) for b in part.find(lambda z: 'box' in z.cls())]
                        cells += sum(max(n, 1) for n in bs)
                        parts.append(('box', bs[0]) if bs else ('t', part.textc().strip()))
                    items.append(('sfrac', parts))
                else:
                    sub = [b for b in k.find(lambda z: 'box' in z.cls())]
                    if sub:                                   # boxes inside a span (sfrac): the print CSS does not stack them, so they sit side by side
                        ns = [int(b.attrs.get('data-n') or 0) for b in sub]; cells += sum(max(n, 1) for n in ns)
                        items.append(('vboxes', ns))
                    else: items.append(('t', k.textc()))
            if txt: items.append(('t', ''.join(txt)))
            items = _seq_items(items)                         # M13: a sequence and its boxes, one unbreakable run
            items = [x for x in items if not (x[0] == 't' and not x[1].strip())]
            self.ans.append(('aline', items)); self.order.append('aline')
            text = el.textc()
            self.line = max(self.line, len(text) + 4 * cells)

    _BLOCK = re.compile(r'(p|div|ul|ol|table|h[1-6]|svg)$', re.I)

    def _blocks(self, root, pic):
        """paper.js workParts (5 Dec): the work's blocks in order. The run-on words before the work's first block (pic:
        the item's own drawing, before the work, does not count), with no answer box, word to circle or drawing in them,
        finish the question line (lead: "Write 7 tenths" <br> "as a decimal.", "Is" "1/2 shaded? Circle."); any other run
        of words between the blocks is one answer line of its own ("<box> sides."), its <br>s at either end dropped.
        Before, only the elements were read: the text between them was not printed."""
        out, run = [], []

        def end():
            br = bool(run) and run[0].tag == 'br'
            while run and run[0].tag == 'br': run.pop(0)
            while run and run[-1].tag == 'br': run.pop()
            if any(k.tag is not None or k.text.strip() for k in run):
                p = _Node('p'); p.kids = list(run)
                answer = p.find(lambda z: z.tag == 'svg' or 'box' in z.cls() or 'pick' in z.cls())
                if all(b is pic for b in out) and not answer: self._lead(p, br)
                else: out.append(p)
            run.clear()
        for k in root.kids:
            if k.tag is not None and Card._BLOCK.match(k.tag): end(); out.append(k)
            else: run.append(k)
        end()
        return out

    def _lead(self, p, br):
        """The run-on words on the question line (paper.js card: .pp-pr holds the prompt, then the lead): its lines grow."""
        segs = [''] if br else [self.head.pop() + ' ']
        frac = False

        def walk(n):
            nonlocal frac
            for k in n.kids:
                if k.tag is None: segs[-1] += k.text
                elif k.tag == 'br': segs.append('')
                elif 'sfrac' in k.cls():                  # stacked: as wide as its wider number, its line taller
                    frac = True; segs[-1] += max((z.textc().strip() for z in k.kids if z.tag is not None), key=len, default='')
                else: walk(k)
        walk(p)
        self.head += [re.sub(r'[ \t\n\r\f]+', ' ', s).strip() for s in segs]
        self.head_text = self.prompt + ("" if br else " ") + p.textc()
        if frac: self.head_x = max(self.head_x, 2 * 1.05 * self.pf * PT + .5 - 1.2 * self.pf * PT)

    def _head_lines(self, width):
        """Lines of the question line wrapped at width mm."""
        if self.seqf: return 1                        # a sequence fact's line never wraps (paper.js .pp-seq)
        return sum(nlines(s, width, 'andika-700', self.pf) for s in self.head)

    def _head_h(self, L):
        return max(8, L * self.pf * 1.2 * PT + .5 + self.head_x)

    @staticmethod
    def _top_svgs(el):
        out = []
        for k in el.kids:
            if k.tag is None: continue
            if k.tag == 'svg': out.append(k)
            else: out += Card._top_svgs(k)
        return out

    @staticmethod
    def _ser(n):
        if n.tag is None: return _html.escape(n.text, quote=False)
        a = ''.join(f' {k}="{_html.escape(str(v or ""))}"' for k, v in n.attrs.items())
        return f'<{n.tag}{a}>' + ''.join(Card._ser(k) for k in n.kids) + f'</{n.tag}>'

    # ---------------------------------------------------------------- measuring
    def box(self, n, dw, gf):
        """(width, height) of a joined digit box: n cells var(--dw) wide; the dashed line between cells (2px) is inside
        each cell's width (box-sizing: border-box), the box's own border (2.5px) is outside."""
        n = max(n or 1, 1)
        return n * dw + CAL['cell_border'] * (n - 1) * 2 * PX + 5 * PX, dw * (1.05 if gf else 1.12) + 5 * PX

    def aline_items(self, items, dw, gf):
        out = []
        for k, v in items:
            if k == 'box':
                if v: w, h = self.box(v, dw, gf)
                else: w, h = 3 * dw + 5 * PX, dw * (1.05 if gf else 1.12) + 5 * PX
                out.append((w, h, None, None, None))
            elif k == 't':
                t = _text_item(v, pt=self.lf)
                if t: out.append(t)
            elif k == 'pick':
                out.append((tw(v, 'andika-700', self.lf) + 5.2 + 3 * PX + 1.6, self.lf * 1.5 * PT + 3 * PX, None, None, None))
            elif k == 'isvg':
                out.append((12 * v, 12, None, None, None))
            elif k == 'seq':                           # a sequence run with its boxes (M13): one piece, never wrapped
                w, h = 0.0, lh('andika-400', self.lf)
                for tk, tv in v:
                    if tk == 'box': bw, bh = self.box(tv, dw, gf); w += bw + .6; h = max(h, bh)
                    else: w += tw(tv, 'andika-400', self.lf)
                out.append((w, h, None, None, None))
            elif k == 'vboxes':
                bs = [self.box(n, dw, gf) for n in v]
                out.append((sum(b[0] for b in bs) + 2 * PX * (len(bs) - 1), max(b[1] for b in bs) + .5, None, None, None))
            elif k == 'sfrac':                         # stacked: each part a box or a line at line-height 1.05, a .5 mm bar
                ws, hs = [], []
                for pk, pv in v:
                    if pk == 'box': w, h = self.box(pv, dw, gf)
                    else: w, h = tw(pv, 'andika-400', self.lf), self.lf * 1.05 * PT
                    ws.append(w + .24 * self.lf * PT); hs.append(h)
                out.append((max(ws or [0]) + .16 * self.lf * PT, sum(hs) + .5, None, None, None))
            elif k == 'p':
                t = _text_item(v, pt=self.lf)
                out.append((10 ** 6, (t[1] if t else 0) + 2 * self.lf * PT, None, None, None))
        return out

    @staticmethod
    def _fr_w(c, pt):
        """A stacked fraction choice's width in .pp-circle (paper.js frFace): the rule .pp-circle span {padding: 0 2mm}
        pads the choice's span, its .pp-fr span and its .frac span alike (12 mm), plus .frac's margin and its digits'
        padding (.15em each side, each), the whole number and the wider of top and bottom."""
        m = fr_face(c)
        if not m: return 24
        e = pt * PT
        return 12 + .6 * e + tw(m[0], 'andika-400', pt) + max(tw(m[1], 'andika-400', pt), tw(m[2], 'andika-400', pt))

    def ans_h(self, a, inner, dw, gf=False, cw=None):
        """(height, [(minimum, full) of its picture choices]) of one answer block."""
        k = a[0]
        if k == 'aline':
            its = self.aline_items(a[1], dw, gf)
            its = [(min(w, inner) if txt is None else w, h, txt, f, p) for w, h, txt, f, p in its]
            return (flow(its, inner, 2, .5 if gf else 1) if its else 0), []
        if k == 'frac':
            fb = a[1]; bw, bh = self.box(fb[1], dw, gf)
            h = 2 * bh + 2 + .6 * 1
            if fb[0]: h = max(h, self.box(fb[0], dw, gf)[1])
            return h + CAL['frac_add'], []
        if k == 'ol':
            lhh = lh('andika-400', self.lf)
            tot = 0
            for c in a[1]:
                if is_svg(c):
                    f = _svg_info(c) or {'ar': 1}; tot += max(7, min(30, min(30, inner - 10) / f['ar']))
                elif is_pic_ch(c):
                    fc = pic_face(c); tot += max(7, sum(PIC_MM if k2 == 'pic' else self.lf * 1.15 * PT for k2, v in fc) + len(fc) - 1)
                elif fr_face(c): tot += max(7, 2 * self.lf * 1.05 * PT + .5)
                else: tot += max(7, nlines(plain(c), inner - 10, 'andika-400', self.lf) * lhh)
            return tot + .8 * (len(a[1]) + 1) + CAL['ol_add'] * len(a[1]), []
        if k in ('circle', 'chs'):
            pt = self.lf * 1.6; its = []
            for c in a[1]:
                if fr_face(c):
                    its.append((self._fr_w(c, pt), 2 * pt * 1.05 * PT + .5, None, None, None))
                else:
                    s = plain(c); w = tw(s, 'andika-400', pt) + 4
                    # wider than the line: the span (max-width 100%, padding 0 2mm) wraps its words 4 mm inside the line
                    if w > inner: its.append((inner, nlines(s, inner - 4, 'andika-400', pt) * lh('andika-400', pt), None, None, None))
                    else: its.append((w, lh('andika-400', pt) * CAL['circ_lh'], None, None, None))
            return flow(its, inner, 2, 2), []
        if k == 'cpic':
            # paper.js .pp-chpic: each choice a column (its picture 12 mm tall, at most the line's width; its number at
            # the answer line's size, line-height 1.15; 1 mm apart), 1 mm padding each side, flex-wrapped 2 mm apart
            nh = self.lf * 1.15 * PT; its = []
            for f in a[1]:
                ws = [min(PIC_MM * v, inner - 2) if k2 == 'pic' else tw(v, 'andika-400', self.lf) for k2, v in f]
                hs = [PIC_MM if k2 == 'pic' else nh for k2, v in f]
                its.append((min(max(ws or [0]) + 2, inner), sum(hs) + (len(hs) - 1) * 1, None, None, None))
            return flow(its, inner, 2, 2), []
        if k == 'clk':
            per = max(1, int((inner + 1) // 46))
            r = math.ceil(a[1] / per)
            return r * 45 + (r - 1) * 1, []
        if k == 'pcx':
            p = a[1]; n, ar = p['n'], p['ar']; c8 = (cw if cw is not None else inner + 6) - 8
            if p['kind'] == 'stack':
                return (n - 1) * 2 + CAL['pcx_rest'], [(n * min(c8, 40) / ar + (n - 1) * 2, n * min(c8, 150) / ar + (n - 1) * 2)]
            if p['kind'] == 'p2':
                r = math.ceil(n / 2); per = (c8 - 3) / 2
                return (r - 1) * 2 + CAL['pcx_rest'], [(r * 20 / ar + (r - 1) * 2, r * min(per, 45) / ar + (r - 1) * 2)]
            per = (c8 - (n - 1) * 3) / n
            return CAL['pcx_rest'], [(25 / ar, max(min(per, 45) / ar, 25 / ar))]
        if k == 'wl':
            return 10 + .4, []
        if k == 'col':
            # .pp-column (font .72 --dw, rows line-height 1.15, 1 mm margins): the 9 pt place value heads (line-height 1.6),
            # two number rows, the .6 mm rule with .8 mm margins, the answer row's joined box
            dw = COL_MM.get(self.g, dw)                # G2 paper (Tim, 5 Dec): column digits 1.2 cm (paper.js COL_DW)
            return 2 + 9 * 1.6 * PT + 2 * .72 * dw * 1.15 + .6 + 1.6 + self.box(a[1], dw, gf)[1], []
        return 0, []

    def height(self, W, gf=False, young=False):
        """(height without drawings, [(minimum, full) of each drawing], too narrow) of the card W mm wide (outer width)."""
        if gf: return self._fact_h(W, young), [], False
        cw = W - 1                                     # clientWidth (inside the border)
        inner = W - 7 if not any(a[0] == 'clk' for a in self.ans) else W - 4
        dw = self.dw
        if self.fact == 1:
            return self._fact1(inner, dw, False, 3, 1.2) + 5 + CAL['fact1_add'], [], False
        L = self._head_lines(inner - 10.5)
        ch = self._head_h(L)
        if self.chart and self.figs:
            # paper.js .pp-side: the question and its answer in the left 40% (4 mm gap), the drawing on the right as tall as
            # the card, at least 55 mm (or its full height), at most 110 mm and 58% of the card wide; the card is the taller
            # of its words and the drawing (+6 mm): f[2] = rest - 6, so the drawing adds what it is taller than that
            lw = (cw - 6) * .4
            L = self._head_lines(lw - 10.5); rest = 5 + self._head_h(L) + CAL['card_add']
            for a in self.ans: rest += 1.2 + self.ans_h(a, lw, dw, cw=lw + 6)[0]
            f = self.figs[0]; ar = f['ar'] or 1
            w = min(cw * .58 / ar, 110); m = min(55, w); lab = f['lab'] * 3.5     # its labels at 3.5 mm at least
            m, w = max(m, lab), max(w, lab)
            return rest, [(m + CAL['fig_add'], w + CAL['fig_add'], rest - 6)], False
        sd = self.beside(W)
        if sd:
            # the drawing beside its answer line (paper.js .pbside): the question line, then the drawing and the answer line
            # side by side; the drawing adds only what it is taller than the answer line, and grows only as wide as the
            # card leaves beside the answer line
            aw, ah, avail = sd
            m, w, nw = fig_min(self.figs[0], avail + 8)
            return 5 + ch + CAL['card_add'] + 1.2 + ah, [(m + CAL['fig_add'], w + CAL['fig_add'], ah)], nw
        rest, figs, narrow = 5 + ch + CAL['card_add'], [], False
        if self.fpic: rest += 1.2 + self.fpic[0]
        for f in self.figs:
            m, w, nw = fig_min(f, cw); rest += 1.2; figs.append((m + CAL['fig_add'], w + CAL['fig_add'])); narrow = narrow or nw
        for a in self.ans:
            h, fs = self.ans_h(a, inner, dw, cw=cw)
            rest += 1.2 + h; figs += fs
        return rest, figs, narrow

    def aline_w(self, a, dw):
        """An answer block's width on one line: an answer line (its items and the 2 mm gaps between them), a fraction (its
        boxes), lettered choices (the letter, 3 mm and the widest choice), words to circle (each word, 2 mm apart)."""
        if a[0] == 'ol':
            return 7 + 3 + max([tw(plain(c), 'andika-400', self.lf) for c in a[1]] or [0])
        if a[0] in ('circle', 'chs'):
            pt = self.lf * 1.6
            ws = [self._fr_w(c, pt) if fr_face(c) else tw(plain(c), 'andika-400', pt) + 4 for c in a[1]]
            return sum(ws) + 2 * max(len(ws) - 1, 0)
        if a[0] == 'frac':
            fb = a[1]
            return (self.box(fb[0], dw, False)[0] + 2 if fb[0] else 0) + 1.5 + max(self.box(fb[1], dw, False)[0], self.box(fb[2], dw, False)[0])
        its = self.aline_items(a[1], dw, False)
        return sum(x[0] for x in its) + 2 * max(len(its) - 1, 0) if its else 0

    def beside(self, W):
        """(answer's width, its height, the width left for the drawing) when the card puts its one drawing beside its one
        answer at outer width W (paper.js .pbside, G1 to G5, 5 Dec): the card is the question line, a drawing, then an
        answer line (a box, a sum with a box, a fraction's boxes), lettered choices in words or words to circle, and nothing
        else, and the drawing at its smallest (15 mm, a clock 45 mm, its labels at 3.5 mm) fits beside the answer kept on
        one line (each choice on one line). Else None."""
        if not CAL['bside'] or self.chart or self.g in ('PK', 'K') or self.fpic or len(self.figs) != 1 or len(self.ans) != 1: return None
        k = self.ans[0][0]
        if k not in ('aline', 'frac', 'ol', 'circle', 'chs') or self.order != ['fig', k]: return None
        if k == 'ol' and any(is_svg(c) or fr_face(c) for c in self.ans[0][1]): return None
        f = self.figs[0]
        aw = self.aline_w(self.ans[0], self.dw)
        avail = W - 9 - 3 - aw                  # paper.js want(): clientWidth - 8 mm, less the 3 mm gap and the answer line
        if max(45 if f['clock'] else 15, f['lab'] * 3.5) * (f['ar'] or 1) > avail - .3: return None
        return aw, self.ans_h(self.ans[0], W - 7, self.dw, cw=W - 1)[0], avail

    def _seq_wh(self, dw, gf):
        """(width, height) of a sequence fact's line (M13, paper.js seqFact): the numbers in the question's font and the
        joined box in the missing place (.3 mm margin each side), on one line."""
        parts = re.split(r'(_{3,})', self.seqf)
        w, h = 0.0, self.pf * 1.2 * PT
        for i, t in enumerate(parts):
            if not t: continue
            if i % 2:
                bw, bh = self.box(self.seqn if i == 1 else 1, dw, gf); w += bw + .6; h = max(h, bh)
            else: w += tw(t, 'andika-700', self.pf)
        return w, h

    def _fact1(self, inner, dw, gf, cgap, rgap):
        if self.seqf:                                 # the number, then the sequence with its box (one line, M13)
            return max(self._head_h(1), self._seq_wh(dw, gf)[1] + .5)
        chw = 8 + 2.5 + max(tw(s, 'andika-700', self.pf) for s in self.head)
        its = []
        for a in self.ans:
            if a[0] == 'aline': its += self.aline_items(a[1], dw, gf)
            elif a[0] == 'frac':                       # a fraction fact: the whole number's box, then the stacked boxes
                fb = a[1]
                if fb[0]: its.append(self.box(fb[0], dw, gf) + (None, None, None))
                (tw_, th), (bw_, bh) = self.box(fb[1], dw, gf), self.box(fb[2], dw, gf)
                its.append((max(tw_, bw_) + 1.5, th + bh + 2 + .6 + CAL['frac_add'], None, None, None))
        minc = max([w if t is None else max(tw(x, f, p) for x in (pieces(t) or [''])) for w, h, t, f, p in its] or [0])
        if chw + cgap + minc <= inner + .01 and not self.fpic:   # a picture (100% wide) puts the answer on its own line
            rem = inner - chw - cgap
            ah = flow([(min(w, rem) if t is None else w, h, t, f, p) for w, h, t, f, p in its], rem, 2, .5 if gf else 1) if its else 0
            return max(self._head_h(len(self.head)), ah)
        L = self._head_lines(inner - 10.5)
        if self.fpic and self.side:
            # PK4 to G2 (paper.js .pfside): the prompt on its own line (flex-basis 100%), then the picture (its own width,
            # at most the card's) and the answer line (flex: 1) on one line, centered, when the picture, the column gap
            # and the answer line's widest item fit the card; else the picture centered on its own line, the answer below
            pw = min(self.fpic[0] * self.fpic[1], inner)
            ch = self._head_h(L)
            sg = 8 if gf and self.span > 1 else cgap      # a fact on 2 columns: the pair centered, 8 mm apart (paper.js data-span)
            if pw + sg + minc <= inner + .01:
                rem = inner - pw - sg
                ah = flow([(min(w, rem) if t is None else w, h, t, f, p) for w, h, t, f, p in its], rem, 2, .5 if gf else 1) if its else 0
                return ch + rgap + max(self.fpic[0], ah)
        ch = self._head_h(L) + (rgap + self.fpic[0] if self.fpic else 0)
        ah = flow([(min(w, inner) if t is None else w, h, t, f, p) for w, h, t, f, p in its], inner, 2, .5 if gf else 1) if its else 0
        return ch + rgap + ah

    def min_width(self, gf=False, young=False):
        """The card's narrowest outer width (mm) that holds its widest line: the number and the prompt's longest unbreakable
        run (no-break spaces keep a sum together), the widest answer box or word, a choice's widest word. paper.js lay()
        gives a card at least this width (2 quick-fact columns, or the full row)."""
        dw = (20 if young else 12) if gf else self.dw
        pad = 5 if gf else 4 if any(a[0] == 'clk' for a in self.ans) else 7
        w = 8 + 2.5 + (self._seq_wh(dw, gf)[0] if self.seqf else max([tw(x, 'andika-700', self.pf) for s in self.head for x in pieces(s)] or [0]))
        for a in self.ans:
            if a[0] == 'aline':
                for iw, _, t, f, p in self.aline_items(a[1], dw, gf):
                    if iw < 10 ** 5: w = max(w, iw if t is None else max([tw(x, f, p) for x in pieces(t)] or [0]))
            elif a[0] == 'frac':
                fb = a[1]; bw = max(self.box(fb[1], dw, gf)[0], self.box(fb[2], dw, gf)[0]) + 1.5
                w = max(w, bw + (self.box(fb[0], dw, gf)[0] + 2 if fb[0] else 0))
            elif a[0] == 'ol':
                for c in a[1]:
                    if not is_svg(c): w = max(w, 10 + max([tw(x, 'andika-400', self.lf) for x in pieces(plain(c))] or [0]))
            elif a[0] == 'cpic':                       # the numbers (the pictures shrink to the line: minw keeps their room)
                for f in a[1]:
                    w = max([w] + [tw(v, 'andika-400', self.lf) + 2 for k2, v in f if k2 == 'num'])
            elif a[0] in ('circle', 'chs'):
                for c in a[1]:
                    if fr_face(c) and a[0] == 'circle': w = max(w, self._fr_w(c, self.lf * 1.6))
                    elif not is_svg(c): w = max(w, max([tw(x, 'andika-400', self.lf * 1.6) for x in pieces(plain(c))] or [0]) + 4)
        return max(w + pad, self.fpic[0] * self.fpic[1] + 5 if self.fpic else 0)    # paper.js data-pw

    def _fact_h(self, W, young):
        inner = W - 5
        dw = 20 if young else 12
        if self.fact == 1:
            return self._fact1(inner, dw, True, 2, .8) + 3.4 + CAL['gf_add']
        L = self._head_lines(inner - 10.5)
        if CAL['fill1'] and not young and not self.fpic and L == 1 and len(self.ans) == 1 and self.ans[0][0] == 'aline':
            # G1 to G5 (paper.js .gf data-fact 2, 5 Dec): the sentence beside "Fill in the box." when the whole sentence
            # fits there on one line; else on its own line under it, as before
            its = self.aline_items(self.ans[0][1], dw, True)
            aw = sum(x[0] for x in its) + 2 * max(len(its) - 1, 0)
            if its and 8 + 2.5 + max(tw(s, 'andika-700', self.pf) for s in self.head) + 2 + aw <= inner + .01:
                return max(self._head_h(1), max(x[1] for x in its)) + 3.4 + CAL['gf_add']
        ch = self._head_h(L) + (.8 + self.fpic[0] if self.fpic else 0)
        ah = 0
        for a in self.ans:
            ah += self.ans_h(a, inner, dw, gf=True)[0]
        return ch + .8 + ah + 3.4 + CAL['gf_add']


# ------------------------------------------------------------------------------------------------ the page
def gf_spans(cards, young, n):
    """Columns each quick fact takes in a facts grid n to a row (paper.js lay(): a Fill in the box fact spans 2, a fact
    with pic_span 2 too; a fact wider than its column(s) spans 2, or the row)."""
    col = (BODY_W - (n - 1) * CAL['gap']) / n
    out = []
    for cd in cards:
        s = min(max(2 if cd.fact == 2 else 1, cd.span), n)
        if CAL["minc"]:
            mw = cd.min_width(True, young)
            if mw > s * col + (s - 1) * CAL["gap"] + .3: s = 2 if mw <= 2 * col + CAL["gap"] + .3 else n
        out.append(s)
    return out


def gf_place(spans, n, dense=None):
    """CSS grid auto-placement of cards with these spans, n to a row: [(row, col)] in card order. Sparse (the player's
    .gf since 4 Dec): each card goes at or after the one before, so the reading order is the number order. Dense (the
    player before, CAL dense=1): each card goes in the first gap it fits, which can read a later number first."""
    dense = CAL['dense'] if dense is None else dense
    occ, out, cur = set(), [], (0, 0)

    def free(r, c, s): return c + s <= n and all((r, c + j) not in occ for j in range(s))
    for s in spans:
        r, c = (0, 0) if dense else cur
        while not free(r, c, s):
            c += 1
            if c >= n: r, c = r + 1, 0
        for j in range(s): occ.add((r, c + j))
        out.append((r, c)); cur = (r, c + s)
    return out


def _gf_height(cards, young, n=None):
    n = n or (3 if young else 4)
    col = (BODY_W - (n - 1) * CAL['gap']) / n
    rows = {}
    spans = gf_spans(cards, young, n)
    for cd, s, (r, _) in zip(cards, spans, gf_place(spans, n)):
        w = s * col + (s - 1) * CAL['gap']
        rows[r] = max(rows.get(r, 0), cd.height(w, gf=True, young=young)[0])
    hs = [rows[r] for r in sorted(rows)]
    return sum(hs) + CAL['gap'] * (len(hs) - 1)


def gf_orders(cards, young):
    """Other orders of the quick facts that may pack the facts grid tighter (lists of indexes into cards): the reading
    order the old dense flow gave, 4 and 3 to a row, the wide facts first or last, the facts with a picture (the
    tall ones) together, first or last, and (PK4 to G2, a picture beside its box) the facts by their height."""
    out, k = [], range(len(cards))
    pic = [1 if cd.fpic else 0 for cd in cards]
    for n in ((3,) if young else (4, 3)):
        sp = gf_spans(cards, young, n)
        pl = gf_place(sp, n, dense=True)
        out += [sorted(k, key=lambda i: pl[i]), sorted(k, key=lambda i: -sp[i]), sorted(k, key=lambda i: sp[i])]
        if any(pic):
            out += [sorted(k, key=lambda i: (s1 * pic[i], s2 * sp[i])) for s1 in (-1, 1) for s2 in (-1, 1, 0)]
        if any(pic) and any(cd.side for cd in cards):
            # PK4 to G2, a picture beside its box: a fact is tall (a picture on its own line), middling (a picture beside
            # the box, or a prompt too long to share its line with the box) or short, so the facts of one height together
            col = (BODY_W - (n - 1) * CAL['gap']) / n
            h = [round(cd.height(sp[i] * col + (sp[i] - 1) * CAL['gap'], gf=True, young=young)[0], 1) for i, cd in enumerate(cards)]
            out += [sorted(k, key=lambda i: (s1 * h[i], s2 * sp[i])) for s1 in (-1, 1) for s2 in (-1, 1, 0)]
    seen, res = {tuple(k)}, []
    for o in out:
        if tuple(o) not in seen: seen.add(tuple(o)); res.append(o)
    return res


def gf_order_errors(P):
    """Facts grids whose printed reading order (row by row, left to right) is not the number order, 4 and 3 to a row
    (PK4 and K: 3): ['<section>, <n> to a row: <numbers in reading order>']. Empty when every grid reads in order."""
    g = str((P.get('paper') or {}).get('grade') or '').upper()
    young = g in ('PK', 'K')
    errs = []
    for s in P.get('sections') or []:
        its = s.get('items') or []
        cards = [Card(it, g) for it in its]
        if not (len(cards) >= 3 and all(c.fact for c in cards)): continue
        nums = [it.get('n') for it in its]
        for n in ((3,) if young else (4, 3)):
            pl = gf_place(gf_spans(cards, young, n), n)
            seen = [nums[i] for i in sorted(range(len(its)), key=lambda i: pl[i])]
            if seen != sorted(nums) or nums != list(range(nums[0], nums[0] + len(nums))):
                errs.append(f"{s.get('title')}, {n} to a row: {seen}")
    return errs


def _grid_rows(cards, n):
    """A review grid n to a row: (its height with the drawings at 0, its rows [[(rest, [(min, full)])]], too narrow)."""
    col = (BODY_W - (n - 1) * CAL['gap']) / n
    full = [cd.minw > col or (CAL["minc"] and cd.min_width() > col + .3) for cd in cards]
    rows, cur, run, narrow = [], [], 0, False
    for i, cd in enumerate(cards):
        if full[i]:
            if cur: rows.append(cur); cur = []
            rows.append([(cd, BODY_W)]); run = 0; continue
        run += 1
        end = i == len(cards) - 1 or full[i + 1]
        span = n - (run % n) + 1 if end and run % n else 1
        cur.append((cd, span * col + (span - 1) * CAL['gap']))
        if run % n == 0 or end: rows.append(cur); cur = []
    if cur: rows.append(cur)
    out, h0 = [], 0
    for r in rows:
        xs = []
        for cd, w in r:
            rest, figs, nw = cd.height(w)
            narrow = narrow or nw; xs.append((rest, figs))
        out.append(xs); h0 += max(x[0] for x in xs)
    return h0 + CAL['gap'] * (len(rows) - 1), out, narrow


def _grid_height(cards, n):
    """(height with drawings at their minimum, any drawing too narrow) of a review grid n to a row."""
    h0, rows, narrow = _grid_rows(cards, n)
    return h0 + sum(max(r + sum(_fadd(f, f[0]) for f in fs) for r, fs in xs) - max(r for r, _ in xs) for xs in rows), narrow


def _fadd(f, h):
    """What a drawing h mm tall adds to its card: all of it, or (beside its answer line, f[2]) what it is taller than the line."""
    return max(0.0, h - f[2]) if len(f) > 2 else h


def _layout(used, rows, room):
    """paper.js lay(): the need with every drawing at its minimum, whether it fits, and t, how far the drawings grow."""
    if CAL.get('stretch', 0):
        rows = [[(max(r for r, _ in xs), fs) for _, fs in xs] for xs in rows]

    def figH(f, h, cap): return max(f[0], min(h, f[1], cap))

    def capOf(x, f, capped): return max(x[0] * (1 if capped else 2), f[0]) / len(x[1])

    def total(h, capped):
        a = 0
        for xs in rows:
            h0 = max(x[0] for x in xs)
            h1 = max(x[0] + sum(_fadd(f, figH(f, h, capOf(x, f, capped))) for f in x[1]) for x in xs)
            a += h1 - h0
        return used + a

    need = total(0, True)
    fits = need <= room + PX

    def search(capped):
        lo, hi = 0.0, 400.0
        for _ in range(28):
            mid = (lo + hi) / 2
            if total(mid, capped) <= room: lo = mid
            else: hi = mid
        return lo
    h, capped = search(True), True
    if fits and total(400, True) <= room - 4: h, capped = search(False), False
    grown, n = 0.0, 0
    for xs in rows:
        for x in xs:
            for f in x[1]:
                v = figH(f, h, capOf(x, f, capped)); grown += (v - f[0]) / (f[1] - f[0]) if f[1] > f[0] else 1; n += 1
    return need, fits, grown / n if n else 1


def _strip_height(items):
    """The homework answer strip (student paper): 'Answers 1: 34 · 2: 83 ...' in Lexend 9 pt, wrapped, line-height 1.45."""
    if not items: return 0
    toks = [tw('Answers', 'lexend-700', 9) + 1.5]
    for i, (n, a) in enumerate(items):
        if i: toks.append(tw('·', 'lexend-400', 9))
        toks.append(tw(f'{n}: {a}', 'lexend-400', 9))
    sp = tw(' ', 'lexend-400', 9)
    lines, cur = 1, 0.0
    for t in toks:
        if cur and cur + sp + t > BODY_W + .01: lines += 1; cur = t
        else: cur = (cur + sp if cur else 0) + t
    return .4 + 1.2 + lines * 9 * 1.45 * PT + CAL['strip_add']


def _ans_text(it):
    ch = it.get('choices') if isinstance(it.get('choices'), list) else []
    a = it.get('answer')
    i = a if isinstance(a, int) and not isinstance(a, bool) else -1
    if 0 <= i < len(ch):
        if it.get('kind') == 'circle':
            return plain(it.get('paper_answer') or str(i + 1)) if is_svg(ch[i]) else plain_ch(ch[i])
        return 'ABCDEFGH'[i]
    a = it.get('paper_answer') if it.get('paper_answer') not in (None, '') else a
    return '' if a is None else plain(a)


def paper_fit(P):
    """The paper player's one-page fit for a paper JSON (awsaj-paper/1): need and room in mm, over = need - room."""
    p = P.get('paper') or {}
    g = str(p.get('grade') or '').upper()
    young = g in ('PK', 'K')
    secs = P.get('sections') or []
    # the title's small line: subtitle · Awsaj Academy · the read-aloud note (Lexend 9 pt, the page's width)
    note = 'The teacher reads every question aloud.' if (p.get('read_aloud_all') or young) else 'You may ask for any question to be read aloud.'
    small = ' · '.join(x for x in (p.get('subtitle') or '', p.get('unit') or '', 'Awsaj Academy') if x) + ' · ' + note
    room = CAL['room'] - CAL['small_line'] * nlines(small, BODY_W, 'lexend-400', 9)
    blocks, grids, gfs = [], [], []
    for s in secs:
        cards = [Card(it, g, s.get('title') or '') for it in s.get('items') or []]
        if s.get('title'): blocks.append(CAL['sbar'])
        gf = len(cards) >= 3 and all(c.fact for c in cards)
        if gf: blocks.append(None); gfs.append((len(blocks) - 1, cards))
        else: blocks.append(None); grids.append((len(blocks) - 1, cards))
    if p.get('kind') == 'homework':
        items = [it for s in secs for it in s.get('items') or []]
        blocks.append(_strip_height([(it.get('n'), _ans_text(it)) for it in items]))
    nG = len(grids)
    combos = [[3 if (k >> i) & 1 else 2 for i in range(nG)] for k in range(1 << nG)] if 0 < nG <= 4 else [[2] * nG, [3] * nG]
    res = []
    # paper.js best(): the quick facts 4 to a row, then 3 (PK4 and K: 3 only), each with every mix of the review blocks
    for fc, cmb in [(fc, c) for fc in ((3,) if young else (4, 3)) for c in combos]:
        bl, rows, narrow = list(blocks), [], False
        for i, cards in gfs: bl[i] = _gf_height(cards, young, fc)
        for (i, cards), n in zip(grids, cmb):
            h0, rs, nw = _grid_rows(cards, n); bl[i] = h0; rows += rs; narrow = narrow or nw
        used = sum(bl) + CAL['gap'] * (len(bl) - 1) + CAL['margin']
        need, fits_, t = _layout(used, rows, room)
        res.append({'need': need, 'room': room, 'over': need - room, 'narrow': narrow, 'ok': fits_ and not narrow, 't': t,
                    'cols': ''.join(map(str, cmb)) + ('f3' if fc == 3 and not young and gfs else '')})
    # paper.js best(): the first mix, replaced by a mix that fits (where the first does not) or lets the drawings grow
    # more; while none fits, by a mix that needs at least 1 mm less (so a paper over one page reports its smallest need)
    r = res[0]
    for x in res[1:]:
        if (x['ok'] and (not r['ok'] or x['t'] > r['t'] + .02)) or (not x['ok'] and not r['ok'] and x['need'] < r['need'] - 1): r = x
    return dict(r, fits=r['ok'], combos=res)


def over_mm(P):
    """What the paper is over one page (mm; 0 = it fits)."""
    r = paper_fit(P)
    return 0.0 if r['fits'] else round(max(r['over'], 0.1), 1)


# Calibration round 4 (the 2,824 G1 to G5 papers measured at 3bd3bcda4): no paper that spilled is predicted more than
# 1.3 mm under the browser, but a few papers that fit are predicted well under (the browser kept another mix of
# columns), so the scheduler still leans over: it keeps swapping while a paper has less than LEAN mm to spare.
LEAN = 5


def tightness(P):
    """mm over the room in the paper's tightest layout without a too-narrow drawing (negative: room to spare). It is
    at most 0 when the paper fits (to the browser's 1 px); the scheduler's swaps lower it."""
    r = paper_fit(P)
    xs = [x['over'] for x in r['combos'] if not x['narrow']]
    return min(xs) if xs else r['over']


def score(P):
    """The paper as the player lays it out (paper.js best(), paper_fit's chosen mix of columns, not the tightest mix): need
    minus room in mm (negative: room to spare). A paper that still goes onto 2 pages scores above every paper that fits:
    at least 0.1, and 20 more when its chosen mix has a drawing too narrow. G1 to G5 scheduler (5 Dec); PK4 and K keep
    tightness()."""
    r = paper_fit(P)
    if r['ok']: return r['over']
    return max(r['over'], 0.0) + .1 + (20 if r['narrow'] else 0)


def card_mm(it, grade, W=95):
    """A player item's height (mm) in a card W mm wide (outer), its drawings at their minimum size."""
    rest, figs, _ = Card(it, grade).height(W)
    return rest + sum(_fadd(f, f[0]) for f in figs)


# ------------------------------------------------------------------------------------------------ pilot HTML rows
# The pilot HTML pages (render.warm_page, home_page) still size their card rows with this older fixed-width model.
PAGE = 297 - 10 - 12 - 2
HEAD = 30.5
SEC = 10
BAND = 13.5
FAM = 9.5
BOXMM = DIGIT_MM
DEFAULT_PIC = 22


def chars_per_line(card_mm, px=21):
    return max(8, int(card_mm / (px * .2646 * .5)))


def lines(text, card_mm, px=21):
    words, n, cur = (text or '').split(), 1, 0
    cpl = chars_per_line(card_mm - 12, px)
    for w in words:
        if cur and cur + 1 + len(w) > cpl: n += 1; cur = len(w)
        else: cur += (1 if cur else 0) + len(w)
    return n


def card_need(it, card_mm, grade, home=False):
    a = it['answer']; t = a['type']
    need = 6.5 + lines(it.get('prompt', ''), card_mm, 19 if home else 21) * (6.5 if home else 7.2)
    pic = it.get('min_h_mm') or (DEFAULT_PIC if it.get('picture') else 0)
    if t == 'circle' and any(str(o).lstrip().startswith('<svg') for o in a['options']):
        pic = max(pic, it.get('min_h_mm') or 24)
    if t == 'work':
        w = a.get('work', '')
        pic = max(pic, 22 if '<svg' in w else 0)
        need += 4 + 12 * len(re.findall(r'<p\b', w)) + (9 if 'class="ch"' in w else 0)
    elif t in ('digits', 'sign'):
        need += (home_box(grade) if home else min(BOXMM[grade], 15)) + 3
    elif t == 'fraction':
        need += 2 * (9 if card_mm < 70 else 11) + 6
    elif t == 'choice':
        need += 9 if card_mm < 70 else 9 * len(a['options'])
    elif t == 'circle' and not pic:
        need += 16
    return need + pic + (4 if pic else 0) + 2


def fact_need(f, card_mm, grade, support, box=None):
    txt = f['expr'] if isinstance(f['expr'], str) else 'x' * 8
    n_lines = 1 if f.get('form') in ('count',) else min(4, lines(txt, card_mm, 19))
    pic = (12.5 if f.get('form') != 'count' else 24) if f.get('pic') and support else 0
    tall = 14 if f.get('form') in ('div-bar', 'div-bracket') else 0
    return 8 + n_lines * 8.2 + pic + tall + (box or min(BOXMM[grade], 15)) + 4


def home_box(grade):
    return 20 if grade in ('PK', 'K') else 12


def facts_height(facts, grade, support, cols, box=None):
    card_mm = (188 - (cols - 1) * 2.5) / cols
    rows = [facts[i:i + cols] for i in range(0, len(facts), cols)]
    return sum(max(fact_need(f, card_mm, grade, support, box) for f in r) + 2 for r in rows)


def home_cols(grade, nf):
    return nf if grade in ('PK', 'K') else (4 if nf == 8 else 3)


def home_rows(H):
    g, sup = H['grade'], H['level'] == 'Support'
    fh = facts_height(H['facts'], g, sup, home_cols(g, len(H['facts'])), home_box(g))
    avail = PAGE - HEAD - 3 * SEC - FAM - fh
    ty_w = 58; bf_w = 58 if len(H['before']) == 3 else 88
    need = [max(card_need(c, ty_w, g, True) for c in H['this_year']), max(card_need(c, bf_w, g, True) for c in H['before'])]
    return avail, need


def warm_rows(W):
    g, sup = W['grade'], W['level'] == 'Support'
    fh = facts_height(W['facts'], g, sup, len(W['facts']))
    avail = PAGE - HEAD - BAND - fh - 3 - 2.5 - 2
    cards = W['cards']
    need = [max(card_need(c, 88, g) for c in cards[i:i + 2]) for i in range(0, len(cards), 2)]
    return avail, need


def share(avail, need):
    """Row heights for the pilot HTML: each row gets its need, and the spare room is shared out equally."""
    spare = avail - sum(need)
    return [n + spare / len(need) for n in need]


def fits(avail, need):
    return sum(need) <= avail + 1
