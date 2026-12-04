"""G4 · Compare and order numbers to 100,000.
Sources: WRM Y5 Autumn Block 1 (Place value) Step 10 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Line the numbers up in a place value chart and compare from the greatest column: the first column
where the digits are different decides. A number with more digits is greater (7,996 < 21,253). Record with <, > or =;
order ascending (smallest first) or descending (greatest first).
CCSS test type added (G4 NBT test Q4): write >, < or = for 5- and 6-digit numbers (726,189 and 725,189; 96,121 and
96,211), in You Do and Exit. Also practised: multiple choice, circle all that apply, True / False with Explain, missing
digit. Pictures are our own: place value charts with the deciding column in yellow, a number line. Year build yb77."""
from lessons import SBOX, lines
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvchart, nl, COLS5, COLS6)

C4 = ("Th", "H", "T", "O")
PV = lambda d, cols=COLS5: {"k": "pvchart", "cols": list(cols), "digits": str(d)}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}
CMP = lambda a, b: big(f"{a} {SBOX} {b}")
O4 = "{B}, {B}, {B}, {B}"

WARM4 = [
    calc("8 × 6 =", "48", "Times tables", "fluency"),
    Wm(big("1 kg = {B} g"), "1,000", "1 kg = ___ g", "Mass", "last term"),
    calc("700 − 250 =", "450", "Subtraction", "last term"),
    Wm(big("A rectangle has {B} right angles."), "4", "A rectangle has ___ right angles.", "Shape", "earlier grade"),
]

