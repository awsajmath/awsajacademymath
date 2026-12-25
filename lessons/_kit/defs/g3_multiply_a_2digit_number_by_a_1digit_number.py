"""G3 · Multiply a 2-digit number by a 1-digit number (G3 W18).
Sources: WRM Year 4 Spring Block 1 (Multiplication and division B) Step 9 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a Hundreds | Tens |
Ones chart with one row of place value counters for each group (defs/_yb24.pvc), and the written column method on an
H T O grid (defs/_yb39.cgrid): the expanded method with partial products labeled (2 × 4, 30 × 4) first, then the
short method with the exchanged digit small under the answer line."""
from defs._yb39 import (BOX, SFB, big, fr, vis, cgrid, padx, choices, mc, tf_rows, coins_svg, done, guide, C, Wb, COL_T, PV_T, MC_T, EQG_T)
from defs._yb24 import pvc
from lessons import SBOX

H = ("H", "T", "O")
CH = lambda t, o, k, **kw: padx(pvc([(0, t, o)] * k, n=3, sign="", cw=130, r=12, **kw), right=33)
EXP = lambda a, k, p1, p2, tot, ask=False: cgrid([str(a), str(k), p1, p2, tot], op={1: "×"}, lines=(1, 3, 4),
                                                 side={2: f"{a % 10} × {k}", 3: f"{a // 10 * 10} × {k}"})
SHORT = lambda a, k, ans, carry=None: cgrid([str(a), str(k), ans], op={1: "×"}, lines=(1, 2), carry=carry)

