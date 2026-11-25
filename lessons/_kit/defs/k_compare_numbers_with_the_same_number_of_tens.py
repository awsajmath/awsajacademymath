"""Kindergarten · Compare numbers with the same number of tens (K W35).
Sources: WRM Y1 Summer Block 4 (Place value within 100) Step 6 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Build both numbers in base 10 side by side; check the tens are
the same; then the ones decide: more ones = the greater number. Say the sentence first, then write &lt;, &gt; or =
(the open side faces the greater number). Equal tens and equal ones: equal numbers. Pictures are our own: base 10 in
2 frames, straw bundles of 10 and loose straws. Test formats practised: circle 1 of 3, circle all that apply, True /
False, "6 tens 4 ones" form. K rules: at most 2 frame lines a problem, 4-page sheet. Year build yb68."""
from defs._yb68_k import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, trk,
                          pair, bpair, b10, sign, group, CMP, BU, PV, HS)

WARM4 = [
    Wm(wq("Count the stars.", nc(group("star", 8, s=46, per=4)), "{B}"), "8", "Count the stars.", "Counting", "fluency"),
    Wm(wq("What is 1 more than 46?", trk([45, 46, None], cell=78, h=66, fs=34)), "47", "What is 1 more than 46?", "1 more", "last week"),
    Wm(wq("Count the tens and ones. Circle the number.", b10(34, s=13)) + mc([34, 43, 7]), "a) 34", "Count the tens and ones. Is it 34, 43 or 7?",
       "Place value", "last week"),
    calc("5 + 4 =", "9", "Addition", "last term"),
]

