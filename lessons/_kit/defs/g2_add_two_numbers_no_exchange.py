"""G2 · Add two numbers (no exchange).
Sources: WRM Y3 Autumn Block 2 Step 11 teaching slides, worksheet and its Guide D teaching guide (Curriculum Hub).
Pictures are redrawn for SPED/ELL: base 10 or place value counters in a Hundreds / Tens / Ones chart beside the
written column method (defs/_w07_g2.py), an addition pyramid and digit cards. Plain calculations are option A grid cells.
Helpers here (pyr, model, cv, col_tool) are also used by defs/g2_add_two_numbers_across_a_10.py and
defs/g2_subtract_two_numbers_across_10.py."""
import svg
from lessons import BOX, SBOX, yes_no, _gd, coins_svg
from defs._w07_g2 import pvc, colm, side, frame, eqn, eq, vis, pick, W, F, INK

GR = "Grade 2"


# ------------------------------------------------------------------ helpers (shared with the across-a-10 lessons)
def pyr(bottom, mid=(None, None), top=None, cw=110, ch=70):
    """an addition pyramid: 3 bricks at the bottom, 2 above, 1 on top. None = an empty brick to write in.
    Each brick is the total of the two bricks under it."""
    fills = ["#fdeebd", "#d6ecd0", "#cfe0f7"]
    body, write = "", False
    rows = [list(bottom), list(mid), [top]]
    H = 3 * ch + 8
    for r, row in enumerate(rows):
        n = len(row)
        x0 = 4 + r * cw / 2
        y = H - 4 - (r + 1) * ch
        for i, v in enumerate(row):
            x = x0 + i * cw
            body += f'<rect x="{x:.1f}" y="{y}" width="{cw}" height="{ch}" fill="{fills[r] if v is not None else "white"}"{' data-cell="1"' if v is None else ''} stroke="{INK}" stroke-width="2.2"/>'
            if v is None:
                write = True
            else:
                body += f'<text x="{x+cw/2:.1f}" y="{y+ch/2+13}" {F} font-size="36" text-anchor="middle">{v}</text>'
    out = svg._svg(3 * cw + 8, H, body)
    return W(out) if write else out


HEAD = ["#d6ecd0", "#fdeebd", "#f8cfca"]
NAME = ["Hundreds", "Tens", "Ones"]
# per kind and column: (pieces per line, fill down first?, x pitch, y pitch, piece w, piece h, column width)
_LAY2 = {"c": [(5, True, 30, 30, 26, 26, 112)] * 3,
         "b": [(2, False, 47, 47, 40, 40, 108), (10, False, 13, 47, 9, 40, 140), (5, True, 19, 19, 14, 14, 92)]}


