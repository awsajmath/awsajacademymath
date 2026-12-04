"""G3 · Add up to two 4-digit numbers - no exchange.
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 2 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a Th | H | T | O chart with
both numbers as place value counters (one number per row), and the column method on squared paper with the
place headings, digits lined up by place value, write-in squares for the answer and for missing digits.
Helpers here (pvadd, colsum, jline) are also used by the batch's other G3 lessons."""
import svg
from svg import _svg
from lessons import BOX, SBOX, choices, _gd
from defs._g3_place_value import F, ORANGE, fmt, write, pv4, _counter, HEAD, NAMES
from defs._cc_b2 import finish

BLUE = "#9fc3e6"
PLACES = ("Th", "H", "T", "O")


def _digits(n):
    s = str(n)
    return [""] * (4 - len(s)) + list(s)


# ---------------------------------------------------------------- Th | H | T | O chart with 2 numbers
def pvadd(a, b, cw=118, r=15, total=False):
    """place value chart with number a (top row) and number b (bottom row, a + sign at the left) as counters.
    total=True adds a row of 4 write-in boxes under the chart (one digit per place)."""
    hh, rh = 34, 3 * (2 * r + 6) + 10
    x0 = 40
    b_ = ""
    for i, (k, name) in enumerate(NAMES):
        x = x0 + i * cw
        b_ += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{HEAD[k]}" stroke="#222" stroke-width="1.5"/>'
               f'<text x="{x+cw/2}" y="{2+hh/2+7}" {F} font-size="19" text-anchor="middle">{name}</text>')
        for j, num in enumerate((a, b)):
            y0 = 2 + hh + j * rh
            b_ += f'<rect x="{x}" y="{y0}" width="{cw}" height="{rh}" fill="white" stroke="#222" stroke-width="1.5"/>'
            d = _digits(num)[i]
            n = int(d) if d else 0
            dd = 2 * r + 6
            ncol = (n + 2) // 3
            cx0 = x + cw / 2 - (ncol - 1) * dd / 2
            for m in range(n):
                b_ += _counter(cx0 + (m // 3) * dd, y0 + 8 + r + (m % 3) * dd, r, k)
    y_plus = 2 + hh + rh + rh / 2
    b_ += f'<text x="18" y="{y_plus+14:.0f}" {F} font-size="44" font-weight="700" text-anchor="middle">+</text>'
    H = 4 + hh + 2 * rh
    if total:
        for i in range(4):
            x = x0 + i * cw
            b_ += f'<rect x="{x+cw/2-30}" y="{H+10}" width="60" height="46" rx="5" fill="none" stroke="#333" stroke-width="2.2"/>'
        H += 62
    s = _svg(x0 + 4 * cw + 4, H, b_)
    return write(s) if total else s


# ---------------------------------------------------------------- the column method on squared paper
def colsum(a, b, op="+", ans=None, hide=(), shift_b=0, sq=50, heads=True, fs=34, ans_col=None):
    """column method on squared paper: headings Th H T O, number a, then op and number b, a line, the answer row.
    ans: None = empty write-in squares (ans_col of them, default 4), a number = printed answer digits.
    hide: places blanked as write-in squares: ("a", i), ("b", i) or ("s", i), i = 0 (Th) .. 3 (O).
    shift_b: write b's digits from the LEFT (to show a mistake where the digits are not lined up).
    The write-in squares are outlines (fill none) on purpose: the sheet then sizes the picture by its cell, not as a
    number track (4 equal boxes would force a full-width row).
    Compact on purpose (sign column + 4 places, a short heading row) so it fits a half-width cell."""
    hh = sq * 0.62 if heads else 0
    x0 = round(sq * 0.62)         # a narrow column for the sign
    W, H = x0 + 4 * sq, hh + 3 * sq
    bd = ""
    for x in [0] + [x0 + i * sq for i in range(5)]:
        bd += f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{BLUE}" stroke-width="1.2"/>'
    for y in ([0] + [hh + j * sq for j in range(4)]):
        bd += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{BLUE}" stroke-width="1.2"/>'
    if heads:
        for i, p in enumerate(PLACES):
            bd += f'<text x="{x0+i*sq+sq/2}" y="{hh*0.78:.1f}" {F} font-size="{fs*0.6:.0f}" font-weight="700" fill="#335" text-anchor="middle">{p}</text>'

    def put(row, i, ch, blank=False):
        x, y = x0 + i * sq, hh + row * sq
        if blank:
            return f'<rect x="{x+4}" y="{y+4}" width="{sq-8}" height="{sq-8}" rx="4" fill="none" stroke="#333" stroke-width="2.2"/>'
        return f'<text x="{x+sq/2}" y="{y+sq*0.75:.1f}" {F} font-size="{fs}" text-anchor="middle">{ch}</text>'

    for i, d in enumerate(_digits(a)):
        if d: bd += put(0, i, d, ("a", i) in hide)
    db = _digits(b)
    if shift_b:
        s = str(b)
        db = list(s) + [""] * (4 - len(s))
    for i, d in enumerate(db):
        if d: bd += put(1, i, d, ("b", i) in hide)
    bd += f'<text x="{x0/2}" y="{hh+sq+sq*0.75:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{op}</text>'
    yl = hh + 2 * sq
    bd += f'<line x1="2" y1="{yl}" x2="{W-2}" y2="{yl}" stroke="#222" stroke-width="3"/>'
    if ans is None:
        n = ans_col or 4
        for i in range(4 - n, 4):
            bd += put(2, i, "", True)
    else:
        for i, d in enumerate(_digits(ans)):
            if d: bd += put(2, i, d, ("s", i) in hide)
    s = _svg(W, round(H), bd)
    return write(s) if (ans is None or hide) else s


# ---------------------------------------------------------------- jumps on an open number line
def jline(points, jumps, boxes=(), W=640, fs=22, below=None):
    """an open number line with points (values) and labeled jumps between them: jumps = ["+300", "+200"].
    boxes: indexes of points shown as write-in boxes. Points are spaced by their values."""
    L, R = 72, W - 72
    lo, hi = min(points), max(points)
    X = lambda v: L + (v - lo) / (hi - lo) * (R - L)
    y = 70
    b = f'<line x1="{L-24}" y1="{y}" x2="{R+24}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for k, v in enumerate(points):
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y-14}" x2="{x:.1f}" y2="{y+14}" stroke="#222" stroke-width="3"/>'
        if k in boxes:
            b += f'<rect x="{x-50:.1f}" y="{y+22}" width="100" height="40" rx="5" fill="white" stroke="#333" stroke-width="2.2"/>'
        else:
            b += f'<text x="{x:.1f}" y="{y+46}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{fmt(v)}</text>'
    for (p, q), t in zip(zip(points, points[1:]), jumps):
        x1, x2 = X(p), X(q)
        b += f'<path d="M{x1:.1f},{y-6} Q{(x1+x2)/2:.1f},{y-62} {x2:.1f},{y-6}" fill="none" stroke="#2e8b3a" stroke-width="3"/>'
        b += f'<text x="{(x1+x2)/2:.1f}" y="{y-40}" {F} font-size="{fs}" font-weight="700" fill="#2e8b3a" text-anchor="middle">{t}</text>'
    s = _svg(W, y + 70, b)
    return write(s) if boxes else s


# ---------------------------------------------------------------- a compact Th | H | T | O chart (fits half a row)
def pvc(th, h, t, o, cw=92, r=12, rows=4):
    """place value chart with labeled counters, compact enough to share a row with another problem
    (up to 9 counters a place, in columns of `rows`)."""
    hh = 30
    dd = 2 * r + 5
    bh = rows * dd + 10
    b_ = ""
    for i, ((k, name), n) in enumerate(zip(NAMES, (th, h, t, o))):
        x = 2 + i * cw
        b_ += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{HEAD[k]}" stroke="#222" stroke-width="1.5"/>'
               f'<text x="{x+cw/2}" y="{2+hh/2+6}" {F} font-size="16" text-anchor="middle">{name}</text>'
               f'<rect x="{x}" y="{2+hh}" width="{cw}" height="{bh}" fill="#fbfbfb" stroke="#222" stroke-width="1.5"/>')
        ncol = (n + rows - 1) // rows
        cx0 = x + cw / 2 - (ncol - 1) * dd / 2
        for m in range(n):
            b_ += _counter(cx0 + (m // rows) * dd, 2 + hh + 5 + r + (m % rows) * dd, r, k)
    return _svg(4 + 4 * cw, 4 + hh + bh, b_)


def side(*s, gap=36):
    return svg.side_by_side(*s, gap=gap)


big = lambda t: f'<p class="big">{t}</p>'
fr = lambda t: f'<p class="frame">{t}</p>'
COL = lambda a, b: {"k": "column", "op": "+", "a": fmt(a), "b": fmt(b), "mode": "steps"}
PV = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": fmt(n)}

L = dict(
    id="G3_Add_up_to_two_4_digit_numbers_no_exchange", warm_h=30, check_h=48,
    tools=["pvchart", "column", "pv1", "pv10", "pv100"],
    grade="Grade 3",
    title="Add up to two 4-digit numbers - no exchange",
    ican="I can add two 4-digit numbers with the column method.",
    ccss="3.NBT.A.2, 4.NBT.B.4",
    wrm="WRM Year 4 · Autumn Block 2 · Step 2",
    student_intro="In this lesson we will add two 4-digit numbers. We line up the digits and start with the ones.",
    warm4=[
        dict(q=big("6 × 4 ="), a="24", slide="6 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the number.{big("XIV")}{fr(f"XIV = {BOX}")}', a="14", slide="Write XIV as a number.", strand="Roman numerals", when="last week"),
        dict(q=big("85 − 42 ="), a="43", slide="85 − 42 = ___", strand="Subtract", when="last month", calc=True),
        dict(q=f'Write the time 30 minutes after 4:15.{fr(f"{BOX}")}', a="4:45",
             slide="What time is 30 minutes after 4:15?", strand="Time", when="last term"),
    ],
    prereq=[
        dict(q=f'Add.<div class="vis">{colsum(327, 251, heads=False, ans_col=3, sq=44)}</div>', a="578",
             slide="327 + 251 = ___ (column method)"),
        dict(q=f'What is the place of the 5 in 2,532?{choices(["thousands", "hundreds", "tens", "ones"])}', a="hundreds",
             slide="2,532: the 5 is in which place?"),
        dict(q=big(f"6 + 3 = {BOX}"), a="9", slide="6 + 3 = ___"),
    ],
    intro=dict(
        vocab=[("column method", "line up ones under ones; start with the ones"),
               ("exchange", "swap 10 ones for 1 ten (not today)"),
               ("placeholder", "a 0 that holds an empty place")],
        svg=side(pvadd(2151, 4312, cw=96, r=13), colsum(2151, 4312, ans=6463, sq=46)),
        rule="Line up the digits by place value. Start with the ones. Add each place.",
        stem="___ ones add ___ ones is equal to ___ ones.",
    ),
    ido=[
        dict(wide=True, prompt="Add 2,151 + 4,312. Use the place value chart.", svg=side(pvadd(2151, 4312), colsum(2151, 4312)),
             a="6,463"),
        dict(prompt="Add 5,231 + 358. Line up the digits.", svg=colsum(5231, 358), a="5,589"),
        dict(prompt="Omar runs 3,123 m on Monday. He runs 3,075 m on Tuesday. How far does he run in total?",
             svg=colsum(3123, 3075), work=fr(f"He runs {BOX} m."), a="6,198 m"),
    ],
    wedo=[
        dict(wide=True, prompt="Add 3,214 + 5,122. Use the place value chart.", svg=side(pvadd(3214, 5122), colsum(3214, 5122)), a="8,336"),
        dict(prompt="Add 4,122 + 2,605.", svg=colsum(4122, 2605), a="6,727"),
        dict(prompt="Tiny adds 5,702 + 125. Tiny gets 6,952. Is Tiny correct?", svg=colsum(5702, 125, ans=6952, shift_b=1),
             work=choices(["Yes", "No"]) + fr(f"5,702 + 125 = {BOX}"), a="No. The digits are not lined up. 5,702 + 125 = 5,827."),
        dict(prompt="Find the missing digits.", svg=colsum(2431, 4526, ans=6957, hide={("a", 1), ("b", 2)}),
             a="2,431 + 4,526 = 6,957: the missing digits are 4 (hundreds) and 2 (tens)."),
    ],
    youdo=[
        dict(stars=1, prompt="Add 1,423 + 2,354.", svg=colsum(1423, 2354), a="3,777"),
        dict(stars=1, prompt="Add 6,105 + 3,452.", svg=colsum(6105, 3452), a="9,557"),
        dict(stars=1, prompt="Add 2,312 + 1,431. Use the place value chart.", svg=pvadd(2312, 1431, total=True), a="3,743"),
        dict(stars=2, prompt=f"247 + 1,032 = {BOX}", work="", calc=True, a="1,279"),
        dict(stars=2, prompt=f"3,007 + 560 = {BOX}", work="", calc=True, a="3,567"),
        dict(stars=2, prompt="A school has 1,550 books. It gets 1,302 more books. How many books does it have now?",
             svg=colsum(1550, 1302), work=fr(f"{BOX} books"), a="2,852 books"),
        dict(stars=3, prompt="Mariam scores 1,323 points. Yusuf scores 230 more points than Mariam. How many points do they score altogether?",
             work=fr(f"Yusuf: {BOX} points") + fr(f"Altogether: {BOX} points"), a="Yusuf 1,553 points. Altogether 2,876 points."),
        dict(stars=3, prompt="Find the missing digits.", svg=colsum(5107, 3801, ans=8908, hide={("a", 1), ("b", 3)}),
             a="5,107 + 3,801 = 8,908: the missing digits are 1 (hundreds) and 1 (ones)."),
    ],
    exit=[
        dict(wide=True, prompt="Add 4,135 + 2,614.", svg=colsum(4135, 2614), a="6,749"),
        dict(wide=True, prompt="Add 6,214 + 573. Line up the digits.", svg=colsum(6214, 573), a="6,787"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 2 · Add up to two 4-digit numbers - no exchange"
L["guide_url"] = "https://drive.google.com/file/d/1PdTGFOH1HlIppjttFyxbEvEo1cnVjfA7/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add two numbers, add each place on its own, starting with the ones; no place makes 10 or more today, so each total is one digit: “___ ones add ___ ones is equal to ___ ones.”</p>
<div class="dnm"><b>Do not miss:</b> line up the digits by place value (ones under ones), most of all when one number has 3 digits. Always start with the ones, even with no exchange. Write 0 when a place is empty.</div>
<h4>Key model</h4><p>A Th | H | T | O chart with both numbers as counters, one number in each row, next to the column method on squared paper.</p>
<h4>Avoid</h4><p>Any exchange (next lesson). Adding from the left as “the method”: it breaks once a place makes 10.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: multiply, Roman numerals, subtract, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Column method with two 3-digit numbers: 327 + 251.</li><li>Name the place of a digit: the 5 in 2,532.</li><li>Facts within 10: 6 + 3.</li></ul>
<div class="dnm"><b>Gate:</b> if 3-digit column addition is not secure, run the instructional assistant pre-teach first: 327 + 251 with counters, then the column method.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column method</b> = line up ones under ones; start with the ones</li><li><b>exchange</b> = swap 10 ones for 1 ten (not needed today)</li><li><b>placeholder</b> = a 0 that holds an empty place</li></ul>
<h4>Teacher words</h4><ul><li>“Which place do we start with?” (The ones.)</li><li>“7 ones add 1 one is equal to 8 ones. Where do we write it?”</li><li>“Do we have enough ones to make an exchange?” (No.)</li><li>“The numbers are different lengths. How do we line them up?”</li></ul>
<h4>Routine</h4><p>Line it up, add the ones, say the stem, write the digit, move one place left.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>2,151 + 4,312: counters in the chart, then the column method beside it.</li><li>5,231 + 358: different lengths; the 8 goes under the ones.</li><li>3,123 + 3,075: a word problem; the 0 holds the hundreds.</li></ol>
<h4>Watch for</h4><ul><li><b>Digits not lined up:</b> “Put each digit in its place. Where does the 8 in 358 go?”</li><li><b>Starting at the left:</b> “Always begin with the ones.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a place; partner B says the stem “___ tens add ___ tens is equal to ___ tens”. Swap each place.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Tiny:</b> “Is the 5 in 125 under the ones?”</li><li><b>Missing digits:</b> “What do you add to 3 to make 5?”</li></ul>
<h4>If stuck</h4><p>Use two 3-digit numbers first, then return to 4 digits.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value counters and squared paper on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: line up the digits and add each place from the ones. Leave the two-step problem and the missing digits until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4,135 + 2,614 = 6,749. Shows: column addition, no exchange.</li><li>6,214 + 573 = 6,787. Shows: lines up a 3-digit number under a 4-digit number.</li></ul>
<h4>Show call</h4><p>Tiny: 1,234 + 345 = 4,684. “What mistake did Tiny make?” (The digits are not lined up: 1,579.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ ones add ___ ones is equal to ___ ones.” “There are no tens, so I write 0.”</p><h4>Support</h4><p>Place value counters (1, 10, 100, 1,000), a Th | H | T | O chart and squared paper.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: multiply, Roman numerals, subtract, time.",
    ell="Point to the key word in each box: “subtract”, “minutes after”.",
    tier2="Read the boxes aloud. Have a multiplication chart and a clock ready.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this lesson we will add two 4-digit numbers. We line up the digits and start with the ones.",
    point="Each place is added on its own because ones only join ones, tens only join tens. Today no place makes 10, so each total is one digit.",
    ell="Pre-teach column method, exchange, placeholder. Say the value: “7 ones add 1 one”, not “7 add 1”.",
    student="“___ ones add ___ ones is equal to ___ ones.” Choral, partner, alone.",
    tier2="Concrete first: make both numbers with counters on the chart, push each place together, then write the digit.",
    watch="Students who add from the left. Response: “Start with the ones. That habit helps when we exchange.”")

_NOTES = {
    "prereq": [
        dict(intro="In this problem we add two 3-digit numbers.", point="Add each place from the ones: 578.",
             steps=["Ones: 7 + 1 = 8.", "Tens: 2 + 5 = 7.", "Hundreds: 3 + 2 = 5."],
             ell="Frame: “___ ones add ___ ones is equal to ___ ones.”", tier2="Make 327 and 251 with counters first.",
             watch="Starting with the hundreds. Response: “Which place do we start with?”", tools=[COL(327, 251)],
             stuck="Gate: run the instructional assistant pre-teach with counters before 4-digit numbers."),
        dict(intro="In this problem we find the place of the 5.", point="2,532: 2 thousands, 5 hundreds, 3 tens, 2 ones.",
             steps=["Say the places from the right: ones, tens, hundreds, thousands.", "The 5 is third from the right.", "Circle hundreds."],
             ell="Point and name: “ones, tens, hundreds, thousands.”", tier2="Write 2,532 in a place value chart.",
             watch="Circling thousands. Response: “Count the places from the ones.”", tools=[PV(2532)]),
        dict(intro="In this problem we add 6 and 3.", point="Facts within 10 are what each place needs today.",
             steps=["Start at 6.", "Count on 3: 7, 8, 9."],
             ell="Frame: “6 add 3 is equal to 9.”", tier2="Count on with fingers.",
             watch="Saying 8 (counting the 6). Response: “Start at 6. Count on 3 more.”",
             tools=[{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 9, "+3"]]}]),
    ],
    "ido": [
        dict(intro="In this problem we add 2,151 + 4,312 with counters, then the column method.",
             point="Counters in each place join together; the written digit is the count in that place.",
             steps=["Make both numbers with counters, one row each.", "Ones: 1 + 2 = 3 ones.", "Tens: 5 + 1 = 6 tens.", "Hundreds: 1 + 3 = 4. Thousands: 2 + 4 = 6.", "Read 6,463."],
             say="“3 ones. Do we have enough ones to make an exchange? No.”", student="“1 one add 2 ones is equal to 3 ones.”",
             ell="Point to each place heading as you say it.", tier2="Students move the counters of row 2 up into row 1, place by place.",
             watch="Writing the digits in the wrong order. Response: “The ones total goes under the ones.”", tools=[PV(2151), COL(2151, 4312)]),
        dict(intro="In this problem we add 5,231 + 358. The numbers are different lengths.",
             point="358 has no thousands, so its 8 goes under the ones: line up from the right.",
             steps=["Write 358 with the 8 under the 1 (ones).", "Ones: 1 + 8 = 9.", "Tens: 3 + 5 = 8.", "Hundreds: 2 + 3 = 5.", "Thousands: 5 + nothing = 5."],
             say="“Where does the 8 go? Under the ones.”", student="“358 has no thousands.”",
             ell="Frame: “The ___ goes under the ___.”", tier2="Forced choice: “Does the 8 go under the ones or the tens?”",
             watch="Lining up 358 on the left (3 under the thousands). Response: “Start from the ones. Line up the right side.”", tools=[COL(5231, 358)]),
        dict(intro="In this problem we find how far Omar runs in total.",
             point="In total means add. 3,075 has 0 hundreds: the 0 holds the place.",
             steps=["Write 3,123 + 3,075 in columns.", "Ones: 3 + 5 = 8. Tens: 2 + 7 = 9.", "Hundreds: 1 + 0 = 1. Thousands: 3 + 3 = 6.", "6,198 m."],
             say="“0 hundreds add 1 hundred is equal to 1 hundred.”", student="“He runs 6,198 m.”",
             ell="Pre-teach “in total” (add) and “m” (meters).", tier2="Draw a bar: Monday and Tuesday side by side.",
             watch="Leaving out the 0 so the digits slide. Response: “No hundreds? The 0 holds the place.”", tools=[COL(3123, 3075)]),
    ],
    "wedo": [
        dict(intro="In this problem we add 3,214 + 5,122 with counters.", point="Counters and digits match in every place.",
             steps=["Ones: 4 + 2 = 6.", "Tens: 1 + 2 = 3.", "Hundreds: 2 + 1 = 3.", "Thousands: 3 + 5 = 8.", "Write 8,336."],
             ell="Partners: A points to a place, B says the stem.", tier2="Real counters on a printed chart.",
             watch="Counting the 1,000 counters as 1s. Response: “What does this counter say? It is worth 1,000.”", tools=[PV(3214), COL(3214, 5122)]),
        dict(intro="In this problem we add 4,122 + 2,605.", point="2,605 has 0 tens: 2 tens add 0 tens is 2 tens.",
             steps=["Ones: 2 + 5 = 7.", "Tens: 2 + 0 = 2.", "Hundreds: 1 + 6 = 7.", "Thousands: 4 + 2 = 6."],
             ell="Frame: “___ tens add 0 tens is equal to ___ tens.”", tier2="Cover all places but one with a card.",
             watch="Writing 0 for the tens (0 makes 0). Response: “2 tens add no tens. How many tens?”", tools=[COL(4122, 2605)]),
        dict(intro="In this problem we check Tiny's working.", point="Tiny lined up 125 on the left, so the digits are in the wrong places.",
             steps=["Look at the 5 in 125. Is it under the ones? No.", "Write 125 again: 5 under the ones.", "Add: 5,827.", "Circle No."],
             say="“Where should the 5 go?”", student="“Tiny is not correct. The digits are not lined up.”",
             ell="Frame: “Tiny is not correct because ___.”", tier2="Make 125 with counters: 1 hundred, 2 tens, 5 ones. Where do they go?",
             watch="Agreeing because each column adds correctly. Response: “Is 125 worth 1 thousand? No, 1 hundred.”", tools=[COL(5702, 125)],
             reveals="Whether the student lines up by place value."),
        dict(intro="In this problem we find the missing digits.", point="Use the total: what adds to the top digit to make the answer digit?",
             steps=["Hundreds: ? + 5 = 9, so 4.", "Tens: 3 + ? = 5, so 2.", "Check: 2,431 + 4,526 = 6,957."],
             say="“3 tens add how many tens make 5 tens?”", student="“3 add 2 is 5, so the missing digit is 2.”",
             ell="Frame: “___ add ___ is equal to ___.”", tier2="Use counters: 3 tens, add tens until there are 5.",
             watch="Writing 8 (adding 3 + 5). Response: “The answer is 5. What do we add to 3 to make 5?”", tools=[COL(2431, 4526)]),
    ],
    "youdo": [
        dict(intro="In this problem we add 1,423 + 2,354.", point="Add each place from the ones: 3,777.",
             steps=["1. Ones: 3 + 4.", "2. Tens: 2 + 5.", "3. Hundreds: 4 + 3.", "4. Thousands: 1 + 2."],
             tell="“Start with the ones. Write each total under its place.”", ell="Frame: “___ ones add ___ ones is equal to ___ ones.”",
             tier2="Cover the places you have not done yet.", watch="Starting at the thousands. Response: “Which place first?”", tools=[COL(1423, 2354)]),
        dict(intro="In this problem we add 6,105 + 3,452.", point="0 tens add 5 tens is 5 tens: 9,557.",
             steps=["1. Ones: 5 + 2 = 7.", "2. Tens: 0 + 5 = 5.", "3. Hundreds: 1 + 4 = 5.", "4. Thousands: 6 + 3 = 9."],
             tell="“A 0 still counts. 0 tens add 5 tens.”", ell="Frame: “0 tens add ___ tens is ___ tens.”",
             tier2="Counters on the chart for the tens.", watch="Writing 0 for the tens. Response: “No tens add 5 tens. How many?”", tools=[COL(6105, 3452)]),
        dict(intro="In this problem we add 2,312 + 1,431 with counters.", point="Count the counters in each place: 3,743.",
             steps=["1. Count the ones in both rows: 3.", "2. Count the tens: 4.", "3. Count the hundreds: 7.", "4. Count the thousands: 3.", "5. Write one digit in each box."],
             tell="“Count both rows in one place before you write.”", ell="Frame: “There are ___ tens.”",
             tier2="Point and count each counter.", watch="Counting only the top row. Response: “Count both rows.”", tools=[PV(2312), COL(2312, 1431)]),
        dict(intro="In this problem we add 247 + 1,032. We line up the digits ourselves.", point="247 has no thousands: write the 7 under the 2 ones of 1,032.",
             steps=["1. Write 1,032 on the grid.", "2. Write 247 under it, ones under ones.", "3. Add from the ones: 1,279."],
             tell="“Line up the right side. Ones under ones.”", ell="Frame: “The 7 goes under the ___.”",
             tier2="Label the grid Th H T O first.", watch="Writing 2 under the 1 thousand. Response: “Is 247 more than 1,000? So it has no thousands.”", tools=[COL(1032, 247)]),
        dict(intro="In this problem we add 3,007 + 560.", point="3,007 has 0 hundreds and 0 tens: they hold the places. Answer 3,567.",
             steps=["1. Write 3,007.", "2. Write 560 under it, the 0 under the 7.", "3. Add from the ones: 3,567."],
             tell="“Line up the ones first. The zeros hold places.”", ell="Frame: “There are no ___, so I write 0.”",
             tier2="Make 3,007 with counters: 3 thousands, 7 ones.", watch="Getting 8,607 (560 under the left). Response: “Where are the ones of 560?”", tools=[COL(3007, 560)]),
        dict(intro="In this problem we find how many books the school has now.", point="More books: add 1,550 + 1,302 = 2,852.",
             steps=["1. Add: 1,550 + 1,302.", "2. Start with the ones.", "3. Write 2,852 books."],
             tell="“Gets more books: the number goes up. Add.”", ell="Pre-teach “more” and “now”. Frame: “It has ___ books.”",
             tier2="Draw a bar: 1,550 and 1,302.", watch="Subtracting. Response: “Gets more: does the number go up or down?”", tools=[COL(1550, 1302)]),
        dict(intro="In this problem we find Yusuf's points, then the points altogether.", point="Two steps: 1,323 + 230 = 1,553, then 1,323 + 1,553 = 2,876.",
             steps=["1. Yusuf: 1,323 + 230 = 1,553.", "2. Altogether: 1,323 + 1,553.", "3. Add from the ones: 2,876."],
             tell="“First find Yusuf's points. Then add both.”", ell="Pre-teach “more than” and “altogether”. Frame: “Yusuf scores ___ points.”",
             tier2="Draw two bars: Mariam, and Yusuf longer by 230.", watch="Stopping at 1,553. Response: “That is Yusuf. Now how many altogether?”",
             tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Mariam", "value": 1323}, {"label": "Yusuf", "value": 1553}], "diff": 230}, COL(1323, 1553)],
             reveals="Uses the column method in a two-step problem."),
        dict(intro="In this problem we find the missing digits.", point="Ones: 7 + ? = 8, so 1. Hundreds: ? + 8 = 9, so 1.",
             steps=["1. Ones: 7 add what is 8?", "2. Hundreds: what add 8 is 9?", "3. Check: 5,107 + 3,801 = 8,908."],
             tell="“Look at the answer digit. Count on to it.”", ell="Frame: “___ add ___ is equal to ___.”",
             tier2="Use counters to count on.", watch="Writing 15 or 17 (adding the two digits you see). Response: “The answer is 8. What do we add to 7?”",
             tools=[COL(5107, 3801)], reveals="Understands each place as its own addition."),
    ],
    "exit": [
        dict(intro="In this problem we add 4,135 + 2,614.", point="Column addition, no exchange: 6,749.",
             ell="Read the problem aloud once.", tier2="Allow counters; no adult prompting.",
             watch="Starting at the thousands. Note who does it.", reveals="Column addition with no exchange.", tools=[COL(4135, 2614)]),
        dict(intro="In this problem we add 6,214 + 573.", point="Line up 573 under the ones: 6,787.",
             ell="Point to “line up”.", tier2="Allow a Th H T O label.",
             watch="573 lined up on the left. Note it.", reveals="Lines up different-length numbers.", tools=[COL(6214, 573)]),
    ],
}

# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


def SA(a, b):
    """support card for a column addition a + b with no exchange, with this problem's numbers."""
    return S([f"Make {fmt(a)} with place value counters on a Th H T O chart.", f"Make {fmt(b)} in the row under it.",
              "Push the ones together and count. Then the tens, hundreds, thousands.", f"Read the total: {fmt(a + b)}."],
             [f"Write {fmt(a)} and {fmt(b)} on squared paper, ones under ones.", "Label the columns Th H T O.",
              "Add each column from the ones. Write 1 digit under each column."],
             "“Ones join ones, tens join tens. No place makes 10, so each total is 1 digit.”",
             "Cover every column but the ones with a card. Slide the card left after each place.", [PV(a), COL(a, b)])


_SUP = {
    "prereq": [
        S(["Make 327 and 251 with base 10 blocks.", "Join the ones: 8. Join the tens: 7. Join the hundreds: 5."],
          ["Draw 327 and 251 as hundreds, tens and ones.", "Ring each place and count."],
          "“Start with the ones. Each place is added on its own.”", "Do 27 + 51 first, then add the hundreds.",
          [{"k": "pvchart", "digits": 327}, COL(327, 251)]),
        S(["Make 2,532 with place value counters: 2 thousands, 5 hundreds, 3 tens, 2 ones.", "Point to the 5 counters: they are hundreds."],
          ["Write 2,532 in a Th H T O chart.", "Ring the 5. Read the heading over it."],
          "“The place tells the value. The 5 is under H, so it is 5 hundreds.”", "Say the places from the ones: ones, tens, hundreds.", [PV(2532)]),
        S(["Take 6 counters. Add 3 more.", "Count on from 6: 7, 8, 9."], ["Draw a ten frame with 6 dots.", "Draw 3 more dots. Count: 9."],
          "“Start at 6 and count on 3.”", "Use fingers: hold up 3 and count on from 6.",
          [{"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 9, "+3"]]}]),
    ],
    "ido": [
        SA(2151, 4312), SA(5231, 358),
        S(["Make 3,123 m and 3,075 m with place value counters, one row each.", "Join each place from the ones: 6,198."],
          ["Draw a bar: Monday 3,123 and Tuesday 3,075 side by side.", "The whole bar is “in total”. Add in columns."],
          "“In total means add the 2 parts. 3,075 has 0 hundreds: the 0 holds the place.”", "Act it out: walk 2 parts of a line, then say the total.",
          [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3123, 3075], "answer": 6198, "unit": "m"}, COL(3123, 3075)]),
    ],
    "wedo": [
        SA(3214, 5122), SA(4122, 2605),
        S(["Make 125 with counters: 1 hundred, 2 tens, 5 ones.", "Put each counter under its own heading on the chart.", "Add to 5,702: 5,827."],
          ["Write 125 under 5,702 two ways: lined up on the left, then on the right.", "Which way puts the 5 under the ones?"],
          "“Line up the right side. The ones go under the ones, so 125 has no thousands.”", "Use a smaller one first: 52 + 7 lined up wrong and right.",
          [PV(125), COL(5702, 125)]),
        S(["Make 2,431 with counters but hide the hundreds.", "Add hundreds to 5 hundreds until you have 9: 4.", "Tens: 3 tens and how many more make 5? 2."],
          ["Draw a part-whole model for the hundreds: whole 9, parts ? and 5.", "Draw one for the tens: whole 5, parts 3 and ?."],
          "“The answer digit is the whole. The digit we know is one part. Find the other part.”", "Count on with fingers from the known digit to the answer digit.",
          [{"k": "partwhole", "whole": 9, "parts": ["?", 5]}, COL(2431, 4526)]),
    ],
    "youdo": [
        SA(1423, 2354), SA(6105, 3452), SA(2312, 1431), SA(1032, 247), SA(3007, 560),
        S(["Make 1,550 books with place value counters.", "Add 1,302 more under it.", "Join each place from the ones: 2,852."],
          ["Draw a bar: 1,550 and 1,302 as 2 parts.", "The whole is the books now."],
          "“Gets more books: the number goes up. Add the 2 parts.”", "Use 150 + 102 first, then the 4-digit numbers.",
          [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1550, 1302], "answer": 2852, "unit": "books"}, COL(1550, 1302)]),
        S(["Make Mariam's 1,323 with counters.", "Make Yusuf: 1,323 and 2 more hundreds and 3 more tens: 1,553.", "Put both together: 2,876."],
          ["Draw 2 bars: Mariam 1,323, Yusuf the same and 230 more.", "Find Yusuf's bar, then add both bars."],
          "“First find Yusuf's points. Then altogether means add both.”", "Do step 1 only, check, then step 2.",
          [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Mariam", "value": 1323}, {"label": "Yusuf", "value": 1553}], "diff": 230}, COL(1323, 230), COL(1323, 1553)]),
        S(["Ones: 7 counters. Add counters until there are 8: 1.", "Hundreds: what joins 8 hundreds to make 9? 1."],
          ["Draw a part-whole model for the ones: whole 8, parts 7 and ?.", "Draw one for the hundreds: whole 9, parts ? and 8."],
          "“Each place is its own addition. The answer digit is the whole.”", "Check by adding the full numbers: 5,107 + 3,801.",
          [{"k": "partwhole", "whole": 8, "parts": [7, "?"]}, COL(5107, 3801)]),
    ],
    "exit": [SA(4135, 2614), SA(6214, 573)],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _s.setdefault("ideas", "")
        _n["support"] = _s
_SUP["exit"][0]["ideas"] = _SUP["exit"][1]["ideas"] = "Exit ticket: support only after the student tries alone."
finish(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 by 4.", steps=["Read 6 × 4.", "6 groups of 4: count in 4s 6 times.", "Write 24."],
        point="6 × 4 is 6 equal groups of 4.", ell="Frame: “6 × 4 = ___.”", tier2="Give a multiplication chart, 4s column.",
        watch="Writing 10 (6 + 4). Response: “6 groups of 4, not 6 add 4.”",
        tools=[{"k": "multchart", "col": 4, "hit": [6, 4]}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}],
        support=S(["Make 6 groups of 4 counters.", "Count in 4s: 4, 8, 12, 16, 20, 24."], ["Draw 6 rows of 4 dots.", "Count each row in 4s."],
                  "“× means groups of. 6 groups of 4 is 24.”", "Double 3 × 4 = 12: 24.", [{"k": "equalgroups", "groups": 6, "each": 4, "total": "?", "answer": 24}])),
    _gd(intro="In this box we read a Roman numeral.", steps=["X is 10.", "IV is 4 (1 before 5).", "10 + 4 = 14."],
        point="Roman numerals add their parts; I before V means 1 less than 5.", ell="Frame: “XIV is ___.”", tier2="Give a card: I = 1, V = 5, X = 10.",
        watch="Writing 16 (10 + 1 + 5). Response: “I before V takes 1 away: IV is 4.”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 5, 10, 14, 15, 20], "jumps": [[0, 10, "X"], [10, 14, "IV"]]}],
        support=S(["Use cards: X = 10, I = 1, V = 5.", "Put X and IV in 2 groups: 10 and 4.", "Add: 14."], ["Write X | IV.", "Write 10 under X and 4 under IV.", "Add."],
                  "“X is 10. IV is 1 less than 5, so 4.”", "Read XV (15) first, then XIV.", [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 5, 10, 14, 15, 20], "jumps": [[0, 10, "X"], [10, 14, "IV"]]}])),
    _gd(intro="In this box we subtract 42 from 85.", steps=["Write 85 − 42 in columns.", "Ones: 5 − 2 = 3.", "Tens: 8 − 4 = 4.", "Write 43."],
        point="Subtract each place from the ones; no exchange is needed here.", ell="Frame: “85 − 42 = ___.”", tier2="Give base 10 blocks to make 85.",
        watch="Writing 127 (adding). Response: “The sign is minus: take away.”", tools=[{"k": "column", "op": "-", "a": 85, "b": 42}, {"k": "numberline", "from": 40, "to": 90, "step": 5, "marks": [85], "jumps": [[85, 45, "−40"], [45, 43, "−2"]]}],
        support=S(["Make 85 with 8 tens and 5 ones.", "Take away 4 tens and 2 ones.", "Count what is left: 43."], ["Draw a number line.", "Jump back 40 from 85 to 45.", "Jump back 2 to 43."],
                  "“Take away the tens, then the ones.”", "Do 85 − 40 first, then take 2 more.", [{"k": "bundles", "tens": 8, "ones": 5}])),
    _gd(intro="In this box we find a time 30 minutes later.", steps=["Show 4:15 on the clock.", "Move the minute hand on 30 minutes.", "Read 4:45."],
        point="30 minutes is half an hour: the minute hand moves half way round.", ell="Frame: “30 minutes after 4:15 is ___.”", tier2="Give a clock to move the hands.",
        watch="Writing 4:30 (adding 15). Response: “Start at 4:15 and count on 30 minutes.”", tools=[{"k": "clock", "time": "4:15", "to": "4:45"}],
        support=S(["Set a clock to 4:15.", "Count on in 5s round the clock: 6 jumps of 5 minutes.", "Read 4:45."], ["Draw a time line from 4:15.", "Jump + 30 minutes to 4:45."],
                  "“15 minutes and 30 minutes make 45 minutes.”", "Count on in 10s: 4:25, 4:35, 4:45.", [{"k": "clock", "time": "4:15", "to": "4:45"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Adding 4-digit numbers is Grade 4 (4.NBT.B.4); Grade 3 adds within 1,000 (3.NBT.A.2)."