L = dict(
    id="K_Compare_numbers_with_the_same_number_of_tens", warm_h=30, check_h=48,
    tools=["compare", "bundles", "pvchart", "hundred"],
    grade="Kindergarten",
    title="Compare numbers with the same number of tens",
    ican="I can compare 2 numbers with the same tens. I look at the ones.",
    ccss="1.NBT.B.2, 1.NBT.B.3",
    wrm="WRM Year 1 · Summer Block 4 · Step 6",
    prereq=[
        dict(q=wq("Count the tens and ones.", b10(68, s=13)) + fr("{B}"), a="68", slide="Count the tens and ones. What is the number?"),
        dict(q=wq("Circle the greater number.") + choices([3, 6]), a="6", slide="Which is greater, 3 or 6?"),
        dict(q=wq("Write &lt;, &gt; or =.") + sign(2, 7), a="2 &lt; 7", slide="2 ___ 7"),
    ],
    intro=dict(
        vocab=[("greater than", "more: &gt;"), ("less than", "fewer: &lt;"), ("ones", "the single cubes")],
        svg=pair(52, 55, labels=True, mid="&lt;"),
        rule="The tens are the same: 5 tens and 5 tens. So we compare the ones. 2 ones is less than 5 ones, so 52 &lt; 55.",
        stem="The tens are the same. ___ is less than ___.",
    ),
    ido=[
        dict(prompt="Compare. Write the greater number.", svg=pair(52, 55, labels=True), work=fr("{B} is greater than {B}."),
             a="55 is greater than 52.",
             notes="Both have 5 tens. Cover the tens. 55 has 5 ones, 52 has 2 ones. 55 is greater."),
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=bpair(68, 66), work=sign(68, 66), a="68 &gt; 66",
             notes="6 bundles and 6 bundles: same tens. 8 loose straws and 6 loose straws. 68 is greater: 68 &gt; 66."),
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=pair(55, 55), work=sign(55, 55), a="55 = 55",
             notes="Same tens, same ones. They are equal: 55 = 55."),
    ],
    wedo=[
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=pair(43, 47, labels=True), work=sign(43, 47), a="43 &lt; 47"),
        dict(prompt="Write &lt;, &gt; or =.", work=sign(26, 29) + sign(93, 92), a="26 &lt; 29 · 93 &gt; 92"),
        dict(prompt="Tiny says: “The tens are the same. I compare the ones.” Circle True or False.", svg=pair(34, 36, labels=True),
             work=TF, a="True. 34 and 36 both have 3 tens. 4 ones &lt; 6 ones."),
        dict(prompt="Circle the number that is less.", work=mc([74, 79, 77]), a="a) 74"),
    ],
    youdo=[
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=pair(32, 35, labels=True), work=sign(32, 35), a="32 &lt; 35"),
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=bpair(46, 43), work=sign(46, 43), a="46 &gt; 43"),
        dict(stars=1, prompt="Circle the greater number.", svg=pair(27, 24), work=choices([27, 24]), a="27"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=sign(54, 58) + sign(71, 71), a="54 &lt; 58 · 71 = 71"),
        dict(stars=2, wide=True, prompt="Write &lt;, &gt; or =.", work=sign(72, "7 tens 5 ones"), a="72 &lt; 75 (7 tens 5 ones)"),
        dict(stars=2, prompt="Max says: “38 &gt; 39.” Circle True or False.", svg=pair(38, 39, labels=True), work=TF,
             a="False. 8 ones is less than 9 ones, so 38 &lt; 39."),
        dict(stars=3, prompt="Circle all the numbers that make it true.", work=fr("63 &lt; {B}") + choices([65, 61, 68, 62]), a="65 and 68"),
        dict(stars=3, prompt="Write a number between 54 and 58.", work=fr("54 &lt; {B} &lt; 58"), a="55, 56 or 57"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=sign(85, 87) + sign(99, 91), a="85 &lt; 87 · 99 &gt; 91"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=sign(64, "4 ones and 6 tens"), a="64 = 64 (=)"),
    ],
)
L["student_intro"] = "In this lesson we will compare 2 numbers with the same tens. We look at the ones."

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 4 · Step 6 · Compare numbers with the same number of tens"
L["guide_url"] = "https://drive.google.com/file/d/166ntwZbCWe03f1UmhWYgYzoQVDujNNdg/view"
L["guide"] = guide(
    one="When 2 numbers have the same tens, the ones decide: “___ is greater / less than ___ because the ones are ___.”",
    dnm="check the tens FIRST; only when they are the same do we compare the ones. Say the sentence, then write the sign: the open side faces the greater number.",
    model="Base 10 (or straw bundles) side by side in 2 frames, tens lined up so only the ones look different.",
    avoid="Numbers with different tens (next lesson); ordering 3 numbers.",
    strands=["counting (fluency)", "1 more (last week)", "tens and ones (last week)", "addition (last term)"],
    checks=["68 is 6 tens 8 ones.", "6 is greater than 3.", "2 &lt; 7."],
    gate="if children mix up &lt; and &gt; with small numbers, stay with cube towers and straw signs first.",
    vocab=[("greater than", "more: &gt;"), ("less than", "fewer: &lt;"), ("ones", "the single cubes")],
    words=["“How many tens does each number have?”", "“The tens are the same. What do we compare?”",
           "“Which has more ones? How do you know?”", "“Which way does the open side face?”"],
    routine="Build both. Touch the tens: same? Cover them. Compare the ones. Say the sentence. Write the sign. Read it back.",
    route=["Build 52 and 55 side by side.", "Count the tens: 5 and 5, the same.", "Cover the tens; compare the ones: 2 and 5.",
           "Say: “55 is greater than 52.”", "Write 52 &lt; 55 (open side to 55).", "Equal ones too: 55 = 55. Then bare numbers."],
    ido_watch=["<b>Compares the tens digits (5 and 5) and says equal:</b> “The tens are the same. Now look at the ones.”",
               "<b>Mixes up &lt; and &gt;:</b> “The open side faces the greater number.”"],
    talk="Partner A builds 2 numbers with the same tens. Partner B says the sentence and writes the sign. Swap.",
    wedo_watch=["<b>Circles 79 as less:</b> “Same tens. Which has fewer ones?”", "<b>Says False for Tiny:</b> “Touch the tens. Are they the same?”"],
    stuck="Build both numbers with base 10. Put a card over the tens. Compare the ones only.",
    indep="Check every child's first ★ problem within 2 minutes. Base 10 on every table. Read each question aloud.",
    skip="Protect: same tens, compare the ones, write the sign. Leave ★★★ (circle all, between) until the signs are secure.",
    exits=["85 &lt; 87 and 99 &gt; 91.", "64 = 4 ones and 6 tens."],
    show="Show 52 and 55 in base 10. “Same tens? Which is greater? Which sign, and why?” 52 &lt; 55.",
    stems="“The tens are the same, so I compare the ones.” “___ is greater than ___.” “___ is less than ___.”",
    support="Base 10, straw bundles, &lt; &gt; = cards, a hundred square, a cover card.",
)
finish_warm(L, WARM4, "Touch each star; show 46 on a hundred square and step 1 on; build 34 with base 10; use fingers for 5 + 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than and ones.",
                      point="52 and 55 both have 5 tens, so the tens do not help. The ones decide: 5 ones is more than 2 ones, so 55 is greater and 52 &lt; 55.",
                      ell="Point to the tens: “same”. Point to the ones: “2 ones, 5 ones.” Students echo: “52 is less than 55.”",
                      student="“The tens are the same, so I compare the ones.” Choral, partner, alone.",
                      tier2="Build both with base 10. Cover the tens with a card. Count the ones only.",
                      watch="Children who look at the tens and say equal. Response: “Same tens. Now look at the ones.”")

