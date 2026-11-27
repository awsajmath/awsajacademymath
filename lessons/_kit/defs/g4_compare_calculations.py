"""Grade 4 · Compare calculations. Support block lesson (G4 W38).
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 7 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). Compare 2 calculations WITHOUT working them out: find the
number that stays the same, compare the number that changes. Add more: the total is greater. Take away more: less is
left. The same numbers in a different order give the same total. Pictures are our own: bar models drawn to the same
scale (taken-away parts crossed out). Test formats practised: <, > or =, multiple choice, "circle all that apply",
True / False with "Explain". Year build yb71."""
from lessons import lines as wlines
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, cmp, cbars

M = "−"
CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}
NL = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b}, **k)

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Count back in 1s. Write the next number.") + fr("2, 1, 0, {B}"), "−1",
       "Count back in 1s: 2, 1, 0, ___", "Negative numbers", "last week"),
<<<<<<< ours
    calc("6/10 + 25/100 =", "85/100", "Add fractions", "last month"),
||||||| base
    calc("0.6 + 0.25 =", "0.85", "Add decimals", "last month"),
=======
    Wm(wq("Round 4,372 to the nearest hundred.", None, "{B}"), "4,400", "Round 4,372 to the nearest hundred.", "Rounding", "last month"),
>>>>>>> theirs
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
        dict(prompt="Tiny says: “564 + 478 = 563 + 479.” Circle True or False. Explain.", work=TF + fr("because") + wlines(1),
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
<<<<<<< ours
    strands=["multiplication facts (fluency)", "negative numbers (last week)", "add fractions (last month)", "perimeter (last term)"],
||||||| base
    strands=["multiplication facts (fluency)", "negative numbers (last week)", "add decimals (last month)", "perimeter (last term)"],
=======
    strands=["multiplication facts (fluency)", "negative numbers (last week)", "rounding (last month)", "perimeter (last term)"],
>>>>>>> theirs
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
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line from −5 to 5 for box 2, a number line from 4,300 to 4,400 for box 3 and squared paper for box 4.")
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
          "Read the question aloud.", "Read aloud; no prompting.", "Writing <. Note it.", reveals="Same-start subtraction reasoning.", tools=[CMP(917, 1380)]),
        N("In this problem we compare 2 additions.", "872 is in both, so only the other part decides: 416 > 316, so 872 + 416 is greater.", ["Underline 872.", "Compare 316 and 416."], "Read the question aloud.",
          "Read aloud.", "Adding both. Note it.", reveals="Compares without calculating.", tools=[CMP(316, 416)]),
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


BAR = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}


def _add(same, x, y):
    """compare same + x with same + y."""
    return _S([f"Make 2 cube towers of {same} (or 2 equal paper strips): the part that is the same.", f"Add a strip for {x} to one and a strip for {y} to the other.",
               "Line them up at the start. The longer tower has the greater total."],
              [f"Draw 2 bars to the same scale. Shade {same} in both.", f"Draw {x} and {y} after it. Compare only the unshaded parts."],
              "“The same part does not change the comparison. Look at what changes.”", [BAR("?", [same, x]), BAR("?", [same, y]), CMP(x, y)])


def _sub(start, x, y):
    """compare start − x with start − y."""
    return _S([f"Cut 2 equal paper strips: each is {start}.", f"Fold back {x} on one and {y} on the other.", "Compare the parts that are left."],
              [f"Draw 2 bars of {start}, the same length.", f"Cross out {x} on one and {y} on the other.", "Take away more, less is left."],
              "“The more we take away, the less is left.”", [BAR(start, [x, "?"]), BAR(start, [y, "?"]), CMP(x, y)])


