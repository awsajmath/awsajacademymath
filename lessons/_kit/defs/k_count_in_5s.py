"""Kindergarten · Count in 5s.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 3 teaching slides, worksheet, TA pre-teach, true or
false and its Guide D teaching guide (Curriculum Hub). A group of 5 is counted as one “5”: 5, 10, 15, 20 ... Each new
group adds 5 more; numbers we say when counting in 5s end in 5 or 0. Count on and back in 5s on tracks and a hundred
square window. No × symbol and no word "times". Test formats: circle 1 answer (a, b, c), True / False, Yes / No.
Pictures are our own: hands of 5 fingers, ten frames filled in 5s, groups of 5 objects, number tracks, hundred square
windows with the 5s shaded. Year build yb63."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, ringed, rows_of, mc, fin, N, guide,
                        learn_guide, warm_guide, CNT, EQG, wide3)
from defs._k_w09 import tfn, trk, hwin
from defs._yb57 import ring_rows
from defs._yb63 import hands

TRK = lambda vals: trk(vals, cell=70, h=62, fs=30)
HS = lambda a, b: {"k": "hundred", "window": [a, b], "multiples": 5}
FING = lambda n: {"k": "fingers", "n": n}
NL5 = lambda a, b: {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[x, x + 5, "+5"] for x in range(a, b, 5)]}
STEM = "There are ___ groups of 5. There are ___ altogether."
GRP = lambda: fr("{B} altogether")

W4, WARM = w4([
    dict(q=f'Count in 2s.{vis(TRK([2, 4, 6, None]))}', a="8", slide="Count in 2s: 2, 4, 6, ___", strand="Count in 2s", when="last week"),
    wshape("triangle", ("circle", "tri", "square"), "the triangle (in the middle)"),
    wcmp("greater", [17, 13], 17),
    wtrack("Count in 10s.", [10, 20, 30, None], 40, strand="Count in 10s", when="fluency"),
])

L = dict(
    id="K_Count_in_5s", warm_h=30, check_h=48,
    tools=["fingers", "hundred", "tenframe", "numberline"],
    grade="Kindergarten",
    title="Count in 5s",
    ican="I can count in 5s.",
    ccss="2.NBT.A.2",
    wrm="WRM Year 1 · Summer Block 1 · Step 3",
    student_intro="In this lesson we will count in 5s: 5, 10, 15, 20.",
    warm4=W4, warm=WARM, warm_domains=["Count in 2s", "Shape", "Compare", "Count in 10s"],
    prereq=[
        dict(q=f'Count the fingers.{vis(hands(1, s=0.9))}{big("{B}")}', a="5", slide="How many fingers on 1 hand?"),
        dict(q=f'Count in 10s.{vis(TRK([10, 20, None]))}', a="30", slide="Count in 10s: 10, 20, ___"),
        dict(q=f'Count the dots.{vis(tfn(10, cell=40))}{big("{B}")}', a="10", slide="Count the dots in the ten frame."),
    ],
    intro=dict(
        vocab=[("count in 5s", "say 5, 10, 15, 20: one 5 at a time"), ("groups of 5", "sets with 5 in each"),
               ("altogether", "all of them, the whole amount")],
        svg=hands(4, s=0.8, nums=["5", "10", "15", "20"], fs=30),
        rule="Do not count 1 by 1. Count each group of 5: 5, 10, 15, 20.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="Count the fingers in 5s.", svg=hands(3, s=0.85, nums=["5", None, None], fs=32), a="10, 15",
             notes="1 hand is 5. 2 hands: 10. 3 hands: 15. Point to each hand as you say the number."),
    ],
    wedo=[
        dict(prompt="Count the counters in 5s.", svg=tfn(15, cell=44, per=2), work=GRP(), a="15",
             notes="Each row of a ten frame is 5. Count the rows: 5, 10, 15."),
        dict(prompt="Write the missing numbers.", svg=TRK([5, 10, None, 20, None]), a="15, 25",
             notes="Count in 5s along the track: 5, 10, 15, 20, 25."),
        dict(prompt="Count back in 5s.", svg=TRK([30, 25, None, 15, None]), a="20, 10",
             notes="Counting back, each number is 5 less: 30, 25, 20, 15, 10."),
        dict(prompt="Tiny counts in 5s: 5, 10, 15, 21. Circle True or False: Tiny is right.", work=TF,
             a="False. After 15 comes 20. 5s end in 5 or 0.", notes="Show the hundred square with the 5s shaded. 21 is not shaded."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the fingers in 5s.", svg=hands(4, s=0.75, nums=["5", None, None, None], fs=30), a="10, 15, 20"),
        dict(stars=1, prompt="Write the missing numbers.", svg=TRK([5, 10, 15, None, None]), a="20, 25"),
        dict(stars=1, prompt="Count the apples in 5s.", svg=ring_rows([5, 5, 5], "apple", s=56, vgap=16), work=GRP(), a="15"),
        dict(stars=2, prompt="Count the counters in 5s.", svg=tfn(25, cell=34, per=3), work=GRP(), a="25"),
        dict(stars=2, prompt="Count back in 5s.", svg=TRK([50, 45, None, None, 30]), a="40, 35"),
        dict(stars=2, prompt="Which number do we say when we count in 5s? Circle 1 answer.", work=mc(["23", "30", "34"]), a="b) 30"),
        dict(stars=3, prompt="Color the 5s.", svg=hwin(1, rows=3, cols=10, cell=46, fs=22), a="5, 10, 15, 20, 25, 30"),
        dict(stars=3, prompt="5 hands. How many fingers? Count in 5s.", svg=hands(5, s=0.6), work=GRP(), a="25"),
    ],
    exit=[
        dict(wide=True, prompt="Write the missing numbers.", svg=TRK([5, 10, None, 20, None]), a="15, 25"),
        dict(wide=True, prompt="Count the stars in 5s.", svg=ring_rows([5, 5, 5, 5], "star", s=54, vgap=16), work=GRP(), a="20"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 3 · Count in 5s"
L["guide_url"] = "https://drive.google.com/file/d/1J1aHu6R09CA6bCIHTYCTdiQmK-4YAI0B/view"
L["guide"] = guide(
    one="A group of 5 is counted as one “5”: 5, 10, 15, 20, and every number we say ends in 5 or 0: “There are ___ groups of 5. There are ___ altogether.”",
    dnm="count the groups of 5, not 1 by 1. Each new group adds 5 more.",
    model="Hands (5 fingers), ten frame rows of 5, then a hundred square with the 5s shaded.",
    avoid="The × symbol and the word “times” (later).",
    strands=["count in 2s (last week)", "shapes (last term)", "compare numbers (last month)", "count in 10s (fluency)"],
    checks=["1 hand is 5 fingers.", "Count in 10s: 10, 20, 30.", "A full ten frame is 10."],
    gate="if a child cannot count in 2s or 10s, do the WRM starter first (2, 4, 6 ... and 10, 20, 30 ...) before 5s.",
    vocab=[("count in 5s", "say 5, 10, 15, 20: one 5 at a time"), ("groups of 5", "sets with 5 in each"),
           ("altogether", "all of them, the whole amount")],
    words=["“How many in each group? Yes, 5.”", "“Don't count them all. Count in 5s: 5, 10, 15.”",
           "“One more group of 5. How many now?”", "“What do all these numbers end in?”"],
    routine="See the group, touch it, say the 5s number, write it.",
    route=["Hold up 1 hand: 5. 2 hands: 10.", "Point to each group and count in 5s.", "Say the stem: groups of 5, altogether.",
           "Shade the 5s on a hundred square: they end in 5 or 0.", "Fill missing numbers forwards, then backwards."],
    ido_watch=["<b>Counts 1 by 1:</b> “Count the whole hand: 5.”", "<b>Says 16 after 15:</b> “One more GROUP of 5.”"],
    talk="Partner A taps each group; partner B says the 5s number. Swap.",
    wedo_watch=["<b>Counting back adds 5:</b> “Back means 5 less.”", "<b>Agrees with Tiny:</b> “Look at the hundred square. Is 21 shaded?”"],
    stuck="Count 3 hands to 15 together, then carry on.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: count on in 5s to 25 with hands and tracks. Leave counting back and the hundred square until counting on is secure.",
    exits=["5, 10, 15, 20, 25: counts on in 5s.", "4 groups of 5 is 20: counts groups."],
    show="Show Tiny's count 5, 10, 15, 21. “What went wrong?” (After 15 comes 20.)",
    stems=STEM + " “The numbers end in 5 or 0.”",
    support="Hands, ten frames, a hundred square, number tracks, counters.",
)
L["warm_guide"] = warm_guide(["count in 2s", "shapes", "compare numbers", "count in 10s"],
                             "Use a number track for boxes 1 and 4; trace each shape for box 2; find both numbers on a track for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will count in 5s.",
    point="Each hand is one group of 5, so we count the hands, not the fingers: 5, 10, 15, 20. Each group adds 5 more.",
    ell="Pre-teach count in 5s, groups of 5, altogether. Hold up a hand: “a group of 5”. Chorus 5, 10, 15, 20.",
    student="“There are 4 groups of 5. There are 20 altogether.” Choral, partner, alone.",
    tier2="Real hands first (students hold up hands in a line), then the picture, then the numbers.",
    watch="Students who count every finger. Response: “Count the whole hand: 5.”")

fin(L, {
    "prereq": [
        N("In this problem we count fingers.", "1 hand has 5 fingers.", ["Touch each finger.", "Say 5.", "Write 5."], "Hold up a hand: “5”.",
          "Students count their own fingers.", "Writing 4 (missing the thumb). Response: “Touch the thumb too.”", tools=[FING(5)]),
        N("In this problem we count in 10s.", "Each jump is 10 more: 10, 20, 30.", ["Say 10, 20.", "Next: 30.", "Write 30."], "Chorus the 10s.",
          "Hundred square column.", "Writing 21. Response: “10 more, not 1 more.”", tools=[{"k": "hundred", "multiples": 10}]),
        N("In this problem we count a ten frame.", "A full ten frame is 10: 5 on top, 5 below.", ["Count the top row: 5.", "The bottom row: 5 more.", "Write 10."],
          "Frame: “There are 10.”", "Ten frame tool.", "Counting 1 by 1 and losing count. Response: “5 on top, 5 below.”",
          stuck="Gate: if counting in 2s and 10s is not secure, do those first.", tools=[{"k": "tenframe", "count": 10}]),
    ],
    "ido": [
        N("In this problem we count hands in 5s.", "Each hand is a group of 5, so each hand adds 5: 5, 10, 15.",
          ["Point to hand 1: 5.", "Hand 2: 10.", "Hand 3: 15."], "Students hold up hands in a line and count in 5s.", "Real hands first.",
          "Saying 6 for the second hand. Response: “A whole hand is 5 more.”", say="“Don't count them all. Count in 5s.”",
          student="“There are 3 groups of 5. There are 15 altogether.”", tools=[FING(10)]),
    ],
    "wedo": [
        N("In this problem we count ten frame rows.", "Each row is 5: 5, 10, 15.", ["Top row of frame 1: 5.", "Bottom row: 10.", "Next row: 15."],
          "Partner A points; B counts.", "Cover each row as you count.", "Counting 1 by 1. Response: “A row is 5.”", tools=[{"k": "tenframe", "count": 15}]),
        N("In this problem we fill a track.", "5, 10, 15, 20, 25: each number is 5 more.", ["Say 5, 10.", "Next 15.", "After 20: 25."],
          "Chorus the 5s.", "Hundred square with 5s shaded.", "Writing 11. Response: “5 more.”", tools=[HS(1, 30)]),
        N("In this problem we count back.", "30, 25, 20, 15, 10: each is 5 less.", ["Say 30, 25.", "5 less: 20.", "After 15: 10."],
          "Frame: “Counting back, 5 less.”", "Fold fingers down 5 at a time.", "Writing 35. Response: “Back means less.”", tools=[NL5(10, 30)]),
        N("In this problem we check Tiny.", "Numbers in the 5s end in 5 or 0, so 21 is wrong. After 15 comes 20.", ["Say 5, 10, 15.", "Next is 20.", "Circle False."],
          "Frame: “Tiny is wrong. After 15 comes 20.”", "Hundred square with 5s shaded.", "Circling True. Response: “Is 21 shaded?”", tools=[HS(1, 30)]),
    ],
    "youdo": [
        N("In this problem we count hands.", "4 hands: 5, 10, 15, 20.", ["1. Point to each hand.", "2. Say the 5s.", "3. Write 10, 15, 20."],
          "Frame: “4 groups of 5.”", "Real hands.", "Writing 6, 7, 8. Response: “A whole hand is 5.”", tell="“Count each hand, not each finger.”", tools=[FING(10)]),
        N("In this problem we fill a track.", "5, 10, 15, 20, 25.", ["1. Say the 5s.", "2. Write 20.", "3. Write 25."], "Chorus the 5s.", "Hundred square.",
          "Writing 16. Response: “5 more.”", tell="“5s end in 5 or 0.”", tools=[HS(1, 30)]),
        N("In this problem we count apples.", "3 rings of 5: 15.", ["1. Touch each ring.", "2. Say 5, 10, 15.", "3. Write 15."], "Frame: “3 groups of 5.”",
          "Cover each ring.", "Writing 3. Response: “How many altogether?”", tell="“Count the rings in 5s.”", tools=[EQG(3, 5, "apples")]),
        N("In this problem we count ten frame rows.", "★★ 5 rows of 5: 25.", ["1. Count each row in 5s.", "2. Say 5, 10, 15, 20, 25.", "3. Write 25."],
          "Frame: “25 altogether.”", "Cover each row.", "Writing 5. Response: “How many altogether?”", tell="“Each row is 5.”", tools=[{"k": "tenframe", "count": 25}]),
        N("In this problem we count back.", "★★ 50, 45, 40, 35, 30.", ["1. Say 50, 45.", "2. 5 less: 40.", "3. 5 less: 35."], "Frame: “5 less each time.”",
          "Number line in 5s.", "Writing 55. Response: “Back means less.”", tell="“Check: the last box is 30.”", tools=[NL5(30, 50)]),
        N("In this problem we circle 1 answer.", "★★ 30 ends in 0, so we say it in the 5s.", ["1. Say the 5s to 35.", "2. Find 30.", "3. Circle b)."], "Read the choices aloud.",
          "Hundred square.", "Circling 23. Response: “Does it end in 5 or 0?”", tell="“5s end in 5 or 0.”", tools=[HS(21, 40)]),
        N("In this problem we color the 5s.", "★★★ Color every 5th number: 5, 10, 15, 20, 25, 30.", ["1. Count 5 squares.", "2. Color 5.", "3. Keep going."],
          "Frame: “The 5s end in 5 or 0.”", "Count on fingers to each 5th square.", "Coloring 6. Response: “Count 5 more.”", tell="“Look at the last digit.”",
          reveals="Sees the 5 and 0 pattern. Skip if overloaded.", tools=[HS(1, 30)]),
        N("In this problem we count 5 hands.", "★★★ 5, 10, 15, 20, 25.", ["1. Point to each hand.", "2. Count in 5s.", "3. Write 25."], "Frame: “5 groups of 5.”",
          "5 students hold up a hand.", "Writing 5. Response: “How many fingers altogether?”", tell="“Count each hand in 5s.”", reveals="Counts groups to 25. Skip if overloaded.", tools=[FING(10)]),
    ],
    "exit": [
        N("In this problem we fill a track.", "5, 10, 15, 20, 25.", ["Count in 5s.", "Fill the boxes."], "Read the problem aloud.", "No prompting.",
          "Writing 11. Note it for tomorrow.", reveals="15, 25. Counts on in 5s."),
        N("In this problem we count groups of 5.", "4 rings: 20.", ["Touch each ring.", "Write 20."], "Read the problem aloud.", "No prompting.",
          "Counting 1 by 1. Note it for tomorrow.", reveals="20. Counts groups of 5."),
    ],
})
wide3(L)
