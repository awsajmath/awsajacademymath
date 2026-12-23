"""Grade 3 · Compare decimals (support block on the G4 calendar).
Sources: WRM Y4 Summer Block 1 (Decimals B) Step 5 teaching slides, worksheet, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: Ones / Tenths / Hundredths counter charts one above the
other, numbers lined up in one place value chart with the deciding column highlighted, Khadija's speech bubble.
CCSS test type added (G4 NF test Q12, 4.NF.C.7): write >, < or = (0.63 and 0.7; 0.4 and 0.40; 0.5 and 0.29), in You Do
and Exit. Test formats: 4-option multiple choice, circle all that apply, true or false with "Explain why".
Year build yb50 (24 Nov)."""
import svg
from lessons import lines, yes_no
from defs._yb37 import fr, frs, big, calc, Wm, sf, choices, tf_rows, mc, big_boxes, finish
from defs._yb37_dec import pvd
from defs._yb42_dec import pvrows
from defs._yb18 import N, attach, finish_warm, guide, gd
from defs._yb50_dec import pvpair

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
DG = lambda a, b=None: {"k": "decimalgrid", "shaded": a, **({"shaded2": b} if b is not None else {})}
COLS = ("O", "t", "h")

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication", "fluency"),
    Wm(f'Write {sf(34, 100)} as a decimal.{big("{B}")}', "0.34", "Write 34 hundredths as a decimal.", "Decimals", "last week"),
    Wm(f'Write &lt; or &gt;.{big("4,307 {B} 4,370")}', "&lt;", "Write < or >. 4,307 ___ 4,370", "Place value", "last term"),
    calc("345 + 278 =", "623", "Addition", "last month"),
]

