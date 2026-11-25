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
    calc("3,000 + 400 + 5 =", "3,405", "Place value", "last week"),
    calc("45,000 + 1,000 =", "46,000", "1,000 more", "last week"),
    calc("8 × 7 =", "56", "Multiply", "fluency"),
    Wm(wq("Write the number in digits.", None, "two hundred thousand and fifty = {B}"), "200,050", "Write in digits: two hundred thousand and fifty.",
       "Read and write numbers", "last week"),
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
        calc("10,000 + 5,000 + 120 =", "15,120", "Place value", "check"),
    ],
    intro=dict(
        vocab=[("compare", "find which number is greater or less"), ("ascending", "smallest to greatest"),
               ("descending", "greatest to smallest")],
        svg=pvt(["110,010".replace(",", ""), "102320"], hl=1, names=["A", "B"]),
        rule="Line up the columns. Compare from the left. The first column that is different decides.",
        stem="The first column I look at is ___. ___ is greater than ___, so ___ &gt; ___.",
    ),
    ido=[
        dict(prompt="Compare. Shade the column that decides.", svg=pvt(["110010", "102320"], hl=1, names=["A", "B"]),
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
        dict(prompt="Tiny says: “7,489 &gt; 74,890 because 7 &gt; 4.” Circle True or False.", work=TF,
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
        dict(stars=3, prompt="Mo says: “318,240 is less than 318,420.” Explain if Mo is right.",
             work=frs("The first different column is {B}.", "Mo is {B}."), a="hundreds (2 &lt; 4); Mo is right.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=fr("726,189 {B} 725,189" + SP + "96,121 {B} 96,211"), a="&gt;; &lt;"),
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
    strands=["place value (last week)", "1,000 more (last week)", "multiply (fluency)", "read and write numbers (last week)"],
    checks=["The 4 in 345,120 is worth 40,000.", "1,003 &gt; 978.", "15,120."],
    gate="a number that cannot be read cannot be compared: make 15,120 with place value counters and read it first.",
    vocab=[("compare", "find which is greater or less"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
    words=["“Which column do you look at first?”", "“Which column is the first to be different?”", "“The open side faces the greater number.”"],
    routine="Count the digits, line up the columns, compare from the left, shade the deciding column, write the sign, say the stem.",
    route=["Count the digits: different? More digits is greater.", "Same digits: line up the columns.", "Compare from the left; stop at the first difference.",
           "Write &lt;, &gt; or = and say the stem.", "Order: ascending or descending.", "Number line to check."],
    ido_watch=["<b>Compares the last digits:</b> “Start at the left.”", "<b>Turns the sign round:</b> “The open side faces the greater number.”"],
    talk="Partner A says the first column to look at. Partner B names the greater number and the sign.",
    wedo_watch=["<b>Orders 4,923 first in descending:</b> “Count its digits.”", "<b>Agrees with Tiny:</b> “Line up the columns.”"],
    stuck="Write both numbers in a place value table, one under the other. Shade the first column that differs.",
    indep="Check every student's first ★ problem within 2 minutes. Place value tables on the tables.",
    skip="Protect: comparing with &lt;, &gt;, = (★) and ordering. Leave the missing digits and Explain until secure.",
    exits=["&gt; and &lt;. Shows: compares 5- and 6-digit numbers.", "5,550, 50,500, 55,000. Shows: orders."],
    show="Show 7,489 &gt; 74,890. “What mistake is here? How do you know?”",
    stems="“The first column I look at is ___.” “___ is greater than ___, so ___ &gt; ___.”",
    support="Place value tables, place value counters, number lines.",
)
finish_warm(L, WARM4, "Place value chart for boxes 1, 2 and 4; multiplication chart for box 3.")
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
        N("In this problem we add place values.", "15,120.", ["Write each part in its column."], "Frame: “10,000 + 5,000 + 120 = 15,120.”",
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
        N("In this problem we compare test-style.", "726 &gt; 725 thousands; 96,1.. &lt; 96,2..", ["Find the first difference."], "Frame: “___ &gt; ___ because ___.”",
          "Place value table.", "Writing &gt; for the second. Response: “Hundreds: 1 or 2?”", tools=[{"k": "compare", "a": 96121, "b": 96211}]),
        N("In this problem we order.", "Greatest first: 45,985, 45,590, 45,006, 4,923.", ["Count digits.", "Compare hundreds."], "Frame: “Descending: greatest first.”",
          "Number line.", "Putting 4,923 first. Response: “Count its digits.”", tools=[NL_T(0, 50000, 10000)]),
        N("In this problem we check Tiny.", "7,489 has 4 digits, 74,890 has 5. False.", ["Count digits.", "Circle False."], "Frame: “It is false because ___.”",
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
        N("In this problem we check statements.", "True; False; True.", ["Check each."], "Frame: “It is false because ___.”", "Place value table.",
          "Circling True for 54,321 &gt; 543,210. Response: “Count digits.”", tell="“Check each line.”", tools=[PV6(543210)]),
        N("In this problem we find missing digits.", "439,500 &gt; 438,500 (9); 905,000 &lt; 915,000 (0).", ["Find the deciding column.", "Choose a digit."],
          "Frame: “The digit must be ___.”", "Try digits in a table.", "Writing 8 (equal). Response: “Must it be greater?”", tell="“Try a digit, then check.”",
          reveals="Reasons about the deciding column. Skip if overloaded.", tools=[PV6(439500)]),
        N("In this problem we explain.", "Hundreds: 2 &lt; 4, so 318,240 &lt; 318,420. Mo is right.", ["Line up.", "First difference: hundreds."],
          "Frame: “The first different column is ___.”", "Place value table.", "Saying wrong (4 &gt; 2 in the tens). Response: “Stop at the first difference.”",
          tell="“Name the column.”", reveals="Explains a comparison. Skip if overloaded.", tools=[PV6(318240)]),
    ],
    "exit": [
        N("In this problem we compare.", "&gt;; &lt;.", ["From the left."], "Read aloud.", "Read aloud; no prompting.", "Signs turned round. Note it.",
          reveals="Compares 5- and 6-digit numbers."),
        N("In this problem we order.", "5,550, 50,500, 55,000.", ["Smallest first."], "Read aloud.", "Read aloud.", "Putting 50,500 last. Note it.", reveals="Orders numbers."),
    ],
})