L = dict(
    id="G3_Multiply_2digit_by_1digit", warm_h=30, check_h=48,
    tools=["column", "pvchart", "multchart", "equalgroups"],
    grade="Grade 3",
    title="Multiply a 2-digit number by a 1-digit number",
    ican="I can multiply a 2-digit number by a 1-digit number: multiply the ones, multiply the tens, then add.",
    ccss="3.NBT.A.3, 4.NBT.B.5",
    wrm="WRM Year 4 · Spring Block 1 · Step 9",
    student_intro="In this lesson we will multiply a 2-digit number. We multiply the ones, then the tens, then add the parts.",
    warm4=[
        C("9 × 6 =", "54", "Multiply", "fluency"),
        Wb(f'Round 462 to the nearest 100.{big(BOX)}', "500", "Round 462 to the nearest 100.", "Place value", "last term"),
        Wb(f'Write 7/4 as a mixed number.{big(f"7/4 = {BOX} {SFB}")}', "1 3/4", "Write 7/4 as a mixed number.", "Fractions", "last month"),
        Wb(f'Find the total.{vis(coins_svg([50, 25, 25, 10], grade="Grade 2"))}{fr(f"QR {SBOX} and {SBOX} dh")}', "QR 1 and 10 dh",
           "Find the total: 50 dh, 25 dh, 25 dh and 10 dh.", "Money", "last month"),
    ],
    prereq=[
        dict(q=f'3 × 20 = ? Circle.{choices(["6", "23", "60"])}', a="60", slide="3 × 20 = ? 6, 23 or 60?"),
        dict(q=f'Break apart 34.{big(f"34 = {BOX} tens and {BOX} ones")}', a="3 tens and 4 ones", slide="34 = ___ tens and ___ ones"),
        dict(q=f'4 × 6 = ? Circle.{choices(["10", "24", "46"])}', a="24", slide="4 × 6 = ? 10, 24 or 46?"),
    ],
    intro=dict(
        vocab=[("partition", "split into tens and ones: 32 = 30 + 2"), ("partial product", "the answer for one part"),
               ("exchange", "swap 10 ones for 1 ten, or 10 tens for 1 hundred")],
        svg=EXP(32, 4, "8", "120", "128"),
        rule="Multiply the ones. Multiply the tens. Add the parts. Exchange when a column has 10 or more.",
        stem="___ ones × ___ = ___. ___ tens × ___ = ___. ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 21 × 4. Build 21 four times.", svg=CH(2, 1, 4), work=fr(f"21 × 4 = {BOX}"),
             a="1 × 4 = 4. 20 × 4 = 80. 4 + 80 = 84.",
             notes="SAY: “21 is 2 tens and 1 one. 4 rows: 21 four times.” Count the ones: 4 ones. Count the tens: 8 tens = 80. “4 + 80 = 84.” No exchange."),
        dict(wide=True, prompt="Find 32 × 4. Use the column method.", svg=EXP(32, 4, "8", "120", "128"), work=fr(f"32 × 4 = {BOX}"),
             a="2 × 4 = 8. 30 × 4 = 120. 8 + 120 = 128.",
             notes="SAY: “Start in the ones. 2 ones × 4 = 8 ones.” Write 8. “3 tens × 4 = 12 tens. 12 tens is 1 hundred and 2 tens: 120.” Write 120 under it. “Add the partial products: 128.” Point to the side labels: 2 × 4, 30 × 4."),
        dict(prompt="Find 24 × 4 with the short method.", svg=SHORT(24, 4, "96", carry={(2, 1): "1"}), work=fr(f"24 × 4 = {BOX}"),
             a="4 × 4 = 16: write 6, exchange 1 ten. 2 tens × 4 = 8 tens, + 1 = 9 tens. 96.",
             notes="SAY: “4 ones × 4 = 16 ones. 16 ones is 1 ten and 6 ones.” Write 6, the small 1 under the tens. “2 tens × 4 = 8 tens. Add the 1 ten: 9 tens.” 96. ASK: “What is the same as the expanded method?” (16 + 80 = 96.)"),
    ],
    wedo=[
        dict(prompt="Badr builds 32 five times. Find 5 × 32.", svg=CH(3, 2, 5), work=fr(f"5 × 32 = {BOX}"),
             a="10 ones = 1 ten. 15 tens + 1 ten = 16 tens = 160.",
             notes="Partners count: 10 ones, exchange for 1 ten. 15 tens and 1 more: 16 tens. 16 tens = 1 hundred and 6 tens: 160."),
        dict(prompt="Find 6 × 28. Complete the column method.", svg=EXP(28, 6, "??", "???", "???"), work="",
             a="48, 120, 168",
             notes="ASK: “8 ones × 6?” (48.) “20 × 6?” (120.) “Add the partial products.” (168.)"),
        dict(prompt="Amal says, “8 × 42 = 326.” Do you agree?", svg=SHORT(42, 8, "???"), work=choices(["Agree", "Disagree"]),
             a="Disagree. 2 × 8 = 16: write 6, exchange 1 ten. 4 tens × 8 = 32 tens, + 1 = 33 tens. 336.",
             notes="ASK: “2 ones × 8?” (16.) “Where does the 1 ten go?” Amal forgot the exchanged ten. 33 tens: 336."),
        dict(prompt="Tickets cost QR 5 each. 56 tickets are sold. How much money is that?", work=fr(f"QR {BOX}"),
             a="56 × 5: 6 × 5 = 30, 50 × 5 = 250, 30 + 250 = 280. QR 280.",
             notes="ASK: “Add or multiply? Why?” (56 groups of 5.) Break apart: 6 × 5 = 30, 50 × 5 = 250. 280. Answer in riyals: QR 280."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 4 × 23. Use the chart.", svg=CH(2, 3, 4), work=fr(f"4 × 23 = {BOX}"), a="92 (12 + 80)"),
        dict(stars=1, prompt="Find 3 × 27. Complete the column method.", svg=EXP(27, 3, "??", "??", "??"), work="", a="21, 60, 81"),
        dict(stars=1, prompt="Find the answer.", work=big("52 × 5 ="), calc=True, a="260"),
        dict(stars=2, prompt="Find the answer.", work=big("38 × 6 ="), calc=True, a="228"),
        dict(stars=2, prompt="Find 45 × 9 in columns.", svg=SHORT(45, 9, "???"), work="", a="405 (45 ones = 4 tens 5 ones; 36 + 4 = 40 tens)"),
        dict(stars=2, prompt="29 × 8 = ? Circle the answer.", work=mc(["232", "162", "1,672", "37"]), a="a) 232"),
        dict(stars=3, prompt="Reem buys 8 bunches of flowers. Each bunch has 17 flowers. She gives 20 flowers to Noor. How many flowers does Reem have now?",
             work=True, a="8 × 17 = 136. 136 − 20 = 116 flowers."),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("4 × 25 = 100", "3 × 46 = 128"), a="True. False (3 × 46 = 138)."),
    ],
    exit=[
        dict(prompt="Find the answer.", work=big("34 × 6 ="), calc=True, a="204 (24 + 180)"),
        dict(prompt="Find 71 × 3 in columns.", svg=SHORT(71, 3, "???"), work="", a="213"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 9 · Multiply a 2-digit number by a 1-digit number"
L["guide_url"] = "https://drive.google.com/file/d/11XCTq1iUBqoW2OuUDNFzRt75e8NOyp-i/view"
L["guide"] = guide(
    one="Multiply a 2-digit number by a 1-digit number by breaking apart into tens and ones, multiplying each part, then adding the partial products: “___ ones × ___, ___ tens × ___, then add the parts.”",
    dnm="Start in the ones. 3 tens × 4 is 12 TENS = 120, not 12. Exchange when a column has 10 or more.",
    model="Place value counters in a chart (one row per group) beside the expanded column method with partial products; then the short method.",
    avoid="Jumping to the short method before the expanded method makes sense. Dropping the 0 on the tens product.",
    rotate="multiply facts (fluency), rounding (last term), improper fractions (last month), money (last month)",
    checks=["3 × 20 = 60 from 3 × 2 = 6.", "34 = 3 tens and 4 ones.", "4 × 6 = 24."],
    gate="if a student cannot say 3 × 20 = 60 from 3 × 2 = 6, stay here: 2 × 4, then 2 × 40, with counters (instructional assistant pre-teach).",
    vocab=[("partition", "split into tens and ones"), ("partial product", "the answer for one part"), ("exchange", "swap 10 for 1 of the next column")],
    words=["“Break it apart: how many tens, how many ones?”", "“Start in the ones column. What is ones × ___?”",
           "“Now the tens. Do we need to exchange?”", "“Add the parts. What is the total?”"],
    routine="Read it, build it in the chart, say each part, record it, add and check.",
    route=["21 × 4 in the chart: no exchange, 84.", "32 × 4 expanded: 8 + 120 = 128.", "24 × 4 short: 16 ones, exchange 1 ten, 96."],
    ido_watch=["<b>Tens as ones</b> (30 × 4 = 12): “3 TENS × 4 = 12 tens = 120.”", "<b>Forgets to add the parts:</b> “Now add the partial products.”"],
    talk="Partner A says the ones step, partner B says the tens step, both add. Swap each problem.",
    wedo_watch=["<b>Forgets the exchanged ten</b> (Amal, 326): “Where did the 1 ten go?”", "<b>Adds instead of multiplying</b> (56 + 5): “56 groups of 5.”"],
    stuck="Back to the expanded method: write the 2 partial products before the short method. Give a multiplication chart.",
    indep="Check every student's first ★ problem within 2 minutes. Place value counters, charts and a multiplication chart on the tables.",
    skip="Protect: break apart, multiply each part, add (★ problems). Leave the ★★★ 2-step flowers problem until the method is secure.",
    exits=["34 × 6 = 204. Shows: multiplies each part and exchanges.", "71 × 3 = 213. Shows: the column method with place value."],
    show="Show 43 × 3 in a chart. “Which column do we start in? Do we exchange?” (Ones first; 12 tens = 1 hundred 2 tens; 129.)",
    stems="“32 is 3 tens and 2 ones.” “2 ones × 4 is 8 ones.” “3 tens × 4 is 12 tens, so I exchange for 1 hundred.” “8 + 120 is 128.”",
    support="Place value counters, an H T O chart, grid paper, a multiplication chart.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we multiply by a multiple of 10.", point="3 × 2 = 6, so 3 × 2 tens = 6 tens = 60.", ell="Frame: “3 × 2 tens = ___ tens.”",
         tier2="3 rows of 2 ten counters.", watch="Circling 6. Response: “6 what? 6 tens.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach.",
         tools=[PV_T(60, H), MC_T(3)]),
    dict(intro="In this problem we break apart 34.", point="34 = 3 tens and 4 ones = 30 + 4.", ell="Frame: “34 is ___ tens and ___ ones.”",
         tier2="Build 34 with counters.", watch="Writing 4 tens. Response: “Which digit is in the tens place?”", tools=[PV_T(34, H)]),
    dict(intro="In this problem we recall a fact.", point="4 × 6 = 24.", ell="Frame: “4 × 6 = ___.”", tier2="Multiplication chart: column 4, down to 6.",
         watch="Circling 10 (adds). Response: “× means groups of.”", tools=[MC_T(4)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we find 21 × 4 with counters.", point="4 rows of 21: 4 ones and 8 tens. Multiplying is the same as 4 equal groups.",
         steps=["Build 21 in 4 rows.", "Ones: 1 × 4 = 4.", "Tens: 2 tens × 4 = 8 tens = 80.", "4 + 80 = 84."],
         say="“Count the ones. Count the tens.”", student="“1 one × 4 is 4 ones. 2 tens × 4 is 8 tens.”",
         ell="Point to the ones column, then the tens column.", tier2="Real counters on a paper chart.",
         watch="Writing 8 for the tens. Response: “8 tens is 80.”", tools=[PV_T(84, H), EQG_T(4, 21)]),
    dict(intro="In this problem we find 32 × 4 with the expanded method.", point="Each partial product sits in its place: 8 ones, then 12 tens = 120. The chart shows why there is a 0 in 120.",
         steps=["2 × 4 = 8. Write 8.", "30 × 4 = 120. Write 120.", "Add: 8 + 120 = 128."],
         say="“3 tens × 4 is 12 tens. 12 tens is 120.”", student="“2 ones × 4 is 8 ones. 3 tens × 4 is 12 tens.”",
         ell="Frame: “___ tens × 4 = ___ tens.”", tier2="Build 32 four times and exchange 10 tens for 1 hundred.",
         watch="Writing 12 for 30 × 4. Response: “3 TENS × 4. Put 0 in the ones.”", tools=[COL_T("×", "32", "4"), PV_T(128, H)]),
    dict(intro="In this problem we find 24 × 4 with the short method.", point="The short method does the same 2 steps in one line: 16 ones becomes 6 ones and 1 ten.",
         steps=["4 × 4 = 16. Write 6. Exchange 1 ten.", "2 tens × 4 = 8 tens.", "8 tens + 1 ten = 9 tens.", "Answer: 96."],
         say="“16 ones is 1 ten and 6 ones.”", student="“I exchange 10 ones for 1 ten.”",
         ell="Point to the small 1 as you say “exchange”.", tier2="Show the expanded method beside it: 16 + 80.",
         watch="Writing 86 (forgets the 1). Response: “Add the exchanged ten.”", tools=[COL_T("×", "24", "4")]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we find 5 × 32 with counters.", point="10 ones make 1 ten; 16 tens make 1 hundred and 6 tens: 160.",
         steps=["Count the ones: 10. Exchange for 1 ten.", "Count the tens: 15 + 1 = 16.", "16 tens = 160."],
         ell="Partners say the stem in turn.", tier2="Real counters; physically exchange.", watch="Writing 1,510. Response: “10 ones is 1 ten. Exchange.”",
         tools=[PV_T(160, H), EQG_T(5, 32)]),
    dict(intro="In this problem we find 6 × 28 with the expanded method.", point="8 × 6 = 48 and 20 × 6 = 120; 48 + 120 = 168.",
         steps=["8 × 6 = 48.", "20 × 6 = 120.", "48 + 120 = 168."],
         ell="Frame: “8 ones × 6 = ___.”", tier2="Multiplication chart, column 6.", watch="Writing 12 for 20 × 6. Response: “2 tens × 6 = 12 tens.”",
         tools=[COL_T("×", "28", "6")]),
    dict(intro="In this problem we check Amal's answer.", point="2 × 8 = 16 gives an exchanged ten; 32 tens + 1 ten = 33 tens. 336.",
         steps=["2 × 8 = 16: write 6, exchange 1.", "4 tens × 8 = 32 tens.", "32 + 1 = 33 tens. 336. Disagree."],
         ell="Frame: “I disagree because ___.”", tier2="Expanded method: 16 + 320.", watch="Agreeing. Response: “Check the ones: 2 × 8.”",
         tools=[COL_T("×", "42", "8")]),
    dict(intro="In this problem we find the money for 56 tickets.", point="56 tickets at QR 5 is 56 groups of 5: 30 + 250 = 280.",
         steps=["Choose multiply: 56 × 5.", "6 × 5 = 30.", "50 × 5 = 250.", "QR 280."],
         ell="Pre-teach “cost” and “sold”. Frame: “That is QR ___.”", tier2="Count in 5s for the ones part.", watch="Adding 56 + 5. Response: “56 groups of 5.”",
         tools=[COL_T("×", "56", "5"), MC_T(5)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we find 4 × 23 with the chart.", point="12 ones = 1 ten 2 ones; 8 tens + 1 ten = 9 tens. 92.",
         steps=["1. Count the ones: 12.", "2. Exchange 10 ones for 1 ten.", "3. Count the tens: 9.", "4. Write 92."],
         tell="“12 ones: can you exchange?”", ell="Frame: “There are ___ tens and ___ ones.”", tier2="Real counters on a chart.",
         watch="Writing 812. Response: “One digit in each column. Exchange.”", tools=[PV_T(92, H), EQG_T(4, 23)]),
    dict(intro="In this problem we complete the expanded method for 3 × 27.", point="7 × 3 = 21, 20 × 3 = 60, 21 + 60 = 81.",
         steps=["1. 7 × 3 = 21.", "2. 20 × 3 = 60.", "3. 21 + 60 = 81."],
         tell="“Read the labels at the side.”", ell="Frame: “7 ones × 3 = ___.”", tier2="Multiplication chart.",
         watch="Writing 6 for 20 × 3. Response: “2 tens × 3 = 6 tens = 60.”", tools=[COL_T("×", "27", "3", "manual")]),
    dict(intro="In this problem we find 52 × 5 on the grid.", point="2 × 5 = 10, 50 × 5 = 250, 260.",
         steps=["1. Write 52 and × 5 in columns.", "2. Ones: 10. Write 0, exchange 1.", "3. Tens: 25 + 1 = 26 tens.", "4. 260."],
         tell="“Ones under ones on the grid.”", ell="Say each step aloud.", tier2="Expanded method first.",
         watch="Writing 2,510. Response: “10 ones: exchange.”", tools=[COL_T("×", "52", "5", "manual")]),
    dict(intro="In this problem we find 38 × 6 on the grid.", point="48 ones = 4 tens 8 ones; 18 tens + 4 = 22 tens. 228.",
         steps=["1. 8 × 6 = 48: write 8, exchange 4.", "2. 3 tens × 6 = 18 tens.", "3. 18 + 4 = 22 tens.", "4. 228."],
         tell="“Look out: the exchange is 4 tens, not 1.”", ell="Frame: “I exchange ___ tens.”", tier2="Expanded: 48 + 180.",
         watch="Adding 1 instead of 4 (198). Response: “48 ones is 4 tens.”", tools=[COL_T("×", "38", "6", "manual")]),
    dict(intro="In this problem we find 45 × 9 in columns.", point="45 ones = 4 tens 5 ones; 36 tens + 4 = 40 tens = 4 hundreds. 405.",
         steps=["1. 5 × 9 = 45: write 5, exchange 4.", "2. 4 tens × 9 = 36 tens.", "3. 36 + 4 = 40 tens.", "4. Write 405."],
         tell="“40 tens: write 0 tens and 4 hundreds.”", ell="Point to each column as you say it.", tier2="Expanded: 45 + 360.",
         watch="Writing 45 (drops the hundreds). Response: “40 tens is 4 hundreds.”", tools=[COL_T("×", "45", "9", "manual")]),
    dict(intro="In this problem we choose the answer.", point="29 × 8: 72 + 160 = 232. 37 adds; 1,672 writes 16 and 72 side by side.",
         steps=["1. 9 × 8 = 72.", "2. 20 × 8 = 160.", "3. 72 + 160 = 232.", "4. Circle a)."],
         tell="“Estimate: 30 × 8 = 240. Which answer is close?”", ell="Read the choices aloud.", tier2="Expanded method on grid paper.",
         watch="Circling 1,672. Response: “Add the partial products.”", tools=[COL_T("×", "29", "8")]),
    dict(intro="In this problem we find how many flowers Reem has now.", point="2 steps: multiply to find all the flowers, then subtract the 20 given away.",
         steps=["1. 8 × 17 = 136.", "2. 136 − 20 = 116.", "3. Write 116 flowers."],
         tell="“Two steps. Find all the flowers first.”", ell="Pre-teach “bunch”. Frame: “Reem has ___ flowers now.”",
         tier2="Draw 8 bars of 17.", watch="Stopping at 136. Response: “Re-read: she gives 20 away.”", reveals="Plans 2 steps.",
         tools=[COL_T("×", "17", "8"), COL_T("-", "136", "20")]),
    dict(intro="In this problem we decide true or false.", point="4 × 25 = 100 is true. 3 × 46 = 18 + 120 = 138, so false.",
         steps=["1. 4 × 25 = 100. True.", "2. 3 × 46: 18 + 120.", "3. 138 is not 128. False."],
         tell="“Work out each one. Do not guess.”", ell="Frame: “It is false because ___.”", tier2="Expanded method.",
         watch="Circling True for 128 (forgot the exchanged ten). Response: “6 × 3 = 18: exchange 1 ten.”", reveals="Checks a statement.",
         tools=[COL_T("×", "46", "3")]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we find 34 × 6.", point="24 + 180 = 204.", ell="Read the task aloud once.", tier2="Grid paper only.",
         watch="194 (no exchange) or 1,824. Note it.", reveals="Multiplies each part and exchanges.", tools=[COL_T("×", "34", "6")]),
    dict(intro="In this problem we find 71 × 3 in columns.", point="3 + 210 = 213.", ell="Read the task aloud once.", tier2="No prompting.",
         watch="Writing 21 for the tens (2,13). Note it.", reveals="Uses place value in the column method.", tools=[COL_T("×", "71", "3")]),
]): p["g"] = g

done(L, ["multiply facts", "rounding", "improper fractions", "money"],
     "Read the boxes aloud. Have a multiplication chart, a number line 400 to 500, fraction strips and play coins.",
     dict(intro="In this lesson we will multiply a 2-digit number. We multiply the ones, then the tens, then add the parts.",
          point="32 × 4 is 4 groups of 32. Each group has 3 tens and 2 ones, so we multiply each part and add. The chart shows why 3 tens × 4 is 120.",
          ell="Pre-teach 3 words: break apart (split hands apart), partial product (point to one row), exchange (swap gesture).",
          student="“___ ones × ___ = ___. ___ tens × ___ = ___. ___ + ___ = ___.” Choral, partner, alone.",
          tier2="Place value counters in a chart beside the written method. Give a multiplication chart so facts do not block the method.",
          watch="Students who write 12 for 3 tens × 4. Response: “12 what? 12 tens. That is 120.”"))


# ---------- Visual / concrete support card for every problem (QA 27 Nov) ----------
from lessons import _gd as _gd0
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


def MS(n, m, ideas=None, extra=()):
    """support for n × m: place value counters in rows, then the expanded column method."""
    t, o = n // 10, n % 10
    ones, tens = o * m, t * m
    ex = (f" Exchange 10 ones for 1 ten." if ones >= 10 else "")
    return S([f"Build {n} with {t} ten counters and {o} one counters.", f"Make {m} rows: {n} {m} times.",
              f"Count the ones: {ones}.{ex}", f"Count the tens: {tens} tens = {tens * 10}.", f"Add the parts: {ones} + {tens * 10} = {n * m}."],
             [f"Draw an H T O chart with {m} rows of {n}.", f"Write the partial products: {o} × {m} = {ones} and {t * 10} × {m} = {tens * 10}.", f"Add: {n * m}."],
             f"“Ones first, then tens. {t} tens × {m} is {tens} tens, so {tens * 10}.”",
             ideas or f"Use a multiplication chart for {o} × {m} and {t} × {m}.",
             [EQG_T(m, n), COL_T("×", str(n), str(m))] + list(extra))


_SUP = {
    "prereq": [
        S(["Make 3 groups of 2 ten counters.", "Count the tens: 6 tens.", "6 tens is 60."], ["Draw 3 rows of 2 ten rods.", "Count in 10s: 10, 20 ... 60."],
          "“3 × 2 = 6, so 3 × 2 tens = 6 tens = 60.”", "Say it as tens: 3 times 2 tens.", [EQG_T(3, 20), PV_T(60, H)]),
        S(["Build 34 with 3 ten counters and 4 one counters.", "Count the tens: 3. Count the ones: 4."], ["Draw a T O chart.", "Write 3 in T and 4 in O."],
          "“The 3 is in the tens place: 3 tens.”", "Say: 34 is 30 and 4.", [PV_T(34, H)]),
        S(["Make 4 groups of 6 counters.", "Count in 6s: 6, 12, 18, 24."], ["Draw an array: 4 rows of 6 dots.", "Count each row."],
          "“4 × 6 is 4 groups of 6, not 4 + 6.”", "Double 2 × 6 = 12: 24.", [EQG_T(4, 6), MC_T(4)]),
    ],
    "ido": [MS(21, 4), MS(32, 4), MS(24, 4, "Show the expanded method beside it: 16 + 80 = 96.")],
    "wedo": [MS(32, 5), MS(28, 6), MS(42, 8, "Do the expanded method first: 16 + 320 = 336. Compare with Amal's 326."),
             S(["Build 56 with 5 ten counters and 6 one counters, 5 times.", "Count the ones: 30. Count the tens: 25 tens = 250.", "Add: QR 280."],
               ["Draw a bar with 5 equal parts of 56.", "Write 6 × 5 = 30 and 50 × 5 = 250.", "Add: 280."],
               "“56 tickets at QR 5 each is 56 groups of 5. Multiply.”", "Count in 5s for 6 tickets first: 30.", [COL_T("×", "56", "5"), MC_T(5)])],
    "youdo": [MS(23, 4), MS(27, 3), MS(52, 5), MS(38, 6), MS(45, 9, "40 tens is 4 hundreds: put 4 hundreds in the H column."),
              MS(29, 8, "Estimate first: 30 × 8 = 240. Which answer is close?"),
              S(["Make 8 bunches of 17 straws: tens and ones.", "Count all: 136.", "Give away 20 straws. Count what is left: 116."],
                ["Draw a bar of 8 parts of 17: total 136.", "Draw a second bar: 136 split into 20 and ?.", "Find ?: 116."],
                "“2 steps: multiply to find all the flowers, then take away 20.”", "Do step 1, check it, then step 2.",
                [EQG_T(8, 17), {"k": "barmodel", "mode": "partwhole", "whole": 136, "parts": [20, "?"], "answer": 116}]),
              MS(46, 3, "Check row 1 with 4 groups of 25 counters: 100.")],
    "exit": [MS(34, 6, "Exit ticket: support only after the student tries alone."), MS(71, 3, "Exit ticket: support only after the student tries alone.")],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _gd0(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 6.", steps=["9 × 6 is 9 groups of 6.", "10 × 6 = 60.", "Take away 1 group of 6: 54."],
         point="9 groups is 1 group less than 10 groups: 60 − 6 = 54.", ell="Frame: “9 × 6 = ___.”", tier2="Give a multiplication chart, 6s column.",
         watch="Writing 15 (9 + 6). Response: “× means groups of.”", tools=[MC_T(6), EQG_T(9, 6)],
         support=S(["Make 9 groups of 6 counters.", "Count in 6s: 6, 12 ... 54."], ["Draw 10 rows of 6 dots.", "Cross out 1 row.", "60 − 6 = 54."],
                   "“10 sixes is 60. 9 sixes is 1 six less.”", "Use 9 × 6 = 6 × 9 on the chart.", [EQG_T(9, 6)])),
    _gd0(intro="In this box we round 462 to the nearest 100.", steps=["462 is between 400 and 500.", "Look at the tens digit: 6.", "6 is 5 or more: 500."],
         point="462 is past the halfway mark 450, so it is closer to 500.", ell="Frame: “462 rounds to ___.”", tier2="Give a 400 to 500 number line.",
         watch="Writing 400 or 460. Response: “Nearest 100: the answer ends in 00. Is it past 450?”",
         tools=[{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [462]}],
         support=S(["Walk a floor line from 400 to 500.", "Stand on 462.", "Halfway is 450. You are past it."], ["Draw a line 400 to 500 with 450 in the middle.", "Mark 462."],
                   "“Past halfway goes to the next hundred.”", "Use base 10: 4 hundreds, 6 tens, 2 ones. Is 6 tens nearer 0 tens or 10 tens?",
                   [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [462]}])),
    _gd0(intro="In this box we write 7 fourths as a mixed number.", steps=["4 fourths make 1 whole.", "7 fourths is 4 fourths and 3 fourths.", "Write 1 and 3 fourths."],
         point="4 fourths make 1 whole, so 7 fourths is 1 whole and 3 fourths more.", ell="Frame: “7 fourths is 1 and ___ fourths.”", tier2="Give fourths strips.",
         watch="Writing 1 and 7 fourths. Response: “Take 4 fourths out to make the whole. What is left?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}],
         support=S(["Take 7 fourth pieces.", "Fill a fourths strip with 4: 1 whole.", "Put the 3 left on a new strip."], ["Draw 2 bars in 4 parts.", "Shade 7 parts: fill the first bar first."],
                   "“4 fourths make 1 whole.”", "Count the pieces aloud: 1 fourth ... 4 fourths is 1 whole.", [{"k": "mixedfrac", "whole": 1, "num": 3, "den": 4, "show": "mixed"}])),
    _gd0(intro="In this box we find the total of the coins.", steps=["50 dh + 25 dh + 25 dh = 100 dh = QR 1.", "Add 10 dh.", "Write QR 1 and 10 dh."],
         point="100 dh make QR 1, so 110 dh is QR 1 and 10 dh.", ell="Frame: “The total is QR ___ and ___ dh.”", tier2="Give play coins.",
         watch="Writing 4 (counting coins) or 110 QR. Response: “100 dh make QR 1.”", tools=[{"k": "coins", "coins": [50, 25, 25, 10], "grade": "Grade 2", "total": False}],
         support=S(["Put down 50 dh, 25 dh, 25 dh, 10 dh.", "Count on: 50, 75, 100, 110.", "Swap 100 dh for a QR 1 note."], ["Draw the 4 coins.", "Ring the coins that make 100 dh.", "Write QR 1 and 10 dh."],
                   "“100 dh is QR 1.”", "Use a QR 1 note to swap the 100 dh.", [{"k": "coins", "coins": [50, 25, 25, 10], "grade": "Grade 2", "total": False}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: 2-digit x 1-digit with products over 100 (6 x 28) is Grade 4 (4.NBT.B.5); Grade 3 multiplies within 100 and 1-digit x multiples of 10 (3.OA.C.7, 3.NBT.A.3)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('ido', 1)], 46, 150)
