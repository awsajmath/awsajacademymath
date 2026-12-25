"""Kindergarten · Count on from any number (within 10). K W02.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 6 teaching slides, worksheet, answers, instructional assistant pre-teach and its
Guide D teaching guide (Curriculum Hub). Counting can start at any number, not only 0 or 1: start at the number and
keep going in ones to 10. A ten frame (add 1 counter = the number after) beside a number track. Pictures are our own:
ten frames (new counters yellow), number tracks.
Test formats practiced: "Start at __ and count on __. Where do you end?" (CCSS test 1.OA.C.5 style, kept within 10),
complete a number track, circle 1 of 3, True / False. K rules: at most 2 frame lines a problem, 4-page sheet.
Year build yb76."""
from defs._yb76_k import (N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, nc, choices, TRK, NT, TF_T, tfn, wshapes, group, wcards)

TEN = lambda n, add=0, cell=56, **k: nc(tfn(n, cell=cell, add=add, **k))
T10 = lambda ring=(), **k: TRK(list(range(0, 11)), cell=60, ring=ring, **k)

WARM4 = [
    Wm(wq("Count the counters.", TEN(5, cell=44), "{B}"), "5", "Count the counters.", "Counting", "fluency"),
    Wm(wq("Circle the circle.", wshapes("square", "tri", "circle")), "the circle (on the right)", "Circle the circle.", "Shape", "earlier grade"),
    Wm(wq("Circle the <b>smaller</b> number.", None) + choices([9, 4]), "4", "Circle the smaller number: 9 or 4.", "Compare", "earlier grade"),
    Wm(wq("Circle the word for 5.", nc(wcards(["two", "five", "four"], w=120, h=64, fs=32, gap=14))), "five", "Circle the word for 5.", "Number words", "last week"),
]

