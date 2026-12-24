"""Grade 3 · 6 times-table and division facts (G3 W02).
Sources: WRM Year 4 Autumn Block 4 (Multiplication and division A) Step 3 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Count in 6s on a number track and a hundred square; the 6s are double the
3s (4 × 3 = 12, so 4 × 6 = 24); every multiple of 6 is even; each × fact gives 2 ÷ facts (the inverse); 12 × 6 is
10 × 6 + 2 × 6. CCSS test format added (OA test Q6): the unknown in any position (3 × ___ = 18, ___ ÷ 7 = 10).
Other test formats: "circle all that apply", True / False equations, "Explain". Simplified for Grade 3 (SPED / ELL).
Year build yb76."""
from defs._yb76_g3 import (BAR_T, EQG_T, N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, W, nc,
                           array, hsq, track, table, cards, sort_rows, choices, pick, MC_T, NL_T, ARR_T, CNT_T)

M6 = [6 * k for k in range(1, 11)]
SP = " &nbsp; &nbsp; "  # 2 short equations on one line (keeps the exit ticket within half a page)
HSQ6 = {"k": "hundred", "multiples": 6}
SPLIT = lambda r, c, at: {"k": "array", "rows": r, "cols": c, "split": at, "showTotal": True}
BACK6 = [[60, 54, "−6"], [54, 48, "−6"], [48, 42, "−6"], [42, 36, "−6"], [36, 30, "−6"]]
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)

WARM4 = [
    calc("8 × 2 =", "16", "Multiply", "fluency"),
    Wm(wq("Write the number.", None, "340 + 10 = {B}"), "350", "340 + 10 = ___", "Place value", "last week"),
    calc("63 − 28 =", "35", "Subtract", "last term"),
    Wm(wq("Find half of 30.", None, "Half of 30 = {B}"), "15", "Half of 30 = ___", "Fractions", "last month"),
]

