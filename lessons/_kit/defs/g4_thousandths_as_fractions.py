"""G4 · Thousandths as fractions (G4 W18).
Sources: WRM Year 5 Spring Block 3 (Decimals and percentages) Step 5 worksheet, TA pre-teach, answers, true or false,
lesson notes and its Guide D teaching guide (Curriculum Hub; the teaching slides did not convert, the guide and the
lesson notes give the slide sequence). Pictures are redrawn (defs/_yb39.py): a thousandths grid (10 columns =
tenths, 10 boxes in a column = hundredths, 10 slivers in a box = thousandths) and a place value chart of tenths,
hundredths and thousandths with counters labeled as stacked fractions. Guide D: stay in fraction form (decimals for
thousandths are the next step)."""
from defs._yb39 import (BOX, SFB, big, fr, vis, NC, hgrid, kgrid, pvd, row, choices, mc, tf_rows, done, guide, C, Wb, DG_T, PV_T)

FD = lambda d: f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{d}</span></span>'
K = lambda n: kgrid(n, cell=30)
TH = ["t", "h", "th"]
PV = lambda a, b, c: pvd(TH, [a, b, c], frac=True, cw=150, r=20)
PART = f"{FD(10)} + {FD(100)} + {FD(1000)}"
PT = lambda d: PV_T(d, ("O", "t", "h", "th"))