L = dict(
    id="G4_Compare_and_order_numbers_to_100000", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "numcards"],
    grade="Grade 4",
    title="Compare and order numbers to 100,000",
    ican="I can compare and order numbers to 100,000.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 10",
    prereq=[
        dict(q=CMP("3,562", "3,526") + fr("Write &lt;, &gt; or =."), a="&gt;", slide="3,562 ___ 3,526: write <, > or ="),
        dict(q=wq("Circle the greatest.", None) + choices(["4,012", "7,345", "3,562"]), a="7,345", slide="Greatest: 4,012, 7,345 or 3,562?"),
        dict(q=big("In 45,302 the 5 is worth {B}."), a="5,000", slide="In 45,302, what is the 5 worth?"),
    ],
    intro=dict(
        vocab=[("compare", "find which number is greater"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
        svg=pvchart([22566, 22421], cols=COLS5, hot="H", labels=["A", "B"]),
        rule="Line up the columns. Start at the greatest column. TTh: 2 and 2. Th: 2 and 2. H: 5 and 4. 5 hundreds is more, so 22,566 &gt; 22,421.",
        stem="The first column that is different is ___. ___ is greater than ___.",
    ),
    ido=[
        dict(wide=True, prompt="Compare. Write &lt;, &gt; or =.", svg=pvchart([22566, 22421], cols=COLS5, hot="H"), work=CMP("22,566", "22,421"), a="&gt;",
             notes="TTh the same, Th the same, H: 5 and 4. The hundreds decide: 22,566 is greater."),
        dict(wide=True, prompt="Compare. Write &lt;, &gt; or =.", svg=pvchart([7996, 21253], cols=COLS5, hot="TTh"), work=CMP("7,996", "21,253"), a="&lt;",
             notes="7,996 has no ten thousands. 21,253 has 2. More digits: greater. Do not look at the 7 first."),
        dict(wide=True, prompt="Order from smallest to greatest.", work=choices(["3,210", "2,302", "2,213", "321"]) + fr(O4), a="321, 2,213, 2,302, 3,210",
             notes="321 has no thousands: smallest. 2,302 and 2,213: same thousands, hundreds 3 and 2. 3,210 is greatest."),
    ],
    wedo=[
        dict(wide=True, prompt="Compare. Write &lt;, &gt; or =.", svg=pvchart([81227, 80999], cols=COLS5, hot="Th"), work=CMP("81,227", "80,999"), a="&gt;",
             notes="TTh the same. Th: 1 and 0. 81,227 is greater, even though 80,999 has more 9s."),
        dict(wide=True, prompt="Order from greatest to smallest.", work=choices(["11,022", "5,109", "99", "5,122"]) + fr(O4), a="11,022, 5,122, 5,109, 99",
             notes="Descending: greatest first. 11,022 has 5 digits. 5,122 and 5,109: tens 2 and 0."),
        dict(wide=True, prompt="Hamad says: “9,345 is greater than 34,975 because 9 is greater than 3.” Circle True or False. Explain.", work=TF + fr("because") + lines(1),
             a="False. 34,975 has 5 digits, 9,345 has 4. 34,975 is greater.",
             notes="Line them up: 34,975 has 3 ten thousands, 9,345 has 0. Compare columns, not first digits."),
        dict(wide=True, prompt="Which is greater? Circle it.", svg=nl(30000, 40000, 10, labels="ends", arrows=(30500, 38890), arrow_labels=("A", "B")),
             work=mc(["A: 30,500", "B: 38,890"]), a="b) B: 38,890", notes="On a number line, the number further right is greater."),
    ],
    youdo=[
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=CMP("45,312", "45,321"), a="&lt;"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=CMP("96,121", "96,211"), a="&lt;"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=CMP("726,189", "725,189"), a="&gt;"),
        dict(stars=2, wide=True, prompt="Order from smallest to greatest.", work=choices(["62,410", "6,241", "62,401", "64,210"]) + fr(O4),
             a="6,241, 62,401, 62,410, 64,210"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=CMP("4,000 + 10,000", "13,000"), a="&gt; (14,000 &gt; 13,000)"),
        dict(stars=2, prompt="Circle all the numbers greater than 50,500.", work=choices(["50,050", "55,000", "50,499", "51,000"]), a="55,000 and 51,000"),
        dict(stars=3, prompt="Write a digit to make it true.", work=big(f"6,473 &gt; 6,{SBOX}73"), a="0, 1, 2 or 3 (not 4 to 9)"),
        dict(stars=3, wide=True, prompt="“32,011 &gt; 31,520.” Circle True or False. Explain.", work=TF + fr("because") + lines(1), a="True. Same ten thousands; thousands 2 &gt; 1."),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=CMP("418,532", "418,352"), a="&gt;"),
        dict(wide=True, prompt="Order from smallest to greatest.", work=choices(["9,000", "908", "90,000", "972"]) + fr(O4), a="908, 972, 9,000, 90,000"),
    ],
)
L["student_intro"] = "In this lesson we will compare and order numbers to 100,000. We start at the greatest column."
finish_warm(L, WARM4, "A multiplication chart for box 1; a 1 kg bag and gram weights for box 2; a number line for box 3; a paper corner for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 10 · Compare and order numbers to 100,000"
L["guide_url"] = ""
L["guide"] = guide(
    one="Line up the place value columns and compare from the greatest column: “the first column where the digits are different decides which number is greater.”",
    dnm="line up the ones first. Compare from the LEFT (greatest column), not from the ones. A number with more digits is greater. The open side of &lt; and &gt; faces the greater number.",
    model="A column-aligned place value chart (TTh Th H T O) with the deciding column shaded.",
    avoid="Comparing the first digits you see (9 &gt; 3); counting counters instead of value; comparing from the ones.",
    strands=["times tables (fluency)", "mass (last term)", "subtraction (last term)", "shape (earlier grade)"],
    checks=["3,562 &gt; 3,526.", "7,345 is greatest.", "In 45,302 the 5 is worth 5,000."],
    gate="if children cannot order 3 numbers to 10,000 by place value, stay there. Build 3,562, 7,345 and 4,012 and ask: “Which column do I look at first?”",
    vocab=[("compare", "find which number is greater"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
    words=["“Line up the columns. Which is the greatest column?”", "“Are these digits the same? Then move one column right.”",
           "“Which number is greater? How do you know?”", "“Ascending or descending?”"],
    routine="Line it up, look at the top column, move right while equal, decide &lt; &gt; =, say why.",
    route=["Line up 22,566 and 22,421: the hundreds decide.", "Different lengths: 7,996 &lt; 21,253.", "Order 4 numbers ascending.",
           "Then descending; then a number line.", "Expressions: work out each side first.", "Missing digits: which digits keep it true?"],
    ido_watch=["<b>Says 7,996 is greater (7 &gt; 2):</b> “How many digits? Line up the ones.”", "<b>Compares from the ones:</b> “Start at the greatest column.”"],
    talk="Partner A points to the first column that is different. Partner B says the stem: “___ is greater than ___ because ___.”",
    wedo_watch=["<b>Picks 80,999 (more 9s):</b> “Which column is different first?”", "<b>Writes ascending for descending:</b> “Descending: greatest first.”"],
    stuck="Write both numbers in a chart, one under the other. Shade each equal column, then stop at the first different one.",
    indep="Check every child's first ★ problem within 2 minutes. Charts on tables. Say the stem before writing the symbol.",
    skip="Protect: line up, compare from the left, write &lt; &gt; =, order. Leave the missing digit (★★★) until secure.",
    exits=["418,532 &gt; 418,352: the hundreds decide (assessment format).", "908, 972, 9,000, 90,000: orders by place value."],
    show="Show 81,227 and 80,999 lined up. “Which is greater? Which column is different first?” (Th: 1 and 0.)",
    stems="“The first column that is different is ___.” “___ is greater than ___ because ___.” “The digits are equal, so I look at the next column.”",
    support="Place value charts, number cards, number lines, place value counters.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: compare, ascending and descending.",
                      point="The greatest column is worth the most, so we look there first. When two digits are the same, that column cannot decide, so we move right. The hundreds decide here: 5 hundreds &gt; 4 hundreds.",
                      ell="Point up a staircase for ascending, down for descending. Students echo. Frame: “The first column that is different is ___.”",
                      student="“22,566 is greater than 22,421 because 5 hundreds is more than 4 hundreds.” Choral, partner, alone.",
                      tier2="Cover all columns, then uncover one at a time from the left until the digits are different.",
                      watch="Children who compare the ones. Response: “Start at the greatest column.”")

attach(L, {
    "prereq": [
        N("In this problem we compare 2 numbers.", "Th and H the same; tens 6 and 2: 3,562 is greater.", ["Line up.", "Th: 3 and 3. H: 5 and 5.", "T: 6 &gt; 2. Write &gt;."],
          "Frame: “3,562 is greater than 3,526.”", "Place value chart.", "Writing &lt;. Response: “Open side to the greater number.”", tools=[PV(3562, C4)]),
        N("In this problem we find the greatest.", "Thousands: 4, 7, 3. 7,345 has the most.", ["Compare the thousands.", "Circle 7,345."], "Frame: “7,345 is the greatest.”",
          "Place value chart.", "Circling 3,562. Response: “Thousands first.”", tools=[PV(7345, C4)],
          stuck="Gate: if ordering to 10,000 is not secure, run the instructional assistant pre-teach with counters."),
        N("In this problem we find a digit's value.", "The 5 is in the thousands: 5,000.", ["Find the column of the 5.", "Write 5,000."], "Frame: “The 5 is worth 5,000.”",
          "Place value chart.", "Writing 5 or 500. Response: “Which column?”", tools=[PV(45302)]),
    ],
    "ido": [
        N("In this problem the hundreds decide.", "TTh and Th are the same, so they cannot decide. The first different column is the hundreds: 5 &gt; 4.",
          ["Line up the columns.", "TTh: 2 and 2. Same.", "Th: 2 and 2. Same.", "H: 5 and 4. Write &gt;."],
          "Frame: “The first column that is different is the hundreds.”", "Shade each equal column.", "Comparing the ones (6 and 1). Response: “Start at the greatest column.”",
          say="“What is the first place value column I need to look at?”", tools=[PV(22566)]),
        N("In this problem the numbers have different lengths.", "Line up the ones. 7,996 has 0 ten thousands; 21,253 has 2. So 7,996 &lt; 21,253.",
          ["Line up the ones.", "TTh: 0 and 2.", "Write &lt;."], "Frame: “21,253 has more digits, so it is greater.”", "Write both in a chart; put 0 in the empty TTh.",
          "Saying 7,996 is greater (7 &gt; 2). Response: “Which digit is in the TTh column?”", tools=[PV(21253)]),
        N("In this problem we order 4 numbers.", "321 has no thousands: smallest. 2,213 and 2,302: hundreds 2 and 3. 3,210: greatest.",
          ["Find the smallest: 321.", "Compare 2,213 and 2,302.", "Then 3,210.", "Write in order."], "Frame: “___ is the smallest because ___.”",
          "Number cards; move each one into a line.", "Putting 321 last. Response: “How many thousands has 321?”", tools=[PV(2213, C4)]),
    ],
    "wedo": [
        N("In this problem 80,999 has more 9s.", "TTh the same; Th 1 and 0. The thousands decide, so 81,227 is greater, whatever the 9s.",
          ["TTh: 8 and 8.", "Th: 1 and 0.", "Write &gt;."], "Frame: “81,227 is greater because 1 thousand is more than 0.”",
          "Shaded chart.", "Writing &lt; (more 9s). Response: “Which column is different first?”", tools=[PV(81227)]),
        N("In this problem we order greatest first.", "11,022 has 5 digits: greatest. 5,122 then 5,109 (tens 2 and 0). 99 is last.",
          ["11,022 first.", "5,122 before 5,109.", "99 last."], "Frame: “Descending means greatest first.”", "Number cards in a chart.",
          "Writing smallest first. Response: “Descending: greatest first.”", tools=[PV(11022)]),
        N("In this problem we check Hamad.", "Line them up: 9,345 has 0 ten thousands; 34,975 has 3. Hamad compared the first digits, not the columns.",
          ["Line up the ones.", "TTh: 0 and 3.", "Circle False.", "Explain."], "Frame: “Hamad is wrong because ___.”", "Build both in a chart.",
          "Agreeing with Hamad. Response: “How many digits in each number?”", tools=[PV(34975)]),
        N("In this problem we use a number line.", "Numbers get greater to the right. B is further right: 38,890.", ["Find A and B.", "Which is further right?", "Circle b)."],
          "Frame: “B is greater because it is further right.”", "Point along the line.", "Circling A. Response: “Which way do numbers get greater?”",
          tools=[NL(30000, 40000, 1000)]),
    ],
    "youdo": [
        N("In this problem the tens decide.", "TTh, Th, H the same. Tens: 1 &lt; 2.", ["Line up.", "Find the first different column: T.", "Write &lt;."],
          "Frame: “45,312 is less than 45,321.”", "Place value chart.", "Comparing the ones. Response: “Start at the left.”", tell="“Start at the greatest column.”",
          tools=[PV(45312)]),
        N("In this problem the hundreds decide. This is an assessment question.", "TTh, Th the same. H: 1 &lt; 2.", ["TTh: 9, 9.", "Th: 6, 6.", "H: 1 &lt; 2. Write &lt;."],
          "Frame: “96,121 is less than 96,211.”", "Place value chart.", "Writing &gt;. Response: “Open side to the greater number.”", tell="“Move right while digits are the same.”",
          tools=[PV(96121)]),
        N("In this problem we compare 6-digit numbers. This is an assessment question.", "HTh the same; TTh the same; Th: 6 &gt; 5.", ["Line up 6 columns.", "Th: 6 and 5.", "Write &gt;."],
          "Frame: “726,189 is greater than 725,189.”", "6-column chart.", "Writing =. Response: “Check every column.”", tell="“Check each column from the left.”",
          tools=[PV(726189, COLS6)]),
        N("In this problem we order 4 numbers.", "★★ 6,241 has 4 digits: smallest. 62,401 &lt; 62,410 &lt; 64,210.", ["Smallest: 6,241.", "62,401 and 62,410: tens 0 and 1.", "64,210 last."],
          "Frame: “6,241 is the smallest because ___.”", "Number cards in a chart.", "Putting 6,241 in the middle. Response: “Count the digits.”",
          tell="“Cross off each number as you use it.”", tools=[PV(62401)]),
        N("In this problem we compare a calculation.", "★★ Work out the left side first: 4,000 + 10,000 = 14,000. 14,000 &gt; 13,000.", ["Work out 4,000 + 10,000.", "Compare 14,000 and 13,000.", "Write &gt;."],
          "Frame: “14,000 is greater than 13,000.”", "Number line in 1,000s.", "Comparing 4,000 and 13,000. Response: “Work out each side first.”",
          tell="“Find the value first.”", tools=[NL(10000, 15000, 1000)]),
        N("In this problem we circle all greater than 50,500.", "★★ 55,000 and 51,000 are greater. 50,050 and 50,499 are less.", ["Compare each with 50,500.", "Circle 55,000 and 51,000."],
          "Frame: “51,000 is greater than 50,500.”", "Number line 50,000 to 56,000.", "Circling 50,499 (more 9s). Response: “Compare the hundreds.”",
          tell="“There may be more than 1.”", tools=[NL(50000, 56000, 1000)]),
        N("In this problem we find a missing digit.", "★★★ The first different column is the hundreds: 4 &gt; the missing digit, so 0, 1, 2 or 3.", ["Th the same: 6.", "H: 4 must be greater.", "Use 0, 1, 2 or 3."],
          "Frame: “The digit must be less than 4.”", "Try each digit with a chart.", "Writing 4 (equal). Response: “Is 6,473 &gt; 6,473?”",
          tell="“Which column decides?”", reveals="Reasons with place value. Skip if overloaded.", tools=[PV(6473, C4)]),
        N("In this problem we check a statement.", "★★★ TTh 3 and 3; Th 2 &gt; 1. True.", ["Line up.", "Th: 2 and 1.", "Circle True.", "Explain."], "Frame: “It is true because ___.”",
          "Place value chart.", "Circling False (5 &gt; 0). Response: “Which column is different first?”", tell="“Explain with a column name.”",
          reveals="Explains a comparison. Skip if overloaded.", tools=[PV(32011)]),
    ],
    "exit": [
        N("In this problem we compare 6-digit numbers. This is an assessment question.", "Line up the columns: HTh, TTh and Th are the same, so they cannot decide; the hundreds decide: 5 &gt; 3.", ["Line up the columns.", "Move right while the digits are the same.", "H: 5 and 3. Write &gt;."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing &lt; or =. Note it.", reveals="Compares from the highest column.", tools=[PV(418532, COLS6)]),
        N("In this problem we order 4 numbers.", "More digits means a greater number, so 3-digit numbers come first: 908, 972, 9,000, 90,000.", ["Count the digits.", "Order."], "Read the question aloud.", "Read aloud.", "Ordering by first digit. Note it.",
          reveals="Orders using column comparison.", tools=[PV(9000)]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards + warm-up guides (QA qw5)
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = (p.get("guide") or "") + _gd0(support=s)


def _n(x):
    return int(str(x).replace(",", ""))


def _cols(x):
    n = len(str(_n(x)))
    return list(COLS6) if n > 5 else list(COLS5) if n == 5 else list(C4)


def _cmp(a, b, step):
    A, B = _n(a), _n(b)
    lo, hi = (min(A, B) // step) * step, (max(A, B) // step + 1) * step
    return _S([f"Build {a} with place value counters in a chart.", f"Build {b} in the row below. Line up the ones.", "Start at the left. Move right while the counters match.",
               "The first column with more counters is the greater number."],
              [f"Draw a number line from {lo:,} to {hi:,}.", f"Mark {a} and {b}.", "The one further right is greater."],
              "“The first column that is different decides.”", [PV(a, _cols(max(A, B))), PV(b, _cols(max(A, B))), NL(lo, hi, step)])


def _ord(nums, desc=False):
    big_ = max(_n(x) for x in nums)
    return _S(["Write each number on a card.", "Put the cards in a place value chart, ones under ones.", "Count the digits first, then compare from the left.",
               "Line the cards up " + ("greatest first." if desc else "smallest first.")],
              ["Draw a chart with a row for each number.", "Shade the first column that is different."],
              "“More digits is greater. Same digits: compare from the left.”", [PV(n, _cols(big_)) for n in nums[:2]])


_add_support(L, {
    "prereq": [_cmp("3,562", "3,526", 10), _ord(["4,012", "7,345", "3,562"]),
               _S(["Build 45,302 with place value counters.", "Point to the 5 counters in the thousands."], ["Write 45,302 in a chart. Read the column of the 5."],
                  "“5 counters in the thousands column is 5,000.”", [PV(45302)])],
    "ido": [_cmp("22,566", "22,421", 100), _cmp("7,996", "21,253", 1000), _ord(["3,210", "2,302", "2,213", "321"])],
    "wedo": [_cmp("81,227", "80,999", 1000), _ord(["11,022", "5,109", "99", "5,122"], desc=True), _cmp("9,345", "34,975", 5000),
             _S(["Make a floor number line 30,000 to 40,000 in 1,000s.", "Stand on about 30,500 and about 38,890."], ["Draw the line. Mark A and B."],
                "“Further right on the line is greater.”", [NL(30000, 40000, 1000)])],
    "youdo": [_cmp("45,312", "45,321", 10), _cmp("96,121", "96,211", 100), _cmp("726,189", "725,189", 1000), _ord(["62,410", "6,241", "62,401", "64,210"]),
              _S(["Build 4,000 + 10,000 with counters: 1 ten thousand and 4 thousands.", "Build 13,000 below it.", "Compare the thousands."], ["Draw a number line 10,000 to 15,000. Mark 14,000 and 13,000."],
                 "“Work out each side first, then compare.”", [PV(14000), PV(13000), NL(10000, 15000, 1000)]),
              _S(["Make a floor line 50,000 to 56,000.", "Stand at 50,500.", "Place each card: right of you is greater."], ["Draw the line. Mark 50,500 and the 4 numbers."],
                 "“Greater than 50,500 means further right.”", [NL(50000, 56000, 1000), PV(50500)]),
              _S(["Build 6,473 in a chart.", "Build 6,_73 below it with a blank hundreds column.", "Try 0, 1, 2, 3, 4 hundreds counters. Which keep the top number greater?"],
                 ["Draw a number line 6,000 to 6,500 in 100s. Mark 6,473."], "“The hundreds decide, so the digit must be less than 4.”", [PV(6473, C4), NL(6000, 6500, 100)]),
              _cmp("32,011", "31,520", 1000)],
    "exit": [_cmp("418,532", "418,352", 100), _ord(["9,000", "908", "90,000", "972"])],
})

L["warm4_guides"] = [
    _gd0(intro="We find 8 × 6.", steps=["5 × 6 = 30.", "3 × 6 = 18.", "30 + 18 = 48."], point="8 sixes is 5 sixes and 3 more sixes.", ell="Frame: “8 groups of 6 is ___.”",
         tier2="Multiplication chart: read down the 6 column.", watch="Writing 42. Response: “Count in 6s.”", tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}],
         support=_S(["Make 8 rows of 6 counters.", "Count 5 rows: 30. Then 3 rows: 18."], ["Draw an 8 by 6 array split after 5 rows."], "“30 + 18 = 48.”", [{"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}])),
    _gd0(intro="We remember how many grams are in 1 kilogram.", steps=["1 kg = 1,000 g.", "Write 1,000."], point="Kilo means 1,000, so 1 kilogram is 1,000 grams.", ell="Frame: “1 kg is ___ g.”",
         tier2="Hold a 1 kg bag and a 1 g cube.", watch="Writing 100. Response: “Kilo means 1,000.”", tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2]}],
         support=_S(["Hold a 1 kg bag of rice.", "Balance it with gram weights: 1,000 g."], ["Draw a scale dial 0 to 1,000 g."], "“1 kg balances 1,000 g.”",
                    [{"k": "scale", "mode": "dial", "value": 1000, "max": 1000, "step": 100, "unit": "g"}])),
    _gd0(intro="We subtract 250 from 700.", steps=["700 − 200 = 500.", "500 − 50 = 450."], point="Take away the hundreds, then the tens.", ell="Frame: “700 take away 250 is ___.”",
         tier2="Number line in 50s.", watch="Writing 550. Response: “Take 200, then 50.”", tools=[{"k": "numberline", "from": 400, "to": 700, "step": 50, "labels": "all", "jumps": [[700, 500, "−200"], [500, 450, "−50"]]}],
         support=_S(["Build 700 with 7 hundred flats.", "Exchange 1 flat for 10 tens.", "Take away 2 flats and 5 tens."], ["Draw a number line 400 to 700. Jump back 200, then 50."], "“700 − 250 = 450.”",
                    [{"k": "numberline", "from": 400, "to": 700, "step": 50, "labels": "all", "jumps": [[700, 500, "−200"], [500, 450, "−50"]]}])),
    _gd0(intro="We count the right angles in a rectangle.", steps=["Put a paper corner in each corner.", "All 4 fit.", "Write 4."], point="A rectangle has 4 square corners, so 4 right angles.",
         ell="Frame: “A rectangle has ___ right angles.”", tier2="Paper corner.", watch="Writing 2. Response: “Check every corner.”", tools=[{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}],
         support=_S(["Fold a paper corner.", "Fit it in each corner of a book."], ["Draw a rectangle. Mark each square corner."], "“4 corners, 4 right angles.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000]]}],
        [{"k": "numberline", "from": 400, "to": 700, "step": 50, "labels": "all", "jumps": [[700, 500, "−200"], [500, 450, "−50"]]}, {"k": "pvchart", "digits": "700"}, {"k": "barmodel", "mode": "partwhole", "whole": 700, "parts": [250, "?"], "answer": 450}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, {"k": "geoboard", "size": 5}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3562"}, {"k": "numberline", "from": 3520, "to": 3570, "step": 10, "labels": "all"}, {"k": "arrowcards", "n": 3562, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7345"}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7345]}, {"k": "arrowcards", "n": 7345, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45302"}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [45302]}, {"k": "arrowcards", "n": 45302, "split": True}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "22566"}, {"k": "numberline", "from": 22400, "to": 22600, "step": 100, "labels": "all"}, {"k": "arrowcards", "n": 22566, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "21253"}, {"k": "numberline", "from": 7000, "to": 22000, "step": 1000, "labels": "all"}, {"k": "arrowcards", "n": 21253, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2213"}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2213]}, {"k": "arrowcards", "n": 2213, "split": True}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "81227"}, {"k": "numberline", "from": 80000, "to": 82000, "step": 1000, "labels": "all"}, {"k": "arrowcards", "n": 81227, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "11022"}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [11022]}, {"k": "arrowcards", "n": 11022, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "34975"}, {"k": "numberline", "from": 5000, "to": 35000, "step": 5000, "labels": "all"}, {"k": "arrowcards", "n": 34975, "split": True}],
        [{"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "all"}, {"k": "pvchart", "digits": 38890}, {"k": "arrowcards", "n": 38890, "split": True}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45312"}, {"k": "numberline", "from": 45310, "to": 45330, "step": 10, "labels": "all"}, {"k": "arrowcards", "n": 45312, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "96121"}, {"k": "numberline", "from": 96100, "to": 96300, "step": 100, "labels": "all"}, {"k": "arrowcards", "n": 96121, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "726189"}, {"k": "numberline", "from": 725000, "to": 727000, "step": 1000, "labels": "all"}, {"k": "arrowcards", "n": 726189, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "62401"}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": "ends", "marks": [62401]}, {"k": "arrowcards", "n": 62401, "split": True}],
        [{"k": "numberline", "from": 10000, "to": 15000, "step": 1000, "labels": "all"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "14000"}, {"k": "arrowcards", "n": 14000, "split": True}],
        [{"k": "numberline", "from": 50000, "to": 56000, "step": 1000, "labels": "all"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "50500"}, {"k": "arrowcards", "n": 50500, "split": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6473"}, {"k": "numberline", "from": 6000, "to": 6500, "step": 100, "labels": "all"}, {"k": "arrowcards", "n": 6473, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "32011"}, {"k": "numberline", "from": 31000, "to": 33000, "step": 1000, "labels": "all"}, {"k": "arrowcards", "n": 32011, "split": True}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "418532"}, {"k": "numberline", "from": 418300, "to": 418600, "step": 100, "labels": "all"}, {"k": "arrowcards", "n": 418532, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "9000"}, {"k": "numberline", "from": 9000, "to": 10000, "step": 100, "labels": "ends", "marks": [9000]}, {"k": "arrowcards", "n": 9000, "split": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "scale", "mode": "dial", "value": 1000, "max": 1000, "step": 100, "unit": "g"}, {"k": "convert", "pair": "kg-g", "rows": [1, 2]}),
        ([{"k": "base10", "a": 700, "b": 250, "op": "-"}, {"k": "pvchart", "digits": "700"}], {"k": "numberline", "from": 400, "to": 700, "step": 50, "labels": "all", "jumps": [[700, 500, "−200"], [500, 450, "−50"]]}),
        ([{"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}], {"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,562"}, {"k": "numberline", "from": 3520, "to": 3570, "step": 10, "labels": "all"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,012"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,012"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45302"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45302"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "22,566"}, {"k": "numberline", "from": 22400, "to": 22600, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "7,996"}, {"k": "numberline", "from": 7000, "to": 22000, "step": 1000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,210"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,210"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "81,227"}, {"k": "numberline", "from": 80000, "to": 82000, "step": 1000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "11,022"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "11,022"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "9,345"}, {"k": "numberline", "from": 5000, "to": 35000, "step": 5000, "labels": "all"}),
        ({"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "all"}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45,312"}, {"k": "numberline", "from": 45310, "to": 45330, "step": 10, "labels": "all"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "96,121"}, {"k": "numberline", "from": 96100, "to": 96300, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "726,189"}, {"k": "numberline", "from": 725000, "to": 727000, "step": 1000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "62,410"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "62,410"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "14000"}, {"k": "numberline", "from": 10000, "to": 15000, "step": 1000, "labels": "all"}),
        ({"k": "numberline", "from": 50000, "to": 56000, "step": 1000, "labels": "all"}, {"k": "numberline", "from": 50000, "to": 56000, "step": 1000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6473"}, {"k": "numberline", "from": 6000, "to": 6500, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "32,011"}, {"k": "numberline", "from": 31000, "to": 33000, "step": 1000, "labels": "all"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "418,532"}, {"k": "numberline", "from": 418300, "to": 418600, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "9,000"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "9,000"}),
    ],
})
# ---- end best tools ----


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the equal columns are checked and the tens found; students write the sign
add_problem(L, "wedo", dict(wide=True, prompt="Compare. Write &lt;, &gt; or =.", svg=pvchart([53418, 53472], cols=COLS5, hot="T"),
                            work=fr("TTh, Th and H are the same. Tens: 1 and 7. 1 ten is less.") + CMP("53,418", "53,472"), a="&lt;",
                            notes="Partly worked: the equal columns are checked and the tens decide. Students write the sign."),
            dict(intro="In this problem we finish the last step.", point="TTh, Th and H are the same, so they cannot decide. The tens decide: 1 ten is less than 7 tens, so 53,418 &lt; 53,472.",
                 steps=["Read the line: TTh, Th and H are the same.", "Tens: 1 and 7. 1 ten is less.", "Students write &lt; in the box."],
                 say="“The first column that is different is the tens. 1 ten or 7 tens: which is less? Write the sign.”", student="“53,418 is less than 53,472.”",
                 ell="Frame: “___ is less than ___.”", tier2="Cover the chart. Uncover one column at a time from the left.",
                 watch="Writing &gt; (looks at the ones: 8 and 2). Response: “Start at the greatest column. Which column is different first?”",
                 stuck="Reteach the prerequisite: compare 4-digit numbers from the left: 3,418 and 3,472 in a Th H T O chart.", tools=[PV(53418)]),
            _cmp("53,418", "53,472", 10),
            best=[PV(53418), {"k": "numberline", "from": 53400, "to": 53480, "step": 10, "labels": "all"}],
            tools=(PV(53418), NL(53400, 53480, 10)), at=0)
_L = "Reteach the prerequisite: line up the ones. Write both numbers in a chart, one under the other, ones under ones."
_F = "Reteach the prerequisite: compare 4-digit numbers from the left. Build 3,562 and 3,526 with counters and match each column."
_O = "Reteach the prerequisite: compare 2 numbers first. Put 2 cards in a chart; then add the next card."
fill_teacher(L, {
    "prereq": [("“Thousands the same? Hundreds the same? Look at the tens.”", "Reteach the prerequisite: compare 2-digit numbers by the tens first: 62 and 26 with rods."),
               ("“Look at the thousands first. Which has the most?”", None),
               ("“Which column is the 5 in?”", "Reteach the prerequisite: the column names. Point from the right: ones, tens, hundreds, thousands.")],
    "ido": [(None, _F), ("“How many digits? Line up the ones.”", _L), ("“Which number has the fewest digits? It is the smallest.”", _O)],
    "wedo": [(None, None), ("“Which column is different first?”", _F), ("“Descending: greatest first. Which number has the most digits?”", _O),
             ("“Is Hamad right? Line up the ones. How many digits?”", _L), ("“Which way do numbers get greater?”", "Reteach the prerequisite: on a number line, numbers get greater to the right. Walk along a floor line.")],
    "youdo": [(None, _F), (None, _F), (None, _L), (None, _O), (None, "Reteach the prerequisite: add thousands. 4,000 + 10,000 with counters: 1 ten thousand and 4 thousands."),
              (None, _F), (None, "Reteach the prerequisite: the first different column decides. Try each digit in a chart."), (None, _F)],
    "exit": [("“Read it yourself. Start at the greatest column.”", _L), ("“Read it yourself. Count the digits first.”", _O)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write <, > or =" problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits
