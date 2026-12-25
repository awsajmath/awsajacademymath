"""G3 · Tenths on a place value chart. Support block lesson (G3 W10).
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 3 teaching slides, worksheet, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a Tens | Ones chart and an Ones | Tenths chart with the
decimal point on the line between ones and tenths (1 counters red, 0.1 counters blue), a number track counting in
tenths, and stacked fractions (never a slash). Built by year batch yb30 in the new design."""
import svg
from lessons import BOX, choices, yes_no, lines, _gd
from defs._yb08 import T, _ctr, WR, DEC_COL, DEC_HEAD, PV_COL, PV_HEAD, INK, row
from defs._yb30 import add_intros, add_tools, tf_rows, mc, calc, PV, all_of, big_boxes, warm_text, warm_guide, fr, FBOX
from defs.g4_recognise_equivalent_fractions import _frac


def sf(n, d):
    """a stacked fraction in text (numerator over a bar over denominator)."""
    return f'<span class="sfrac"><span class="fn">{n}</span><span class="fd">{d}</span></span>'


TEN_ONE = [("Tens", PV_HEAD["t"], PV_COL["t"], "10"), ("Ones", PV_HEAD["o"], PV_COL["o"], "1")]
ONE_TENTH = [("Ones", DEC_HEAD["o"], DEC_COL["o"], "1"), ("Tenths", DEC_HEAD["d"], DEC_COL["d"], "0.1")]