from defs._k_picfix import numcards  # noqa: E402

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
        dict(q=wq("Circle 7.", numcards([1, 7, 4])), a="7", slide="Circle the number 7."),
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
             notes="Finger on 3. Jump and count the hops: 4 (1), 5 (2), 6 (3), 7 (4). Do not count the 3."),
    ],
    wedo=[
        dict(wide=True, prompt="Complete the number track.", svg=TRK([3, 4, 5, None, None, None]), a="6, 7, 8"),
        dict(wide=True, prompt="Complete the number track.", svg=TRK([2, 3, None, None, None, 7, None, None]), a="4, 5, 6, 8, 9"),
        dict(prompt="Start at 6. Count on 3. Where do you end?", svg=T10(ring=(6,)), work=fr("I end at {B}."), a="9"),
        dict(prompt="Khalid counts on from 3: “3, 4, 6, 7.” Circle True or False.", svg=TRK([3, 4, 6, 7]), work=TF, a="False. Khalid skips 5."),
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
        dict(wide=True, prompt="Complete the number track.", svg=TRK([2, None, None, None, None]), a="3, 4, 5, 6"),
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
    strands=["counting (fluency)", "shape (earlier grade)", "compare (earlier grade)", "number words (last week)"],
    checks=["Count 3 counters.", "1, 2, 3, then 4.", "Find the numeral 7."],
    gate="if children cannot count 0 to 10 on the track, count from 0 to the start number first (instructional assistant pre-teach).",
    vocab=[("count on", "keep counting in ones"), ("start", "the first number we say"), ("the number after", "the next number")],
    words=["“Start here, not at 0.”", "“Count on means keep going in ones.”", "“The number after 4 is 5.”", "“Which numbers did we not say?”"],
    routine="Finger on the start number, say it, jump 1 box and say the next number, keep going.",
    route=["Ten frame: 5 counters, add 1 at a time: 6, 7.", "Track: start at 5, count on to 10.", "Start at 3, count on 4: count the jumps, end at 7.",
           "Complete tracks from 3 and from 2.", "Spot Khalid's mistake."],
    ido_watch=["<b>Restarts at 1:</b> “We know there are 5. Start at 5.”", "<b>Counts the start as a jump:</b> “The first jump lands on 4.”"],
    talk="Partner A says a start number. Partner B counts on to 10. Swap.",
    wedo_watch=["<b>Skips or repeats a number:</b> “Touch each box as you say it.”", "<b>Says Khalid is right:</b> “Count with me: 3, 4, ...?”"],
    stuck="Count from 0 up to the start number quietly, then say the rest out loud. Next time start at the number.",
    indep="Check every child's first ★ problem within 2 minutes. Number tracks and ten frames on every table. Read each question aloud.",
    skip="Protect: complete the tracks from any number. Leave “Count on from three” and “Start at 7, count on 3” (★★★) until counting on is secure.",
    exits=["3, 4, 5, 6. Shows: starts at 2, not 0.", "4, 5, 6, 7: ends at 7. Shows: counts on a given amount."],
    show="“Start at 6. Count on to 10.” Children say 7, 8, 9, 10. “Which numbers did we not need?” (0 to 5.)",
    stems="“I start at ___.” “The number after ___ is ___.” “I end at ___.”",
    support="A 0 to 10 number track, ten frames, counters, a die for starting numbers.",
)
finish_warm(L, WARM4, "Touch each counter; trace the circle; show each number with counters; read the 3 words aloud and show 5 fingers.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: count on, start and the number after.",
                      point="We do not have to begin at 0: the start number already tells how many, so we say the next numbers. 4, then 5, 6, 7.",
                      ell="Point to 4: “start.” Jump: “count on.” Students echo each word with the gesture.",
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
          "Circling 1 (looks like 7). Response: “7 has a line on top.”", tools=[NT(0, 10, marker=7)]),
    ],
    "ido": [
        N("In this problem we count on with counters.", "5 red counters are already counted. Each yellow one is the number after: 6, 7.",
          ["Say 5 (do not count the red ones).", "Point to a yellow counter: 6.", "Next one: 7."], "Frame: “I start at 5. The number after 5 is 6.”",
          "Put 5 counters out, add 2 one at a time.", "Counting from 1. Response: “We know there are 5. Start at 5.”", tools=[TF_T(7)]),
        N("In this problem we count on to 10.", "Start at 5 and say each number after: 6, 7, 8, 9, 10.", ["Finger on 5.", "Jump and say 6.", "Keep going to 10."],
          "Frame: “I start at 5. 6, 7, 8, 9, 10.”", "Jump a counter along a track.", "Writing 4, 3 (counting back). Response: “Count on: the numbers get bigger.”",
          tools=[NT(5, 10)]),
        N("In this problem we count on 4.", "Start at 3. Each jump is 1 more: 4, 5, 6, 7. 4 jumps, so we end at 7.",
          ["Finger on 3.", "Jump 4 times. Count the jumps on fingers.", "Say where you land: 7."], "Frame: “I start at 3. I end at 7.”",
          "Show 4 fingers; put 1 down each jump.", "Ending at 6 (counting 3 as a jump). Response: “The first jump lands on 4.”", tools=[NT(0, 10, marker=3)]),
    ],
    "wedo": [
        N("In this problem we complete a track.", "3, 4, 5, then 6, 7, 8.", ["Read 3, 4, 5.", "Count on: 6, 7, 8."], "Frame: “The number after 5 is 6.”",
          "Point to each box.", "Writing 5, 4, 3. Response: “Count on: bigger.”", tools=[NT(3, 8)]),
        N("In this problem we fill the gaps.", "2, 3, 4, 5, 6, 7, 8, 9: say every number, write the missing ones.", ["Read 2, 3.", "Say and write 4, 5, 6.", "Read 7. Write 8, 9."],
          "Partners say each number aloud.", "Touch each box.", "Writing 7 again. Response: “7 is there. What comes after 7?”", tools=[NT(2, 9, hide=[4, 5, 6, 8, 9])]),
        N("In this problem we start at 6 and count on 3.", "3 jumps from 6: 7, 8, 9. We end at 9.", ["Finger on 6.", "Jump 3 times.", "Land on 9."],
          "Frame: “I start at 6. I end at 9.”", "3 fingers up; put 1 down each jump.", "Ending at 8. Response: “The first jump lands on 7.”", tools=[NT(0, 10, marker=6)]),
        N("In this problem we check Khalid.", "After 4 comes 5, but Khalid says 6. Khalid skips 5. False.", ["Count on from 3: 3, 4, 5.", "Khalid says 6.", "Circle False."],
          "Frame: “Khalid skips 5.”", "Touch each box and say it.", "Circling True. Response: “Count with me: 3, 4, ...?”", tools=[NT(3, 7)]),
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
        N("In this problem we count on 5.", "5 jumps from 2: 3, 4, 5, 6, 7. End at 7.", ["Finger on 2.", "Jump 5 times.", "Write 7."], "Frame: “I start at 2. I end at 7.”",
          "5 fingers up; put 1 down each jump.", "Ending at 6. Response: “The first jump lands on 3.”", tell="“Count the jumps, not the start.”", tools=[NT(0, 10, marker=2)]),
        N("In this problem we circle the number after 8.", "After 8 comes 9.", ["Read 5, 6, 7, 8.", "Say the next: 9.", "Circle 9."], "Frame: “The number after 8 is 9.”",
          "Use the track.", "Circling 7. Response: “7 is before 8.”", tell="“After means the next number.”", tools=[NT(5, 10)]),
        N("In this problem we count on from a word.", "three is the same number as 3. Count on: 4, 5, 6.", ["Read “three”: 3.", "Count on: 4, 5, 6.", "Write them."],
          "Show the card “three” next to 3.", "Give a track with 3 circled.", "Writing 1, 2, 3. Response: “Start at three. What comes after?”",
          tell="“three means 3.”", reveals="Links number words to counting on. Skip if overloaded.", tools=[NT(3, 6)]),
        N("In this problem we count on 3 with no track.", "From 7: 8, 9, 10. End at 10.", ["Say 7.", "Count on 3 on fingers: 8, 9, 10.", "Write 10."],
          "Frame: “I start at 7. I end at 10.”", "Give a track if needed.", "Writing 9. Response: “Put up 3 fingers. Say a number for each.”",
          tell="“Use your fingers to count the jumps.”", reveals="Counts on without a picture. Skip if overloaded.", tools=[NT(0, 10, marker=7), {"k": "fingers", "n": 3}]),
    ],
    "exit": [
        N("In this problem we complete a track.", "Start at 2: 3, 4, 5, 6.", ["Say 2.", "Count on: 3, 4, 5, 6."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 0, 1 (restarting). Note it.", reveals="Starts at 2, not 0.", tools=[NT(2, 6, hide=[3, 4, 5, 6])]),
        N("In this problem we count on 3.", "4: 5, 6, 7. End at 7.", ["Start at 4.", "Jump 3."], "Read the question aloud.", "Read aloud.",
          "Writing 6 (counting the start). Note it.", reveals="Counts on a given amount.", tools=[NT(0, 10, marker=4)]),
    ],
})

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

