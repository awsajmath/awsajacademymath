"""G5 · Form expressions.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: green cube = the letter (an unknown number),
small red square = 1, bar models with a letter part, and function machine boxes. No substitution (that is Step 4)."""
import svg
from svg import _svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._yb09 import add_intros, add_tools

_F = 'font-family="Andika, sans-serif"'
WBOX = '<span class="box" style="width:27mm"></span>'          # wide box: room to write a whole expression
GREEN, GTOP, GSIDE, RED = "#7cc242", "#a6dd74", "#4f8f22", "#e04a3a"

def _it(v):
    """letters in italic, numbers and signs upright (svg tspans)."""
    import re
    v = str(v)
    if re.search(r'[A-Za-z]{2}', v):
        return v
    return "".join(f'<tspan font-style="italic">{ch}</tspan>' if ch.isalpha() else ch for ch in v)

def _cube(x, y, s, letter, crossed=False):
    d = s * 0.28
    b = (f'<polygon points="{x},{y+d} {x+d},{y} {x+s+d},{y} {x+s},{y+d}" fill="{GTOP}" stroke="#222" stroke-width="1.4"/>'
         f'<polygon points="{x+s},{y+d} {x+s+d},{y} {x+s+d},{y+s} {x+s},{y+s+d}" fill="{GSIDE}" stroke="#222" stroke-width="1.4"/>'
         f'<rect x="{x}" y="{y+d}" width="{s}" height="{s}" fill="{GREEN}" stroke="#222" stroke-width="1.4"/>')
    if letter:
        b += f'<text x="{x+s/2}" y="{y+d+s*0.7}" {_F} font-style="italic" font-weight="700" font-size="{s*0.62:.0f}" text-anchor="middle">{letter}</text>'
    if crossed:
        b += (f'<line x1="{x-3}" y1="{y-2}" x2="{x+s+d+3}" y2="{y+s+d+3}" stroke="#111" stroke-width="2.6"/>'
              f'<line x1="{x+s+d+3}" y1="{y-2}" x2="{x-3}" y2="{y+s+d+3}" stroke="#111" stroke-width="2.6"/>')
    return b

def _one(x, y, s):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{RED}" stroke="#222" stroke-width="1.4"/>'

def cubes(seq, letter="x", s=34, show_letter=True):
    """a row of cubes: 'x' = green cube (the letter), '1' = small red square (one). A gap between groups."""
    d = s * 0.28; o = s * 0.62
    body, x, prev = "", 4, None
    for ch in seq:
        if ch == " ":
            x += s * 0.5; continue
        if prev is not None and ch != prev:
            x += s * 0.35
        if ch == "x":
            body += _cube(x, 4, s, letter if show_letter else ""); x += s + d + 5
        else:
            body += _one(x, 4 + d + s - o, o); x += o + 5
        prev = ch
    return _svg(x + 2, s + d + 8, body)

def key(letter="x", s=34):
    """the key: green cube = the letter, red square = 1."""
    d = s * 0.28; o = s * 0.62
    body = _cube(4, 4, s, letter)
    body += f'<text x="{s+d+14}" y="{4+d+s*0.72}" {_F} font-size="{s*0.6:.0f}">= <tspan font-style="italic">{letter}</tspan></text>'
    X = s + d + 90
    body += _one(X, 4 + d + s - o, o)
    body += f'<text x="{X+o+10}" y="{4+d+s*0.72}" {_F} font-size="{s*0.6:.0f}">= 1</text>'
    return _svg(X + o + 54, s + d + 8, body)

def cube_rows(rows, letter="x", s=30):
    """several rows of cubes with a label on the left: [(label, seq), ...]."""
    import re
    parts, y, W = "", 0, 0
    for lab, seq in rows:
        c = cubes(seq, letter, s)
        w = float(re.search(r'width="([\d.]+)"', c).group(1)); h = float(re.search(r'height="([\d.]+)"', c).group(1))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', c)
        parts += f'<text x="2" y="{y+h*0.68}" {_F} font-weight="700" font-size="{s*0.62:.0f}">{lab}</text>'
        parts += f'<svg x="{s*1.9}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        y += h + 14; W = max(W, w + s * 1.9)
    return _svg(W, y - 14, parts)