_add_support(L, {
    "prereq": [
        _S(["Build 361 and 261 with base-10 blocks.", "Compare the hundred flats: 3 and 2."], ["Mark 261 and 361 on a number line 200 to 400."], "“3 hundreds is more than 2 hundreds.”",
           [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 361}, NL(200, 400, step=20, marks=[261, 361])]),
        _S(["Build 47 and 74 with tens rods and ones.", "4 rods and 7 rods: 74 is greater."], ["Mark 47 and 74 on a 0 to 100 number line."], "“47 is less than 74, so 47 < 74.”", [CMP(47, 74), NL(0, 100, step=10, marks=[47, 74])]),
        _S(["Build 45 with rods and cubes.", "Add 3 rods.", "Count: 55, 65, 75."], ["Draw a number line. Jump 3 tens from 45."], "“3 tens more: 75.”", [NL(40, 80, step=5, jumps=[[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]])]),
    ],
    "ido": [
        _add(983, 410, 510),
        _S(["Make towers of 47 + 28 and 37 + 28 with cubes in tens: the 28 parts match.", "Then put a 64 strip and a 91 strip end to end, then swap them."],
           ["Draw the 2 pairs of bars. Shade 28 in both.", "Swap the 64 and 91 bars: the same length."], "“Same numbers in a new order: the same total.”",
           [CMP(47, 37), BAR("?", [64, 91]), BAR("?", [91, 64])]),
        _sub(983, 410, 510),
    ],
    "wedo": [
        _sub(651, 286, 283),
        _S(["Write each calculation on a card.", "Under each, write how it is different from 9,825 + 4,126: +0, +200, +100.", "The biggest change is the greatest."],
           ["Draw 3 bars: the same start, then a part of 0, 200 or 100 more."], "“200 more is more than 100 more.”", [CMP(4326, 4126), {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4326}]),
        _S(["Make 2 piles of counters, 6 and 4 (like 564 and 478).", "Move 1 counter from the first pile to the second.", "Count the total: it is the same."],
           ["Draw a bar of 564 + 478. Move a little line 1 to the left: the total bar does not change."], "“1 less here, 1 more there: the total stays the same.”",
           [BAR("?", [564, 478]), BAR("?", [563, 479])]),
        _S(["Write each card's change from 478 + 217: +1, +1, −1, −100.", "Keep the cards with + changes."], ["Draw 478 + 217 as a bar. Draw each other bar under it."],
           "“1 more on either part makes the total greater.”", [BAR("?", [478, 217]), CMP(218, 217)]),
    ],
    "youdo": [
        _add(345, 120, 150),
        _S(["Put a 72 strip and a 19 strip end to end.", "Swap them. Measure: the same."], ["Draw 72 + 19 and 19 + 72 as bars. Same length."], "“The same 2 numbers make the same total.”", [BAR("?", [72, 19]), BAR("?", [19, 72])]),
        _sub(800, 250, 350),
        _add(127, 463, 563),
        _S(["Cut 2 strips: 789 and 889 (one 100 longer).", "Fold back 593 on both.", "The longer strip has more left."], ["Draw 2 bars, one 100 longer. Cross out 593 on both."],
           "“The same taken away from a greater start leaves more.”", [BAR(789, [593, "?"]), BAR(889, [593, "?"]), CMP(789, 889)]),
        _S(["Write each card's change from 5,618 − 3,257.", "Start greater or take away less: more is left.", "Take away more: less is left."],
           ["Draw 5,618 − 3,257 as a bar with a part crossed out. Draw each card under it."], "“Take away less, more is left.”", [BAR(5618, [3257, "?"]), CMP(1257, 3257)]),
        _S(["Build 16,853 and 16,953 with place value counters.", "Only the hundreds change: 1 more hundred.", "Add 1 hundred to 40,524."],
           ["Draw the bar 16,853 + 23,671 = 40,524.", "Make the first part 100 longer. The whole is 100 longer."], "“100 more in a part, 100 more in the total.”",
           [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 40524}, BAR(40624, [16953, 23671])]),
        _sub(2168, 437, 435),
    ],
    "exit": [_sub(4560, 917, 1380), _add(872, 316, 416)],
})
# the sheet packs the full-width compare first: make it check A so the letters run A, B, C on the page
L["prereq"] = [L["prereq"][1], L["prereq"][0], L["prereq"][2]]
L["guide"]["Check"] = L["guide"]["Check"].replace("<li>361 is greater than 261.</li><li>47 &lt; 74.</li>", "<li>47 &lt; 74.</li><li>361 is greater than 261.</li>").replace("<li>361 is greater than 261.</li><li>47 < 74.</li>", "<li>47 < 74.</li><li>361 is greater than 261.</li>")

L["warm4_guides"] = [
    _gd0(intro="We find 7 × 8.", steps=["7 × 4 = 28.", "Double it: 56."], point="8 is double 4, so 7 × 8 is double 7 × 4.", ell="Frame: “7 groups of 8 is ___.”",
         tier2="Multiplication chart: read down the 8 column.", watch="Writing 54. Response: “Double 28.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}],
         support=_S(["Make 7 rows of 8 counters.", "Split into 2 halves of 7 rows of 4: 28 each."], ["Draw a 7 by 8 array split in the middle."], "“28 + 28 = 56.”", [{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    _gd0(intro="We count back through 0.", steps=["Say 2, 1, 0.", "1 less than 0 is −1.", "Write −1."], point="Numbers keep going below 0: 1 less than 0 is negative 1.", ell="Frame: “1 less than 0 is ___.”",
         tier2="Number line −5 to 5.", watch="Writing 1. Response: “Going down past 0.”", tools=[NL(-5, 5, jumps=[[2, 1, "−1"], [1, 0, "−1"], [0, -1, "−1"]])],
         support=_S(["Make a floor number line −5 to 5.", "Step back from 2: 1, 0, −1."], ["Draw −5 to 5. Draw the jumps back."], "“After 0 going down comes −1.”", [NL(-5, 5, jumps=[[2, 1, "−1"], [1, 0, "−1"], [0, -1, "−1"]])])),
    _gd0(intro="We round 4,372 to the nearest hundred.", steps=["4,372 is between 4,300 and 4,400.", "Halfway is 4,350.", "4,372 is past halfway: 4,400."], point="We round to the closer hundred: 4,372 is nearer 4,400.",
         ell="Frame: “4,372 is closer to ___.”", tier2="Number line 4,300 to 4,400.", watch="Writing 4,300. Response: “Is 72 past halfway?”",
         tools=[NL(4300, 4400, step=10, labels=[4300, 4350, 4400], marks=[4372])],
         support=_S(["Make a floor line 4,300 to 4,400.", "Stand on 4,372. Walk to the closer end."], ["Draw the line, mark 4,350 and 4,372."], "“Past halfway rounds up.”", [NL(4300, 4400, step=10, labels=[4300, 4350, 4400], marks=[4372])])),
    _gd0(intro="We find the perimeter of an 8 cm by 3 cm rectangle.", steps=["Add all 4 sides.", "8 + 3 + 8 + 3.", "22 cm."], point="Perimeter is the distance all the way around: 2 long sides and 2 short sides.",
         ell="Frame: “The perimeter is ___ cm.”", tier2="Squared paper.", watch="Writing 11 (2 sides) or 24 (area). Response: “Walk all the way around.”", tools=[{"k": "grid", "cols": 8, "rows": 3}],
         support=_S(["Lay straws of 8, 3, 8, 3 cm as a rectangle.", "Add the lengths."], ["Draw it on squared paper. Label all 4 sides."], "“8 + 3 + 8 + 3 = 22.”", [{"k": "grid", "cols": 8, "rows": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
