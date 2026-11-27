"""G3 · Divide a number by 1 and itself (support block, G3 W09).
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 12 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: counters in hoops (sharing into 1 group,
grouping into groups of 1, sharing between n children), a bar of 1s, and a speech bubble for the mistake.
Helpers here (hoops, onesbar) are our own drawings."""
import math
import svg
from svg import _svg
from lessons import BOX, SBOX, choices, yes_no, lines, coins_svg
from defs._yb18 import gd, Wm, calc, big, fr, pick, TF, vis, W, nc
from defs._yb24 import finish as fwfinish
from defs._cc_b2 import side, frac_rect

F = 'font-family="Andika, sans-serif"'
INK = "#222"
COOKIE, APPLE, BLUEC = "#d9a25f", "#d62828", "#4f8fd6"


def hoops(g, p, color=BLUEC, cr=15, gap=18, label=None):
    """g hoops (equal groups), each with p counters. g=1: sharing into 1 group. p=1: groups of 1."""
    cols = min(p, 4)
    rows = math.ceil(p / cols)
    d = 2 * cr + 7
    iw, ih = cols * d - 7, rows * d - 7
    R = max(math.hypot(iw, ih) / 2 + 10, cr + 12)
    x, b = 4, ""
    for k in range(g):
        cx, cy = x + R, 4 + R
        b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="#f7f7fb" stroke="#7b4fb3" stroke-width="2.6"/>'
        for m in range(p):
            r_, c_ = divmod(m, cols)
            ncol = min(cols, p - r_ * cols)
            px = cx - (ncol * d - 7) / 2 + cr + c_ * d
            py = cy - ih / 2 + cr + r_ * d
            b += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{cr}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>'
        x += 2 * R + gap
    H = 8 + 2 * R
    if label:
        b += f'<text x="{(x-gap+4)/2:.1f}" y="{H+24:.1f}" {F} font-size="22" font-weight="700" text-anchor="middle">{label}</text>'
        H += 32
    return nc(_svg(round(x - gap + 4), round(H), b))


def onesbar(n, cw=34, h=44, whole=True):
    """a bar of n equal parts, each labeled 1, with a brace and n above it."""
    W_ = n * cw
    b = ""
    y0 = 40 if whole else 4
    if whole:
        b += (f'<path d="M4,{y0-6} L4,{y0-18} L{W_+4},{y0-18} L{W_+4},{y0-6}" fill="none" stroke="{INK}" stroke-width="2"/>'
              f'<text x="{W_/2+4}" y="{y0-24}" {F} font-size="22" font-weight="700" text-anchor="middle">{n}</text>')
    for i in range(n):
        b += (f'<rect x="{4+i*cw}" y="{y0}" width="{cw}" height="{h}" fill="#e3d7f3" stroke="{INK}" stroke-width="1.6"/>'
              f'<text x="{4+i*cw+cw/2}" y="{y0+h/2+7}" {F} font-size="19" text-anchor="middle">1</text>')
    return _svg(W_ + 8, y0 + h + 4, b)


EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MC = lambda c: {"k": "multchart", "col": c, "hit": [1, c]}
CNT = lambda n: {"k": "counters", "n": n, "color": "red"}

