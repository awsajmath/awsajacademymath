"""Kindergarten · Count backwards within 10. Support block lesson (K W33).
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 8 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Count back 1 each time with shrinking cube towers and number
tracks; find the number that comes before; go all the way to 0 (do not stop at 1). Oral counting only: no subtraction
and no − sign yet. Pictures are our own: cube towers, number tracks, ten frames.
Test formats practised: circle 1 answer, True / False. K rules: at most 2 frame lines a problem, 4-page sheet.
Year build yb65."""
from defs._yb65 import N, attach, finish_warm, guide, gd, big, fr, TF, wq, Wm, nc, W, choices
from defs._yb18 import towers, wshapes, group
from defs._yb40 import frames
from defs._k_w09 import trk, tfn

TRK = lambda vals, cell=70, **k: trk(vals, cell=cell, h=66, fs=34, **k)
NT = lambda a, b, **k: dict({"k": "numbertrack", "from": a, "to": b}, **k)
TOW = lambda *ns: nc(towers(*ns, s=42, gap=34))

WARM4 = [
    Wm(wq("Count the counters.", nc(tfn(8, cell=52)), "{B}"), "8", "Count the counters.", "Counting", "fluency"),
    Wm(wq("Circle the triangle.", wshapes("circle", "tri", "square")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last month"),
    Wm(wq("Count in 5s. What comes next?", TRK([5, 10, 15, None], cell=90)), "20", "5, 10, 15, ___", "Count in 5s", "last week"),
    Wm(wq("Count them all.", nc(group("apple", 6, s=46, per=3)), "{B}"), "6", "How many apples?", "Counting", "last term"),
]

L = dict(
    id="K_Count_backwards_within_10", warm_h=30, check_h=48,
    tools=["numbertrack", "cube", "tenframe", "fingers"],
    grade="Kindergarten",
    title="Count backwards within 10",
    ican="I can count backwards from 10 to 0.",
    ccss="",
    wrm="WRM Year 1 · Autumn Block 1 · Step 8",
    prereq=[
        dict(q=wq("What comes next?", TRK([6, 7, 8, None])), a="9", slide="6, 7, 8, ___"),
        dict(q=wq("Count the cubes.", TOW(6), "{B}"), a="6", slide="Count the cubes in the tower."),
        dict(q=wq("Write the missing number.", TRK([1, 2, 3, None, 5])), a="4", slide="1, 2, 3, ___, 5"),
    ],
    intro=dict(
        vocab=[("backwards", "counting down: 5, 4, 3"), ("before", "the number just in front: before 5 is 4"),
               ("zero", "none left: 0")],
        svg=TOW(5, 4, 3, 2, 1),
        rule="Take 1 cube away each time. Say the number. 5, 4, 3, 2, 1, 0. Keep going to 0.",
        stem="The number that comes before ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count back. Write the numbers.", svg=TOW(5, 4, 3, 2, 1), work=fr("5, 4, 3, {B}, {B}"), a="2, 1",
             notes="Point to each tower. 1 cube less each time. Say: “5, 4, 3, 2, 1.”"),
        dict(prompt="What comes before 7?", svg=TRK([5, 6, 7, 8], ring=(7,)), work=fr("Before 7 is {B}."), a="6",
             notes="Find 7. Step back 1 box: 6. Say: “The number that comes before 7 is 6.”"),
        dict(wide=True, prompt="Count back to 0.", svg=TRK([3, None, None, None]), a="2, 1, 0",
             notes="3, 2, 1, and then 0. 0 means none left. Do not stop at 1."),
    ],
    wedo=[
        dict(wide=True, prompt="Count back. Write the numbers.", svg=TRK([10, 9, 8, None, None, None]), a="7, 6, 5"),
        dict(wide=True, prompt="Count the counters. Write the numbers.", svg=frames([4, 3, 2], cell=40), work=fr("{B}, {B}, {B}"), a="4, 3, 2"),
        dict(prompt="Tiny counts back: 6, 5, 3, 2. Is Tiny right? Circle True or False.", svg=TRK([6, 5, 3, 2]), work=TF,
             a="False. Tiny missed 4."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the missing numbers.", svg=TRK([5, 4, None, 2, None]), a="3, 1"),
        dict(stars=1, prompt="What comes before 4?", svg=TRK([2, 3, 4, 5], ring=(4,)), work=fr("Before 4 is {B}."), a="3"),
        dict(stars=1, wide=True, prompt="Count the cubes. Write the numbers.", svg=TOW(4, 3, 2, 1), work=fr("4, 3, {B}, {B}"), a="2, 1"),
        dict(stars=2, wide=True, prompt="Write the missing numbers.", svg=TRK([9, 8, None, 6, None, None]), a="7, 5, 4"),
        dict(stars=2, prompt="What comes before 9? Circle it.", work=choices([10, 8, 7]), a="8"),
        dict(stars=2, wide=True, prompt="Count back from 7 to 3.", svg=TRK([7, None, None, None, 3]), a="6, 5, 4"),
        dict(stars=3, prompt="Tiny says: “Before 1 is 0.” Circle True or False.", svg=TRK([0, 1, 2], ring=(1,)), work=TF, a="True"),
        dict(stars=3, wide=True, prompt="Count back from 10 to 0.", svg=TRK([10, None, 8, None, 6, None, 4, None, 2, None, 0], cell=54),
             a="9, 7, 5, 3, 1"),
    ],
    exit=[
        dict(wide=True, prompt="Count back from 5. Write the numbers.", svg=TRK([5, None, None, None, None, None]), a="4, 3, 2, 1, 0"),
        dict(wide=True, prompt="What comes before 8?", work=fr("Before 8 is {B}."), a="7"),
    ],
)
L["student_intro"] = "In this lesson we will count backwards. We count down 1 each time, all the way to 0."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 8 · Count backwards within 10"
L["guide_url"] = "https://drive.google.com/file/d/1ERDzh5NpxqYidJVFpV7kughn7gKPhIjt/view"
L["guide"] = guide(
    one="Counting backwards says the numbers in reverse, 1 less each time, down to 0: “The number that comes before ___ is ___.”",
    dnm="go all the way to 0: before 1 is 0. The number before is 1 less, so the tower is 1 cube shorter.",
    model="Shrinking cube towers (take 1 off each time) beside a 0 to 10 number track.",
    avoid="The − sign and the word subtract (later). Stopping at 1.",
    strands=["counting (fluency)", "shape (last month)", "count in 5s (last week)", "counting (last term)"],
    checks=["After 8 is 9.", "Count 6 cubes.", "1, 2, 3, 4, 5."],
    gate="if children cannot count forwards to 10, stay there. Point along the track together first.",
    vocab=[("backwards", "counting down: 5, 4, 3"), ("before", "the number just in front: before 5 is 4"), ("zero", "none left: 0")],
    words=["“Count back with me from 10.”", "“What comes before ___?”", "“What comes after 1 when we count back?”", "“How do you know?”"],
    routine="Point to the number, step back 1, say it; take 1 cube off the tower; say the stem.",
    route=["Chant back from 10 with towers: take 1 cube off each time.", "Count back on a number track.", "Find the number before: before 3, before 7.",
           "Say the stem: “The number that comes before ___ is ___.”", "Go to 0: before 1 is 0.", "Then count back from any number."],
    ido_watch=["<b>Stops at 1:</b> “Is there a cube left? None left is 0.”", "<b>Says the number after:</b> “Before means 1 step back.”"],
    talk="Partner A builds a tower. Partner B takes 1 cube off and says the new number. Swap.",
    wedo_watch=["<b>Skips a number:</b> “Touch each box as you say it.”", "<b>Says Tiny is right:</b> “Count back with me: 6, 5, ...?”"],
    stuck="Build the tower with real cubes. Take 1 off and count again.",
    indep="Check every child's first ★ problem within 2 minutes. Cubes and number tracks on every table. Read each question aloud.",
    skip="Protect: count back from 5 and from 10 to 0. Leave count back from 10 to 0 with gaps (★★★) until the chant is secure.",
    exits=["5, 4, 3, 2, 1, 0: ends at 0.", "Before 8 is 7."],
    show="Show 3, 2, 1, ___. “What comes next when we count back?” (0.)",
    stems="“The number that comes before ___ is ___.” “I count back: ___, ___, ___.”",
    support="Cubes, a 0 to 10 number track, ten frames.",
)
finish_warm(L, WARM4, "Touch each counter; trace the triangle; count in 5s on fingers; touch each apple.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: backwards, before and zero.",
                      point="Each tower is 1 cube shorter, so each number is 1 less: 5, 4, 3, 2, 1. When no cubes are left we say 0.",
                      ell="Take 1 cube off and say the number. Students echo. Point down for “backwards”.",
                      student="“5, 4, 3, 2, 1, 0.” Choral, partner, alone.",
                      tier2="Each child has a tower of 5 cubes. Take 1 off at a time and say the number.",
                      watch="Children who count up. Response: “The tower gets shorter. The numbers get smaller.”")

attach(L, {
    "prereq": [
        N("In this problem we count on.", "After 8 is 9.", ["Read 6, 7, 8.", "Say the next number: 9."], "Frame: “After 8 is 9.”",
          "Point along a number track.", "Writing 10. Response: “Say 6, 7, 8 and 1 more.”", tools=[NT(1, 10)]),
        N("In this problem we count cubes.", "Touch each cube once: 6.", ["Touch the bottom cube.", "Count up to the top."], "Frame: “There are 6 cubes.”",
          "Build the tower with real cubes.", "Counting a cube twice. Response: “Touch each cube once.”", tools=[{"k": "cube", "n": 6}]),
        N("In this problem we find a missing number.", "3 then 4 then 5.", ["Say 1, 2, 3.", "The next is 4."], "Frame: “After 3 comes 4.”",
          "Count on fingers.", "Writing 6. Response: “What comes after 3?”", tools=[NT(1, 5)]),
    ],
    "ido": [
        N("In this problem we count back with towers.", "Each tower has 1 cube less, so we say 1 less: 5, 4, 3, 2, 1.",
          ["Point to the first tower: 5.", "Next tower: 1 less.", "Write 2 and 1."], "Frame: “5, 4, 3, 2, 1.”", "Take real cubes off a tower of 5.",
          "Writing 4, 5 (counting up). Response: “The towers get shorter.”", say="“1 cube less. What number now?”", tools=[NT(5, 1)]),
        N("In this problem we find the number before.", "Before 7 is 1 step back on the track: 6.", ["Find 7.", "Step back 1.", "Say 6."],
          "Frame: “The number that comes before 7 is 6.”", "Hop a finger back 1 box.", "Writing 8. Response: “Before is 1 step back.”", tools=[NT(1, 10)]),
        N("In this problem we count back to 0.", "3, 2, 1 and then 0: none left.", ["Say 3.", "2, 1.", "Then 0."], "Frame: “3, 2, 1, 0.”",
          "Take 3 cubes off 1 at a time.", "Stopping at 1. Response: “Any cubes left? 0.”", tools=[NT(3, 0)]),
    ],
    "wedo": [
        N("In this problem we count back from 10.", "10, 9, 8, then 7, 6, 5.", ["Read 10, 9, 8.", "Keep going: 7, 6, 5."], "Frame: “10, 9, 8, 7, 6, 5.”",
          "Count back on fingers: put 1 down each time.", "Writing 7, 8, 9. Response: “Back means smaller.”", tools=[NT(10, 0)]),
        N("In this problem we count counters.", "4, then 3, then 2: 1 counter less each time.", ["Count each frame.", "Write 4, 3, 2."], "Frame: “4, 3, 2.”",
          "Put real counters on ten frames.", "Writing 2, 3, 4. Response: “Start at the left.”", tools=[{"k": "tenframe", "count": 4}]),
        N("In this problem we check Tiny.", "After 5 comes 4, but Tiny said 3. Tiny missed 4.", ["Count back: 6, 5, 4.", "Tiny said 3.", "Circle False."],
          "Frame: “Tiny missed 4.”", "Touch each box and say it.", "Circling True. Response: “Count back with me.”", tools=[NT(6, 2)]),
    ],
    "youdo": [
        N("In this problem we fill a track.", "5, 4, 3, 2, 1.", ["Say 5, 4.", "Write 3.", "Say 2, write 1."], "Frame: “5, 4, 3, 2, 1.”", "Point to each box.",
          "Writing 6. Response: “Back is smaller.”", tell="“Say each number aloud.”", tools=[NT(5, 1)]),
        N("In this problem we find the number before.", "1 step back from 4 is 3.", ["Find 4.", "Step back 1: 3."], "Frame: “Before 4 is 3.”",
          "Hop a finger back.", "Writing 5. Response: “Before is back.”", tell="“Step back 1 box.”", tools=[NT(1, 5)]),
        N("In this problem we count towers.", "4, 3, then 2, 1: 1 cube less each time.", ["Count each tower.", "Write 2 and 1."], "Frame: “4, 3, 2, 1.”",
          "Build the towers with cubes.", "Counting every cube in all towers. Response: “Count 1 tower at a time.”", tell="“Each tower is 1 less.”"),
        N("In this problem we fill a track from 9.", "9, 8, 7, 6, 5, 4.", ["Say 9, 8.", "Write 7.", "Say 6, write 5, 4."], "Frame: “9, 8, 7, 6, 5, 4.”",
          "Count back on fingers.", "Writing 7, 8. Response: “Count back.”", tell="“Say the numbers you know too.”", tools=[NT(9, 4)]),
        N("In this problem we circle the number before.", "1 less than 9 is 8.", ["Count back from 10: 10, 9, 8.", "Circle 8."], "Frame: “Before 9 is 8.”",
          "Use the number track.", "Circling 10. Response: “10 comes after 9.”", tell="“Before is 1 less.”", tools=[NT(1, 10)]),
        N("In this problem we count back from 7.", "7, 6, 5, 4, 3.", ["Say 7.", "Write 6, 5, 4.", "Check: then 3."], "Frame: “7, 6, 5, 4, 3.”",
          "Count back on fingers.", "Writing 8. Response: “Back is smaller.”", tell="“End at 3.”", tools=[NT(7, 3)]),
        N("In this problem we check Tiny.", "Count back: 2, 1, 0. Before 1 is 0. True.", ["Say 2, 1, 0.", "Circle True."], "Frame: “Before 1 is 0.”",
          "Take the last cube off a tower.", "Circling False. Response: “No cubes left is 0.”", tell="“0 means none left.”", reveals="Knows 0 is before 1."),
        N("In this problem we count back from 10 to 0.", "10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0.", ["Say each number.", "Write the missing ones."],
          "Frame: “10, 9, 8 ... 1, 0.”", "Count back on fingers: 10 fingers up.", "Skipping a box. Response: “Touch each box.”",
          tell="“Write in every empty box.”", reveals="Full count back to 0."),
    ],
    "exit": [
        N("In this problem we count back from 5.", "5, 4, 3, 2, 1, 0.", ["Say each number.", "End at 0."], "Read the question aloud.", "Read aloud; no prompting.",
          "Stopping at 1. Note it.", reveals="Full count back to 0."),
        N("In this problem we find the number before.", "Before 8 is 7.", ["Step back 1."], "Read the question aloud.", "Read aloud.",
          "Writing 9. Note it.", reveals="Knows the number before."),
    ],
})