L = dict(
    id="G3_Compare_decimals", warm_h=30, check_h=46,
    tools=["pvchart", "decimalgrid", "numberline", "counters"],
    grade="Grade 3",
    title="Compare decimals",
    ican="I can compare decimals with &lt;, &gt; and =.",
    ccss="4.NF.C.7",
    wrm="WRM Year 4 · Summer Block 1 · Step 5",
    prereq=[
        dict(q=big("27 {B} 21") + "<p>Write &lt; or &gt;.</p>", a="&gt;", slide="Write < or >. 27 ___ 21"),
        dict(q="Circle the value of the 5 in 6.51." + mc(["5", "0.5", "0.05"]), a="b) 0.5 (5 tenths)",
             slide="What is the value of the 5 in 6.51? 5, 0.5 or 0.05?"),
        dict(q="4 ones, 2 tenths and 3 hundredths.<br>Write the number." + big("{B}"), a="4.23", slide="4 ones, 2 tenths, 3 hundredths. Write the number."),
    ],
    intro=dict(
        vocab=[("greater than", "&gt; means more"), ("less than", "&lt; means fewer"), ("column", "the ones, tenths or hundredths place")],
        svg=pvrows(["6.73", "6.48"], cols=COLS, hl="t", cw=130),
        rule="Line up the decimal points. Start at the greatest column. The ones are the same. 7 tenths are more than 4 tenths, so 6.73 &gt; 6.48.",
        stem="___ is greater than ___ because ___ is greater than ___.",
    ),
    ido=[
        dict(prompt="Compare. Write &lt; or &gt;.", svg=pvpair("2.35", "1.62"), work=big("2.35 {B} 1.62"), a="&gt; (2 ones are more than 1 one)"),
        dict(prompt="Compare. Write &lt; or &gt;.", svg=pvpair("3.42", "3.27"), work=big("3.42 {B} 3.27"),
             a="&gt; (the ones are the same; 4 tenths are more than 2 tenths)"),
        dict(prompt="Compare. Write &lt; or &gt;.", svg=pvrows(["4.56", "4.52"], cols=COLS, hl="h", cw=120), work=big("4.56 {B} 4.52"),
             a="&gt; (ones and tenths are the same; 6 hundredths are more than 2 hundredths)"),
    ],
    wedo=[
        dict(prompt="Khadija says: “0.16 is greater than 0.3 because 16 is greater than 3.” Is Khadija right?",
             svg=svg.speech("Khadija", "0.16 is greater|than 0.3", 190),
             work=yes_no() + fr("{B} tenth is less than {B} tenths."), a="No. 1 tenth is less than 3 tenths, so 0.16 &lt; 0.3."),
        dict(prompt="Write &gt;, &lt; or =.", svg=pvrows(["0.4", "0.40"], cols=COLS, cw=120, zeros={1: ["h"]}), work=big("0.4 {B} 0.40"),
             a="= (both are 4 tenths and 0 hundredths)"),
        dict(prompt="Compare. Write &lt; or &gt;.", work=frs("3.16 {B} 2.76", "5.34 {B} 5.39"), a="&gt;. &lt;."),
    ],
    youdo=[
        dict(stars=1, prompt="Compare. Write &lt; or &gt;.", svg=pvpair("1.47", "0.76"), work=big("1.47 {B} 0.76"), a="&gt; (1 one is more than 0 ones)"),
        dict(stars=1, prompt="Compare. Write &lt; or &gt;.", work=frs("6.73 {B} 2.98", "4.5 {B} 4.8"), a="&gt;. &lt;."),
        dict(stars=1, prompt="Write &gt;, &lt; or =.", work=frs("0.63 {B} 0.7", "0.4 {B} 0.40", "0.5 {B} 0.29"), a="&lt;. =. &gt;."),
        dict(stars=2, prompt="Which number is the greatest? Circle it.", work=mc(["0.75", "0.8", "0.09", "0.5"]), a="b) 0.8"),
        dict(stars=2, prompt="Circle all the numbers greater than 2.5.", work=choices(["2.48", "2.6", "2.05", "3.1", "2.52"]), a="2.6, 3.1 and 2.52"),
        dict(stars=2, wide=True, prompt="Circle True or False. Explain why.", work=tf_rows("0.5 &lt; 0.72", "3.08 &gt; 3.8") + fr("because") + lines(1),
             a="True: 5 tenths are less than 7 tenths. False: 0 tenths are less than 8 tenths, so 3.08 &lt; 3.8."),
        dict(stars=3, prompt="Write a digit to make it true.", work=frs("0.34 &lt; 0.3{B}", "2.42 &gt; 2.4{B}"), a="5, 6, 7, 8 or 9. 0 or 1."),
        dict(stars=3, prompt="Write a number between 3.04 and 3.19. Explain how you know.", work=fr("3.04 &lt; {B} &lt; 3.19") + lines(1),
             a="Any number from 3.05 to 3.18, for example 3.1."),
    ],
    exit=[
        dict(wide=True, prompt="Write &gt;, &lt; or =.", work=frs("0.43 {B} 0.6", "7.04 {B} 7.09", "0.4 {B} 0.40"), a="&lt;. &lt;. =."),
        dict(wide=True, prompt="True or false? 0.5 &lt; 0.72. Explain why.", work=tf_rows("0.5 &lt; 0.72") + fr("because") + lines(1),
             a="True. 5 tenths are less than 7 tenths."),
    ],
)
L["student_intro"] = "In this lesson we will compare decimals. We start at the greatest column."
finish_warm(L, WARM4, "Multiplication chart for box 1; a hundred square for box 2; a place value chart for box 3; base 10 blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 1 · Step 5 · Compare decimals"
L["guide_url"] = "https://drive.google.com/file/d/1TPiSAbxu1QvPJlXJwNGECdEUhvj2iA6Q/view"
L["guide"] = guide(
    one="To compare 2 decimals, compare the digits from the greatest column, and move right only when a column is equal: “Start in the greatest column. If it is equal, look at the next column.”",
    dnm="the column on the left decides first. More digits does not mean greater (0.16 &lt; 0.3). 0.4 = 0.40.",
    model="Two place value charts with counters, decimal points lined up; then the digits in one chart with the deciding column highlighted.",
    avoid="Reading 0.32 as “zero point thirty-two” (say “zero point three two”). “Count the digits.” Comparing the hundredths first.",
    strands=["multiplication (fluency)", "decimals (last week)", "place value (last term)", "addition (last month)"],
    checks=["27 &gt; 21.", "The 5 in 6.51 is 5 tenths.", "4 ones, 2 tenths, 3 hundredths = 4.23."],
    gate="if students cannot say the value of each digit (5 in 6.51 = 5 tenths), run the instructional assistant pre-teach: make 6.51 and 7.09 with counters first.",
    vocab=[("greater than", "&gt; means more"), ("less than", "&lt; means fewer"), ("column", "the ones, tenths or hundredths place")],
    words=["“Which column do you compare first? Why?”", "“The ones are the same. Which column do we look at next?”",
           "“Do you need to compare every column? How do you know?”", "“Is 0.4 the same as 0.40? Show me on the chart.”"],
    routine="Read both numbers, line up the points, compare the first column, same? move right, the first different digit decides, say the stem.",
    route=["2.35 and 1.62 with counters: the ones decide.", "3.42 and 3.27: ones are equal, tenths decide.",
           "4.56 and 4.52 in digits: ones and tenths equal, hundredths decide.", "Khadija: 0.16 and 0.3: start at the left, not with “16 and 3”."],
    ido_watch=["<b>Compares the hundredths first:</b> “Start on the left: the greatest column.”",
               "<b>Ignores the ones:</b> “Compare the ones first. 1 one or 0 ones?”"],
    talk="Partner A names the column that decides. Partner B says “___ is greater than ___ because ___.” Swap.",
    wedo_watch=["<b>“0.16 &gt; 0.3 because 16 &gt; 3”:</b> “Compare the tenths: 1 tenth or 3 tenths?”",
                "<b>Thinks 0.4 &lt; 0.40:</b> “Make both on the chart. Same tenths, 0 hundredths: equal.”"],
    stuck="Cover every column but the first. Uncover the next column only when the digits are the same.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts and counters on the tables. Read each question aloud.",
    skip="Protect: compare 2 numbers from the greatest column, and 0.4 = 0.40. Leave the ★★★ problems until comparing is secure.",
    exits=["&lt;, &lt;, =: compares from the left; a 0 at the end does not change the value.", "True: 5 tenths are less than 7 tenths (rejects “more digits is bigger”)."],
    show="Show Khadija: “0.28 is greater than 0.7 because 28 &gt; 7.” “Do you agree? Which column decides?” (No: 2 tenths are less than 7 tenths.)",
    stems="“I start in the ___ column.” “The ones are equal, so I look at the tenths.” “___ is greater than ___ because ___.”",
    support="Ones / Tenths / Hundredths charts, place value counters, decimal grids.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than, column.",
                      point="The column on the left is worth the most, so it decides first, the same as with whole numbers. 7 tenths are more than 4 tenths, so 6.73 &gt; 6.48.",
                      ell="Draw &gt; and &lt; in the air: the open side faces the greater number. Point to each column and say its name. Echo.",
                      student="“6.73 is greater than 6.48 because 7 tenths are greater than 4 tenths.” Choral, partner, alone.",
                      tier2="Build 6.73 and 6.48 with counters, one chart above the other. Compare the ones, then the tenths.",
                      watch="Reading the digits after the point as a whole number. Response: “Say it digit by digit: zero point four eight.”")

T = lambda a, b: [PV(a), PV(b)]
attach(L, {
    "prereq": [
        N("In this problem we compare whole numbers.", "The tens are the same, so the ones decide: 7 ones are more than 1 one.",
          ["Compare the tens: 2 and 2.", "Same, so compare the ones.", "7 is more: 27 &gt; 21."],
          "Frame: “27 is greater than 21.”", "Build both with tens and ones.", "Writing &lt;. Response: “The sign opens to the greater number.”"),
        N("In this problem we find the value of a digit.", "The 5 is the first digit after the point, so it is in the tenths column.",
          ["Find the point.", "Look one place right: tenths.", "The 5 is worth 5 tenths: 0.5."],
          "Point to the column names. Frame: “The 5 is worth 5 tenths.”", "Write 6.51 in a chart.",
          "Circling 5. Response: “Where is the point? Look right of it.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.",
          tools=[PV("6.51")]),
        N("In this problem we write a number from its parts.", "4 ones, 2 tenths and 3 hundredths make 4.23.",
          ["Count the ones: 4.", "Write the point.", "Count the tenths: 2. Count the hundredths: 3."],
          "Frame: “There are ___ ones, ___ tenths and ___ hundredths.”", "Put 4 ones, 2 tenths and 3 hundredths counters in a chart.",
          "Writing 423 (no point). Response: “Where are the ones? Put the point after them.”", tools=[PV("4.23")]),
    ],
    "ido": [
        N("In this problem we compare with counters.", "The ones column is worth the most, so it decides first: 2 ones are more than 1 one.",
          ["Line up the charts.", "Compare the ones: 2 and 1.", "They are different, so stop.", "2.35 &gt; 1.62."],
          "Point to the ones column. Frame: “2.35 is greater than 1.62 because 2 ones are greater than 1 one.”", "Build both with counters.",
          "Choosing 1.62 for more counters. Response: “Which column is worth the most? Start there.”",
          say="“Start in the greatest column.”", student="“2.35 is greater than 1.62.”", tools=T("2.35", "1.62")),
        N("In this problem the ones are the same.", "Same ones, so move one column right: 4 tenths are more than 2 tenths.",
          ["Compare the ones: 3 and 3.", "Same, so look at the tenths.", "4 and 2: 4 is more.", "3.42 &gt; 3.27."],
          "Frame: “The ones are equal, so I look at the tenths.”", "Cover the hundredths with a card.",
          "Choosing 3.27 because 7 &gt; 2. Response: “The tenths decide first.”", say="“Equal? Move right.”", tools=T("3.42", "3.27")),
        N("In this problem we compare with digits.", "Ones and tenths are the same, so the hundredths decide: 6 &gt; 2.",
          ["Ones: same.", "Tenths: same.", "Hundredths: 6 and 2.", "4.56 &gt; 4.52."],
          "Frame: “The tenths are equal, so I look at the hundredths.”", "Cover the columns; uncover one at a time.",
          "Saying they are equal. Response: “Look at every column to the end.”", tools=T("4.56", "4.52")),
    ],
    "wedo": [
        N("In this problem we check Khadija.", "0.16 has 1 tenth. 0.3 has 3 tenths. 3 tenths are more, so 0.3 is greater.",
          ["Line up the points.", "Ones: 0 and 0.", "Tenths: 1 and 3.", "Khadija is not right: 0.16 &lt; 0.3."],
          "Frame: “Khadija is not right because ___.”", "Shade both on decimal grids: 0.3 covers more.",
          "Agreeing because 16 &gt; 3. Response: “Read it digit by digit. Which column first?”", tools=[DG(16, 30)]),
        N("In this problem we compare 0.4 and 0.40.", "Both have 4 tenths. The 0 hundredths add nothing, so they are equal.",
          ["Tenths: 4 and 4.", "Hundredths: 0 and 0.", "All the same: =."],
          "Teach “=” as “is equal to”.", "Shade 0.4 and 0.40 on 2 decimal grids: the same.",
          "Writing &lt; because 0.40 is longer. Response: “Compare the columns, not the length.”", tools=[DG(40, 40)]),
        N("In this problem we compare with no chart.", "3.16 and 2.76: the ones decide. 5.34 and 5.39: the hundredths decide.",
          ["Point to the ones first.", "Different? Stop and write the sign.", "Same? Move right."],
          "Frame: “The ___ decide.”", "Write each pair in a blank chart.", "Writing 3.16 &lt; 2.76 (7 &gt; 1). Response: “Ones first: 3 or 2?”",
          tools=T("3.16", "2.76")),
    ],
    "youdo": [
        N("In this problem we compare with counters.", "1 one is more than 0 ones, so 1.47 &gt; 0.76.",
          ["Compare the ones.", "Different? Stop.", "Write the sign."], "Frame: “___ is greater because ___.”", "Count the ones counters.",
          "Choosing 0.76 for more tenths. Response: “The ones decide first.”", tell="“Start with the ones. They are worth the most.”",
          tools=T("1.47", "0.76")),
        N("In this problem we compare 2 pairs.", "6.73 and 2.98: ones decide (6 &gt; 2). 4.5 and 4.8: tenths decide (5 &lt; 8).",
          ["Compare the ones.", "Same? Compare the tenths.", "Write the sign."], "Read each pair aloud digit by digit.", "Write each pair in a chart.",
          "6.73 &lt; 2.98 for the 9 and 8. Response: “Ones first.”", tell="“The sign opens to the greater number.”", tools=T("6.73", "2.98")),
        N("In this problem we use &gt;, &lt; or =.", "0.63 &lt; 0.70 (6 tenths &lt; 7 tenths). 0.4 = 0.40. 0.5 &gt; 0.29 (5 tenths &gt; 2 tenths).",
          ["Compare the tenths first.", "Same? Compare the hundredths.", "All the same: write =."],
          "Teach “=” as “is equal to”.", "Shade each pair on decimal grids.", "0.63 &gt; 0.7 because 63 &gt; 7. Response: “Tenths first: 6 or 7?”",
          tell="“A 0 at the end does not change the value.”", tools=[DG(63, 70)]),
        N("In this problem we choose the greatest.", "All the ones are 0, so the tenths decide: 8 tenths is the most.",
          ["Look at the tenths of each.", "7, 8, 0, 5.", "8 is the most: 0.8."], "Read each choice digit by digit.", "Write the 4 numbers in one chart.",
          "Circling 0.75 because it has 2 digits. Response: “Tenths first: 7 or 8?”", tell="“Compare the tenths first.”", tools=[PV("0.8")]),
        N("In this problem we circle all that apply.", "2.5 has 5 tenths. 2.6 and 2.52 have the same ones; 3.1 has more ones.",
          ["Compare each number with 2.5.", "Ones first, then tenths, then hundredths.", "Circle 2.6, 3.1 and 2.52."],
          "Frame: “___ is greater than 2.5.”", "Use a number line from 2 to 3.", "Missing 2.52 (thinks it equals 2.5). Response: “Look at the hundredths.”",
          tell="“More than one answer can be right.”", tools=[{"k": "numberline", "from": 2, "to": 3.2, "step": 0.1}]),
        N("In this problem we decide true or false.", "0.5 has 5 tenths, 0.72 has 7 tenths: true. 3.08 has 0 tenths, 3.8 has 8 tenths: false.",
          ["Compare the ones.", "Compare the tenths.", "Circle True or False.", "Write why with a column name."],
          "Frame: “It is ___ because ___ tenths are less than ___ tenths.”", "Shade 0.5 and 0.72 on decimal grids.",
          "True for 3.08 &gt; 3.8 (8 hundredths). Response: “Which column comes first?”", tell="“Use a column name in your reason.”",
          tools=[DG(50, 72)]),
        N("In this problem we find missing digits.", "0.34 &lt; 0.3_: the hundredths must be more than 4. 2.42 &gt; 2.4_: less than 2.",
          ["Ones and tenths are the same.", "So the hundredths decide.", "Write a digit that makes it true."],
          "Frame: “The hundredths must be greater than ___.”", "Try digits on a chart.", "Writing 4 (equal). Response: “Equal is not less than.”",
          tell="“More than one digit can work.”", reveals="Reasons about the deciding column. Skip if overloaded.", tools=[PV("0.35")]),
        N("In this problem we find a number between.", "Any number greater than 3.04 and less than 3.19 works, for example 3.1.",
          ["The ones are 3.", "Look at the tenths and hundredths.", "Choose a number in between.", "Check both signs."],
          "Frame: “___ is between 3.04 and 3.19.”", "A number line from 3 to 3.2.", "Writing 3.2. Response: “Is it less than 3.19?”",
          tell="“Check it is greater than the first and less than the second.”", reveals="Uses place value to make a number. Skip if overloaded.",
          tools=[{"k": "numberline", "from": 3, "to": 3.2, "step": 0.01}]),
    ],
    "exit": [
        N("In this problem we compare 3 pairs.", "&lt;, &lt;, =.", ["Tenths decide 0.43 and 0.6.", "Hundredths decide 7.04 and 7.09.", "0.4 = 0.40."],
          "Read it aloud.", "Allow a chart.", "Writing 0.43 &gt; 0.6. Note it; reteach the tenths first.", reveals="Compares from the greatest column."),
        N("In this problem we decide true or false.", "True: 5 tenths are less than 7 tenths.", ["Compare the tenths.", "Circle and explain."],
          "Read it aloud.", "Allow a chart.", "False because 72 has more digits. Note it for tomorrow.", reveals="Rejects “more digits is bigger”."),
    ],
})
big_boxes(L)
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, PV, PVD, DG, NL, CMP  # noqa: E402

_PL = ["ones", "tenths", "hundredths"]


def _dg(x):
    w, _, f = x.partition(".")
    f = (f + "00")[:2]
    return [int(w), int(f[0]), int(f[1])]


def cmpd(a, b):
    """support card: compare 2 decimals (strings) place by place."""
    da, db = _dg(a), _dg(b)
    i = next((k for k in range(3) if da[k] != db[k]), None)
    if i is None:
        step, sym = f"Ones, tenths and hundredths are all the same: {a} = {b}.", "="
    else:
        sym = ">" if da[i] > db[i] else "<"
        same = f"The {', '.join(_PL[:i])} are the same. " if i else ""
        step = f"{same}Compare the {_PL[i]}: {da[i]} and {db[i]}. So {a} {sym} {b}."
    return S([f"Build {a} and {b} with place value counters (ones, tenths, hundredths).", "Start on the left. Compare the ones first.", step],
             [f"Write {a} and {b} in a place value chart, one under the other.", "Line up the decimal points. Ring the first column that is different."],
             "“Compare from the left. The first different digit decides.”", [PVD(a), PVD(b)])


done(L, warm=[
    wmul(8, 7),
    W("In this box we write 34 hundredths as a decimal.", ["34 hundredths is 3 tenths and 4 hundredths.", "Write 0 ones, then the point.", "0.34."],
      "Hundredths are the second place after the decimal point.", "Frame: “34 hundredths is 0.___.”", "Shade 34 squares on a hundred square.",
      "Writing 34 or 0.034. Response: “3 tenths, 4 hundredths. 2 places after the point.”", [DG(34), PVD("0.34")],
      S(["Shade 34 squares of a hundred square: 3 columns and 4 more.", "3 columns are 3 tenths. 4 squares are 4 hundredths."], ["Write 0, 3, 4 in an O t h chart.", "Read it: 0.34."],
        "“3 tenths and 4 hundredths is 0.34.”", [DG(34), PVD("0.34")])),
    W("In this box we compare 4,307 and 4,370.", ["Thousands: 4 and 4, the same.", "Hundreds: 3 and 3, the same.", "Tens: 0 and 7. 0 < 7, so 4,307 < 4,370."],
      "Compare from the biggest place. The first different digit decides.", "Frame: “4,307 is less than 4,370.”", "Write both in a Th H T O chart, one under the other.",
      "Writing > because 7 ones is more. Response: “Start on the left. Which column is different first?”", [CMP(4307, 4370)],
      S(["Build both numbers with place value counters.", "Line up the columns. The tens are different: 0 tens and 7 tens."], ["Write both in a chart. Ring the first different column.", "0 tens < 7 tens."],
        "“Start with the biggest place.”", [PV(4307), PV(4370)])),
    wadd(345, 278),
], sup={
    "prereq": [
        S(["Build 27 and 21 with tens and ones.", "The tens are the same: 2. Compare the ones: 7 > 1."], ["Write both in a T O chart.", "Ring the ones: 7 and 1."], "“Same tens. Compare the ones.”", [CMP(27, 21)]),
        S(["Build 6.51 with counters: 6 ones, 5 tenths, 1 hundredth.", "The 5 is 5 tenth counters: 0.5."], ["Write 6.51 in an O t h chart.", "The 5 is in the tenths column."], "“Which column is the 5 in? Tenths.”", [PVD("6.51")]),
        S(["Put 4 one counters, 2 tenth counters and 3 hundredth counters in a chart.", "Read the digits: 4.23."], ["Draw the O t h chart with dots: 4, 2, 3.", "Write each count under its column."], "“4 ones, 2 tenths, 3 hundredths is 4.23.”", [PVD("4.23")]),
    ],
    "ido": [cmpd("2.35", "1.62"), cmpd("3.42", "3.27"), cmpd("4.56", "4.52")],
    "wedo": [
        S(["Shade 16 squares on one hundred square and 3 columns on another.", "0.16 is 1 column and 6 squares. 0.3 is 3 columns."], ["Draw both in an O t h chart.", "Tenths: 1 and 3. 1 tenth < 3 tenths."],
          "“Compare the tenths first, not the whole number of hundredths.”", [DG(16), DG(30)]),
        S(["Shade 4 columns of one hundred square. Shade 40 squares of another.", "They cover the same: 0.4 = 0.40."], ["Write both in a chart. 0.40 has 0 hundredths.", "A 0 at the end adds nothing."],
          "“0 hundredths adds nothing.”", [DG(40), PVD("0.4"), PVD("0.40")]),
        S(["Build 3.16 and 2.76 with counters: 3 ones beats 2 ones.", "Build 5.34 and 5.39: same ones, same tenths, 4 < 9 hundredths."], ["Write each pair in a chart.", "Ring the first different column in each pair."],
          "“Compare from the left.”", [PVD("3.16"), PVD("2.76"), PVD("5.39")]),
    ],
    "youdo": [
        cmpd("1.47", "0.76"),
        S(["Build 6.73 and 2.98: 6 ones beats 2 ones.", "Build 4.5 and 4.8: same ones, 5 tenths < 8 tenths."], ["Write each pair in a chart.", "Ring the first different column."],
          "“Compare from the left.”", [PVD("6.73"), PVD("2.98"), NL(4, 5, 0.1, decimals=1, labels="ends", marks=[4.5, 4.8])]),
        S(["Shade 0.63 and 0.7 on 2 hundred squares: 6 tenths < 7 tenths.", "Shade 0.4 and 0.40: the same.", "0.5 and 0.29: 5 tenths > 2 tenths."], ["Write each pair in a chart.", "Compare the tenths first."],
          "“Tenths first. 0 at the end adds nothing.”", [DG(63), DG(70), DG(29)]),
        S(["Build each number with tenths and hundredths counters.", "Line them up. Look at the tenths: 7, 8, 0, 5. 8 tenths is the most."], ["Write all 4 in a chart, one under the other.", "Ring the tenths column."],
          "“The most tenths wins when there are 0 ones.”", [PVD("0.8"), PVD("0.75")]),
        S(["Make a floor number line from 2 to 3.2 in tenths. Stand on 2.5.", "Stand on each number: is it to the right of 2.5?"], ["Draw the line. Mark 2.5.", "Mark 2.48, 2.6, 2.05, 3.1, 2.52. Circle the ones to the right."],
          "“Greater than 2.5 means to the right of 2.5.”", [NL(2, 3.2, 0.1, decimals=1, labels="all", marks=[2.5, 2.48, 2.6, 2.05, 3.1, 2.52])]),
        S(["Shade 0.5 and 0.72 on 2 hundred squares: 5 columns < 7 columns.", "Build 3.08 and 3.8 with counters: 0 tenths < 8 tenths."], ["Write each pair in a chart. Ring the tenths.", "3.08 has 0 tenths."],
          "“Same ones? Compare the tenths.”", [DG(50), DG(72), PVD("3.08"), PVD("3.8")]),
        S(["Build 0.34. Try each digit card in 0.3_.", "Keep the cards that make a number bigger than 0.34.", "For 2.4_, keep the cards that make a number less than 2.42."],
          ["Draw a 0.3 to 0.4 number line in hundredths. Mark 0.34.", "Every number to the right is greater."], "“Same tenths. Compare the hundredths.”",
          [NL(0.3, 0.4, 0.01, decimals=2, labels="ends", marks=[0.34]), NL(2.4, 2.5, 0.01, decimals=2, labels="ends", marks=[2.42])]),
        S(["Make a floor line from 3 to 3.2 in hundredths. Stand on 3.04 and 3.19.", "Step to any mark between them."], ["Draw the line. Mark 3.04 and 3.19.", "Write a number for one mark between them."],
          "“Between means bigger than one and smaller than the other.”", [NL(3, 3.2, 0.01, decimals=2, labels="ends", marks=[3.04, 3.19])]),
    ],
    "exit": [
        S(["Shade 0.43 and 0.6 on hundred squares: 4 tenths < 6 tenths.", "Build 7.04 and 7.09: same ones and tenths, 4 < 9 hundredths.", "0.4 and 0.40 cover the same."],
          ["Write each pair in a chart.", "Ring the first different column."], "“Compare from the left.”", [DG(43), DG(60), PVD("7.04"), PVD("7.09")]),
        S(["Shade 0.5 and 0.72 on 2 hundred squares.", "5 full columns is less than 7 full columns."], ["Write both in a chart.", "Tenths: 5 < 7."], "“5 tenths is less than 7 tenths.”", [DG(50), DG(72)]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [8]}, {"k": "multchart", "col": 7, "hit": [8, 7]}],
        [{"k": "decimalgrid", "shaded": 34}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.34, "show": "?", "answer": "0.34"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}],
        [{"k": "compare", "a": 4307, "b": 4370, "towers": False}, {"k": "numberline", "from": 4300, "to": 4370, "step": 10, "labels": "ends", "marks": [4307, 4370]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4307}],
        [{"k": "base10", "a": 345, "b": 278, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 345, "b": 278, "mode": "steps"}, {"k": "pvchart", "digits": 623}],
    ],
    "prereq": [
        [{"k": "compare", "a": 27, "b": 21, "towers": False}, {"k": "numberline", "from": 21, "to": 27, "step": 1, "labels": "ends", "marks": [27, 21]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 27}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.51"}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.51, "show": "?", "answer": "6.51"}]}, {"k": "zoomline", "n": 6.51, "from": 6, "to": 7, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.23"}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.23, "show": "?", "answer": "4.23"}]}, {"k": "zoomline", "n": 4.23, "from": 4, "to": 5, "levels": 2}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.35"}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.35, "show": "?", "answer": "2.35"}]}, {"k": "zoomline", "n": 2.35, "from": 2, "to": 3, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.42"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.42, "show": "?", "answer": "3.42"}]}, {"k": "zoomline", "n": 3.42, "from": 3, "to": 4, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.56"}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.56, "show": "?", "answer": "4.56"}]}, {"k": "zoomline", "n": 4.56, "from": 4, "to": 5, "levels": 2}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "shaded": 16, "shaded2": 30}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.16, "show": "?", "answer": "0.16"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.16"}],
        [{"k": "decimalgrid", "shaded": 40, "shaded2": 40}, {"k": "fractionbar", "den": 10, "shaded": 4, "labelParts": True}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.16"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.16, "show": "?", "answer": "3.16"}]}, {"k": "zoomline", "n": 3.16, "from": 3, "to": 4, "levels": 2}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.47"}, {"k": "decimalgrid", "grid": 100, "shaded": 76}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.47, "show": "?", "answer": "1.47"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.73"}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.5, 4.8]}, {"k": "zoomline", "n": 6.73, "from": 6, "to": 7, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 63, "shaded2": 70}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.63, "show": "?", "answer": "0.63"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.63"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.8"}, {"k": "decimalgrid", "grid": 10, "shaded": 8}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.8, "show": "?", "answer": "0.8"}]}],
        [{"k": "numberline", "from": 2, "to": 3.2, "step": 0.1}, {"k": "zoomline", "n": 2.5, "from": 2, "to": 3, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "2.5"}],
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 72}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.08"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.35"}, {"k": "decimalgrid", "grid": 100, "shaded": 35}, {"k": "numberline", "from": 0.3, "to": 0.4, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [0.34]}],
        [{"k": "numberline", "from": 3, "to": 3.2, "step": 0.01}, {"k": "zoomline", "n": 3.04, "from": 3, "to": 4, "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 43}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.43, "show": "?", "answer": "0.43"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "7.04"}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "decimalgrid", "shaded": 34}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}),
        ({"k": "pvchart", "digits": 4307}, {"k": "pvchart", "digits": 4307}),
        ({"k": "base10", "a": 345, "b": 278, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 623}),
    ],
    "prereq": [
        ({"k": "compare", "a": 27, "b": 21, "towers": False}, {"k": "pvchart", "cols": ["T", "O"], "digits": 27}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.51"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.51"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.23"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.23"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.35"}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.35, "show": "?", "answer": "2.35"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.42"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.42, "show": "?", "answer": "3.42"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.56"}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.56, "show": "?", "answer": "4.56"}]}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "shaded": 16}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.16"}),
        ({"k": "decimalgrid", "shaded": 40}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.4"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.16"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.16"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.47"}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.47, "show": "?", "answer": "1.47"}]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.73"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.73"}),
        ({"k": "decimalgrid", "shaded": 63}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.63"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.8"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.8"}),
        ({"k": "numberline", "from": 2, "to": 3.2, "step": 0.1}, {"k": "numberline", "from": 2, "to": 3.2, "step": 0.1}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.08"}),
        ({"k": "numberline", "from": 0.3, "to": 0.4, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [0.34]}, {"k": "numberline", "from": 0.3, "to": 0.4, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [0.34]}),
        ({"k": "numberline", "from": 3, "to": 3.2, "step": 0.01}, {"k": "numberline", "from": 3, "to": 3.2, "step": 0.01}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 43}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "7.04"}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}),
    ],
})