def chart(a, b, kind="ot", mode="counters", cw=170, r=18, per=5, point=None):
    """A 2-column place value chart. kind "ot" = Ones | Tenths (decimal point on the line), "to" = Tens | Ones.
    mode: counters | digits | blank (empty, students draw counters)."""
    cols = ONE_TENTH if kind == "ot" else TEN_ONE
    point = (kind == "ot") if point is None else point
    hh = 46
    per = max(1, min(per, int((cw - 12) // (2 * r + 7))))
    big = max(a, b) if mode == "counters" else 0
    nr = max(1, (big + per - 1) // per)
    rh = max(96, nr * (2 * r + 7) + 22) if mode == "counters" else (100 if mode == "digits" else 120)
    out = ""
    for j, ((name, head, fill, lab), n) in enumerate(zip(cols, (a, b))):
        x = 4 + j * cw
        out += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{head}" stroke="{INK}" stroke-width="2"/>'
                + T(x + cw / 2, 2 + hh / 2 + 9, name, 26)
                + f'<rect x="{x}" y="{2 + hh}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>')
        if mode == "counters":
            off = (rh - (nr * (2 * r + 7) - 7)) / 2
            for i in range(n):
                rr, cc = divmod(i, per)
                nn = min(per, n - rr * per)
                cx = x + cw / 2 + (cc - (nn - 1) / 2) * (2 * r + 7)
                cy = 2 + hh + off + r + rr * (2 * r + 7)
                out += _ctr(cx, cy, r, lab, fill)
        elif mode == "digits":
            out += T(x + cw / 2, 2 + hh + rh / 2 + 20, str(n), 58)
    if point:
        out += f'<circle cx="{4 + cw}" cy="{2 + hh + rh - 14}" r="8" fill="{INK}"/>'
    return WR(svg._svg(8 + 2 * cw, 4 + hh + rh, out))   # data-write: the sheet gives the chart a bigger box


def track(cells, w=100, h=72, fs=34):
    """a number track; None = an empty cell to write in."""
    out = ""
    for i, c in enumerate(cells):
        x = 2 + i * w
        out += f'<rect x="{x}" y="2" width="{w}" height="{h}" fill="{"white" if c is None else "#f1f4f7"}" stroke="{INK}" stroke-width="2.4"/>'
        if c is not None: out += T(x + w / 2, 2 + h / 2 + fs * 0.36, c, fs, w="400")
    return WR(svg._svg(4 + len(cells) * w, h + 4, out), None in cells)


def rect_pic(w_cm, h_cm, sc=34):
    """a rectangle with its side lengths (perimeter warm-up)."""
    W, H = w_cm * sc, h_cm * sc
    out = (f'<rect x="60" y="14" width="{W}" height="{H}" fill="#e8f1fb" stroke="{INK}" stroke-width="3"/>'
           + T(60 + W / 2, 14 + H + 34, f"{w_cm} cm", 26) + T(30, 14 + H / 2 + 9, f"{h_cm} cm", 26))
    return svg._svg(80 + W, 60 + H, out)


def fracs_add(a, b, d, fs=40):
    """a + b = [stacked box]: two stacked fractions (same denominator) and a write-in stacked answer."""
    out = _frac(40, 62, a, d, fs) + T(95, 74, "+", fs) + _frac(150, 62, b, d, fs) + T(205, 74, "=", fs) + _frac(265, 62, None, None, fs)
    return WR(svg._svg(310, 124, out))


def says(name, text, w=420):
    return svg.speech(name, text, w)


SENT = fr(f"There are {BOX} ones and {BOX} tenths.") + fr(f"The number is {BOX}.")
SUM = fr(f"{BOX} ones and {BOX} tenths") + fr(f"The number is {BOX}.")
OT = lambda d: PV(d, ["O", "t"])
TO = lambda d: PV(d, ["T", "O"])
DG = lambda n: {"k": "decimalgrid", "grid": 10, "shaded": n}
NL = lambda a=0, b=2, marks=None: dict({"k": "numberline", "from": a, "to": b, "step": 0.1, "decimals": 1,
                                       "labels": [0, 0.5, 1, 1.5, 2]}, **({"marks": marks} if marks else {}))
CTR = lambda n: {"k": "counters", "n": n}

L = dict(
    id="G3_Tenths_on_a_place_value_chart", warm_h=30, check_h=48,
    tools=["pvchart", "counters", "decimalgrid", "numberline"],
    grade="Grade 3",
    title="Tenths on a place value chart",
    ican="I can show and read numbers with ones and tenths on a place value chart.",
    ccss="4.NF.C.6, 4.NBT.A.1",
    wrm="WRM Year 4 · Spring Block 4 · Step 3",
    student_intro="In this lesson we will show ones and tenths on a place value chart and write the number.",
    warm4=[
        dict(q=calc("7 × 6 ="), a="42", slide="7 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find the sum.<div class="vis">{fracs_add(2, 3, 7)}</div>', a="5 sevenths", calc=False,
             slide="Find the sum.", strand="Fractions", when="last week"),
        dict(q=calc("462 + 375 ="), a="837", slide="462 + 375 = ___", strand="Add", when="last month", calc=True),
        dict(q=f'Find the perimeter.<div class="vis">{rect_pic(8, 3)}</div><p class="frame">{BOX} cm</p>', a="22 cm", calc=False,
             slide="Find the perimeter.", strand="Measurement", when="last term"),
    ],
    prereq=[
        dict(q=f'Write 7 tenths as a decimal.<p class="frame">{sf(7, 10)} = {BOX}</p>', a="0.7", slide="Write 7 tenths as a decimal."),
        dict(q=f'10 ones make 1 ___. Circle.{choices(["ten", "hundred", "tenth"])}', a="ten", slide="10 ones make 1 ten, 1 hundred or 1 tenth?"),
        dict(q=f'In 42, what is the 4 worth? Circle.{choices(["4", "40", "400"])}', a="40", slide="In 42, what is the 4 worth: 4, 40 or 400?"),
    ],
    intro=dict(
        vocab=[("tenth", "1 of 10 equal parts of 1 whole: 0.1"), ("decimal point", "it separates the ones from the tenths"),
               ("exchange", "swap for the same value: 10 tenths = 1 one")],
        svg=chart(2, 6, cw=150, r=16),
        rule="Ones go on the left of the decimal point. Tenths go on the right. 10 tenths = 1 one.",
        stem="There are ___ ones and ___ tenths. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Look at the 2 charts. Write each number.",
             svg=WR(row(chart(4, 2, "to", cw=170, r=17), chart(4, 2, cw=170, r=17), gap=50)),
             work=fr(f"Tens and ones: {BOX}") + fr(f"Ones and tenths: {BOX}"), a="42. 4.2",
             notes="SAY: “Same counters. The chart moved 1 place to the right.” Tens and ones: 42. Ones and tenths: 4 ones and 2 tenths, 4.2. Point to the decimal point."),
        dict(wide=True, prompt="Complete the sentences.", svg=chart(2, 6), work=SENT, a="2 ones and 6 tenths. The number is 2.6.",
             notes="Point to the ones: “2 ones.” Point to the tenths: “6 tenths.” Write 2, the decimal point, 6. SAY: “Two point six. 6 tenths, not 60.”"),
        dict(wide=True, prompt="The chart shows digits. Complete.", svg=chart(3, 4, mode="digits"), work=SUM,
             a="3 ones and 4 tenths. The number is 3.4.",
             notes="SAY: “3 in the ones is 3 ones. 4 in the tenths is 4 tenths.” 3 ones and 4 tenths is 3.4. “The digits sit in the same places as the counters.”"),
    ],
    wedo=[
        dict(wide=True, prompt="Complete the sentences.", svg=chart(3, 7), work=SENT, a="3 ones and 7 tenths. The number is 3.7.",
             notes="ASK: “How many ones? How many tenths?” Partners say the stem, then write 3.7."),
        dict(wide=True, prompt="Count in tenths. Complete the number track.", svg=track(["0.6", "0.7", "0.8", "0.9", None, None, None], w=92),
             a="1, 1.1, 1.2",
             notes="Count together: 0.6, 0.7, 0.8, 0.9 ... “What comes after 9 tenths? 10 tenths. 10 tenths = 1 one.” Write 1, then 1.1, 1.2. Never 0.10."),
        dict(wide=True, prompt="Which chart shows 1.2? Circle A or B.",
             svg=WR(row(chart(2, 1, cw=140, r=15), chart(1, 2, cw=140, r=15), gap=60)),
             work=choices(["A", "B"]), a="B (1 one and 2 tenths)",
             notes="ASK: “What is the same?” 3 counters. “What is different?” The columns. A is 2.1, B is 1.2."),
        dict(prompt="Write the number. Use the chart.", svg=chart(0, 7, mode="digits", cw=130),
             work=fr(f"{sf(7, 10)} = {BOX}"), a="0.7",
             notes="SAY: “0 ones and 7 tenths. The 0 holds the ones place.” Write 0.7. “7 tenths is 0.7.”"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete the sentences.", svg=chart(1, 4), work=SENT, a="1 one and 4 tenths. The number is 1.4."),
        dict(stars=1, prompt="Write the number.", svg=chart(5, 2, mode="digits", cw=130), work=fr(f"The number is {BOX}."), a="5.2"),
        dict(stars=1, prompt="Draw counters to show 3.2.", svg=chart(0, 0, mode="blank", cw=140), a="3 ones counters and 2 tenths counters"),
        dict(stars=2, prompt="Which number has 6 ones and 3 tenths? Circle it.", work=mc(["63", "6.3", "3.6", "0.6"]), a="b) 6.3"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("4 ones and 5 tenths = 4.5", "10 tenths = 0.10", "3.6 = 6 ones and 3 tenths"), a="True. False (10 tenths = 1). False (3.6 = 3 ones and 6 tenths)."),
        dict(stars=2, wide=True, prompt="There are 13 tenths. Exchange 10 tenths for 1 one. Complete.", svg=chart(0, 13, r=15, per=5),
             work=fr(f"There are {BOX} one and {BOX} tenths.") + fr(f"The number is {BOX}."), a="1 one and 3 tenths. The number is 1.3."),
        dict(stars=3, wide=True, prompt="Joud says, “5.3 and 3.5 are the same. They have the same digits.” Is Joud right? Explain.",
             svg=WR(row(chart(5, 3, cw=150, r=16), chart(3, 5, cw=150, r=16), gap=50)), work=yes_no() + lines(1),
             a="No. 5.3 is 5 ones and 3 tenths. 3.5 is 3 ones and 5 tenths."),
        dict(stars=3, prompt="Which show 2.4? Circle all that apply.",
             work=all_of(["2 ones and 4 tenths", "24 tenths", "4 tenths and 2 ones", "4 ones and 2 tenths"]),
             a="2 ones and 4 tenths; 24 tenths; 4 tenths and 2 ones"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentences.", svg=chart(3, 5, cw=150, r=16), work=SENT, a="3 ones and 5 tenths. The number is 3.5."),
        dict(wide=True, prompt="Wafa says, “The number after 0.9 is 0.10.” Is Wafa right? Explain.",
             svg=says("Wafa", "After 0.9 comes 0.10."), work=yes_no() + fr(f"The number after 0.9 is {BOX}."),
             a="No. 10 tenths = 1 one. The number after 0.9 is 1."),
    ],
)

# ---------- Guide D (Y4 Spr B4 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 3 · Tenths on a place value chart"
L["guide_url"] = "https://drive.google.com/file/d/1hoZjwwynz7iaq6wsQzEOzlC9lOaijaIN/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A place value chart with a Tenths column shows a number as ones and tenths; we read it as a decimal with the decimal point between them: “There are ___ ones and ___ tenths. The number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the Tenths column sits right of the ones, and the decimal point separates them. 10 tenths exchange for 1 one, so the number after 0.9 is 1, never 0.10.</div>
<h4>Key model</h4><p>Ones | Tenths chart with red “1” counters and blue “0.1” counters.</p>
<h4>Avoid</h4><p>Reading 2.6 as “two point sixty”. Hundredths or a second decimal place (not in this step).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>7 tenths = 0.7.</li><li>10 ones make 1 ten.</li><li>In 42 the 4 is worth 40.</li></ul>
<div class="dnm"><b>Gate:</b> if exchange is shaky, do the instructional assistant pre-teach first: make 14 and 24 with counters, exchange 1 ten for 10 ones and back.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenth</b> = 1 of 10 equal parts of 1 whole: 0.1</li><li><b>decimal point</b> = it separates the ones from the tenths</li><li><b>exchange</b> = swap for the same value: 10 tenths = 1 one</li></ul>
<h4>Routine</h4><p>See it (counters) → touch it (point to each column) → say it (the stem) → write it (ones, decimal point, tenths).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Same counters on a Tens | Ones chart and an Ones | Tenths chart: 42 and 4.2.</li><li>Read counters: 2 ones and 6 tenths = 2.6.</li><li>Digits in the chart: 3 ones and 4 tenths is 3.4.</li></ol>
<h4>Watch for</h4><ul><li><b>“Two point sixty”:</b> “6 tenths, not 60. Say each digit: two point six.”</li><li><b>Tenths counter in the ones:</b> “Read the counter: 0.1 goes in the tenths.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to each column and says how many. B says the whole stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>“10 tenths is 0.10”:</b> “10 tenths fill the tenths. Exchange them for 1 one.” Slide 10 blue counters off, put 1 red counter down.</li><li><b>2.1 and 1.2 the same:</b> “Same counters, but which column?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Charts and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: read and write ones and tenths on the chart. Leave ★★★ (Joud and circle all) until one chart is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 ones and 5 tenths = 3.5: reads counters as a decimal.</li><li>Wafa's 0.10: exchanges 10 tenths for 1 one.</li></ul>
<h4>Show call</h4><p>Show a chart with 4 red “1” and 1 blue “0.1” counters. “How many ones? How many tenths? What is the number?” (4.1)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ ones and ___ tenths. The number is ___.” “10 tenths can be exchanged for 1 one.”</p><h4>Support</h4><p>Ones | Tenths chart, red 1 counters and blue 0.1 counters, a 10-part bar.</p>""",
}
warm_text(L, "multiply facts (fluency), add fractions (last week), column addition (last month), perimeter (last term)")
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction strips for box 2; grid paper for box 3; a ruler and the rectangle for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: tenth, decimal point and exchange.",
                       point="The chart grows 1 place to the right: the Tenths column. A tenth is 1 of 10 equal parts of 1 one, so 10 tenths fill 1 one.",
                       ell="Pre-teach with gestures: point left for ones, right for tenths; tap the decimal point. Frame: “The decimal point separates the ones from the tenths.”",
                       student="“There are ___ ones and ___ tenths. The number is ___.” Choral, partner, alone.",
                       tier2="Real counters on a big Ones | Tenths mat before any writing. Keep the mat out all lesson.")
G = [
    _gd(point="7 tenths is 0.7: 7 of 10 equal parts, written after the decimal point.", say="“How many tenths? Write them after the decimal point.”",
        ell="Frame: “7 tenths is 0.7.”", tier2="Shade 7 parts of a 10-part bar, then write 0.7.",
        watch="Writing 7.0 or 0.07. Response: “7 tenths is less than 1 whole. 0 ones, then 7 tenths.”"),
    _gd(point="10 ones make 1 ten: the exchange idea we use for 10 tenths today.", say="“Count 10 ones. What can we swap them for?”",
        ell="Gesture: 10 fingers, then 1 finger for 1 ten.", tier2="Swap 10 ones cubes for a ten rod.",
        watch="Circling tenth. Response: “10 ones are more than 1. They make 1 ten.”",
        stuck="Gate: if exchange is not secure, run the instructional assistant pre-teach (14 and 24 with counters) first."),
    _gd(point="The place gives the value: the 4 in the tens place is worth 40.", say="“Which column is the 4 in? Tens. So it is worth?”",
        ell="Frame: “The 4 is in the tens. It is worth 40.”", tier2="Show 42 with 4 tens counters and 2 ones counters.",
        watch="Circling 4. Response: “4 tens. Count them in tens: 10, 20, 30, 40.”"),
]
for p, g in zip(L["prereq"], G): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="The same counters 1 place to the right are worth 10 times less: 42 becomes 4.2. The Tenths column is 1 more place.",
        say="“Same counters. New columns. The decimal point separates ones and tenths.”", student="“There are 4 ones and 2 tenths. The number is 4.2.”",
        steps="1. Read the Tens | Ones chart: 42. 2. Read the Ones | Tenths chart: 4 ones, 2 tenths. 3. Write 4.2.",
        ell="Point to each heading and read it. Frame: “What is the same? What is different?”", tier2="Move real counters from one mat to the other.",
        watch="Writing 42 for both. Response: “Read the headings. Ones and tenths: 4 ones, 2 tenths.”"),
    _gd(point="Read ones, then tenths: 2 ones and 6 tenths is 2.6. The decimal point goes between them.",
        say="“How many ones? How many tenths? The number is?”", student="“There are 2 ones and 6 tenths. The number is 2.6.”",
        steps="1. Count the ones: 2. 2. Count the tenths: 6. 3. Write 2, the decimal point, 6.",
        ell="Choral read: “two point six.” Frame: the stem.", tier2="Touch each counter as you count it.",
        watch="Reading “two point sixty”. Response: “6 tenths, not 60. Two point six.”"),
    _gd(point="Digits take the place of counters: 3 in the ones is 3 ones, 4 in the tenths is 4 tenths. The number is 3.4.",
        say="“What is the 4 worth? It is in the tenths: 0.4.”", student="“3 ones and 4 tenths is 3.4.”",
        steps="1. Read the ones digit: 3 ones. 2. Read the tenths digit: 4 tenths. 3. Write 3, the decimal point, 4: 3.4.",
        ell="Frame: “The ___ is in the ___. It is worth ___.”", tier2="Put 3 red and 4 blue counters on the digits.",
        watch="Writing 34. Response: “The 4 is in the tenths. Write the decimal point.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="3 ones and 7 tenths is 3.7: ones before the decimal point, tenths after.", say="“How many ones? How many tenths?”",
        ell="Partners say the stem. Frame: “There are ___ ones and ___ tenths.”", tier2="Counters on a mat; cover the tenths while counting the ones.",
        watch="Writing 7.3. Response: “Ones come first, on the left of the decimal point.”"),
    _gd(point="Counting in tenths, 10 tenths make 1 one, so after 0.9 comes 1, then 1.1, 1.2.", say="“9 tenths and 1 more tenth is 10 tenths. What do we exchange?”",
        ell="Choral count with a step for each tenth. Frame: “10 tenths can be exchanged for 1 one.”",
        tier2="Add blue counters one at a time; at 10, exchange them for 1 red counter.",
        watch="Writing 0.10, 0.11. Response: “10 tenths fill the tenths. Exchange them for 1 one: 1.”"),
    _gd(point="The column gives the value: 2.1 and 1.2 use 3 counters, but in different places.", say="“What is the same? What is different?”",
        ell="Frame: “A is ___. B is ___.”", tier2="Read each chart with the stem before choosing.",
        watch="Saying both are the same. Response: “Same counters, but which column? That changes the number.”"),
    _gd(point="0 ones and 7 tenths is 0.7; the 0 holds the ones place. 7 tenths written as a fraction is 7 over 10.",
        say="“How many ones? 0. Write the 0, then the decimal point.”", ell="Frame: “7 tenths is 0.7.”", tier2="Shade 7 parts of a 10-part bar.",
        watch="Writing .7 or 7. Response: “Write 0 ones first, then the decimal point, then 7.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ 1 one and 4 tenths is 1.4.", steps="1. Count the ones. 2. Count the tenths. 3. Write ones, decimal point, tenths.",
        tell="“Count the red counters first. Then the blue.”", ell="Frame: the stem.", tier2="Touch and count each counter.",
        watch="Writing 4.1. Response: “Ones are on the left. How many ones?”"),
    _gd(point="★ Digits on the chart: 5 ones and 2 tenths is 5.2.", steps="1. Read the ones digit. 2. Read the tenths digit. 3. Write 5.2.",
        tell="“The decimal point goes where the dot is on the chart.”", ell="Frame: “The number is ___.”", tier2="Put counters on the digits.",
        watch="Writing 52. Response: “Where is the decimal point? Between the ones and the tenths.”"),
    _gd(point="★ Build 3.2: 3 counters in the ones, 2 in the tenths.", steps="1. Say it: 3 ones and 2 tenths. 2. Draw 3 counters in the ones. 3. Draw 2 in the tenths.",
        tell="“Label each counter: 1 or 0.1.”", ell="Frame: “3.2 is 3 ones and 2 tenths.”", tier2="Build it with real counters, then draw.",
        watch="Drawing 32 counters or swapping columns. Response: “The digit before the decimal point is the ones.”"),
    _gd(point="★★ 6 ones and 3 tenths is 6.3.", steps="1. Write the ones: 6. 2. Decimal point. 3. Tenths: 3. 4. Circle b.",
        tell="“Look out: 3.6 has the digits swapped.”", ell="Read the 4 choices aloud.", tier2="Build 6.3 on the chart, then match.",
        watch="Circling 63 or 3.6. Response: “Where does the decimal point go? Which digit is the ones?”"),
    _gd(point="★★ Check each equation with the chart: 10 tenths is 1, not 0.10.", steps="1. Read one row. 2. Build it on the chart. 3. Same: True. Not the same: False.",
        tell="“10 tenths: what can you exchange them for?”", ell="Teach True = right, False = not right.", tier2="One row at a time; cover the others.",
        watch="Calling 10 tenths = 0.10 true, or 3.6 = 6 ones and 3 tenths true. Response: “Exchange 10 tenths for 1 one: it is 1. In 3.6 the ones digit is 3.”"),
    _gd(point="★★ 13 tenths: exchange 10 tenths for 1 one, 3 tenths stay. 1.3.", steps="1. Ring 10 tenths. 2. Exchange them for 1 one. 3. 3 tenths are left. 4. Write 1.3.",
        tell="“A column can hold only 9. Exchange 10 tenths.”", ell="Frame: “10 tenths can be exchanged for 1 one.”",
        tier2="Real counters: slide 10 blue off, put 1 red down.", watch="Writing 0.13 or 13. Response: “Exchange 10 tenths first. How many ones now?”"),
    _gd(point="★★★ Same digits, different places: 5.3 is 5 ones and 3 tenths, 3.5 is 3 ones and 5 tenths.",
        steps="1. Read chart 1 with the stem. 2. Read chart 2. 3. Compare the ones. 4. Write: Joud is not right because ___.",
        tell="“Look at the columns, not only the digits.”", ell="Frame: “Joud is not right because ___ ones is not ___ ones.”", tier2="Build both on 2 mats.",
        watch="Agreeing with Joud. Response: “Which has more ones?”", reveals="Knows the place gives the value."),
    _gd(point="★★★ 2.4 has many names: 2 ones and 4 tenths, 24 tenths, 4 tenths and 2 ones.", steps="1. Read one card. 2. Build it on the chart. 3. Is it 2.4? Circle it. 4. Check every card.",
        tell="“More than 1 can be right. Check all 4.”", ell="Read each card aloud.", tier2="24 tenths: count 24 blue counters, exchange 20 for 2 ones.",
        watch="Missing 24 tenths. Response: “Exchange 20 tenths: how many ones?”", reveals="Uses exchange to see equal values."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="3 ones and 5 tenths is 3.5.", reveals="Reads counters as a decimal.", ell="Read it aloud.", tier2="Allow a chart and counters.",
        watch="Writing 5.3. Note it; reteach ones first."),
    _gd(point="10 tenths = 1 one, so the number after 0.9 is 1.", reveals="Exchanges 10 tenths for 1 one.", ell="Read it aloud. Point to the box.",
        tier2="Allow counters.", watch="Agreeing with 0.10. Note it; reteach counting in tenths past 1."),
]): p["guide"] = g

add_intros(L,
    prereq=["In this problem we write 7 tenths as a decimal.", "In this problem we exchange 10 ones.", "In this problem we find what the 4 in 42 is worth."],
    ido=["In this problem we see the chart move 1 place.", "In this problem we read ones and tenths.", "In this problem we read digits on the chart."],
    wedo=["In this problem we read ones and tenths.", "In this problem we count in tenths past 1.", "In this problem we find which chart shows 1.2.",
          "In this problem we write 7 tenths as a number."],
    youdo=["In this problem we read ones and tenths.", "In this problem we read digits on the chart.", "In this problem we draw counters for 3.2.",
           "In this problem we choose the number.", "In this problem we check if each equation is true.", "In this problem we exchange 10 tenths.",
           "In this problem we check Joud's idea and explain.", "In this problem we find every way to show 2.4."],
    exit=["In this problem we read ones and tenths.", "In this problem we check Wafa's idea."])
add_tools(L, "prereq", [[DG(7), OT("0.7")], [TO("10")], [TO("42")]])
add_tools(L, "ido", [[TO("42"), OT("4.2")], [OT("2.6"), CTR(8)], [OT("3.4")]])
add_tools(L, "wedo", [[OT("3.7")], [NL(0, 2, [0.6, 0.7, 0.8, 0.9]), OT("0.9")], [OT("1.2"), OT("2.1")], [OT("0.7"), DG(7)]])
add_tools(L, "youdo", [[OT("1.4")], [OT("5.2")], [OT("3.2")], [OT("6.3")], [OT("4.5"), DG(10)], [OT("1.3")], [OT("5.3"), OT("3.5")], [OT("2.4")]])
add_tools(L, "exit", [[OT("3.5")], [NL(0, 2, [0.9, 1]), OT("1")]])
big_boxes(L)

# ---------- layout (5 pages + Extra Practice) ----------
# The digits chart (3 ones and 4 tenths = 3.4) moves from I Do 3 to We Do 4, so the 2 I Do and 4 We Do stay on the sheet.
_ido3 = L["ido"].pop(2)
L["wedo"][3] = dict(prompt="The chart shows digits. Complete.", svg=chart(3, 4, mode="digits", cw=150), work=SUM,
                    a="3 ones and 4 tenths. The number is 3.4.", notes=_ido3["notes"],
                    guide=_gd(intro="In this problem we read digits on the chart.",
                              tools=[OT("3.4")],
                              point="Digits take the place of counters: 3 in the ones is 3 ones, 4 in the tenths is 4 tenths. So the number is 3.4.",
                              say="“What is the 4 worth? It is in the tenths: 0.4.”", student="“3 ones and 4 tenths is 3.4.”",
                              steps="1. Read the ones digit: 3 ones. 2. Read the tenths digit: 4 tenths. 3. Write 3, the decimal point, 4: 3.4.",
                              ell="Frame: “The ___ is in the ___. It is worth ___.”", tier2="Put 3 red and 4 blue counters on the digits.",
                              watch="Writing 34. Response: “The 4 is in the tenths. Write the decimal point.”"))
L["guide"]["I Do"] = L["guide"]["I Do"].replace("<li>Digits in the chart: 3 ones and 4 tenths is 3.4.</li>", "")
L["exit"][0].update(wide=False, prompt="Write the number.", svg=chart(3, 5, cw=210, r=17), work=fr(f"The number is {BOX}."), a="3.5")
L["exit"][1].update(wide=False, prompt="Wafa says, “After 0.9 comes 0.10.” Is Wafa right? Write the next number.", work=yes_no() + fr(f"0.9, {BOX}"))
L["exit"][1].pop("svg", None)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, PV as _PV, DG, NL, FB, GRID  # noqa: E402

OT = lambda x: _PV(str(x), ["O", "t"])
TO = lambda x: _PV(str(x), ["T", "O"])


def rd(x, extra=None):
    """support card: read ones and tenths on a place value chart."""
    o, _, t = str(x).partition(".")
    o, t = int(o), int(t or 0)
    return S([f"Put {o} one counter{'s' if o != 1 else ''} and {t} tenth counter{'s' if t != 1 else ''} in an O t chart.", "Count each column. Write the count under it.", f"Put the point after the ones: {x}."],
             ["Draw the chart with dots.", f"Say: {o} one{'s' if o != 1 else ''} and {t} tenth{'s' if t != 1 else ''}."], "“Ones, point, tenths.”", [OT(x)], extra)


done(L, warm=[
    wmul(7, 6),
    W("In this box we add 2 sevenths + 3 sevenths.", ["Both are sevenths.", "2 + 3 = 5.", "5 sevenths."],
      "Same denominator: add the numerators. The parts stay sevenths.", "Frame: “2 sevenths plus 3 sevenths is ___ sevenths.”", "Shade 2, then 3 more on a sevenths strip.",
      "Writing 5/14. Response: “The parts are still sevenths.”", [FB(7, 5)],
      S(["Fold a strip into 7 parts. Shade 2, then 3 more.", "Count the shaded parts: 5."], ["Draw a bar in 7 parts. Shade 2 and 3 in 2 colors.", "5 sevenths."], "“Add the parts. The part size stays.”", [FB(7, 5)])),
    wadd(462, 375),
    W("In this box we find the perimeter of a rectangle 8 cm by 3 cm.", ["Label all 4 sides: 8, 3, 8, 3.", "Add them: 8 + 3 + 8 + 3.", "22 cm."],
      "Perimeter is the distance all the way around.", "Frame: “The perimeter is ___ cm.”", "Draw the rectangle on cm grid paper and count around the edge.",
      "Writing 11 (2 sides) or 24 (the area). Response: “Walk a finger around the edge.”", [GRID(8, 3)],
      S(["Make the rectangle with straws: 2 of 8 cm and 2 of 3 cm.", "Lay them end to end: 22 cm."], ["Draw the rectangle. Write 8, 3, 8, 3 on the sides.", "Check off each side as you add it."], "“All 4 sides.”", [GRID(8, 3)])),
], sup={
    "prereq": [
        S(["Fold a strip into 10 parts. Shade 7.", "7 tenths: 0.7."], ["Draw an O t chart: 0, 7.", "Read: 0.7."], "“7 tenths is 0.7.”", [DG(7, grid=10), OT("0.7")]),
        S(["Count 10 cubes. Snap them into a ten rod.", "10 ones make 1 ten."], ["Draw 10 dots in the ones. Ring them. Draw 1 dot in the tens.", "10 ones = 1 ten."], "“10 ones make 1 ten.”", [TO(10)]),
        S(["Build 42 with 4 ten rods and 2 cubes.", "The 4 is 4 tens: 40."], ["Write 42 in a T O chart.", "The 4 is in the tens."], "“4 tens is 40.”", [TO(42)]),
    ],
    "ido": [
        S(["Build 42 in a T O chart: 4 tens, 2 ones.", "Build 4.2 in an O t chart: 4 ones, 2 tenths."], ["Draw both charts.", "Same digits, different columns: 42 and 4.2."], "“The column tells the value.”", [TO(42), OT("4.2")]),
        rd("2.6"),
    ],
    "wedo": [
        rd("3.7"),
        S(["Make a floor line from 0 to 2 in tenths. Walk 0.6, 0.7, 0.8, 0.9.", "1 more tenth: 10 tenths is 1. Then 1.1, 1.2."], ["Draw the number track. Write each tenth.", "After 0.9 comes 1."], "“10 tenths make 1 whole.”", [NL(0, 2, 0.1, decimals=1, labels=[0, 0.5, 1, 1.5, 2], marks=[0.9, 1, 1.1, 1.2])]),
        S(["Build chart A and chart B with counters.", "1.2 is 1 one and 2 tenths. Find the chart with 1 counter in the ones."], ["Write the number under each chart.", "Circle the one that says 1.2."], "“1 one and 2 tenths is 1.2.”", [OT("1.2"), OT("2.1")]),
        rd("3.4"),
    ],
    "youdo": [
        rd("1.4"), rd("5.2"), rd("3.2"), rd("6.3"),
        S(["Build each one with counters.", "10 tenths: exchange for 1 one. 3.6 has 3 ones and 6 tenths."], ["Draw the chart for each.", "Check each sentence against the chart."], "“Check each one on the chart.”", [OT("4.5"), DG(10, grid=10), OT("3.6")]),
        S(["Count out 13 tenth counters.", "Exchange 10 tenths for 1 one counter. 3 tenths are left."], ["Draw 13 dots in the tenths. Ring 10. Draw 1 dot in the ones.", "1 one and 3 tenths: 1.3."], "“10 tenths make 1 one.”", [OT("1.3")]),
        S(["Build 5.3 and 3.5 with counters.", "5.3 has 5 ones. 3.5 has 3 ones: not the same."], ["Draw both charts.", "The digits are in different columns."], "“The column tells the value.”", [OT("5.3"), OT("3.5")]),
        S(["Build 2.4: 2 ones, 4 tenths. Exchange the 2 ones for 20 tenths: 24 tenths.", "Check each card against the counters."], ["Draw 2.4 in the chart.", "Circle the cards that match: 4 ones and 2 tenths does not."], "“2.4 is 2 ones and 4 tenths, or 24 tenths.”", [OT("2.4")]),
    ],
    "exit": [
        rd("3.5"),
        S(["Fold a strip into 10 parts. Shade 9: 0.9.", "Shade 1 more: 10 tenths fill the strip: 1 one."], ["Draw a 0 to 2 line in tenths.", "After 0.9 comes 1."], "“10 tenths make 1 one.”", [NL(0, 2, 0.1, decimals=1, labels=[0, 0.5, 1, 1.5, 2], marks=[0.9, 1]), OT("1")]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [7]}, {"k": "multchart", "col": 6, "hit": [7, 6]}],
        [{"k": "fractionbar", "den": 7, "shaded": 5}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 5}}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "5/7", "show": "?"}]}],
        [{"k": "base10", "a": 462, "b": 375, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 462, "b": 375, "mode": "steps"}, {"k": "pvchart", "digits": 837}],
        [{"k": "grid", "cols": 8, "rows": 3}, {"k": "areatiles", "cols": 8, "rows": 3}, {"k": "geoboard", "size": 6}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "pvchart", "digits": "10", "cols": ["T", "O"]}, {"k": "arrowcards", "n": 10, "split": True}, {"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "digits": "42", "cols": ["T", "O"]}, {"k": "arrowcards", "n": 42, "split": True}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": "42", "cols": ["T", "O"]}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.2, "show": "?", "answer": "4.2"}]}, {"k": "zoomline", "n": 4.2, "from": 4, "to": 5, "levels": 1}],
        [{"k": "pvchart", "digits": "2.6", "cols": ["O", "t"]}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.6, "show": "?", "answer": "2.6"}]}, {"k": "zoomline", "n": 2.6, "from": 2, "to": 3, "levels": 1}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": "3.7", "cols": ["O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.7, "show": "?", "answer": "3.7"}]}, {"k": "zoomline", "n": 3.7, "from": 3, "to": 4, "levels": 1}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [0.6, 0.7, 0.8, 0.9]}, {"k": "zoomline", "n": 0.6, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 6}],
        [{"k": "pvchart", "digits": "1.2", "cols": ["O", "t"]}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.2, "show": "?", "answer": "1.2"}]}, {"k": "zoomline", "n": 1.2, "from": 1, "to": 2, "levels": 1}],
        [{"k": "pvchart", "digits": "3.4", "cols": ["O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.4, "show": "?", "answer": "3.4"}]}, {"k": "zoomline", "n": 3.4, "from": 3, "to": 4, "levels": 1}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": "1.4", "cols": ["O", "t"]}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.4, "show": "?", "answer": "1.4"}]}, {"k": "zoomline", "n": 1.4, "from": 1, "to": 2, "levels": 1}],
        [{"k": "pvchart", "digits": "5.2", "cols": ["O", "t"]}, {"k": "numberline", "from": 5, "to": 6, "decimals": 1, "labels": "ends", "marks": [{"at": 5.2, "show": "?", "answer": "5.2"}]}, {"k": "zoomline", "n": 5.2, "from": 5, "to": 6, "levels": 1}],
        [{"k": "pvchart", "digits": "3.2", "cols": ["O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.2, "show": "?", "answer": "3.2"}]}, {"k": "zoomline", "n": 3.2, "from": 3, "to": 4, "levels": 1}],
        [{"k": "pvchart", "digits": "6.3", "cols": ["O", "t"]}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.3, "show": "?", "answer": "6.3"}]}, {"k": "zoomline", "n": 6.3, "from": 6, "to": 7, "levels": 1}],
        [{"k": "pvchart", "digits": "4.5", "cols": ["O", "t"]}, {"k": "decimalgrid", "grid": 10, "shaded": 10}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.5, "show": "?", "answer": "4.5"}]}],
        [{"k": "pvchart", "digits": "1.3", "cols": ["O", "t"]}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.3, "show": "?", "answer": "1.3"}]}, {"k": "zoomline", "n": 1.3, "from": 1, "to": 2, "levels": 1}],
        [{"k": "pvchart", "digits": "5.3", "cols": ["O", "t"]}, {"k": "numberline", "from": 5, "to": 6, "decimals": 1, "labels": "ends", "marks": [{"at": 5.3, "show": "?", "answer": "5.3"}]}, {"k": "zoomline", "n": 5.3, "from": 5, "to": 6, "levels": 1}],
        [{"k": "pvchart", "digits": "2.4", "cols": ["O", "t"]}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.4, "show": "?", "answer": "2.4"}]}, {"k": "zoomline", "n": 2.4, "from": 2, "to": 3, "levels": 1}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "3.5", "cols": ["O", "t"]}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.5, "show": "?", "answer": "3.5"}]}, {"k": "zoomline", "n": 3.5, "from": 3, "to": 4, "levels": 1}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [0.9, 1]}, {"k": "zoomline", "n": 0.9, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 9}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 5}, {"k": "fractionbar", "den": 7, "shaded": 5}),
        ({"k": "base10", "a": 462, "b": 375, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 837}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 8, "rows": 3}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "pvchart", "digits": "0.7", "cols": ["O", "t"]}),
        ({"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "digits": "10", "cols": ["T", "O"]}),
        ({"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "digits": "42", "cols": ["T", "O"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "42", "cols": ["T", "O"]}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.2, "show": "?", "answer": "4.2"}]}),
        ({"k": "counters", "n": 8}, {"k": "pvchart", "digits": "2.6", "cols": ["O", "t"]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "3.7", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "3.7", "cols": ["O", "t"]}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [0.6, 0.7, 0.8, 0.9]}, {"k": "zoomline", "n": 0.6, "from": 0, "to": 1, "levels": 1}),
        ({"k": "pvchart", "digits": "1.2", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "1.2", "cols": ["O", "t"]}),
        ({"k": "pvchart", "digits": "3.4", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "3.4", "cols": ["O", "t"]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "1.4", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "1.4", "cols": ["O", "t"]}),
        ({"k": "pvchart", "digits": "5.2", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "5.2", "cols": ["O", "t"]}),
        ({"k": "pvchart", "digits": "3.2", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "3.2", "cols": ["O", "t"]}),
        ({"k": "pvchart", "digits": "6.3", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "6.3", "cols": ["O", "t"]}),
        ({"k": "pvchart", "digits": "4.5", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "4.5", "cols": ["O", "t"]}),
        ({"k": "pvchart", "digits": "1.3", "cols": ["O", "t"]}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.3, "show": "?", "answer": "1.3"}]}),
        ({"k": "pvchart", "digits": "5.3", "cols": ["O", "t"]}, {"k": "numberline", "from": 5, "to": 6, "decimals": 1, "labels": "ends", "marks": [{"at": 5.3, "show": "?", "answer": "5.3"}]}),
        ({"k": "pvchart", "digits": "2.4", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "2.4", "cols": ["O", "t"]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "3.5", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "3.5", "cols": ["O", "t"]}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [0.9, 1]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [0.9, 1]}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('ido', 0)], 46, 170)