CUB = lambda n: {"k": "objects", "kind": "cube", "n": n}
add_support(L, {
    "prereq": [
        S(["Put 3 counters on a ten frame.", "Touch each one: 1, 2, 3."], ["Draw 3 dots.", "Check off each dot as you count."], "“The last number tells how many: 3.”", [TF_T(3)]),
        S(["Make cube towers of 1, 2, 3.", "Build the next tower: 4."], ["Draw the track 1, 2, 3, ___.", "Jump 1 box: 4."], "“The next number is 1 more: 4.”", [NT(1, 4, hide=[4])]),
        S(["Lay number cards 1, 7, 4.", "Put 7 counters next to the 7 card."], ["Trace 7 in the air.", "Draw 7 dots under the 7."], "“7 has a line on top and a line going down.”", [NT(0, 10, marker=7), {"k": "numcards", "from": 1, "to": 7}]),
    ],
    "ido": [
        S(["Put 5 red counters on a ten frame. Say 5.", "Add 1 yellow: 6. Add 1 more: 7."], ["Draw 5 dots. Write 5 above them.", "Draw 1 dot at a time: 6, 7."], "“We know there are 5. Start at 5. Each new counter is the number after.”", [TF_T(7)]),
        S(["Put a counter on 5 on a track.", "Move it 1 box at a time to 10. Say each number."], ["Draw the track 5 to 10.", "Jump 1 box each time and write the number."], "“Start at 5. Do not go back to 0.”", [NT(5, 10, hide=[6, 7, 8, 9, 10])]),
        S(["Put a counter on 3. Hold up 4 fingers.", "Jump 1 box, put 1 finger down. Do it 4 times.", "Land on 7."], ["Draw the track 0 to 10.", "Draw 4 jumps from 3. Number the jumps 1 to 4."], "“The first jump lands on 4. 4 jumps from 3 is 7.”", [NT(0, 10, marker=3), {"k": "fingers", "n": 4}]),
    ],
    "wedo": [
        S(["Build cube towers of 3, 4, 5.", "Build the next towers: 6, 7, 8."], ["Draw the track 3 to 8.", "Jump 1 box each time."], "“Count on: each box is 1 more.”", [NT(3, 8, hide=[6, 7, 8])]),
        S(["Lay number cards 2 to 9; turn 4, 5, 6, 8, 9 face down.", "Say each number. Turn each card up."], ["Draw the track.", "Touch each box and say it. Write the gaps."], "“Say every number. Write the ones that are missing.”", [NT(2, 9, hide=[4, 5, 6, 8, 9]), {"k": "numcards", "from": 2, "to": 9, "hide": [4, 5, 6, 8, 9]}]),
        S(["Put a counter on 6. Hold up 3 fingers.", "Jump 1 box, put 1 finger down. Do it 3 times: 9."], ["Draw 3 jumps from 6.", "Number the jumps 1, 2, 3."], "“The first jump lands on 7. 3 jumps from 6 is 9.”", [NT(0, 10, marker=6), {"k": "fingers", "n": 3}]),
        S(["Build cube towers 3, 4, 5, 6, 7.", "Point to the towers Khalid says. Which is missing?"], ["Draw the track 3 to 7.", "Ring the numbers Khalid says. 5 has no ring."], "“After 4 comes 5. Khalid skips 5.”", [NT(3, 7)]),
    ],
    "youdo": [
        S(["Put a counter on 6 on a track.", "Move 1 box at a time to 10."], ["Draw the track 6 to 10.", "Jump and write each number."], "“Start at 6. Say each number after.”", [NT(6, 10, hide=[7, 8, 9, 10])]),
        S(["Put 4 counters on a ten frame. Say 4.", "Add 1: 5."], ["Draw 4 dots. Write 4.", "Draw 1 more dot: 5."], "“The number after 4 is 5: 1 more.”", [TF_T(5)]),
        S(["Put a counter on 7.", "Move 1 box at a time: 8, 9, 10."], ["Draw the track 7 to 10.", "Jump and write."], "“Stop at 10.”", [NT(7, 10, hide=[8, 9, 10])]),
        S(["Build a cube tower of 4.", "Add 1 cube at a time. Say 5, 6, 7, 8, 9, 10."], ["Draw the track 4 to 10.", "Jump and write each number."], "“1 more cube each time, 1 more number each time.”", [CUB(4), NT(4, 10, hide=[5, 6, 7, 8, 9, 10])]),
        S(["Put a counter on 2. Hold up 5 fingers.", "Jump and put 1 finger down each time: 7."], ["Draw 5 jumps from 2.", "Number the jumps 1 to 5."], "“The first jump lands on 3. 5 jumps from 2 is 7.”", [NT(0, 10, marker=2), {"k": "fingers", "n": 5}]),
        S(["Build towers 5, 6, 7, 8.", "Build the next tower: 9 cubes."], ["Draw the track 5 to 9.", "Jump 1 box after 8: 9."], "“After means the next number: 9.”", [NT(5, 10, hide=[9])]),
        S(["Put the card “three” by 3 counters.", "Add 1 counter at a time: 4, 5, 6."], ["Draw 3 dots under “three”.", "Draw 1 dot at a time: 4, 5, 6."], "“three means 3. Start at 3 and count on.”", [NT(3, 6, hide=[4, 5, 6]), TF_T(3)]),
        S(["Show 7 fingers. Say 7.", "Put up 1 more finger at a time: 8, 9, 10."], ["Draw the track 7 to 10.", "Draw 3 jumps from 7."], "“3 jumps from 7 lands on 10.”", [NT(0, 10, marker=7), {"k": "fingers", "n": 7}]),
    ],
    "exit": [
        S(["Put a counter on 2.", "Move 1 box at a time: 3, 4, 5, 6."], ["Draw the track 2 to 6.", "Jump and write each number."], "“Start at 2. Do not go back to 0.”", [NT(2, 6, hide=[3, 4, 5, 6])]),
        S(["Put a counter on 4. Hold up 3 fingers.", "Jump 3 times: 5, 6, 7."], ["Draw 3 jumps from 4.", "Number the jumps 1, 2, 3."], "“The first jump lands on 5. We end at 7.”", [NT(0, 10, marker=4), {"k": "fingers", "n": 3}]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count counters.", ["Touch each counter.", "Say one number for each.", "Write 5."], "The last number we say is how many: 5.",
       "Frame: “There are 5 counters.”", "Put real counters on a ten frame.", "Counting the empty boxes. Response: “Count only the counters.”", [TF_T(5)],
       S(["Put 5 counters on a ten frame.", "Touch each one: 1 to 5."], ["Draw 5 dots in a row.", "Check off each dot."], "“The top row is full: 5.”", [TF_T(5)])),
    WG("In this box we find the circle.", ["Look at the 3 shapes.", "Find the round shape.", "Circle it."], "A circle is round. It has no straight sides and no corners.",
       "Frame: “This is a circle. It is round.”", "Trace each shape with a finger.", "Circling the square. Response: “Does it have corners?”",
       [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}],
       S(["Hold a circle, square and triangle block.", "Roll each one. The circle rolls."], ["Draw a circle.", "Trace it: no corners."], "“A circle is round: no corners.”", [{"k": "shapes2d", "shape": "circle"}])),
    WG("In this box we find the smaller number.", ["Build 9 cubes and 4 cubes.", "Which tower is shorter?", "Circle 4."], "4 is smaller than 9: 4 cubes make a shorter tower.",
       "Frame: “4 is smaller than 9.”", "Build the two cube towers.", "Circling 9. Response: “Which has fewer cubes?”", [{"k": "compare", "a": 9, "b": 4}],
       S(["Build towers of 9 and 4 cubes.", "Stand them side by side."], ["Draw 9 dots and 4 dots in rows.", "Match them. 4 runs out first."], "“4 is smaller than 9.”", [{"k": "compare", "a": 9, "b": 4}])),
    WG("In this box we read number words.", ["Read each word aloud.", "Find the word for 5.", "Circle “five”."], "A number word says the number in letters: five means 5.",
       "Say each word, point to the number: “five, 5”.", "Show 5 fingers. Match to the word card.", "Circling “four”. Response: “four is 4. Which word is 5?”",
       [{"k": "fingers", "n": 5}],
       S(["Put 5 counters next to cards two, five, four.", "Read each card. Match 5 counters to “five”."], ["Draw 5 dots under the word “five”."], "“five is the word for 5.”", [{"k": "fingers", "n": 5}, TF_T(5)])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 5}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "sorter", "items": ["square", "triangle", "circle"], "groups": ["curved", "straight sides"]}],
        [{"k": "cube", "towers": [9, 4, 9]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [9, 4, 9]}, {"k": "compare", "a": 9, "b": 4}],
        [{"k": "fingers", "n": 5}, {"k": "tenframe", "count": 5}, {"k": "flashdots", "n": 5, "style": "fingers", "seconds": 2}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 3}, {"k": "dotcards", "n": 3, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 3}],
        [{"k": "numbertrack", "from": 0, "to": 10}, {"k": "numberline", "from": 0, "to": 10, "labels": "all"}, {"k": "numcards", "from": 0, "to": 10}],
        [{"k": "numbertrack", "from": 0, "to": 10, "marker": 7}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [7]}, {"k": "numcards", "from": 0, "to": 10}],
    ],
    "ido": [
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [6], "marker": 5}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5], "jumps": [[5, 6, "+1"]]}, {"k": "cube", "towers": [5, 1]}],
        [{"k": "numbertrack", "from": 5, "to": 10}, {"k": "numberline", "from": 5, "to": 10, "labels": "all"}, {"k": "cube", "towers": [5, 6, 7, 8, 9, 10]}],
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [7], "marker": 3}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [3], "jumps": [[3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]]}, {"k": "cube", "towers": [3, 4]}],
    ],
    "wedo": [
        [{"k": "numbertrack", "from": 3, "to": 8}, {"k": "numberline", "from": 3, "to": 8, "labels": "all"}, {"k": "cube", "towers": [3, 4, 5, 6, 7, 8]}],
        [{"k": "numbertrack", "from": 2, "to": 9, "hide": [4, 5, 6, 8, 9]}, {"k": "numberline", "from": 2, "to": 9, "labels": "all", "marks": [{"at": 4, "show": "?", "answer": 4}, {"at": 5, "show": "?", "answer": 5}, {"at": 6, "show": "?", "answer": 6}, {"at": 8, "show": "?", "answer": 8}, {"at": 9, "show": "?", "answer": 9}]}, {"k": "numcards", "from": 2, "to": 9, "hide": [4, 5, 6, 8, 9]}],
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [9], "marker": 6}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6], "jumps": [[6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"]]}, {"k": "cube", "towers": [6, 3]}],
        [{"k": "numbertrack", "from": 3, "to": 7}, {"k": "numberline", "from": 3, "to": 7, "labels": "all"}, {"k": "cube", "towers": [3, 4, 5, 6, 7]}],
    ],
    "youdo": [
        [{"k": "numbertrack", "from": 6, "to": 10}, {"k": "numberline", "from": 6, "to": 10, "labels": "all"}, {"k": "cube", "towers": [6, 7, 8, 9, 10]}],
        [{"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 5}],
        [{"k": "numbertrack", "from": 7, "to": 10}, {"k": "numberline", "from": 7, "to": 10, "labels": "all"}, {"k": "cube", "towers": [7, 8, 9, 10]}],
        [{"k": "numbertrack", "from": 4, "to": 10}, {"k": "numberline", "from": 4, "to": 10, "labels": "all"}, {"k": "numcards", "from": 4, "to": 10}],
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [7], "marker": 2}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [2], "jumps": [[2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]]}, {"k": "cube", "towers": [2, 5]}],
        [{"k": "numbertrack", "from": 5, "to": 10}, {"k": "numberline", "from": 5, "to": 10, "labels": "all"}, {"k": "cube", "towers": [5, 6, 7, 8, 9, 10]}],
        [{"k": "numbertrack", "from": 3, "to": 6}, {"k": "numberline", "from": 3, "to": 6, "labels": "all"}, {"k": "cube", "towers": [3, 4, 5, 6]}],
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [10], "marker": 7}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"]]}, {"k": "cube", "towers": [7, 3]}],
    ],
    "exit": [
        [{"k": "numbertrack", "from": 2, "to": 6, "hide": [3, 4, 5, 6]}, {"k": "numberline", "from": 2, "to": 6, "labels": "all", "marks": [{"at": 3, "show": "?", "answer": 3}, {"at": 4, "show": "?", "answer": 4}, {"at": 5, "show": "?", "answer": 5}, {"at": 6, "show": "?", "answer": 6}]}, {"k": "cube", "towers": [2, 3, 4, 5, 6]}],
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [7], "marker": 4}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4], "jumps": [[4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]]}, {"k": "cube", "towers": [4, 3]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "sorter", "items": ["square", "triangle", "circle"], "groups": ["curved", "straight sides"]}),
        ({"k": "cube", "towers": [9, 4]}, {"k": "compare", "a": 9, "b": 4}),
        ({"k": "numcards", "from": 4, "to": 6}, {"k": "dotcards", "n": 5, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "cube", "towers": [1, 2, 3]}, {"k": "numbertrack", "from": 1, "to": 3}),
        ({"k": "numcards", "from": 0, "to": 10}, {"k": "dotcards", "n": 7, "layout": "line"}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "numbertrack", "from": 5, "to": 10}, {"k": "numberline", "from": 5, "to": 10, "labels": "all"}),
        ({"k": "numbertrack", "from": 0, "to": 10, "hide": [7], "marker": 3}, {"k": "numbertrack", "from": 0, "to": 10}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [3, 4, 5]}, {"k": "numbertrack", "from": 3, "to": 8}),
        ({"k": "numcards", "from": 2, "to": 9, "hide": [4, 5, 6, 8, 9]}, {"k": "numbertrack", "from": 2, "to": 9, "hide": [4, 5, 6, 8, 9]}),
        ({"k": "numbertrack", "from": 0, "to": 10, "hide": [9], "marker": 6}, {"k": "numbertrack", "from": 3, "to": 6}),
        ({"k": "cube", "towers": [3, 4, 5, 6, 7]}, {"k": "numbertrack", "from": 3, "to": 7}),
    ],
    "youdo": [
        ({"k": "numbertrack", "from": 6, "to": 10}, {"k": "numberline", "from": 6, "to": 10, "labels": "all"}),
        ({"k": "tenframe", "count": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "scatter"}, {"k": "numbertrack", "from": 7, "to": 10}),
        ({"k": "cube", "n": 4}, {"k": "numbertrack", "from": 4, "to": 10}),
        ({"k": "numbertrack", "from": 0, "to": 10, "hide": [7], "marker": 2}, {"k": "numbertrack", "from": 1, "to": 5}),
        ({"k": "cube", "towers": [5, 6, 7, 8]}, {"k": "numbertrack", "from": 5, "to": 9}),
        ({"k": "numcards", "from": 0, "to": 7}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "fingers", "n": 7}, {"k": "numbertrack", "from": 7, "to": 10}),
    ],
    "exit": [
        ({"k": "countmat", "n": 2, "kind": "counter", "layout": "scatter"}, {"k": "numbertrack", "from": 2, "to": 6}),
        ({"k": "numbertrack", "from": 0, "to": 10, "hide": [7], "marker": 4}, {"k": "numbertrack", "from": 3, "to": 4}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='point', prompt='Point to the circle.', at='right', correct_when='Points to the circle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 4], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'cube', 'towers': [9, 4, 9]}),
        dict(mode='tap', card='word', prompt='Point to the word for 5.', choices=['four', 'five', 'six'], answer='five', correct_when='Points to or taps five: five', tool={'k': 'fingers', 'n': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 3}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'numbertrack', 'from': 0, 'to': 10}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[1, 7, 4], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'marker': 7}),
    ],
    "ido": [
        dict(mode='say', prompt='Count out loud.', frame='6, ___', correct_when='Says it (or points while the adult says it): 6, 7', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [6], 'marker': 5}),
        dict(mode='say', prompt='Say the numbers.', frame='6, 7, 8, 9, ___', correct_when='Says it (or points while the adult says it): 6, 7, 8, 9, 10', tool={'k': 'numbertrack', 'from': 5, 'to': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [7], 'marker': 3}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the numbers.', frame='6, 7, ___', correct_when='Says it (or points while the adult says it): 6, 7, 8', tool={'k': 'numbertrack', 'from': 3, 'to': 8}),
        dict(mode='say', prompt='Say the numbers.', frame='4, 5, 6, 8, ___', correct_when='Says it (or points while the adult says it): 4, 5, 6, 8, 9', tool={'k': 'numbertrack', 'from': 2, 'to': 9, 'hide': [4, 5, 6, 8, 9]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [9], 'marker': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Khalid skips 5.', tool={'k': 'numbertrack', 'from': 3, 'to': 7}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the numbers.', frame='7, 8, 9, ___', correct_when='Says it (or points while the adult says it): 7, 8, 9, 10', tool={'k': 'numbertrack', 'from': 6, 'to': 10}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='say', prompt='Say the numbers.', frame='8, 9, ___', correct_when='Says it (or points while the adult says it): 8, 9, 10', tool={'k': 'numbertrack', 'from': 7, 'to': 10}),
        dict(mode='say', prompt='Say the numbers.', frame='5, 6, 7, 8, 9, ___', correct_when='Says it (or points while the adult says it): 5, 6, 7, 8, 9, 10', tool={'k': 'numbertrack', 'from': 4, 'to': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [7], 'marker': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numbertrack', 'from': 5, 'to': 10}),
        dict(mode='say', prompt='Say the numbers.', frame='4, 5, ___', correct_when='Says it (or points while the adult says it): 4, 5, 6', tool={'k': 'numbertrack', 'from': 3, 'to': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [10], 'marker': 7}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the numbers.', frame='3, 4, 5, ___', correct_when='Says it (or points while the adult says it): 3, 4, 5, 6', tool={'k': 'numbertrack', 'from': 2, 'to': 6, 'hide': [3, 4, 5, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [7], 'marker': 4}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): start at 4, the first yellow counter (5) is said; students write 6 and 7
add_problem(L, "wedo", dict(prompt="Start at 4. Count on 1 counter at a time.", svg=TEN(4, add=3, cell=58), work=fr("4, 5, {B}, {B}"), a="6, 7",
                            notes="Partly worked: start at 4, and the first yellow counter (5) is written. Students count on the last 2 counters: 6, 7."),
            dict(intro="In this problem we finish the last step.", point="4 red counters: we start at 4. The first yellow counter is 5. The next yellow counters are 6 and 7.",
                 steps=["Say 4 (do not count the red ones).", "Read 5: the first yellow counter.", "Point to the next yellow counters: 6, 7.", "Write 6 and 7."],
                 say="“We start at 4. 5 is done. Touch the next yellow counter. What number?”", student="“I start at 4. The number after 5 is 6.”",
                 ell="Frame: “The number after ___ is ___.”", tier2="Put 4 counters out, add 3 one at a time and say each number.",
                 watch="Counting the red counters from 1. Response: “We know there are 4. Start at 4.”",
                 stuck="Reteach the prerequisite: the number after. Build towers of 4 and 5 cubes: 1 more cube is the next number."),
            S(["Put 4 red counters on a ten frame. Say 4.", "Add 1 yellow: 5. Add 1 more: 6. Add 1 more: 7."], ["Draw 4 dots. Write 4 above them.", "Draw 1 dot at a time: 5, 6, 7."],
              "“We know there are 4. Each new counter is the number after: 5, 6, 7.”", [TF_T(7)]),
            best=[{"k": "numbertrack", "from": 0, "to": 10, "hide": [6, 7], "marker": 4}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4], "jumps": [[4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]]}, {"k": "cube", "towers": [4, 3]}],
            tools=({"k": "tenframe", "count": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
            nopencil=dict(mode='say', prompt='Count out loud.', frame='4, 5, ___, ___', correct_when='Says it (or points while the adult says it): 6, 7',
                          tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [6, 7], 'marker': 4}),
            at=0)
# decision 7: 3 ★ of one type in a row (complete a number track): from 6, from 7, and a new one from 3; the counter problem follows
move(L, "youdo", 1, 2)
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Complete the number track.", svg=TRK([3, None, None, None, None]), a="4, 5, 6, 7"),
            dict(intro="In this problem we complete a track from 3.", point="★ Start at 3. Count on: 4, 5, 6, 7.", steps=["Say 3.", "Write 4, 5, 6, 7."],
                 tell="“Start at 3. Do not go back to 0.”", ell="Frame: “I start at 3.”", tier2="Point to each box.",
                 watch="Writing 0, 1, 2 (restarting). Response: “Start at 3. What comes after 3?”",
                 stuck="Reteach the prerequisite: say 0 to 10 in order on a number track, finger on each box.", tools=[NT(3, 7, hide=[4, 5, 6, 7])]),
            S(["Put a counter on 3 on a track.", "Move 1 box at a time: 4, 5, 6, 7."], ["Draw the track 3 to 7.", "Jump and write each number."], "“Start at 3. Say each number after.”",
              [NT(3, 7, hide=[4, 5, 6, 7])]),
            best=[{"k": "numbertrack", "from": 3, "to": 7, "hide": [4, 5, 6, 7]}, {"k": "numberline", "from": 3, "to": 7, "labels": "all"}, {"k": "cube", "towers": [3, 4, 5, 6, 7]}],
            tools=({"k": "cube", "towers": [3, 4]}, {"k": "numbertrack", "from": 3, "to": 7}),
            nopencil=dict(mode='say', prompt='Say the numbers.', frame='3, 4, 5, 6, ___', correct_when='Says it (or points while the adult says it): 4, 5, 6, 7',
                          tool={'k': 'numbertrack', 'from': 3, 'to': 7}),
            at=2)
_A = "Reteach the prerequisite: the number after. Build towers of 4 and 5 cubes: 1 more cube is the next number."
_O = "Reteach the prerequisite: say 0 to 10 in order on a number track, finger on each box."
_H = "Reteach the prerequisite: jump on a floor number track. Stand on the start, jump and say each number you land on."
fill_teacher(L, {
    "prereq": [("“Touch each counter. Say the last number.”", "Reteach the prerequisite: one touch, one number. Count 3 counters, moving each one."),
               ("“1, 2, 3. What comes next?”", None), ("“Find seven. Trace it with your finger.”", "Reteach the prerequisite: match numerals to counters 1 to 10.")],
    "ido": [("“We know there are 5. Start at 5. What is the next counter?”", _A), ("“Finger on 5. Say each number after.”", _O), ("“Finger on 3. Jump 4 times. Count the jumps.”", _H)],
    "wedo": [(None, None), ("“Start at 3. Say each number.”", _O), ("“Say every number. Write the missing ones.”", _O), ("“Finger on 6. Jump 3 times.”", _H),
             ("“Count with me: 3, 4 ... Is Khalid right?”", _A)],
    "youdo": [(None, _O), (None, _O), (None, None), (None, _A), (None, _O), (None, _H), (None, _A), (None, "Reteach the prerequisite: read the number words one to ten with number cards."),
              (None, _H)],
    "exit": [("“Read it yourself. Start at 2.”", _O), ("“Read it yourself. Start at 4. Count the jumps.”", _H)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Complete the number track" problems
