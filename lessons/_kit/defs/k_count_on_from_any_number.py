"""Kindergarten · Count on from any number (within 10). K W02.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 6 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Counting can start at any number, not only 0 or 1: start at the number and
keep going in ones to 10. A ten frame (add 1 counter = the number after) beside a number track. Pictures are our own:
ten frames (new counters yellow), number tracks.
Test formats practised: "Start at __ and count on __. Where do you end?" (CCSS test 1.OA.C.5 style, kept within 10),
complete a number track, circle 1 of 3, True / False. K rules: at most 2 frame lines a problem, 4-page sheet.
Year build yb76."""
from defs._yb76_k import (N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, nc, choices, TRK, NT, TF_T, tfn, wshapes, group, wcards)

TEN = lambda n, add=0, cell=56, **k: nc(tfn(n, cell=cell, add=add, **k))
T10 = lambda ring=(), **k: TRK(list(range(0, 11)), cell=60, ring=ring, **k)

WARM4 = [
    Wm(wq("Count the counters.", TEN(5, cell=44), "{B}"), "5", "Count the counters.", "Counting", "fluency"),
    Wm(wq("Circle the circle.", wshapes("square", "tri", "circle")), "the circle (on the right)", "Circle the circle.", "Shape", "last term"),
    Wm(wq("Circle the <b>smaller</b> number.", None) + choices([9, 4]), "4", "Circle the smaller number: 9 or 4.", "Compare", "last month"),
    Wm(wq("Count the pears.", nc(group("pear", 7, s=50, per=4)), "{B}"), "7", "How many pears?", "Counting", "last week"),
]

