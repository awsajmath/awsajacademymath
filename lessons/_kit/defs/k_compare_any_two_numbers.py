"""Kindergarten · Compare any two numbers (K W35, priority lesson).
Sources: WRM Y1 Summer Block 4 (Place value within 100) Step 7 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Compare the TENS first: more tens = the greater number, and
then the ones do not matter (19 &lt; 41 even though 9 &gt; 1). Only when the tens are the same do the ones decide.
Say the sentence first, then write &lt;, &gt; or = (the open side faces the greater number). Base 10 in 2 frames,
then straw bundles, then bare numbers and digit cards. Pictures are our own. Test formats practised: circle 1 of 3,
circle all that apply, True / False, "9 tens" form (CCSS 1.NBT.B.3). K rules: at most 2 frame lines a problem,
4-page sheet. Year build yb68."""
from defs._yb68_k import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, trk, cards,
                          pair, bpair, b10, sign, group, CMP, BU, PV, HS)
from defs._yb18 import wshapes

NL = lambda a, b: {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [a, b]}

WARM4 = [
    Wm(wq("Count the apples.", nc(group("apple", 7, s=50, per=4)), "{B}"), "7", "Count the apples.", "Counting", "fluency"),
    Wm(wq("What is 1 less than 60?", trk([None, 60, 61], cell=78, h=66, fs=34)), "59", "What is 1 less than 60?", "1 less", "last week"),
    Wm(wq("Circle the triangle.", wshapes("square", "circle", "tri")), "the triangle (on the right)", "Circle the triangle.", "Shape", "last term"),
    calc("4 + 3 =", "7", "Addition", "last month"),
]