attach(L, {
    "prereq": [
        N("In this problem we count tens and ones.", "6 rods are 6 tens and 8 cubes are 8 ones: 68.", ["Count the rods: 6 tens.", "Count the cubes: 8 ones.", "Write 68."],
          "Frame: “6 tens 8 ones is 68.”", "Build 68 with base 10 and count again.", "Writing 8 tens. Response: “Rods are tens. Cubes are ones.”", tools=[BU(68)]),
        N("In this problem we find the greater number.", "6 is more than 3, so 6 is greater.", ["Count 3 and 6 on fingers.", "Circle 6."],
          "Frame: “6 is greater than 3.”", "Build 3 and 6 with cubes.", "Circling 3. Response: “Which has more?”", tools=[CMP(3, 6)]),
        N("In this problem we write a sign.", "2 is less than 7. The open side faces 7: 2 &lt; 7.", ["Say: “2 is less than 7.”", "Write &lt;."],
          "Frame: “2 is less than 7.”", "Straw sign between 2 and 7 cube towers.", "Writing &gt;. Response: “Open side to the greater number.”", tools=[CMP(2, 7)]),
    ],
    "ido": [
        N("In this problem we find the greater number.", "52 and 55 both have 5 tens. The ones decide: 5 ones is more than 2 ones, so 55 is greater.",
          ["Count the tens: 5 and 5.", "Cover the tens.", "Compare the ones: 2 and 5.", "Write 55, then 52."],
          "Frame: “___ is greater than ___.”", "Build both. Cover the tens with a card.", "Writing 52 first. Response: “Which has more ones?”",
          say="“The tens are the same. What do we compare?”", tools=[BU(55)]),
        N("In this problem we compare straws.", "6 bundles and 6 bundles: same tens. 8 loose straws is more than 6, so 68 &gt; 66.",
          ["Count bundles: 6 and 6.", "Count loose straws: 8 and 6.", "Say it. Write &gt;."], "Frame: “68 is greater than 66.”",
          "Real straw bundles; line up the loose straws.", "Writing &lt;. Response: “Open side to the greater number.”", tools=[CMP(68, 66)]),
        N("In this problem we find equal numbers.", "Same tens and same ones: the numbers are equal, 55 = 55.", ["Tens: 5 and 5.", "Ones: 5 and 5.", "Write =."],
          "Frame: “55 is equal to 55.”", "Build both; match cube to cube.", "Writing &lt; or &gt;. Response: “Is one bigger? Then use =.”", tools=[CMP(55, 55)]),
    ],
    "wedo": [
        N("In this problem we compare 43 and 47.", "Both have 4 tens. 3 ones is less than 7 ones, so 43 &lt; 47.", ["Tens: 4 and 4.", "Ones: 3 and 7.", "Write &lt;."],
          "Frame: “43 is less than 47.”", "Cover the tens with a card.", "Writing &gt;. Response: “Which has more ones? Open side faces it.”", tools=[CMP(43, 47)]),
        N("In this problem we compare without a picture.", "26 and 29: 2 tens each, 6 ones &lt; 9 ones. 93 and 92: 9 tens each, 3 ones &gt; 2 ones.",
          ["Say the tens: same.", "Compare the ones.", "Write the sign."], "Frame: “The tens are the same, so I compare the ones.”",
          "Build 26 and 29 with base 10 first.", "Comparing the tens digit only. Response: “Same tens. Look at the ones.”", tools=[PV(29)]),
        N("In this problem we check Tiny's rule.", "Tiny is right: same tens, so the ones decide. 34 &lt; 36.", ["Touch the tens: 3 and 3.", "Ones: 4 and 6.", "Circle True."],
          "Frame: “Tiny is right because the tens are the same.”", "Point to tens, then ones.", "Circling False. Response: “Are the tens the same?”"),
        N("In this problem we choose the number that is less.", "74, 79, 77 all have 7 tens. 4 ones is the fewest, so 74 is less.",
          ["Tens: all 7.", "Ones: 4, 9, 7.", "Circle 74."], "Frame: “74 is less than 79.”", "Show 3 numbers on a hundred square row.",
          "Circling 79. Response: “Less means fewer ones here.”", tools=[HS(74, 77, 79)]),
    ],
    "youdo": [
        N("In this problem we compare 32 and 35.", "3 tens each. 2 ones &lt; 5 ones, so 32 &lt; 35.", ["Tens: same.", "Ones: 2 and 5.", "Write &lt;."],
          "Frame: “32 is less than 35.”", "Base 10 and a cover card.", "Writing &gt;. Response: “Which has more ones?”",
          tell="“Check the tens. Then look at the ones.”", tools=[CMP(32, 35)]),
        N("In this problem we compare straws.", "4 bundles each. 6 loose straws &gt; 3, so 46 &gt; 43.", ["Count bundles: 4 and 4.", "Count loose: 6 and 3.", "Write &gt;."],
          "Frame: “46 is greater than 43.”", "Real straw bundles.", "Counting every straw. Response: “A bundle is 10. Count bundles first.”",
          tell="“Count the bundles first.”", tools=[BU(46)]),
        N("In this problem we circle the greater number.", "27 and 24: 2 tens each. 7 ones &gt; 4 ones, so 27 is greater.", ["Tens: same.", "Ones: 7 and 4.", "Circle 27."],
          "Frame: “27 is greater than 24.”", "Cover the tens.", "Circling 24. Response: “Greater has more ones here.”",
          tell="“Greater means more.”", tools=[CMP(27, 24)]),
        N("In this problem we write 2 signs.", "54 and 58: same tens, 4 &lt; 8. 71 and 71: same tens, same ones, so =.", ["Tens: same.", "Compare ones.", "Write the sign."],
          "Frame: “___ is less than / equal to ___.”", "Build each pair with base 10.", "Writing &lt; for 71 and 71. Response: “Same tens, same ones: equal.”",
          tell="“Same ones? Write =.”"),
        N("In this problem we compare a number and tens and ones.", "7 tens 5 ones is 75. 72 has 2 ones, 75 has 5 ones, so 72 &lt; 75.",
          ["Write 7 tens 5 ones as 75.", "Ones: 2 and 5.", "Write &lt;."], "Frame: “7 tens 5 ones is 75.”", "Build 7 tens 5 ones with base 10.",
          "Reading “7 tens 5 ones” as 12. Response: “Build it. 7 rods, 5 cubes.”", tell="“Make it a number first.”", tools=[PV(75)]),
        N("In this problem we check Max.", "38 and 39: 3 tens each. 8 ones &lt; 9 ones, so 38 &lt; 39. Max is wrong.", ["Tens: same.", "Ones: 8 and 9.", "Circle False."],
          "Frame: “Max is wrong because 8 ones is less than 9 ones.”", "Build both; count the ones.", "Circling True. Response: “Which has more ones?”",
          tell="“Check which side has more ones.”", tools=[CMP(38, 39)]),
        N("In this problem we circle all that are true.", "63 &lt; ?: 65 and 68 have more ones (and 6 tens). 61 and 62 have fewer.",
          ["Try each number.", "Same tens: more ones than 3?", "Circle 65 and 68."], "Frame: “63 is less than ___.”", "Hundred square row 61 to 70.",
          "Circling only 1. Response: “Check every number. There can be more than 1.”", tell="“Check every number.”", tools=[HS(63)],
          reveals="Compares ones with the tens fixed."),
        N("In this problem we find a number between.", "Between 54 and 58: 5 tens and 5, 6 or 7 ones: 55, 56 or 57.", ["Keep 5 tens.", "Ones more than 4, less than 8.", "Write one."],
          "Frame: “___ is greater than 54 and less than 58.”", "Count on from 54 on a hundred square.", "Writing 58. Response: “Is 58 less than 58?”",
          tell="“There is more than 1 answer.”", tools=[HS(54, 58)], reveals="Reasons about the ones."),
    ],
    "exit": [
        N("In this problem we write 2 signs.", "85 &lt; 87 (5 ones &lt; 7 ones); 99 &gt; 91 (9 ones &gt; 1 one).", ["Tens: same.", "Compare ones."], "Read aloud.",
          "Read aloud; no prompting.", "Signs turned the wrong way. Note it.", reveals="Chooses the sign with same tens."),
        N("In this problem we compare 64 and tens and ones.", "4 ones and 6 tens is 64. Same tens, same ones, so =.", ["Write 4 ones and 6 tens as 64.", "Write =."],
          "Read aloud.", "Read aloud.", "Writing &gt; (4 &lt; 6 read in order). Note it.", reveals="Reads tens and ones in any order."),
    ],
})
