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
    calc("10 + 4 =", "14", "Addition", "last month"),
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
        dict(q=wq("Write &lt;, &gt; or =.") + sign(8, 3), a="8 &gt; 3", slide="8 ___ 3"),
    ],
    intro=dict(
        vocab=[("greater than", "more: &gt;"), ("less than", "fewer: &lt;"), ("tens", "the rods of 10")],
        svg=pair(23, 51, labels=True, mid="&lt;"),
        rule="Compare the tens first. 2 tens is less than 5 tens, so 23 &lt; 51. If the tens are the same, look at the ones.",
        stem="I compare the tens first. ___ is less than ___.",
    ),
    ido=[
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=pair(40, 70, labels=True), work=sign(40, 70), a="40 &lt; 70",
             notes="4 tens and 7 tens. 7 tens is more, so 70 is greater. Say: “40 is less than 70.” Write &lt;."),
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=bpair(55, 44), work=sign(55, 44), a="55 &gt; 44",
             notes="Tens first: 5 bundles and 4 bundles. 5 tens is more, so 55 &gt; 44. We do not need the ones."),
        dict(prompt="Write &lt;, &gt; or =.", work=sign(79, 80) + sign(100, 93), a="79 &lt; 80 · 100 &gt; 93",
             notes="79 has 7 tens, 80 has 8 tens: 79 &lt; 80, even with 9 ones. 100 is 10 tens, 93 is 9 tens: 100 &gt; 93."),
    ],
    wedo=[
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=pair(19, 41, labels=True), work=sign(19, 41), a="19 &lt; 41"),
        dict(prompt="Write &lt;, &gt; or =.", work=sign(75, 86) + sign(75, 68), a="75 &lt; 86 · 75 &gt; 68"),
        dict(prompt="Tiny says: “19 &gt; 41 because 9 &gt; 1.” Circle True or False.", work=TF,
             a="False. Compare the tens first: 1 ten &lt; 4 tens, so 19 &lt; 41."),
        dict(prompt="Which is true? Circle it.", work=mc(["51 &lt; 24", "51 &gt; 24", "51 = 24"]), a="b) 51 &gt; 24"),
    ],
    youdo=[
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=pair(30, 60, labels=True), work=sign(30, 60), a="30 &lt; 60"),
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=bpair(37, 52), work=sign(37, 52), a="37 &lt; 52"),
        dict(stars=1, prompt="Circle the greater number.", svg=pair(26, 62), work=choices([26, 62]), a="62"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=sign(48, 84) + sign(90, 89), a="48 &lt; 84 · 90 &gt; 89"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=sign(100, 99) + sign(43, 34), a="100 &gt; 99 · 43 &gt; 34"),
        dict(stars=2, prompt="Circle all the numbers greater than 45.", work=choices([54, 39, 47, 40]), a="54 and 47"),
        dict(stars=3, prompt="Use the cards 2 and 6. Make a number greater than 50.", svg=nc(cards(["2", "6"])), work=fr("{B}"), a="62"),
        dict(stars=3, prompt="Write a number. It is greater than 48. It is less than 61.", work=fr("48 &lt; {B} &lt; 61"),
             a="Any number from 49 to 60"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=sign("9 tens", "2 tens") + sign(70, 80), a="9 tens &gt; 2 tens · 70 &lt; 80"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=sign(61, 59), a="61 &gt; 59"),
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
    wedo_watch=["<b>Agrees with Tiny:</b> “1 ten or 4 tens: which is more?”", "<b>Writes 75 &lt; 68:</b> “7 tens and 6 tens. Which is more?”"],
    stuck="Build both numbers with base 10. Line up the rods. Count the rods of each number first.",
    indep="Check every child's first ★ problem within 2 minutes. Base 10 on every table. Read each question aloud.",
    skip="Protect: tens first, then the sign. Leave the digit cards and “between” (★★★) until comparing 2 given numbers is secure.",
    exits=["9 tens &gt; 2 tens and 70 &lt; 80.", "61 &gt; 59."],
    show="Show 79 ◯ 80 and 100 ◯ 93. “Which sign? Compare the tens first. How do you know?”",
    stems="“I compare the tens first.” “___ is greater than ___.” “___ is less than ___.” “The tens are the same, so I look at the ones.”",
    support="Base 10, straw bundles, a Tens | Ones mat, &lt; &gt; = cards, a 0 to 100 number line.",
)
finish_warm(L, WARM4, "Touch each apple; step back 1 on a hundred square; trace the triangle; 10 + 4 with 1 rod and 4 cubes.")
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
        N("In this problem we check Tiny.", "Tiny compared the ones. Compare the tens first: 1 ten &lt; 4 tens, so 19 &lt; 41. False.",
          ["Read Tiny's words.", "Compare the tens.", "Circle False."], "Frame: “Tiny is wrong. We compare the tens first.”", "Build 19 and 41 with base 10.",
          "Circling True. Response: “What did Tiny compare first?”", tools=[CMP(19, 41)]),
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