def bar(parts, total=None, total_label="", h=46, unit=34):
    """bar model: parts = [(label, width_in_units, fill)]. A brace below shows the whole: `total` text or None = box to fill."""
    W = sum(p[1] for p in parts) * unit
    body, x = "", 4
    for lab, wu, fill in parts:
        w = wu * unit
        body += f'<rect x="{x}" y="4" width="{w}" height="{h}" fill="{fill}" stroke="#222" stroke-width="1.8"/>'
        if lab:
            body += f'<text x="{x+w/2}" y="{4+h/2+8}" {_F} font-size="22" text-anchor="middle">{_it(lab)}</text>'
        x += w
    by = 4 + h + 8
    body += (f'<path d="M4 {by} L4 {by+10} L{4+W} {by+10} L{4+W} {by}" fill="none" stroke="#1f4e8c" stroke-width="2"/>'
             f'<line x1="{4+W/2}" y1="{by+10}" x2="{4+W/2}" y2="{by+20}" stroke="#1f4e8c" stroke-width="2"/>')
    ty = by + 26
    H = ty + 4
    if total_label:
        body += f'<text x="{4+W/2}" y="{ty+16}" {_F} font-size="18" fill="#1f4e8c" text-anchor="middle">{total_label}</text>'
        ty += 24; H = ty + 4
    if total is None:
        bw = 150
        body += f'<rect x="{4+W/2-bw/2}" y="{ty}" width="{bw}" height="44" fill="white" stroke="#222" stroke-width="1.8"/>'
        H = ty + 48
    elif total:
        body += f'<text x="{4+W/2}" y="{ty+24}" {_F} font-size="24" text-anchor="middle">{_it(total)}</text>'
        H = ty + 32
    out = _svg(W + 8, H, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if total is None else out

def machine(inp, ops, out, bw=78, bh=62, gap=46, labels=True):
    """function machine: input box (blue) → op boxes → output box (red). None = blank box to write in."""
    items = [("in", inp)] + [("op", o) for o in ops] + [("out", out)]
    body, x = "", 4
    for i, (k, v) in enumerate(items):
        w = bw if k != "op" else bw * 0.95
        col = {"in": "#2f6fd0", "op": "#222", "out": "#d62828"}[k]
        fill = "#fff" if k != "op" else "#fdeebd"
        body += f'<rect x="{x}" y="22" width="{w}" height="{bh}" rx="4" fill="{fill}" stroke="{col}" stroke-width="2.4"/>'
        if k == "in" and labels:
            body += f'<text x="{x+w/2}" y="16" {_F} font-size="15" text-anchor="middle" fill="#2f6fd0">Input</text>'
        if k == "out" and labels:
            body += f'<text x="{x+w/2}" y="16" {_F} font-size="15" text-anchor="middle" fill="#d62828">Output</text>'
        if v is not None:
            fs = 26 if len(str(v)) <= 4 else 21
            body += f'<text x="{x+w/2}" y="{22+bh/2+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{_it(v)}</text>'
        x += w
        if i < len(items) - 1:
            ay = 22 + bh / 2
            body += (f'<line x1="{x+6}" y1="{ay}" x2="{x+gap-14}" y2="{ay}" stroke="#2f6fd0" stroke-width="4"/>'
                     f'<polygon points="{x+gap-16},{ay-8} {x+gap-5},{ay} {x+gap-16},{ay+8}" fill="#2f6fd0"/>')
            x += gap
    s = _svg(x + 4, 22 + bh + 4, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if None in [inp, out] + list(ops) else s

def rect_sides(a="a", b="b", w=190, h=100):
    """rectangle with every side labeled (for perimeter)."""
    x0, y0 = 30, 26
    body = (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#e9f2fb" stroke="#222" stroke-width="2.2"/>'
            f'<text x="{x0+w/2}" y="{y0-8}" {_F} font-style="italic" font-size="22" text-anchor="middle">{a}</text>'
            f'<text x="{x0+w/2}" y="{y0+h+24}" {_F} font-style="italic" font-size="22" text-anchor="middle">{a}</text>'
            f'<text x="{x0-16}" y="{y0+h/2+8}" {_F} font-style="italic" font-size="22" text-anchor="middle">{b}</text>'
            f'<text x="{x0+w+16}" y="{y0+h/2+8}" {_F} font-style="italic" font-size="22" text-anchor="middle">{b}</text>')
    return _svg(x0 + w + 32, y0 + h + 32, body)

def two_cubes(left, right, letter="n"):
    """two cube pictures side by side with a caption under each."""
    a = cubes(left[1], letter, 30); b = cubes(right[1], letter, 30)
    import re
    def cap(s, t):
        w = float(re.search(r'width="([\d.]+)"', s).group(1))
        return svg.stack(s, _svg(w, 30, f'<text x="{w/2}" y="22" {_F} font-size="20" text-anchor="middle">{_it(t)}</text>'), gap=4)
    return svg.side_by_side(cap(a, left[0]), cap(b, right[0]), gap=50)

EXPR = f'<p class="frame">Expression: {WBOX}</p>'
CO = f'<p class="frame">{SBOX} cubes and {SBOX} ones</p>'

L = dict(
    id="G5_Form_expressions", warm_h=30, check_h=48,
    tools=["cube", "counters", "grid", "numberline"],
    grade="Grade 5",
    title="Form expressions",
    ican="I can use a letter for a number I do not know. I can write an expression.",
    ccss="6.EE.A.2.A",
    wrm="WRM Year 6 · Spring Block 2 · Step 3",
    warm_domains=["Number", "Add", "Geometry", "Fractions"],
    warm=[
        dict(low=dict(q=f'Round to the nearest 100.<p class="big">4,678 → {BOX}</p>', a="4,700", slide="Round 4,678 to the nearest 100."),
             high=dict(q=f'Round to the nearest 1,000.<p class="big">345,621 → {BOX}</p>', a="346,000", slide="Round 345,621 to the nearest 1,000.")),
        dict(low=dict(q=f'<p class="big">3,450 + 1,280 = {BOX}</p>', a="4,730", slide="3,450 + 1,280 = ___"),
             high=dict(q=f'<p class="big">4,005 − 1,998 = {BOX}</p>', a="2,007", slide="4,005 − 1,998 = ___")),
        dict(low=dict(q=f'A triangle has 3 equal sides. What type is it?{choices(["equilateral", "isosceles", "scalene"])}', a="equilateral", slide="A triangle has 3 equal sides. Is it equilateral, isosceles or scalene?"),
             high=dict(q=f'A triangle has a 110° angle. What type is it?{choices(["acute", "right", "obtuse"])}', a="obtuse (110° is more than 90°)", slide="A triangle has a 110° angle. Is it an acute, right or obtuse triangle?")),
        dict(low=dict(q=f'<p class="big">⅛ of 56 = {BOX}</p>', a="7", slide="⅛ of 56 = ___"),
             high=dict(q=f'<p class="big">¾ of 20 = {BOX}</p>', a="15", slide="¾ of 20 = ___")),
    ],
    prereq=[
        dict(q=f'Find the output. <div class="vis">{machine(5, ["× 3", "+ 2"], None, bw=56, bh=56, gap=30, labels=False)}</div>', a="17", slide="5 → × 3 → + 2 → ?"),
        dict(q=f'Find 3 more than 10.<p class="big">{BOX}</p>', a="13", slide="3 more than 10 is ___"),
        dict(q=f'<p class="big">4 + 4 + 4 = 3 × {SBOX}</p>', a="4", slide="4 + 4 + 4 = 3 × ___", calc=False),
    ],
    intro=dict(
        vocab=[("unknown", "a number we do not know yet"), ("expression", "numbers and letters with + − × ÷, like n + 3"),
               ("simplify", "put the same things together: cubes with cubes, ones with ones")],
        svg=svg.stack(key("x"), cubes("xx111", "x", 34), gap=16),
        rule="A letter stands for a number we do not know. Count the cubes, then the ones: 2 cubes and 3 ones is 2x + 3.",
        stem="___ cubes and ___ ones is ___x + ___.",
    ),
    ido=[
        dict(prompt="Reem is h cm tall. Reem grows 3 cm. Write Reem's new height.", svg=bar([("h", 4, "#d6ecd0"), ("3", 1.4, "#f8cfca")], "", "new height"),
             work=EXPR, a="h + 3",
             notes="SAY: 'We do not know Reem's height. We call it h. h is a number.' Point to the bar: 'h, then 3 more.' Write h + 3. SAY: '3 more than h is h + 3.'"),
        dict(prompt="Write the expression for the cubes.", svg=svg.stack(key("x"), cubes("xx111", "x"), gap=16), work=CO + EXPR,
             a="2 cubes and 3 ones. 2x + 3",
             notes="DO: Point to the key: 'A cube is x. A red square is 1.' Count: 'x, x: 2 cubes is 2x.' Then the ones: '3 ones.' Write 2x + 3. SAY: 'The 2 in front tells how many x.'"),
    ],
    wedo=[
        dict(prompt="Majid has some frogs (f). Majid catches 2 more. Write an expression.", svg=bar([("f", 4, "#fdeebd"), ("", 1, "#f8cfca"), ("", 1, "#f8cfca")], "", "all the frogs"),
             work=EXPR, a="f + 2",
             notes="ASK: 'Do we know how many frogs Majid has?' (No, so we use f.) 'How many more?' (2). Partners say: '2 more than f is f + 2.'"),
        dict(prompt="Write the expression for the cubes.", svg=svg.stack(key("x"), cubes("xxx111", "x"), gap=16), work=CO + EXPR, a="3 cubes and 3 ones. 3x + 3",
             notes="Students count the cubes first, then the ones. Partner A points, partner B says the stem: '3 cubes and 3 ones is 3x + 3.'"),
        dict(prompt="Complete both machines. Then compare them.", svg=svg.stack(machine("x", ["× 2"], None, bw=66, gap=34), machine("x", ["+ 2"], None, bw=66, gap=34), gap=12),
             work=f'<p class="frame">× 2 → {WBOX}</p><p class="frame">+ 2 → {WBOX}</p>', a="2x and x + 2. They are not the same.",
             notes="Top: 'x times 2. We do not write the × sign. We write 2x: two x.' Bottom: 'x add 2 is x + 2.' ASK: 'Is 2x the same as x + 2?' Build both: 2 cubes, or 1 cube and 2 ones. Not the same."),
        dict(prompt="Simplify. Put cubes with cubes and ones with ones.", svg=cubes("xxx1111 xx", "y"), work=f'<p class="frame">3y + 4 + 2y = {WBOX}</p>', a="5y + 4",
             notes="DO: Move the 2 cubes next to the 3 cubes. Count: 5 cubes is 5y. The ones stay: 4. SAY: 'Cubes with cubes, ones with ones.' Watch for 9y (adding the ones to the cubes)."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the expression for the cubes.", svg=cubes("xxx11111", "x"), work=CO + EXPR, a="3x + 5"),
        dict(stars=1, prompt="Write the expression for the cubes.", svg=cubes("x111", "x"), work=CO + EXPR, a="x + 3"),
        dict(stars=1, prompt="Joud has some stickers (s). Joud buys 5 more. Write an expression.", svg=bar([("s", 4, "#d6ecd0")] + [("", 0.8, "#f8cfca")] * 5, "", "all the stickers"),
             work=EXPR, a="s + 5"),
        dict(stars=2, prompt="Write each one as an expression.",
             work=f'<p class="frame">4 more than n = {WBOX}</p><p class="frame">double n = {WBOX}</p><p class="frame">n multiplied by 3 = {WBOX}</p>',
             a="n + 4; 2n; 3n"),
        dict(stars=2, prompt="Simplify. Use the cubes to help.", svg=cubes("bbbb1bb".replace("b", "x"), "b"),
             work=f'<p class="frame">4b + 1 + 2b = {WBOX}</p>', a="6b + 1"),
        dict(stars=2, prompt="Rania says n + 3 is the same as 3n. Circle Yes or No.", svg=two_cubes(("n + 3", "x111"), ("3n", "xxx"), "n"),
             work=yes_no() + f'<p class="frame">n + 3 is {SBOX} cube and {SBOX} ones.</p>', a="No. n + 3 is 1 cube and 3 ones. 3n is 3 cubes."),
        dict(stars=3, prompt="Complete the function machine.", svg=machine("x", ["× 3", "+ 2"], None, bw=70), work=EXPR, a="3x + 2"),
        dict(stars=3, prompt="Write an expression for the perimeter. Then simplify it.", svg=rect_sides("a", "b"),
             work=f'<p class="frame">a + b + {SBOX} + {SBOX}</p><p class="frame">= {WBOX}</p>', a="a + b + a + b = 2a + 2b"),
    ],
    exit=[
        dict(wide=True, prompt="Write each one as an expression.",
             work=f'<p class="frame">5 more than y = {WBOX}</p><p class="frame">double y = {WBOX}</p>', a="y + 5; 2y"),
        dict(wide=True, prompt="Simplify.", work=f'<p class="frame">3a + 2 + a + a = {WBOX}</p>', a="5a + 2"),
    ],
)

# ---------- Guide D (Y6 Spr B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 3 · Form expressions"
L["guide_url"] = "https://drive.google.com/file/d/1MbXqTh-tFnMZUrzgS8SXZxD7X2vUZ_Na/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A letter stands for an unknown number, so “3 more than n” is written n + 3 and “double n” is written 2n, and n + 3 is not the same as 3n.</p>
<div class="dnm"><b>Do not miss:</b> a letter is a number we do not know yet. An expression shows what happens to it. n + 3 adds 3 ones; 3n is three n's.</div>
<h4>Key model</h4><p>Cube = the letter, red square (counter) = 1. Build 2x + 3 with tiles. Bar model for “more than”. Function machines with a letter going in.</p>
<h4>Avoid</h4><p>Putting a number in for the letter (substitution is Step 4). Keep it symbolic. The ÷ to fraction case (x/2) is left out for this group.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: times facts (fluency), place value (last term), fractions (last month), geometry (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Function machine with numbers: 5 → × 3 → + 2 = 17.</li><li>“More than” with a number: 3 more than 10 is 13.</li><li>Repeated addition is multiplication: 4 + 4 + 4 = 3 × 4.</li></ul>
<div class="dnm"><b>Gate:</b> if x + x + x = 3x (three of the same thing) is not secure, coefficients (2x, 3x) and simplifying will fail. Build it with cubes before any writing. Run the instructional assistant pre-teach: cubes and counters through + and × machines.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>unknown</b> = a number we do not know yet</li><li><b>expression</b> = numbers and letters with + − × ÷ (no = sign)</li><li><b>simplify</b> = put the same things together</li></ul>
<h4>Teacher words</h4><ul><li>“The letter stands for a number we do not know yet.”</li><li>“3 more than n: do we add or multiply?”</li><li>“How many cubes? That is the number in front of the letter.”</li><li>“x × 2: we write it as 2x.”</li></ul>
<h4>Routine</h4><p>Read it, build it with tiles, say it (“2 cubes and 3 ones”), write it, check. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cube = the letter, red square = 1.</li><li>“More than” with a bar model: h + 3.</li><li>Count cubes, then ones: 2x + 3.</li><li>We Do: fix the rule x × 2 = 2x, and compare it with x + 2.</li><li>Then simplify (cubes with cubes) and function machines.</li></ol>
<h4>Watch for</h4><ul><li><b>n + 3 read as 3n:</b> build both. “n + 3 is one cube and 3 ones. 3n is three cubes.”</li><li><b>Writing x × 2 or 2 × x:</b> “We drop the × sign: 2x.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the cubes or bar, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>3y + 4 + 2y = 9y:</b> “Cubes with cubes, ones with ones. Keep them apart.”</li><li><b>Counting all the tiles as cubes (6x for 3x + 3):</b> “Which tiles are cubes? Cubes with cubes, ones with ones.”</li></ul>
<h4>If stuck</h4><p>Do the number case first (“3 more than 10”), then swap the number for the letter.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep cubes and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: letter = unknown, “more than” → +, count cubes → the number in front, and n + 3 is not 3n. Leave the ★★★ machine and perimeter until forming and simplifying are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>“5 more than y” = y + 5 and “double y” = 2y. Shows: turns words into an expression; uses the 2n rule.</li><li>3a + 2 + a + a = 5a + 2. Shows: collects like terms (cubes with cubes).</li></ul>
<h4>Show call</h4><p>Show 2 cubes and 1 one, and 1 cube and 2 ones. “Which is 2n + 1? Which is n + 2? Why are they different?” (The number in front counts the cubes; the + number counts the ones.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ cubes and ___ ones is ___x + ___.” · “___ more than n is n + ___.”</p><h4>Support</h4><p>Keep linking cubes (the letter) and counters (ones) on the tables. Say “two x” for 2x.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow a multiplication chart, a number line for box 2, fraction strips for box 3 and a straight-angle card for box 4.")
for p, g in zip(L["prereq"], [
    _gd(point="A function machine does the steps in order.", say="“5 goes in. Times 3 first: 15. Then add 2.”",
        ell="Point box 1, then box 2. Frame: “First I ___, then I ___.”",
        tier2="Write each step's answer under the arrow.", watch="Adding first (5 + 2 = 7, then × 3). Say: “Left to right. Which box is first?”", stuck="If insecure, recap 2-step machines (last lesson) before the main lesson."),
    _gd(point="“More than” means add.", say="“3 more than 10? Do we add or multiply?”", ell="Gesture: hands apart for “more”. Students say: “3 more than 10 is 13.”",
        tier2="Number line: start at 10 and jump 3.",
        watch="Writing 30 (multiplying). Say: “More than means add. 10 and 3 more.”"),
    _gd(point="Repeated addition is multiplication: 3 groups of 4.", say="“How many 4s? So 3 × 4.”",
        ell="Pre-teach “groups of”. Frame: “3 groups of 4 is 3 × 4.”",
        tier2="Three cups of 4 counters.",
        watch="Writing 12 in the box (the total, not the group size). Say: “3 times what? How many in each group?”",
        stuck="Gate: if this is not secure, x + x + x = 3x will not land. Build it with cubes first (instructional assistant pre-teach)."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: unknown, expression and simplify.", point="A letter stands for a number we do not know yet. An expression shows what happens to it.",
                       ell="Pre-teach 3 words only: unknown, expression, simplify. Say each, students repeat, point to the cubes. Read 2x as “two x”.",
                       student="“___ cubes and ___ ones is ___x + ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: a green cube (the letter) and red counters (ones). Build the expression before writing it. Say “the letter” or “the unknown”, not “variable” yet.")
for p, g in zip(L["ido"], [
    _gd(point="“More than” means add: h then + 3 gives h + 3.", say="“We do not know Reem's height. We call it h. 3 more than h is h + 3.”", student="“Reem's new height is h + 3.”",
        ell="Point to the h part, then the 3 part, then the whole bar. Students echo.", tier2="Do the number case first: “If Reem is 140 cm, Reem is now 143 cm.” Then swap 140 for h.",
        watch="Writing 3h (multiplying). Say: “Did Reem grow 3 times as tall, or 3 cm more?”"),
    _gd(point="Count the cubes (the number in front), then the ones.", say="“x, x: 2 cubes is 2x. 3 ones is 3. So 2x + 3.”", student="“2 cubes and 3 ones is 2x + 3.”",
        ell="Point to cubes, then ones, then write.",
        tier2="Real green cubes and red counters: sort them into two piles before writing.",
        watch="Writing xx + 3 or x2 + 3: “How many x? Write the number in front.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="An unknown amount gets a letter: some frogs = f.", say="“Do we know how many frogs? No. So we call it f.”", student="“2 more than f is f + 2.”", ell="Teach “some” = we do not know how many.",
        tier2="A cup with a lid for the frogs (f) and 2 counters beside it.",
        watch="Writing 2f. Say: “2 more frogs, or 2 times the frogs?”"),
    _gd(point="Read a tile picture as an expression.", say="“How many cubes? How many ones?”", ell="Partner A points, partner B says the stem.",
        tier2="Cover the ones with a hand, count the cubes, then uncover.",
        watch="Counting all 6 tiles as 6x. Say: “Cubes with cubes, ones with ones.”"),
    _gd(point="The 2n rule: x × 2 is written 2x. x + 2 is different.", say="“x times 2. We drop the × sign. We write 2x.” Then: “x add 2 is x + 2.”", student="“Double x is 2x. 2 more than x is x + 2.”",
        ell="Read aloud: “2x is two x”, “x + 2 is x plus 2”. Choral both.",
        tier2="Build both outputs with cubes: 2 cubes, or 1 cube and 2 ones.", watch="Writing x × 2 or x2, or writing 2x for both machines."),
    _gd(point="Simplify: collect like terms. Cubes with cubes, ones with ones.", say="“Move the cubes together. How many cubes now?”",
        ell="Pre-teach “simplify” = put the same things together. Gesture: sweep the cubes into one group.",
        tier2="Students move real cubes together on the desk.",
        watch="9y (adding the 4 ones to the cubes): “Cubes with cubes, ones with ones.”", stuck="Do 3 cubes + 2 cubes first, then add the 4 ones."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Tiles to expression: 3 cubes and 5 ones.",
        steps="1. Count the cubes: 3, so 3x. 2. Count the ones: 5. 3. Write cubes first, then + ones: 3x + 5.",
        tell="“Count the cubes first, then the red ones. The number of cubes goes in front of x.”",
        ell="Frame: “3 cubes and 5 ones is 3x + 5.” Say it to a partner.",
        watch="Writing 8x (counting all tiles as cubes). Say: “Which ones are cubes?”",
        tier2="Build it with real cubes first."),
    _gd(point="One cube is x (not 1x).",
        steps="1. Count the cubes: 1, so x. 2. Count the ones: 3. 3. Write x + 3.",
        tell="“One cube is just x. You do not need to write the 1.”",
        ell="Read “x + 3” aloud as “x plus 3”.",
        tier2="Real cube and 3 counters on the desk.",
        watch="Writing 1x + 3: fine, but tidy to x + 3. Or 3x (swapping cubes and ones)."),
    _gd(point="Bar model: s and 5 more.",
        steps="1. The long part is the stickers Joud has: s. 2. Joud buys 5 more: + 5. 3. Write s + 5.",
        tell="“Look for the key words “5 more”. More means add.”",
        ell="Pre-teach “stickers” and “buys”. Point to the 5 small parts: “5 more”.",
        tier2="A cup (s) and 5 counters. Say “some and 5 more”.",
        watch="Writing 5s (multiplying): “Did Joud buy 5 times as many?”"),
    _gd(point="★★ Words to expressions: more than, double, multiplied by.",
        steps="1. Underline the key word. 2. More than: n + 4. 3. Double: 2n. 4. Multiplied by 3: 3n, number in front.",
        tell="“Find the key word first. Look out: we write 3n, not n × 3.”",
        ell="Underline the key word: more (+), double (× 2), multiplied (×).",
        tier2="Cubes for each: 1 cube and 4 ones, 2 cubes, 3 cubes.",
        watch="Writing n × 3 instead of 3n. Say: “Drop the × sign. Number in front.”"),
    _gd(point="★★ Simplify with cubes: 4b + 2b = 6b, the 1 stays.",
        steps="1. Move the cubes together: 4b + 2b. 2. Count them: 6b. 3. The ones stay on their own: + 1. 4. Write 6b + 1.",
        tell="“Cubes with cubes, ones with ones. Look out: the 1 is not a cube.”",
        ell="Frame: “6 cubes and 1 one is 6b + 1.”",
        tier2="Real cubes: slide them together on the desk.",
        watch="7b (adding the 1 to the cubes). Say: “Is the red square a cube?”"),
    _gd(point="★★ n + 3 is not the same as 3n.",
        steps="1. Build n + 3: 1 cube and 3 ones. 2. Build 3n: 3 cubes. 3. Compare the pictures. 4. Decide and fill the stem.",
        tell="“Look at the pictures. Are they the same tiles? n + 3 adds; 3n is three n's.”",
        ell="Frame: “n + 3 is 1 cube and 3 ones. 3n is 3 cubes.”",
        tier2="Forced choice: “Is 3n 3 cubes or 1 cube and 3 ones?”",
        watch="Agreeing with Rania because both have a 3 and an n. Say: “Count the cubes in each.”",
        student="“Rania is wrong. n + 3 adds 3 ones. 3n is three n's.”", reveals="Adding versus a coefficient (the WR-flagged error)."),
    _gd(point="★★★ Two-step machine: × 3 first, then + 2.",
        steps="1. Box 1: x × 3 is 3x. 2. Box 2: 3x + 2. 3. Write the output: 3x + 2.",
        tell="“Do the first box, then carry it to the next. Write × 3 as 3x.”",
        ell="Frame: “First I × 3, that gives 3x, then I + 2.”",
        tier2="Build it: 1 cube, make 3 cubes, then add 2 ones.",
        watch="Writing x + 2 × 3 or 3x × 2. Say: “What came out of box 1?”", reveals="Uses the 2n rule inside a two-step machine. Skip if overloaded."),
    _gd(point="★★★ Perimeter: add all four sides, then simplify.",
        steps="1. Trace each side: a, b, a, b. 2. Write a + b + a + b. 3. Put the a's together: 2a. 4. Put the b's together: 2b. 5. Write 2a + 2b.",
        tell="“Perimeter is all the way around, four sides. Look out: a and b are different, so they stay apart.”",
        ell="Pre-teach “perimeter” with a gesture: finger goes all around the edge.",
        student="“a + b + a + b is 2a + 2b.”", watch="Leaving a + b + a + b: “Correct, but tidy it.” Or adding a and b into 2ab.", tier2="Trace each side with a finger as you write it."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Turn words into expressions: y + 5 and 2y.",
        ell="Remind once: underline the key word (more, double).",
        tier2="Cubes on the table to build each one first.",
        watch="5y for “5 more than y”, or y + 2 for “double y”. Note who mixes them up.",
        reveals="Turns phrases into notation and uses the 2n rule. Students who write y × 2 or 5y need the cube contrast again."),
    _gd(point="Simplify 3a + 2 + a + a = 5a + 2.",
        ell="Remind the stem once: “cubes with cubes, ones with ones”.",
        tier2="Allow cubes: build 3a, 2 ones, a, a, then collect.",
        watch="3a + a + a written as 4a (counting a + a as one a). Note it.",
        reveals="Collects like terms. Students who write 7a or 7 need tomorrow's pre-teach with cubes."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
from defs._g5_coordinates import grid as _grid
FM = lambda inp, rules, out, **k: dict(k="functionmachine", input=inp, rules=rules, output=out, **k)
add_intros(L,
    prereq=["In this problem we run a 2-step machine.", "In this problem we find 3 more than 10.", "In this problem we write adding as multiplying."],
    ido=["In this problem we use a letter for Reem's height.", "In this problem we write the cubes as an expression."],
    wedo=["In this problem we use a letter for Majid's frogs.", "In this problem we write the cubes as an expression.",
          "In this problem we compare × 2 and + 2.", "In this problem we simplify. Cubes go with cubes."],
    youdo=["In this problem we write 3 cubes and 5 ones.", "In this problem we write 1 cube and 3 ones.",
           "In this problem we use a letter for Joud's stickers.", "In this problem we turn words into expressions.",
           "In this problem we simplify with cubes.", "In this problem we check Rania: is n + 3 the same as 3n?",
           "In this problem a letter goes into a 2-step machine.", "In this problem we write the perimeter. Then we simplify."],
    exit=["In this problem we turn words into expressions.", "In this problem we simplify."])
add_tools(L, "prereq", [[FM(5, ["× 3", "+ 2"], "?", answer=17)], [{"k": "numberline", "from": 8, "to": 15, "jumps": [[10, 13, "+ 3"]]}],
                        [{"k": "equalgroups", "groups": 3, "each": 4}]])
add_tools(L, "ido", [[{"k": "barmodel", "mode": "partwhole", "parts": ["h", 3], "whole": "?", "unit": "cm"}], [{"k": "cube"}, {"k": "counters", "n": 3}]])
add_tools(L, "wedo", [[{"k": "barmodel", "mode": "partwhole", "parts": ["f", 2], "whole": "?"}], [{"k": "cube"}, {"k": "counters", "n": 3}],
                      [FM("x", ["× 2"], "?", answer="2x"), FM("x", ["+ 2"], "?", answer="x + 2")], [{"k": "cube"}, {"k": "counters", "n": 4}]])
add_tools(L, "youdo", [[{"k": "cube"}, {"k": "counters", "n": 5}], [{"k": "cube"}, {"k": "counters", "n": 3}],
                       [{"k": "barmodel", "mode": "partwhole", "parts": ["s", 5], "whole": "?"}], [{"k": "cube"}],
                       [{"k": "cube"}, {"k": "counters", "n": 1}], [{"k": "cube"}, {"k": "counters", "n": 3}],
                       [FM("x", ["× 3", "+ 2"], "?", answer="3x + 2")], [{"k": "shapes2d", "shapes": ["rectangle"]}]])
add_tools(L, "exit", [[{"k": "cube"}], [{"k": "cube"}, {"k": "counters", "n": 2}]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'<p class="big">6 × 12 = {BOX}</p>', a="72", slide="6 × 12 = ___", strand="Times facts", when="fluency", calc=True),
    dict(q=f'Round to the nearest 100.<p class="big">4,678 → {BOX}</p>', a="4,700", slide="Round 4,678 to the nearest 100.", strand="Place value", when="last term", calc=False),
    dict(q=f'<p class="big">¾ of 20 = {BOX}</p>', a="15", slide="¾ of 20 = ___", strand="Fractions", when="last month", calc=False),
    dict(q=f'A straight angle is split into 2 angles. One is 110°. Find the other.<p class="frame">{BOX}°</p>', a="70°",
         slide="A straight angle is split into 2 angles. One is 110°. Find the other.", strand="Geometry", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will use a letter for a number we do not know. We will write expressions."


# ---------- qw7 (27 Nov): every problem's tools pre-loaded + a visual / concrete support card; warm-up guides ----------
import json as _json, html as _html, re as _re


def _sup(L, S):
    """S: {part: [(tools, concrete, visual, say), ...]} one per problem. tools None keeps the problem's own pre-loaded
    tools row. Tools row first, support card last (def-only)."""
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, conc, vis, say) in zip(L[sec], lst):
            g0 = p.get("guide", "")
            m = _re.match(r'^<div class="gtools" data-tools="([^"]*)"></div>', str(g0))
            if tools is None:
                tools = _json.loads(_html.unescape(m.group(1)))
            g = str(g0)[m.end():] if m else str(g0)
            g = (f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g
                 + _gd(support=dict(concrete=conc, visual=vis, say=say, tools=tools)))
            ng = type(g0)(g) if isinstance(g0, str) else g
            if hasattr(g0, "kw"): ng.kw = dict(g0.kw, tools=tools, support=dict(concrete=conc, visual=vis, say=say, tools=tools))
            p["guide"] = ng


_W = lambda intro, steps, point, ell, tier2, watch, tools, sup: _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch,
                                                                     tools=tools, support=dict(zip(("concrete", "visual", "say"), sup), tools=tools))
OBJ = lambda nx, n1: {"k": "objects", "items": ([{"kind": "cube", "n": nx, "color": "green"}] if nx else []) + ([{"kind": "cube", "n": n1, "color": "red", "size": "small"}] if n1 else [])}
PWQ = lambda parts, unit="": {"k": "barmodel", "mode": "partwhole", "parts": parts, "whole": "?", **({"unit": unit} if unit else {})}
_sup(L, {
    "prereq": [
        ([FM(5, ["× 3", "+ 2"], "?", answer=17), {"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": "?", "answer": 15}],
         ["Make 3 groups of 5 counters: 15.", "Add 2 more counters: 17."], ["Draw the machine. Write 15 under the × 3 arrow.", "Then 17 under the + 2 arrow."], "“The machine works in order: × 3 first, then + 2.”"),
        ([{"k": "numberline", "from": 8, "to": 15, "jumps": [[10, 13, "+ 3"]]}, {"k": "bundles", "tens": 1, "ones": 3}],
         ["Show 10 with a ten rod.", "Put 3 more cubes beside it: 13."], ["Number line: start at 10.", "Jump 3 to 13."], "“More than means we add.”"),
        ([{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}],
         ["Put 4 counters in each of 3 cups.", "Say: “3 groups of 4.”"], ["Draw 3 rows of 4 dots.", "Write 4 + 4 + 4 = 3 × 4."], "“Adding the same number again and again is multiplying.”"),
    ],
    "ido": [
        ([PWQ(["h", 3], "cm"), {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 20, "object": "ribbon"}],
         ["Hold a ribbon for Reem's height: we do not know it, call it h.", "Add a 3 cm piece to the end.", "Say: “h and 3 more is h + 3.”"], ["Bar: a long part h, a short part 3.", "Write h + 3 under the whole."], "“We do not know h, but we know it grows by 3: h + 3.”"),
        ([OBJ(2, 3)], ["Put 2 green cubes and 3 red squares on the desk.", "Sort them: cubes in one pile, ones in the other.", "Say: “2 cubes and 3 ones is 2x + 3.”"], ["Draw a ring around the cubes and a ring around the ones.", "Write 2x under the cubes, 3 under the ones."], "“The number in front of x counts the cubes.”"),
    ],
    "wedo": [
        ([PWQ(["f", 2])], ["Put a cup with a lid for Majid's frogs: f.", "Put 2 counters beside it.", "Say: “f and 2 more.”"], ["Bar: part f and part 2.", "Write f + 2."], "“We do not know how many frogs, so we use a letter.”"),
        ([OBJ(3, 3)], ["Put out 3 green cubes and 3 red squares.", "Sort them into 2 piles.", "Say: “3 cubes and 3 ones.”"], ["Ring the cubes, then the ones.", "Write 3x + 3."], "“Cubes with cubes, ones with ones.”"),
        ([FM("x", ["× 2"], "?", answer="2x"), FM("x", ["+ 2"], "?", answer="x + 2"), OBJ(2, 2)],
         ["× 2: put 2 green cubes. That is 2x.", "+ 2: put 1 green cube and 2 red squares. That is x + 2.", "Put them side by side: different tiles."], ["Draw 2 cubes, then 1 cube and 2 ones.", "Write 2x and x + 2."], "“Doubling x makes 2 cubes. Adding 2 makes 2 ones.”"),
        ([OBJ(5, 4)], ["Put out 3 cubes, 4 ones, then 2 more cubes.", "Slide the 2 cubes next to the 3: 5 cubes.", "The 4 ones stay: 5y + 4."], ["Ring all the cubes: 5y.", "Ring the ones: 4."], "“Only cubes join cubes. The ones stay ones.”"),
    ],
    "youdo": [
        ([OBJ(3, 5)], ["Put out 3 green cubes and 5 red squares.", "Count the cubes, then the ones."], ["Ring the cubes and the ones.", "Write 3x + 5."], "“3 cubes is 3x. 5 ones is 5.”"),
        ([OBJ(1, 3)], ["Put out 1 green cube and 3 red squares.", "1 cube is x."], ["Ring the cube, then the ones.", "Write x + 3."], "“One cube is just x.”"),
        ([PWQ(["s", 5])], ["Put a cup with a lid for Joud's stickers: s.", "Put 5 counters beside it."], ["Bar: part s and 5 small parts.", "Write s + 5."], "“More means add: s + 5.”"),
        ([OBJ(3, 0), PWQ(["n", 4]), {"k": "barmodel", "mode": "equal", "groups": 2, "each": "n", "total": "?"}],
         ["4 more than n: 1 cube and 4 ones.", "Double n: 2 cubes.", "n multiplied by 3: 3 cubes."], ["Bar n, 4 for n + 4.", "Bars of 2 and 3 equal parts of n for 2n and 3n."], "“More than adds ones. Double and multiplied by make more cubes.”"),
        ([OBJ(6, 1)], ["Put out 4 cubes, 1 red square, then 2 cubes.", "Slide the cubes together: 6.", "The 1 stays: 6b + 1."], ["Ring all the cubes: 6b.", "Ring the one: 1."], "“Cubes with cubes, ones with ones.”"),
        ([OBJ(1, 3), OBJ(3, 0)], ["Build n + 3: 1 cube and 3 red squares.", "Build 3n: 3 cubes.", "Compare: they are not the same tiles."], ["Draw both pictures.", "Circle the one with 3 cubes: 3n."], "“n + 3 adds 3 ones. 3n is three n's.”"),
        ([FM("x", ["× 3", "+ 2"], "?", answer="3x + 2"), OBJ(3, 2)], ["Start with 1 cube: x.", "× 3: make it 3 cubes.", "+ 2: add 2 red squares. 3x + 2."], ["Draw the machine.", "Write 3x after box 1, 3x + 2 after box 2."], "“Box 1 makes 3x. Box 2 adds 2.”"),
        ([{"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides"]}, PWQ(["a", "b", "a", "b"])], ["Lay 2 long straws (a) and 2 short straws (b) as a rectangle.", "Line them up: a, b, a, b.", "Put the a's together and the b's together: 2a + 2b."], ["Bar: a, b, a, b.", "Ring the a parts, then the b parts."], "“a and b are different lengths, so they stay apart.”"),
    ],
    "exit": [
        ([PWQ(["y", 5]), {"k": "barmodel", "mode": "equal", "groups": 2, "each": "y", "total": "?"}], ["5 more than y: 1 cube and 5 ones.", "Double y: 2 cubes."], ["Bar y, 5 for y + 5.", "Bar of 2 parts of y for 2y."], "“More than adds. Double makes 2 lots.”"),
        ([OBJ(5, 2)], ["Put out 3 cubes, 2 ones, 1 cube, 1 cube.", "Slide all the cubes together: 5.", "The 2 ones stay: 5a + 2."], ["Ring the cubes: 5a.", "Ring the ones: 2."], "“a is 1 cube, so a + a is 2 more cubes.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we multiply 6 × 12.", ["Think 6 × 10 = 60.", "Add 6 × 2 = 12.", "Write 72."],
       "6 groups of 12 is 6 groups of 10 and 6 groups of 2.", "Frame: “6 times 12 is ___.”", "Multiplication chart: column 12, down to row 6.",
       "Writing 62 or 612. Response: “6 tens is 60. 6 twos?”", [{"k": "multchart", "col": 12, "hit": [6, 12]}, {"k": "array", "rows": 6, "cols": 12}],
       (["Make 6 rows of 12 counters.", "Split each row into 10 and 2: 60 and 12."], ["Area model: 6 by 10 and 6 by 2.", "60 + 12 = 72."], "“Split 12 into 10 and 2.”")),
    _W("In this box we round 4,678 to the nearest 100.", ["Find the hundreds before and after: 4,600 and 4,700.", "Look at the tens: 7.", "Closer to 4,700."],
       "4,678 is past 4,650, the middle, so it is closer to 4,700.", "Frame: “4,678 is closer to ___.”", "Number line 4,600 to 4,700.",
       "Writing 4,600 or 4,680. Response: “Hundreds only. Is it past 4,650?”",
       [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": [4600, 4650, 4700], "marks": [4678]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4678}],
       (["Show 4,678 with place value counters.", "Ask: 46 hundreds or 47 hundreds? 78 is more than 50."], ["Draw a line from 4,600 to 4,700 with 4,650 in the middle.", "Mark 4,678: past the middle."], "“Past the middle, so we round up to 4,700.”")),
    _W("In this box we find three quarters of 20.", ["Share 20 into 4 equal parts: 5.", "Take 3 parts: 3 × 5.", "Write 15."],
       "One quarter of 20 is 5, so 3 quarters is 3 lots of 5.", "Frame: “One quarter is ___. Three quarters is ___.”", "Bar model of 20 in 4 parts.",
       "Writing 5 (only one quarter) or 60. Response: “How many quarters do we need?”",
       [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "fractionbar", "den": 4, "shaded": 3}],
       (["Take 20 counters.", "Share them into 4 equal groups: 5 each.", "Take 3 groups: 15."], ["Draw a bar of 20 in 4 equal parts.", "Shade 3 parts: 5 + 5 + 5."], "“Find one quarter first, then take 3.”")),
    _W("In this box we find a missing angle on a straight line.", ["A straight angle is 180°.", "180 − 110 = 70.", "Write 70°."],
       "The 2 angles fill the straight angle, so they add up to 180°.", "Frame: “110° and ___° make 180°.”", "A straight-angle card and an angle maker.",
       "Writing 250 (adding) or 20 (90 − 70). Response: “A straight angle is 180°. Take 110 away.”",
       [{"k": "angle", "deg": 180, "split": 110}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [110, "?"], "answer": 70, "unit": "°"}],
       (["Fold a paper strip flat: a straight angle.", "Draw a ray at 110° with a protractor.", "Measure the other part: 70°."], ["Part-whole bar: whole 180, parts 110 and ?.", "Count on from 110 to 180."], "“The 2 parts make the straight angle: 180°.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Expressions with letters (variables) are Grade 6 (6.EE.A.2); Grade 5 writes numerical expressions (5.OA.A.2)."
