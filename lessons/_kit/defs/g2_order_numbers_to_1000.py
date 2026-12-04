"""Grade 2 · Order numbers to 1,000.
Sources: WRM Y3 Autumn Block 1 (Place value) Step 13 teaching slides, worksheet, answers, true or false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). Order 3 or 4 numbers in ascending order (smallest to greatest) or
descending order (greatest to smallest): compare the hundreds first, then the tens, then the ones; a 2-digit number has
no hundreds, so it is smaller than any 3-digit number. Prices are in dirhams (G2: the small unit, “195 dirhams”).
Pictures are our own: place value counters in a Hundreds / Tens / Ones chart.
Test formats practised: multiple choice, "circle all that apply", True / False with "Explain", missing digit.
Year build yb65."""
from defs._yb65 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, SBOX
from defs._w07_g2 import pvc
from lessons import yes_no

PV = lambda n: {"k": "pvchart", "cols": ["H", "T", "O"], "digits": str(n)}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}
O3 = "{B}, {B}, {B}"
O4 = "{B}, {B}, {B}, {B}"


def chart(*nums, pad=56):
    """a H T O chart of place value counters, one row per number, the number written at the left of its row
    (the picture is widened on the left so the numbers are not cut off)."""
    import re
    s = pvc([(n // 100, n // 10 % 10, n % 10) for n in nums], sign="", labels=[str(n) for n in nums])
    for n in nums:   # move each number left, clear of the chart, and line them up on the right
        s = re.sub(rf'<text x="[0-9.]+"([^>]*)text-anchor="middle">{n}</text>', rf'<text x="26"\1text-anchor="end">{n}</text>', s, count=1)
    m = re.search(r'viewBox="([-0-9.]+) ([-0-9.]+) ([0-9.]+) ([0-9.]+)"', s)
    x, y, w, h = (float(v) for v in m.groups())
    s = s.replace(m.group(0), f'viewBox="{x - pad:g} {y:g} {w + pad:g} {h:g}"', 1)
    s = re.sub(r'(<svg[^>]*?)\bwidth="([0-9.]+)"', lambda k: f'{k.group(1)}width="{float(k.group(2)) + pad:g}"', s, count=1)
    return s


WARM4 = [
    calc("7 + 8 =", "15", "Addition facts", "fluency"),
    calc("4 × 5 =", "20", "5 times-table", "last week"),
    Wm(wq("A hexagon has how many sides?") + big("{B} sides"), "6 sides", "How many sides does a hexagon have?", "Shape", "last month"),
    calc("45 + 30 =", "75", "Add 2-digit numbers", "last term"),
]

L = dict(
    id="G2_Order_numbers_to_1000", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "numcards", "hundred"],
    grade="Grade 2",
    title="Order numbers to 1,000",
    ican="I can order numbers to 1,000 from smallest to greatest and greatest to smallest.",
    ccss="",
    wrm="WRM Year 3 · Autumn Block 1 · Step 13",
    prereq=[
        dict(q=big(f"476 {SBOX} 467") + '<p class="frame">Write &lt;, &gt; or =.</p>', a=">", slide="476 ___ 467: write <, > or ="),
        dict(q=f'Circle the greatest number.{choices([234, 432, 324])}', a="432", slide="Which is greatest: 234, 432 or 324?"),
        dict(q=big("538 has {B} hundreds."), a="5", slide="How many hundreds in 538?"),
    ],
    intro=dict(
        vocab=[("order", "put numbers in a line by size"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
        svg=chart(241, 315, 216),
        rule="Compare the hundreds first: 2, 3, 2. 315 is greatest. 241 and 216 both have 2 hundreds: compare the tens. 216 is smallest. Ascending: 216, 241, 315.",
        stem="___ is the smallest because ___. In order: ___, ___, ___.",
    ),
    ido=[
        dict(prompt="Order from smallest to greatest.", svg=chart(241, 315, 216), work=fr(O3), a="216, 241, 315",
             notes="Hundreds first: 315 has 3 hundreds, the most. 241 and 216 have 2: tens 4 and 1. 216 is smallest."),
        dict(prompt="Order from smallest to greatest.", work=choices([435, 348, 438, 84]) + fr(O4), a="84, 348, 435, 438",
             notes="84 has no hundreds: it is the smallest. 348 has 3 hundreds. 435 and 438: same hundreds and tens, ones 5 and 8."),
        dict(prompt="Order from greatest to smallest.", svg=chart(762, 726, 627), work=fr(O3), a="762, 726, 627",
             notes="Descending: greatest first. 627 has 6 hundreds, the least. 762 and 726: tens 6 and 2, so 762 first."),
    ],
    wedo=[
        dict(prompt="Order from smallest to greatest.", work=choices([509, 590, 95]) + fr(O3), a="95, 509, 590"),
        dict(prompt="Order the bags from heaviest to lightest.", work=choices(["450 g", "405 g", "540 g"]) + fr("{B} g, {B} g, {B} g"),
             a="540 g, 450 g, 405 g"),
        dict(prompt="Tiny says: “84 is the greatest. 8 is the biggest digit.” Is Tiny right? Circle Yes or No.", work=choices([435, 84, 348]) + yes_no(),
             a="No. 84 has no hundreds. 435 is the greatest."),
        dict(prompt="Which list is in ascending order? Circle it.", work=mc(["123, 132, 213", "312, 231, 123", "132, 123, 213"]),
             a="a) 123, 132, 213"),
    ],
    youdo=[
        dict(stars=1, prompt="Order from smallest to greatest.", svg=chart(152, 125, 215), work=fr(O3), a="125, 152, 215"),
        dict(stars=1, prompt="Order from smallest to greatest.", work=choices([670, 760, 607]) + fr(O3), a="607, 670, 760"),
        dict(stars=1, prompt="Order from greatest to smallest.", work=choices([384, 438, 348]) + fr(O3), a="438, 384, 348"),
        dict(stars=2, prompt="Order from smallest to greatest.", work=choices([516, 165, 561, 156]) + fr(O4), a="156, 165, 516, 561"),
        dict(stars=2, prompt="Order the prices from most to least.", work=choices(["250 dirhams", "205 dirhams", "520 dirhams"]) + fr(O3 + " dirhams"),
             a="520, 250, 205 dirhams"),
        dict(stars=2, prompt="Circle all the numbers greater than 450.", work=choices([405, 504, 499, 450, 540]), a="504, 499 and 540"),
        dict(stars=3, prompt="The numbers are in ascending order. Write the missing digit.", work=big(f"325, 3{SBOX}5, 345"), a="3 (335)"),
        dict(stars=3, prompt="Order from smallest to greatest.", work=choices([909, 99, 990, 900]) + fr(O4),
             a="99, 900, 909, 990. 99 has no hundreds; then compare the tens."),
    ],
    exit=[
        dict(wide=True, prompt="Order from smallest to greatest.", work=choices([412, 718, 429, 405]) + fr(O4), a="405, 412, 429, 718"),
        dict(wide=True, prompt="Order the prices from most to least.", work=choices(["195 dirhams", "179 dirhams", "279 dirhams", "199 dirhams"]) + fr(O4),
             a="279, 199, 195, 179 dirhams"),
    ],
)
L["student_intro"] = "In this lesson we will order numbers to 1,000. We compare the hundreds first, then the tens, then the ones."
finish_warm(L, WARM4, "Count on from 7 for box 1; use a multiplication chart for box 2; give a paper hexagon for box 3; use base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 13 · Order numbers to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/19OKNVZC5rF8PRIBaRZgGWqgzj_g_yGq0/view"
L["guide"] = guide(
    one="We order numbers by comparing place value from the greatest column: “___ is the smallest because ___ hundreds is less than ___ hundreds.”",
    dnm="compare the HUNDREDS first, not the first digit you see: 84 has no hundreds, so it is smaller than 348. Ascending = smallest first; descending = greatest first.",
    model="Place value counters in a Hundreds / Tens / Ones chart, numbers written in one column so the places line up.",
    avoid="“Look at the first digit only”; ordering by the biggest digit.",
    strands=["addition facts (fluency)", "5 times-table (last week)", "shape (last month)", "add 2-digit numbers (last term)"],
    checks=["476 &gt; 467.", "432 is the greatest.", "538 has 5 hundreds."],
    gate="if children cannot compare 2 numbers by place value, stay there. Build both in a place value chart and compare the hundreds.",
    vocab=[("order", "put numbers in a line by size"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
    words=["“Which column do we look at first?”", "“Which has the fewest hundreds?”", "“The hundreds are the same. What next?”", "“Ascending or descending?”"],
    routine="Line the numbers up in a chart, compare hundreds, then tens, then ones, find the smallest (or greatest) first, cross it off, repeat.",
    route=["Recap: compare 2 numbers from the hundreds.", "Order 3 numbers smallest first: ascending.", "Order 3 numbers greatest first: descending.",
           "Find the smallest first, cross it off, then the next.", "Mix in a 2-digit number and measures (g, dirhams).", "Then missing digits in an ordered list."],
    ido_watch=["<b>Puts 84 last (looks at the 8):</b> “How many hundreds does 84 have?”", "<b>Orders the wrong way:</b> “Ascending: smallest first.”"],
    talk="Partner A says which number is smallest and why. Partner B crosses it off and finds the next.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Build 84 and 435. Which has more hundreds?”", "<b>Heaviest last:</b> “Heaviest to lightest: greatest first.”"],
    stuck="Write the numbers in a H T O chart, one under the other, and compare one column at a time.",
    indep="Check every child's first ★ problem within 2 minutes. Read each question aloud. Cross off each number as you use it.",
    skip="Protect: order 3 numbers ascending with a chart. Leave 4 numbers with 2-digit values and missing digits (★★★) until secure.",
    exits=["405, 412, 429, 718.", "279, 199, 195, 179 dirhams."],
    show="Show 435, 348, 438, 84. “Tiny says 84 is the greatest. How do you know who is right?”",
    stems="“___ is the smallest because ___.” “___ hundreds is less than ___ hundreds.” “In order: ___, ___, ___.”",
    support="Place value counters, H T O charts, number cards, base 10.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: order, ascending and descending.",
                      point="Hundreds are worth the most, so we compare them first. 315 has 3 hundreds and the others have 2, so 315 is greatest. 241 and 216 tie on hundreds, so the tens decide.",
                      ell="Point up a staircase for ascending, down for descending. Students echo the words.",
                      student="“216 is the smallest because it has 1 ten.” Choral, partner, alone.",
                      tier2="Build each number with place value counters. Line up the rows and compare the hundreds column.",
                      watch="Children who compare the ones first. Response: “Start with the hundreds.”")

attach(L, {
    "prereq": [
        N("In this problem we compare 2 numbers.", "Same hundreds (4), tens 7 and 6: 476 is greater.", ["Hundreds: 4 and 4.", "Tens: 7 and 6.", "Write &gt;."],
          "Frame: “476 is greater than 467.”", "Place value chart.", "Writing &lt;. Response: “Open side to the greater number.”", tools=[PV(476)]),
        N("In this problem we find the greatest.", "432 has 4 hundreds, the most.", ["Compare the hundreds.", "Circle 432."], "Frame: “432 is the greatest.”",
          "Place value chart.", "Circling 324. Response: “Hundreds first.”", tools=[PV(432)]),
        N("In this problem we read the hundreds.", "538: 5 hundreds, 3 tens, 8 ones.", ["Find the hundreds digit: 5."], "Frame: “538 has 5 hundreds.”",
          "Place value chart.", "Writing 500 or 8. Response: “How many hundreds?”", tools=[PV(538)]),
    ],
    "ido": [
        N("In this problem we order 3 numbers.", "315 has the most hundreds. 241 and 216: tens 4 and 1, so 216 is smallest.", ["Hundreds: 315 is greatest.", "Tens: 216 is less than 241.", "216, 241, 315."],
          "Frame: “216 is the smallest because it has 1 ten.”", "Place value counters.", "Ordering by the ones. Response: “Hundreds first.”",
          say="“Which column do we look at first?”", tools=[PV(216)]),
        N("In this problem 1 number has no hundreds.", "84 has no hundreds: smallest. Then 348, then 435 and 438 (ones 5 and 8).", ["84 is smallest.", "348.", "435, then 438."],
          "Frame: “84 is smallest because it has 0 hundreds.”", "Write the numbers in a H T O chart.", "Putting 84 last. Response: “How many hundreds?”",
          tools=[NL(0, 500, 100)]),
        N("In this problem we order greatest first.", "Descending: 762 and 726 have 7 hundreds; tens 6 and 2, so 762 first. 627 has 6 hundreds: last.",
          ["Hundreds: 762 and 726 have 7; 627 has 6.", "Tens: 762 before 726.", "762, 726, 627."], "Frame: “762 is the greatest.”",
          "Place value counters.", "Writing smallest first. Response: “Descending: greatest first.”", tools=[PV(762)]),
    ],
    "wedo": [
        N("In this problem 1 number has 2 digits.", "95 has no hundreds: smallest. 509 and 590: tens 0 and 9.", ["95 first.", "509, then 590."],
          "Frame: “95 is smallest.”", "H T O chart.", "Putting 95 last. Response: “How many hundreds?”", tools=[NL(0, 600, 100)]),
        N("In this problem we order masses.", "Heaviest first: 540 g (5 hundreds), then 450 g, then 405 g.", ["Hundreds: 540 first.", "450 and 405: tens 5 and 0."],
          "Frame: “540 g is the heaviest.”", "H T O chart.", "Lightest first. Response: “Heaviest to lightest: greatest first.”", tools=[PV(540)]),
        N("In this problem we check Tiny.", "84 has no hundreds, so it is the smallest. 435 is the greatest.", ["How many hundreds in 84? 0.", "Circle No."],
          "Frame: “84 is smallest because it has 0 hundreds.”", "Build 84 and 435.", "Circling Yes. Response: “Compare the hundreds, not the biggest digit.”",
          tools=[PV(84)]),
        N("In this problem we spot ascending order.", "a) gets bigger each time: 123, 132, 213.", ["Check each list.", "Smallest to greatest?", "Circle a)."],
          "Frame: “Ascending means smallest first.”", "Point up a staircase.", "Circling b). Response: “b) goes down: descending.”"),
    ],
    "youdo": [
        N("In this problem we order 3 numbers.", "215 has 2 hundreds. 125 and 152: tens 2 and 5.", ["215 is greatest.", "125, 152, 215."],
          "Frame: “125 is the smallest.”", "Place value counters.", "Ordering by the ones. Response: “Hundreds first.”", tell="“Hundreds first.”", tools=[PV(125)]),
        N("In this problem we order 3 numbers.", "607 (6 hundreds, 0 tens), 670, 760.", ["760 is greatest.", "607 before 670."], "Frame: “607 is the smallest.”",
          "H T O chart.", "Writing 670 first. Response: “Compare the tens: 0 or 7?”", tell="“Same hundreds? Look at the tens.”", tools=[PV(607)]),
        N("In this problem we order greatest first.", "438, then 384, then 348.", ["438 has 4 hundreds.", "384 before 348 (tens 8 and 4)."],
          "Frame: “438 is the greatest.”", "H T O chart.", "Smallest first. Response: “Greatest first.”", tell="“Greatest to smallest.”", tools=[PV(438)]),
        N("In this problem we order 4 numbers.", "156, 165 (1 hundred), then 516, 561 (5 hundreds).", ["Group by hundreds.", "Then the tens.", "156, 165, 516, 561."],
          "Frame: “156 is the smallest.”", "Write them in a H T O chart.", "Missing a number. Response: “Cross off each one.”", tell="“Cross off as you go.”"),
        N("In this problem we order prices.", "520 dirhams is the most, then 250, then 205.", ["Hundreds: 520.", "250 before 205."], "Frame: “520 dirhams is the most.”",
          "H T O chart.", "Least first. Response: “Most first.”", tell="“Most to least: greatest first.”", tools=[PV(520)]),
        N("In this problem we circle all greater than 450.", "504 and 540 have 5 hundreds. 499 has 4 hundreds and 9 tens: greater than 450.",
          ["Compare each with 450.", "Circle 504, 499, 540."], "Frame: “499 is greater than 450.”", "Number line 400 to 600.",
          "Circling 450. Response: “450 is equal, not greater.”", tell="“There may be more than 1.”", tools=[NL(400, 600, 10)]),
        N("In this problem we find a missing digit.", "The number is between 325 and 345, so its tens is 3: 335.", ["Same hundreds: 3.", "Tens between 2 and 4: 3."],
          "Frame: “The tens digit is 3.”", "Number line 320 to 350.", "Writing 5. Response: “It must be between 325 and 345.”",
          tell="“The middle number is between the others.”", reveals="Missing digit in an ordered list. Skip if overloaded.", tools=[NL(320, 350, 5)]),
        N("In this problem we order and explain.", "99 has no hundreds. 900, 909, 990: tens 0, 0, 9; then ones 0 and 9.", ["99 first.", "900, 909, 990."],
          "Frame: “99 is smallest because it has 0 hundreds.”", "H T O chart.", "Putting 99 last. Response: “How many hundreds?”",
          tell="“Explain with hundreds, tens, ones.”", reveals="Explains with place value."),
    ],
    "exit": [
        N("In this problem we order 4 numbers.", "405, 412, 429 (4 hundreds) then 718.", ["718 is greatest.", "Tens: 0, 1, 2."], "Read the question aloud.",
          "Read aloud; no prompting.", "Ordering by ones. Note it.", reveals="Orders ascending by place value."),
        N("In this problem we order prices.", "279, then 199, 195, 179.", ["279 has 2 hundreds.", "Then tens and ones."], "Read the question aloud.", "Read aloud.",
          "Least first. Note it.", reveals="Orders descending down to the ones."),
    ],
})


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


def _ord(nums, desc=False, unit=""):
    o = sorted(nums, reverse=desc)
    lo, hi = (min(nums) // 100) * 100, (max(nums) // 100 + 1) * 100
    word = "greatest" if desc else "smallest"
    return S([f"Build {', '.join(map(str, nums))} with place value counters, one row each on a H T O chart.",
              "Compare the hundreds counters first. Then the tens. Then the ones.",
              f"Take out the {word} row first, then the next: {', '.join(map(str, o))}{' ' + unit if unit else ''}."],
             [f"Number line {lo} to {hi}: mark each number.", f"Read the marks {'right to left' if desc else 'left to right'}: {', '.join(map(str, o))}."],
             "“Hundreds are worth the most, so they decide first. If they are the same, the tens decide.”",
             [{"k": "numberline", "from": lo, "to": hi, "step": 100 if hi - lo > 300 else 10, "labels": "ends" if hi - lo <= 300 else "all", "marks": list(nums)}]
             + [PV(n) for n in nums[:4]])


_add_support(L, {
    "prereq": [S(["Build 476 and 467 on a H T O chart.", "Hundreds: 4 and 4, the same. Tens: 7 and 6.", "476 has more tens, so it is greater."],
                 ["Number line 460 to 480: 476 is to the right of 467."], "“Same hundreds, so the tens decide.”", [PV(476), PV(467), NL(460, 480, 1)]),
               _ord([234, 432, 324], desc=True),
               S(["Build 538 with counters.", "Count the 100 counters: 5."], ["Draw 538 in a H T O chart: 5 | 3 | 8."], "“The first digit of 538 tells the hundreds.”", [PV(538)])],
    "ido": [_ord([241, 315, 216]), _ord([435, 348, 438, 84]), _ord([762, 726, 627], desc=True)],
    "wedo": [_ord([509, 590, 95]), _ord([450, 405, 540], desc=True, unit="g"),
             S(["Build 84 and 435 on a H T O chart.", "84 has 0 hundreds. 435 has 4 hundreds."], ["Number line 0 to 500: 84 is near 0, 435 is near 500."],
               "“A big digit in the tens is worth less than any hundreds.”", [PV(84), PV(435), NL(0, 500, 100)]),
             S(["Write each list on number cards.", "Check: does each number get bigger? Use a H T O chart."], ["Number line 100 to 300: mark 123, 132, 213. They go left to right."],
               "“Ascending means each number is greater than the one before.”", [{"k": "numcards", "from": 1, "to": 3}, NL(100, 300, 10)])],
    "youdo": [_ord([152, 125, 215]), _ord([670, 760, 607]), _ord([384, 438, 348], desc=True), _ord([516, 165, 561, 156]),
              _ord([250, 205, 520], desc=True, unit="dirhams"),
              S(["Build 450 on a chart. Build each number below it.", "More hundreds, or same hundreds and more tens: greater."],
                ["Number line 400 to 550: mark 450. Circle the numbers to its right."], "“Greater than 450 means to the right of 450. 450 itself is not greater.”",
                [NL(400, 550, 10), PV(450)]),
              S(["Number cards 325 and 345.", "Try 3_5 with tens 2, 3, 4. Only 335 fits between."], ["Number line 320 to 350: mark 325 and 345. 335 is in the middle."],
                "“The middle number must be between the other two.”", [NL(320, 350, 5)]),
              _ord([909, 99, 990, 900])],
    "exit": [_ord([412, 718, 429, 405]), _ord([195, 179, 279, 199], desc=True, unit="dirhams")],
})

L["warm4_guides"] = [
    gd(intro="In this box we add 7 + 8.", steps=["Make 10: 7 + 3 = 10.", "8 is 3 and 5.", "10 + 5 = 15."],
       point="Making 10 first is easy because we know 10 + 5.", ell="Frame: “7 plus 8 is ___.”", tier2="Use 2 ten frames.",
       watch="Writing 14. Response: “Count on from 8: 9, 10 …”", tools=[{"k": "tenframe", "count": 7, "frames": 2, "count2": 8}],
       support=S(["Put 7 counters on a ten frame and 8 on another.", "Move 3 to fill the first frame: 10 and 5."], ["Number line: from 7 jump 3 to 10, then 5 to 15."],
                 "“7 and 3 make 10. 5 more is 15.”", [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}])),
    gd(intro="In this box we multiply: 4 groups of 5.", steps=["Count in 5s 4 times.", "5, 10, 15, 20.", "Write 20."],
       point="4 × 5 is 4 equal groups of 5.", ell="Frame: “4 groups of 5 is ___.”", tier2="Show 5 fingers 4 times.", watch="Writing 9. Response: “× means groups of.”",
       tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
       support=S(["Make 4 towers of 5 cubes.", "Count in 5s: 20."], ["Draw 4 rows of 5 dots."], "“4 fives is 20.”", [{"k": "array", "rows": 4, "cols": 5}])),
    gd(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on 1 side.", "Count each side once: 6.", "Write 6."],
       point="A hexagon is a shape with 6 straight sides.", ell="Frame: “A hexagon has ___ sides.”", tier2="Give a paper hexagon.",
       watch="Counting a side twice. Response: “Mark each side as you count.”", tools=[{"k": "shapes2d", "shapes": ["hexagon"]}],
       support=S(["Hold a hexagon pattern block. Run a finger along each side.", "Count: 6."], ["Draw a hexagon. Tick each side as you count."], "“Hex means 6.”",
                 [{"k": "patternblocks", "pieces": ["hexagon"]}])),
    gd(intro="In this box we add 45 + 30.", steps=["30 is 3 tens.", "Count on in tens: 55, 65, 75.", "Write 75."],
       point="Adding tens changes only the tens digit: 4 tens + 3 tens = 7 tens.", ell="Frame: “45 and 3 tens is ___.”", tier2="Use base 10 rods.",
       watch="Writing 48. Response: “30 is 3 tens.”", tools=[{"k": "bundles", "tens": 4, "ones": 5}],
       support=S(["Build 45 with 4 rods and 5 cubes. Add 3 rods.", "Count: 75."], ["Number line from 45: 3 jumps of 10."], "“Only the tens change.”",
                 [{"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The place value chart first, then the number line, then number cards to order.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "frames": 2, "count2": 8}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 8], "answer": 15}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "shapes2d", "shapes": ["hexagon"]}, {"k": "patternblocks", "pieces": ["hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}, {"k": "base10", "a": 45, "b": 30, "op": "+"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "476"}, {"k": "numberline", "from": 460, "to": 480, "step": 1, "labels": "all"}, {"k": "base10", "a": 476, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "432"}, {"k": "numberline", "from": 200, "to": 500, "step": 10, "labels": "ends", "marks": [234, 432, 324]}, {"k": "base10", "a": 432, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "538"}, {"k": "base10", "a": 538, "op": "show"}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "216"}, {"k": "numberline", "from": 200, "to": 400, "step": 10, "labels": "ends", "marks": [241, 315, 216]}, {"k": "base10", "a": 216, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "435"}, {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}, {"k": "base10", "a": 435, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "762"}, {"k": "numberline", "from": 600, "to": 800, "step": 10, "labels": "ends", "marks": [762, 726, 627]}, {"k": "base10", "a": 762, "op": "show"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "509"}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "all"}, {"k": "base10", "a": 509, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "540"}, {"k": "numberline", "from": 400, "to": 600, "step": 10, "labels": "ends", "marks": [450, 405, 540]}, {"k": "base10", "a": 540, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "84"}, {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}, {"k": "base10", "a": 84, "op": "show"}],
        [{"k": "numberline", "from": 100, "to": 300, "step": 10, "labels": "all"}, {"k": "numcards", "from": 1, "to": 3}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "125"}, {"k": "numberline", "from": 100, "to": 300, "step": 10, "labels": "ends", "marks": [152, 125, 215]}, {"k": "base10", "a": 125, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "607"}, {"k": "numberline", "from": 600, "to": 800, "step": 10, "labels": "ends", "marks": [670, 760, 607]}, {"k": "base10", "a": 607, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "438"}, {"k": "numberline", "from": 300, "to": 500, "step": 10, "labels": "ends", "marks": [384, 438, 348]}, {"k": "base10", "a": 438, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "516"}, {"k": "numberline", "from": 100, "to": 600, "step": 100, "labels": "all", "marks": [516, 165, 561, 156]}, {"k": "base10", "a": 516, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "520"}, {"k": "numberline", "from": 200, "to": 600, "step": 100, "labels": "all", "marks": [250, 205, 520]}, {"k": "base10", "a": 520, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "450"}, {"k": "numberline", "from": 400, "to": 600, "step": 10, "labels": "all"}, {"k": "base10", "a": 450, "op": "show"}],
        [{"k": "numberline", "from": 320, "to": 350, "step": 5, "labels": "all"}, {"k": "countingstick", "step": 5, "from": 320}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "909"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [909, 99, 990, 900]}, {"k": "base10", "a": 909, "op": "show"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "412"}, {"k": "numberline", "from": 400, "to": 800, "step": 100, "labels": "all", "marks": [412, 718, 429, 405]}, {"k": "base10", "a": 412, "op": "show"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "195"}, {"k": "numberline", "from": 100, "to": 300, "step": 10, "labels": "ends", "marks": [195, 179, 279, 199]}, {"k": "base10", "a": 195, "op": "show"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "frames": 2, "count2": 8}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5}),
        ({"k": "shapes2d", "shapes": ["hexagon"]}, {"k": "patternblocks", "pieces": ["hexagon"]}),
        ([{"k": "base10", "a": 45, "b": 30, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 476, "op": "show"}, {"k": "pvchart", "digits": 476}], {"k": "numberline", "from": 460, "to": 480, "step": 1, "labels": "all"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "432"}, {"k": "numberline", "from": 200, "to": 500, "step": 10, "labels": "ends", "marks": [234, 432, 324]}),
        ([{"k": "base10", "a": 538, "op": "show"}, {"k": "pvchart", "digits": 538}], {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "538"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "216"}, {"k": "numberline", "from": 200, "to": 400, "step": 10, "labels": "ends", "marks": [241, 315, 216]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "435"}, {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "762"}, {"k": "numberline", "from": 600, "to": 800, "step": 10, "labels": "ends", "marks": [762, 726, 627]}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "509"}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "540"}, {"k": "numberline", "from": 400, "to": 600, "step": 10, "labels": "ends", "marks": [450, 405, 540]}),
        ([{"k": "base10", "a": 84, "op": "show"}, {"k": "bundles", "tens": 8, "ones": 4}], {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}),
        ({"k": "numcards", "from": 1, "to": 3}, {"k": "numberline", "from": 100, "to": 300, "step": 10, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "125"}, {"k": "numberline", "from": 100, "to": 300, "step": 10, "labels": "ends", "marks": [152, 125, 215]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "607"}, {"k": "numberline", "from": 600, "to": 800, "step": 10, "labels": "ends", "marks": [670, 760, 607]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "438"}, {"k": "numberline", "from": 300, "to": 500, "step": 10, "labels": "ends", "marks": [384, 438, 348]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "516"}, {"k": "numberline", "from": 100, "to": 600, "step": 100, "labels": "all", "marks": [516, 165, 561, 156]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "520"}, {"k": "numberline", "from": 200, "to": 600, "step": 100, "labels": "all", "marks": [250, 205, 520]}),
        ([{"k": "base10", "a": 450, "op": "show"}, {"k": "pvchart", "digits": 450}], {"k": "numberline", "from": 400, "to": 600, "step": 10, "labels": "all"}),
        ({"k": "numberline", "from": 320, "to": 350, "step": 5, "labels": "all"}, {"k": "numberline", "from": 320, "to": 350, "step": 5, "labels": "all"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "909"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [909, 99, 990, 900]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "412"}, {"k": "numberline", "from": 400, "to": 800, "step": 100, "labels": "all", "marks": [412, 718, 429, 405]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "195"}, {"k": "numberline", "from": 100, "to": 300, "step": 10, "labels": "ends", "marks": [195, 179, 279, 199]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 8 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 7, 'frames': 2, 'count2': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 sides (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shapes': ['hexagon']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 30 with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '476'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[234, 432, 324], answer=432, correct_when='Points to or taps 432: 432', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '432'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many hundreds on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '538'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [215, 216, 217], 'answer': 216, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [240, 241, 242], 'answer': 241, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [314, 315, 316], 'answer': 315, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 216, 241, 315', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '216'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [83, 84, 85], 'answer': 84, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [347, 348, 349], 'answer': 348, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [434, 435, 436], 'answer': 435, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [437, 438, 439], 'answer': 438, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 84, 348, 435, 438', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '435'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [761, 762, 763], 'answer': 762, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [725, 726, 727], 'answer': 726, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [626, 627, 628], 'answer': 627, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 762, 726, 627', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '762'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [94, 95, 96], 'answer': 95, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [508, 509, 510], 'answer': 509, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [589, 590, 591], 'answer': 590, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 95, 509, 590', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '509'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ g.', 'choices': [539, 540, 541], 'answer': 540, 'card': 'number'}, {'prompt': '___ g.', 'choices': [449, 450, 451], 'answer': 450, 'card': 'number'}, {'prompt': '___ g.', 'choices': [404, 405, 406], 'answer': 405, 'card': 'number'}], correct_when='Says 540 g, 450 g, 405 g (or holds up the number cards): 540 g, 450 g, 405 g', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '540'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 84 has no hundreds. 435 is the greatest.', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '84'}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['123, 132, 213', '312, 231, 123', '132, 123, 213'], answer='123, 132, 213', correct_when='Points to or taps 123, 132, 213: a) 123, 132, 213', tool={'k': 'numberline', 'from': 100, 'to': 300, 'step': 10, 'labels': 'all'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [124, 125, 126], 'answer': 125, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [151, 152, 153], 'answer': 152, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [214, 215, 216], 'answer': 215, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 125, 152, 215', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '125'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [606, 607, 608], 'answer': 607, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [669, 670, 671], 'answer': 670, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [759, 760, 761], 'answer': 760, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 607, 670, 760', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '607'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [437, 438, 439], 'answer': 438, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [383, 384, 385], 'answer': 384, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [347, 348, 349], 'answer': 348, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 438, 384, 348', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '438'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [155, 156, 157], 'answer': 156, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [164, 165, 166], 'answer': 165, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [515, 516, 517], 'answer': 516, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [560, 561, 562], 'answer': 561, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 156, 165, 516, 561', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '516'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [519, 520, 521], 'answer': 520, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [249, 250, 251], 'answer': 250, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [204, 205, 206], 'answer': 205, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 520, 250, 205 dirhams', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '520'}),
        dict(mode='tap', card='number', prompt='Point to all the numbers greater than 450.', choices=[405, 504, 499, 450, 540], answers=[504, 499, 540], correct_when='Points to 504, 499 and 540', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '450'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___ and ___.', correct_when='Says them (or holds up the digit cards): 3 (335)', tool={'k': 'numberline', 'from': 320, 'to': 350, 'step': 5, 'labels': 'all'}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___, then ___.', correct_when='Says it (or points while the adult says it): 99, 900, 909, 990. 99 has no hundreds; then compare the tens.', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '909'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [404, 405, 406], 'answer': 405, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [411, 412, 413], 'answer': 412, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [428, 429, 430], 'answer': 429, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [717, 718, 719], 'answer': 718, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 405, 412, 429, 718', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '412'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [278, 279, 280], 'answer': 279, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [198, 199, 200], 'answer': 199, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [194, 195, 196], 'answer': 195, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [178, 179, 180], 'answer': 179, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 279, 199, 195, 179 dirhams', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': '195'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the smallest number is placed; students order the other two
add_problem(L, "wedo", dict(prompt="Order from smallest to greatest.", svg=chart(431, 413, 341), work=fr("341, {B}, {B}"), a="341, 413, 431",
                            notes="Partly worked: the smallest number (341, 3 hundreds) is placed. Students order the other two."),
            dict(intro="In this problem we finish the order.", point="341 has the fewest hundreds, so it is first. 431 and 413 both have 4 hundreds: tens 3 and 1, so 413 comes next.",
                 steps=["Read the first number: 341 (3 hundreds).", "431 and 413: the same hundreds. Compare the tens: 3 and 1.", "Students write 413, then 431."],
                 say="“341 is first. Now 431 and 413. The hundreds are the same. Look at the tens.”", student="“341, 413, 431.”",
                 ell="Frame: “___ is smaller than ___.”", tier2="Build 431 and 413 with base 10.", watch="Writing 431, 413. Response: “Same hundreds. Which has fewer tens?”",
                 stuck="Reteach the prerequisite: compare 2 numbers by hundreds, then tens. Build both with base 10.", tools=[PV(413), PV(431)]),
            dict(concrete=["Build 431, 413 and 341 with base 10.", "Line them up: fewest flats first.", "Same flats: fewer rods first."], visual=["Write each in H T O. Ring the hundreds, then the tens."],
                 say="“Hundreds first, then tens.”", tools=[PV(341), PV(413), PV(431)]),
            best=[PV(413), {"k": "base10", "a": 413, "op": "show"}],
            tools=({"k": "base10", "a": 413, "op": "show"}, PV(431)),
            nopencil=dict(mode='point', prompt='Point to the numbers from smallest to greatest.', correct_when='Points to 341, then 413, then 431', tool=PV(413)),
            at=0)
# decision 7: 3 ★ "Order from smallest to greatest." in a row; "greatest to smallest" follows as ★★
move(L, "youdo", 3, 2)
set_stars(L["youdo"][2], 1); set_stars(L["youdo"][3], 2)
_H = "Reteach the prerequisite: compare 2 numbers by hundreds, then tens, then ones. Build both with base 10."
_Z = "Reteach the prerequisite: a 2-digit number has no hundreds. Build 84 and 348 side by side."
fill_teacher(L, {
    "prereq": [("“Which number is greater?”", _H), ("“Hundreds, tens, ones. Which is greater?”", _H), ("“Hundreds first.”", _H)],
    "ido": [(None, _H), ("“84 has no hundreds. It is the smallest.”", _Z), ("“Greatest first: which has the most hundreds?”", _H)],
    "wedo": [(None, None), ("“95 has no hundreds. Which is smallest?”", _Z), ("“Heaviest first. Which has the most hundreds?”", _H),
             ("“How many hundreds in 84?”", _Z), ("“Ascending means smallest first. Check each list.”", "Reteach the prerequisite: the word ascending. Climb a staircase of cubes: small to big.")],
    "youdo": [(None, _H), (None, _H), (None, _H), (None, _H), (None, _H), (None, _H), (None, "Reteach the prerequisite: count in 10s from 325 to 345."), (None, _Z)],
    "exit": [("“Read it yourself. Hundreds first.”", _H), ("“Read it yourself. Most first.”", _H)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Order from smallest to greatest." problems
