"""Grade 4 · Compare calculations. Support block lesson (G4 W38).
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 7 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). Compare 2 calculations WITHOUT working them out: find the
number that stays the same, compare the number that changes. Add more: the total is greater. Take away more: less is
left. The same numbers in a different order give the same total. Pictures are our own: bar models drawn to the same
scale (taken-away parts crossed out). Test formats practised: <, > or =, multiple choice, "circle all that apply",
True / False with "Explain". Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, cmp, cbars

M = "−"
CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}
NL = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b}, **k)

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Count back in 1s. Write the next number.") + fr("2, 1, 0, {B}"), "−1",
       "Count back in 1s: 2, 1, 0, ___", "Negative numbers", "last week"),
    calc("6/10 + 25/100 =", "85/100", "Add fractions", "last month"),
    Wm(wq("A rectangle is 8 cm long and 3 cm wide. Find the perimeter.") + fr("Perimeter = {B} cm"), "22 cm",
       "A rectangle is 8 cm long and 3 cm wide. Find the perimeter.", "Perimeter", "last term"),
]

L = dict(
    id="G4_Compare_calculations", warm_h=30, check_h=46,
    tools=["compare", "column", "numberline", "grid"],
    grade="Grade 4",
    title="Compare calculations",
    ican="I can compare calculations without working them out.",
    ccss="",
    wrm="WRM Year 5 · Autumn Block 2 · Step 7",
    prereq=[
        dict(q=wq("Circle the greater number.") + choices(["361", "261"]), a="361", slide="Which is greater: 361 or 261?"),
        dict(q=wq("Write <, > or =.") + cmp("47", "74"), a="<", slide="47 ___ 74"),
        calc("45 + 30 =", "75", "Add tens", "check"),
    ],
    intro=dict(
        vocab=[("compare", "look at what is the same and what is different"), ("greater than", "more than: >"),
               ("less than", "fewer than: <")],
        svg=cbars([[("983", 983, "a"), ("410", 410, "b")], [("983", 983, "a"), ("510", 510, "b")]]),
        rule="Do not calculate. Find the number that is the same. Compare the numbers that change.",
        stem="___ is the same. ___ is greater than ___, so ___ is greater.",
    ),
    ido=[
        dict(wide=True, prompt="Which answer is greater? Circle.", svg=cbars([[("983", 983, "a"), ("410", 410, "b")], [("983", 983, "a"), ("510", 510, "b")]]),
             work=choices(["983 + 410", "983 + 510"]), a="983 + 510",
             notes="983 is in both. 510 is greater than 410, so the second bar is longer. No need to add."),
        dict(prompt="Write <, > or =.", work=cmp("47 + 28", "37 + 28") + cmp("64 + 91", "91 + 64"), a=">; =",
             notes="28 is in both: 47 > 37, so >. The same 2 numbers in a different order: =."),
        dict(wide=True, prompt="Which answer is greater? Circle.",
             svg=cbars([[("?", 573, "c"), ("410", 410, "x")], [("?", 473, "c"), ("510", 510, "x")]]),
             work=choices([f"983 {M} 410", f"983 {M} 510"]), a=f"983 {M} 410",
             notes="Both start at 983. Take away more, less is left. 410 is less than 510, so 983 − 410 is greater."),
    ],
    wedo=[
        dict(prompt="Write <, > or =.", work=cmp(f"651 {M} 286", f"651 {M} 283"), a="<",
             notes="Both start at 651. 286 is more than 283: more taken away, less left."),
        dict(prompt="Circle the calculation with the greatest answer.", work=mc(["9,825 + 4,126", "9,825 + 4,326", "9,925 + 4,126"]),
             a="b) 9,825 + 4,326 (200 more, not 100 more)"),
        dict(prompt="Tiny says: “564 + 478 = 563 + 479.” Circle True or False. Explain.", work=TF,
             a="True. 563 is 1 less than 564 and 479 is 1 more than 478, so the total does not change."),
        dict(prompt="Circle all the calculations with an answer greater than 478 + 217.",
             work=choices(["478 + 218", "479 + 217", "477 + 217", "478 + 117"]), a="478 + 218 and 479 + 217"),
    ],
    youdo=[
        dict(stars=1, prompt="Write <, > or =.", work=cmp("345 + 120", "345 + 150"), a="<"),
        dict(stars=1, prompt="Write <, > or =.", work=cmp("72 + 19", "19 + 72"), a="="),
        dict(stars=1, prompt="Write <, > or =.", work=cmp(f"800 {M} 250", f"800 {M} 350"), a=">"),
        dict(stars=2, prompt="Circle the calculation with the greatest answer.", work=mc(["463 + 127", "563 + 127", "483 + 127"]), a="b) 563 + 127"),
        dict(stars=2, prompt="Write <, > or =.", work=cmp(f"789 {M} 593", f"889 {M} 593"), a="<"),
        dict(stars=2, prompt=f"Circle all with an answer greater than 5,618 {M} 3,257.",
             work=choices([f"5,618 {M} 4,257", f"5,618 {M} 1,257", f"5,619 {M} 3,257", f"6,618 {M} 3,257"]),
             a=f"5,618 {M} 1,257, 5,619 {M} 3,257 and 6,618 {M} 3,257"),
        dict(stars=3, prompt="16,853 + 23,671 = 40,524. Use it. Find 16,953 + 23,671.", work=fr("16,953 + 23,671 = {B}"),
             a="40,624 (16,953 is 100 more, so the total is 100 more)"),
        dict(stars=3, prompt=f"Tiny says: “2,168 {M} 437 is greater than 2,168 {M} 435, because 437 is greater.” Circle True or False. Explain.",
             work=TF + fr("Take away more, and {B} is left."), a=f"False. 437 is more taken away, so less is left: 2,168 {M} 437 is less."),
    ],
    exit=[
        dict(wide=True, prompt="Write <, > or =.", work=cmp(f"4,560 {M} 917", f"4,560 {M} 1,380"), a=">"),
        dict(wide=True, prompt="Which answer is greater? Circle.", work=choices(["872 + 316", "872 + 416"]), a="872 + 416"),
    ],
)
L["student_intro"] = "In this lesson we will compare 2 calculations. We look at what is the same and what changes."

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 7 · Compare calculations"
L["guide_url"] = "https://drive.google.com/file/d/1SKdOvaTu7j5kaKQUxFKJmiRXEbxMtft1/view"
L["guide"] = guide(
    one="We compare calculations by their structure, not by working them out: “983 is the same. 510 is greater than 410, so 983 + 510 is greater.”",
    dnm="Do not calculate. Add more: the total is greater. Take away more: less is left (a smaller difference). The same numbers in any order: =.",
    model="Bar models drawn to the same scale: the part that is the same lines up, so the eye sees the part that changes.",
    avoid="Working out both answers. Saying a greater number taken away gives a greater answer.",
    strands=["multiplication facts (fluency)", "negative numbers (last week)", "add fractions (last month)", "perimeter (last term)"],
    checks=["361 is greater than 261.", "47 < 74.", "45 + 30 = 75."],
    gate="if students mix up < and >, stop: say the words first (“greater than”, “less than”), then write the symbol: the open side faces the greater number.",
    vocab=[("compare", "look at what is the same and what is different"), ("greater than", "more than: >"), ("less than", "fewer than: <")],
    words=["“Cover the answers. What is the same? What changed?”", "“Did we add more or less?”", "“Did we take away more or less? What is left?”",
           "“How do you know without working it out?”"],
    routine="Underline the number that is the same. Circle the numbers that change. Compare them. Decide: add more = greater; take away more = less left. Write the sign.",
    route=["Addition with bars: 983 + 410 or 983 + 510.", "The same 2 numbers in a different order: =.", "Subtraction with bars: take away more, less left.",
           "Same number taken away, greater start: greater.", "Larger numbers: find the digit that changes.", "Then: 1 more and 1 less keeps the total the same."],
    ido_watch=["<b>Works out both answers:</b> “Cover the answers. What is the same?”", "<b>Says 983 − 510 is greater:</b> “Cut more off the bar. Is more left or less?”"],
    talk="Partner A underlines what is the same. Partner B says what changed and gives the sign. Swap.",
    wedo_watch=["<b>Picks 9,925 + 4,126:</b> “Which number changed? By how much? 100 or 200?”", "<b>Says Tiny is wrong:</b> “1 less here, 1 more there. Does the total change?”"],
    stuck="Draw the 2 bars to the same scale. Shade the part that is the same. Look only at the part that changes.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Remind: “No working out.”",
    skip="Protect: <, > or = with 1 number the same, for + and for −. Leave 1 more 1 less (★★★ 7) and Tiny (★★★ 8) until single pairs are secure.",
    exits=[f"4,560 {M} 917 > 4,560 {M} 1,380 (less taken away).", "872 + 416 is greater (416 > 316)."],
    show="Show 872 + 316 and 872 + 416 as bars. “Which is greater, and how do you know without adding?”",
    stems="“___ is the same.” “___ is greater than ___, so ___.” “If I take away more, less is left.”",
    support="Bar model strips, place value counters, a 0 to 1,000 number line.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line from −5 to 5 for box 2, a hundredths grid for box 3 and squared paper for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: compare, greater than and less than.",
                      point="983 is in both bars, so we only compare 410 and 510. 510 is greater, so 983 + 510 is greater. We see it in the longer bar, no adding.",
                      ell="Say the words, then the sign: “greater than” (>), “less than” (<). Hands: wide side to the greater number.",
                      student="“983 is the same. 510 is greater than 410, so 983 + 510 is greater.” Choral, partner, alone.",
                      tier2="Cover 983 in both with a card. Compare only what is left: 410 or 510.",
                      watch="Students who start column addition. Response: “Stop. What is the same? Compare only what changes.”")

attach(L, {
    "prereq": [
        N("In this problem we compare 2 numbers.", "Both have 6 tens and 1 one. 3 hundreds is more than 2 hundreds, so 361 is greater.",
          ["Look at the hundreds.", "3 is greater than 2.", "Circle 361."], "Frame: “361 is greater than 261.”", "Place value chart with the 2 numbers.",
          "Circling 261. Response: “Which has more hundreds?”"),
        N("In this problem we write a sign.", "47 has 4 tens, 74 has 7 tens. 47 is less, so 47 < 74.", ["Compare the tens.", "Say “47 is less than 74.”", "Write <."],
          "Say the words first, then the sign.", "The open side faces the greater number.", "Writing >. Response: “Read it aloud: 47 is less than 74.”",
          tools=[CMP(47, 74)]),
        N("In this problem we add tens.", "45 + 30: 4 tens and 3 tens are 7 tens. 75.", ["Add the tens: 4 + 3 = 7.", "Keep the 5 ones.", "75."],
          "Frame: “4 tens and 3 tens are 7 tens.”", "Number line: jump 3 tens from 45.", "Writing 48. Response: “30 is 3 tens, not 3 ones.”",
          tools=[NL(40, 80, step=5)]),
    ],
    "ido": [
        N("In this problem we compare 2 additions.", "983 is in both, so it does not change the comparison. 510 > 410, so the bar is longer: 983 + 510 is greater.",
          ["Underline 983 in both.", "Compare 410 and 510.", "Circle 983 + 510."], "Frame: “983 is the same. 510 is greater than 410.”",
          "Cover 983 with a card.", "Adding both. Response: “Cover the answers. What is the same?”", say="“What is the same? What changed?”", tools=[CMP(410, 510)]),
        N("In this problem we write <, > or =.", "28 is in both: 47 > 37, so >. 64 + 91 and 91 + 64 have the same 2 numbers, so the totals are equal.",
          ["Underline the number that is the same.", "Compare the others.", "Same numbers, new order: =."], "Frame: “The numbers are the same, so =.”",
          "Bars: swap the 2 parts. Is the bar the same length?", "Writing < for 64 + 91 and 91 + 64. Response: “Are the numbers the same?”", tools=[CMP(47, 37)]),
        N("In this problem we compare 2 subtractions.", "Both start at 983. Cut 410 off one bar and 510 off the other. More cut off, less left: 983 − 410 is greater.",
          ["Underline 983.", "Who takes away more? 510.", "Less is left, so 983 − 410 is greater."], "Frame: “Take away more, less is left.”",
          "Cut 2 equal strips: cut more off one.", "Circling 983 − 510. Response: “Cut more off. Is more left or less?”", tools=[CMP(410, 510)]),
    ],
    "wedo": [
        N("In this problem we compare 2 subtractions.", "651 is the same. 286 is more taken away than 283, so less is left: <.",
          ["Underline 651.", "286 > 283: more taken away.", "Less left: write <."], "Frame: “More taken away, less left.”",
          "Draw 2 bars: cross out a longer part on the left.", "Writing >. Response: “Which takes away more? What is left?”", tools=[CMP(286, 283)]),
        N("In this problem we choose the greatest.", "9,825 + 4,126 is the start. b) adds 200 more; c) adds 100 more. 200 more is greatest.",
          ["Compare each with 9,825 + 4,126.", "b) is 200 more. c) is 100 more.", "Circle b)."], "Frame: “b) is 200 more.”",
          "Highlight the digit that changes in each.", "Circling c) (9,925 looks biggest). Response: “How much more? 100 or 200?”"),
        N("In this problem we check Tiny.", "563 is 1 less than 564. 479 is 1 more than 478. 1 less and 1 more: the total stays the same.",
          ["Compare 564 and 563.", "Compare 478 and 479.", "Circle True."], "Frame: “1 less and 1 more, so the total is the same.”",
          "Move 1 counter from one pile to the other. Same total?", "Circling False. Response: “Did the total grow or just move?”"),
        N("In this problem we circle all that are greater.", "478 + 218 and 479 + 217 each add 1 more. 477 + 217 is 1 less; 478 + 117 is 100 less.",
          ["Compare each with 478 + 217.", "More or less?", "Circle the ones with more."], "Frame: “___ is 1 more, so it is greater.”",
          "Write + or − above the digit that changed.", "Circling only 1. Response: “Check every one. There can be more than 1.”"),
    ],
    "youdo": [
        N("In this problem we compare 2 additions.", "345 is the same. 120 < 150, so <.", ["Underline 345.", "Compare 120 and 150.", "Write <."],
          "Frame: “120 is less than 150.”", "Cover 345 with a card.", "Writing >. Response: “Which part is greater?”", tell="“Do not add. Look at what changes.”", tools=[CMP(120, 150)]),
        N("In this problem we compare 2 orders.", "72 + 19 and 19 + 72 use the same numbers, so they are equal.", ["Look at both numbers.", "They are the same.", "Write =."],
          "Frame: “The numbers are the same, so =.”", "Bars: swap the 2 parts.", "Writing >. Response: “Are the numbers the same?”", tell="“Look for the same numbers in a new order.”"),
        N("In this problem we compare 2 subtractions.", "800 is the same. 250 is less taken away than 350, so more is left: >.",
          ["Underline 800.", "250 < 350: less taken away.", "More left: write >."], "Frame: “Less taken away, more left.”",
          "Draw 2 bars and cross out the parts.", "Writing <. Response: “Which takes away less? What is left?”", tell="“Take away more, less is left.”"),
        N("In this problem we choose the greatest.", "127 is in all 3. 563 is the greatest first number, so b) is greatest.", ["Underline 127.", "Compare 463, 563, 483.", "Circle b)."],
          "Frame: “563 is the greatest, so b).”", "Place value chart for 463, 563, 483.", "Circling c) (8 tens). Response: “Look at the hundreds first.”", tell="“Compare hundreds first.”"),
        N("In this problem we compare 2 subtractions.", "593 is taken away from both. 889 starts 100 greater, so it leaves 100 more: <.",
          ["Underline 593.", "789 < 889.", "Write <."], "Frame: “The same taken away, a greater start.”", "2 bars: one 100 longer, cut the same part off both.",
          "Writing >. Response: “Same taken away. Which start is greater?”", tell="“Look at what is the same first.”"),
        N("In this problem we circle all that are greater.", "Taking away less (1,257) or starting greater (5,619 or 6,618) gives more. Taking away more (4,257) gives less.",
          ["Compare each with 5,618 − 3,257.", "Start greater or take away less?", "Circle those 3."], "Frame: “___ takes away less, so it is greater.”",
          "Write + or − above the digit that changed.", "Circling 5,618 − 4,257 (4 is greater). Response: “More taken away: more or less left?”", tell="“There can be more than 1 answer.”"),
        N("In this problem we use a fact.", "16,953 is 100 more than 16,853. 23,671 is the same. So the total is 100 more: 40,624.",
          ["Compare 16,853 and 16,953: 100 more.", "The other number is the same.", "40,524 + 100 = 40,624."], "Frame: “100 more, so the total is 100 more.”",
          "Highlight the hundreds digit that changed.", "Adding in columns. Response: “Use the fact. What changed?”", tell="“Use the fact. Do not add again.”",
          reveals="Uses a known fact to find a new total."),
        N("In this problem we explain Tiny's mistake.", "2,168 is the same. 437 is more taken away than 435, so less is left. 2,168 − 437 is less.",
          ["Underline 2,168.", "437 takes away more.", "Circle False."], "Frame: “Take away more, and less is left.”",
          "2 bars: cross out a longer part.", "Circling True. Response: “More taken away: more or less left?”", tell="“Taking away more leaves less.”",
          reveals="Reasons about subtraction structure."),
    ],
    "exit": [
        N("In this problem we compare 2 subtractions.", "917 is less taken away than 1,380, so more is left: >.", ["Underline 4,560.", "Compare what is taken away."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing <. Note it.", reveals="Same-start subtraction reasoning."),
        N("In this problem we compare 2 additions.", "872 is the same. 416 > 316.", ["Underline 872.", "Compare 316 and 416."], "Read the question aloud.",
          "Read aloud.", "Adding both. Note it.", reveals="Compares without calculating."),
    ],
})