L = dict(
    id="K_Compare_any_two_numbers", warm_h=30, check_h=48,
    tools=["compare", "bundles", "pvchart", "numberline", "hundred"],
    grade="Kindergarten",
    title="Compare any two numbers",
    ican="I can compare 2 numbers. I look at the tens first.",
    ccss="1.NBT.B.3",
    wrm="WRM Year 1 · Summer Block 4 · Step 7",
    prereq=[
        dict(q=wq("Circle the greater number.") + choices([34, 36]), a="36", slide="Which is greater, 34 or 36?"),
        dict(q=wq("Count the tens. Write the number.", b10(50, s=13)) + fr("{B}"), a="50", slide="5 tens. What is the number?"),
        dict(q=wq("Write &lt;, &gt; or =.") + sign(8, 3), a="8 > 3", slide="8 ___ 3"),
    ],
    intro=dict(
        vocab=[("greater than", "more: &gt;"), ("less than", "fewer: &lt;"), ("tens", "the rods of 10")],
        svg=pair(23, 51, labels=True, mid="&lt;"),
        rule="Compare the tens first. 2 tens is less than 5 tens, so 23 &lt; 51. If the tens are the same, look at the ones.",
        stem="I compare the tens first. ___ is less than ___.",
    ),
    ido=[
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=pair(40, 70, labels=True), work=sign(40, 70), a="40 < 70",
             notes="4 tens and 7 tens. 7 tens is more, so 70 is greater. Say: “40 is less than 70.” Write &lt;."),
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=bpair(55, 44), work=sign(55, 44), a="55 > 44",
             notes="Tens first: 5 bundles and 4 bundles. 5 tens is more, so 55 &gt; 44. We do not need the ones."),
        dict(prompt="Write &lt;, &gt; or =.", work=sign(79, 80) + sign(100, 93), a="79 < 80 · 100 > 93",
             notes="79 has 7 tens, 80 has 8 tens: 79 &lt; 80, even with 9 ones. 100 is 10 tens, 93 is 9 tens: 100 &gt; 93."),
    ],
    wedo=[
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=pair(19, 41, labels=True), work=sign(19, 41), a="19 < 41"),
        dict(prompt="Write &lt;, &gt; or =.", work=sign(75, 86) + sign(75, 68), a="75 < 86 · 75 > 68"),
        dict(prompt="Tamim says: “19 &gt; 41 because 9 &gt; 1.” Circle True or False.", work=TF,
             a="False. Compare the tens first: 1 ten < 4 tens, so 19 < 41."),
        dict(prompt="Which is true? Circle it.", work=mc(["51 &lt; 24", "51 &gt; 24", "51 = 24"]), a="b) 51 > 24"),
    ],
    youdo=[
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=pair(30, 60, labels=True), work=sign(30, 60), a="30 < 60"),
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=bpair(37, 52), work=sign(37, 52), a="37 < 52"),
        dict(stars=1, prompt="Circle the greater number.", svg=pair(26, 62), work=choices([26, 62]), a="62"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=sign(48, 84) + sign(90, 89), a="48 < 84 · 90 > 89"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=sign(100, 99) + sign(43, 34), a="100 > 99 · 43 > 34"),
        dict(stars=2, prompt="Circle all the numbers greater than 45.", work=choices([54, 39, 47, 40]), a="54 and 47"),
        dict(stars=3, prompt="Use the cards 2 and 6. Make a number greater than 50.", svg=nc(cards(["2", "6"])), work=fr("{B}"), a="62"),
        dict(stars=3, prompt="Write a number. It is greater than 48. It is less than 61.", work=fr("48 &lt; {B} &lt; 61"),
             a="Any number from 49 to 60"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=sign("9 tens", "2 tens") + sign(70, 80), a="9 tens > 2 tens · 70 < 80"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=sign(61, 59), a="61 > 59"),
    ],
)
L["student_intro"] = "In this lesson we will compare any 2 numbers. We look at the tens first."

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 4 · Step 7 · Compare any two numbers"
L["guide_url"] = "https://drive.google.com/file/d/1Mus7jW06qKgE46Z5KjEu-gh2eg0FpH5s/view"
L["guide"] = guide(
    one="To compare any 2 numbers we compare the tens first; only if the tens are the same do we compare the ones: “I compare the tens first. ___ is greater / less than ___.”",
    dnm="tens FIRST. 19 &lt; 41 even though 9 ones is more than 1 one, because 1 ten is less than 4 tens. Say the sentence before writing the sign.",
    model="Base 10 in 2 frames (tens rods, ones cubes), then straw bundles, then bare numbers; read the tens of each number aloud.",
    avoid="Comparing the ones first; comparing 3 or more numbers; adding or subtracting.",
    strands=["counting (fluency)", "1 less (last week)", "shape (last term)", "addition (last month)"],
    checks=["36 is greater than 34.", "5 tens is 50.", "8 &gt; 3."],
    gate="if “compare the tens” is not secure, build 2 tens-only numbers (30 and 50) and ask “Which has more tens?” first.",
    vocab=[("greater than", "more: &gt;"), ("less than", "fewer: &lt;"), ("tens", "the rods of 10")],
    words=["“When we compare numbers, we compare the tens first.”", "“Which number has more tens?”",
           "“The tens are the same. Now look at the ones.”", "“Which way does the open side face?”"],
    routine="Build both. Compare the tens. More tens? That number is greater, stop. Same tens? Compare the ones. Say the sentence. Write the sign.",
    route=["Tens only: 40 and 70. More tens = greater.", "Bundles: 55 and 44. Tens first, the ones do not matter.",
           "Traps: 79 and 80, 100 and 93: say the tens aloud.", "Same tens: then the ones (75 and 68 vs 75 and 76).",
           "Bare numbers with the sign.", "Only then: digit cards and “between”."],
    ido_watch=["<b>Says 79 &gt; 80 because 9 &gt; 0:</b> “Compare the tens first. 7 tens or 8 tens?”",
               "<b>Mixes up &lt; and &gt;:</b> “The open side faces the greater number.”"],
    talk="Partner A builds a number. Partner B builds a number. Together: “I compare the tens first. ___ is greater than ___.” Write the sign.",
    wedo_watch=["<b>Agrees with Tamim:</b> “1 ten or 4 tens: which is more?”", "<b>Writes 75 &lt; 68:</b> “7 tens and 6 tens. Which is more?”"],
    stuck="Build both numbers with base 10. Line up the rods. Count the rods of each number first.",
    indep="Check every child's first ★ problem within 2 minutes. Base 10 on every table. Read each question aloud.",
    skip="Protect: tens first, then the sign. Leave the digit cards and “between” (★★★) until comparing 2 given numbers is secure.",
    exits=["9 tens &gt; 2 tens and 70 &lt; 80.", "61 &gt; 59."],
    show="Show 79 ◯ 80 and 100 ◯ 93. “Which sign? Compare the tens first. How do you know?”",
    stems="“I compare the tens first.” “___ is greater than ___.” “___ is less than ___.” “The tens are the same, so I look at the ones.”",
    support="Base 10, straw bundles, a Tens | Ones mat, &lt; &gt; = cards, a 0 to 100 number line.",
)
finish_warm(L, WARM4, "Touch each apple; step back 1 on a hundred square; trace the triangle; 4 + 3 with 4 cubes and 3 cubes.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than and tens.",
                      point="23 has 2 tens and 51 has 5 tens. 5 tens is more, so 51 is greater, whatever the ones are. A ten is worth more than any ones, so the tens decide first.",
                      ell="Point to the rods: “2 tens, 5 tens.” Students echo: “23 is less than 51.”",
                      student="“I compare the tens first. 23 is less than 51.” Choral, partner, alone.",
                      tier2="Build both with base 10. Count the rods only. Forced choice: “More tens: this or this?”",
                      watch="Children who compare the ones first. Response: “Tens first. Which has more rods?”")