L = dict(
    id="G3_Divide_a_number_by_1_and_itself", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "array", "multchart"],
    grade="Grade 3",
    title="Divide a number by 1 and itself",
    ican="I can divide a number by 1 and by itself.",
    ccss="3.OA.B.5, 3.OA.B.6",
    wrm="WRM Year 4 · Autumn Block 4 · Step 12",
    student_intro="In this lesson we will divide a number by 1 and divide a number by itself.",
    warm4=[
        calc("63 + 25 =", "88", "Add and subtract", "fluency"),
        Wm(f'Circle the greater fraction.{choices(["3/8", "5/8"])}', "5/8", "Circle the greater fraction: 3 eighths or 5 eighths", "Fractions", "last week"),
        Wm(f'What time is it?{vis(svg.clock(4, 30, r=70))}{fr("{B}")}', "4:30", "What time is it? (clock: 4:30)", "Time", "last month"),
        Wm(f'Count the money.{vis(coins_svg([100, 25, 10], grade="Grade 3"))}{fr("QR {B} and {B} dh")}', "QR 1 and 35 dh",
           "Count the money: QR 1 note, 25 dh coin, 10 dh coin. QR ___ and ___ dh", "Money", "last term"),
    ],
    prereq=[
        dict(q=big(f"8 × 1 = {SBOX}"), a="8", slide="8 × 1 = ___"),
        dict(q=f'Write the division.{vis(hoops(3, 2, cr=12))}{fr(f"6 ÷ 2 = {BOX}")}', a="3", slide="6 counters in groups of 2. 6 ÷ 2 = ___"),
        dict(q=f'3 × 4 = 12.<br>Complete the division.{big(f"12 ÷ 4 = {SBOX}")}', a="3", slide="3 × 4 = 12, so 12 ÷ 4 = ___"),
    ],
    intro=dict(
        vocab=[("divide", "share into equal groups"), ("equal groups", "the same number in each group"),
               ("fact family", "× and ÷ facts made from the same 3 numbers")],
        svg=side(hoops(1, 4, cr=14), hoops(4, 1, cr=14), words=["4 ÷ 1 = 4", "4 ÷ 4 = 1"], gap=60),
        rule="Divide by 1: the number stays the same. Divide a number by itself: the answer is 1.",
        stem="There are ___ ones in ___. There is 1 group of ___ in ___.",
    ),
    ido=[
        dict(wide=True, prompt="Show 6 ÷ 1. Share into 1 group. Then make groups of 1.",
             svg=side(hoops(1, 6, COOKIE), hoops(6, 1, COOKIE, cr=13, gap=12), words=["Share into 1 group", "Groups of 1"], gap=50),
             work=fr(f"6 ÷ 1 = {BOX}"), a="6"),
        dict(prompt="3 apples. Share them between 3 children.", svg=hoops(3, 1, APPLE, cr=18, gap=24),
             work=fr(f"3 ÷ 3 = {BOX}") + fr(f"{BOX} apple each"), a="3 ÷ 3 = 1. Each child gets 1 apple."),
        dict(prompt="Complete the fact family for 7.",
             work=fr("7 × 1 = 7") + fr(f"1 × {SBOX} = 7") + fr(f"7 ÷ {SBOX} = 7") + fr(f"7 ÷ 7 = {SBOX}"),
             a="1 × 7 = 7 · 7 ÷ 1 = 7 · 7 ÷ 7 = 1"),
    ],
    wedo=[
        dict(prompt="Share 8 counters into 1 group.", svg=hoops(1, 8),
             work=fr(f"8 ÷ 1 = {BOX}") + fr(f"There are {SBOX} ones in 8."), a="8 ÷ 1 = 8. There are 8 ones in 8."),
        dict(prompt="Circle all the divisions with an answer of 1.", work=choices(["5 ÷ 5", "9 ÷ 1", "12 ÷ 12", "6 ÷ 2"]),
             a="5 ÷ 5 and 12 ÷ 12"),
        dict(prompt="True or false? Circle one.", work=big("9 ÷ 1 ÷ 3 = 3") + TF, a="True. 9 ÷ 1 = 9, then 9 ÷ 3 = 3."),
        dict(wide=True, prompt="Compare. Write <, > or =.", work=big(f"4 ÷ 1 {SBOX} 4 ÷ 4"), a="> (4 is greater than 1)"),
    ],
    youdo=[
        dict(stars=1, prompt="5 cookies. Put 1 cookie on each plate. How many plates?", work=vis(hoops(5, 1, COOKIE, cr=12, gap=8)) + fr(f"5 ÷ 1 = {BOX}"), a="5 plates (5 ÷ 1 = 5)"),
        dict(stars=1, prompt="Circle the answer to 11 ÷ 11.", work=choices(["0", "1", "11", "22"]), a="1"),
        dict(stars=1, prompt="Complete the division.", work=big(f"13 ÷ 1 = {SBOX}"), a="13", calc=False),
        dict(stars=2, wide=True, prompt="Compare. Write <, > or =.", work=big(f"8 ÷ 8 {SBOX} 9 ÷ 9"), a="= (both are 1)"),
        dict(stars=2, prompt="Find the missing numbers.", work=big(f"{SBOX} ÷ 1 = 18") + big(f"15 ÷ {SBOX} = 1"), a="18 · 15"),
        dict(stars=2, prompt="Huda has 14 cards. Huda gives 1 card to each child. How many children get a card?",
             work=fr(f"14 ÷ 1 = {BOX}") + fr(f"{BOX} children"), a="14 children (14 ÷ 1 = 14)"),
        dict(stars=3, prompt="Work out 30 ÷ 1 ÷ 6. Divide one step at a time.", work=True, multistep=True, a="5 (30 ÷ 1 = 30, then 30 ÷ 6 = 5)"),
        dict(stars=3, prompt="Noor has 14 cards. Each child gets 1 card. Noor writes 1 ÷ 14 = 14. Explain the mistake.",
             svg=svg.speech("Noor", "1 ÷ 14 = 14", w=220),
             work=fr(f"It should be {SBOX} ÷ {SBOX} = {SBOX}") + lines(1),
             a="The numbers are in the wrong order. The whole comes first: 14 ÷ 1 = 14."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=big(f"20 ÷ 1 = {SBOX}") + big(f"9 ÷ 9 = {SBOX}"), a="20 · 1"),
        dict(wide=True, prompt="Is 1 ÷ 5 the same as 5 ÷ 1? Circle Yes or No. Explain why.", work=yes_no() + lines(1),
             a="No. 5 ÷ 1 = 5, but 1 ÷ 5 is not 5. Order matters in division."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 12 · Divide a number by 1 and itself"
L["guide_url"] = "https://drive.google.com/file/d/1fq44L13LvCp65Wn6OYJyVP36RBNOU-oR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Dividing a number by 1 leaves it the same, and dividing a number by itself gives 1: “There are ___ ones in ___.” “There is 1 group of ___ in ___.”</p>
<div class="dnm"><b>Do not miss:</b> show both with counters, sharing and grouping. Order matters in division: 1 ÷ 3 is not 3 ÷ 1.</div>
<h4>Key model</h4><p>Counters in hoops: share into 1 group (all stay together), make groups of 1, share between n children (1 each).</p>
<h4>Avoid</h4><p>“Dividing always makes it smaller.” Swapping a ÷ b to b ÷ a.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: add and subtract (fluency), fractions (last week), time (last month), money (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Multiply by 1: 8 × 1.</li><li>Division as grouping: 6 in groups of 2.</li><li>× and ÷ are inverses: 3 × 4 = 12, so 12 ÷ 4.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot show a division as sharing and as grouping, run the TA pre-teach first (a tower of 6 cubes, 6 ÷ 1).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>divide</b> = share into equal groups</li><li><b>equal groups</b> = the same number in each group</li><li><b>fact family</b> = × and ÷ facts made from the same 3 numbers</li></ul>
<h4>Teacher words</h4><ul><li>“Show me 6 ÷ 1 by sharing, then by grouping.”</li><li>“When you divide by 1, what happens to the number?”</li><li>“How many groups of 4 are in 4? So 4 ÷ 4 = ?”</li><li>“Is 1 ÷ 3 the same as 3 ÷ 1? Prove it with counters.”</li></ul>
<h4>Routine</h4><p>Build it with counters, say the stem, write the division, check with the fact family.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6 ÷ 1: share into 1 hoop (all 6 stay), then groups of 1 (6 hoops).</li><li>3 apples between 3 children: 1 each, so 3 ÷ 3 = 1.</li><li>The fact family for 7: 7 × 1, 1 × 7, 7 ÷ 1, 7 ÷ 7.</li></ol>
<h4>Watch for</h4><ul><li><b>÷ 1 gives 1:</b> “One group holds all of them. Count them.”</li><li><b>n ÷ n left as n:</b> “How many groups of 3 are in 3? Just 1.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says a division (12 ÷ 1); partner B says the answer and the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Mixing the 2 rules:</b> put 4 ÷ 1 = 4 next to 4 ÷ 4 = 1.</li><li><b>Chains:</b> do one step at a time, left to right.</li></ul>
<h4>If stuck</h4><p>Use 2 or 3 counters first. Forced choice: “Stays the same or becomes 1?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and hoops on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: n ÷ 1 = n and n ÷ n = 1 with one model each. Leave the chain and Noor's mistake until both rules are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>20 ÷ 1 = 20 and 9 ÷ 9 = 1. Shows: both rules.</li><li>1 ÷ 5 is not the same as 5 ÷ 1. Shows: order matters in division.</li></ul>
<h4>Show call</h4><p>Show 6 ÷ 1 and 6 ÷ 6. “Which stays the same? Which gives 1? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ ones in ___.” “There is 1 group of ___ in ___.” “Dividing by 1 keeps the number the same.”</p><h4>Support</h4><p>Counters, hoops (paper plates) and a multiplication chart.</p>""",
}
L["warm_guide"] = gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: add and subtract, fractions, time, money.",
    ell="Point to the key word in each box: “greater”, “time”, “money”.",
    tier2="Read the boxes aloud. Fraction strips, a clock and play coins ready.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = gd(intro="In this lesson we will divide a number by 1 and divide a number by itself.",
    point="Sharing into 1 group keeps every counter in that group, so n ÷ 1 = n. Sharing n counters between n children gives each 1, so n ÷ n = 1.",
    ell="Pre-teach divide, equal groups, fact family. “Itself” means the same number again. Choral, partner, alone.",
    student="“There are ___ ones in ___.” “There is 1 group of ___ in ___.”",
    tier2="Concrete first: real counters in paper-plate hoops, then the picture, then the numbers.",
    watch="Students who say “dividing makes it smaller”. Response: “Share 6 into 1 group. Count the group. Still 6.”",
    tools=[EG(1, 4), EG(4, 1)])

NOTES = {
    "prereq": [
        dict(intro="In this problem we multiply 8 by 1.", point="1 group of 8 is 8: any number × 1 stays the same.",
             steps=["8 × 1 means 8 groups of 1, or 1 group of 8.", "Count: 8."],
             ell="Frame: “8 groups of 1 is 8.”", tier2="Show 8 counters in 1 hoop.",
             watch="Writing 9 (adding 1). Response: “Times 1, not add 1. 1 group of 8.”", tools=[AR(1, 8), MC(8)]),
        dict(intro="In this problem we write a division from groups.", point="6 counters in groups of 2 make 3 groups, so 6 ÷ 2 = 3.",
             steps=["Count all the counters: 6.", "Count in each hoop: 2.", "Count the hoops: 3."],
             ell="Frame: “6 in groups of 2 is ___ groups.”", tier2="Move real counters into hoops of 2.",
             watch="Writing 2 (the size of a group). Response: “How many hoops?”", tools=[EG(3, 2)]),
        dict(intro="In this problem we use a multiplication to divide.", point="× and ÷ are inverses: 3 × 4 = 12, so 12 ÷ 4 = 3.",
             steps=["Find 12 and 4 in 3 × 4 = 12.", "The other number is 3.", "12 ÷ 4 = 3."],
             ell="Frame: “3 × 4 = 12, so 12 ÷ 4 = ___.”", tier2="A 3 by 4 array: 12 counters in rows of 4.",
             watch="Writing 48 or 16. Response: “Find 12 in the fact. Which numbers are with it?”", tools=[AR(3, 4)],
             stuck="Gate: run the TA pre-teach (tower of 6 cubes) if this is not secure."),
    ],
    "ido": [
        dict(intro="In this problem we show 6 ÷ 1 two ways.",
             point="Share into 1 group: all 6 go in, so the group has 6. Groups of 1: we make 6 groups. Both show 6 ÷ 1 = 6.",
             steps=["Share 6 cookies into 1 hoop: 6 in the hoop.", "Now put 1 cookie in each hoop: 6 hoops.", "Say “There are 6 ones in 6.”", "Write 6 ÷ 1 = 6."],
             say="“One group, so it keeps them all.”", student="“There are 6 ones in 6.”",
             ell="Point to the hoop: “1 group”. Point to each cookie: “1, 1, 1 ...”.", tier2="Students move real counters onto plates.",
             watch="Saying 6 ÷ 1 = 1. Response: “How many cookies are in the 1 group? Count them.”", tools=[EG(1, 6), EG(6, 1)]),
        dict(intro="In this problem we share 3 apples between 3 children.",
             point="Each child gets 1 because there are as many children as apples: 3 ÷ 3 = 1.",
             steps=["3 apples altogether.", "Give 1 apple to each child.", "None left: each gets 1.", "Write 3 ÷ 3 = 1."],
             say="“Apples altogether ÷ children = apples each.”", student="“There is 1 group of 3 in 3.”",
             ell="Pre-teach “altogether” and “each”. Act it out with 3 students.", tier2="3 real counters, 3 paper plates.",
             watch="Writing 3 ÷ 3 = 3 or 0. Response: “Did each child get an apple? How many?”", tools=[EG(3, 1)]),
        dict(intro="In this problem we complete the fact family for 7.",
             point="One fact gives four: 7 × 1 = 7, so 1 × 7 = 7, 7 ÷ 1 = 7 and 7 ÷ 7 = 1. Same 3 numbers: 7, 1, 7.",
             steps=["Turn it around: 1 × 7 = 7.", "Divide by 1: 7 ÷ 1 = 7.", "Divide by itself: 7 ÷ 7 = 1."],
             say="“Use the same numbers: 7, 1 and 7.”", student="“7 ÷ 7 = 1 because there is 1 group of 7 in 7.”",
             ell="Frame: “7 ÷ ___ = ___.”", tier2="1 row of 7 counters: read it 4 ways.",
             watch="Writing 7 ÷ 7 = 7. Response: “How many groups of 7 are in 7?”", tools=[AR(1, 7), MC(7)]),
    ],
    "wedo": [
        dict(intro="In this problem we share 8 counters into 1 group.", point="All 8 counters are in the 1 group, so 8 ÷ 1 = 8.",
             steps=["Count the counters in the hoop: 8.", "Write 8 ÷ 1 = 8.", "Say “There are 8 ones in 8.”"],
             ell="Partners: A points, B says the stem.", tier2="Real counters in 1 plate.",
             watch="Writing 1. Response: “1 is the number of groups. How many are in the group?”", tools=[EG(1, 8)]),
        dict(intro="In this problem we circle all the divisions with an answer of 1.",
             point="A number divided by itself is 1. 9 ÷ 1 is 9, and 6 ÷ 2 is 3.",
             steps=["Read each division.", "Is it a number ÷ itself? Circle it.", "Check: 5 ÷ 5 and 12 ÷ 12."],
             say="“Is the number divided by itself?”", student="“12 ÷ 12 = 1 because it is divided by itself.”",
             ell="Pre-teach “circle all”: there may be more than 1.", tier2="Cover all but one division with a card.",
             watch="Circling 9 ÷ 1. Response: “9 ÷ 1: share 9 into 1 group. How many in the group?”", tools=[EG(1, 9), EG(5, 1)]),
        dict(intro="In this problem we check if 9 ÷ 1 ÷ 3 = 3 is true.",
             point="Do one step at a time: 9 ÷ 1 = 9 (stays the same), then 9 ÷ 3 = 3. So it is true.",
             steps=["9 ÷ 1 = 9.", "9 ÷ 3 = 3.", "3 = 3: circle True."],
             student="“9 ÷ 1 is 9, so I only need 9 ÷ 3.”",
             ell="Thumbs up for true, thumbs down for false.", tier2="Write each step under the last.",
             watch="Doing 1 ÷ 3. Response: “Work from the left: 9 ÷ 1 first.”", tools=[EG(3, 3)]),
        dict(intro="In this problem we compare 4 ÷ 1 and 4 ÷ 4.",
             point="4 ÷ 1 stays 4; 4 ÷ 4 is 1. 4 is greater than 1, so >.",
             steps=["4 ÷ 1 = 4.", "4 ÷ 4 = 1.", "4 > 1. Write >."],
             say="“Which stays the same? Which gives 1?”", student="“4 ÷ 1 is greater than 4 ÷ 4.”",
             ell="Frame: “___ is greater than ___.”", tier2="Two hoop pictures side by side.",
             watch="Writing = (same numbers). Response: “Work out each side first.”", tools=[{"k": "compare", "a": 4, "b": 1}]),
    ],
    "youdo": [
        dict(intro="In this problem we put 1 cookie on each plate.", point="5 cookies in groups of 1 make 5 plates: 5 ÷ 1 = 5.",
             steps=["1. Count the plates: 1 cookie each.", "2. Write 5 ÷ 1 = 5."],
             tell="“1 cookie on each plate. Count the plates.”", ell="Frame: “There are ___ plates.”",
             tier2="Real counters, 1 on each paper plate.", watch="Writing 1. Response: “Count the plates.”", tools=[EG(5, 1)]),
        dict(intro="In this problem we choose the answer to 11 ÷ 11.", point="A number divided by itself is 1: 1 group of 11 in 11.",
             steps=["1. Is 11 divided by itself? Yes.", "2. The answer is 1.", "3. Circle 1."],
             tell="“Divide a number by itself: the answer is 1.”", ell="Frame: “There is 1 group of 11 in 11.”",
             tier2="11 counters: how many groups of 11?", watch="Circling 0 or 11. Response: “How many groups of 11 can we make?”", tools=[EG(1, 11)]),
        dict(intro="In this problem we divide 13 by 1.", point="Divide by 1: the number stays the same, 13.",
             steps=["1. Share 13 into 1 group.", "2. The group has 13.", "3. Write 13."],
             tell="“Dividing by 1 keeps the number the same.”", ell="Frame: “There are 13 ones in 13.”",
             tier2="Show 13 counters in 1 hoop.", watch="Writing 1. Response: “How many are in the 1 group?”", tools=[EG(1, 13)]),
        dict(intro="In this problem we compare 8 ÷ 8 and 9 ÷ 9.", point="Both are a number divided by itself, so both are 1: =.",
             steps=["1. 8 ÷ 8 = 1.", "2. 9 ÷ 9 = 1.", "3. 1 = 1. Write =."],
             tell="“Work out each side before you compare.”", ell="Frame: “___ is equal to ___.”",
             tier2="Forced choice: “Is 8 ÷ 8 the same or 1?”", watch="Writing < because 9 is greater. Response: “Work out each side. What is 9 ÷ 9?”",
             tools=[{"k": "compare", "a": 1, "b": 1}]),
        dict(intro="In this problem we find the missing numbers.", point="Divide by 1 stays the same, so the box is 18. A number ÷ itself is 1, so the box is 15.",
             steps=["1. ___ ÷ 1 = 18: the number stays the same. 18.", "2. 15 ÷ ___ = 1: divide 15 by itself. 15."],
             tell="“Look at the answer. Which rule is it?”", ell="Frame: “18 ÷ 1 = 18.”",
             tier2="Do one box at a time; cover the other.", watch="Writing 1 in both boxes. Response: “Check: 1 ÷ 1 is 1, not 18.”", tools=[EG(1, 18), EG(1, 15)]),
        dict(intro="In this problem Huda gives 1 card to each child.", point="Groups of 1: 14 cards make 14 children, 14 ÷ 1 = 14.",
             steps=["1. 14 cards, 1 for each child.", "2. 14 ÷ 1 = 14.", "3. 14 children."],
             tell="“1 card each: each card is 1 child.”", ell="Pre-teach “each child”. Frame: “___ children get a card.”",
             tier2="Count out 14 counters, 1 on each plate.", watch="Writing 1 child. Response: “Does each child get a card? How many children?”", tools=[EG(14, 1)]),
        dict(intro="In this problem we work out 30 ÷ 1 ÷ 6.", point="30 ÷ 1 = 30 (stays the same), then 30 ÷ 6 = 5.",
             steps=["1. 30 ÷ 1 = 30.", "2. 30 ÷ 6 = 5.", "3. Write 5."],
             tell="“One step at a time, from the left.”", ell="Frame: “First ___. Then ___.”",
             tier2="Multiplication chart: find 30 in the 6 column.", watch="Writing 30 (stopping after step 1). Response: “Is there another ÷?”",
             tools=[MC(6)]),
        dict(intro="In this problem we explain Noor's mistake.", point="The whole comes first in a division: 14 cards ÷ 1 each = 14. 1 ÷ 14 is not 14.",
             steps=["1. What is the whole? 14 cards.", "2. Write the whole first: 14 ÷ 1.", "3. 14 ÷ 1 = 14.", "4. Explain: the order is wrong."],
             tell="“In division the first number is the whole. Order matters.”", ell="Frame: “Noor is not correct because ___.”",
             tier2="Show 14 counters; then show 1 counter and ask: can 1 make 14 groups?", watch="Saying Noor is correct. Response: “Is 1 ÷ 14 the same as 14 ÷ 1? Show it.”",
             tools=[EG(14, 1)], reveals="Knows division is not commutative."),
    ],
    "exit": [
        dict(intro="In this problem we divide by 1 and by itself.", point="20 ÷ 1 = 20 (stays the same); 9 ÷ 9 = 1.",
             ell="Read the problem aloud once.", tier2="Allow counters; no adult prompting.",
             watch="Writing 1 for 20 ÷ 1. Note who does it.", reveals="Uses both rules.", tools=[EG(1, 20)]),
        dict(intro="In this problem we explain why order matters.", point="5 ÷ 1 = 5, but 1 ÷ 5 is not 5: division is not commutative.",
             ell="Frame: “No, because ___.”", tier2="Allow counters to show 5 ÷ 1.",
             watch="Circling Yes. Note it.", reveals="Knows order matters in division.", tools=[EG(1, 5)]),
    ],
}
for sec, lst in NOTES.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, g in zip(L[sec], lst):
        p["guide"] = gd(**g)
L["warm"] = [dict(low={k: w[k] for k in ("q", "a", "slide")}, high={k: w[k] for k in ("q", "a", "slide")}) for w in L["warm4"]]
L["warm_domains"] = [w["strand"] for w in L["warm4"]]
fwfinish(L)