L = dict(
    id="G4_Thousandths_as_fractions", warm_h=30, check_h=48,
    tools=["pvchart", "decimalgrid", "fractionbar"],
    grade="Grade 4",
    title="Thousandths as fractions",
    ican="I can read, write and break apart thousandths as fractions.",
    ccss="4.NF.C.6, 5.NBT.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 5",
    student_intro="In this lesson we will split 1 whole into 1,000 equal parts. Each part is 1 thousandth.",
    warm4=[
        C("7 × 7 =", "49", "Multiply", "fluency"),
        Wb(f'Round 46,382 to the nearest 1,000.{big(BOX)}', "46,000", "Round 46,382 to the nearest 1,000.", "Place value", "last term"),
        Wb(f'Which is greater? Circle.{choices(["1/3", "1/5"])}', "1/3", "Which is greater: 1/3 or 1/5?", "Fractions", "earlier grade"),
        Wb(f'Is 48 a multiple of 6? Circle.{choices(["Yes", "No"])}', "Yes (6 × 8 = 48)", "Is 48 a multiple of 6?", "Multiples", "last term"),
    ],
    prereq=[
        dict(q=f'10 hundredths = ? Circle.{choices(["1 tenth", "10 tenths", "1 whole"])}', a="1 tenth", slide="10 hundredths = 1 tenth, 10 tenths or 1 whole?"),
        dict(q=f'Which is greater? Circle.{choices(["3/10", "3/100"])}', a="3/10", slide="Which is greater: 3/10 or 3/100?"),
        dict(q=f'Complete.{big(f"1/10 = {FD(100)}")}', a="10/100", slide="1/10 = ___ hundredths"),
    ],
    intro=dict(
        vocab=[("thousandths", "1 whole split into 1,000 equal parts"), ("partition", "split into tenths, hundredths and thousandths"),
               ("equivalent", "worth the same: 1/100 = 10/1000")],
        svg=row(K(143), PV(1, 4, 3), gap=30),
        rule="1 whole = 1,000 thousandths. 10 thousandths make 1 hundredth. 10 hundredths make 1 tenth.",
        stem="___ thousandths = ___ tenths + ___ hundredths + ___ thousandths.",
    ),
    ido=[
        dict(prompt="The grid is 1 whole. What fraction is shaded?", svg=K(6), work=big(SFB), a="6/1000",
             notes="SAY: “The whole is split into 1,000 equal parts. One thin part is 1/1000.” Count: 6. “6 parts out of 1,000: 6/1000.”"),
        dict(prompt="What fraction is shaded? Count columns, boxes, then thin parts.", svg=K(149), work=big(SFB), a="149/1000",
             notes="ASK: “Do we count all 149 parts?” (No.) “1 column is 100. 1 box is 10.” Count: 100, then 4 boxes: 140, then 9 thin parts: 149. “149/1000.”"),
        dict(prompt="Break apart 143/1000.", svg=PV(1, 4, 3), work=big(f"143/1000 = {PART}"), a="1/10 + 4/100 + 3/1000",
             notes="SAY: “1 tenth counter, 4 hundredth counters, 3 thousandth counters.” “143/1000 = 1/10 + 4/100 + 3/1000.” Link: 1 tenth is 100 thousandths, 4 hundredths are 40 thousandths."),
    ],
    wedo=[
        dict(prompt="What fraction is shaded?", svg=K(22), work=big(SFB), a="22/1000",
             notes="Partners: “2 boxes is 20. And 2 thin parts: 22.” “22/1000.”"),
        dict(prompt="Write the fraction. Then break it apart.", svg=PV(2, 0, 6), work=big(f"{SFB} = {PART}"), a="206/1000 = 2/10 + 0/100 + 6/1000",
             notes="ASK: “How many hundredths?” (0.) “206/1000 = 2/10 + 0/100 + 6/1000.” The 0 holds the hundredths place."),
        dict(prompt="Saad says, “9/1000 is greater than 1/100, because 9 is greater than 1.” Do you agree?",
             work=choices(["Agree", "Disagree"]) + big(f"1/100 = {FD(1000)}"), a="Disagree. 1/100 = 10/1000, and 10/1000 > 9/1000.",
             notes="ASK: “How many thousandths make 1 hundredth?” (10.) “So 1/100 = 10/1000. Compare 10 thousandths and 9 thousandths.” Saad compared numerators with different denominators."),
        dict(prompt="Break apart 245/1000 another way. Complete.", work=big(f"245/1000 = 2/10 + 3/100 + {FD(1000)}"), a="15/1000",
             notes="SAY: “Exchange 1 hundredth for 10 thousandths.” 4 hundredths become 3 hundredths; 5 thousandths become 15 thousandths. Check: 200 + 30 + 15 = 245."),
    ],
    youdo=[
        dict(stars=1, prompt="What fraction is shaded?", svg=K(35), work=big(SFB), a="35/1000"),
        dict(stars=1, prompt="What fraction is shaded?", svg=K(310), work=big(SFB), a="310/1000"),
        dict(stars=1, prompt="Write the fraction. Then break it apart.", svg=PV(3, 5, 2), work=big(f"{SFB} = {PART}"), a="352/1000 = 3/10 + 5/100 + 2/1000"),
        dict(stars=2, prompt="Break apart.", work=big(f"685/1000 = {PART}"), a="6/10 + 8/100 + 5/1000"),
        dict(stars=2, prompt="Complete.", work=big(f"1/100 = {FD(1000)}") + big(f"3/10 = {FD(1000)}"), a="10/1000 and 300/1000"),
        dict(stars=2, prompt="Which is greater than 1/100? Circle.", work=mc(["9/1000", "15/1000", "1/1000", "5/1000"]), a="b) 15/1000 (1/100 = 10/1000)"),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("4/10 = 400/1000", "7/1000 > 1/100"), a="True. False (1/100 = 10/1000 > 7/1000)."),
        dict(stars=3, prompt="Break apart 136/1000 another way. Complete.", work=big(f"136/1000 = 1/10 + 2/100 + {FD(1000)}"), a="16/1000"),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 243/1000.", work=big(f"243/1000 = {PART}"), a="2/10 + 4/100 + 3/1000"),
        dict(wide=True, prompt="Which is greater: 1/100 or 7/1000? Circle. Then complete.", work=choices(["1/100", "7/1000"]) + big(f"1/100 = {FD(1000)}"),
             a="1/100, because 1/100 = 10/1000 and 10/1000 > 7/1000"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 5 · Thousandths as fractions"
L["guide_url"] = "https://drive.google.com/file/d/1by8IUzXZAgXulesC16mFKS93wynkYa4Z/view"
L["guide"] = guide(
    one="A thousandth is 1 of 1,000 equal parts of a whole, so a 3-digit numerator over 1000 partitions into tenths, hundredths and thousandths: “___ thousandths = ___ tenths + ___ hundredths + ___ thousandths.”",
    dnm="10 thousandths = 1 hundredth, so 1/100 = 10/1000 and 9/1000 is LESS than 1/100. Stay in fraction form: decimals for thousandths come next lesson.",
    model="The thousandths grid (column = tenth, box = hundredth, thin part = thousandth), then place value counters for tenths, hundredths and thousandths.",
    avoid="Writing decimals (0.006) in this lesson. Comparing numerators with different denominators. Counting every thin part.",
    rotate="multiply facts (fluency), rounding (last term), compare unit fractions (earlier grade), multiples (last term)",
    checks=["10 hundredths = 1 tenth.", "3/10 is greater than 3/100.", "1/10 = 10/100."],
    gate="if 10 hundredths = 1 tenth is not secure, thousandths will not make sense: re-establish the hundred square first (instructional assistant pre-teach).",
    vocab=[("thousandths", "1 of 1,000 equal parts"), ("partition", "split into tenths, hundredths and thousandths"), ("equivalent", "worth the same")],
    words=["“The whole is split into 1,000 equal parts. What is one part worth?”", "“How many thousandths make one hundredth?” (10)",
           "“Do you need to count all 149 parts? What could you count instead?”", "“Break it apart: how many tenths, hundredths and thousandths?”"],
    routine="Read it, model it on the chart, say the structure, write the way to break apart, find a second way.",
    route=["6/1000 on the grid.", "149/1000: count a column (100), boxes (10), thin parts (1).", "143/1000 = 1/10 + 4/100 + 3/1000 with counters."],
    ido_watch=["<b>Counts all 149 parts one by one:</b> “One column is 100. One box is 10.”", "<b>Reads 1/1000 as a hundredth:</b> point to the thin part, then to a box."],
    talk="Partner A builds the number with counters, partner B writes the way to break apart. Swap, then find a second way to break apart.",
    wedo_watch=["<b>9/1000 > 1/100 (Saad):</b> “Change 1/100 to thousandths: 10/1000.”", "<b>Only one way to break apart possible:</b> “Swap 1 hundredth for 10 thousandths.”"],
    stuck="Simpler numbers first (6/1000, 22/1000). Forced choice: “Is 1/100 the same as 10/1000?”",
    indep="Check every student's first ★ problem within 2 minutes. Thousandths grids and place value counters on the tables.",
    skip="Protect: read, shade and break apart into tenths, hundredths and thousandths. Leave the non-standard ways to break apart (★★★) until the standard one is secure.",
    exits=["243/1000 = 2/10 + 4/100 + 3/1000. Shows: the standard way to break apart.", "1/100 > 7/1000 because 1/100 = 10/1000. Shows: compares by equivalence."],
    show="Saad says: “9/1000 is greater than 1/100.” “Agree? Prove it with equivalent fractions.” (1/100 = 10/1000 > 9/1000.)",
    stems="“___ parts out of 1,000 are shaded, so it is ___ thousandths.” “Ten thousandths equal one hundredth.” “1/100 is the same as 10/1000.”",
    support="Thousandths grids, a hundred square, a place value chart to thousandths, place value counters.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we exchange hundredths.", point="10 hundredths make 1 tenth.", ell="Frame: “10 hundredths = 1 ___.”",
         tier2="Hundred square: 1 column = 10 squares.", watch="Circling 10 tenths. Response: “10 squares fill 1 column: 1 tenth.”",
         stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.", tools=[DG_T(10)]),
    dict(intro="In this problem we compare tenths and hundredths.", point="3 tenths = 30 hundredths, so 3/10 is greater than 3/100.", ell="Frame: “___ is greater than ___.”",
         tier2="Shade 3 columns and 3 squares on a hundred square.", watch="Saying 3/100 (bigger denominator). Response: “Shade both. Which covers more?”", tools=[DG_T(30, 3)]),
    dict(intro="In this problem we write an equivalent fraction.", point="1 tenth is 10 hundredths: 1/10 = 10/100.", ell="Frame: “1/10 = ___ hundredths.”",
         tier2="Hundred square: shade 1 column.", watch="Writing 1/100. Response: “1 column has how many squares?”", tools=[DG_T(10)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we read 6 thousandths.", point="The whole is 1,000 equal parts; 6 thin parts are 6/1000.",
         steps=["The grid is 1 whole: 1,000 parts.", "Count the thin parts: 6.", "Write 6/1000."],
         say="“What is one thin part worth?”", student="“6 parts out of 1,000 are shaded, so it is 6/1000.”",
         ell="Point to one thin part: “one thousandth.”", tier2="Zoom in on one box: 10 thin parts.", watch="Writing 6/100. Response: “Is it a box or a thin part?”",
         tools=[PT("0.006")]),
    dict(intro="In this problem we count 149 thousandths fast.", point="Use place value: a column is 100, a box is 10, a thin part is 1. So 100 + 40 + 9 = 149.",
         steps=["1 full column: 100.", "4 boxes: 40.", "9 thin parts: 9.", "149/1000."],
         say="“Do you need to count all 149 parts?”", student="“1 column is 100, 4 boxes are 40, and 9 more.”",
         ell="Frame: “___ columns, ___ boxes, ___ thin parts.”", tier2="Cover what is counted.", watch="Counting one by one. Response: “Count the column first.”",
         tools=[PT("0.149")]),
    dict(intro="In this problem we break apart 143/1000.", point="1 tenth = 100 thousandths and 4 hundredths = 40 thousandths, so 143/1000 = 1/10 + 4/100 + 3/1000.",
         steps=["Count the counters in each column.", "1 tenth, 4 hundredths, 3 thousandths.", "Write the way to break apart."],
         say="“How many tenths, hundredths and thousandths?”", student="“143/1000 = 1/10 + 4/100 + 3/1000.”",
         ell="Point to each column and say its name.", tier2="Real place value counters.", watch="Writing 143/10. Response: “Which column is each counter in?”",
         tools=[PT("0.143")]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we read 22 thousandths.", point="2 boxes (20) and 2 thin parts: 22/1000.",
         steps=["Count boxes: 2 (20).", "Count thin parts: 2.", "22/1000."],
         ell="Partners say the stem.", tier2="Cover the rest of the grid.", watch="Writing 22/100. Response: “Thin parts are thousandths.”", tools=[PT("0.022")]),
    dict(intro="In this problem we write and break apart 206/1000.", point="2 tenths, 0 hundredths, 6 thousandths: 206/1000.",
         steps=["Count each column: 2, 0, 6.", "Write 206/1000.", "2/10 + 0/100 + 6/1000."],
         ell="Frame: “There are ___ tenths.”", tier2="Real counters.", watch="Writing 26/1000. Response: “The 0 holds the hundredths.”", tools=[PT("0.206")]),
    dict(intro="In this problem we check Saad.", point="1/100 = 10/1000, so 1/100 is greater than 9/1000.",
         steps=["1 hundredth = 10 thousandths.", "Compare 10/1000 and 9/1000.", "Disagree."],
         ell="Frame: “I disagree because ___.”", tier2="Grid: shade 1 box and 9 thin parts.", watch="Agreeing. Response: “Is a box bigger than 9 thin parts?”", tools=[PT("0.01")]),
    dict(intro="In this problem we break apart 245/1000 another way.", point="Exchange 1 hundredth for 10 thousandths: 3/100 and 15/1000.",
         steps=["Standard: 2/10 + 4/100 + 5/1000.", "Exchange 1 hundredth: 10 thousandths.", "3/100 and 15/1000."],
         ell="Frame: “I exchange 1 hundredth for 10 thousandths.”", tier2="Swap real counters.", watch="Writing 5. Response: “Add the 10 from the exchange.”", tools=[PT("0.245")]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we read 35 thousandths.", point="3 boxes and 5 thin parts: 35/1000.",
         steps=["1. Count boxes: 3 (30).", "2. Count thin parts: 5.", "3. Write 35/1000."], tell="“Count boxes in 10s first.”",
         ell="Frame: “35 parts out of 1,000.”", tier2="Grid on the table.", watch="Writing 35/100. Response: “The whole is 1,000 parts.”", tools=[PT("0.035")]),
    dict(intro="In this problem we read 310 thousandths.", point="3 columns (300) and 1 box (10): 310/1000.",
         steps=["1. Columns: 3 (300).", "2. Boxes: 1 (10).", "3. 310/1000."], tell="“A column is 100 thousandths.”",
         ell="Frame: “___ columns and ___ box.”", tier2="Count 100, 200, 300, 310.", watch="Writing 31/1000. Response: “A column is 100.”", tools=[PT("0.31")]),
    dict(intro="In this problem we write and break apart 352/1000.", point="3 tenths, 5 hundredths, 2 thousandths.",
         steps=["1. Count each column.", "2. 352/1000.", "3. 3/10 + 5/100 + 2/1000."], tell="“One digit for each column.”",
         ell="Point to each column.", tier2="Real counters.", watch="Writing 352/10. Response: “The whole is 1,000 parts.”", tools=[PT("0.352")]),
    dict(intro="In this problem we break apart 685/1000.", point="6 hundred thousandths = 6 tenths; 8 tens of thousandths = 8 hundredths; 5 thousandths.",
         steps=["1. 600/1000 = 6/10.", "2. 80/1000 = 8/100.", "3. 5/1000."], tell="“Each digit tells one part.”",
         ell="Frame: “685/1000 = ___ tenths + ___ hundredths + ___ thousandths.”", tier2="Place value chart.", watch="Writing 68/10. Response: “One digit in each place.”", tools=[PT("0.685")]),
    dict(intro="In this problem we write equivalent fractions in thousandths.", point="1/100 = 10/1000 and 3/10 = 300/1000.",
         steps=["1. 1 hundredth = 10 thousandths.", "2. 1 tenth = 100 thousandths.", "3. 3 tenths = 300 thousandths."], tell="“× 10 for each place.”",
         ell="Frame: “1/100 = ___ thousandths.”", tier2="Grid: 1 box, 3 columns.", watch="Writing 30/1000. Response: “A column is 100 thousandths.”", tools=[PT("0.3")]),
    dict(intro="In this problem we find a fraction greater than 1/100.", point="1/100 = 10/1000, so only 15/1000 is greater.",
         steps=["1. 1/100 = 10/1000.", "2. Which numerator is more than 10?", "3. Circle b) 15/1000."], tell="“Change 1/100 to thousandths first.”",
         ell="Read the choices aloud.", tier2="Grid: shade 1 box.", watch="Circling 9/1000. Response: “Is 9 thousandths more than 10 thousandths?”", tools=[PT("0.015")]),
    dict(intro="In this problem we decide true or false.", point="4/10 = 400/1000 is true. 7/1000 is less than 1/100 (10/1000): false.",
         steps=["1. 4 tenths = 400 thousandths. True.", "2. 1/100 = 10/1000.", "3. 7 < 10, so false."], tell="“Change to thousandths, then compare.”",
         ell="Frame: “It is ___ because ___.”", tier2="Grids.", watch="True for 7/1000 > 1/100. Response: “Make the denominators the same.”", reveals="Compares by equivalence.", tools=[PT("0.4")]),
    dict(intro="In this problem we break apart 136/1000 another way.", point="Exchange 1 hundredth: 2/100 and 16/1000.",
         steps=["1. Standard: 1/10 + 3/100 + 6/1000.", "2. Exchange 1 hundredth for 10 thousandths.", "3. 16/1000."], tell="“The total stays 136.”",
         ell="Frame: “I exchange ___.”", tier2="Swap real counters.", watch="Writing 6. Response: “Where did the exchanged 10 go?”", reveals="Non-standard way to break apart.", tools=[PT("0.136")]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we break apart 243/1000.", point="2/10 + 4/100 + 3/1000.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="243/10 or digits in the wrong parts. Note it.", reveals="Standard way to break apart.", tools=[PT("0.243")]),
    dict(intro="In this problem we compare 1/100 and 7/1000.", point="1/100 = 10/1000 > 7/1000.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="Circling 7/1000. Note who compares numerators only.", reveals="Compares by equivalence.", tools=[PT("0.01")]),
]): p["g"] = g

done(L, ["multiply facts", "rounding", "compare unit fractions", "multiples"],
     "Read the boxes aloud. Have a multiplication chart, a number line and fraction strips.",
     dict(intro="In this lesson we will split 1 whole into 1,000 equal parts. Each part is 1 thousandth.",
          point="Each place is 10 times the next: 10 thousandths make 1 hundredth, 10 hundredths make 1 tenth. That is why 143/1000 = 1/10 + 4/100 + 3/1000.",
          ell="Pre-teach 3 words with the grid: thousandths (one thin part), break apart (split hands), equivalent (same value).",
          student="“___ thousandths = ___ tenths + ___ hundredths + ___ thousandths.” Choral, partner, alone.",
          tier2="Place value counters on a chart to thousandths, the grid beside it. Start with small numbers (6/1000, 22/1000).",
          watch="Students who think 9/1000 > 1/100. Response: “Change 1/100 to thousandths: 10/1000.”"))

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(L, sec, items):
    """items: one (tools or None, support) per problem. tools are added only to a note with no Tools row."""
    assert len(items) == len(L[sec]), (L["id"], sec, len(items), len(L[sec]))
    for p, (tools, sup) in zip(L[sec], items):
        g = p.get("guide", "")
        if tools and 'class="gtools"' not in g:
            g = _gd0(tools=tools) + g
        p["guide"] = g + _gd0(support=sup)

def _pt(n, extra=""):
    """support for an 'n thousandths' grid / chart problem."""
    t, h, th = n // 100, n // 10 % 10, n % 10
    return [f"Build {n} thousandths with place value counters: {t} tenth{'s' if t != 1 else ''}, {h} hundredth{'s' if h != 1 else ''}, {th} thousandth{'s' if th != 1 else ''}.",
            "Check: 1 tenth = 100 thousandths, 1 hundredth = 10 thousandths."] + ([extra] if extra else [])


GRIDV = lambda n: [f"Use the thousandths grid: 1 column = 100, 1 box = 10, 1 thin part = 1.", f"Count columns, then boxes, then thin parts to {n}."]
_add(L, "prereq", [
    (None, _sup(["Put 10 hundredths counters in a row.", "Swap them for 1 tenth counter."], ["Shade 10 small squares on a hundred grid: 1 full column = 1 tenth."],
                "“10 hundredths make 1 tenth.”", [DG_T(10)])),
    (None, _sup(["Fold 2 paper strips: one into 10 parts, one into 100 parts (use a hundred grid).", "Shade 3 parts of each. Compare."],
                ["Hundred grid: 3 columns (3 tenths) next to 3 small squares (3 hundredths)."], "“Tenths are bigger parts than hundredths.”", [DG_T(30, 3)])),
    (None, _sup(["Lay 1 tenth counter.", "Swap it for hundredths counters: 10."], ["Hundred grid: shade 1 column. Count the squares: 10."],
                "“1 tenth is 10 hundredths.”", [DG_T(10)])),
])
_add(L, "ido", [
    (None, _sup(["Cut a hundred grid square into 10 thin strips: each is 1 thousandth.", "Count 6 thin parts."], GRIDV(6),
                "“1 whole has 1,000 equal parts. 6 parts is 6 thousandths.”", [PT("0.006")])),
    (None, _sup(_pt(149), GRIDV(149), "“Count in hundreds, tens, then ones: 100, 140, 149.”", [PT("0.149")])),
    (None, _sup(_pt(143), ["Place value chart t | h | th with 1, 4, 3 counters.", "Write each column as a fraction."],
                "“143 thousandths = 1 tenth + 4 hundredths + 3 thousandths.”", [PT("0.143")])),
])
_add(L, "wedo", [
    (None, _sup(_pt(22), GRIDV(22), "“2 boxes is 20, and 2 thin parts: 22 thousandths.”", [PT("0.022")])),
    (None, _sup(_pt(206, "No hundredths counters: the 0 holds the place."), ["Chart t | h | th: 2, 0, 6."], "“206 thousandths = 2 tenths + 0 hundredths + 6 thousandths.”", [PT("0.206")])),
    (None, _sup(["Lay 1 hundredth counter.", "Swap it for 10 thousandths counters.", "Put 9 thousandths counters beside them. 10 is more than 9."],
                ["Thousandths grid: shade 1 box (10 thin parts) and 9 thin parts. Compare."], "“1 hundredth is 10 thousandths, so it is more than 9 thousandths.”", [PT("0.01"), PT("0.009")])),
    (None, _sup(_pt(245, "Swap 1 hundredth for 10 thousandths: 2 tenths, 3 hundredths, 15 thousandths."), ["Chart before and after the swap. Check: 200 + 30 + 15 = 245."],
                "“We exchange 1 hundredth for 10 thousandths. The total stays the same.”", [PT("0.245")])),
])
_add(L, "youdo", [
    (None, _sup(_pt(35), GRIDV(35), "“3 boxes and 5 thin parts: 35 thousandths.”", [PT("0.035")])),
    (None, _sup(_pt(310), GRIDV(310), "“3 columns and 1 box: 310 thousandths.”", [PT("0.31")])),
    (None, _sup(_pt(352), ["Chart t | h | th: 3, 5, 2. Write each column as a fraction."], "“352 thousandths = 3 tenths + 5 hundredths + 2 thousandths.”", [PT("0.352")])),
    (None, _sup(_pt(685), ["Chart t | h | th: 6, 8, 5. Write each column as a fraction."], "“One digit in each place.”", [PT("0.685")])),
    (None, _sup(["Swap 1 hundredth counter for thousandths: 10.", "Swap 1 tenth for hundredths, then each hundredth for thousandths: 100. So 3 tenths = 300."],
                ["Thousandths grid: 1 box = 10 thin parts; 3 columns = 300 thin parts."], "“1 hundredth = 10 thousandths. 1 tenth = 100 thousandths.”", [PT("0.01"), PT("0.3")])),
    (None, _sup(["Build 1 hundredth as 10 thousandths counters.", "Build each choice. Which has more than 10?"], ["Thousandths grid: 1 box = 10 thin parts. Only 15 covers more."],
                "“1 hundredth is 10 thousandths. 15 thousandths is more.”", [PT("0.015"), PT("0.01")])),
    (None, _sup(["4 tenths: swap each tenth for 100 thousandths: 400.", "1 hundredth: 10 thousandths. 7 thousandths is less."], ["Thousandths grid: 4 columns = 400 thin parts.", "1 box (10) next to 7 thin parts."],
                "“Make the same denominator, then compare.”", [PT("0.4"), PT("0.007")])),
    (None, _sup(_pt(136, "Swap 1 hundredth for 10 thousandths: 1 tenth, 2 hundredths, 16 thousandths."), ["Chart before and after the swap. Check: 100 + 20 + 16 = 136."],
                "“After the exchange there are 16 thousandths.”", [PT("0.136")])),
])
_add(L, "exit", [
    (None, _sup(_pt(243), ["Chart t | h | th: 2, 4, 3. Write each column as a fraction."], "“One part for each column.”", [PT("0.243")])),
    (None, _sup(["Swap 1 hundredth counter for 10 thousandths.", "Put 7 thousandths beside them: 10 is more."], ["Thousandths grid: 1 box next to 7 thin parts."],
                "“1 hundredth = 10 thousandths, more than 7 thousandths.”", [PT("0.01"), PT("0.007")])),
])

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 7 × 7.", steps=["Think 7 groups of 7.", "5 sevens are 35. 2 sevens are 14.", "35 + 14 = 49."],
         point="7 × 7 is 7 groups of 7: 5 groups and 2 groups make 35 + 14 = 49.", ell="Frame: “7 groups of 7 is 49.”",
         tier2="Read down the 7 column of the multiplication chart to row 7.", watch="Writing 42 or 56. Response: “5 sevens and 2 sevens.”",
         tools=[{"k": "multchart", "col": 7, "hit": [7, 7]}],
         support=_sup(["Make 7 rows of 7 counters.", "Count 5 rows: 35. Then 2 rows: 14. 49."], ["Draw a 7 by 7 square array. Split it after 5 rows."],
                      "“7 sevens is a square number: 49.”", [{"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we round 46,382 to the nearest 1,000.", steps=["Name the thousands: 46,000 and 47,000.", "Halfway: 46,500.", "46,382 is before halfway: 46,000."],
         point="46,382 is between 46,000 and 47,000 and before halfway, so it is closer to 46,000.", ell="Frame: “46,382 is closer to 46,000.”",
         tier2="Look at the hundreds digit: 3, less than 5.", watch="Writing 47,000 or 46,400. Response: “Before or after halfway?”",
         tools=[{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "marks": [46382, 46500]}],
         support=_sup(["Tape floor line 46,000 to 47,000. Stand on 46,382.", "Halfway, 46,500, is still ahead: step back to 46,000."], ["Number line 46,000 to 47,000. Mark 46,500 and 46,382."],
                      "“Before halfway, so it rounds to 46,000.”", [{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "marks": [46382, 46500]}])),
    _gd0(intro="In this box we compare 1/3 and 1/5.", steps=["Both have 1 part.", "Thirds: 3 equal parts. Fifths: 5 equal parts.", "Fewer parts are bigger: circle 1/3."],
         point="The same whole cut into more equal parts gives smaller parts, so 1/3 is greater than 1/5.", ell="Frame: “1/3 is greater than 1/5.”",
         tier2="Fraction strips: lay 1 third over 1 fifth.", watch="Circling 1/5 because 5 is bigger. Response: “Which part is bigger?”",
         tools=[{"k": "fractionlines", "dens": [3, 5], "marks": ["1/3", "1/5"]}],
         support=_sup(["Fold 2 same-size paper strips: one into 3, one into 5.", "Shade 1 part of each. Compare."], ["Draw 2 bars the same length: thirds and fifths. Shade 1 part of each."],
                      "“More parts means smaller parts.”", [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}])),
    _gd0(intro="In this box we check if 48 is a multiple of 6.", steps=["Count in 6s: 6, 12 ... 48.", "8 sixes are 48.", "Circle Yes."],
         point="A multiple of 6 is in the 6 times table: 6 × 8 = 48.", ell="Frame: “48 is a multiple of 6 because 6 × 8 = 48.”",
         tier2="Read down the 6 column of the multiplication chart.", watch="Circling No. Response: “Count in 6s. Do you land on 48?”",
         tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}],
         support=_sup(["Make towers of 6 cubes.", "Join 8 towers: 48 cubes."], ["Number line 0 to 48 in 6s. Count the jumps: 8."],
                      "“48 is in the 6s, so it is a multiple of 6.”", [{"k": "numberline", "from": 0, "to": 48, "step": 6, "labels": "all", "marks": [48]}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [7, 7]}, {"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "marks": [46382, 46500]}, {"k": "pvchart", "digits": 46382}],
        [{"k": "fractionlines", "dens": [3, 5], "marks": ["1/3", "1/5"]}, {"k": "fractionstrips", "dens": [1, 3, 5], "line": "1/3"}, {"k": "fractionbar", "den": 3, "shaded": 1}],
        [{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 10}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.1"]}],
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 3}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.33"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.3", "+0.3"], ["0.3", "0.33", "+0.03"]]}],
        [{"k": "decimalgrid", "shaded": 10}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.1"]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": "0.006", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 6}, {"k": "numberline", "from": 0, "to": "0.01", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.006"]}],
        [{"k": "pvchart", "digits": "0.149", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 149}, {"k": "numberline", "from": "0.14", "to": "0.15", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.149"]}],
        [{"k": "pvchart", "digits": "0.143", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 143}, {"k": "numberline", "from": "0.14", "to": "0.15", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.143"]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": "0.022", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 22}, {"k": "numberline", "from": "0.02", "to": "0.03", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.022"]}],
        [{"k": "pvchart", "digits": "0.206", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 206}, {"k": "numberline", "from": "0.2", "to": "0.21", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.206"]}],
        [{"k": "pvchart", "digits": "0.01", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 9}, {"k": "numberline", "from": 0, "to": "0.01", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.009"]}],
        [{"k": "pvchart", "digits": "0.245", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 245}, {"k": "numberline", "from": "0.24", "to": "0.25", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.245"]}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": "0.035", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 35}, {"k": "numberline", "from": "0.03", "to": "0.04", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.035"]}],
        [{"k": "pvchart", "digits": "0.31", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 31}, {"k": "zoomline", "n": "0.31", "from": 0, "to": 1, "levels": 2}],
        [{"k": "pvchart", "digits": "0.352", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 352}, {"k": "numberline", "from": "0.35", "to": "0.36", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.352"]}],
        [{"k": "pvchart", "digits": "0.685", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 685}, {"k": "numberline", "from": "0.68", "to": "0.69", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.685"]}],
        [{"k": "pvchart", "digits": "0.3", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "zoomline", "n": "0.3", "from": 0, "to": 1, "levels": 1}],
        [{"k": "pvchart", "digits": "0.015", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 15}, {"k": "numberline", "from": "0.01", "to": "0.02", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.015"]}],
        [{"k": "pvchart", "digits": "0.4", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 7}, {"k": "numberline", "from": 0, "to": "0.01", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.007"]}],
        [{"k": "pvchart", "digits": "0.136", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 136}, {"k": "numberline", "from": "0.13", "to": "0.14", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.136"]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "0.243", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 243}, {"k": "numberline", "from": "0.24", "to": "0.25", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.243"]}],
        [{"k": "pvchart", "digits": "0.01", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 7}, {"k": "numberline", "from": 0, "to": "0.01", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.007"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}, {"k": "grid", "cols": 7, "rows": 7}),
        ({"k": "numberline", "from": 46000, "to": 47000, "step": 100, "marks": [46382, 46500]}, {"k": "numberline", "from": 46000, "to": 47000, "step": 100, "marks": [46382, 46500]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1}], {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "numberline", "from": 0, "to": 48, "step": 6, "labels": "all", "marks": [48]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "decimalgrid", "shaded": 10}),
        ({"k": "decimalgrid", "shaded": 30, "shaded2": 3}, {"k": "decimalgrid", "shaded": 30, "shaded2": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "decimalgrid", "shaded": 10}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "0.006", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.006", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "0.149", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.149", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "0.143", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.143", "cols": ["O", "t", "h", "th"]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "0.022", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.022", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "0.206", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.206", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "0.01", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 1}),
        ({"k": "pvchart", "digits": "0.245", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.245", "cols": ["O", "t", "h", "th"]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "0.035", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.035", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "0.31", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 31}),
        ({"k": "pvchart", "digits": "0.352", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.352", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "0.685", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.685", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "0.01", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "grid": 10, "shaded": 3}),
        ({"k": "pvchart", "digits": "0.015", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 1}),
        ({"k": "pvchart", "digits": "0.4", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "grid": 10, "shaded": 4}),
        ({"k": "pvchart", "digits": "0.136", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.136", "cols": ["O", "t", "h", "th"]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "0.243", "cols": ["O", "t", "h", "th"]}, {"k": "pvchart", "digits": "0.243", "cols": ["O", "t", "h", "th"]}),
        ({"k": "pvchart", "digits": "0.01", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 1}),
    ],
})
# ---- end best tools ----