def chart(rows, kind="c", sign="+", ring=(), cross=None, ghost=None, write=False, minh=64, signs=None):
    """a compact Hundreds / Tens / Ones chart (taller than wide, so it sits big beside the column method).
    Counters and cubes stand in columns of 5 (10 = two full columns), rods in a row of 10, flats 2 a row.
    ring = [(row, col)]: a dashed ring round the first 10 pieces (an exchange). cross = {row: (h, t, o)}: the last n
    pieces crossed out (taken away). ghost = {row: (h, t, o)}: n dashed, crossed-out pieces after them (exchanged away).
    write = True: a tall empty-looking row so students can draw the exchange."""
    from defs._w07_g2 import _piece, _xline, BLUE
    cross, ghost = cross or {}, ghost or {}
    lay = _LAY2[kind]
    lx = 36 if len(rows) > 1 else 4
    X0 = [lx, lx + lay[0][6], lx + lay[0][6] + lay[1][6]]
    body, y = "", 3
    for c in range(3):
        body += (f'<rect x="{X0[c]}" y="{y}" width="{lay[c][6]}" height="32" fill="{HEAD[c]}" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{X0[c]+lay[c][6]/2}" y="{y+23}" {F} font-size="19" font-weight="700" text-anchor="middle">{NAME[c]}</text>')
    y += 32

    def pos(c, i):
        per, down, px, py = lay[c][:4]
        return ((i // per) * px, (i % per) * py) if down else ((i % per) * px, (i // per) * py)

    for r, row in enumerate(rows):
        n = list(row)
        g = ghost.get(r, (0, 0, 0))
        tot = [n[c] + g[c] for c in range(3)]
        h = 0
        for c in range(3):
            if tot[c]:
                _x, yy = pos(c, tot[c] - 1)
                per, down, px, py, iw, ih, cw = lay[c]
                h = max(h, (min(tot[c], per) - 1) * py + ih if down else yy + ih)
        h = max(h + 18, minh, 120 if write else 0)
        for c in range(3):
            per, down, px, py, iw, ih, cw = lay[c]
            body += f'<rect x="{X0[c]}" y="{y}" width="{cw}" height="{h}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if not tot[c]:
                continue
            wid = max(pos(c, i)[0] for i in range(tot[c])) + iw
            gx = X0[c] + (cw - wid) / 2
            cr = cross.get(r, (0, 0, 0))[c]
            for i in range(tot[c]):
                dx, dy = pos(c, i)
                x, yy = gx + dx, y + 9 + dy
                gh = i >= n[c]
                body += _piece(kind, c, x, yy, ghost=gh)
                if not gh and i >= n[c] - cr:
                    body += _xline(x - 2, yy + ih + 2, x + iw + 2, yy - 2)
            if (r, c) in ring and n[c] >= 10:
                xs = [pos(c, i) for i in range(10)]
                rw = max(a for a, b in xs) + iw + 10
                rh = max(b for a, b in xs) + ih + 10
                body += f'<rect x="{gx-5:.1f}" y="{y+4}" width="{rw:.1f}" height="{rh}" rx="9" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7,4"/>'
        lab = signs[r] if signs else (sign if r == 1 else "")
        if lab:
            if lab == "=":                            # a line above the total row
                body += f'<line x1="{lx-30}" y1="{y}" x2="{X0[2]+lay[2][6]}" y2="{y}" stroke="{INK}" stroke-width="5"/>'
            body += f'<text x="{lx/2}" y="{y+h/2+11}" {F} font-size="32" font-weight="700" text-anchor="middle">{lab}</text>'
        y += h
    out = svg._svg(X0[2] + lay[2][6] + 3, y + 3, body)
    return W(out) if write else out


def cm(top, bot, op="+", pad=0, **kw):
    """the written column method (defs/_w07_g2.colm); only its empty boxes count as write-in cells on the sheet.
    The right side is padded like the sign column, so the digits sit centered; pad = extra room above and below
    (a slimmer picture, so it is sized by the cell height and stays centered in a half-width cell)."""
    import re
    s = colm(top, bot, op, **kw).replace('stroke="#555"', 'data-cell="1" stroke="#555"').replace('<svg ', '<svg data-cell="0" ', 1)
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="([\d.]+)" height="([\d.]+)"', s)
    if m:
        w, h = float(m.group(1)) + 30, float(m.group(2))
        s = s.replace(m.group(0), f'viewBox="0 {-pad} {w:.0f} {h + 2 * pad:.0f}" width="{w:.0f}" height="{h + 2 * pad:.0f}"', 1)
    return s


def model(rows, top, bot, op="+", kind="c", **kw):
    """the key picture: the place value chart (counters or base 10) beside the written column method."""
    return side(chart(rows, kind=kind, sign=op if len(rows) > 1 else "", minh=kw.pop("minh", 110), **{k: v for k, v in kw.items() if k in ("ring", "ghost", "write", "cross", "signs")}),
                cm(top, bot, op, cw=62, rh=62, **{k: v for k, v in kw.items() if k in ("exch", "gets", "carry", "ans")}), gap=44)


def slide_pics(L):
    """a wide problem keeps its picture inside the work (the sheet stacks it big on top of the sentence); the slides
    show only `svg`, so copy that picture to `svg` too (the sheet's stacked cell does not use `svg`)."""
    import re
    for k in ("ido", "wedo", "youdo", "exit"):
        for p in L[k]:
            w = p.get("work", "")
            if p.get("wide") and not p.get("svg") and w.startswith('<div class="vis"><svg'):
                m = re.match(r'<div class="vis">(.*?</svg>)</div>', w, re.S)
                if m:
                    p["svg"] = m.group(1)


def cv(n):
    """the place value chart tool loaded with one number."""
    return {"k": "pvchart", "digits": n}


def col_tool(a, b, op="+"):
    """the column method tool, step by step."""
    return {"k": "column", "op": op, "a": a, "b": b}


def bar2(whole, parts, answer):
    return {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "answer": answer}


L = dict(
    id="G2_Add_two_numbers_no_exchange", warm_h=30, check_h=46,
    tools=["pvchart", "column", "pv100", "pv10", "pv1"],
    grade=GR,
    title="Add two numbers (no exchange)",
    ican="I can add two numbers in columns. I start with the ones.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 11",
    warm_domains=["Add", "Money", "Place value", "Add 10s"],
    warm=[
        dict(low=dict(q='<p class="big">6 + 3 =</p>', a="9", slide="6 + 3 = ___"),
             high=dict(q='<p class="big">340 + 20 =</p>', a="360", slide="340 + 20 = ___")),
        dict(low=dict(q=f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 1], grade=GR)}</div><p class="frame">{BOX} dirhams</p>', a="26 dirhams", slide="Count the money. ___ dirhams"),
             high=dict(q=f'Write the number.<div class="vis">{svg.base10_hto(2, 4, 3)}</div><p class="frame">{BOX}</p>', a="243", slide="Write the number.")),
    ],
    prereq=[
        dict(q=f'<p class="big">345 has {SBOX} tens.</p>', a="4 tens", slide="345 has ___ tens."),
        dict(q=f'<p class="big">4 + {SBOX} = 9</p>', a="5", slide="4 + ___ = 9"),
        dict(q='<p class="big">43 + 23 =</p>', a="66", slide="43 + 23 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("column method", "line up ones under ones, tens under tens"), ("ones", "the place on the right: we start here"), ("total", "the answer when we add")],
        svg=model([(2, 1, 2), (1, 4, 7)], "212", "147", kind="b", ans="359"),
        rule="Line up the digits. Add the ones first. Then add the tens. Then add the hundreds.",
        stem="___ ones plus ___ ones is equal to ___ ones.",
    ),
    ido=[
        dict(prompt="Use base 10. Work out 212 + 147.", wide=True,
             work=vis(model([(2, 1, 2), (1, 4, 7)], "212", "147", kind="b")) + eq("212 + 147 = {B}"),
             a="Ones: 2 + 7 = 9 · Tens: 1 + 4 = 5 · Hundreds: 2 + 1 = 3 · 212 + 147 = 359",
             notes="Build both numbers in the chart. Ones first: '2 ones plus 7 ones is equal to 9 ones.' Write 9. Tens: 1 + 4 = 5. Hundreds: 2 + 1 = 3. ASK: 'Enough ones to make a ten?' (No.) 359."),
        dict(prompt="Use place value counters. Work out 351 + 213.", wide=True,
             work=vis(model([(3, 5, 1), (2, 1, 3)], "351", "213")) + eq("351 + 213 = {B}"),
             a="Ones: 1 + 3 = 4 · Tens: 5 + 1 = 6 · Hundreds: 3 + 2 = 5 · 351 + 213 = 564",
             notes="Same steps with counters. Point, count, say the stem, write the digit. Ones, then tens, then hundreds. 564."),
    ],
    wedo=[
        dict(prompt="Tiny says 425 + 32 = 745. Is Tiny correct?", svg=cm("425", "32 ", ans="745"),
             work=yes_no(),
             a="No. Tiny put 32 under the hundreds and tens. Ones under ones: 425 + 32 = 457",
             notes="ASK: 'Where is the 2 of 32? Is it under the ones?' SAY: '32 is 3 tens and 2 ones. The 2 goes under the 5.' Rewrite it lined up. 457."),
        dict(prompt="Work out 206 + 503.", svg=cm("206", "503"), work="",
             a="Ones 9 · Tens 0 + 0 = 0 · Hundreds 7 · 709",
             notes="ASK: 'How many tens?' (0 and 0). SAY: 'No tens. Write 0 in the tens.' 709."),
        dict(prompt="Complete the addition pyramid. Add 2 bricks to find the brick above.", svg=pyr([314, 121, 420]), work="",
             a="314 + 121 = 435 · 121 + 420 = 541 · 435 + 541 = 976",
             notes="Point to 314 and 121: 'Add these to find the brick above.' Work it out in columns on a whiteboard. Then 121 + 420. Then the top."),
        dict(prompt="Find the missing digits.", svg=cm("?52", "33?", ans="9?5"), work="",
             a="Ones: 2 + 3 = 5 · Tens: 5 + 3 = 8 · Hundreds: 6 + 3 = 9 · 652 + 333 = 985",
             notes="One column at a time, ones first. ASK: '2 + what makes 5?' (3). '5 + 3 tens?' (8). '? + 3 = 9 hundreds?' (6)."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out. Ones first.", work=eqn("34 + 53 = {B}") + eqn("711 + 140 = {B}"), a="87 · 851"),
        dict(stars=1, prompt="A bus drives 230 km. Then it drives 169 km. Find the total.", wide=True,
             work=vis(svg.bar_model([230, 169], whole="?", unit=1.45, h=56, fs=26)) + eq("230 + 169 = {B} km"), a="399 km"),
        dict(stars=1, prompt="Complete the column addition.", svg=cm("362", "205"), work="", a="567"),
        dict(stars=2, prompt="Work out. Line up the ones.", work=eqn("624 + 53 = {B}") + eqn("405 + 361 = {B}"), a="677 · 766"),
        dict(stars=2, prompt="Complete the addition pyramid.", svg=pyr([121, 203, 42]), work="", a="324 · 245 · 569"),
        dict(stars=2, prompt="Complete the column addition.", svg=cm("480", "309"), work="", a="789"),
        dict(stars=3, prompt="Find the missing digits. Then write the addition.", svg=cm("?15", "20?", ans="819"),
             work=eqn("{B} + {B} = 819"), a="6 · 4 · 615 + 204 = 819"),
        dict(stars=3, prompt="Work out both. Are the totals the same?",
             work=eqn("432 + 215 = {B}") + eqn("215 + 432 = {B}"), a="647 · 647 · Yes: the same ones, tens and hundreds are added."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 345 + 432.", work=eqn("345 + 432 = {B}"), a="777"),
        dict(wide=True, prompt="Work out 524 + 373. Do you need to exchange?",
             work=eqn("524 + 373 = {B}") + frame("Exchange? " + pick("Yes", "No")), a="897 · No: every column is less than 10"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 11 · Add two numbers (no exchange)"
L["guide_url"] = "https://drive.google.com/file/d/13jOjKVnv43EQtO1UyabKMyAObBRMSsoA/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We add two numbers in columns, one place at a time: ones, then tens, then hundreds: “___ ones plus ___ ones is equal to ___ ones.”</p>
<div class="dnm"><b>Do not miss:</b> line up ones under ones, and start with the ones every time. Today no column reaches 10, so there is no exchange yet. Ask “Enough ones to make a ten?” anyway.</div>
<h4>Key model</h4><p>Base 10 or place value counters in a Hundreds / Tens / Ones chart, beside the written column method.</p>
<h4>Avoid</h4><p>Showing the bare digits first. Adding the hundreds first (it works today, but breaks next lesson). “Carry”: today there is nothing to exchange.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Fluency (bonds to 9), money, place value, add 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>345 in hundreds, tens and ones.</li><li>Number bonds to 9.</li><li>Add 2-digit numbers, no exchange: 43 + 23.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot do 43 + 23 with base 10, stay there first. instructional assistant pre-teach: build 43, add 3 ones, then 2 tens; then 31 + 34 one under the other.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column method</b> = line up ones under ones, tens under tens</li><li><b>ones</b> = the place on the right: we start here</li><li><b>total</b> = the answer when we add</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do we add first?” (the ones)</li><li>“Do you have enough ones to make a ten?”</li><li>“Point to the counters. Now say it.”</li></ul>
<h4>Routine</h4><p>Read it, build it in the chart, say the stem for one column, write that digit, next column. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Put both numbers in the chart, one above the other.</li><li>Ones: push them together, count, say the stem, write the digit.</li><li>Ask “Enough ones to make a ten?” Say why not.</li><li>Tens, then hundreds, the same way.</li><li>Repeat with counters (351 + 213).</li></ol>
<h4>Watch for</h4><ul><li><b>Digits not lined up:</b> “Ones under ones. Point to the ones column.”</li><li><b>Starts with the hundreds:</b> “Start with the ones every time.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a column and counts; partner B says the stem and writes the digit. Swap each column.</p>
<h4>Watch for</h4><ul><li><b>A blank in the tens (206 + 503):</b> “No tens is 0 tens. Write 0.”</li><li><b>Pyramid: adds bricks that are not next to each other:</b> “Add the 2 bricks under it.”</li></ul>
<h4>If stuck</h4><p>Cover all but the ones column. Try a 2-digit pair first (34 + 23), then go back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a place value chart on the tables. Plain additions are on grid paper: one digit in each square.</p>
<h4>Skip if overloaded</h4><p>Protect: line up, add ones first, then tens, then hundreds. Leave the ★★★ digit cards and missing digits until the column method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>345 + 432 = 777. Shows: lines up and adds ones first.</li><li>524 + 373 = 897, no exchange. Shows: knows each column is less than 10.</li></ul>
<h4>Show call</h4><p>Show 107 + 401 in the chart. “There are no tens in 107. What goes in the tens of the answer?” (0, so 508.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ ones plus ___ ones is equal to ___ ones.” “There is no exchange because each column is less than 10.”</p><h4>Support</h4><p>Base 10, place value counters and a place value chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base 10 and play dirham coins (1, 5, 10, 25, 50 dh) on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: column method, ones, total.",
    point="Each place is added on its own because ones only join ones, and tens only join tens.",
    ell="Pre-teach 3 words only: column method, ones, total. Point to each column as you say it; students repeat.",
    student="“___ ones plus ___ ones is equal to ___ ones.” Choral, partner, on your own.",
    tier2="Model before procedure: build both numbers in the chart and add each column before writing digits.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we split 345 into hundreds, tens and ones.",
        steps=["Point to the 3: 3 hundreds.", "Point to the 4: 4 tens.", "Point to the 5: 5 ones."],
        tools=[cv(345)],
        point="Each digit has a place. This is what lets us add column by column.", say="“Which digit is in the ones? How do you know?”",
        ell="Frame: “345 is ___ hundreds, ___ tens and ___ ones.”",
        tier2="Build 345 with base 10 in a chart, then count each column.",
        watch="Writing 5 hundreds (reads right to left). Response: “The hundreds are on the left. Point to them.”"),
    _gd(intro="In this problem we find the number bond to 9.",
        steps=["Start at 4.", "Count on to 9: 5, 6, 7, 8, 9.", "That is 5 more."],
        tools=[{"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 9, "parts": [4, "?"]}],
        point="Bonds to 9 and 10 tell us fast if a column makes 10.", say="“4 and what make 9?”",
        ell="Frame: “4 and ___ make 9.”",
        tier2="Fill a ten frame with 4 counters, add counters up to 9.",
        watch="Writing 13 (adding 4 + 9). Response: “The total is 9. What do we add to 4?”"),
    _gd(intro="In this problem we add 43 and 23.",
        steps=["Ones: 3 + 3 = 6.", "Tens: 4 + 2 = 6.", "Write 66."],
        tools=[col_tool(43, 23), cv(43)],
        point="2-digit addition, no exchange: today we go up to hundreds the same way.", say="“Ones first. 3 ones plus 3 ones?”",
        ell="Frame: “3 ones plus 3 ones is equal to ___ ones.”",
        tier2="Build 43 and 23 with base 10, one under the other.",
        watch="Writing 606 (6 and 6 apart). Response: “6 tens and 6 ones: 66.”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (43 + 23 with base 10) first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 212 and 147 with base 10.",
        steps=["Build 212 and 147 in the chart.", "Ones: 2 + 7 = 9. Write 9.", "Tens: 1 + 4 = 5. Write 5.", "Hundreds: 2 + 1 = 3. Write 3."],
        tools=[cv(212), col_tool(212, 147)],
        point="Add each place on its own: ones join ones, tens join tens.", say="“2 ones plus 7 ones is equal to 9 ones. Enough to make a ten? No.”",
        student="“2 ones plus 7 ones is equal to 9 ones.”",
        ell="Point to the cubes, count, then say the stem. Students echo.",
        tier2="Students build it with real base 10 next to the picture.",
        watch="Starting with the hundreds. Response: “Ones first, every time. Next lesson it matters.”"),
    _gd(intro="In this problem we add 351 and 213 with counters.",
        steps=["Make both numbers with counters.", "Ones: 1 + 3 = 4.", "Tens: 5 + 1 = 6.", "Hundreds: 3 + 2 = 5. Read 564."],
        tools=[cv(351), col_tool(351, 213)],
        point="Counters show the same idea: a 10 counter is worth 10, so it goes in the tens.", say="“Which column first? Why the ones?”",
        student="“5 tens plus 1 ten is equal to 6 tens.”",
        ell="Frame for each column: “___ tens plus ___ tens is equal to ___ tens.”",
        tier2="Cover the tens and hundreds while you add the ones.",
        watch="Counting the counters, not their values (writing 2 for the hundreds). Response: “Each green counter is 100. 3 hundreds and 2 hundreds?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check Tiny's work: 425 + 32.",
        steps=["Look at 32: 3 tens and 2 ones.", "Tiny put the 2 under the tens. That is wrong.", "Line up: 2 under 5, 3 under 2.", "Add: 7 ones, 5 tens, 4 hundreds: 457."],
        tools=[col_tool(425, 32), cv(425)],
        point="Digits must sit in their place: 32 has no hundreds, so nothing goes under the 4.", say="“Where is the 2 of 32? Is it under the ones?”",
        student="“Tiny is not correct. The 2 ones go under the 5 ones.”",
        ell="Frame: “Tiny is not correct because ___.” Point to each place as you say it.",
        tier2="Build 425 and 32 with counters in the chart: 32 has no hundreds counters.",
        watch="Agreeing with Tiny. Response: “Is 32 worth 320? Which place is the 3 in?”"),
    _gd(intro="In this problem we add 206 and 503. Look at the tens.",
        steps=["Ones: 6 + 3 = 9.", "Tens: 0 + 0 = 0. Write 0.", "Hundreds: 2 + 5 = 7.", "Read 709."],
        tools=[col_tool(206, 503), cv(206)],
        point="0 tens is still a place: the 0 keeps the 7 in the hundreds.", say="“How many tens? Do we leave it empty?”",
        student="“0 tens plus 0 tens is equal to 0 tens.”",
        ell="Frame: “There are no tens, so I write ___.”",
        tier2="Build it: the tens column is empty. Count 0.",
        watch="Writing 79. Response: “79 is 7 tens. We have 7 hundreds. Write the 0.”"),
    _gd(intro="In this problem we fill in an addition pyramid.",
        steps=["Add 314 + 121 = 435.", "Add 121 + 420 = 541.", "Add 435 + 541 = 976."],
        tools=[col_tool(314, 121), col_tool(121, 420), col_tool(435, 541)],
        point="Each brick is the total of the 2 bricks under it.", say="“Which 2 bricks hold this one up?”",
        student="“314 plus 121 is equal to 435.”",
        ell="Gesture: 2 hands under 1 brick. Frame: “___ plus ___ is equal to ___.”",
        tier2="Do each addition in columns on a whiteboard first.",
        watch="Adding 314 + 420. Response: “Only the 2 bricks right under it.”"),
    _gd(intro="In this problem we find the missing digits.",
        steps=["Ones: 2 + ? = 5, so 3.", "Tens: 5 + 3 = 8.", "Hundreds: ? + 3 = 9, so 6."],
        tools=[col_tool(652, 333), {"k": "partwhole", "whole": 9, "parts": [3, "?"]}],
        point="Each column is its own small addition, so we can work back one column at a time.", say="“2 + what makes 5?”",
        student="“2 ones plus 3 ones is equal to 5 ones.”",
        ell="Frame: “___ + ___ = 5, so the digit is ___.”",
        tier2="Give a part-whole model for each column: 5 is 2 and ?",
        watch="Writing 7 in the ones (2 + 5). Response: “The total is 5. What do we add to 2?”",
        stuck="Start with the tens: 5 + 3 is easy to find."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 34 + 53 and 711 + 140 on grid paper.",
        steps=["Write the first number. Write the second number under it, ones under ones.", "Add the ones.", "Add the tens.", "Add the hundreds."],
        tools=[col_tool(34, 53), col_tool(711, 140)],
        point="★ Column addition on grid paper: each place is added on its own.",
        tell="“One digit in each square. Line up the ones. Start with the ones.”",
        ell="Point to each column and say its name before writing: “ones, tens, hundreds”.",
        tier2="Write H T O above the grid. Base 10 on the desk for 34 + 53.",
        watch="711 + 140 = 815 (the 0 of 140 under the wrong digit). Response: “Ones under ones. Which digit of 140 is the ones?”"),
    _gd(intro="In this problem we find the total distance the bus drives.",
        steps=["The ? is the whole: add.", "Write 230 + 169 in columns.", "Ones 9, tens 9, hundreds 3.", "Write 399 km."],
        tools=[col_tool(230, 169), bar2("?", [230, 169], 399)],
        point="★ A word problem: the total is the two parts together, so we add.",
        tell="“Find the 2 numbers. The ? is the whole: add. Write km.”",
        ell="Pre-teach “total” with a sweeping hand. Frame: “The bus drives ___ km in total.”",
        tier2="Draw a bar: 230 and 169 are the parts.",
        watch="Subtracting. Response: “Sunday and Monday together. Add.”"),
    _gd(intro="In this problem we add 362 and 205 in columns.",
        steps=["Ones: 2 + 5 = 7.", "Tens: 6 + 0 = 6.", "Hundreds: 3 + 2 = 5.", "Read 567."],
        tools=[cv(362), col_tool(362, 205)],
        point="★ Each column is its own addition: ones join ones, tens join tens.",
        tell="“Start with the ones. One digit in each box.”",
        ell="Say the stem before writing each digit: “2 ones plus 5 ones is equal to ___ ones.”",
        tier2="Make 362 and 205 with counters in a chart.",
        watch="Writing 765 (started with the hundreds and wrote them on the right). Response: “Ones first. Which box is the ones?”"),
    _gd(intro="In this problem we add 624 + 53 and 405 + 361 on grid paper.",
        steps=["Write 624. Write 53 under it: 3 under 4.", "Add: 7 ones, 7 tens, 6 hundreds.", "405 + 361: 6 ones, 0 + 6 = 6 tens, 7 hundreds."],
        tools=[col_tool(624, 53), col_tool(405, 361)],
        point="★★ 53 is 5 tens and 3 ones, so it goes under the tens and ones. A 0 is a place with nothing in it.",
        tell="“53 has no hundreds. A 0 is still a digit: add it.”",
        ell="Frame: “0 tens plus 6 tens is equal to ___ tens.”",
        tier2="Build 624 and 53 with counters: 53 has no hundreds counters.",
        watch="624 + 53 = 1,154 (53 under the hundreds and tens). Response: “Is 53 worth 530? Put 3 ones under 4 ones.”"),
    _gd(intro="In this problem we fill in an addition pyramid.",
        steps=["121 + 203 = 324.", "203 + 42 = 245.", "324 + 245 = 569."],
        tools=[col_tool(121, 203), col_tool(203, 42), col_tool(324, 245)],
        point="★★ Each brick is the total of the 2 bricks under it.",
        tell="“42 has no hundreds. Line up the ones.”",
        ell="Frame: “___ plus ___ is equal to ___.”",
        tier2="Do each addition on a whiteboard first.",
        watch="203 + 42 = 623 (42 lined up on the left). Response: “2 ones under 3 ones.”"),
    _gd(intro="In this problem we add 480 and 309. Look at the 0s.",
        steps=["Ones: 0 + 9 = 9.", "Tens: 8 + 0 = 8.", "Hundreds: 4 + 3 = 7.", "Read 789."],
        tools=[col_tool(480, 309), cv(480)],
        point="★★ 0 ones plus 9 ones is 9 ones: the 0 keeps each digit in its place.",
        tell="“A 0 is still a digit. Add it like the others.”",
        ell="Frame: “0 ones plus 9 ones is equal to ___ ones.”",
        tier2="Build 480 with counters: the ones column is empty.",
        watch="Writing 0 in the ones (0 + 9 = 0). Response: “0 and 9 more. How many?”"),
    _gd(intro="In this problem we find the missing digits. Then we write the addition.",
        steps=["Ones: 5 + ? = 9, so 4.", "Tens: 1 + 0 = 1.", "Hundreds: ? + 2 = 8, so 6.", "Write 615 + 204 = 819."],
        tools=[col_tool(615, 204)],
        point="★★★ Work back one column at a time: each column is its own small addition.",
        tell="“One column at a time. Ask: what plus this makes that?”",
        ell="Frame: “___ + 2 = 8, so the digit is ___.”",
        tier2="Part-whole cards for 9 and 8.",
        watch="Writing 10 for the hundreds (8 + 2). Response: “The total is 8. What do we add to 2?”",
        reveals="Reasons about each column. Skip if overloaded."),
    _gd(intro="In this problem we work out 432 + 215 and 215 + 432. Are the totals the same?",
        steps=["Work out 432 + 215: 7 ones, 4 tens, 6 hundreds.", "Work out 215 + 432 the same way.", "Compare: both are 647."],
        tools=[col_tool(432, 215), col_tool(215, 432)],
        point="★★★ The same ones, tens and hundreds are added, so the order does not change the total.",
        tell="“Work it out. Then compare. Does the order change the total?”",
        ell="Frame: “The totals are the same because ___.”",
        tier2="Build both with counters: the same counters in each column.",
        watch="Circling No because the numbers swap places. Response: “Count the ones in each. Are they the same?”",
        reveals="Sees why addition can be done in any order. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add 345 and 432 on our own.",
        steps=["Ones: 5 + 2 = 7.", "Tens: 4 + 3 = 7.", "Hundreds: 3 + 4 = 7."],
        tools=[col_tool(345, 432)],
        point="Line up and add ones first.",
        ell="Read the task aloud once.",
        tier2="Place value chart on the desk; no adult prompting.",
        watch="Digits not lined up. Note it for tomorrow.",
        reveals="Aligns digits and adds ones first."),
    _gd(intro="In this problem we add 524 and 373 and decide about an exchange.",
        steps=["Ones: 4 + 3 = 7.", "Tens: 2 + 7 = 9.", "Hundreds: 5 + 3 = 8.", "Every column is less than 10: no exchange."],
        tools=[col_tool(524, 373)],
        point="Each column is less than 10, so no exchange.",
        ell="Read the question aloud. Students circle Yes or No.",
        tier2="No adult prompting.",
        watch="Circling Yes. Note who cannot explain when an exchange happens.",
        reveals="Knows why there is no exchange."),
]): p["guide"] = g


# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">6 + 3 =</p>', a="9", slide="6 + 3 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 1], grade=GR)}</div><p class="frame">{BOX} dirhams</p>', a="26 dirhams",
         slide="Count the money: 10 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    dict(q=f'Write the number.<div class="vis">{svg.base10_hto(2, 4, 3)}</div><p class="frame">{BOX}</p>', a="243",
         slide="Write the number: 2 hundreds, 4 tens, 3 ones.", strand="Place value", when="last month", calc=False),
    dict(q='<p class="big">340 + 20 =</p>', a="360", slide="340 + 20 = ___", strand="Add 10s", when="last week", calc=True),
]
L["student_intro"] = "In this lesson we will add two numbers in columns. We start with the ones."
slide_pics(L)


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, COL, NLJ, TF, PWT, BAR_PW  # noqa: E402

close_gaps(L, {
    "prereq": [
        S(["Build 345 with base 10.", "Count the rods: 4."], ["Draw the H T O chart. Write 3, 4, 5. Ring T."], "“The middle digit is the tens.”", [PV(345)]),
        S(["Put 4 counters in a ten frame.", "Add counters until there are 9. Count what you added: 5."], ["Draw 9 dots. Ring 4. Count the rest."],
          "“4 and 5 make 9.”", [TF(4), PWT(9, [4, "?"])]),
        S(["Build 43 and 23 with base 10.", "Ones: 3 + 3 = 6. Tens: 4 + 2 = 6."], ["Draw sticks and dots in a T O chart."], "“Ones with ones, tens with tens.”", [COL("+", 43, 23), PV(43)]),
    ],
    "ido": [
        S(["Build 212 and 147 with base 10.", "Push the ones together: 9. Tens: 5. Hundreds: 3."], ["Draw the chart. Count each column."],
          "“Start with the ones.”", [PV(212), COL("+", 212, 147)]),
        S(["Build 351 and 213 with counters.", "Ones: 4. Tens: 6. Hundreds: 5: 564."], ["Draw the counters in H T O. Count each column."],
          "“Each column on its own.”", [PV(351), COL("+", 351, 213)]),
    ],
    "wedo": [
        S(["Build 425. Build 32 under it: 3 rods, 2 cubes.", "Put rods with rods, cubes with cubes: 457."], ["Draw the chart. Write 32 in T and O, not H and T."],
          "“Ones under ones.”", [COL("+", 425, 32), PV(425)]),
        S(["Build 206 and 503. No rods at all.", "Ones: 9. Tens: 0. Hundreds: 7: 709."], ["Draw the chart. Write 0 in the tens."], "“0 tens: write 0.”", [COL("+", 206, 503), PV(206)]),
        S(["Build 314 and 121. Push together: 435.", "Do the same for 121 and 420, then for the top."], ["Draw the pyramid. Add 2 bricks for the one above."],
          "“2 bricks below make the brick above.”", [COL("+", 314, 121), COL("+", 435, 541)]),
        S(["Build 652 with counters.", "Add counters until you have 985. Count what you added in each column."], ["Fill one column at a time."],
          "“What do I add to 2 to make 5?”", [COL("+", 652, 333), PWT(9, [6, "?"])]),
    ],
    "youdo": [
        S(["Build 34 and 53: 87.", "Build 711 and 140: 851."], ["Draw each in a chart. Count each column."], "“Ones first.”", [COL("+", 34, 53), COL("+", 711, 140)]),
        S(["Lay a 230 strip and a 169 strip end to end.", "Build both with base 10: 399."], ["Draw a bar model: 230 and 169, ? on top."], "“The ? is the whole: add.”", [BAR_PW("?", [230, 169], "km"), COL("+", 230, 169)]),
        S(["Build 362 and 205: 567."], ["Draw the chart. Count each column."], "“0 tens add nothing.”", [COL("+", 362, 205), PV(362)]),
        S(["Build 624 and 53: put 53 under the tens and ones.", "Build 405 and 361."], ["Draw the chart. Line up the ones."], "“Ones under ones.”", [COL("+", 624, 53), COL("+", 405, 361)]),
        S(["Build 121 and 203. Push together: 324.", "203 and 42: 245. Then 324 + 245: 569."], ["Draw the pyramid. Add 2 bricks for the one above."], "“2 bricks make the brick above.”", [COL("+", 121, 203), COL("+", 324, 245)]),
        S(["Build 480 and 309: 789."], ["Draw the chart. 0 ones and 9 ones."], "“Each column on its own.”", [COL("+", 480, 309), PV(480)]),
        S(["Build 615. Add counters until you have 819.", "Count what you added: 204."], ["Fill one column at a time."], "“What do I add to 1 to make 1? To 6 to make 8?”", [COL("+", 615, 204), PV(615)]),
        S(["Build 432 and 215. Push together: 647.", "Swap the order. Same counters: 647."], ["Draw both bars. Same parts, same whole."], "“Same parts in any order: same total.”", [BAR_PW("?", [432, 215]), COL("+", 432, 215)]),
    ],
    "exit": [
        S(["Build 345 and 432: 777."], ["Draw the chart. Count each column."], "“Ones, tens, hundreds.”", [COL("+", 345, 432), PV(345)]),
        S(["Build 524 and 373. Count each column: all less than 10."], ["Write the sum of each column."], "“Less than 10 in each column: no exchange.”", [COL("+", 524, 373), PV(524)]),
    ],
}, [
    dict(intro="In this box we add 6 + 3.", steps=["Start at 6.", "Count on 3: 7, 8, 9."], point="Start with the bigger number and count on.",
         ell="Frame: “6 + 3 = ___.”", tier2="Use a ten frame.", watch="Writing 8. Response: “Count on 3 fingers from 6.”", tools=[TF(6, 3)],
         support=S(["Put 6 counters, then 3 more.", "Count on: 7, 8, 9."], ["Draw 6 dots and 3 dots. Count on."], "“6 and 3 more is 9.”", [TF(9)])),
    dict(intro="In this box we count the money.", steps=["Start with the 10s: 10, 20.", "Count on 5: 25.", "Count on 1: 26."],
         point="Count the biggest coins first, then count on.", ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin as you count.",
         watch="Writing 4 (counts the coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [10, 10, 5, 1]}],
         support=S(["Use play coins: 10, 10, 5, 1.", "Count on: 10, 20, 25, 26."], ["Draw the coins. Write the total under each one."], "“Count the value.”", [{"k": "coins", "coins": [10, 10, 5, 1]}])),
    dict(intro="In this box we write a number from its parts.", steps=["2 hundreds: write 2.", "4 tens: write 4.", "3 ones: write 3. 243."],
         point="Each digit shows how many of that place.", ell="Frame: “2 hundreds, 4 tens, 3 ones is ___.”", tier2="Build it with base 10.",
         watch="Writing 200403. Response: “One digit in each place.”", tools=[PV(243)],
         support=S(["Build 2 flats, 4 rods, 3 cubes.", "Put each in its column. Read the digits."], ["Draw the H T O chart. Write a digit in each column."], "“One digit for each place.”", [PV(243)])),
    dict(intro="In this box we add 20 to 340.", steps=["4 tens and 2 tens is 6 tens.", "The hundreds and ones stay.", "Write 360."],
         point="Adding tens changes only the tens digit here.", ell="Frame: “4 tens and 2 tens is ___ tens.”", tier2="Build 340. Add 2 rods.",
         watch="Writing 342. Response: “20 is 2 tens, not 2 ones.”", tools=[PV(340), NLJ(340, 370, 10, [[340, 350, "+10"], [350, 360, "+10"]])],
         support=S(["Build 340. Add 2 rods.", "Count: 3 flats, 6 rods: 360."], ["Draw a line. 2 jumps of 10 from 340."], "“20 is 2 tens.”", [PV(340)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks first, then the column method (ones then tens), then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 6, "count2": 3, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 10, "to": 26, "step": 1, "labels": [10, 20, 25, 26], "jumps": [[10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}],
        [{"k": "pvchart", "digits": 243}, {"k": "base10", "a": 243, "op": "show"}, {"k": "arrowcards", "n": 243, "split": True}],
        [{"k": "pvchart", "digits": 340}, {"k": "numberline", "from": 340, "to": 370, "step": 10, "labels": "all", "jumps": [[340, 350, "+10"], [350, 360, "+10"]]}, {"k": "base10", "a": 340, "b": 20, "op": "+"}],
    ],
    "prereq": [
        [{"k": "base10", "a": 345, "op": "show"}, {"k": "pvchart", "digits": 345}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [4, "?"]}, {"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 9, "parts": [4, "?"]}],
        [{"k": "base10", "a": 43, "b": 23, "op": "+"}, {"k": "column", "op": "+", "a": 43, "b": 23}, {"k": "pvchart", "digits": 43}],
    ],
    "ido": [
        [{"k": "base10", "a": 212, "b": 147, "op": "+"}, {"k": "column", "op": "+", "a": 212, "b": 147}, {"k": "pvchart", "digits": 212}],
        [{"k": "pvchart", "digits": 351}, {"k": "base10", "a": 351, "b": 213, "op": "+"}, {"k": "column", "op": "+", "a": 351, "b": 213}],
    ],
    "wedo": [
        [{"k": "base10", "a": 425, "b": 32, "op": "+"}, {"k": "column", "op": "+", "a": 425, "b": 32}, {"k": "pvchart", "digits": 425}],
        [{"k": "base10", "a": 206, "b": 503, "op": "+"}, {"k": "column", "op": "+", "a": 206, "b": 503}, {"k": "pvchart", "digits": 206}],
        [{"k": "base10", "a": 314, "b": 121, "op": "+"}, {"k": "column", "op": "+", "a": 314, "b": 121}, {"k": "pvchart", "digits": 314}],
        [{"k": "base10", "a": 652, "b": 333, "op": "+"}, {"k": "column", "op": "+", "a": 652, "b": 333}, {"k": "pvchart", "digits": 652}],
    ],
    "youdo": [
        [{"k": "base10", "a": 34, "b": 53, "op": "+"}, {"k": "column", "op": "+", "a": 34, "b": 53}, {"k": "pvchart", "digits": 34}],
        [{"k": "base10", "a": 230, "b": 169, "op": "+"}, {"k": "column", "op": "+", "a": 230, "b": 169}, {"k": "pvchart", "digits": 230}],
        [{"k": "column", "op": "+", "a": 362, "b": 205}, {"k": "base10", "a": 362, "op": "show"}, {"k": "pvchart", "digits": 362}],
        [{"k": "base10", "a": 624, "b": 53, "op": "+"}, {"k": "column", "op": "+", "a": 624, "b": 53}, {"k": "pvchart", "digits": 624}],
        [{"k": "base10", "a": 121, "b": 203, "op": "+"}, {"k": "column", "op": "+", "a": 121, "b": 203}, {"k": "pvchart", "digits": 121}],
        [{"k": "column", "op": "+", "a": 480, "b": 309}, {"k": "base10", "a": 480, "b": 309, "op": "+"}, {"k": "pvchart", "digits": 480}],
        [{"k": "base10", "a": 615, "b": 204, "op": "+"}, {"k": "column", "op": "+", "a": 615, "b": 204}, {"k": "pvchart", "digits": 615}],
        [{"k": "base10", "a": 432, "b": 215, "op": "+"}, {"k": "column", "op": "+", "a": 432, "b": 215}, {"k": "pvchart", "digits": 432}],
    ],
    "exit": [
        [{"k": "base10", "a": 345, "b": 432, "op": "+"}, {"k": "column", "op": "+", "a": 345, "b": 432}, {"k": "pvchart", "digits": 345}],
        [{"k": "base10", "a": 524, "b": 373, "op": "+"}, {"k": "column", "op": "+", "a": 524, "b": 373}, {"k": "pvchart", "digits": 524}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 6, "count2": 3, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}),
        ({"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 10, "to": 26, "step": 1, "labels": [10, 20, 25, 26], "jumps": [[10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}),
        ([{"k": "base10", "a": 243, "op": "show"}, {"k": "pvchart", "digits": 243}], {"k": "pvchart", "digits": 243}),
        ([{"k": "base10", "a": 340, "b": 20, "op": "+"}, {"k": "pvchart", "digits": 340}], {"k": "numberline", "from": 340, "to": 370, "step": 10, "labels": "all", "jumps": [[340, 350, "+10"], [350, 360, "+10"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 345, "op": "show"}, {"k": "pvchart", "digits": 345}], {"k": "pvchart", "digits": 345}),
        ({"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 9, "parts": [4, "?"]}),
        ([{"k": "base10", "a": 43, "b": 23, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 3}], {"k": "pvchart", "digits": 43}),
    ],
    "ido": [
        ([{"k": "base10", "a": 212, "b": 147, "op": "+"}, {"k": "pvchart", "digits": 212}], {"k": "pvchart", "digits": 212}),
        ([{"k": "base10", "a": 351, "b": 213, "op": "+"}, {"k": "pvchart", "digits": 351}], {"k": "pvchart", "digits": 351}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 425, "b": 32, "op": "+"}, {"k": "pvchart", "digits": 425}], {"k": "pvchart", "digits": 425}),
        ([{"k": "base10", "a": 206, "b": 503, "op": "+"}, {"k": "pvchart", "digits": 206}], {"k": "pvchart", "digits": 206}),
        ([{"k": "base10", "a": 314, "b": 121, "op": "+"}, {"k": "pvchart", "digits": 314}], {"k": "column", "op": "+", "a": 314, "b": 121, "mode": "steps"}),
        ([{"k": "base10", "a": 652, "b": 333, "op": "+"}, {"k": "pvchart", "digits": 652}], {"k": "column", "op": "+", "a": 652, "b": 333}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 34, "b": 53, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 4}], {"k": "pvchart", "digits": 34}),
        ([{"k": "base10", "a": 230, "b": 169, "op": "+"}, {"k": "pvchart", "digits": 230}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [230, 169], "answer": 399}),
        ([{"k": "base10", "a": 362, "op": "show"}, {"k": "pvchart", "digits": 362}], {"k": "pvchart", "digits": 362}),
        ([{"k": "base10", "a": 624, "b": 53, "op": "+"}, {"k": "pvchart", "digits": 624}], {"k": "numberline", "from": 620, "to": 680, "step": 10, "labels": [620, 624, 674, 677, 680], "jumps": [[624, 674, "+50"], [674, 677, "+3"]]}),
        ([{"k": "base10", "a": 121, "b": 203, "op": "+"}, {"k": "pvchart", "digits": 121}], {"k": "column", "op": "+", "a": 121, "b": 203, "mode": "steps"}),
        ([{"k": "base10", "a": 480, "b": 309, "op": "+"}, {"k": "pvchart", "digits": 480}], {"k": "pvchart", "digits": 480}),
        ([{"k": "base10", "a": 615, "b": 204, "op": "+"}, {"k": "pvchart", "digits": 615}], {"k": "column", "op": "+", "a": 615, "b": 204}),
        ([{"k": "base10", "a": 432, "b": 215, "op": "+"}, {"k": "pvchart", "digits": 432}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [432, 215]}),
    ],
    "exit": [
        ([{"k": "base10", "a": 345, "b": 432, "op": "+"}, {"k": "pvchart", "digits": 345}], {"k": "pvchart", "digits": 345}),
        ([{"k": "base10", "a": 524, "b": 373, "op": "+"}, {"k": "pvchart", "digits": 524}], {"k": "column", "op": "+", "a": 524, "b": 373}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 3 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 6, 'count2': 3, 'frames': 2}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['16 dirhams', '26 dirhams', '36 dirhams'], answer='26 dirhams', correct_when='Points to or taps 26 dirhams: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[242, 243, 244], answer=243, correct_when='Shows 243 (number cards, arrow cards or base ten): 243', tool={'k': 'pvchart', 'digits': 243}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 340 + 20 with your number cards.', choices=[350, 360, 370], answer=360, correct_when='Shows 360 (number cards, arrow cards or base ten): 360', tool={'k': 'pvchart', 'digits': 340}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 tens (fingers or the 4 card): 4 tens', tool={'k': 'base10', 'a': 345, 'op': 'show'}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 9, 'parts': [4, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 43 + 23 with your number cards.', choices=[65, 66, 67], answer=66, correct_when='Shows 66 (the number cards): 66', tool={'k': 'base10', 'a': 43, 'b': 23, 'op': '+'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 212 + 147 with your number cards.', choices=[358, 359, 360], answer=359, correct_when='Shows 359 (number cards, arrow cards or base ten): Ones: 2 + 7 = 9 · Tens: 1 + 4 = 5 · Hundreds: 2 + 1 = 3 · 212 + 147 = 359', tool={'k': 'base10', 'a': 212, 'b': 147, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 351 + 213 with your number cards.', choices=[563, 564, 565], answer=564, correct_when='Shows 564 (number cards, arrow cards or base ten): Ones: 1 + 3 = 4 · Tens: 5 + 1 = 6 · Hundreds: 3 + 2 = 5 · 351 + 213 = 564', tool={'k': 'pvchart', 'digits': 351}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Tiny put 32 under the hundreds and tens. Ones under ones: 425 + 32 = 457', tool={'k': 'base10', 'a': 425, 'b': 32, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 206 + 503 with your number cards.', choices=[708, 709, 710], answer=709, correct_when='Shows 709 (number cards, arrow cards or base ten): Ones 9 · Tens 0 + 0 = 0 · Hundreds 7 · 709', tool={'k': 'base10', 'a': 206, 'b': 503, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[975, 976, 977], answer=976, correct_when='Shows 976 after the steps: 314 + 121 = 435 · 121 + 420 = 541 · 435 + 541 = 976', tool={'k': 'base10', 'a': 314, 'b': 121, 'op': '+'}),
        dict(mode='say', prompt='Tell me the missing digits in ?52 + 33? = 9?5.', frame='The missing digits are ___, ___ and ___.', correct_when='Says them (or holds up the digit cards): Ones: 2 + 3 = 5 · Tens: 5 + 3 = 8 · Hundreds: 6 + 3 = 9 · 652 + 333 = 985', tool={'k': 'base10', 'a': 652, 'b': 333, 'op': '+'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 53 with your number cards.', choices=[86, 87, 88], answer=87, correct_when='Shows 87 (the number cards): 87 · 851', tool={'k': 'base10', 'a': 34, 'b': 53, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 230 + 169 with your number cards.', choices=[398, 399, 400], answer=399, correct_when='Shows 399 (number cards, arrow cards or base ten): 399 km', tool={'k': 'base10', 'a': 230, 'b': 169, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[566, 567, 568], answer=567, correct_when='Shows 567 (number cards, arrow cards or base ten): 567', tool={'k': 'base10', 'a': 362, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 624 + 53 with your number cards.', choices=[676, 677, 678], answer=677, correct_when='Shows 677 (number cards, arrow cards or base ten): 677 · 766', tool={'k': 'base10', 'a': 624, 'b': 53, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ... and ....', 'choices': [323, 324, 325], 'answer': 324, 'card': 'number'}, {'prompt': '324 and ___ and ....', 'choices': [244, 245, 246], 'answer': 245, 'card': 'number'}, {'prompt': '324 and 245 and ___.', 'choices': [568, 569, 570], 'answer': 569, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 324 · 245 · 569', tool={'k': 'base10', 'a': 121, 'b': 203, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[788, 789, 790], answer=789, correct_when='Shows 789 (number cards, arrow cards or base ten): 789', tool={'k': 'base10', 'a': 480, 'b': 309, 'op': '+'}),
        dict(mode='say', prompt='Tell me the missing digits in ?15 + 20? = 819.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): 6 · 4 · 615 + 204 = 819', tool={'k': 'base10', 'a': 615, 'b': 204, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 432 + 215 with your number cards.', choices=[646, 647, 648], answer=647, correct_when='Shows 647 (number cards, arrow cards or base ten): 647 · 647 · Yes: the same ones, tens and hundreds are added.', tool={'k': 'base10', 'a': 432, 'b': 215, 'op': '+'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 345 + 432 with your number cards.', choices=[776, 777, 778], answer=777, correct_when='Shows 777 (number cards, arrow cards or base ten): 777', tool={'k': 'base10', 'a': 345, 'b': 432, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 524 + 373 with your number cards.', choices=[896, 897, 898], answer=897, correct_when='Shows 897 (number cards, arrow cards or base ten): 897 · No: every column is less than 10', tool={'k': 'base10', 'a': 524, 'b': 373, 'op': '+'}),
    ],
})
