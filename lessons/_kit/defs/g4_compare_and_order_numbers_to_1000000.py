"""Grade 4 · Compare and order numbers to 1,000,000 (G4 W03).
Sources: WRM Y5 Autumn Block 1 (Place value) Step 11 and its Guide D teaching guide (Curriculum Hub).
To compare, line up the place value columns and compare from the left; the first column that differs decides. Different
numbers of digits: the number with more digits is greater (only then). Record with &lt;, &gt; or =, and order in
ascending (smallest first) or descending (greatest first) order. Model: a place value table (HTh TTh Th H T O) with the
deciding column shaded, then a number line.
CCSS test type added (gaps_by_lesson, NBT Q4): compare 5- and 6-digit numbers with &gt;, &lt;, = (726,189 ___ 725,189).
Test formats practised: 4-option multiple choice, True / False, "Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, pvt, nline, num_cards, pick,
                        NL_T, PV_T)

SP = "&nbsp;&nbsp;&nbsp;"
CMP = pick("&lt;", "&gt;", "=")
PV6 = lambda n: {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": n}

WARM4 = [
    Wm(big("A hexagon has {B} sides."), "6", "A hexagon has ___ sides.", "Shape", "earlier grade"),
    calc("8 × 7 =", "56", "Multiply", "fluency"),
    Wm(wq("Find the perimeter of a square.", None, "Each side is 5 cm. Perimeter = {B} cm"), "20", "A square has sides of 5 cm. Find the perimeter.", "Perimeter", "last term"),
    calc("612 − 348 =", "264", "Subtraction", "earlier grade"),
]

L = dict(
    id="G4_Compare_and_order_numbers_to_1000000", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "compare"],
    grade="Grade 4",
    title="Compare and order numbers to 1,000,000",
    ican="I can compare and order numbers to 1,000,000.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 11",
    prereq=[
        dict(q=wq("What is the 4 worth in 345,120?", None, "{B}"), a="40,000", slide="What is the 4 worth in 345,120?"),
        dict(q="Write &lt; or &gt;." + fr("1,003 {B} 978"), a="&gt;", slide="1,003 ___ 978"),
        dict(q=wq("Write the number.", None, "10,000 + 5,000 + 120 = {B}"), a="15,120", slide="10,000 + 5,000 + 120 = ___"),
    ],
    intro=dict(
        vocab=[("compare", "find which number is greater or less"), ("ascending", "smallest to greatest"),
               ("descending", "greatest to smallest")],
        svg=pvt(["110,010".replace(",", ""), "102320"], hl=1, names=["A", "B"]),
        rule="Line up the columns. Compare from the left. The first column that is different decides.",
        stem="The first column I look at is ___. ___ is greater than ___, so ___ &gt; ___.",
    ),
    ido=[
        dict(prompt="Compare. Write &lt;, &gt; or =.", svg=pvt(["110010", "102320"], hl=1, names=["A", "B"]),
             work=fr("110,010 {B} 102,320"), a="&gt;",
             notes="HTh: 1 and 1, the same. TTh: 1 and 0, different. 1 ten thousand is more than 0, so 110,010 &gt; 102,320."),
        dict(prompt="Count the digits. Compare.", svg=pvt(["100001", "64032"], hl=0, names=["A", "B"]), work=fr("100,001 {B} 64,032"), a="&gt;",
             notes="100,001 has 6 digits, 64,032 has 5. 100,001 has hundred thousands, so it is greater."),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or =.", svg=pvt(["477380", "477308"], hl=4, names=["A", "B"]), work=fr("477,380 {B} 477,308"), a="&gt;"),
        dict(prompt="Write &lt;, &gt; or =.", work=frs("726,189 {B} 725,189", "96,121 {B} 96,211"), a="&gt;; &lt;"),
        dict(wide=True, prompt="Order from greatest to smallest.", svg=num_cards(["45,985", "45,006", "4,923", "45,590"]),
             work=fr("{B}, {B}, {B}, {B}"), a="45,985, 45,590, 45,006, 4,923"),
        dict(prompt="Dana says: “7,489 &gt; 74,890 because 7 &gt; 4.” Circle True or False.", work=TF,
             a="False. 74,890 has 5 digits; 7,489 has 4. 7,489 &lt; 74,890."),
    ],
    youdo=[
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=pvt(["365008", "356008"], hl=1, names=["A", "B"]), work=fr("365,008 {B} 356,008"), a="&gt;"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=frs("52,400 {B} 52,040", "8,999 {B} 10,000"), a="&gt;; &lt;"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=frs("600,000 {B} 599,999", "40,000 + 6 {B} 40,006"), a="&gt;; ="),
        dict(stars=2, wide=True, prompt="Order from smallest to greatest.", svg=num_cards(["7,906", "7,960", "7,096", "7,069"]),
             work=fr("{B}, {B}, {B}, {B}"), a="7,069, 7,096, 7,906, 7,960"),
        dict(stars=2, prompt="Which number is greatest? Circle.", work=mc(["99,999", "100,010", "100,001", "10,100"]), a="b) 100,010"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("206,000 &lt; 260,000", "54,321 &gt; 543,210", "1,000,000 &gt; 999,999"),
             a="True; False; True"),
        dict(stars=3, prompt="Write a digit to make it true.", work=frs("43{B},500 &gt; 438,500", "9{B}5,000 &lt; 915,000"), a="9; 0"),
        dict(stars=3, prompt="Mariam says: “318,240 is less than 318,420.” Is Mariam right?",
             work=frs("The first different column is {B}.", "Mariam is {B}."), a="hundreds (2 &lt; 4); Mariam is right.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=fr("538,204 {B} 538,402" + SP + "87,650 {B} 87,560"), a="&lt;; &gt;"),
        dict(wide=True, prompt="Order from smallest to greatest: 50,500 · 5,550 · 55,000", work=fr("{B}, {B}, {B}"), a="5,550, 50,500, 55,000"),
    ],
)
L["intro"]["svg"] = pvt(["110010", "102320"], hl=1, names=["A", "B"])
L["student_intro"] = "In this lesson we will compare and order numbers to 1,000,000. We compare from the left."

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 11 · Compare and order numbers to 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1QpwJi3LawPH3gNxAio4Z3pMJwgwySyOF/view"
L["guide"] = guide(
    one="To compare or order, line up the place value columns and compare from the left: “The first column I look at is ___; ___ is greater than ___, so ___ is greater than ___.”",
    dnm="the first column that differs decides. More digits is greater only when the numbers have a different number of digits.",
    model="A place value table (HTh TTh Th H T O) with the deciding column shaded; then a number line.",
    avoid="“More digits is always bigger” as the rule; rounding (a later step).",
    strands=["shape (earlier grade)", "multiply (fluency)", "perimeter (last term)", "subtraction (earlier grade)"],
    checks=["The 4 in 345,120 is worth 40,000.", "1,003 &gt; 978.", "15,120."],
    gate="a number that cannot be read cannot be compared: make 15,120 with place value counters and read it first.",
    vocab=[("compare", "find which is greater or less"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
    words=["“Which column do you look at first?”", "“Which column is the first to be different?”", "“The open side faces the greater number.”"],
    routine="Count the digits, line up the columns, compare from the left, shade the deciding column, write the sign, say the stem.",
    route=["Count the digits: different? More digits is greater.", "Same digits: line up the columns.", "Compare from the left; stop at the first difference.",
           "Write &lt;, &gt; or = and say the stem.", "Order: ascending or descending.", "Number line to check."],
    ido_watch=["<b>Compares the last digits:</b> “Start at the left.”", "<b>Turns the sign around:</b> “The open side faces the greater number.”"],
    talk="Partner A says the first column to look at. Partner B names the greater number and the sign.",
    wedo_watch=["<b>Orders 4,923 first in descending:</b> “Count its digits.”", "<b>Agrees with Dana:</b> “Line up the columns.”"],
    stuck="Write both numbers in a place value table, one under the other. Shade the first column that differs.",
    indep="Check every student's first ★ problem within 2 minutes. Place value tables on the tables.",
    skip="Protect: comparing with &lt;, &gt;, = (★) and ordering. Leave the missing digits and Explain until secure.",
    exits=["&lt; and &gt;. Shows: compares 5- and 6-digit numbers.", "5,550, 50,500, 55,000. Shows: orders."],
    show="Show 7,489 &gt; 74,890. “What mistake is here? How do you know?”",
    stems="“The first column I look at is ___.” “___ is greater than ___, so ___ &gt; ___.”",
    support="Place value tables, place value counters, number lines.",
)
finish_warm(L, WARM4, "Shape cards for box 1; multiplication chart for box 2; squared paper for box 3; base-10 blocks for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: compare, ascending and descending.",
                      point="Columns on the left are worth the most, so the first column that is different decides which number is greater.",
                      ell="Point left to right across the table. Students echo: “Compare from the left.”",
                      student="“The first column I look at is ten thousands. 1 is greater than 0, so 110,010 &gt; 102,320.”",
                      tier2="Write the 2 numbers in a place value table. Cover the columns with paper and uncover from the left.",
                      watch="Students who compare the ones first. Response: “Which column is worth the most?”")

attach(L, {
    "prereq": [
        N("In this problem we find a digit's value.", "4 is in the ten thousands column: 40,000.", ["Find the column."], "Frame: “The 4 is worth 40,000.”",
          "Place value chart.", "Writing 4,000. Response: “Name the column.”", stuck="Gate: if reading 6-digit numbers is not secure, use counters first.", tools=[PV6(345120)]),
        N("In this problem we compare.", "1,003 has 4 digits, 978 has 3: &gt;.", ["Count the digits."], "Frame: “1,003 is greater than 978.”", "Place value chart.",
          "Writing &lt; (9 &gt; 1). Response: “Count the digits.”", tools=[{"k": "compare", "a": 1003, "b": 978}]),
        N("In this problem we add place values.", "Each part fills its own columns: 1 ten thousand, 5 thousands, 1 hundred, 2 tens: 15,120.", ["Write each part in its column."], "Frame: “10,000 + 5,000 + 120 = 15,120.”",
          "Place value counters.", "Writing 10,5120. Response: “Line up the columns.”", tools=[PV6(15120)]),
    ],
    "ido": [
        N("In this problem we compare from the left.", "HTh are the same; TTh 1 &gt; 0, so 110,010 &gt; 102,320.", ["HTh: same.", "TTh: different.", "Write &gt;."],
          "Frame: “The first column I look at is ___.”", "Cover columns; uncover from the left.", "Comparing 2 and 1 in the hundreds. Response: “Stop at the first difference.”",
          say="“Which column is the first to be different?”", tools=[PV6(110010)]),
        N("In this problem we count the digits.", "6 digits &gt; 5 digits: 100,001 &gt; 64,032.", ["Count digits.", "More digits is greater here."],
          "Frame: “100,001 has more digits.”", "Place value table.", "Writing &lt; (6 &gt; 1). Response: “Count the digits first.”", tools=[PV6(100001)]),
    ],
    "wedo": [
        N("In this problem we compare.", "Same until tens: 8 &gt; 0, so &gt;.", ["Left to right.", "Tens decide."], "Partners say the stem.", "Shade the column.",
          "Writing =. Response: “Look at every column.”", tools=[PV6(477380)]),
        N("In this problem we compare assessment-style.", "726,189 and 725,189: the thousands decide, 6 &gt; 5. 96,121 and 96,211: the hundreds decide, 1 &lt; 2.", ["Find the first difference."], "Frame: “___ &gt; ___ because ___.”",
          "Place value table.", "Writing &gt; for the second. Response: “Hundreds: 1 or 2?”", tools=[{"k": "compare", "a": 96121, "b": 96211}]),
        N("In this problem we order.", "Greatest first: 45,985, 45,590, 45,006, 4,923.", ["Count digits.", "Compare hundreds."], "Frame: “Descending: greatest first.”",
          "Number line.", "Putting 4,923 first. Response: “Count its digits.”", tools=[NL_T(0, 50000, 10000)]),
        N("In this problem we check Dana.", "7,489 has 4 digits, 74,890 has 5. False.", ["Count digits.", "Circle False."], "Frame: “It is false because ___.”",
          "Place value table.", "Circling True. Response: “Line up the columns.”", tools=[PV6(74890)]),
    ],
    "youdo": [
        N("In this problem we compare.", "TTh 6 &gt; 5: &gt;.", ["Shaded column."], "Frame: “365,008 &gt; 356,008.”", "Place value table.", "Writing &lt;. Response: “6 or 5?”",
          tell="“Compare from the left.”", tools=[PV6(365008)]),
        N("In this problem we compare.", "&gt; (hundreds 4 &gt; 0); &lt; (4 digits &lt; 5).", ["Find the first difference."], "Frame: “___ &gt; ___.”", "Place value table.",
          "Writing &gt; for 8,999. Response: “Count digits.”", tell="“Count digits first.”", tools=[{"k": "compare", "a": 8999, "b": 10000}]),
        N("In this problem we compare.", "600,000 &gt; 599,999; 40,006 = 40,006.", ["Compare HTh.", "Work out 40,000 + 6."], "Frame: “It is equal.”", "Place value table.",
          "Writing &lt; (9s look big). Response: “HTh: 6 or 5?”", tell="“= means the same.”", tools=[PV6(600000)]),
        N("In this problem we order.", "7,069, 7,096, 7,906, 7,960.", ["Hundreds first, then tens."], "Frame: “Ascending: smallest first.”", "Place value table.",
          "Mixing 7,096 and 7,069. Response: “Tens: 9 or 6?”", tell="“Smallest first.”", tools=[PV6(7069)]),
        N("In this problem we find the greatest.", "100,010 (tens 1 &gt; 0 against 100,001).", ["6-digit numbers.", "Compare."], "Frame: “___ is greatest.”",
          "Place value table.", "Circling 99,999. Response: “Count digits.”", tell="“More digits first, then columns.”", tools=[PV6(100010)]),
        N("In this problem we check statements.", "Count the digits, then compare from the left: 206,000 &lt; 260,000 (TTh 0 &lt; 6) true; 54,321 has fewer digits, so false; 1,000,000 has 7 digits, so true.", ["Check each."], "Frame: “It is false because ___.”", "Place value table.",
          "Circling True for 54,321 &gt; 543,210. Response: “Count digits.”", tell="“Check each line.”", tools=[PV6(543210)]),
        N("In this problem we find missing digits.", "439,500 &gt; 438,500 (9); 905,000 &lt; 915,000 (0).", ["Find the deciding column.", "Choose a digit."],
          "Frame: “The digit must be ___.”", "Try digits in a table.", "Writing 8 (equal). Response: “Must it be greater?”", tell="“Try a digit, then check.”",
          reveals="Reasons about the deciding column. Skip if overloaded.", tools=[PV6(439500)]),
        N("In this problem we explain.", "Hundreds: 2 &lt; 4, so 318,240 &lt; 318,420. Mariam is right.", ["Line up.", "First difference: hundreds."],
          "Frame: “The first different column is ___.”", "Place value table.", "Saying wrong (4 &gt; 2 in the tens). Response: “Stop at the first difference.”",
          tell="“Name the column.”", reveals="Explains a comparison. Skip if overloaded.", tools=[PV6(318240)]),
    ],
    "exit": [
        N("In this problem we compare.", "Line up the columns and stop at the first one that is different: hundreds 2 &lt; 4, so 538,204 &lt; 538,402; hundreds 6 &gt; 5, so 87,650 &gt; 87,560.", ["From the left."], "Read aloud.", "Read aloud; no prompting.", "Signs turned around. Note it.",
          reveals="Compares 5- and 6-digit numbers.", tools=[PV6(538204), PV6(538402)]),
        N("In this problem we order.", "5,550 has 4 digits, so it is smallest; 50,500 and 55,000: thousands 0 &lt; 5. Order: 5,550, 50,500, 55,000.", ["Smallest first."], "Read aloud.", "Read aloud.", "Putting 50,500 last. Note it.", reveals="Orders numbers.", tools=[NL_T(0, 60000, 10000)]),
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


def _cmp(*pairs):
    """support card for comparing one or more pairs (strings with commas)."""
    a, b = pairs[0]
    A, B = _n(a), _n(b)
    step = 10 ** max(len(str(abs(A - B))) - 1, 0) if A != B else 1000
    lo, hi = (min(A, B) // step) * step, (max(A, B) // step + 1) * step
    more = " Then do the same for " + "; ".join(f"{x} and {y}" for x, y in pairs[1:]) + "." if len(pairs) > 1 else ""
    return _S([f"Build {a} with place value counters in a 6-column chart.", f"Build {b} in the row below, ones under ones.",
               "Start at the left. Move right while the counters match. The first column with more counters wins." + more],
              [f"Draw a number line from {lo:,} to {hi:,}.", f"Mark {a} and {b}. The one further right is greater."],
              "“The first column that is different decides.”", [PV6(A), PV6(B), NL_T(lo, hi, step)])


def _ord(nums, desc=False):
    return _S(["Write each number on a card.", "Put the cards in a place value chart, ones under ones.", "Count the digits first, then compare from the left.",
               "Line the cards up " + ("greatest first." if desc else "smallest first.")],
              ["Draw a chart with a row for each number.", "Shade the first column that is different."],
              "“More digits is greater. Same number of digits: compare from the left.”", [PV6(_n(n)) for n in nums[:2]])


_add_support(L, {
    "prereq": [
        _S(["Build 345,120 with place value counters.", "Point to the 4 counters in the ten thousands column."], ["Write 345,120 in a chart. Read the column of the 4."],
           "“4 ten thousands is 40,000.”", [PV6(345120)]),
        _cmp(("1,003", "978")),
        _S(["Put 1 counter in ten thousands, 5 in thousands.", "Add 1 in hundreds and 2 in tens.", "Read the number."], ["Write each part in a chart, one row each, then add down."],
           "“Each part goes in its own column.”", [PV6(15120)]),
    ],
    "ido": [_cmp(("110,010", "102,320")), _cmp(("100,001", "64,032"))],
    "wedo": [_cmp(("477,380", "477,308")), _cmp(("726,189", "725,189"), ("96,121", "96,211")), _ord(["45,985", "45,006", "4,923", "45,590"], desc=True),
             _cmp(("7,489", "74,890"))],
    "youdo": [_cmp(("365,008", "356,008")), _cmp(("52,400", "52,040"), ("8,999", "10,000")),
              _cmp(("600,000", "599,999"), ("40,006", "40,006")), _ord(["7,906", "7,960", "7,096", "7,069"]),
              _ord(["99,999", "100,010", "100,001", "10,100"], desc=True),
              _cmp(("206,000", "260,000"), ("54,321", "543,210"), ("1,000,000", "999,999")),
              _S(["Build 438,500 in a chart.", "Build 43_,500 below with an empty thousands column.", "Add thousands counters one at a time until the top number is greater: 9."],
                 ["Draw a number line 430,000 to 440,000. Mark 438,500. Where can 43_,500 go and be further right?"], "“The thousands decide, so the digit must be more than 8.”",
                 [PV6(439500), NL_T(430000, 440000, 1000)]),
              _cmp(("318,240", "318,420"))],
    "exit": [_cmp(("538,204", "538,402"), ("87,650", "87,560")), _ord(["50,500", "5,550", "55,000"])],
})

L["warm4_guides"] = [
    _gd0(intro="We count the sides of a hexagon.", steps=["Touch each side.", "Count: 1 to 6.", "Write 6."], point="Hex means 6: a hexagon has 6 straight sides.",
         ell="Frame: “A hexagon has ___ sides.”", tier2="Hexagon pattern block.", watch="Writing 5 or 8. Response: “Touch and count each side once.”",
         tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
         support=_S(["Hold a hexagon pattern block.", "Run a finger along each side and count."], ["Draw a hexagon. Number each side."], "“6 sides make a hexagon.”",
                    [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}])),
    _gd0(intro="We find 8 × 7.", steps=["8 × 5 = 40.", "8 × 2 = 16.", "40 + 16 = 56."], point="8 sevens is 8 fives and 8 twos.", ell="Frame: “8 groups of 7 is ___.”",
         tier2="Multiplication chart: read down the 7 column.", watch="Writing 54. Response: “Split 7 into 5 and 2.”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
         support=_S(["Make 8 rows of 7 counters.", "Cover 2 columns: 8 × 5 = 40.", "Uncover: 8 × 2 = 16."], ["Draw an 8 by 7 array split after 5 columns."], "“40 + 16 = 56.”",
                    [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd0(intro="We find the perimeter of a square with sides of 5 cm.", steps=["A square has 4 equal sides.", "5 + 5 + 5 + 5.", "20 cm."], point="Perimeter is the distance all the way around: 4 sides of 5 cm.",
         ell="Frame: “The perimeter is ___ cm.”", tier2="Squared paper.", watch="Writing 25 (area). Response: “Walk around the edge.”", tools=[{"k": "grid", "cols": 5, "rows": 5}],
         support=_S(["Lay 4 straws of 5 cm in a square.", "Measure all the way around."], ["Draw the square on squared paper. Label each side 5 cm."], "“4 sides of 5 cm is 20 cm.”",
                    [{"k": "areatiles"}, {"k": "grid", "cols": 5, "rows": 5}])),
    _gd0(intro="We subtract 348 from 612.", steps=["Ones: exchange 1 ten: 12 − 8 = 4.", "Tens: exchange 1 hundred: 10 − 4 = 6.", "Hundreds: 5 − 3 = 2."],
         point="Exchanging keeps the number the same: 612 is also 5 hundreds, 10 tens, 12 ones.", ell="Frame: “I exchange 1 ___ for 10 ___.”", tier2="Base-10 blocks.",
         watch="Taking 2 from 8. Response: “Top minus bottom. Exchange first.”", tools=[{"k": "column", "op": "-", "a": 612, "b": 348}],
         support=_S(["Build 612 with base-10 blocks.", "Exchange, then take away 348."], ["Draw 612 as hundreds, tens and ones. Cross out 348."], "“612 − 348 = 264.”",
                    [{"k": "column", "op": "-", "a": 612, "b": 348}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
# the sheet packs the full-width compare first: make it check A so the letters run A, B, C on the page
L["prereq"] = [L["prereq"][1], L["prereq"][0], L["prereq"][2]]
L["guide"]["Check"] = L["guide"]["Check"].replace("<li>The 4 in 345,120 is worth 40,000.</li><li>1,003 &gt; 978.</li>", "<li>1,003 &gt; 978.</li><li>The 4 in 345,120 is worth 40,000.</li>")


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5}],
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}, {"k": "areatiles"}],
        [{"k": "column", "op": "-", "a": 612, "b": 348}, {"k": "base10", "a": 612, "b": 348, "op": "-"}, {"k": "pvchart", "digits": "612"}],
    ],
    "prereq": [
        [{"k": "compare", "a": 1003, "b": 978}, {"k": "numberline", "from": 970, "to": 1010, "step": 10}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 1003}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 345120}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [345120]}, {"k": "arrowcards", "n": 345120, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 15120}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [15120]}, {"k": "arrowcards", "n": 15120, "split": True}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 110010}, {"k": "numberline", "from": 102000, "to": 111000, "step": 1000}, {"k": "arrowcards", "n": 110010, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 100001}, {"k": "numberline", "from": 60000, "to": 110000, "step": 10000}, {"k": "arrowcards", "n": 100001, "split": True}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 477380}, {"k": "numberline", "from": 477300, "to": 477390, "step": 10}, {"k": "arrowcards", "n": 477380, "split": True}],
        [{"k": "compare", "a": 96121, "b": 96211}, {"k": "numberline", "from": 725000, "to": 727000, "step": 1000}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 726189}],
        [{"k": "numberline", "from": 0, "to": 50000, "step": 10000}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 45985}, {"k": "arrowcards", "n": 45985, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 74890}, {"k": "numberline", "from": 0, "to": 80000, "step": 10000}, {"k": "arrowcards", "n": 74890, "split": True}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 365008}, {"k": "numberline", "from": 356000, "to": 366000, "step": 1000}, {"k": "arrowcards", "n": 365008, "split": True}],
        [{"k": "compare", "a": 8999, "b": 10000}, {"k": "numberline", "from": 52000, "to": 52500, "step": 100}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 52400}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 600000}, {"k": "numberline", "from": 599999, "to": 600001, "step": 1}, {"k": "arrowcards", "n": 600000, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 7069}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7069]}, {"k": "arrowcards", "n": 7069, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 100010}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [100010]}, {"k": "arrowcards", "n": 100010, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 543210}, {"k": "numberline", "from": 200000, "to": 270000, "step": 10000}, {"k": "arrowcards", "n": 543210, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 439500}, {"k": "numberline", "from": 430000, "to": 440000, "step": 1000}, {"k": "arrowcards", "n": 439500, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 318240}, {"k": "numberline", "from": 318200, "to": 318500, "step": 100}, {"k": "arrowcards", "n": 318240, "split": True}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 538204}, {"k": "numberline", "from": 538200, "to": 538500, "step": 100}, {"k": "arrowcards", "n": 538204, "split": True}],
        [{"k": "numberline", "from": 0, "to": 60000, "step": 10000}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 50500}, {"k": "arrowcards", "n": 50500, "split": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, [{"k": "symmetry", "shape": "hexagon", "line": "vertical"}, {"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}]),
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "areatiles"}, {"k": "grid", "cols": 5, "rows": 5}),
        ([{"k": "base10", "a": 612, "b": 348, "op": "-"}, {"k": "pvchart", "digits": "612"}], {"k": "column", "op": "-", "a": 612, "b": 348}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 1003}, {"k": "numberline", "from": 970, "to": 1010, "step": 10}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 345120}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 345120}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 15120}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 15120}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 110010}, {"k": "numberline", "from": 102000, "to": 111000, "step": 1000}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 100001}, {"k": "numberline", "from": 60000, "to": 110000, "step": 10000}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 477380}, {"k": "numberline", "from": 477300, "to": 477390, "step": 10}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 726189}, {"k": "numberline", "from": 725000, "to": 727000, "step": 1000}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 45985}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 45985}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 7489}, {"k": "numberline", "from": 0, "to": 80000, "step": 10000}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 365008}, {"k": "numberline", "from": 356000, "to": 366000, "step": 1000}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 52400}, {"k": "numberline", "from": 52000, "to": 52500, "step": 100}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 600000}, {"k": "numberline", "from": 599999, "to": 600001, "step": 1}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 7906}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 7906}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 99999}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 99999}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 206000}, {"k": "numberline", "from": 200000, "to": 270000, "step": 10000}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 439500}, {"k": "numberline", "from": 430000, "to": 440000, "step": 1000}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 318240}, {"k": "numberline", "from": 318200, "to": 318500, "step": 100}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 538204}, {"k": "numberline", "from": 538200, "to": 538500, "step": 100}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 50500}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 50500}),
    ],
})
# ---- end best tools ----


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the columns are compared from the left to the thousands; students write the sign
add_problem(L, "wedo", dict(prompt="Write &lt;, &gt; or =.", svg=pvt(["382145", "386145"], hl=2, names=["A", "B"]),
                            work=fr("HTh and TTh are the same. Th: 2 and 6. 2 is less.") + fr("382,145 {B} 386,145"), a="&lt;",
                            notes="Partly worked: the columns are compared from the left and the thousands decide. Students write the sign."),
            dict(intro="In this problem we finish the last step.", point="HTh and TTh are the same. The thousands decide: 2 thousands is less than 6 thousands, so 382,145 &lt; 386,145.",
                 steps=["Read the line: HTh and TTh are the same.", "Th: 2 and 6. 2 is less.", "Students write &lt; in the box."],
                 say="“The first column that is different is the thousands. 2 or 6: which is less? Write the sign.”", student="“382,145 is less than 386,145.”",
                 ell="Frame: “___ is less than ___.”", tier2="Cover the table. Uncover one column at a time from the left.",
                 watch="Writing &gt; (turns the sign around). Response: “The open side faces the greater number.”",
                 stuck="Reteach the prerequisite: compare 4-digit numbers from the left: 2,145 and 6,145 in a Th H T O chart.", tools=[PV6(382145)]),
            _cmp(("382,145", "386,145")),
            best=[PV6(382145), {"k": "compare", "a": 382145, "b": 386145}, NL_T(380000, 390000, 1000)],
            tools=(PV6(382145), NL_T(380000, 390000, 1000)), at=0)
_F = "Reteach the prerequisite: compare 4-digit numbers from the left. Build 3,562 and 3,526 with counters and match each column."
_D = "Reteach the prerequisite: count the digits. Write each number in a place value table, ones under ones. More digits is greater."
_O = "Reteach the prerequisite: compare 2 numbers first. Put 2 cards in a table; then add the next card."
fill_teacher(L, {
    "prereq": [("“Count the digits. Which number has more?”", _D), ("“Which column is the 4 in? What is it worth?”", None),
               ("“Put each part in its own column. Read the number.”", "Reteach the prerequisite: read a 5-digit number. Build 15,120 with place value counters.")],
    "ido": [(None, _F), ("“Count the digits. Which number has more?”", _D)],
    "wedo": [(None, None), ("“Which column is the first to be different?”", _F), ("“Look for the first difference in each pair.”", _F),
             ("“Descending: greatest first. Count the digits.”", _O), ("“Is Dana right? Line up the columns.”", _D)],
    "youdo": [(None, _F), (None, _D), (None, "Reteach the prerequisite: = means the same value. Work out 40,000 + 6 first: 40,006."), (None, _O), (None, _D), (None, _D),
              (None, "Reteach the prerequisite: the first different column decides. Try each digit in a table."), (None, _F)],
    "exit": [("“Read it yourself. Compare from the left.”", _F), ("“Read it yourself. Count the digits first.”", _O)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write <, > or =" problems