L = dict(
    id="G3_6_times_table_and_division_facts", warm_h=30, check_h=46,
    tools=["multchart", "hundred", "numberline", "array", "counters"],
    grade="Grade 3",
    title="6 times-table and division facts",
    ican="I can use the 6 times-table to multiply and divide.",
    ccss="3.OA.B.6, 3.OA.C.7",
    wrm="WRM Year 4 · Autumn Block 4 · Step 3",
    prereq=[
        calc("6 × 3 =", "18", "3 times-table", "check"),
        calc("2 × 12 =", "24", "Double", "check"),
        calc("5 × 6 =", "30", "Multiply by 6", "check"),
    ],
    intro=dict(
        vocab=[("multiple", "a number in a times-table: 6, 12, 18 are multiples of 6"),
               ("fact family", "the 4 facts from 1 array: 2 × facts and 2 ÷ facts"),
               ("inverse", "the opposite: ÷ undoes ×")],
        svg=track([6, 12, 18, 24, 30, 36, 42, 48, 54, 60], cell=60),
        rule="Count in 6s. Every multiple of 6 is even. 6 × 7 = 42, so 42 ÷ 6 = 7 and 42 ÷ 7 = 6.",
        stem="6 × ___ = ___, so ___ ÷ 6 = ___.",
    ),
    ido=[
        dict(prompt="Count in 6s. Look at the shaded numbers. Are they odd or even?", svg=hsq(60, shade=M6, cell=40),
             work=fr("The multiples of 6 are " + pick("odd", "even") + "."), a="even",
             notes="Count in 6s and shade: 6, 12, 18 ... 60. They all end in 0, 2, 4, 6 or 8: all even."),
        dict(prompt="Use the 3s to find the 6s. 6 is double 3.", svg=array(4, 6, split="v"), work=frs("4 × 3 = 12", "4 × 6 = {B}"),
             a="24", notes="Each row of 6 is 2 rows of 3. 4 × 3 = 12. Double 12 is 24, so 4 × 6 = 24."),
    ],
    wedo=[
        dict(prompt="Count back in 6s. Complete the track.", svg=track([60, 54, None, None, 36, None], cell=78), work="", a="48, 42, 30"),
        dict(prompt="6 × 7 = 42. Write the 2 division facts.", svg=array(6, 7, r=11, gap=7), work=frs("42 ÷ 6 = {B}", "42 ÷ 7 = {B}"), a="7; 6"),
        dict(prompt="True or False? Circle.", work=tf_rows("6 × 6 = 32", "60 ÷ 6 = 10"), a="False (36); True"),
        dict(prompt="Sort the numbers. Write each one in the table.", svg=__import__("svg").stack(cards([18, 15, 36, 20, 6, 63], w=72, h=54),
                                         sort_rows(["Multiple of 6", "Not a multiple of 6"], w=520, lw=200, h=70), gap=18),
             work="", a="Multiple of 6: 18, 36, 6. Not: 15, 20, 63."),
    ],
    youdo=[
        dict(stars=1, prompt="Count in 6s. Complete the track.", svg=track([6, 12, None, None, 30, None], cell=78), work="", a="18, 24, 36"),
        dict(stars=1, prompt="Find the missing number.", work=frs("3 × {B} = 18", "{B} ÷ 6 = 5", "6 × {B} = 48"), a="6; 30; 8"),
        dict(stars=1, prompt="Double the 3s fact.", work=frs("4 × 3 = {B}", "4 × 6 = {B}"), a="12; 24"),
        dict(stars=2, prompt="6 × 8 = 48. Write the 2 division facts.", work=frs("48 ÷ 6 = {B}", "48 ÷ 8 = {B}"), a="8; 6"),
        dict(stars=2, prompt="Circle all the multiples of 6.", work=choices([12, 15, 24, 32, 36, 45]), a="12, 24, 36"),
        dict(stars=2, prompt="Find the answer.", work=big("11 × 6 ="), calc=True, a="66"),
        dict(stars=3, prompt="Is 45 a multiple of 6? Circle. Explain why.", work=fr(pick("Yes", "No")) + frs("6 × 7 = {B}", "6 × 8 = {B}"),
             a="No. 42 and 48: 45 is between them. 45 is odd; every multiple of 6 is even.", multistep=True),
        dict(stars=3, prompt="Find 12 × 6.", work=frs("10 × 6 = {B}", "2 × 6 = {B}", "12 × 6 = {B}"), a="60; 12; 72", multistep=True),
    ],
    exit=[
        dict(prompt="Find the missing number.", work=fr("6 × {B} = 36" + SP + "{B} ÷ 7 = 10"), a="6; 70"),
        dict(prompt="6 × 9 = 54. Write the 2 division facts.", work=fr("54 ÷ 6 = {B}" + SP + "54 ÷ 9 = {B}"), a="9; 6"),
    ],
)
L["student_intro"] = "In this lesson we will learn the 6 times-table. We use it to find division facts."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 blocks for box 2 and box 3, and 30 counters for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 3 · 6 times-table and division facts"
L["guide_url"] = "https://drive.google.com/file/d/1H9ynq1Nrp_ZtvbSe9QMsdR5iDOI8rxhR/view"
L["guide"] = guide(
    one="Recall the 6s by counting in 6s and doubling the 3s; every × fact gives 2 ÷ facts: “6 × 7 = 42, so 42 ÷ 6 = 7 and 42 ÷ 7 = 6.”",
    dnm="every multiple of 6 is even; ÷ is the inverse of ×; find the missing number in any place (3 × ___ = 18, ___ ÷ 7 = 10).",
    model="A number track and a hundred square in 6s, a 3s and 6s table (double), arrays for fact families.",
    avoid="Chanting only; ÷ written the wrong way around (6 ÷ 42); facts beyond 12 × 6.",
    strands=["multiply (fluency)", "place value (last week)", "subtract (last term)", "fractions (last month)"],
    checks=["6 × 3 = 18.", "Double 12 = 24.", "5 × 6 = 30."],
    gate="if the 3s or doubling are not secure, practice them first: the 6s are built from them.",
    vocab=[("multiple", "a number in a times-table"), ("fact family", "the 4 facts from 1 array"), ("inverse", "the opposite: ÷ undoes ×")],
    words=["“Count in 6s with me.”", "“Is it even? Every multiple of 6 is even.”", "“6 × 7 = 42. What 2 division facts do we know?”",
           "“What number is missing? Use the inverse.”"],
    routine="Say the 6s fact, double check with the 3s, write the 2 ÷ facts, check with the inverse.",
    route=["Hundred square: shade the 6s, all even.", "The 3s and 6s table: double.", "Count back in 6s on a track.",
           "6 × 7 = 42: 2 ÷ facts.", "True or False; sort multiples of 6."],
    ido_watch=["<b>Skips a multiple (6, 12, 24):</b> “Count from a fact you know: 2 × 6 = 12, 3 × 6 = 18.”",
               "<b>Says 45 is a multiple of 6:</b> “Is it even? Is it in the track?”"],
    talk="Partner A says a 6s fact; partner B says the 2 ÷ facts. Swap.",
    wedo_watch=["<b>Writes 7 ÷ 42:</b> “The total goes first: 42 ÷ 7.”", "<b>Puts 63 with the multiples:</b> “63 is odd. Multiples of 6 are even.”"],
    stuck="Use the multiplication chart's 6s column. Point to the fact, then read the ÷ facts from the same cell.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts and hundred squares on the tables.",
    skip="Protect: the track, doubling and the ÷ facts. Leave the Explain problem and 12 × 6 until recall is secure.",
    exits=["9; 6. Shows: ÷ facts from a × fact.", "6; 70. Shows: finds the missing number in any place."],
    show="“6 × 8 = 48. Tell me 2 division facts.” (48 ÷ 6 = 8, 48 ÷ 8 = 6) “Is 15 a multiple of 6? How do you know?” (No: it is odd.)",
    stems="“6 × ___ = ___, so ___ ÷ 6 = ___.” “___ is a multiple of 6 because ___.” “The missing number is ___ because ___.”",
    support="A multiplication chart, a hundred square, counters, a number track in 6s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: multiple, fact family, inverse.",
                      point="Counting in 6s lands on the multiples of 6. ÷ is the inverse of ×: 6 × 7 = 42, so 42 ÷ 6 = 7.",
                      ell="Point to each number on the track as you count. Students echo. Frame: “___ is a multiple of 6.”",
                      student="“6, 12, 18, 24 ... 6 × 7 = 42, so 42 ÷ 6 = 7.” Rehearse: choral, partner, on your own.",
                      tier2="Use a multiplication chart, 6s column. Give counters in 6s to build the next multiple.",
                      watch="Students who add 1 each time (6, 7, 8). Response: “Count in 6s: jump 6 each time.”")

