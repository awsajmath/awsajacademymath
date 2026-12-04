"""G3 · Factor pairs (support block, G3 W09).
Sources: WRM Y4 Spring Block 1 (Multiplication and division B) Step 1 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: arrays of counters (rows go across)
and a factor rainbow (the factors in order, an arc joins each factor pair) in place of the WRM factor bug.
CCSS test (OA test Q6, 3.OA.A.4): the unknown in any position (3 × ___ = 18, ___ ÷ 7 = 10) in You Do and Exit."""
import svg
from svg import _svg
from lessons import BOX, SBOX, choices, yes_no, lines
from defs._yb18 import gd, Wm, calc, big, fr, TF, vis, W, nc
from defs._yb24 import finish as fwfinish
from defs._cc_b2 import side, arr, frac_rect

F = 'font-family="Andika, sans-serif"'
INK = "#222"
ARC = ["#d62828", "#2f6fd1", "#3f9b3a", "#7b4fb3", "#e07b00"]


def factors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def rainbow(n, blanks=(), cw=64, fs=28, title=True):
    """a factor rainbow for n: the factors in order on a line, an arc joins each factor pair (a square's middle factor
    has no partner). blanks: factors drawn as write-in boxes."""
    fs_ = factors(n)
    k = len(fs_)
    W_ = k * cw + 8
    top = 34 if title else 6
    hmax = (k // 2) * 22 + 20
    base = top + hmax + 8
    b = ""
    if title:
        b += f'<text x="{W_/2}" y="26" {F} font-size="24" font-weight="700" text-anchor="middle">Factors of {n}</text>'
    for i in range(k // 2):
        x1, x2 = 4 + cw / 2 + i * cw, 4 + cw / 2 + (k - 1 - i) * cw
        hh = (k // 2 - i) * 22 + 12
        b += f'<path d="M{x1},{base-4} C{x1},{base-4-hh*1.3} {x2},{base-4-hh*1.3} {x2},{base-4}" fill="none" stroke="{ARC[i % 5]}" stroke-width="3.2"/>'
    for i, f in enumerate(fs_):
        cx = 4 + cw / 2 + i * cw
        if f in blanks:
            b += f'<rect x="{cx-cw/2+5}" y="{base}" width="{cw-10}" height="{fs+20}" rx="5" fill="white" stroke="#333" stroke-width="2.2"/>'
        else:
            b += f'<text x="{cx}" y="{base+fs+6}" {F} font-size="{fs}" text-anchor="middle">{f}</text>'
    s = _svg(W_, base + fs + 24, b)
    return W(s) if blanks else nc(s)


AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MC = lambda c, r=None: {"k": "multchart", "col": c, **({"hit": [r, c]} if r else {})}
CNT = lambda n, rows=None: {"k": "counters", "n": n, "color": "red", **({"rows": rows} if rows else {})}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
PAIR = lambda n: fr(f"{SBOX} × {SBOX} = {n}")

L = dict(
    id="G3_Factor_pairs", warm_h=30, check_h=46,
    tools=["array", "counters", "multchart", "equalgroups"],
    grade="Grade 3",
    title="Factor pairs",
    ican="I can find the factor pairs of a number.",
    ccss="3.OA.A.4, 4.OA.B.4",
    wrm="WRM Year 4 · Spring Block 1 · Step 1",
    student_intro="In this lesson we will use arrays to find the factor pairs of a number.",
    warm4=[
        calc("90 − 36 =", "54", "Add and subtract", "fluency"),
        Wm(f'Circle the fraction that is shaded.{vis(frac_rect(5, 2, w=260, h=60))}{choices(["2/5", "3/5", "2/3"])}', "2/5",
           "What fraction is shaded? 2 fifths, 3 fifths or 2 thirds", "Fractions", "last week"),
        Wm(f'What time is it?{vis(svg.clock(9, 15, r=70))}{fr("{B}")}', "9:15", "What time is it?", "Time", "last month"),
        Wm(f'Write the number.<br>3 hundreds, 0 tens, 6 ones.{fr("{B}")}', "306",
           "3 hundreds, 0 tens, 6 ones = ___", "Place value", "last term"),   # off-grade audit 27 Nov: was 3,046 (4-digit place value is 4.NBT.A.2)
    ],
    prereq=[
        dict(q=big(f"3 × 6 = {SBOX}"), a="18", slide="3 × 6 = ___"),
        dict(q=f'2 rows of 5. Find the product.{vis(arr(2, 5, r=12, gap=32))}{fr(f"2 × 5 = {BOX}")}', a="10", slide="2 rows of 5. 2 × 5 = ___"),
        dict(q=big(f"24 ÷ 4 = {SBOX}"), a="6", slide="24 ÷ 4 = ___"),
    ],
    intro=dict(
        vocab=[("factor", "a whole number that multiplies to make another number"), ("product", "the answer when we multiply"),
               ("factor pair", "2 factors that multiply to make the number")],
        svg=side(arr(2, 3, r=16, gap=40), arr(1, 6, r=16, gap=40), words=["2 × 3 = 6", "1 × 6 = 6"], gap=60),
        rule="Each array of the number is a factor pair. Turn the array: it is the same pair. Factors are whole numbers.",
        stem="___ rows of ___ are equal to ___, so ___ and ___ are factors of ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find the factors of 6. Use the arrays.", svg=side(arr(1, 6, r=15, gap=38), arr(2, 3, r=15, gap=38), words=["1 row of 6", "2 rows of 3"], gap=70),
             work=fr(f"The factors of 6 are {SBOX}, {SBOX}, {SBOX} and {SBOX}."), a="1, 2, 3 and 6"),
        dict(prompt="Find all the factor pairs of 24. Go in order.",
             work=fr(f"1 × {SBOX} = 24") + fr(f"2 × {SBOX} = 24") + fr(f"3 × {SBOX} = 24") + fr(f"4 × {SBOX} = 24"),
             a="1 × 24, 2 × 12, 3 × 8, 4 × 6 (5 is not a factor)"),
        dict(prompt="Look at the factor rainbow for 18.", svg=rainbow(18),
             work=fr(f"Factor pairs: {SBOX}") + fr(f"Factors: {SBOX}"), a="3 factor pairs · 6 factors"),
    ],
    wedo=[
        dict(wide=True, prompt="Write the factor pairs of 10.", svg=side(arr(1, 10, r=13, gap=34), arr(2, 5, r=13, gap=34), gap=60),
             work=PAIR(10) + PAIR(10), a="1 × 10 · 2 × 5"),
        dict(prompt="Complete the factor rainbow for 28.", svg=rainbow(28, blanks=(4, 7, 14), cw=60), a="1, 2, 4, 7, 14, 28 (1 and 28, 2 and 14, 4 and 7)"),
        dict(prompt="True or false? Circle one.", work=big("3 is a factor of 20.") + TF, a="False. 3 rows of 6 is 18; 2 are left over."),
        dict(prompt="Is 2 and a half a factor of 5? Circle Yes or No. Explain why.", work=yes_no() + lines(1),
             a="No. Factors are whole numbers. 2 and a half is not a whole number."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the factor pair.", work=vis(arr(3, 4, r=15, gap=38)) + PAIR(12), a="3 × 4 = 12 (or 4 × 3)"),
        dict(stars=1, prompt="Circle all the factors of 8.", work=choices(["1", "2", "3", "4", "5", "8"]), a="1, 2, 4 and 8"),
        dict(stars=1, prompt="Find the missing number.", work=big(f"3 × {SBOX} = 18"), a="6"),
        dict(stars=2, prompt="Find the missing numbers.", work=big(f"{SBOX} ÷ 7 = 10") + big(f"{SBOX} ÷ 9 = 5"), a="70 · 45"),
        dict(stars=2, prompt="Find all the factor pairs of 15.", svg=rainbow(15, blanks=(3, 5, 15)), a="1 and 15, 3 and 5"),
        dict(stars=2, prompt="Which number has the most factor pairs? Find the pairs. Then circle the number.", work=True, multistep=True,
             a="16 (1 × 16, 2 × 8, 4 × 4). 14 has 2 pairs (1 × 14, 2 × 7), 21 has 2 pairs (1 × 21, 3 × 7).",
             svg=None),
        dict(stars=3, prompt="36 children stand in equal rows. Find 3 different ways.", work=True, multistep=True,
             a="Any 3 of: 1 row of 36, 2 rows of 18, 3 rows of 12, 4 rows of 9, 6 rows of 6 (or turned: 36 rows of 1 and so on)."),
        dict(stars=3, prompt="Ali says: “A greater number has more factor pairs.” Show that Ali is wrong. Explain why.",
             work=fr(f"Pairs of 6: {SBOX}") + fr(f"Pairs of 7: {SBOX}") + lines(1),
             a="6 has 2 factor pairs (1 × 6, 2 × 3). 7 has 1 (1 × 7). 7 is greater but has fewer factor pairs."),
    ],
    exit=[
        dict(prompt="Find the missing numbers.", work=fr(f"5 × {SBOX} = 35") + fr(f"{SBOX} ÷ 4 = 8"), a="7 · 32"),
        dict(prompt="Complete the factor rainbow for 20.", svg=rainbow(20, blanks=(2, 4, 5, 10), cw=50), a="1, 2, 4, 5, 10, 20 (1 × 20, 2 × 10, 4 × 5)"),
    ],
)
L["youdo"][5]["prompt"] = "Which number has the most factor pairs: 14, 16 or 21? Find the pairs. Then write the number."
L["youdo"][5].pop("svg")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 1 · Factor pairs"
L["guide_url"] = "https://drive.google.com/file/d/1zwT1KvR7qb_DjTzpUbIlkKt21j8ID3ow/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A factor pair is 2 whole numbers that multiply to make a number, and each array of the number shows one pair: “___ rows of ___ are equal to ___, so ___ and ___ are factors of ___.”</p>
<div class="dnm"><b>Do not miss:</b> search in order (1, 2, 3 ...) and stop when the pairs repeat. 2 × 9 and 9 × 2 are the same pair. Factors are whole numbers.</div>
<h4>Key model</h4><p>Counter arrays (rows go across), then the factor rainbow: the factors in order, an arc joins each pair.</p>
<h4>Avoid</h4><p>Listing pairs at random. Counting a turned array as a new pair. Prime and square number words (not this step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: add and subtract (fluency), fractions (last week), time (last month), place value (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Times table fact: 3 × 6.</li><li>Read an array: 2 rows of 5.</li><li>× and ÷ are linked: 24 ÷ 4.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot build a rectangle array with counters, stop and build arrays first. The whole lesson reads factor pairs from arrays.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>factor</b> = a whole number that multiplies to make another number</li><li><b>product</b> = the answer when we multiply</li><li><b>factor pair</b> = 2 factors that multiply to make the number</li></ul>
<h4>Teacher words</h4><ul><li>“Build an array. How many rows? How many in each row?”</li><li>“Which 2 numbers multiply to make it? They are a factor pair.”</li><li>“Have we gone in order? What comes next: 1, 2, 3 ...?”</li><li>“Can a factor be half a counter? Why not?”</li></ul>
<h4>Routine</h4><p>Build it, read the rows and the columns, say the pair, write it, try the next number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6: the arrays 1 row of 6 and 2 rows of 3 give the factors 1, 2, 3, 6.</li><li>24 in order: 1 × 24, 2 × 12, 3 × 8, 4 × 6; 5 leaves counters over.</li><li>The factor rainbow for 18: 3 pairs, 6 factors.</li></ol>
<h4>Watch for</h4><ul><li><b>Missing pairs:</b> “Did we try 1, then 2, then 3?”</li><li><b>Counting 2 × 9 and 9 × 2 as 2 pairs:</b> “Turn the array. Same 2 numbers? Same pair.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A builds an array; partner B says “___ rows of ___ are equal to ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>3 is a factor of 20:</b> “Build rows of 3. Any left over?”</li><li><b>2 and a half as a factor:</b> “Can you make an array with half a counter?”</li></ul>
<h4>If stuck</h4><p>Use 12 first so every pair fits on the table. Ask “Can you make equal rows with none left over?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and multiplication charts on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: build arrays, name factor pairs, go in order. Leave the 36 children and Ali's claim until pairs are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 × ___ = 35 (7) and ___ ÷ 4 = 8 (32). Shows: the unknown in any place.</li><li>The factor rainbow for 20: 1, 2, 4, 5, 10, 20. Shows: finds all pairs in order.</li></ul>
<h4>Show call</h4><p>A factor rainbow for 12 with 2 factors blank. “Which factors are missing? How do you know we have them all?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ rows of ___ are equal to ___.” “___ and ___ are a factor pair of ___.” “Factors are whole numbers.”</p><h4>Support</h4><p>Counters, squared paper and a multiplication chart.</p>""",
}
L["warm_guide"] = gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: add and subtract, fractions, time, place value.",
    ell="Point to the key word in each box: “shaded”, “time”, “thousands”.",
    tier2="Read the boxes aloud. Fraction strips, a clock and a place value chart ready.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = gd(intro="In this lesson we will use arrays to find the factor pairs of a number.",
    point="An array with equal rows and none left over shows 2 numbers that multiply to make the total. Each different array is one factor pair; turning it gives the same pair.",
    ell="Pre-teach factor, product, factor pair. Point to the rows, then the columns, then say the pair. Choral, partner, alone.",
    student="“___ rows of ___ are equal to ___, so ___ and ___ are factors of ___.”",
    tier2="Concrete first: build arrays with real counters, then draw them, then write the pair.",
    watch="Students who confuse factor and multiple. Response: “A factor goes into the number: 2 rows of 3 make 6.”",
    tools=[AR(2, 3), AR(1, 6)])

NOTES = {
    "prereq": [
        dict(intro="In this problem we multiply 3 by 6.", point="3 groups of 6 is 18: count in 6s 3 times.",
             steps=["Count in 6s: 6, 12, 18.", "Write 18."], ell="Frame: “3 groups of 6 is ___.”",
             tier2="Multiplication chart: read down the 6 column to row 3.", watch="Writing 9 (adding). Response: “3 groups of 6, not 3 add 6.”",
             tools=[MC(6, 3)]),
        dict(intro="In this problem we write a multiplication from an array.", point="2 rows of 5 counters: 2 × 5 = 10.",
             steps=["Count the rows: 2.", "Count in 1 row: 5.", "Write 2 × 5 = 10."],
             ell="Frame: “___ rows of ___ are equal to ___.”", tier2="Run a finger along each row.",
             watch="Writing 2 × 10. Response: “How many in 1 row?”", tools=[AR(2, 5)],
             stuck="Gate: build arrays with counters if this is not secure."),
        dict(intro="In this problem we divide 24 by 4.", point="× and ÷ are linked: 4 × 6 = 24, so 24 ÷ 4 = 6.",
             steps=["Think: 4 × ___ = 24.", "4 × 6 = 24.", "So 24 ÷ 4 = 6."],
             ell="Frame: “4 × ___ = 24, so 24 ÷ 4 = ___.”", tier2="Multiplication chart: down the 4 column to 24.",
             watch="Writing 20 or 28. Response: “How many groups of 4 make 24?”", tools=[MC(4, 6), EG(4, 6)]),
    ],
    "ido": [
        dict(intro="In this problem we find the factors of 6 from 2 arrays.",
             point="1 row of 6 gives the pair 1 and 6; 2 rows of 3 gives the pair 2 and 3. So the factors of 6 are 1, 2, 3 and 6.",
             steps=["1 row of 6: 1 × 6 = 6.", "2 rows of 3: 2 × 3 = 6.", "List each number once, in order: 1, 2, 3, 6."],
             say="“2 rows of 3 are equal to 6, so 2 and 3 are factors of 6.”", student="“1 and 6 are a factor pair of 6.”",
             ell="Point to the rows, then the columns, then say the pair.", tier2="Build both arrays with 6 real counters.",
             watch="Listing 6 twice or missing 1. Response: “1 row of 6 counts too: 1 is a factor.”", tools=[AR(1, 6), AR(2, 3)]),
        dict(intro="In this problem we find all the factor pairs of 24 in order.",
             point="Try 1, 2, 3, 4, 5 in order. 5 rows leave counters over, so 5 is not a factor. Next is 6, but 4 × 6 is found: stop.",
             steps=["1 row of 24: 1 × 24.", "2 rows of 12: 2 × 12.", "3 rows of 8: 3 × 8.", "4 rows of 6: 4 × 6.", "5 rows: 4 left over. 6 is found: stop."],
             say="“Have we gone in order? What comes next?”", student="“5 is not a factor of 24 because 4 are left over.”",
             ell="Frame: “___ rows of ___ are equal to 24.”", tier2="24 counters: move them into 1, 2, 3, 4 rows.",
             watch="Writing 5 × 5 = 24. Response: “5 rows of 5 is 25. Not 24.”", tools=[CNT(24), AR(4, 6), MC(24)]),
        dict(intro="In this problem we read the factor rainbow for 18.",
             point="Each arc joins a factor pair: 1 and 18, 2 and 9, 3 and 6. 3 pairs make 6 factors.",
             steps=["Count the arcs: 3 factor pairs.", "Count the numbers: 6 factors.", "Check: 2 × 9 = 18."],
             say="“Each arc joins 2 factors that multiply to 18.”", student="“18 has 3 factor pairs and 6 factors.”",
             ell="Pre-teach “pair” = 2 together. Trace each arc with a finger.", tier2="Build 3 rows of 6 to check one arc.",
             watch="Saying 6 pairs. Response: “A pair is 2 numbers. Count the arcs.”", tools=[AR(3, 6), AR(2, 9)]),
    ],
    "wedo": [
        dict(intro="In this problem we write the factor pairs of 10 from arrays.", point="1 row of 10 and 2 rows of 5: the pairs are 1 × 10 and 2 × 5.",
             steps=["Read the first array: 1 × 10.", "Read the second array: 2 × 5.", "Write both pairs."],
             ell="Partners: A says the rows, B says the columns.", tier2="10 real counters.",
             watch="Adding 5 × 2 as a new pair. Response: “Turn the array. Same pair.”", tools=[AR(1, 10), AR(2, 5)]),
        dict(intro="In this problem we complete the factor rainbow for 28.", point="Go in order: 1 × 28, 2 × 14, 4 × 7. 3, 5 and 6 leave counters over.",
             steps=["1 and 28 are given.", "2 × 14 = 28: write 14.", "3? No. 4 × 7 = 28: write 4 and 7."],
             say="“Which number joins 2 to make 28?”", student="“2 and 14 are a factor pair of 28.”",
             ell="Frame: “___ × ___ = 28.”", tier2="Multiplication chart: find 28 in the 4 and 7 columns.",
             watch="Writing 3 in a box. Response: “3 rows of 9 is 27. Is 3 a factor?”", tools=[AR(4, 7), MC(7, 4)]),
        dict(intro="In this problem we check if 3 is a factor of 20.", point="Rows of 3 make 18, then 2 are left over. So 3 is not a factor: false.",
             steps=["Count in 3s: 3, 6, ... 18, 21.", "20 is not in the count.", "Circle False."],
             student="“3 is not a factor of 20 because 2 are left over.”",
             ell="Thumbs up for true, thumbs down for false.", tier2="20 counters in rows of 3.",
             watch="Circling True. Response: “Make rows of 3. Any left over?”", tools=[CNT(20, 3), MC(3)]),
        dict(intro="In this problem we explain why 2 and a half is not a factor of 5.", point="Factors are whole numbers: an array cannot have half a counter in a row.",
             steps=["Is 2 and a half a whole number? No.", "Circle No.", "Explain: factors are whole numbers."],
             say="“Can you make an array with half a counter?”", student="“No, because factors are whole numbers.”",
             ell="Frame: “No, because ___.”", tier2="Try to build 5 counters in 2 equal rows.",
             watch="Saying yes because 2 and a half × 2 = 5. Response: “Factors must be whole numbers.”", tools=[CNT(5)]),
    ],
    "youdo": [
        dict(intro="In this problem we write a factor pair from an array.", point="3 rows of 4 make 12: 3 and 4 are a factor pair.",
             steps=["Count the rows: 3.", "Count in 1 row: 4.", "Write 3 × 4 = 12."],
             tell="“Rows first, then how many in each row.”", ell="Frame: “3 rows of 4 are equal to 12.”",
             tier2="Run a finger along each row.", watch="Writing 3 × 12. Response: “How many in 1 row?”", tools=[AR(3, 4)]),
        dict(intro="In this problem we circle all the factors of 8.", point="1 × 8 and 2 × 4 make 8, so 1, 2, 4 and 8 are factors. 3 and 5 leave counters over.",
             steps=["Try each number: does it make equal rows of 8?", "Circle 1, 2, 4 and 8.", "Check: 3 and 5 leave counters over."],
             tell="“There is more than 1 answer. Circle all of them.”", ell="Pre-teach “all”.",
             tier2="8 real counters to build rows.", watch="Circling only 2 and 4. Response: “Is 1 row of 8 an array?”", tools=[CNT(8), MC(8)]),
        dict(intro="In this problem we find the missing number in 3 × ___ = 18.", point="3 rows of what make 18? Count in 3s to 18: 6 jumps.",
             steps=["Count in 3s: 3, 6, 9, 12, 15, 18.", "That is 6 counts.", "Write 6."],
             tell="“The box can be anywhere. Ask: 3 times what is 18?”", ell="Frame: “3 × ___ = 18.”",
             tier2="Multiplication chart: down the 3 column to 18.", watch="Writing 15 or 21. Response: “Check: 3 × your number. Is it 18?”", tools=[MC(3, 6), AR(3, 6)]),
        dict(intro="In this problem we find the number that is divided.", point="___ ÷ 7 = 10 means 10 groups of 7: 70. ___ ÷ 9 = 5 means 5 groups of 9: 45.",
             steps=["___ ÷ 7 = 10: think 10 × 7 = 70.", "___ ÷ 9 = 5: think 5 × 9 = 45.", "Check: 70 ÷ 7 = 10."],
             tell="“Use the inverse: multiply to find the whole.”", ell="Frame: “10 × 7 = ___, so ___ ÷ 7 = 10.”",
             tier2="Multiplication chart: the 9 column, row 5.", watch="Writing 17 or 3 (adding or subtracting). Response: “Multiply to find the whole.”", tools=[MC(9, 5), EG(10, 7)]),
        dict(intro="In this problem we find all the factor pairs of 15.", point="1 × 15 and 3 × 5. 2 and 4 leave counters over.",
             steps=["Start with 1: 1 × 15.", "Try 2: no. Try 3: 3 × 5.", "Try 4: no. 5 is found: stop.", "Write 3, 5 and 15 in the boxes."],
             tell="“Go in order: 1, 2, 3 ... Stop when the pairs repeat.”", ell="Frame: “___ and ___ are a factor pair of 15.”",
             tier2="15 counters: try rows of 2, 3, 4.", watch="Writing 2 in a box. Response: “2 rows of 7 is 14. Is 2 a factor?”", tools=[CNT(15), AR(3, 5)]),
        dict(intro="In this problem we find which number has the most factor pairs.", point="Each factor pair is one array. 14 has 2 pairs, 16 has 3 pairs, 21 has 2 pairs, so 16 has the most: the greatest number does not always have the most.",
             steps=["Pairs of 14: 1 × 14, 2 × 7.", "Pairs of 16: 1 × 16, 2 × 8, 4 × 4.", "Pairs of 21: 1 × 21, 3 × 7.", "Write 16."],
             tell="“Find the pairs for each number on the grid. Then compare.”", ell="Frame: “___ has ___ factor pairs.”",
             tier2="Do 14 first with counters, then 16.", watch="Choosing 21 (the greatest number). Response: “Count the pairs, not the size.”", tools=[AR(4, 4), AR(2, 8), AR(3, 7)]),
        dict(intro="In this problem 36 children stand in equal rows.", point="Each way to make equal rows is a factor pair of 36: 1 × 36, 2 × 18, 3 × 12, 4 × 9, 6 × 6.",
             steps=["Try 2 rows: 2 × 18 = 36.", "Try 3 rows: 3 × 12 = 36.", "Try 4 rows: 4 × 9 = 36.", "Write 3 ways."],
             tell="“Equal rows means no child left over.”", ell="Pre-teach “equal rows”. Frame: “___ rows of ___ children.”",
             tier2="Multiplication chart: find 36 in the columns.", watch="Writing 5 rows of 7. Response: “5 × 7 is 35. One child is left over.”",
             tools=[MC(36), AR(4, 9)], reveals="Uses factor pairs in a real problem."),
        dict(intro="In this problem we show that Ali is wrong.", point="7 is greater than 6, but 7 has 1 factor pair and 6 has 2. A greater number does not always have more pairs.",
             steps=["Pairs of 6: 1 × 6, 2 × 3. That is 2.", "Pairs of 7: 1 × 7. That is 1.", "Explain: 7 is greater but has fewer pairs."],
             tell="“One example is enough to show a claim is wrong.”", ell="Frame: “Ali is wrong because ___.”",
             tier2="Build 6 and 7 with counters: try 2 rows of each.", watch="Agreeing with Ali. Response: “Find the pairs of 6 and of 7. Which has more?”",
             tools=[AR(2, 3), CNT(7)], reveals="Reasons with a counter-example."),
    ],
    "exit": [
        dict(intro="In this problem we find the missing numbers.", point="5 rows of what make 35? 5 × 7 = 35. ___ ÷ 4 = 8 is 8 groups of 4: 32. × and ÷ undo each other.",
             steps=["5 × what is 35? 7.", "8 groups of 4 is 32."], ell="Frame: “5 × ___ = 35.”", tier2="Allow a multiplication chart.",
             watch="Writing 2 for ___ ÷ 4 = 8. Note it.", reveals="Finds the unknown in any place.", tools=[MC(5, 7), EG(8, 4)]),
        dict(intro="In this problem we complete the factor rainbow for 20.", point="In order: 1 × 20, 2 × 10, 4 × 5. 3 leaves counters over, so the boxes are 2, 4, 5 and 10.",
             steps=["Try 2, 3, 4 in order.", "Write each pair on its arc."],
             ell="Read the problem aloud once.", tier2="Allow counters; no adult prompting.",
             watch="Missing 4 × 5. Note who does not go in order.", reveals="Finds all pairs in order.", tools=[CNT(20), MC(20)]),
    ],
}
# Visual / concrete support card for every problem (26 Nov).
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
RB = lambda n, pairs: S([f"Take {n} counters.", "Try 1 row, 2 rows, 3 rows ... in order.", "Keep each way with none left over."],
                        [f"Draw each array on squared paper.", f"Write the factors of {n} in order on a line.", "Join each pair with an arc."],
                        f"“Each array with none left over is a factor pair of {n}.”", "Stop when a pair comes back turned around.", [AR(a, b) for a, b in pairs][:3])
SUP = {
    "prereq": [
        S(["Make 3 groups of 6 counters.", "Count in 6s: 6, 12, 18."], ["Draw 3 rows of 6 dots."], "“3 groups of 6 is 18.”", "Double 3 × 3 = 9.", [AR(3, 6)]),
        S(["Build 2 rows of 5 counters.", "Count in 5s: 5, 10."], ["Ring each row of 5."], "“2 rows of 5 are equal to 10.”", "Count the counters 1 by 1 to check.", [AR(2, 5)]),
        S(["Share 24 counters into 4 rows.", "Count 1 row: 6."], ["Draw 4 rows. Put dots in turn until you have 24."], "“4 × 6 = 24, so 24 ÷ 4 = 6.”", "Count in 4s to 24.", [EG(4, 6)]),
    ],
    "ido": [RB(6, [(1, 6), (2, 3)]),
            S(["Take 24 counters.", "Make 1, 2, 3, 4 rows. Then try 5: 4 left over.", "6 rows is 4 × 6 turned: stop."], ["Draw 1 × 24, 2 × 12, 3 × 8, 4 × 6 arrays on squared paper."],
              "“Go in order. When a pair comes back, we have them all.”", "Use the multiplication chart: find 24.", [AR(2, 12), AR(3, 8), AR(4, 6)]),
            RB(18, [(1, 18), (2, 9), (3, 6)])],
    "wedo": [RB(10, [(1, 10), (2, 5)]), RB(28, [(1, 28), (2, 14), (4, 7)]),
             S(["Take 20 counters.", "Make rows of 3.", "2 are left over."], ["Count in 3s on a number line: 18, 21.", "20 is not on it."], "“Left over means not a factor.”",
               "Try rows of 4 too: none left over.", [CNT(20, 3)]),
             S(["Take 5 counters.", "Try 2 equal rows: one is left over.", "You would need half a counter."], ["Draw 5 dots in 2 rows: 3 and 2.", "The rows are not equal."],
               "“Factors are whole numbers. We cannot use half a counter.”", "Try 5 in 1 row and 5 rows: those work.", [CNT(5)])],
    "youdo": [RB(12, [(3, 4)]),
              S(["Take 8 counters.", "Try 1, 2, 3, 4, 5 and 8 rows.", "Circle the ones with none left over."], ["Draw 1 × 8 and 2 × 4 arrays."], "“1, 2, 4 and 8 make equal rows.”",
                "Check 3: 2 left over.", [AR(2, 4), CNT(8)]),
              S(["Make 3 rows of counters until you have 18.", "Count 1 row: 6."], ["Count in 3s on a number line to 18.", "Count the jumps: 6."], "“3 times what is 18?”",
                "Use the 3s column of the chart.", [AR(3, 6), MC(3, 6)]),
              S(["Make 10 groups of 7 counters: 70.", "Make 5 groups of 9: 45."], ["Draw 10 bars of 7.", "Draw 5 bars of 9."], "“The missing number is the whole. Multiply to find it.”",
                "Use 10 × 7 first.", [EG(10, 7), EG(5, 9)]),
              RB(15, [(1, 15), (3, 5)]),
              S(["Take 14, then 16, then 21 counters.", "Make every array with none left over.", "Count the arrays for each."], ["Draw each array on squared paper.", "Write the pairs in a list for each number."],
                "“Count the pairs, not the size of the number.”", "Do 14 first.", [AR(2, 7), AR(4, 4), AR(3, 7)]),
              S(["Use 36 counters as children.", "Make 2 rows, 3 rows, 4 rows ...", "Write each way with no one left over."], ["Draw 3 arrays on squared paper: 2 × 18, 3 × 12, 4 × 9."],
                "“Equal rows with no one left over is a factor pair of 36.”", "Start with 6 rows of 6.", [AR(4, 9), AR(6, 6)]),
              S(["Take 6 counters: make 1 row and 2 rows of 3.", "Take 7 counters: try 2 rows, 3 rows: always left over."], ["Draw the arrays for 6 and for 7.", "Count the pairs: 2 and 1."],
                "“7 is greater, but it has fewer pairs. One example shows Ali is wrong.”", "Try 10 and 11 too.", [AR(2, 3), CNT(7)])],
    "exit": [S(["Make 5 rows of counters until you have 35.", "Make 8 groups of 4: count 32."], ["Draw 8 bars of 4."], "“Use the inverse: × and ÷ undo each other.”",
               "Exit ticket: support only after the student tries alone.", [MC(5, 7), EG(8, 4)]),
             S(["Take 20 counters.", "Try 1, 2, 3, 4 rows in order."], ["Draw the arrays of 20: 1 × 20, 2 × 10, 4 × 5."], "“Go in order. Stop when the pairs come back.”",
               "Exit ticket: support only after the student tries alone.", [AR(2, 10), AR(4, 5)])],
}
for sec, lst in SUP.items():
    assert len(lst) == len(NOTES[sec]), sec
    for n_, s_ in zip(NOTES[sec], lst):
        n_["support"] = s_
for sec, lst in NOTES.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, g in zip(L[sec], lst):
        p["guide"] = gd(**g)
L["warm"] = [dict(low={k: w[k] for k in ("q", "a", "slide")}, high={k: w[k] for k in ("q", "a", "slide")}) for w in L["warm4"]]
L["warm_domains"] = [w["strand"] for w in L["warm4"]]
fwfinish(L)

L["warm4_guides"] = [
    gd(intro="In this box we subtract.", steps=["Write 90 − 36 in columns.", "Ones: 0 − 6? Exchange 1 ten for 10 ones.", "10 − 6 = 4.", "8 tens − 3 tens = 5 tens: 54."],
       point="There are no ones in 90, so we exchange 1 ten for 10 ones.", ell="Frame: “90 − 36 = ___.”", tier2="Give base 10: 9 tens.",
       watch="Writing 66 (6 − 0). Response: “Top number first: 0 − 6. Exchange a ten.”",
       tools=[{"k": "column", "op": "-", "a": 90, "b": 36}, {"k": "numberline", "from": 50, "to": 90, "step": 2, "jumps": [[90, 60, "−30"], [60, 54, "−6"]]}],
       support=S(["Make 90 with 9 tens.", "Exchange 1 ten for 10 ones.", "Take away 3 tens and 6 ones.", "Count: 54."], ["Draw a number line.", "Jump back 30 to 60.", "Jump back 6 to 54."],
                 "“90 − 30 = 60, then 60 − 6 = 54.”", "Count on from 36 to 90 instead.", [{"k": "column", "op": "-", "a": 90, "b": 36}])),
    gd(intro="In this box we name the shaded fraction.", steps=["Count all the equal parts: 5.", "Count the shaded parts: 2.", "Circle 2 over 5."],
       point="The bottom number is how many equal parts; the top is how many are shaded: 2 fifths.", ell="Frame: “2 out of 5 parts are shaded.”", tier2="Give a fraction bar of 5 parts.",
       watch="Circling 2 over 3 (shaded over not shaded). Response: “Count ALL the parts for the bottom.”", tools=[{"k": "fractionbar", "den": 5, "shaded": 2}],
       support=S(["Fold a strip into 5 equal parts.", "Color 2."], ["Draw a bar of 5 parts. Shade 2."], "“All the parts below, shaded parts on top.”", "Count the parts with a finger.",
                 [{"k": "fractionbar", "den": 5, "shaded": 2}])),
    gd(intro="In this box we tell the time.", steps=["The long hand is on 3: 15 minutes.", "The short hand is just past 9.", "Write 9:15."],
       point="The long hand on 3 is 15 minutes past, so the short hand has just passed 9.", ell="Frame: “It is ___.”", tier2="Give a geared clock.",
       watch="Writing 3:45 (swaps the hands). Response: “The short hand shows the hour.”", tools=[{"k": "clock", "time": "9:15"}],
       support=S(["Set a geared clock to 9:00.", "Turn the long hand to 3: count 5, 10, 15."], ["Color the short hand blue and the long hand red."],
                 "“Count the minutes in 5s to the long hand.”", "Do 9:00 first.", [{"k": "clock", "time": "9:15"}])),
    gd(intro="In this box we write a 3-digit number.", steps=["3 hundreds: write 3.", "0 tens: write 0.", "6 ones: write 6. 306."],
       point="A 0 holds the tens place, so each digit stays in its place.", ell="Frame: “The number is ___.”", tier2="Give a place value chart.",
       watch="Writing 36 (no 0). Response: “There are 0 tens. Write a 0 to hold the place.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 306}],
       support=S(["Put 3 hundreds and 6 ones in a place value chart.", "The tens column is empty: write 0."], ["Draw the chart. Write a digit in each column."],
                 "“Every place needs a digit. Empty is 0.”", "Do 3 hundreds, 4 tens, 6 ones first: 346.", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 306}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 90, "b": 36, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 90, "b": 36}, {"k": "numberline", "from": 50, "to": 90, "step": 2, "jumps": [[90, 60, "−30"], [60, 54, "−6"]]}],
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5", "show": "?"}]}],
        [{"k": "clock", "time": "9:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 306}, {"k": "base10", "a": 306, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 306, "split": True}],
    ],
    "prereq": [
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 18}, {"k": "multchart", "col": 6, "hit": [3, 6]}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 10}, {"k": "multchart", "col": 5, "hit": [2, 5]}],
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [6, 4]}, {"k": "countingstick", "step": 4, "ask": [6]}],
    ],
    "ido": [
        [{"k": "array", "rows": 1, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 6}, {"k": "multchart", "col": 6, "hit": [1, 6]}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 24}, {"k": "multchart", "col": 24}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 18}, {"k": "multchart", "col": 6, "hit": [3, 6]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 1, "cols": 10, "showTotal": True}, {"k": "factorpairs", "n": 10}, {"k": "multchart", "col": 10, "hit": [1, 10]}],
        [{"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 28}, {"k": "multchart", "col": 7, "hit": [4, 7]}],
        [{"k": "factorpairs", "n": 20}, {"k": "multchart", "col": 3}, {"k": "countingstick", "step": 3}],
        [{"k": "array", "rows": 1, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 5}, {"k": "counters", "n": 5, "color": "red"}],
    ],
    "youdo": [
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "factorpairs", "n": 12}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "factorpairs", "n": 8}, {"k": "multchart", "col": 8}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 18}, {"k": "multchart", "col": 3, "hit": [6, 3]}],
        [{"k": "array", "rows": 5, "cols": 9, "showTotal": True}, {"k": "multchart", "col": 9, "hit": [5, 9]}, {"k": "countingstick", "step": 9, "ask": [5]}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 15}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "factorpairs", "n": 16}, {"k": "multchart", "col": 4, "hit": [4, 4]}],
        [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "factorpairs", "n": 36}, {"k": "multchart", "col": 36}],
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "factorpairs", "n": 6}, {"k": "multchart", "col": 3, "hit": [2, 3]}],
    ],
    "exit": [
        [{"k": "array", "rows": 7, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [7, 5]}, {"k": "countingstick", "step": 5, "ask": [7]}],
        [{"k": "array", "rows": 2, "cols": 10, "showTotal": True}, {"k": "factorpairs", "n": 20}, {"k": "multchart", "col": 20}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "column", "op": "-", "a": 90, "b": 36}, {"k": "numberline", "from": 50, "to": 90, "step": 2, "jumps": [[90, 60, "−30"], [60, 54, "−6"]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "fractionbar", "den": 5, "shaded": 2}),
        ({"k": "clock", "time": "9:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 306}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 306}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "factorpairs", "n": 10}),
        ({"k": "equalgroups", "groups": 4, "each": 6, "total": 24}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "array", "rows": 1, "cols": 6, "showTotal": True}, {"k": "array", "rows": 1, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 24, "color": "red"}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 18, "showTotal": True}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "array", "rows": 1, "cols": 10, "showTotal": True}, {"k": "array", "rows": 1, "cols": 10, "showTotal": True}),
        ({"k": "array", "rows": 1, "cols": 28, "showTotal": True}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}),
        ({"k": "counters", "n": 20, "color": "red", "rows": 3}, {"k": "factorpairs", "n": 20}),
        ({"k": "counters", "n": 5, "color": "red"}, {"k": "array", "rows": 1, "cols": 5, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "counters", "n": 8, "color": "red"}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 18}),
        ({"k": "equalgroups", "groups": 10, "each": 7, "total": 70}, {"k": "barmodel", "mode": "group", "total": 70, "groups": 10, "each": 7}),
        ({"k": "counters", "n": 15, "color": "red"}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
        ({"k": "counters", "n": 7, "color": "red"}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
    ],
    "exit": [
        ({"k": "array", "rows": 7, "cols": 5, "showTotal": True}, {"k": "barmodel", "mode": "group", "total": 32, "groups": 8, "each": 4}),
        ({"k": "counters", "n": 20, "color": "red"}, {"k": "array", "rows": 2, "cols": 10, "showTotal": True}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
