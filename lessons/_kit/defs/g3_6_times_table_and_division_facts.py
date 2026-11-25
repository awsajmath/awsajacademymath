"""Grade 3 · 6 times-table and division facts (G3 W02).
Sources: WRM Year 4 Autumn Block 4 (Multiplication and division A) Step 3 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Count in 6s on a number track and a hundred square; the 6s are double the
3s (4 × 3 = 12, so 4 × 6 = 24); every multiple of 6 is even; each × fact gives 2 ÷ facts (the inverse); 12 × 6 is
10 × 6 + 2 × 6. CCSS test format added (OA test Q6): the unknown in any position (3 × ___ = 18, ___ ÷ 7 = 10).
Other test formats: "circle all that apply", True / False equations, "Explain". Simplified for Grade 3 (SPED / ELL).
Year build yb76."""
from defs._yb76_g3 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, W, nc,
                           array, hsq, track, table, cards, sort_rows, choices, pick, MC_T, NL_T, ARR_T, CNT_T)

M6 = [6 * k for k in range(1, 11)]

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
        dict(prompt="True or False? Circle.", work=tf_rows("6 × 6 = 32", "54 ÷ 6 = 9"), a="False (36); True"),
        dict(prompt="Sort the numbers. Write each one in the table.", svg=cards([18, 15, 36, 20, 6, 63], w=72, h=54),
             work=vis(sort_rows(["Multiple of 6", "Not a multiple of 6"], w=520, lw=200, h=70)), a="Multiple of 6: 18, 36, 6. Not: 15, 20, 63."),
    ],
    youdo=[
        dict(stars=1, prompt="Count in 6s. Complete the track.", svg=track([6, 12, None, None, 30, None], cell=78), work="", a="18, 24, 36"),
        dict(stars=1, prompt="Find the missing number.", work=frs("3 × {B} = 18", "{B} ÷ 6 = 5", "6 × {B} = 48"), a="6; 30; 8"),
        dict(stars=1, prompt="Double the 3s fact.", work=frs("4 × 3 = {B}", "4 × 6 = {B}"), a="12; 24"),
        dict(stars=2, prompt="6 × 8 = 48. Write the 2 division facts.", work=frs("48 ÷ 6 = {B}", "48 ÷ 8 = {B}"), a="8; 6"),
        dict(stars=2, prompt="Circle all the multiples of 6.", work=choices([12, 15, 24, 32, 36, 45]), a="12, 24, 36"),
        dict(stars=2, prompt="Find the answer.", work=big("9 × 6 ="), calc=True, a="54"),
        dict(stars=3, prompt="Is 45 a multiple of 6? Circle. Explain why.", work=fr(pick("Yes", "No")) + frs("6 × 7 = {B}", "6 × 8 = {B}"),
             a="No. 42 and 48: 45 is between them. 45 is odd; every multiple of 6 is even.", multistep=True),
        dict(stars=3, prompt="Find 12 × 6.", work=frs("10 × 6 = {B}", "2 × 6 = {B}", "12 × 6 = {B}"), a="60; 12; 72", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find the missing number.", work=frs("6 × {B} = 36", "{B} ÷ 7 = 10"), a="6; 70"),
        dict(wide=True, prompt="6 × 9 = 54. Write the 2 division facts.", work=frs("54 ÷ 6 = {B}", "54 ÷ 9 = {B}"), a="9; 6"),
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
    avoid="Chanting only; ÷ written the wrong way round (6 ÷ 42); facts beyond 12 × 6.",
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

attach(L, {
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
          "Count on with a counter, 6 hops each time.", "Shading 13 (adding 7). Response: “Count on 6 from 6: 7, 8, 9, 10, 11, 12.”",
          say="“6 is even, so all the multiples of 6 are even.”", tools=[{"k": "hundred"}]),
        N("In this problem we double the 3s.", "6 is double 3, so each 6s fact is double the 3s fact. The dashed line splits each row of 6 into 2 groups of 3.",
          ["Read the 3s fact: 4 × 3 = 12.", "Double it: 24.", "Write 4 × 6 = 24."], "Point to each half: “3 and 3 make 6.”", "Cover one half of the array: 4 × 3. Then show both.",
          "Adding 3 (9 + 3 = 12). Response: “Double means 2 times: 9 + 9.”", student="“4 × 3 = 12, so 4 × 6 = 24.”", tools=[MC_T(6)]),
    ],
    "wedo": [
        N("In this problem we count back in 6s.", "Back in 6s: 60, 54, 48, 42, 36, 30. Each jump takes 6 away.", ["Start at 60.", "Take 6: 54.", "Keep going."],
          "Frame: “6 less than ___ is ___.”", "Number line from 0 to 60 in 6s.", "Writing 50 (taking 10). Response: “Back 6, not 10.”", tools=[NL_T(0, 60, 6)]),
        N("In this problem we write 2 division facts.", "The array has 6 rows of 7: 42. Share 42 into 6 rows: 7. Into 7 columns: 6.",
          ["Point to 6 rows: 42 ÷ 6 = 7.", "Point to 7 columns: 42 ÷ 7 = 6."], "Partners say the facts while pointing.", "Cover rows of the array.",
          "Writing 42 ÷ 6 = 6. Response: “How many in each row?”", tools=[ARR_T(6, 7)]),
        N("In this problem we check true or false.", "6 × 6 = 36, not 32 (36 is 5 × 6 + 6). 6 × 9 = 54, so 54 ÷ 6 = 9: true.",
          ["Find 6 × 6: 36. False.", "Check 6 × 9 = 54. True."], "Frame: “It is false because ___.”", "Multiplication chart.",
          "Circling True for 32. Response: “Is 32 in the 6s track?”", tools=[MC_T(6)]),
        N("In this problem we sort multiples of 6.", "A multiple of 6 is in the 6s count; it is always even. 15 and 63 are odd, 20 is not in the count.",
          ["Read a card.", "Is it in the 6s? Check the track.", "Write it in the right row."], "Frame: “___ is a multiple of 6.”",
          "Keep the 6s track on the table.", "Putting 20 with the multiples (it is even). Response: “Even, but is 20 in the 6s count?”", tools=[{"k": "hundred"}]),
    ],
    "youdo": [
        N("In this problem we count in 6s.", "6, 12, 18, 24, 30, 36: add 6 each time.", ["Look at the numbers.", "Add 6 to find the next one.", "Write it."],
          "Frame: “6 more than ___ is ___.”", "A number line in 6s.", "Writing 13. Response: “Add 6, not 1.”", tell="“Jump 6 every time.”",
          tools=[NL_T(0, 36, 6)]),
        N("In this problem we find the missing number.", "Use the inverse: 3 × ? = 18 is 18 ÷ 3 = 6. ? ÷ 6 = 5 is 5 × 6 = 30. 6 × ? = 48: 8.",
          ["Read the sentence.", "Ask: what times 3 is 18?", "Check with the inverse."], "Frame: “The missing number is ___.”",
          "Multiplication chart: find 18 in the 3s column.", "Writing 15 for 3 × ___ = 18 (18 − 3). Response: “3 times what is 18?”",
          tell="“Check: put your number in the box. Is it true?”", tools=[MC_T(6)]),
        N("In this problem we double the 3s fact.", "4 × 3 = 12. 6 is double 3, so 4 × 6 = 24.", ["Find 4 × 3.", "Double it."], "Frame: “Double ___ is ___.”",
          "Counters in 4 rows of 3, then 4 rows of 6.", "Writing 15. Response: “Double: 12 + 12.”", tell="“6 is double 3.”", tools=[ARR_T(4, 6)]),
        N("In this problem we write 2 division facts.", "6 × 8 = 48 gives 48 ÷ 6 = 8 and 48 ÷ 8 = 6: ÷ is the inverse.", ["Start with 48.", "÷ 6 = 8.", "÷ 8 = 6."],
          "Frame: “48 ÷ ___ = ___.”", "An array of 6 by 8.", "Writing 6 ÷ 48. Response: “The total goes first.”", tell="“Start with the total.”", tools=[ARR_T(6, 8)]),
        N("In this problem we circle all the multiples of 6.", "12, 24 and 36 are in the 6s count. 15 and 45 are odd. 32 is not in the count.",
          ["Read each number.", "Is it in the 6s track?", "Circle every one that is."], "Pre-teach “all”. Frame: “___ is a multiple of 6.”",
          "Give the 6s track.", "Circling only 1 number. Response: “All: there can be more than 1.”", tell="“There is more than 1 answer.”", tools=[{"k": "hundred"}]),
        N("In this problem we multiply on grid paper.", "9 × 6 = 54: 10 × 6 = 60, take 1 group of 6.", ["10 × 6 = 60.", "60 − 6 = 54."], "Frame: “9 × 6 = ___.”",
          "Multiplication chart.", "Writing 15. Response: “9 groups of 6.”", tell="“Use 10 × 6.”", tools=[MC_T(6)]),
        N("In this problem we explain.", "6 × 7 = 42 and 6 × 8 = 48, so 45 is not in the 6s. Also 45 is odd and multiples of 6 are even.",
          ["6 × 7 = 42.", "6 × 8 = 48.", "45 is between: No."], "Frame: “45 is not a multiple of 6 because ___.”", "The 6s track.",
          "Circling Yes. Response: “Count in 6s. Do you land on 45?”", tell="“Look for 45 in the 6s.”", reveals="Reasons about multiples. Skip if overloaded.",
          tools=[NL_T(36, 54, 6)]),
        N("In this problem we find 12 × 6.", "12 = 10 + 2, so 12 × 6 = 10 × 6 + 2 × 6 = 60 + 12 = 72.", ["10 × 6 = 60.", "2 × 6 = 12.", "60 + 12 = 72."],
          "Frame: “___ + ___ = ___.”", "An array of 12 by 6 split after 10 rows.", "Writing 62. Response: “2 × 6 is 12, not 2.”", tell="“Split 12 into 10 and 2.”",
          reveals="Uses known facts to find bigger ones. Skip if overloaded.", tools=[ARR_T(12, 6)]),
    ],
    "exit": [
        N("In this problem we find the missing number.", "6 × 6 = 36; 70 ÷ 7 = 10.", ["Use the inverse.", "Check."], "Read the question aloud.", "Read aloud.",
          "Writing 3 for ___ ÷ 7 = 10 (dividing). Note it.", reveals="Finds the unknown in any place."),
        N("In this problem we write 2 division facts.", "54 ÷ 6 = 9 and 54 ÷ 9 = 6.", ["Start with 54.", "Write both facts."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 6 ÷ 54. Note it.", reveals="÷ facts from a × fact."),
    ],
})

# CCSS gap (OA test Q6): keep the missing-number problem on the main sheet (the page cap moves early ★ problems to
# Extra Practice), so it takes the ★★ slot and the 6 × 8 division facts take its ★ slot.
_y = L["youdo"]
_y[1], _y[3] = _y[3], _y[1]
_y[1]["stars"], _y[3]["stars"] = 1, 2