_NOTES = {
    "prereq": [
        N("In this problem we use the 3 times-table.", "6 groups of 3: 18.", ["Count in 3s 6 times.", "Write 18."], "Frame: “6 × 3 = ___.”",
          "Multiplication chart.", "Writing 9. Response: “6 groups of 3, not 6 + 3.”", stuck="Gate: if the 3s are not secure, practice them first.",
          tools=[MC_T(3)]),
        N("In this problem we double.", "Double means 2 times: 12 + 12 = 24.", ["10 + 10 = 20.", "2 + 2 = 4.", "24."], "Frame: “Double 12 is ___.”",
          "Base 10 blocks.", "Writing 14. Response: “Double: 2 lots of 12.”", tools=[CNT_T(24)]),
        N("In this problem we multiply by 6.", "5 × 6 = 30: half of 10 × 6 = 60.", ["10 × 6 = 60.", "Half of 60 = 30."], "Frame: “5 × 6 = ___.”",
          "Count in 6s on fingers.", "Writing 11. Response: “5 groups of 6.”", tools=[MC_T(6)]),
    ],
    "ido": [
        N("In this problem we count in 6s on a hundred square.", "Counting in 6s jumps 6 each time. Every shaded number is even because 6 is even.",
          ["Start at 6.", "Count on 6: 12.", "Shade each one to 60.", "Look at the ones digits: 0, 2, 4, 6, 8."], "Pre-teach “even”, “odd”. Frame: “They are all ___.”",
          "Count on with a counter, 6 jumps each time.", "Shading 13 (adding 7). Response: “Count on 6 from 6: 7, 8, 9, 10, 11, 12.”",
          say="“6 is even, so all the multiples of 6 are even.”", tools=[HSQ6]),
        N("In this problem we double the 3s.", "6 is double 3, so each 6s fact is double the 3s fact. The dashed line splits each row of 6 into 2 groups of 3.",
          ["Read the 3s fact: 4 × 3 = 12.", "Double it: 24.", "Write 4 × 6 = 24."], "Point to each half: “3 and 3 make 6.”", "Cover one half of the array: 4 × 3. Then show both.",
          "Adding 3 (12 + 3 = 15). Response: “Double means 2 times: 12 + 12.”", student="“4 × 3 = 12, so 4 × 6 = 24.”", tools=[SPLIT(4, 6, 3), MC_T(6)]),
    ],
    "wedo": [
        N("In this problem we count back in 6s.", "Back in 6s: 60, 54, 48, 42, 36, 30. Each jump takes 6 away.", ["Start at 60.", "Take 6: 54.", "Keep going."],
          "Frame: “6 less than ___ is ___.”", "Number line from 0 to 60 in 6s.", "Writing 50 (taking 10). Response: “Back 6, not 10.”", tools=[NL_T(30, 60, 6, jumps=BACK6)]),
        N("In this problem we write 2 division facts.", "The array has 6 rows of 7: 42. Share 42 into 6 rows: 7. Into 7 columns: 6.",
          ["Point to 6 rows: 42 ÷ 6 = 7.", "Point to 7 columns: 42 ÷ 7 = 6."], "Partners say the facts while pointing.", "Cover rows of the array.",
          "Writing 42 ÷ 6 = 6. Response: “How many in each row?”", tools=[ARR_T(6, 7)]),
        N("In this problem we check true or false.", "6 × 6 = 36, not 32 (36 is 5 × 6 + 6). 6 × 10 = 60, so 60 ÷ 6 = 10: true.",
          ["Find 6 × 6: 36. False.", "Check 6 × 10 = 60. True."], "Frame: “It is false because ___.”", "Multiplication chart.",
          "Circling True for 32. Response: “Is 32 in the 6s track?”", tools=[MC_T(6)]),
        N("In this problem we sort multiples of 6.", "A multiple of 6 is in the 6s count; it is always even. 15 and 63 are odd, 20 is not in the count.",
          ["Read a card.", "Is it in the 6s? Check the track.", "Write it in the right row."], "Frame: “___ is a multiple of 6.”",
          "Keep the 6s track on the table.", "Putting 20 with the multiples (it is even). Response: “Even, but is 20 in the 6s count?”", tools=[HSQ6]),
    ],
    "youdo": [
        N("In this problem we count in 6s.", "6, 12, 18, 24, 30, 36: add 6 each time.", ["Look at the numbers.", "Add 6 to find the next one.", "Write it."],
          "Frame: “6 more than ___ is ___.”", "A number line in 6s.", "Writing 13. Response: “Add 6, not 1.”", tell="“Jump 6 every time.”",
          tools=[NL_T(0, 36, 6)]),
        N("In this problem we find the missing number.", "Use the inverse: 3 × ? = 18 is 18 ÷ 3 = 6. ? ÷ 6 = 5 is 5 × 6 = 30. 6 × ? = 48: 8.",
          ["Read the sentence.", "Ask: what times 3 is 18?", "Check with the inverse."], "Frame: “The missing number is ___.”",
          "Multiplication chart: find 18 in the 3s column.", "Writing 15 for 3 × ___ = 18 (18 − 3). Response: “3 times what is 18?”",
          tell="“Check: put your number in the box. Is it true?”", tools=[MC_T(6), MC_T(3)]),
        N("In this problem we double the 3s fact.", "4 × 3 = 12. 6 is double 3, so 4 × 6 = 24.", ["Find 4 × 3.", "Double it."], "Frame: “Double ___ is ___.”",
          "Counters in 4 rows of 3, then 4 rows of 6.", "Writing 15. Response: “Double: 12 + 12.”", tell="“6 is double 3.”", tools=[SPLIT(4, 6, 3)]),
        N("In this problem we write 2 division facts.", "6 × 8 = 48 gives 48 ÷ 6 = 8 and 48 ÷ 8 = 6: ÷ is the inverse.", ["Start with 48.", "÷ 6 = 8.", "÷ 8 = 6."],
          "Frame: “48 ÷ ___ = ___.”", "An array of 6 by 8.", "Writing 6 ÷ 48. Response: “The total goes first.”", tell="“Start with the total.”", tools=[ARR_T(6, 8), BAR_T(48, 6, 8)]),
        N("In this problem we circle all the multiples of 6.", "12, 24 and 36 are in the 6s count. 15 and 45 are odd. 32 is not in the count.",
          ["Read each number.", "Is it in the 6s track?", "Circle every one that is."], "Pre-teach “all”. Frame: “___ is a multiple of 6.”",
          "Give the 6s track.", "Circling only 1 number. Response: “All: there can be more than 1.”", tell="“There is more than 1 answer.”", tools=[HSQ6]),
        N("In this problem we multiply on grid paper.", "11 × 6 = 66: 10 × 6 = 60, add 1 more group of 6.", ["10 × 6 = 60.", "60 + 6 = 66."], "Frame: “11 × 6 = ___.”",
          "Multiplication chart.", "Writing 17 (11 + 6). Response: “11 groups of 6.”", tell="“Use 10 × 6, then 1 more 6.”", tools=[MC_T(6), ARR_T(11, 6)]),
        N("In this problem we explain.", "6 × 7 = 42 and 6 × 8 = 48, so 45 is not in the 6s. Also 45 is odd and multiples of 6 are even.",
          ["6 × 7 = 42.", "6 × 8 = 48.", "45 is between: No."], "Frame: “45 is not a multiple of 6 because ___.”", "The 6s track.",
          "Circling Yes. Response: “Count in 6s. Do you land on 45?”", tell="“Look for 45 in the 6s.”", reveals="Reasons about multiples. Skip if overloaded.",
          tools=[NL_T(36, 54, 3, marks=[45], jumps=[[36, 42, "+6"], [42, 48, "+6"], [48, 54, "+6"]])]),
        N("In this problem we find 12 × 6.", "12 = 10 + 2, so 12 × 6 = 10 × 6 + 2 × 6 = 60 + 12 = 72.", ["10 × 6 = 60.", "2 × 6 = 12.", "60 + 12 = 72."],
          "Frame: “___ + ___ = ___.”", "An array of 12 by 6 split after 10 rows.", "Writing 62. Response: “2 × 6 is 12, not 2.”", tell="“Split 12 into 10 and 2.”",
          reveals="Uses known facts to find bigger ones. Skip if overloaded.", tools=[SPLIT(6, 12, 10)]),
    ],
    "exit": [
        N("In this problem we find the missing number.", "6 × 6 = 36; 70 ÷ 7 = 10.", ["Use the inverse.", "Check."], "Read the question aloud.", "Read aloud.",
          "Writing 3 for ___ ÷ 7 = 10 (dividing). Note it.", reveals="Finds the unknown in any place.", tools=[MC_T(6), EQG_T(7, 10)]),
        N("In this problem we write 2 division facts.", "54 ÷ 6 = 9 and 54 ÷ 9 = 6.", ["Start with 54.", "Write both facts."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 6 ÷ 54. Note it.", reveals="÷ facts from a × fact.", tools=[ARR_T(6, 9)]),
    ],
}

# Visual / concrete support card for every problem (26 Nov), in the order of the def lists above (before the swap below).
_SUP = {
    "prereq": [
        S(["Make 6 groups of 3 counters.", "Count in 3s: 3, 6, 9, 12, 15, 18."], ["Draw 6 circles.", "Draw 3 dots in each circle.", "Count in 3s."],
          "“6 × 3 means 6 groups of 3. Count the groups in 3s.”", "Count in 3s on fingers first: 1 finger for each group.", [EQG_T(6, 3), MC_T(3)]),
        S(["Make 12 with 1 ten and 2 ones.", "Make 12 again.", "Put the tens together, then the ones: 24."], ["Draw a bar with 2 equal parts.", "Write 12 in each part.", "Add: 12 + 12."],
          "“2 × 12 means 2 groups of 12. Double 12.”", "Double 10, then double 2, then add.", [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 12, "total": "?", "answer": 24}]),
        S(["Make 5 rows of 6 counters.", "Count in 6s: 6, 12, 18, 24, 30."], ["Draw an array: 5 rows of 6 dots.", "Count each row in 6s."],
          "“5 × 6 is 5 groups of 6. It is half of 10 × 6.”", "Count in 5s 6 times: 5, 10 ... 30. The answer is the same.", [ARR_T(5, 6)]),
    ],
    "ido": [
        S(["Put a counter on 6 on a hundred square.", "Count on 6 squares. Put a counter on 12.", "Keep going to 60.", "Look at the ones digits."],
          ["Draw a number line from 0 to 60.", "Draw jumps of 6.", "Circle the numbers you land on."],
          "“6 is even. Even + even is even, so every jump of 6 lands on an even number.”", "Partner act it out: one jumps 6, one says the number.", [HSQ6, NL_T(0, 60, 6)]),
        S(["Make 4 rows of 3 red counters.", "Make 4 rows of 3 yellow counters next to them.", "Count all: 24."],
          ["Draw 4 rows of 3 dots.", "Draw 4 more rows of 3 dots beside them.", "Ring each row of 6."],
          "“6 is 3 + 3. So 4 sixes is 4 threes and 4 threes again.”", "Start with 2 × 3 = 6 and 2 × 6 = 12.", [SPLIT(4, 6, 3)]),
    ],
    "wedo": [
        S(["Make 60 with 6 rows of 10 counters, or 10 cups of 6.", "Take away 1 cup of 6 each time.", "Say the number left."],
          ["Draw a number line from 30 to 60.", "Draw jumps back of 6.", "Write each number."],
          "“Count back in 6s: each jump takes 6 away.”", "Count back in 6s from 18 first: 18, 12, 6.", [NL_T(30, 60, 6, jumps=BACK6)]),
        S(["Share 42 counters into 6 cups. Count 1 cup: 7.", "Share 42 counters into 7 cups. Count 1 cup: 6."],
          ["Draw the array: 6 rows of 7.", "Ring the rows: 6 rows of 7.", "Ring the columns: 7 columns of 6."],
          "“One array, 2 division facts. ÷ undoes ×.”", "Use a smaller array first: 2 rows of 3 = 6.", [ARR_T(6, 7), BAR_T(42, 6, 7)]),
        S(["Make 6 rows of 6 counters. Count: 36, not 32.", "Share 60 counters into 6 cups: 10 in each."],
          ["Draw 6 rows of 6 dots and count in 6s.", "Draw a bar of 60 split into 6 equal parts."],
          "“Check each fact. True means both sides are equal.”", "Make the true fact first, then fix the false one.", [ARR_T(6, 6), BAR_T(60, 6, 10)]),
        S(["Take 18 counters. Make rows of 6. No counters left: a multiple.", "Do the same for 15, 36, 20, 6 and 63."],
          ["Shade the 6s on a hundred square.", "Is the card number shaded? Write it in that row."],
          "“A multiple of 6 makes rows of 6 with none left over.”", "Sort only 6, 15 and 18 first.", [HSQ6]),
    ],
    "youdo": [
        S(["Make cups of 6 counters.", "Add 1 cup each time and count."], ["Draw a number line from 0 to 36.", "Draw jumps of 6.", "Write the missing numbers."],
          "“Each step on the track adds 6.”", "Say the 6s aloud with a partner first.",
          [NL_T(0, 36, 6, jumps=[[0, 6, "+6"], [6, 12, "+6"], [12, 18, "+6"], [18, 24, "+6"], [24, 30, "+6"], [30, 36, "+6"]])]),
        S(["3 × ? = 18: share 18 counters into 3 rows. Count 1 row: 6.", "? ÷ 6 = 5: make 5 cups of 6. Count: 30.", "6 × ? = 48: make rows of 6 until you have 48: 8 rows."],
          ["Draw a bar of 18 with 3 equal parts.", "Draw 5 groups of 6 dots.", "Use the 6s column on the chart: find 48."],
          "“The missing number makes the sentence true. Use the inverse to find it.”", "Do 3 × ? = 18 first with real counters.", [ARR_T(3, 6), EQG_T(5, 6)]),
        S(["Make 4 rows of 3 counters: 12.", "Add 4 more rows of 3 beside them: 24."], ["Draw 4 rows of 3 dots.", "Draw the same again beside them.", "Ring each row of 6."],
          "“6 is double 3, so 4 × 6 is double 4 × 3.”", "Double 2 × 3 = 6 first: 2 × 6 = 12.", [SPLIT(4, 6, 3)]),
        S(["Share 48 counters into 6 cups: 8 in each.", "Share 48 counters into 8 cups: 6 in each."], ["Draw 6 rows of 8 dots.", "Ring the rows, then the columns."],
          "“The total, 48, goes first in each division fact.”", "Say the fact with the array: “48 shared into 6 rows is 8.”", [ARR_T(6, 8), BAR_T(48, 6, 8)]),
        S(["Build each number with counters in rows of 6.", "None left over: circle it."], ["Shade the 6s on a hundred square.", "Circle each number that is shaded."],
          "“A multiple of 6 is in the 6s count. It is always even.”", "Check the odd numbers first: 15 and 45 are odd, so they are not multiples of 6.", [HSQ6]),
        S(["Make 10 cups of 6 counters: 60.", "Add 1 more cup of 6: 66."], ["Draw 10 rows of 6 dots and 1 more row.", "Write 60 + 6."],
          "“11 × 6 is 10 sixes and 1 more six.”", "Use 10 × 6 = 60 first, then add 6.", [ARR_T(11, 6), MC_T(6)]),
        S(["Take 45 counters.", "Make rows of 6.", "3 are left over: 45 is not a multiple of 6."], ["Draw a number line from 36 to 54.", "Jump in 6s: 36, 42, 48.", "Mark 45: we jump over it."],
          "“45 is between 42 and 48, so it is not in the 6s count.”", "Ask: “Is 45 even?”", [NL_T(36, 54, 3, marks=[45], jumps=[[36, 42, "+6"], [42, 48, "+6"], [48, 54, "+6"]])]),
        S(["Make 10 rows of 6 counters: 60.", "Make 2 more rows of 6: 12.", "Put them together: 72."], ["Draw an array of 6 rows of 12.", "Draw a line after 10 columns.", "Find each part, then add."],
          "“12 is 10 and 2. So 12 × 6 is 10 × 6 and 2 × 6.”", "Do 11 × 6 first, then 12 × 6.", [SPLIT(6, 12, 10)]),
    ],
    "exit": [
        S(["Make rows of 6 counters until you have 36: 6 rows.", "Make 7 cups of 10 counters: 70."], ["Draw 6 rows of 6 dots.", "Draw a bar with 7 parts of 10."],
          "“Use the inverse. What makes the sentence true?”", "Exit ticket: support only after the student tries alone.", [MC_T(6), EQG_T(7, 10)]),
        S(["Share 54 counters into 6 cups: 9 in each.", "Share 54 counters into 9 cups: 6 in each."], ["Draw 6 rows of 9 dots.", "Ring the rows, then the columns."],
          "“One array, 2 division facts. The total goes first.”", "Exit ticket: support only after the student tries alone.", [ARR_T(6, 9)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 2.", steps=["Read 8 × 2.", "Count in 2s 8 times.", "Write 16."],
       point="8 × 2 is 8 groups of 2. It is double 8.", ell="Frame: “8 × 2 = ___.”", tier2="Give a multiplication chart, 2s column.",
       watch="Writing 10 (8 + 2). Response: “8 groups of 2, not 8 add 2.”", tools=[MC_T(2), EQG_T(8, 2)],
       support=S(["Make 8 groups of 2 counters.", "Count in 2s: 2, 4 ... 16."], ["Draw 8 rows of 2 dots.", "Count in 2s."],
                 "“× 2 is double. Double 8 is 16.”", "Start with 4 × 2 = 8, then double it.", [EQG_T(8, 2)])),
    gd(intro="In this box we add 10.", steps=["Read 340 + 10.", "Find the tens digit: 4.", "1 more ten: 5 tens.", "Write 350."],
       point="Adding 10 changes the tens digit. The hundreds and ones stay the same.", ell="Frame: “10 more than 340 is ___.”",
       tier2="Give base 10 blocks: 3 hundreds and 4 tens.", watch="Writing 341 (adding 1). Response: “10 is 1 ten. Which digit is the tens?”",
       tools=[{"k": "pvchart", "digits": 340}, NL_T(300, 400, 10, marks=[340], jumps=[[340, 350, "+10"]])],
       support=S(["Make 340: 3 hundreds and 4 tens.", "Add 1 ten.", "Count: 3 hundreds and 5 tens is 350."], ["Draw a number line from 300 to 400 in 10s.", "Jump 10 from 340."],
                 "“+ 10 is 1 more ten. The tens digit goes up by 1.”", "Do 40 + 10 first, then 340 + 10.", [{"k": "pvchart", "digits": 340}])),
    gd(intro="In this box we subtract.", steps=["Write 63 − 28 in columns.", "Ones: 3 − 8? Exchange 1 ten for 10 ones.", "13 − 8 = 5.", "5 tens − 2 tens = 3 tens: 35."],
       point="We exchange 1 ten for 10 ones when there are not enough ones.", ell="Frame: “63 − 28 = ___.”", tier2="Give base 10 blocks to make 63.",
       watch="Writing 45 (8 − 3 in the ones). Response: “Top number first: 3 − 8. Exchange a ten.”",
       tools=[{"k": "column", "op": "-", "a": 63, "b": 28}, NL_T(30, 65, 5, marks=[63], jumps=[[63, 43, "−20"], [43, 35, "−8"]])],
       support=S(["Make 63 with 6 tens and 3 ones.", "Exchange 1 ten for 10 ones.", "Take away 2 tens and 8 ones.", "Count what is left: 35."],
                 ["Draw a number line.", "Jump back 20 from 63 to 43.", "Jump back 8 from 43 to 35."],
                 "“We need 8 ones but have 3, so we exchange a ten.”", "Try 63 − 20 first, then take 8 more.",
                 [{"k": "column", "op": "-", "a": 63, "b": 28}])),
    gd(intro="In this box we find half.", steps=["Half means 2 equal parts.", "Share 30 into 2 equal groups.", "Write 15."],
       point="Half of 30 is one of 2 equal parts: 15 + 15 = 30.", ell="Frame: “Half of 30 is ___.”", tier2="Give 30 counters to share.",
       watch="Writing 60 (double). Response: “Half is smaller. Share into 2 equal parts.”", tools=[{"k": "barmodel", "mode": "share", "total": 30, "groups": 2, "each": "?", "answer": 15}, CNT_T(30)],
       support=S(["Take 30 counters.", "Share them into 2 groups, 1 at a time.", "Count 1 group: 15."], ["Draw a bar for 30.", "Split it into 2 equal parts.", "Write 15 in each part."],
                 "“Half means 2 equal parts. 15 and 15 make 30.”", "Halve 3 tens: 1 ten and 5 ones.", [{"k": "barmodel", "mode": "share", "total": 30, "groups": 2, "each": "?", "answer": 15}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# CCSS gap (OA test Q6): keep the missing-number problem on the main sheet (the page cap moves early ★ problems to
# Extra Practice), so it takes the ★★ slot and the 6 × 8 division facts take its ★ slot.
_y = L["youdo"]
_y[1], _y[3] = _y[3], _y[1]
_y[1]["stars"], _y[3]["stars"] = 1, 2

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 2, "showTotal": True}, {"k": "countingstick", "step": 2}, {"k": "multchart", "col": 2}],
        [{"k": "pvchart", "digits": 340}, {"k": "base10", "a": 340, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 340, "split": True}],
        [{"k": "base10", "a": 63, "b": 28, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 63, "b": 28}, {"k": "numberline", "from": 30, "to": 65, "step": 5, "marks": [63], "jumps": [[63, 43, "−20"], [43, 35, "−8"]]}],
        [{"k": "barmodel", "mode": "share", "total": 30, "groups": 2, "each": "?", "answer": 15}, {"k": "sharemat", "total": 30, "groups": 2, "mode": "share", "answer": 15}, {"k": "equalgroups", "groups": 2, "each": "?", "total": 30, "answer": 15}],
    ],
    "prereq": [
        [{"k": "array", "rows": 6, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}],
        [{"k": "counters", "n": 24}, {"k": "array", "rows": 2, "cols": 12, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 12, "total": "?", "answer": 24}],
        [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
    ],
    "ido": [
        [{"k": "countingstick", "step": 6}, {"k": "hundred", "multiples": 6}, {"k": "numberline", "from": 0, "to": 60, "step": 6}],
        [{"k": "array", "rows": 4, "cols": 6, "split": 3, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [4]}, {"k": "multchart", "col": 6}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 30, "to": 60, "step": 6, "jumps": [[60, 54, "−6"], [54, 48, "−6"], [48, 42, "−6"], [42, 36, "−6"], [36, 30, "−6"]]}, {"k": "hundred", "end": 100, "multiples": 6}, {"k": "countingstick", "step": 6}],
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "countingstick", "step": 6}, {"k": "hundred", "multiples": 6}],
    ],
    "youdo": [
        [{"k": "countingstick", "step": 6}, {"k": "numberline", "from": 0, "to": 36, "step": 6}, {"k": "hundred", "end": 100, "multiples": 6}],
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [6]}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
        [{"k": "array", "rows": 4, "cols": 6, "split": 3, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [4]}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "countingstick", "step": 6}, {"k": "hundred", "multiples": 6}],
        [{"k": "array", "rows": 11, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "numberline", "from": 36, "to": 54, "step": 3, "marks": [45], "jumps": [[36, 42, "+6"], [42, 48, "+6"], [48, 54, "+6"]]}, {"k": "hundred", "end": 100, "multiples": 3}, {"k": "countingstick", "step": 3}],
        [{"k": "array", "rows": 6, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12, "ask": [6]}, {"k": "multchart", "col": 12, "hit": [6, 12]}],
    ],
    "exit": [
        [{"k": "array", "rows": 7, "cols": 10, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [6]}, {"k": "multchart", "col": 9, "hit": [6, 9]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 8, "each": 2, "total": 16}, {"k": "array", "rows": 8, "cols": 2, "showTotal": True}),
        ({"k": "pvchart", "digits": 340}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "marks": [340], "jumps": [[340, 350, "+10"]]}),
        ({"k": "column", "op": "-", "a": 63, "b": 28}, {"k": "numberline", "from": 30, "to": 65, "step": 5, "marks": [63], "jumps": [[63, 43, "−20"], [43, 35, "−8"]]}),
        ({"k": "sharemat", "total": 30, "groups": 2, "mode": "share", "answer": 15}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 2, "each": "?", "answer": 15}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 6, "each": 3, "total": 18}, {"k": "equalgroups", "groups": 6, "each": 3, "total": 18}),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 12, "total": "?", "answer": 24}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 12, "total": "?", "answer": 24}),
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
    ],
    "ido": [
        ({"k": "hundred", "multiples": 6}, {"k": "numberline", "from": 0, "to": 60, "step": 6}),
        ({"k": "array", "rows": 4, "cols": 6, "split": 3, "showTotal": True}, {"k": "array", "rows": 4, "cols": 6, "split": 3, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 30, "to": 60, "step": 6, "jumps": [[60, 54, "−6"], [54, 48, "−6"], [48, 42, "−6"], [42, 36, "−6"], [36, 30, "−6"]]}, {"k": "numberline", "from": 30, "to": 60, "step": 6, "jumps": [[60, 54, "−6"], [54, 48, "−6"], [48, 42, "−6"], [42, 36, "−6"], [36, 30, "−6"]]}),
        ({"k": "equalgroups", "groups": 6, "each": 7, "total": "?", "answer": 42}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 6, "total": "?", "answer": 36}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 6, "each": 10}),
        ({"k": "hundred", "multiples": 6}, {"k": "countingstick", "step": 6}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 36, "step": 6, "jumps": [[0, 6, "+6"], [6, 12, "+6"], [12, 18, "+6"], [18, 24, "+6"], [24, 30, "+6"], [30, 36, "+6"]]}, {"k": "numberline", "from": 0, "to": 36, "step": 6}),
        ({"k": "equalgroups", "groups": 6, "each": 8, "total": "?", "answer": 48}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 6, "split": 3, "showTotal": True}, {"k": "array", "rows": 4, "cols": 6, "split": 3, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 6, "total": 30}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 6, "total": "?", "answer": 18}),
        ({"k": "hundred", "multiples": 6}, {"k": "countingstick", "step": 6}),
        ({"k": "equalgroups", "groups": 11, "each": 6, "total": "?", "answer": 66}, {"k": "array", "rows": 11, "cols": 6, "showTotal": True}),
        ({"k": "numberline", "from": 36, "to": 54, "step": 3, "marks": [45], "jumps": [[36, 42, "+6"], [42, 48, "+6"], [48, 54, "+6"]]}, {"k": "numberline", "from": 36, "to": 54, "step": 3, "marks": [45], "jumps": [[36, 42, "+6"], [42, 48, "+6"], [48, 54, "+6"]]}),
        ({"k": "array", "rows": 6, "cols": 12, "split": 10, "showTotal": True}, {"k": "array", "rows": 6, "cols": 12, "split": 10, "showTotal": True}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 7, "each": 10, "total": 70}, {"k": "barmodel", "mode": "group", "total": 70, "groups": 7, "each": 10}),
        ({"k": "equalgroups", "groups": 6, "each": 9, "total": "?", "answer": 54}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}),
    ],
})
