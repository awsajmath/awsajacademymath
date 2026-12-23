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


def train(n, s=46):
    """n cubes joined in a row (a cube train), big enough to count in a landscape cell."""
    import svg
    b = "".join(f'<rect x="{4 + i * s}" y="4" width="{s}" height="{s}" fill="#3a9a4a" stroke="#222" stroke-width="2"/>' for i in range(n))
    return nc(svg._svg(8 + n * s, s + 8, b))

WARM4 = [
    Wm(wq("Count the counters.", nc(tfn(8, cell=52)), "{B}"), "8", "Count the counters.", "Counting", "fluency"),
    Wm(wq("Circle the triangle.", wshapes("circle", "tri", "square")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last month"),
    Wm(wq("Count in 5s. What comes next?", TRK([5, 10, 15, None], cell=90)), "20", "5, 10, 15, ___", "Count in 5s", "last week"),
    Wm(wq("3 counters and 2 more. How many?", nc(tfn(3, add=2, cell=44, frames=1)), "{B}"), "5", "3 counters and 2 more. How many?", "Addition", "last term"),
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
        dict(q=wq("Count the cubes.", train(6), "{B}"), a="6", slide="Count the cubes."),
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
        dict(prompt="Majid counts back: 6, 5, 3, 2. Is Majid right? Circle True or False.", svg=TRK([6, 5, 3, 2]), work=TF,
             a="False. Majid missed 4."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the missing numbers.", svg=TRK([5, 4, None, 2, None]), a="3, 1"),
        dict(stars=1, prompt="What comes before 4?", svg=TRK([2, 3, 4, 5], ring=(4,)), work=fr("Before 4 is {B}."), a="3"),
        dict(stars=1, wide=True, prompt="Count the cubes. Write the numbers.", svg=TOW(4, 3, 2, 1), work=fr("4, 3, {B}, {B}"), a="2, 1"),
        dict(stars=2, wide=True, prompt="Write the missing numbers.", svg=TRK([9, 8, None, 6, None, None]), a="7, 5, 4"),
        dict(stars=2, prompt="What comes before 9? Circle it.", work=choices([10, 8, 7]), a="8"),
        dict(stars=2, wide=True, prompt="Count back from 7 to 3.", svg=TRK([7, None, None, None, 3]), a="6, 5, 4"),
        dict(stars=3, prompt="Joud says: “Before 1 is 0.” Circle True or False.", svg=TRK([0, 1, 2], ring=(1,)), work=TF, a="True"),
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
    strands=["counting (fluency)", "shape (last month)", "count in 5s (last week)", "addition (last term)"],
    checks=["After 8 is 9.", "Count 6 cubes.", "1, 2, 3, 4, 5."],
    gate="if children cannot count forwards to 10, stay there. Point along the track together first.",
    vocab=[("backwards", "counting down: 5, 4, 3"), ("before", "the number just in front: before 5 is 4"), ("zero", "none left: 0")],
    words=["“Count back with me from 10.”", "“What comes before ___?”", "“What comes after 1 when we count back?”", "“How do you know?”"],
    routine="Point to the number, step back 1, say it; take 1 cube off the tower; say the stem.",
    route=["Chant back from 10 with towers: take 1 cube off each time.", "Count back on a number track.", "Find the number before: before 3, before 7.",
           "Say the stem: “The number that comes before ___ is ___.”", "Go to 0: before 1 is 0.", "Then count back from any number."],
    ido_watch=["<b>Stops at 1:</b> “Is there a cube left? None left is 0.”", "<b>Says the number after:</b> “Before means 1 step back.”"],
    talk="Partner A builds a tower. Partner B takes 1 cube off and says the new number. Swap.",
    wedo_watch=["<b>Skips a number:</b> “Touch each box as you say it.”", "<b>Says Majid is right:</b> “Count back with me: 6, 5, ...?”"],
    stuck="Build the tower with real cubes. Take 1 off and count again.",
    indep="Check every child's first ★ problem within 2 minutes. Cubes and number tracks on every table. Read each question aloud.",
    skip="Protect: count back from 5 and from 10 to 0. Leave count back from 10 to 0 with gaps (★★★) until the chant is secure.",
    exits=["5, 4, 3, 2, 1, 0: ends at 0.", "Before 8 is 7."],
    show="Show 3, 2, 1, ___. “What comes next when we count back?” (0.)",
    stems="“The number that comes before ___ is ___.” “I count back: ___, ___, ___.”",
    support="Cubes, a 0 to 10 number track, ten frames.",
)
finish_warm(L, WARM4, "Touch each counter; trace the triangle; count in 5s on fingers; count on 2 from 3 with counters.")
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
        N("In this problem we count cubes.", "Touch each cube once: 6.", ["Touch the first cube.", "Count along to the last."], "Frame: “There are 6 cubes.”",
          "Build the tower with real cubes.", "Counting a cube twice. Response: “Touch each cube once.”", tools=[{"k": "cube", "n": 6}]),
        N("In this problem we find a missing number.", "3 then 4 then 5.", ["Say 1, 2, 3.", "The next is 4."], "Frame: “After 3 comes 4.”",
          "Count on fingers.", "Writing 6. Response: “What comes after 3?”", tools=[NT(1, 5)]),
    ],
    "ido": [
        N("In this problem we count back with towers.", "Each tower has 1 cube less, so we say 1 less: 5, 4, 3, 2, 1.",
          ["Point to the first tower: 5.", "Next tower: 1 less.", "Write 2 and 1."], "Frame: “5, 4, 3, 2, 1.”", "Take real cubes off a tower of 5.",
          "Writing 4, 5 (counting up). Response: “The towers get shorter.”", say="“1 cube less. What number now?”", tools=[NT(5, 1)]),
        N("In this problem we find the number before.", "Before 7 is 1 step back on the track: 6.", ["Find 7.", "Step back 1.", "Say 6."],
          "Frame: “The number that comes before 7 is 6.”", "Jump a finger back 1 box.", "Writing 8. Response: “Before is 1 step back.”", tools=[NT(1, 10)]),
        N("In this problem we count back to 0.", "3, 2, 1 and then 0: none left.", ["Say 3.", "2, 1.", "Then 0."], "Frame: “3, 2, 1, 0.”",
          "Take 3 cubes off 1 at a time.", "Stopping at 1. Response: “Any cubes left? 0.”", tools=[NT(3, 0)]),
    ],
    "wedo": [
        N("In this problem we count back from 10.", "10, 9, 8, then 7, 6, 5.", ["Read 10, 9, 8.", "Keep going: 7, 6, 5."], "Frame: “10, 9, 8, 7, 6, 5.”",
          "Count back on fingers: put 1 down each time.", "Writing 7, 8, 9. Response: “Back means smaller.”", tools=[NT(10, 0)]),
        N("In this problem we count counters.", "4, then 3, then 2: 1 counter less each time.", ["Count each frame.", "Write 4, 3, 2."], "Frame: “4, 3, 2.”",
          "Put real counters on ten frames.", "Writing 2, 3, 4. Response: “Start at the left.”", tools=[{"k": "tenframe", "count": 4}]),
        N("In this problem we check Majid.", "After 5 comes 4, but Majid said 3. Majid missed 4.", ["Count back: 6, 5, 4.", "Majid said 3.", "Circle False."],
          "Frame: “Majid missed 4.”", "Touch each box and say it.", "Circling True. Response: “Count back with me.”", tools=[NT(6, 2)]),
    ],
    "youdo": [
        N("In this problem we fill a track.", "5, 4, 3, 2, 1.", ["Say 5, 4.", "Write 3.", "Say 2, write 1."], "Frame: “5, 4, 3, 2, 1.”", "Point to each box.",
          "Writing 6. Response: “Back is smaller.”", tell="“Say each number aloud.”", tools=[NT(5, 1)]),
        N("In this problem we find the number before.", "1 step back from 4 is 3.", ["Find 4.", "Step back 1: 3."], "Frame: “Before 4 is 3.”",
          "Jump a finger back.", "Writing 5. Response: “Before is back.”", tell="“Step back 1 box.”", tools=[NT(1, 5)]),
        N("In this problem we count towers.", "4, 3, then 2, 1: 1 cube less each time.", ["Count each tower.", "Write 2 and 1."], "Frame: “4, 3, 2, 1.”",
          "Build the towers with cubes.", "Counting every cube in all towers. Response: “Count 1 tower at a time.”", tell="“Each tower is 1 less.”", tools=[NT(4, 1)]),
        N("In this problem we fill a track from 9.", "9, 8, 7, 6, 5, 4.", ["Say 9, 8.", "Write 7.", "Say 6, write 5, 4."], "Frame: “9, 8, 7, 6, 5, 4.”",
          "Count back on fingers.", "Writing 7, 8. Response: “Count back.”", tell="“Say the numbers you know too.”", tools=[NT(9, 4)]),
        N("In this problem we circle the number before.", "1 less than 9 is 8.", ["Count back from 10: 10, 9, 8.", "Circle 8."], "Frame: “Before 9 is 8.”",
          "Use the number track.", "Circling 10. Response: “10 comes after 9.”", tell="“Before is 1 less.”", tools=[NT(1, 10)]),
        N("In this problem we count back from 7.", "7, 6, 5, 4, 3.", ["Say 7.", "Write 6, 5, 4.", "Check: then 3."], "Frame: “7, 6, 5, 4, 3.”",
          "Count back on fingers.", "Writing 8. Response: “Back is smaller.”", tell="“End at 3.”", tools=[NT(7, 3)]),
        N("In this problem we check Joud.", "Count back: 2, 1, 0. Before 1 is 0. True.", ["Say 2, 1, 0.", "Circle True."], "Frame: “Before 1 is 0.”",
          "Take the last cube off a tower.", "Circling False. Response: “No cubes left is 0.”", tell="“0 means none left.”", reveals="Knows 0 is before 1.", tools=[NT(0, 2)]),
        N("In this problem we count back from 10 to 0.", "10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0.", ["Say each number.", "Write the missing ones."],
          "Frame: “10, 9, 8 ... 1, 0.”", "Count back on fingers: 10 fingers up.", "Skipping a box. Response: “Touch each box.”",
          tell="“Write in every empty box.”", reveals="Full count back to 0.", tools=[NT(10, 0, hide=[9, 7, 5, 3, 1])]),
    ],
    "exit": [
        N("In this problem we count back from 5.", "5, 4, 3, 2, 1, 0.", ["Say each number.", "End at 0."], "Read the question aloud.", "Read aloud; no prompting.",
          "Stopping at 1. Note it.", reveals="Full count back to 0."),
        N("In this problem we find the number before.", "Before 8 is 7.", ["Step back 1."], "Read the question aloud.", "Read aloud.",
          "Writing 9. Note it.", reveals="Knows the number before."),
    ],
})

# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    """one support card; ptools (optional) replaces the problem's own tools with pre-loaded ones."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            c = dict(c)
            if "_ptools" in c: kw["tools"] = c.pop("_ptools")
            kw["support"] = c
            p["guide"] = gd(**kw)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


FING = lambda n: {"k": "fingers", "n": n}
add_support(L, {
    "prereq": [
        S(["Stand on 6 on a floor number track.", "Step and say 7, 8.", "One more step: 9."], ["Draw 4 boxes: 6, 7, 8, empty.", "Say each one.", "Write 9."],
          "“After 8 comes 9. It is 1 more.”", [NT(5, 10, marker=8)], ptools=[NT(5, 10, hide=[9], marker=8)]),
        S(["Make a train of 6 cubes.", "Touch each cube once and count.", "Say: “6 cubes.”"], ["Draw 6 squares in a row.", "Write 1 to 6 in them.", "The last number is 6."],
          "“The last number tells how many.”", [{"k": "counters", "n": 6, "rows": 6}], ptools=[{"k": "counters", "n": 6, "rows": 6}]),
        S(["Lay number cards 1, 2, 3, 5 in a row with a gap.", "Count 1, 2, 3 and point to the gap.", "Put the 4 card in."],
          ["Draw the track 1 to 5.", "Count along with a finger.", "Write 4 in the gap."], "“After 3 comes 4.”",
          [{"k": "numcards", "from": 1, "to": 5, "hide": [4]}], ptools=[NT(1, 5, hide=[4])]),
    ],
    "ido": [
        S(["Build a tower of 5 cubes.", "Take 1 off and say the number: 4, 3, 2, 1.", "Write 2 and 1."],
          ["Draw towers of 5, 4, 3 cubes.", "Draw the next 2 towers, 1 cube shorter each.", "Write 2 and 1 under them."],
          "“1 cube less each time, so the number is 1 less.”", [NT(5, 0, marker=5), FING(5)], ptools=[NT(5, 0, hide=[2, 1], marker=5)]),
        S(["Stand on 7 on a floor number track.", "Take 1 step back.", "Say where you are: 6."], ["Draw a track 5 to 8.", "Ring 7.", "Draw an arrow 1 box back: 6."],
          "“Before is 1 step back, 1 less.”", [NT(1, 10, marker=7)], ptools=[NT(1, 10, marker=7)]),
        S(["Build a tower of 3.", "Take off 1 at a time: 2, 1.", "None left: say “0”."], ["Draw 3 dots.", "Cross one out each time: 2, 1, 0.", "Write 0 when none are left."],
          "“None left is 0. Do not stop at 1.”", [NT(3, 0, marker=3), FING(3)], ptools=[NT(3, 0, hide=[2, 1, 0], marker=3)]),
    ],
    "wedo": [
        S(["Hold up 10 fingers.", "Put 1 down each time: 9, 8, 7, 6, 5.", "Write 7, 6, 5."], ["Draw the track 10 to 5.", "Point back along it.", "Write 7, 6, 5."],
          "“Back means 1 less each time.”", [NT(10, 0, marker=10), FING(10)], ptools=[NT(10, 5, hide=[7, 6, 5], marker=10)]),
        S(["Put 4 counters on a ten frame.", "Take 1 off: 3. Take 1 off: 2.", "Write 4, 3, 2."], ["Draw 4 dots.", "Cross 1 out: 3. Cross 1 out: 2.", "Write the numbers."],
          "“1 counter less: 1 less.”", [{"k": "tenframe", "count": 4, "frames": 1}], ptools=[{"k": "tenframe", "count": 4, "frames": 1}]),
        S(["Lay cards 6, 5, 3, 2.", "Count back: 6, 5, then 4.", "Card 4 is missing: False."], ["Draw the track 6 to 2.", "Count back and write each number.", "Ring the missing 4."],
          "“After 5 comes 4 when we count back.”", [NT(6, 2, marker=6)], ptools=[NT(6, 2, marker=6)]),
    ],
    "youdo": [
        S(["Build a tower of 5.", "Take off 1 at a time and say 4, 3, 2, 1.", "Write 3 and 1."], ["Draw the track 5 to 1.", "Point and say each number.", "Write 3 and 1 in the gaps."],
          "“Each number is 1 less.”", [NT(5, 1, marker=5), FING(5)], ptools=[NT(5, 1, hide=[3, 1], marker=5)]),
        S(["Stand on 4 on a floor track.", "Step back 1.", "Say: 3."], ["Draw a track 2 to 5.", "Ring 4.", "Draw an arrow back 1 box: 3."],
          "“Before 4 is 1 step back: 3.”", [NT(1, 5, marker=4)], ptools=[NT(1, 5, marker=4)]),
        S(["Build a tower of 4.", "Take 1 off: 3. Take 1 off: 2. Take 1 off: 1.", "Write 2 and 1."], ["Draw towers 4 and 3.", "Draw the next 2 towers, 1 shorter each.", "Write 2 and 1."],
          "“The tower gets 1 shorter, so the number is 1 less.”", [NT(4, 1, marker=4), FING(4)], ptools=[NT(4, 0, hide=[2, 1], marker=4)]),
        S(["Hold up 9 fingers.", "Put 1 down each time: 8, 7, 6, 5, 4.", "Write 7, 5, 4."], ["Draw the track 9 to 4.", "Say each number.", "Write the missing ones."],
          "“Say the numbers you can see too.”", [NT(9, 4, marker=9), FING(9)], ptools=[NT(9, 4, hide=[7, 5, 4], marker=9)]),
        S(["Stand on 9 on a floor track.", "Step back 1: 8.", "Circle 8."], ["Draw a track 7 to 10.", "Ring 9 and step back 1.", "Circle 8."],
          "“Before 9 is 8. 10 comes after.”", [NT(1, 10, marker=9)], ptools=[NT(1, 10, marker=9)]),
        S(["Hold up 7 fingers.", "Put 1 down each time: 6, 5, 4, 3.", "Write 6, 5, 4."], ["Draw the track 7 to 3.", "Point back and say each.", "Write 6, 5, 4."],
          "“Stop when you get to 3.”", [NT(7, 3, marker=7), FING(7)], ptools=[NT(7, 3, hide=[6, 5, 4], marker=7)]),
        S(["Build a tower of 2.", "Take 1 off: 1. Take the last off: 0.", "Before 1 is 0: True."], ["Draw 2 dots.", "Cross out 1: 1. Cross out 1: 0.", "Circle True."],
          "“No cubes left is 0. 0 comes before 1.”", [NT(0, 2, marker=1), FING(2)], ptools=[NT(0, 2, marker=1)]),
        S(["Hold up 10 fingers.", "Put 1 down each time, saying each number.", "Stop at 0: no fingers up."], ["Draw the track 10 to 0.", "Say each number as you point.", "Write 9, 7, 5, 3, 1."],
          "“Every box gets 1 number less, all the way to 0.”", [NT(10, 0, marker=10), FING(10)]),
    ],
    "exit": [
        S(["Hold up 5 fingers.", "Put 1 down each time: 4, 3, 2, 1, 0.", "(Reteach after the exit ticket.)"], ["Draw the track 5 to 0.", "Write 4, 3, 2, 1, 0."],
          "“Keep going to 0.”", [NT(5, 0, marker=5), FING(5)], ptools=[NT(5, 0, hide=[4, 3, 2, 1, 0], marker=5)]),
        S(["Stand on 8 on a floor track.", "Step back 1: 7.", "(Reteach after the exit ticket.)"], ["Draw a track 6 to 9.", "Ring 8, step back 1: 7."],
          "“Before 8 is 7.”", [NT(1, 10, marker=8)], ptools=[NT(1, 10, marker=8)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count counters.", ["Touch each counter once.", "Say one number for each.", "Write 8."],
       "Each counter gets one number. The last number tells how many.", "Frame: “There are ___ counters.”", "Count the full top row as 5, then 6, 7, 8.",
       "Counting a counter twice. Response: “Touch each one once.”", [{"k": "tenframe", "count": 8, "frames": 1}],
       S(["Put 8 counters on a ten frame.", "Touch and count each one.", "Say: “8.”"], ["Draw a ten frame with 8 dots.", "5 on top and 3 more: 8."],
         "“A full row is 5. 5 and 3 more is 8.”", [{"k": "tenframe", "count": 8, "frames": 1}])),
    WG("In this box we find the triangle.", ["Look at the 3 shapes.", "Count the sides.", "Circle the shape with 3 sides."],
       "A triangle has 3 straight sides and 3 corners.", "Frame: “It is a triangle. It has 3 sides.”", "Trace each shape with a finger.",
       "Circling the square. Response: “Count the sides.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}],
       S(["Hold a circle, a triangle and a square block.", "Run a finger along each side and count.", "Hold up the one with 3 sides."],
         ["Draw the 3 shapes.", "Put a dot on each corner.", "The one with 3 dots is the triangle."], "“3 sides, 3 corners: a triangle.”",
         [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    WG("In this box we count in 5s.", ["Read 5, 10, 15.", "Say the next 5s number: 20.", "Write 20."],
       "Counting in 5s adds one hand of 5 each time.", "Frame: “5, 10, 15, ___.”", "Show one hand of 5 fingers for each number.",
       "Writing 16. Response: “We jump 5, not 1.”", [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "marks": [{"at": 20, "show": "?"}]}],
       S(["Hold up 1 hand: 5. 2 hands: 10.", "A partner adds 1 hand: 15. Another: 20.", "Say each total."], ["Draw 4 hands (or 4 rows of 5 dots).", "Write 5, 10, 15, 20 under them."],
         "“Each hand is 5 more.”", [{"k": "hundred", "end": 20, "multiples": 5}])),
    WG("In this box we add 2 more to 3.", ["Count the red: 3.", "Count on the 2 more: 4, 5.", "Write 5."],
       "Adding 2 more makes the group bigger: we count on from 3.", "Frame: “3 and 2 more is ___.”", "Use real counters.",
       "Writing 4. Response: “Count on 2: 4, 5.”", [{"k": "tenframe", "count": 5, "frames": 1}],
       S(["Put 3 red and 2 yellow counters in a ten frame.", "Touch 3. Count on: 4, 5."], ["Draw 3 dots and 2 dots.", "Count on from 3: 5."],
         "“3 and 2 more make 5.”", [{"k": "tenframe", "count": 5, "frames": 1}, FING(5)])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "frames": 1}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "marks": [{"at": 20, "show": "?"}]}, {"k": "numbertrack", "from": 0, "to": 20}, {"k": "tenframe", "count": 20, "frames": 2}],
        [{"k": "tenframe", "count": 5, "frames": 1}, {"k": "dotcards", "n": 5, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 5}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [9], "marker": 8}, {"k": "numberline", "from": 5, "to": 10, "labels": "all", "marks": [{"at": 9, "show": "?", "answer": 9}]}, {"k": "cube", "towers": [5, 6, 7, 8, 9, 10]}],
        [{"k": "counters", "n": 6, "rows": 6}, {"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 6}],
        [{"k": "numbertrack", "from": 1, "to": 5, "hide": [4]}, {"k": "numberline", "from": 1, "to": 5, "labels": "all", "marks": [{"at": 4, "show": "?", "answer": 4}]}, {"k": "cube", "towers": [1, 2, 3, 4, 5]}],
    ],
    "ido": [
        [{"k": "numbertrack", "from": 5, "to": 0, "hide": [2, 1], "marker": 5}, {"k": "numberline", "from": 0, "to": 5, "labels": "all", "marks": [{"at": 2, "show": "?", "answer": 2}, {"at": 1, "show": "?", "answer": 1}]}, {"k": "numcards", "from": 0, "to": 5, "hide": [2, 1]}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 7}, {"k": "numberline", "from": 1, "to": 10, "labels": "all", "marks": [7]}, {"k": "numcards", "from": 1, "to": 10}],
        [{"k": "numbertrack", "from": 3, "to": 0, "hide": [2, 1, 0], "marker": 3}, {"k": "numberline", "from": 0, "to": 3, "labels": "all", "marks": [{"at": 2, "show": "?", "answer": 2}, {"at": 1, "show": "?", "answer": 1}, {"at": 0, "show": "?", "answer": 0}]}, {"k": "numcards", "from": 0, "to": 3, "hide": [2, 1, 0]}],
    ],
    "wedo": [
        [{"k": "numbertrack", "from": 10, "to": 5, "hide": [7, 6, 5], "marker": 10}, {"k": "numberline", "from": 5, "to": 10, "labels": "all", "marks": [{"at": 7, "show": "?", "answer": 7}, {"at": 6, "show": "?", "answer": 6}, {"at": 5, "show": "?", "answer": 5}]}, {"k": "cube", "towers": [5, 6, 7, 8, 9, 10]}],
        [{"k": "tenframe", "count": 4, "frames": 1}, {"k": "dotcards", "n": 4, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 4}],
        [{"k": "numbertrack", "from": 6, "to": 2, "marker": 6}, {"k": "numberline", "from": 2, "to": 6, "labels": "all", "marks": [6]}, {"k": "cube", "towers": [2, 3, 4, 5, 6]}],
    ],
    "youdo": [
        [{"k": "numbertrack", "from": 5, "to": 1, "hide": [3, 1], "marker": 5}, {"k": "numberline", "from": 1, "to": 5, "labels": "all", "marks": [{"at": 3, "show": "?", "answer": 3}, {"at": 1, "show": "?", "answer": 1}]}, {"k": "cube", "towers": [1, 2, 3, 4, 5]}],
        [{"k": "numbertrack", "from": 1, "to": 5, "marker": 4}, {"k": "numberline", "from": 1, "to": 5, "labels": "all", "marks": [4]}, {"k": "cube", "towers": [1, 2, 3, 4, 5]}],
        [{"k": "numbertrack", "from": 4, "to": 0, "hide": [2, 1], "marker": 4}, {"k": "numberline", "from": 0, "to": 4, "labels": "all", "marks": [{"at": 2, "show": "?", "answer": 2}, {"at": 1, "show": "?", "answer": 1}]}, {"k": "numcards", "from": 0, "to": 4, "hide": [2, 1]}],
        [{"k": "numbertrack", "from": 9, "to": 4, "hide": [7, 5, 4], "marker": 9}, {"k": "numberline", "from": 4, "to": 9, "labels": "all", "marks": [{"at": 7, "show": "?", "answer": 7}, {"at": 5, "show": "?", "answer": 5}, {"at": 4, "show": "?", "answer": 4}]}, {"k": "cube", "towers": [4, 5, 6, 7, 8, 9]}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 9}, {"k": "numberline", "from": 1, "to": 10, "labels": "all", "marks": [9]}, {"k": "numcards", "from": 1, "to": 10}],
        [{"k": "numbertrack", "from": 7, "to": 3, "hide": [6, 5, 4], "marker": 7}, {"k": "numberline", "from": 3, "to": 7, "labels": "all", "marks": [{"at": 6, "show": "?", "answer": 6}, {"at": 5, "show": "?", "answer": 5}, {"at": 4, "show": "?", "answer": 4}]}, {"k": "cube", "towers": [3, 4, 5, 6, 7]}],
        [{"k": "numbertrack", "from": 0, "to": 2, "marker": 1}, {"k": "numberline", "from": 0, "to": 2, "labels": "all", "marks": [1]}, {"k": "numcards", "from": 0, "to": 2}],
        [{"k": "numbertrack", "from": 10, "to": 0, "hide": [9, 7, 5, 3, 1]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [{"at": 9, "show": "?", "answer": 9}, {"at": 7, "show": "?", "answer": 7}, {"at": 5, "show": "?", "answer": 5}, {"at": 3, "show": "?", "answer": 3}, {"at": 1, "show": "?", "answer": 1}]}, {"k": "numcards", "from": 0, "to": 10, "hide": [9, 7, 5, 3, 1]}],
    ],
    "exit": [
        [{"k": "numbertrack", "from": 5, "to": 0, "hide": [4, 3, 2, 1, 0], "marker": 5}, {"k": "numberline", "from": 0, "to": 5, "labels": "all", "marks": [{"at": 4, "show": "?", "answer": 4}, {"at": 3, "show": "?", "answer": 3}, {"at": 2, "show": "?", "answer": 2}, {"at": 1, "show": "?", "answer": 1}, {"at": 0, "show": "?", "answer": 0}]}, {"k": "numcards", "from": 0, "to": 5, "hide": [4, 3, 2, 1, 0]}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 8}, {"k": "numberline", "from": 1, "to": 10, "labels": "all", "marks": [8]}, {"k": "numcards", "from": 1, "to": 10}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 8, "frames": 1}),
        ({"k": "fingers", "n": 3}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}),
        ({"k": "fingers", "n": 1}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "tenframe", "count": 3, "count2": 2}, {"k": "dotcards", "n": 3, "layout": "line", "parts": [3, 2]}),
    ],
    "prereq": [
        ({"k": "numbertrack", "from": 5, "to": 10, "hide": [9], "marker": 8}, {"k": "numberline", "from": 5, "to": 10, "labels": "all", "marks": [{"at": 9, "show": "?", "answer": 9}]}),
        ({"k": "cube", "n": 6}, {"k": "counters", "n": 6, "rows": 6}),
        ({"k": "numcards", "from": 1, "to": 5, "hide": [4]}, {"k": "numbertrack", "from": 1, "to": 5}),
    ],
    "ido": [
        ({"k": "cube", "n": 5}, {"k": "cube", "towers": [5, 4, 3]}),
        ({"k": "numbertrack", "from": 1, "to": 10, "marker": 7}, {"k": "numbertrack", "from": 5, "to": 8, "marker": 7}),
        ({"k": "cube", "n": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
    ],
    "wedo": [
        ({"k": "fingers", "n": 10}, {"k": "numbertrack", "from": 10, "to": 5}),
        ({"k": "tenframe", "count": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "numcards", "from": 1, "to": 7}, {"k": "numbertrack", "from": 6, "to": 2}),
    ],
    "youdo": [
        ({"k": "cube", "n": 5}, {"k": "numbertrack", "from": 5, "to": 1}),
        ({"k": "numbertrack", "from": 1, "to": 5, "marker": 4}, {"k": "numbertrack", "from": 2, "to": 5, "marker": 4}),
        ({"k": "cube", "n": 4}, {"k": "cube", "towers": [4, 3]}),
        ({"k": "fingers", "n": 9}, {"k": "numbertrack", "from": 9, "to": 4}),
        ({"k": "numbertrack", "from": 1, "to": 10, "marker": 9}, {"k": "numbertrack", "from": 7, "to": 10, "marker": 9}),
        ({"k": "fingers", "n": 7}, {"k": "numbertrack", "from": 7, "to": 3}),
        ({"k": "cube", "n": 2}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "fingers", "n": 10}, {"k": "numbertrack", "from": 10, "to": 0}),
    ],
    "exit": [
        ({"k": "fingers", "n": 5}, {"k": "numbertrack", "from": 5, "to": 0}),
        ({"k": "numbertrack", "from": 1, "to": 10, "marker": 8}, {"k": "numbertrack", "from": 6, "to": 9, "marker": 8}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8, 'frames': 1}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[15, 20, 25], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'labels': 'all', 'marks': [{'at': 20, 'show': '?'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 5, 'frames': 1}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [9], 'marker': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'counters', 'n': 6, 'rows': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'hide': [4]}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the numbers.', frame='2, ___', correct_when='Says it (or points while the adult says it): 2, 1', tool={'k': 'numbertrack', 'from': 5, 'to': 0, 'hide': [2, 1], 'marker': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 7}),
        dict(mode='say', prompt='Count out loud.', frame='2, 1, ___', correct_when='Says it (or points while the adult says it): 2, 1, 0', tool={'k': 'numbertrack', 'from': 3, 'to': 0, 'hide': [2, 1, 0], 'marker': 3}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the numbers.', frame='7, 6, ___', correct_when='Says it (or points while the adult says it): 7, 6, 5', tool={'k': 'numbertrack', 'from': 10, 'to': 5, 'hide': [7, 6, 5], 'marker': 10}),
        dict(mode='say', prompt='Say the numbers.', frame='4, 3, ___', correct_when='Says it (or points while the adult says it): 4, 3, 2', tool={'k': 'tenframe', 'count': 4, 'frames': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Majid missed 4.', tool={'k': 'numbertrack', 'from': 6, 'to': 2, 'marker': 6}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the numbers.', frame='3, ___', correct_when='Says it (or points while the adult says it): 3, 1', tool={'k': 'numbertrack', 'from': 5, 'to': 1, 'hide': [3, 1], 'marker': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'marker': 4}),
        dict(mode='say', prompt='Say the numbers.', frame='2, ___', correct_when='Says it (or points while the adult says it): 2, 1', tool={'k': 'numbertrack', 'from': 4, 'to': 0, 'hide': [2, 1], 'marker': 4}),
        dict(mode='say', prompt='Say the numbers.', frame='7, 5, ___', correct_when='Says it (or points while the adult says it): 7, 5, 4', tool={'k': 'numbertrack', 'from': 9, 'to': 4, 'hide': [7, 5, 4], 'marker': 9}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 9}),
        dict(mode='say', prompt='Count out loud.', frame='6, 5, ___', correct_when='Says it (or points while the adult says it): 6, 5, 4', tool={'k': 'numbertrack', 'from': 7, 'to': 3, 'hide': [6, 5, 4], 'marker': 7}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True', tool={'k': 'numbertrack', 'from': 0, 'to': 2, 'marker': 1}),
        dict(mode='say', prompt='Count out loud.', frame='9, 7, 5, 3, ___', correct_when='Says it (or points while the adult says it): 9, 7, 5, 3, 1', tool={'k': 'numbertrack', 'from': 10, 'to': 0, 'hide': [9, 7, 5, 3, 1]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the numbers.', frame='4, 3, 2, 1, ___', correct_when='Says it (or points while the adult says it): 4, 3, 2, 1, 0', tool={'k': 'numbertrack', 'from': 5, 'to': 0, 'hide': [4, 3, 2, 1, 0], 'marker': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 8}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def _stairs(top, n, given, stars=None):
    """the I Do 1 type: n cube towers going down from top (1 less each time); the first `given` numbers are written."""
    seq = list(range(top, top - n, -1))
    work = fr(", ".join([str(v) for v in seq[:given]] + ["{B}"] * (n - given)))
    p = dict(wide=True, prompt="Count back. Write the numbers." if stars is None else "Count the cubes. Write the numbers.", svg=TOW(*seq), work=work,
             a=", ".join(str(v) for v in seq[given:]))
    if stars: p["stars"] = stars
    rest = seq[given:]
    sup = S([f"Build towers of {', '.join(str(v) for v in seq)} cubes in a row.", "Point to each tower. Say the number.", f"Write {' and '.join(str(v) for v in rest)}."],
            [f"Draw the track {top} to {seq[-1]}.", "Point and say each number.", f"Write {' and '.join(str(v) for v in rest)} in the gaps."],
            "“Each tower is 1 cube less. Each number is 1 less.”", [NT(top, seq[-1], marker=top), FING(top)])
    best = [{"k": "numbertrack", "from": top, "to": seq[-1], "hide": rest, "marker": top}, {"k": "cube", "towers": sorted(seq)}]
    tools = ({"k": "cube", "towers": seq}, {"k": "numbertrack", "from": top, "to": seq[-1]})
    np = dict(mode='say', prompt='Say the numbers.', frame=", ".join([str(rest[0])] + ["___"] * (len(rest) - 1)) if len(rest) > 1 else "___",
              correct_when=f'Says it (or points while the adult says it): {", ".join(str(v) for v in rest)}', tool={'k': 'numbertrack', 'from': top, 'to': seq[-1], 'hide': rest, 'marker': top})
    return p, sup, best, tools, np


_CB = "Reteach the prerequisite: count back on a number track. Put a finger on each box and chant back."
_CF = "Reteach the prerequisite: count forward to 10. Chant 1 to 10 along a track, pointing."
# decision 7: a partly worked We Do 1 (the I Do 1 type): towers 8, 7, 6, 5, 4; 8, 7, 6, 5 are written, students write 4
p, sup, best, tools, np = _stairs(8, 5, 4)
p["notes"] = "Partly worked: 8, 7, 6, 5 are written. Students count back 1 more and write 4."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="Each tower is 1 cube less: 8, 7, 6, 5. The next number back is 4.",
                 steps=["Point to each tower and say the numbers: 8, 7, 6, 5.", "The last tower is 1 cube less than 5.", "Students write 4."],
                 say="“8, 7, 6, 5. What comes next?”", student="“8, 7, 6, 5, 4.”", ell="Frame: “The number that comes before 5 is ___.”",
                 tier2="Build the towers with real cubes and take 1 cube off each time.", watch="Writing 6. Response: “Back is smaller. 1 less than 5.”",
                 stuck=_CB, tools=[NT(8, 4, marker=8), FING(8)]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (cube towers going down, write the numbers): 4, 3, 2, 1 and new 7 to 4 and 6 to 2
move(L, "youdo", 2, 0)
for (top, n, given), at in (((7, 4, 2), 1), ((6, 5, 3), 2)):
    p, sup, best, tools, np = _stairs(top, n, given, stars=1)
    seq = list(range(top, top - n, -1))
    add_problem(L, "youdo", p,
                dict(intro="In this problem we count the cubes.", point=f"★ Each tower is 1 less: {', '.join(str(v) for v in seq)}.",
                     steps=["Point to each tower.", "Say the numbers back.", f"Write {' and '.join(str(v) for v in seq[given:])}."],
                     tell="“1 cube less each time.”", ell=f"Frame: “{', '.join(str(v) for v in seq)}.”", tier2="Build the towers with real cubes.",
                     watch="Writing bigger numbers. Response: “Back is smaller.”", stuck=_CB, tools=[NT(top, seq[-1], marker=top)]),
                sup, best=best, tools=tools, nopencil=np, at=at)
fill_teacher(L, {
    "prereq": [("“6, 7, 8. What comes next?”", _CF), ("“Touch each cube once. How many?”", "Reteach the prerequisite: touch and count. Move each cube as you count."),
               ("“1, 2, 3, then?”", _CF)],
    "ido": [(None, _CB), ("“Find 7. Step back 1 box.”", _CB), ("“3, 2, 1, and then?”", "Reteach the prerequisite: 0 means none. Take the last cube off: none left.")],
    "wedo": [(None, None), ("“Say it with me: 10, 9, 8 ...”", _CB), ("“Count the counters in each frame.”", "Reteach the prerequisite: touch and count. Touch each counter once."),
             ("“Say it back with Majid. Is a number missing?”", _CB)],
    "youdo": [(None, _CB), (None, None), (None, None), (None, _CB), (None, _CB), (None, _CB), (None, _CB), (None, _CB),
              (None, "Reteach the prerequisite: 0 means none. Take the last cube off: none left."), (None, _CB)],
    "exit": [("“Read it yourself. Count back to 0.”", _CB), ("“Read it yourself. What comes before 8?”", _CB)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ cube tower problems