L = dict(
    id="K_Count_on_from_any_number", warm_h=30, check_h=48,
    tools=["numbertrack", "tenframe", "counters", "dice"],
    grade="Kindergarten",
    title="Count on from any number",
    ican="I can start at any number and count on to 10.",
    ccss="K.CC.A.2",
    wrm="WRM Year 1 · Autumn Block 1 · Step 6",
    prereq=[
        dict(q=wq("Count the counters.", TEN(3, cell=48), "{B}"), a="3", slide="Count the counters."),
        dict(q=wq("What comes next?", TRK([1, 2, 3, None])), a="4", slide="1, 2, 3, ___"),
        dict(q=wq("Circle 7.", None) + choices([1, 7, 4]), a="7", slide="Circle the number 7."),
    ],
    intro=dict(
        vocab=[("count on", "keep counting in ones: 4, 5, 6"), ("start", "the first number we say"),
               ("the number after", "the next number: after 4 is 5")],
        svg=T10(ring=(4,)),
        rule="Start at 4. Do not go back to 0. Count on: 5, 6, 7, 8, 9, 10.",
        stem="I start at ___. The number after ___ is ___.",
    ),
    ido=[
        dict(prompt="Start at 5. Count on 1 counter at a time.", svg=TEN(5, add=2, cell=58), work=fr("5, {B}, {B}"), a="6, 7",
             notes="5 red counters. Do not count them again: start at 5. Each yellow counter is the number after: 6, 7."),
        dict(wide=True, prompt="Start at 5. Count on to 10. Write the numbers.", svg=TRK([5, None, None, None, None, None]), a="6, 7, 8, 9, 10",
             notes="Finger on 5. Say the numbers after: 6, 7, 8, 9, 10. We did not say 0 to 4."),
        dict(prompt="Start at 3. Count on 4. Where do you end?", svg=T10(ring=(3,)), work=fr("I end at {B}."), a="7",
             notes="Finger on 3. Hop and count the hops: 4 (1), 5 (2), 6 (3), 7 (4). Do not count the 3."),
    ],
    wedo=[
        dict(wide=True, prompt="Complete the number track.", svg=TRK([3, 4, 5, None, None, None]), a="6, 7, 8"),
        dict(wide=True, prompt="Complete the number track.", svg=TRK([2, 3, None, None, None, 7, None, None]), a="4, 5, 6, 8, 9"),
        dict(prompt="Start at 6. Count on 3. Where do you end?", svg=T10(ring=(6,)), work=fr("I end at {B}."), a="9"),
        dict(prompt="Max counts on from 3: “3, 4, 6, 7.” Circle True or False.", svg=TRK([3, 4, 6, 7]), work=TF, a="False. Max missed 5."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete the number track.", svg=TRK([6, None, None, None, None]), a="7, 8, 9, 10"),
        dict(stars=1, prompt="Start at 4. Add 1 counter. What is the number after 4?", svg=TEN(4, add=1, cell=58), work=fr("The number after 4 is {B}."), a="5"),
        dict(stars=1, wide=True, prompt="Complete the number track.", svg=TRK([7, None, None, None]), a="8, 9, 10"),
        dict(stars=2, wide=True, prompt="Complete the number track.", svg=TRK([4, None, None, None, None, None, None]), a="5, 6, 7, 8, 9, 10"),
        dict(stars=2, prompt="Start at 2. Count on 5. Where do you end?", svg=T10(ring=(2,)), work=fr("I end at {B}."), a="7"),
        dict(stars=2, prompt="What comes after 8? Circle it.", svg=TRK([5, 6, 7, 8, None]), work=choices([7, 9, 10]), a="9"),
        dict(stars=3, wide=True, prompt="Count on from three. Write the numbers.", svg=nc(wcards(["three"])) , work=fr("three, {B}, {B}, {B}"), a="4, 5, 6"),
        dict(stars=3, prompt="Start at 7. Count on 3. Where do you end?", work=fr("I end at {B}."), a="10"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the number track.", svg=TRK([5, None, None, None, None, None]), a="6, 7, 8, 9, 10"),
        dict(wide=True, prompt="Start at 4. Count on 3. Where do you end?", svg=T10(ring=(4,)), work=fr("I end at {B}."), a="7"),
    ],
)
L["student_intro"] = "In this lesson we will start at any number and count on. We do not go back to 0."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 6 · Count on from any number"
L["guide_url"] = "https://drive.google.com/file/d/1buHiml9O3BgB-wk9WTTEjvstEKY14J7b/view"
L["guide"] = guide(
    one="Counting can begin at any number, not just 0 or 1, and keep going in ones to 10: “I start at ___. The number after ___ is ___.”",
    dnm="start at the given number; do not go back to 0 or 1. Each counter added is the number after.",
    model="A ten frame beside a number track: add 1 counter and point to the next box.",
    avoid="The number line (later; use the track). Numbers over 10.",
    strands=["counting (fluency)", "shape (last term)", "compare (last month)", "counting (last week)"],
    checks=["Count 3 counters.", "1, 2, 3, then 4.", "Find the numeral 7."],
    gate="if children cannot count 0 to 10 on the track, count from 0 to the start number first (TA pre-teach).",
    vocab=[("count on", "keep counting in ones"), ("start", "the first number we say"), ("the number after", "the next number")],
    words=["“Start here, not at 0.”", "“Count on means keep going in ones.”", "“The number after 4 is 5.”", "“Which numbers did we not say?”"],
    routine="Finger on the start number, say it, hop 1 box and say the next number, keep going.",
    route=["Ten frame: 5 counters, add 1 at a time: 6, 7.", "Track: start at 5, count on to 10.", "Start at 3, count on 4: count the hops, end at 7.",
           "Complete tracks from 3 and from 2.", "Spot Max's mistake."],
    ido_watch=["<b>Restarts at 1:</b> “We know there are 5. Start at 5.”", "<b>Counts the start as a hop:</b> “The first hop lands on 4.”"],
    talk="Partner A says a start number. Partner B counts on to 10. Swap.",
    wedo_watch=["<b>Skips or repeats a number:</b> “Touch each box as you say it.”", "<b>Says Max is right:</b> “Count with me: 3, 4, ...?”"],
    stuck="Count from 0 up to the start number quietly, then say the rest out loud. Next time start at the number.",
    indep="Check every child's first ★ problem within 2 minutes. Number tracks and ten frames on every table. Read each question aloud.",
    skip="Protect: complete the tracks from any number. Leave “Count on from three” and “Start at 7, count on 3” (★★★) until counting on is secure.",
    exits=["6, 7, 8, 9, 10. Shows: starts at 5, not 0.", "4, 5, 6, 7: ends at 7. Shows: counts on a given amount."],
    show="“Start at 6. Count on to 10.” Children say 7, 8, 9, 10. “Which numbers did we not need?” (0 to 5.)",
    stems="“I start at ___.” “The number after ___ is ___.” “I end at ___.”",
    support="A 0 to 10 number track, ten frames, counters, a dice for starting numbers.",
)
finish_warm(L, WARM4, "Touch each counter; trace the circle; show each number with counters; touch each pear.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: count on, start and the number after.",
                      point="We do not have to begin at 0: the start number already tells how many, so we say the next numbers. 4, then 5, 6, 7.",
                      ell="Point to 4: “start.” Hop: “count on.” Students echo each word with the gesture.",
                      student="“I start at 4. The number after 4 is 5.” Choral, partner, alone.",
                      tier2="Put 4 counters on a ten frame. Add 1 at a time and point to the next box on the track.",
                      watch="Children who go back to 0. Response: “The 4 is already counted. Start at 4.”")

attach(L, {
    "prereq": [
        N("In this problem we count counters.", "3 counters: 1, 2, 3.", ["Touch each counter.", "Say the last number: 3."], "Frame: “There are 3 counters.”",
          "Real counters.", "Counting a counter twice. Response: “Touch each one once.”", tools=[TF_T(3)]),
        N("In this problem we say what comes next.", "After 3 comes 4.", ["Read 1, 2, 3.", "Say 4."], "Frame: “After 3 comes 4.”", "Point along a track.",
          "Writing 5. Response: “Say 1, 2, 3 and the next one.”", stuck="Gate: if this fails, count 0 to 10 on the track first.", tools=[NT(0, 10)]),
        N("In this problem we find 7.", "7 is a numeral: the symbol for seven.", ["Look at each number.", "Circle 7."], "Say “seven” and point.", "Trace 7 with a finger.",
          "Circling 1 (looks like 7). Response: “7 has a line on top.”", tools=[NT(0, 10)]),
    ],
    "ido": [
        N("In this problem we count on with counters.", "5 red counters are already counted. Each yellow one is the number after: 6, 7.",
          ["Say 5 (do not count the red ones).", "Point to a yellow counter: 6.", "Next one: 7."], "Frame: “I start at 5. The number after 5 is 6.”",
          "Put 5 counters out, add 2 one at a time.", "Counting from 1. Response: “We know there are 5. Start at 5.”", tools=[TF_T(7)]),
        N("In this problem we count on to 10.", "Start at 5 and say each number after: 6, 7, 8, 9, 10.", ["Finger on 5.", "Hop and say 6.", "Keep going to 10."],
          "Frame: “I start at 5. 6, 7, 8, 9, 10.”", "Hop a counter along a track.", "Writing 4, 3 (counting back). Response: “Count on: the numbers get bigger.”",
          tools=[NT(5, 10)]),
        N("In this problem we count on 4.", "Start at 3. Each hop is 1 more: 4, 5, 6, 7. 4 hops, so we end at 7.",
          ["Finger on 3.", "Hop 4 times. Count the hops on fingers.", "Say where you land: 7."], "Frame: “I start at 3. I end at 7.”",
          "Show 4 fingers; put 1 down each hop.", "Ending at 6 (counting 3 as a hop). Response: “The first hop lands on 4.”", tools=[NT(0, 10)]),
    ],
    "wedo": [
        N("In this problem we complete a track.", "3, 4, 5, then 6, 7, 8.", ["Read 3, 4, 5.", "Count on: 6, 7, 8."], "Frame: “The number after 5 is 6.”",
          "Point to each box.", "Writing 5, 4, 3. Response: “Count on: bigger.”", tools=[NT(3, 8)]),
        N("In this problem we fill the gaps.", "2, 3, 4, 5, 6, 7, 8, 9: say every number, write the missing ones.", ["Read 2, 3.", "Say and write 4, 5, 6.", "Read 7. Write 8, 9."],
          "Partners say each number aloud.", "Touch each box.", "Writing 7 again. Response: “7 is there. What comes after 7?”", tools=[NT(2, 9)]),
        N("In this problem we start at 6 and count on 3.", "3 hops from 6: 7, 8, 9. We end at 9.", ["Finger on 6.", "Hop 3 times.", "Land on 9."],
          "Frame: “I start at 6. I end at 9.”", "3 fingers up; put 1 down each hop.", "Ending at 8. Response: “The first hop lands on 7.”", tools=[NT(0, 10)]),
        N("In this problem we check Max.", "After 4 comes 5, but Max said 6. Max missed 5. False.", ["Count on from 3: 3, 4, 5.", "Max said 6.", "Circle False."],
          "Frame: “Max missed 5.”", "Touch each box and say it.", "Circling True. Response: “Count with me: 3, 4, ...?”", tools=[NT(3, 7)]),
    ],
    "youdo": [
        N("In this problem we complete a track from 6.", "6, 7, 8, 9, 10.", ["Say 6.", "Write 7, 8, 9, 10."], "Frame: “I start at 6.”", "Point to each box.",
          "Writing 5. Response: “Count on: bigger.”", tell="“Start at 6. Say each number.”", tools=[NT(6, 10)]),
        N("In this problem we add 1 counter.", "4 and 1 more counter is 5: the number after 4.", ["Say 4.", "Point to the yellow counter: 5.", "Write 5."],
          "Frame: “The number after 4 is 5.”", "Real counters.", "Counting from 1 and writing 4. Response: “Count the yellow one too.”",
          tell="“Start at 4. Do not count from 1.”", tools=[TF_T(5)]),
        N("In this problem we complete a track from 7.", "7, 8, 9, 10.", ["Say 7.", "Write 8, 9, 10."], "Frame: “I start at 7.”", "Point to each box.",
          "Writing 11. Response: “Stop at 10.”", tell="“Say each number aloud.”", tools=[NT(7, 10)]),
        N("In this problem we complete a long track.", "4, 5, 6, 7, 8, 9, 10.", ["Say 4.", "Write 5 to 10."], "Frame: “I start at 4.”", "Point to each box.",
          "Skipping a number. Response: “Touch each box.”", tell="“One number in each box.”", tools=[NT(4, 10)]),
        N("In this problem we count on 5.", "5 hops from 2: 3, 4, 5, 6, 7. End at 7.", ["Finger on 2.", "Hop 5 times.", "Write 7."], "Frame: “I start at 2. I end at 7.”",
          "5 fingers up; put 1 down each hop.", "Ending at 6. Response: “The first hop lands on 3.”", tell="“Count the hops, not the start.”", tools=[NT(0, 10)]),
        N("In this problem we circle the number after 8.", "After 8 comes 9.", ["Read 5, 6, 7, 8.", "Say the next: 9.", "Circle 9."], "Frame: “The number after 8 is 9.”",
          "Use the track.", "Circling 7. Response: “7 is before 8.”", tell="“After means the next number.”", tools=[NT(5, 10)]),
        N("In this problem we count on from a word.", "three is the same number as 3. Count on: 4, 5, 6.", ["Read “three”: 3.", "Count on: 4, 5, 6.", "Write them."],
          "Show the card “three” next to 3.", "Give a track with 3 circled.", "Writing 1, 2, 3. Response: “Start at three. What comes after?”",
          tell="“three means 3.”", reveals="Links number words to counting on. Skip if overloaded.", tools=[NT(3, 6)]),
        N("In this problem we count on 3 with no track.", "From 7: 8, 9, 10. End at 10.", ["Say 7.", "Count on 3 on fingers: 8, 9, 10.", "Write 10."],
          "Frame: “I start at 7. I end at 10.”", "Give a track if needed.", "Writing 9. Response: “Put up 3 fingers. Say a number for each.”",
          tell="“Use your fingers to count the hops.”", reveals="Counts on without a picture. Skip if overloaded.", tools=[NT(0, 10)]),
    ],
    "exit": [
        N("In this problem we complete a track.", "6, 7, 8, 9, 10.", ["Count on from 5."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 1, 2, 3 (restarting). Note it.", reveals="Starts at 5, not 0."),
        N("In this problem we count on 3.", "4: 5, 6, 7. End at 7.", ["Start at 4.", "Hop 3."], "Read the question aloud.", "Read aloud.",
          "Writing 6 (counting the start). Note it.", reveals="Counts on a given amount."),
    ],
})