attach(L, {
    "prereq": [
        N("In this problem we compare same tens.", "34 and 36 have 3 tens each. 6 ones is more, so 36 is greater.", ["Tens: same.", "Ones: 4 and 6.", "Circle 36."],
          "Frame: “36 is greater than 34.”", "Build both with base 10.", "Circling 34. Response: “Which has more ones?”", tools=[CMP(34, 36)]),
        N("In this problem we count tens.", "5 rods of 10: 10, 20, 30, 40, 50.", ["Count in 10s.", "Write 50."], "Frame: “5 tens is 50.”",
          "Touch each rod and count in 10s.", "Writing 5. Response: “Each rod is 10. Count in 10s.”", tools=[BU(50)]),
        N("In this problem we write a sign.", "8 is more than 3. The open side faces 8: 8 &gt; 3.", ["Say: “8 is greater than 3.”", "Write &gt;."],
          "Frame: “8 is greater than 3.”", "Straw sign between 2 cube towers.", "Writing &lt;. Response: “Open side to the greater number.”", tools=[CMP(8, 3)]),
    ],
    "ido": [
        N("In this problem we compare tens.", "4 tens and 7 tens: 7 tens is more, so 70 is greater. 40 &lt; 70.", ["Count the rods: 4 and 7.", "Say the sentence.", "Write &lt;."],
          "Frame: “40 is less than 70.”", "Count the rods in 10s.", "Writing &gt; (looks at the first number). Response: “Which has more tens?”",
          say="“When we compare numbers, we compare the tens first.”", tools=[CMP(40, 70), NL(40, 70)]),
        N("In this problem we compare bundles.", "5 bundles and 4 bundles. 5 tens is more, so 55 &gt; 44. The loose straws do not change that.",
          ["Count bundles: 5 and 4.", "More tens: 55.", "Write &gt;."], "Frame: “55 is greater than 44.”", "Real straw bundles; count bundles only.",
          "Counting every straw one by one. Response: “Count the bundles first.”", tools=[BU(55), CMP(55, 44)]),
        N("In this problem we watch out for traps.", "79 has 7 tens, 80 has 8 tens, so 79 &lt; 80. 100 is 10 tens, 93 is 9 tens, so 100 &gt; 93.",
          ["Say the tens of each number.", "More tens is greater.", "Write the signs."], "Frame: “79 has 7 tens. 80 has 8 tens.”",
          "Find both on a number line to 100.", "Saying 79 &gt; 80 because 9 &gt; 0. Response: “Tens first: 7 or 8?”", tools=[NL(79, 80)]),
    ],
    "wedo": [
        N("In this problem we compare 19 and 41.", "1 ten and 4 tens: 4 tens is more, so 19 &lt; 41. The 9 ones do not make 19 greater.",
          ["Count rods: 1 and 4.", "Say the sentence.", "Write &lt;."], "Frame: “19 is less than 41.”", "Build both; line up the rods.",
          "Writing &gt; because 9 &gt; 1. Response: “Compare the tens first.”", tools=[CMP(19, 41)]),
        N("In this problem we compare without a picture.", "75 and 86: 7 tens &lt; 8 tens. 75 and 68: 7 tens &gt; 6 tens.", ["Say the tens.", "More tens is greater.", "Write the sign."],
          "Frame: “I compare the tens first.”", "Build with base 10 or use a hundred square.", "Writing 75 &lt; 68 (8 &gt; 5). Response: “Tens first.”", tools=[HS(68, 75, 86)]),
        N("In this problem we check Tamim.", "Tamim compared the ones. Compare the tens first: 1 ten &lt; 4 tens, so 19 &lt; 41. False.",
          ["Read Tamim's words.", "Compare the tens.", "Circle False."], "Frame: “Tamim is wrong. We compare the tens first.”", "Build 19 and 41 with base 10.",
          "Circling True. Response: “What did Tamim compare first?”", tools=[CMP(19, 41)]),
        N("In this problem we choose the true sentence.", "51 has 5 tens, 24 has 2 tens, so 51 is greater: 51 &gt; 24.", ["Compare the tens.", "Read each card.", "Circle b)."],
          "Frame: “51 is greater than 24.”", "Read each card aloud as a sentence.", "Circling a). Response: “Read it: is 51 less than 24?”"),
    ],
    "youdo": [
        N("In this problem we compare tens.", "3 tens and 6 tens: 30 &lt; 60.", ["Count the rods.", "Write &lt;."], "Frame: “30 is less than 60.”",
          "Count the rods in 10s.", "Writing &gt;. Response: “Which has more tens?”", tell="“Count the tens first.”", tools=[CMP(30, 60)]),
        N("In this problem we compare bundles.", "3 bundles and 5 bundles: 37 &lt; 52, even with 7 loose straws.", ["Count bundles: 3 and 5.", "Write &lt;."],
          "Frame: “37 is less than 52.”", "Real straw bundles.", "Writing &gt; because 7 &gt; 2. Response: “Bundles first.”",
          tell="“Bundles are tens. Count them first.”", tools=[BU(37), CMP(37, 52)]),
        N("In this problem we circle the greater number.", "26 has 2 tens, 62 has 6 tens: 62 is greater. Same digits, different values.",
          ["Count rods: 2 and 6.", "Circle 62."], "Frame: “62 is greater than 26.”", "Build both.", "Circling 26. Response: “Which has more tens?”",
          tell="“Look at the tens.”", tools=[CMP(26, 62)]),
        N("In this problem we write 2 signs.", "48 and 84: 4 tens &lt; 8 tens. 90 and 89: 9 tens &gt; 8 tens.", ["Say the tens.", "Write each sign."],
          "Frame: “I compare the tens first.”", "Base 10 or a hundred square.", "Writing 90 &lt; 89 (0 &lt; 9). Response: “Tens first: 9 or 8?”",
          tell="“Do not look at the ones first.”", tools=[HS(48, 84, 89, 90)]),
        N("In this problem we write 2 signs.", "100 is 10 tens, 99 is 9 tens: 100 &gt; 99. 43 and 34: 4 tens &gt; 3 tens.", ["Say the tens.", "Write each sign."],
          "Frame: “100 is greater than 99.”", "Find both on a number line to 100.", "Writing 100 &lt; 99. Response: “Count back from 100: 99 comes first.”",
          tell="“Say the tens out loud.”", tools=[NL(99, 100)]),
        N("In this problem we circle all that are greater.", "45 has 4 tens. 54 has 5 tens: greater. 47 has 4 tens and 7 ones: greater. 39 and 40 are less.",
          ["Tens of each number.", "Same tens? Check the ones.", "Circle 54 and 47."], "Frame: “___ is greater than 45.”", "Hundred square: shade 45.",
          "Circling only 54. Response: “Check every number. 47 has the same tens.”", tell="“Check every number.”", tools=[HS(45)]),
        N("In this problem we make a number.", "With 2 and 6 we can make 26 or 62. 62 has 6 tens, so 62 &gt; 50.", ["Make 26 and 62.", "Which has more than 5 tens?", "Write 62."],
          "Frame: “62 is greater than 50.”", "Real digit cards to swap.", "Writing 26. Response: “26 has 2 tens. Is that more than 5 tens?”",
          tell="“The first card is the tens.”", reveals="Uses place value to make a greater number."),
        N("In this problem we find a number between.", "Greater than 48 and less than 61: 49 up to 60.", ["Find 48 and 61 on a hundred square.", "Pick a number between.", "Write it."],
          "Frame: “___ is greater than 48 and less than 61.”", "Hundred square: shade 48 and 61.", "Writing 61. Response: “Is 61 less than 61?”",
          tell="“There is more than 1 answer.”", tools=[HS(48, 61)], reveals="Compares with 2 numbers."),
    ],
    "exit": [
        N("In this problem we write 2 signs.", "9 tens &gt; 2 tens; 70 &lt; 80.", ["Compare the tens.", "Write each sign."], "Read aloud.",
          "Read aloud; no prompting.", "Signs turned the wrong way. Note it.", reveals="Compares by tens."),
        N("In this problem we compare 61 and 59.", "6 tens &gt; 5 tens, so 61 &gt; 59, even with 9 ones.", ["Compare the tens.", "Write &gt;."], "Read aloud.",
          "Read aloud.", "Writing &lt; (9 &gt; 1). Note it.", reveals="Leads with the tens."),
    ],
})

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd


def _cmp(a, b, sign_, tens=True):
    """Support for comparing a and b with base 10 (tens first)."""
    g, l = (a, b) if a > b else (b, a)
    return dict(concrete=[f"Build {a} and {b} with base 10: rods are tens, cubes are ones.", "Line up the rods side by side.",
                          f"More rods: {g} is greater." if g // 10 != l // 10 else f"Same rods. More cubes: {g} is greater."],
                visual=[f"Draw {a} and {b} as sticks (tens) and dots (ones).", "Count the sticks first.", f"Write {a} {sign_} {b}."],
                say=f"“A ten is worth more than any ones. {g} has more tens, so {g} is greater.”" if g // 10 != l // 10
                    else f"“The tens are the same, so the ones decide. {g} is greater.”",
                tools=[CMP(a, b), BU(a), BU(b)])


_SUP = {
    "prereq": [_cmp(34, 36, "&lt;"),
               dict(concrete=["Give 5 rods of 10.", "Touch each rod and count in 10s: 10, 20, 30, 40, 50."], visual=["Draw 5 sticks.", "Write 10, 20, 30, 40, 50 under them."],
                    say="“Each rod is 10. 5 tens is 50.”", tools=[BU(50), {"k": "hundred", "multiples": 10, "shade": [50]}]),
               dict(concrete=["Build a tower of 8 cubes and a tower of 3.", "Put a straw sign between them, open side to the taller tower."],
                    visual=["Draw 8 dots and 3 dots in two rows.", "Match them 1 to 1: 8 has dots left over.", "Write 8 &gt; 3."],
                    say="“8 is greater than 3. The open side faces 8.”", tools=[CMP(8, 3), {"k": "counters", "n": 8}])],
    "ido": [_cmp(40, 70, "&lt;"), _cmp(55, 44, "&gt;"),
            dict(concrete=["Build 79: 7 rods and 9 cubes. Build 80: 8 rods.", "Line up the rods: 80 has 1 more rod.", "Do the same for 100 (10 rods) and 93 (9 rods, 3 cubes)."],
                 visual=["Draw a number line 70 to 100.", "Mark 79 and 80: 80 is further on.", "Mark 93 and 100: 100 is further on."],
                 say="“7 tens or 8 tens? 8 tens is more, so 80 is greater. 10 tens is more than 9 tens.”", tools=[CMP(79, 80), CMP(100, 93), BU(79)])],
    "wedo": [_cmp(19, 41, "&lt;"),
             dict(concrete=["Build 75 and 86: 7 rods and 8 rods. 86 is greater.", "Build 75 and 68: 7 rods and 6 rods. 75 is greater."],
                  visual=["Shade 68, 75 and 86 on a hundred square.", "A lower row has more tens: it is greater."],
                  say="“Tens first. 7 tens is less than 8 tens. 7 tens is more than 6 tens.”", tools=[CMP(75, 86), CMP(75, 68), HS(68, 75, 86)]),
             _cmp(19, 41, "&lt;"), _cmp(51, 24, "&gt;")],
    "youdo": [_cmp(30, 60, "&lt;"), _cmp(37, 52, "&lt;"), _cmp(26, 62, "&lt;"),
              dict(concrete=["Build 48 and 84: 4 rods and 8 rods. 84 is greater.", "Build 90 and 89: 9 rods and 8 rods. 90 is greater."],
                   visual=["Shade 48, 84, 89 and 90 on a hundred square.", "Find the row (the tens) first."],
                   say="“Do not look at the ones first. 9 tens is more than 8 tens, so 90 &gt; 89.”", tools=[CMP(48, 84), CMP(90, 89), HS(48, 84, 89, 90)]),
              dict(concrete=["Build 100: 10 rods. Build 99: 9 rods and 9 cubes.", "Add 1 cube to 99: it makes 100.", "Build 43 and 34: 4 rods and 3 rods."],
                   visual=["Draw a number line 95 to 100. Mark 99 and 100.", "Draw 43 and 34 as sticks and dots."],
                   say="“100 is 1 more than 99. 4 tens is more than 3 tens, so 43 &gt; 34.”", tools=[CMP(100, 99), CMP(43, 34), NL(99, 100)]),
              dict(concrete=["Build 45 with base 10.", "Build each number: 54, 39, 47, 40.", "Put the ones greater than 45 in a hoop: 54 and 47."],
                   visual=["Shade 45 on a hundred square.", "Every number after 45 is greater: ring 47 and 54."],
                   say="“Same tens as 45? Look at the ones. 47 has 7 ones, more than 5.”", tools=[HS(45, 47, 54), CMP(47, 45)]),
              dict(concrete=["Give digit cards 2 and 6.", "Make 26, then swap to make 62.", "Build both with base 10: 62 has 6 rods."],
                   visual=["Write 26 and 62.", "Draw the tens as sticks: 2 sticks and 6 sticks.", "6 tens is more than 5 tens."],
                   say="“The first card is the tens. 6 tens is more than 5 tens, so 62 &gt; 50.”", tools=[{"k": "numcards", "from": 2, "to": 6}, CMP(62, 50), PV(62)]),
              dict(concrete=["Shade 48 and 61 on a hundred square.", "Put a counter on any number between them.", "Read it: for example 55."],
                   visual=["Draw a number line 45 to 65. Mark 48 and 61.", "Pick a number in the gap."],
                   say="“Greater than 48 and less than 61: 49, 50 ... up to 60.”", tools=[HS(48, 61), {"k": "numberline", "from": 45, "to": 65, "marks": [48, 61]}])],
    "exit": [dict(concrete=["Show 9 rods and 2 rods. 9 tens is more.", "Show 7 rods and 8 rods. 8 tens is more."],
                  visual=["Draw 9 sticks and 2 sticks.", "Draw 7 sticks and 8 sticks."],
                  say="“More tens is greater. 9 tens &gt; 2 tens. 70 &lt; 80.”", tools=[CMP(90, 20), CMP(70, 80), BU(70)]),
             _cmp(61, 59, "&gt;")],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count 7 apples.", steps=["Touch each apple once.", "Say the numbers: 1 to 7.", "Write 7."],
        point="The last number we say tells how many: 7.", ell="Frame: “There are 7 apples.”", tier2="Count 7 real objects.",
        watch="Counting an apple twice. Say: “Touch each one once.”", tools=[{"k": "objects", "kind": "apple", "n": 7}],
        support=dict(concrete=["Put 7 cubes in a line.", "Move each cube as you count it.", "Say the last number: 7."],
                     visual=["Cross each apple as you count.", "Write 7."], say="“The last number tells how many.”",
                     tools=[{"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find 1 less than 60.", steps=["Find 60 on the track.", "Step 1 to the left.", "Write 59."],
        point="1 less is the number just before: 59, 60.", ell="Frame: “1 less than 60 is 59.”", tier2="Count back on a hundred square: 60, 59.",
        watch="Writing 61 or 50. Say: “1 less: one step back.”", tools=[{"k": "numbertrack", "from": 57, "to": 62, "marker": 60}],
        support=dict(concrete=["Build 60: 6 rods.", "Take 1 away: swap a rod for 10 cubes and take 1 cube.", "Count: 5 rods and 9 cubes is 59."],
                     visual=["Draw a track 57 to 62. Ring 60.", "Jump 1 left: 59."], say="“1 less than 60 is 59. It comes just before 60.”",
                     tools=[{"k": "hundred", "shade": [59, 60]}, BU(60)])),
    _gd(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Trace a real triangle block.", watch="Circling the square. Say: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=dict(concrete=["Give a square, circle and triangle block.", "Trace each side with a finger and count.", "3 sides: the triangle."],
                     visual=["Put a dot on each side.", "The shape with 3 dots is the triangle."], say="“A triangle has 3 sides.”",
                     tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we add 4 and 3.", steps=["Show 4 fingers.", "Count on 3 more: 5, 6, 7.", "Write 7."],
        point="4 and 3 make 7: we put the parts together.", ell="Frame: “4 and 3 make 7.”", tier2="Use 4 red and 3 yellow counters.",
        watch="Writing 43 or 1. Say: “Plus means put together.”", tools=[{"k": "tenframe", "count": 7}],
        support=dict(concrete=["Put 4 red counters on a ten frame.", "Add 3 yellow counters.", "Count all: 7."],
                     visual=["Draw a part-whole: parts 4 and 3.", "Draw 4 dots and 3 dots. Count all: 7."], say="“4 and 3 more make 7.”",
                     tools=[{"k": "partwhole", "whole": 7, "parts": [4, 3]}, {"k": "fingers", "n": 7}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Comparing 2-digit numbers is Grade 1 (1.NBT.B.3); Kindergarten compares numbers to 10 (K.CC.C.7)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "apple", "n": 7}, {"k": "countmat", "n": 7, "kind": "apple", "layout": "scatter"}, {"k": "tenframe", "count": 7}],
        [{"k": "numbertrack", "from": 56, "to": 63, "hide": [59], "marker": 60}, {"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 0}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 7}],
    ],
    "prereq": [
        [{"k": "compare", "a": 34, "b": 36}, {"k": "base10", "a": 34, "b": 36, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "step": 10, "marks": [34, 36]}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 50, "frames": 5}],
        [{"k": "compare", "a": 8, "b": 3}, {"k": "matchline", "a": 8, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [8, 3]}],
    ],
    "ido": [
        [{"k": "compare", "a": 40, "b": 70}, {"k": "base10", "a": 40, "b": 70, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [40, 70]}],
        [{"k": "compare", "a": 55, "b": 44}, {"k": "base10", "a": 55, "b": 44, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [55, 44]}],
        [{"k": "compare", "a": 79, "b": 93}, {"k": "base10", "a": 79, "b": 93, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [79, 93]}],
    ],
    "wedo": [
        [{"k": "compare", "a": 19, "b": 41}, {"k": "base10", "a": 19, "b": 41, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [19, 41]}],
        [{"k": "compare", "a": 75, "b": 68}, {"k": "base10", "a": 75, "b": 68, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [75, 68]}],
        [{"k": "compare", "a": 19, "b": 41}, {"k": "base10", "a": 19, "b": 41, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [19, 41]}],
        [{"k": "compare", "a": 51, "b": 24}, {"k": "base10", "a": 51, "b": 24, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [51, 24]}],
    ],
    "youdo": [
        [{"k": "compare", "a": 30, "b": 60}, {"k": "base10", "a": 30, "b": 60, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [30, 60]}],
        [{"k": "compare", "a": 37, "b": 52}, {"k": "base10", "a": 37, "b": 52, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [37, 52]}],
        [{"k": "compare", "a": 26, "b": 62}, {"k": "base10", "a": 26, "b": 62, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [26, 62]}],
        [{"k": "compare", "a": 48, "b": 89}, {"k": "base10", "a": 48, "b": 89, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [48, 89]}],
        [{"k": "compare", "a": 100, "b": 99}, {"k": "base10", "a": 100, "b": 99, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [100, 99]}],
        [{"k": "hundred", "shade": [45]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [45]}, {"k": "bundles", "tens": 4, "ones": 5}],
        [{"k": "compare", "a": 62, "b": 50}, {"k": "base10", "a": 62, "b": 50, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [62, 50]}],
        [{"k": "hundred", "shade": [48, 61]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [48, 61]}, {"k": "bundles", "tens": 4, "ones": 8}],
    ],
    "exit": [
        [{"k": "compare", "a": 90, "b": 20}, {"k": "base10", "a": 90, "b": 20, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [90, 20]}],
        [{"k": "compare", "a": 61, "b": 59}, {"k": "base10", "a": 61, "b": 59, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [61, 59]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 7}, {"k": "counters", "n": 7}),
        ({"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "numbertrack", "from": 57, "to": 62, "marker": 60}),
        ({"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 34, "b": 36, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 34, "b": 36}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "compare", "a": 8, "b": 3}),
    ],
    "ido": [
        ({"k": "base10", "a": 40, "b": 70, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 40, "b": 70}),
        ({"k": "base10", "a": 55, "b": 44, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 55, "b": 44}),
        ({"k": "base10", "a": 79, "b": 93, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [79, 93]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 19, "b": 41, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 19, "b": 41}),
        ({"k": "base10", "a": 75, "b": 68, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [68, 75, 86]}),
        ({"k": "base10", "a": 19, "b": 41, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 19, "b": 41}),
        ({"k": "base10", "a": 51, "b": 24, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 51, "b": 24}),
    ],
    "youdo": [
        ({"k": "base10", "a": 30, "b": 60, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 30, "b": 60}),
        ({"k": "base10", "a": 37, "b": 52, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 37, "b": 52}),
        ({"k": "base10", "a": 26, "b": 62, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 26, "b": 62}),
        ({"k": "base10", "a": 48, "b": 89, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [48, 84, 89, 90]}),
        ({"k": "base10", "a": 100, "b": 99, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 100, "b": 99}),
        ({"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [45]}, {"k": "hundred", "shade": [45]}),
        ({"k": "base10", "a": 62, "b": 50, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 62, "b": 50}),
        ({"k": "hundred", "shade": [48, 61]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [48, 61]}),
    ],
    "exit": [
        ({"k": "base10", "a": 90, "b": 20, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 90, "b": 20}),
        ({"k": "base10", "a": 61, "b": 59, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 61, "b": 59}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'objects', 'kind': 'apple', 'n': 7}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[58, 59, 60], answer=59, correct_when='Shows the 59 card: 59', tool={'k': 'numbertrack', 'from': 56, 'to': 63, 'hide': [59], 'marker': 60}),
        dict(mode='point', prompt='Point to the triangle.', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[34, 36], answer=36, correct_when='Points to or taps 36: 36', tool={'k': 'compare', 'a': 34, 'b': 36}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[49, 50, 51], answer=50, correct_when='Shows the 50 card: 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='8 is ___ 3.', correct_when='Says it: 8 > 3 (8 is greater than 3)', tool={'k': 'compare', 'a': 8, 'b': 3}),
    ],
    "ido": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='40 is ___ 70.', correct_when='Says it: 40 < 70 (40 is less than 70)', tool={'k': 'compare', 'a': 40, 'b': 70}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='55 is ___ 44.', correct_when='Says it: 55 > 44 (55 is greater than 44)', tool={'k': 'compare', 'a': 55, 'b': 44}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='It is ___.', correct_when='Says it: 79 93', tool={'k': 'compare', 'a': 79, 'b': 93}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='19 is ___ 41.', correct_when='Says it: 19 < 41 (19 is less than 41)', tool={'k': 'compare', 'a': 19, 'b': 41}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='It is ___.', correct_when='Says it: 75 68', tool={'k': 'compare', 'a': 75, 'b': 68}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tamim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Compare the tens first: 1 ten < 4 tens, so 19 < 41.', tool={'k': 'compare', 'a': 19, 'b': 41}),
        dict(mode='point', prompt='Point to the is that true.', correct_when='Points to b) 51 > 24', tool={'k': 'compare', 'a': 51, 'b': 24}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='30 is ___ 60.', correct_when='Says it: 30 < 60 (30 is less than 60)', tool={'k': 'compare', 'a': 30, 'b': 60}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='37 is ___ 52.', correct_when='Says it: 37 < 52 (37 is less than 52)', tool={'k': 'compare', 'a': 37, 'b': 52}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[61, 62, 63], answer=62, correct_when='Shows the 62 card: 62', tool={'k': 'compare', 'a': 26, 'b': 62}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='It is ___.', correct_when='Says it: 48 89', tool={'k': 'compare', 'a': 48, 'b': 89}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='100 is ___ 99.', correct_when='Says it: 100 > 99 · 43 > 34 (100 is greater than 99)', tool={'k': 'compare', 'a': 100, 'b': 99}),
        dict(mode='tap', card='number', prompt='Point to all the numbers greater than 45.', choices=[54, 39, 47, 40], answers=[54, 47], correct_when='Points to 54 and 47', tool={'k': 'hundred', 'shade': [45]}),
        dict(mode='say', prompt='Use the cards 2 and 6 to make a number greater than 50.', frame='My number is ___.', correct_when='Says or shows 62 with the 6 card first', tool={'k': 'compare', 'a': 62, 'b': 50}),
        dict(mode='say', prompt='Tell me a number greater than 48 and less than 61.', frame='My number is ___.', correct_when='Says any number from 49 to 60', tool={'k': 'hundred', 'shade': [48, 61]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='9 tens is ___ 2 tens.', correct_when='Says it: 9 tens > 2 tens · 70 < 80 (9 tens is greater than 2 tens)', tool={'k': 'compare', 'a': 90, 'b': 20}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='61 is ___ 59.', correct_when='Says it: 61 > 59 (61 is greater than 59)', tool={'k': 'compare', 'a': 61, 'b': 59}),
    ],
})
