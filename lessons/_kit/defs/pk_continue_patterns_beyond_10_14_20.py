"""PK4 · Continue patterns beyond 10 (14-20) (WRM Reception Summer Block 1 Step 4).
Sources: the teaching slides (a staircase of cube towers 10 to 20; the kangaroo steals a tower: which one is
missing? 15, then 18; 16 comes after 15 and before 17; 12 comes after 11 and before 13; a puppet removes a tower from a
jumbled set), the step page (notes and guidance, key questions, sentence stems; adult-led learning: Jassim the Builder
cityscapes, a missing tower, 20 Big Trucks, a birthday card number line with a missing card) and its Guide D teaching
guide. Towers show the ten in yellow and the extra cubes in blue, as on the slides. All pictures are redrawn."""
from defs._pk_a import side, stack, caption, numcard, pos, frame
from defs._g1_shapes import solid
from defs._pk_b7 import (wb, V, W4, finish, attach, warm_guide, gdict, _gd, tower, stairs, stairs_color, jumble, cards, ntrack, opts)

NT = lambda a=10, b=20, **k: {"k": "numbertrack", "from": a, "to": b, **k}
BU = lambda n: {"k": "bundles", "tens": 1, "ones": n - 10}

L = dict(
    id="PK_Continue_patterns_beyond_10_14_20", warm_h=30, check_h=46,
    tools=["numbertrack", "cube", "bundles", "tenframe"],
    grade="PK4",
    title="Continue patterns beyond 10 (14-20)",
    ican="I can find the missing number to 20.",
    ccss="K.CC.A.2, K.CC.B.4",
    wrm="WRM Reception · Summer Block 1 · Step 4",
    warm_domains=["Position", "3-D shapes"],
    prereq=[
        dict(q=f'Count the cubes. Circle the number.{V(stack(tower(15, s=28, flat=True), cards([15, 5, 10], w=80, h=92, fs=52, gap=30), gap=40))}',
             a="15 (10 and 5)", slide="Count the cubes. Circle the number."),
        dict(q=f'What is 1 more than 14? Circle it.{V(stack(ntrack(12, 15, s=70, hide=(15,)), cards([15, 13], w=90, h=104, fs=60, gap=60), gap=36))}',
             a="15", slide="12, 13, 14 ... What is 1 more than 14? Circle it."),
    ],
    intro=dict(
        vocab=[("after", "the next number"), ("before", "the number just before"), ("missing", "not there: the gap")],
        svg=stairs(14, 18, s=26, gap=36),
        rule="Each tower is 1 more than the one before.",
        stem="___ comes after ___ and before ___.",
    ),
    ido=[
        dict(prompt="The kangaroo takes a tower. Which tower is missing?", svg=stairs(10, 20, missing=(15,), s=18, gap=16),
             a="15. “15 comes after 14 and before 16.”",
             notes="Show the full staircase 10 to 20 and count along together. Children close their eyes; take the 15 tower away. "
                   "ASK: 'Which tower is missing? How do you know?' Count along: '... 13, 14, (gap), 16.' SAY: 'The count jumps. 15 is missing.'"),
        dict(prompt="The kangaroo takes a different tower. Which one?", svg=stairs(10, 20, missing=(18,), s=18, gap=16),
             a="18. “18 comes after 17 and before 19.”",
             notes="Put 15 back. Take away 18. Count along to the gap together. ASK: 'How do you know?' "
                   "Frame: '18 comes after 17 and before 19.' Do not guess by size: count."),
    ],
    wedo=[
        dict(prompt="16 comes after ___ and before ___.", svg=ntrack(14, 18, s=96, ring=(16,)),
             a="16 comes after 15 and before 17",
             notes="Point to 16. Point back one step: 'before: 15.' Point forward one step: 'after: 17.' "
                   "Gesture: hand back for before, hand forward for after. All say: '16 comes after 15 and before 17.'"),
        dict(prompt="12 comes after ___ and before ___.", svg=ntrack(10, 14, s=96, ring=(12,)),
             a="12 comes after 11 and before 13",
             notes="A child points to 12, then steps back and forward. ASK: 'What comes after 11? What comes before 13?' "
                   "All say: '12 comes after 11 and before 13.'"),
        dict(prompt="Put the towers in order. Which one is first?", svg=jumble([16, 14, 17, 15], s=20, gap=40),
             a="14, 15, 16, 17 (shortest first)",
             notes="Jumble 4 towers. Children put them in order, shortest first. Count each tower: '14 has 10 and 4.' "
                   "ASK: 'Is each one 1 more?' Point along: '14, 15, 16, 17.'"),
        dict(prompt="Which birthday card is missing? Say it.", svg=ntrack(14, 18, s=96, hide=(16,)),
             a="16 is missing: 15, 16, 17",
             notes="Peg birthday cards 14 to 18 on a washing line. Take one away. ASK: 'Which card is missing? How do you know?' "
                   "Count along to the gap. Frame: '16 comes after 15 and before 17.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the missing tower. Circle its number.", svg=stack(stairs(12, 16, missing=(14,), s=20, gap=26), cards([14, 17], w=88, h=100, fs=60, gap=60), gap=30, write=True),
             a="14"),
        dict(stars=1, prompt="Circle the number that comes after 19.", svg=stack(ntrack(17, 20, s=80, hide=(20,)), cards([20, 18], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="20"),
        dict(stars=2, prompt="Circle the number that comes before 20.", svg=stack(ntrack(17, 20, s=80, hide=(19,)), cards([21, 19], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="19 (on the right)"),
        dict(stars=3, prompt="Color the missing tower.", svg=stairs_color(15, 19, 17, s=20, gap=26),
             a="17 cubes: 10 yellow and 7 blue (17 comes after 16 and before 18)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the missing tower. Say: “___ comes after ___.”", svg=stairs(11, 15, missing=(13,), s=20, gap=60), work="", multistep=False,
             a="13: “13 comes after 12 and before 14.” Then: after 18 is 19; before 16 is 15"),
    ],
)

finish(L, [
    wb("on", "last term"),
    wb("cylinder", "last month"),
    wb("teen13", "last week"),
    wb("make10", "fluency"),
], "In this lesson we will put numbers to 20 in order. We will find the missing number.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 1 · Step 4 · Continue patterns beyond 10 (14-20)"
L["guide_url"] = "https://drive.google.com/file/d/1JbcHtXlLbBKt_MZwW8n33vPX0JHQzi7T/view"
L["guide"] = gdict(
    one="The numbers 14 to 20 follow a pattern: each is 1 more than the last. Children say: “___ comes after ___ and before ___.”",
    dnm="find the missing number by counting in order, not by the size of the tower.",
    model="A staircase of cube towers 10 to 20 (each tower 1 cube taller), ten in yellow and the extra cubes in blue.",
    avoid="Writing the sequence on the board, “+1” and the tens digit. Keep to real towers and spoken order.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: the ball on the table (position), the cylinder (3-D shapes), 13 as 10 and 3 (numbers to 20), the empty boxes to 10 (bonds to 10).",
    check=["Count a tower of 15: 10 and 5.", "Say 1 more than 14."],
    gate="if children cannot count 10 to 20 in order, they cannot find a missing number. Count along the staircase together first.",
    words=[("after", "the next number"), ("before", "the number just before"), ("missing", "not there: the gap")],
    tw=["“Which tower is missing? How do you know?”", "“What number comes after ___?”", "“What do you notice about that number?”", "“What pattern can you see?”"],
    routine="See it, touch it, say it, build it (rebuild the missing tower).",
    ido=["Count the staircase 10 to 20.", "Take 15 away: count to the gap.", "Take 18 away: “18 comes after 17 and before 19.”"],
    ido_watch=("Guesses the missing tower by size", "“Count along the towers. Where does the count jump?”"),
    wedo="After and before on a track (16 and 12), order 4 jumbled towers, a birthday card number line with a missing card.",
    wedo_watch=("Confuses before and after", "Gesture: “After is the next one. Before is the one just gone.”"),
    youdo="Read each prompt aloud. A number track 10 to 20 and cubes on the tables. Children count along before they circle.",
    skip="Protect: the missing tower and the number after 19. Leave before 20 (★★) and coloring the tower (★★★) until after is secure.",
    exit_items=["Child finds 13: “13 comes after 12 and before 14.”", "Ask: “What comes after 18? Before 16?” (19, 15)"],
    showcall="Take one tower from the staircase. “Which tower is missing? How do you know?” (17: it comes after 16 and before 18)",
    stems=["“I can see 1 ten and ___.”", "“___ comes after ___.”", "“___ comes after ___ and before ___.”"],
    support="Use a washing line with number cards 10 to 20 so a missing peg shows the gap before using towers.",
    resources="WRM Reception Summer Block 1 Step 4 slides and adult-led ideas (the kangaroo and the staircase, cityscapes, 20 Big Trucks, a birthday card number line). Materials: cube towers 10 to 20 in 2 colors, number cards 10 to 20, a washing line and pegs, a puppet, crayons.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: put a real ball on and under a table; hold real 3-D shapes.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: after, before, missing.", point="Each tower is 1 more than the one before.",
                       ell="Pre-teach: after (hand forward), before (hand back), missing (cover a number: gone).",
                       student="“___ comes after ___ and before ___.” Rehearse: choral, partner, on your own.",
                       tier2="Start with a short staircase 14 to 16.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count a tower of 15.",
            steps=["Point to the yellow cubes: 10.", "Count on the blue: 11 to 15.", "Circle 15."],
            tools=[BU(15)],
            point="15 is 10 and 5: the yellow ten, then count on 5 blue cubes.", say="“Build 15. Where is the 10? Where is the 5?”", ell="Frame: “15 has 10 and 5.”",
            tier2="Build it with real cubes.", watch="Circling 5. Response: “5 is the extra. The yellow cubes are 10. Count them too.”"),
        _gd(intro="In this problem we find 1 more than 14.",
            steps=["Point and say: 12, 13, 14.", "Step to the next box.", "Circle 15."],
            tools=[NT(10, 20, hide=[15], marker=14)],
            point="1 more is the next number: one more cube makes the tower 15.", say="“What is 1 more than 14? How do you know?”", ell="Frame: “1 more than 14 is 15.”",
            tier2="Add 1 cube to a tower of 14.", watch="Circling 13. Response: “13 is 1 less. 1 more goes forward: add a cube.”",
            stuck="Gate: if a child cannot count 10 to 20, count along the staircase every day first."),
    ],
    ido=[
        _gd(intro="In this problem we find the missing tower.",
            steps=["Count along: 10, 11, 12, 13, 14.", "Stop at the gap.", "Say the next number: 15.", "Say: “15 comes after 14 and before 16.”"],
            tools=[NT(hide=[15]), BU(15)],
            point="Each tower is 1 more than the one before. Where the count jumps, a number is missing.", say="“Which tower is missing? How do you know?”", student="“15 is missing.”",
            ell="Point to the gap: “missing.”", tier2="Count a short run: 13, 14, 15, 16.",
            watch="Guessing by size. Response: “Count along. Where does the count jump? That number is missing.”"),
        _gd(intro="In this problem we find a different missing tower.",
            steps=["Count along to the gap.", "Say the number: 18.", "Say: “18 comes after 17 and before 19.”"],
            tools=[NT(hide=[18]), BU(18)],
            point="The missing number is where the count jumps: 17, then 19, so 18 is gone.", say="“Which tower is gone? How do you know?”", student="“18 comes after 17 and before 19.”",
            ell="Frame: “___ comes after ___ and before ___.”", tier2="Touch each tower as you count.",
            watch="Saying 19. Response: “19 is still here. Count to the gap. What comes after 17?”"),
    ],
    wedo=[
        _gd(intro="In this problem we say what comes before and after 16.",
            steps=["Point to 16.", "Step back: 15 is before.", "Step forward: 17 is after.", "Say the stem."],
            tools=[NT(14, 18, marker=16)],
            point="16 comes after 15 (1 more) and before 17 (1 less).", say="“What comes after 15 and before 17? How do you know?”", student="“16 comes after 15 and before 17.”",
            ell="Hand back for before, hand forward for after.", tier2="Stand on 16 on a floor track and step.",
            watch="Swapping before and after. Response: “After is 1 more: step forward. Before is 1 less: step back.”"),
        _gd(intro="In this problem we say what comes before and after 12.",
            steps=["Point to 12.", "Step back: 11.", "Step forward: 13.", "Say the stem."],
            tools=[NT(10, 14, marker=12)],
            point="After and before also work below 14: 12 is 1 more than 11 and 1 less than 13.", say="“What comes before 12? How do you know?”", student="“12 comes after 11 and before 13.”",
            ell="Frame: “___ comes before ___.”", tier2="Forced choice: “11 or 13?”",
            watch="Saying 10 before 12. Response: “Before is just 1 less. Step back just 1: 11.”"),
        _gd(intro="In this problem we put 4 towers in order.",
            steps=["Find the shortest tower.", "Put it first.", "Put the next one: 1 more.", "Count along: 14, 15, 16, 17."],
            tools=[{"k": "cube", "towers": [16, 14, 17, 15]}, NT(14, 17)],
            point="Order the towers so each is 1 more cube than the one before.", say="“Which one comes next? How do you know?”", student="“15 comes after 14.”",
            ell="Point and say each number.", tier2="Order 2 towers, then 3.",
            watch="Ordering by color. Response: “Color does not matter. Count the cubes. Which is 1 more?”"),
        _gd(intro="In this problem we find the missing birthday card.",
            steps=["Count along: 14, 15.", "Stop at the gap.", "Say: 16.", "Say: “16 comes after 15 and before 17.”"],
            tools=[NT(14, 18, hide=[16])],
            point="Cards in order go up by 1 each time: 15, 16, 17. The gap is the missing number.", say="“Which card is missing? How do you know?”", student="“16 is missing.”",
            ell="Forced choice: “16 or 19?”", tier2="Count with a finger on each card.",
            watch="Saying 17. Response: “17 is here. Count again. What comes after 15?”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the missing tower.",
            steps=["Count along: 12, 13.", "Stop at the gap.", "Say: 14.", "Circle 14."],
            tools=[NT(10, 20, hide=[14]), BU(14)],
            point="Count along the towers. Each tower is 1 more, so where the count jumps, that number is missing.", ell="Frame: “14 is missing.”", tier2="Count a real staircase first.",
            tell="“Count, do not guess.”", watch="Circling 17. Response: “Count to the gap. Each tower is 1 more.”"),
        _gd(intro="In this problem we find what comes after 19.",
            steps=["Point and say: 17, 18, 19.", "Step forward.", "Circle 20."],
            tools=[NT(15, 20, hide=[20], marker=19)],
            point="20 comes after 19: it is 1 more, 2 full tens.", ell="Frame: “20 comes after 19.”", tier2="Step along a floor track.",
            tell="“After is 1 more. Go forward.”", watch="Circling 18. Response: “That is before, 1 less. Go forward: 1 more.”"),
        _gd(intro="In this problem we find what comes before 20.",
            steps=["Point to 20.", "Step back 1.", "Say: 19.", "Circle 19."],
            tools=[NT(15, 20, hide=[19], marker=20)],
            point="★★ 19 comes before 20: it is 1 less than 20.", ell="Forced choice: “19 or 21?”", tier2="Count up to 20, then point to the one before.",
            tell="“Before is 1 less. Step back.”", watch="Circling 21. Response: “21 is after 20, 1 more. Step back.”"),
        _gd(intro="In this problem we color the missing tower.",
            steps=["Count along: 15, 16, gap, 18, 19.", "Say: 17.", "Color 10 cubes yellow.", "Color 7 cubes blue."],
            tools=[BU(17), NT(15, 19, hide=[17])],
            point="★★★ Rebuild the missing tower: 1 more than 16 is 17, which is 10 and 7.", ell="Frame: “17 comes after 16 and before 18.”", tier2="Build it with real cubes first.",
            tell="“10 yellow, then the rest blue.”", watch="Coloring the wrong number of cubes. Response: “Is it 1 more than 16? Count the cubes.”",
            reveals="Finds the missing number and builds it as 10 and 7. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we find the missing tower and say the stem.",
            steps=["Count along to the gap.", "Say: 13.", "Say: “13 comes after 12 and before 14.”"],
            tools=[NT(10, 20, hide=[13])],
            point="Find the missing number; after is 1 more and before is 1 less, up to 20.", reveals="Says 13 with after and before; says 19 after 18 and 15 before 16. Note who guesses by size.",
            ell="Frame: “___ comes after ___ and before ___.”", tier2="Allow pointing along the towers.",
            watch="Saying 14. Note it; do not correct during the exit ticket."),
    ],
)

# QA: the shared "on" warm-up answer is too long for the warm-up answers slide (it covers the picture): shorter here
for _b in L.get("warm4", []):
    if _b.get("a") == "the second picture (the ball is on the table)":
        _b["a"] = "the right picture"


# ---- qw7 b13 (26 Nov additions): Visual / concrete support card on every problem (tools pre-loaded); warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


def _gap(m, a, b, what="tower"):
    """the missing number m in a run a..b, found by counting along."""
    if what == "tower":
        c = [f"Build cube towers {a} to {b}: 10 yellow and the rest blue.", f"Take the {m} tower away.", f"Count along the towers: {m - 1}, then the gap, then {m + 1}.", f"Build the {m} tower again: 10 and {m - 10}."]
    else:
        c = [f"Peg number cards {a} to {b} on a washing line.", f"Take the {m} card away.", f"Count along to the gap: {m - 1}, then {m}. Peg it back."]
    return _S(c, [f"Point along the number track: {m - 1}, the gap, {m + 1}.", f"The gap is {m}."],
              f"“{m} comes after {m - 1} and before {m + 1}.” We count in order to find it, not by size.",
              [NT(a, b, hide=[m]), BU(m), {"k": "cube", "towers": list(range(a, b + 1))}] if what == "tower" else [NT(a, b, hide=[m]), {"k": "numcards", "from": a, "to": b, "hide": [m]}])


def _ab(n, a, b):
    return _S([f"Stand on {n} on a floor number track.", f"Step back 1: {n - 1} is before.", f"Step on 1: {n + 1} is after."],
              [f"Ring {n} on the number track.", f"Point left: {n - 1}. Point right: {n + 1}."],
              f"“{n} comes after {n - 1} and before {n + 1}.”", [NT(a, b, marker=n), {"k": "numcards", "from": a, "to": b}])


_add26(L, {
    "prereq": [_S(["Build a tower of 10 yellow cubes and 5 blue cubes.", "Say “10” for the yellow part. Count on the blue: 11, 12, 13, 14, 15."],
                  ["Point to the 10 yellow cubes: 10.", "Count on the blue ones: 15. Circle 15."], "“10 and 5 is 15.”", [BU(15), {"k": "cube", "towers": [15]}]),
               _S(["Build a tower of 14 cubes.", "Add 1 more cube. Count on: 15."], ["Point to 14 on the number track.", "Step 1 box on: 15."],
                  "“1 more than 14 is 15.”", [NT(12, 16, marker=14, hide=[15]), BU(15)])],
    "ido": [_gap(15, 10, 20), _gap(18, 10, 20)],
    "wedo": [_ab(16, 14, 18), _ab(12, 10, 14),
             _S(["Build towers of 16, 14, 17 and 15 cubes.", "Stand them side by side, shortest first.", "Count each one: 14, 15, 16, 17. Each is 1 more."],
                ["Draw the 4 towers like a staircase.", "Write 14, 15, 16, 17 under them."], "“14, 15, 16, 17. Each tower is 1 more than the one before.”",
                [{"k": "cube", "towers": [16, 14, 17, 15]}, NT(14, 17)]),
             _gap(16, 14, 18, what="cards")],
    "youdo": [_gap(14, 12, 16),
              _S(["Walk along a floor number track to 19.", "Step 1 more: 20."], ["Point to 19 on the track.", "Step 1 box on: 20. Circle 20."],
                 "“20 comes after 19.”", [NT(15, 20, hide=[20], marker=19), {"k": "tenframe", "count": 10, "count2": 10, "frames": 2}]),
              _S(["Stand on 20 on a floor number track.", "Step back 1: 19."], ["Point to 20 on the track.", "Step back 1 box: 19. Circle 19."],
                 "“19 comes before 20.”", [NT(15, 20, hide=[19], marker=20), BU(19)]),
              _S(["Build towers 15, 16, 18 and 19.", "Find the gap: after 16, before 18.", "Build 17: 10 yellow and 7 blue."],
                 ["Color 10 cubes yellow and 7 blue in the missing tower.", "Count on from 10: 17."],
                 "“17 comes after 16 and before 18.”", [BU(17), NT(15, 19, hide=[17]), {"k": "cube", "towers": [15, 16, 17, 18, 19]}])],
    "exit": [_gap(13, 11, 15)],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the ball on the table.", steps=["Look at both pictures.", "Find the ball on top of the table.", "Circle it."],
          point="On means on top of. Under means below.", ell="Frame: “The ball is on the table.”", tier2="Put a real ball on and under a table.",
          watch="Circling the ball under the table. Response: “Is the ball on top or below?”", tools=[{"k": "position", "obj": "ball"}],
          support=_S(["Put a ball on a table. Say “on”.", "Put it under the table. Say “under”."], ["Point to the table top in each picture.", "Circle the ball on top."],
                     "“On is on top. Under is below.”", [{"k": "position", "obj": "ball"}])),
    _gd26(intro="In this box we find the cylinder.", steps=["Look at the 3 shapes.", "Find the shape like a tin: 2 flat circles and a curved side.", "Circle it."],
          point="A cylinder has 2 flat circle faces and a curved surface. It can roll and stack.", ell="Frame: “This is a cylinder. It is like a tin.”", tier2="Hold a real tin, cone and cube.",
          watch="Circling the cone. Response: “A cone has a point. A cylinder has 2 flat circles.”", tools=[{"k": "shapes3d", "shapes": ["cylinder", "cone", "cube"]}],
          support=_S(["Hold a real tin, a cone and a cube.", "Feel the 2 flat circles on the tin."], ["Point to the 2 circles on each shape.", "Circle the cylinder."],
                     "“A cylinder has 2 flat circles and a curved side.”", [{"k": "shapes3d", "shapes": ["cylinder", "cone", "cube"], "show": ["faces2d"]}])),
    _gd26(intro="In this box we count 10 and 3.", steps=["Say “10” for the full ten frame.", "Count on the 3: 11, 12, 13.", "Circle 13."],
          point="A full ten frame is 10. 10 and 3 is 13.", ell="Frame: “10 and 3 is 13.”", tier2="Build it with counters on 2 ten frames.",
          watch="Circling 3. Response: “3 is only the extra. Count the 10 too.”", tools=[{"k": "tenframe", "count": 10, "count2": 3, "frames": 2}],
          support=_S(["Fill a ten frame with 10 counters.", "Put 3 in the next frame.", "Say “10”, then count on: 11, 12, 13."], ["Point to the full frame: 10.", "Count on the 3: 13."],
                     "“10 and 3 is 13.”", [{"k": "tenframe", "count": 10, "count2": 3, "frames": 2}, {"k": "bundles", "tens": 1, "ones": 3}])),
    _gd26(intro="In this box we count the empty boxes.", steps=["Count the counters: 7.", "Count the empty boxes: 3.", "Circle 3."],
          point="A ten frame has 10 boxes. 7 are full, so 3 are empty: 7 and 3 make 10.", ell="Frame: “7 and 3 make 10.”", tier2="Fill the empty boxes with counters and count them.",
          watch="Circling 7. Response: “7 are full. How many are empty?”", tools=[{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}],
          support=_S(["Put 7 counters in a ten frame.", "Fill the empty boxes with yellow counters: 3."], ["Point to each empty box: 1, 2, 3.", "Circle 3."],
                     "“7 and 3 make 10.”", [{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_TT = lambda n: b.TF(10, n, frames=2)
_TW = lambda n: b.CT(10, n)
_ST = lambda a, z: b.CT(*range(a, z + 1))
set_best(L, {
    "warm": [
        [b.POS("ball"), b.PS("table", [["ball", "on", "table"]], ask="on")],
        [b.S3("cylinder", "cone", "cube", show=["faces2d"], hide=True), b.HUNT(["tin", "party hat", "dice"], ["cylinder"], ask="cylinder")],
        [_TT(3), b.RK(13), b.NT(10, 20, marker=10, hide=[13])],
        [b.TF(7), b.PW(10, [7, "?"], answer=3), b.FG(7)],
    ],
    "prereq": [
        [_TW(5), _TT(5), b.RK(15)],
        [b.NT(12, 16, marker=14, hide=[15]), _TT(5), b.CT(10, 5)],
    ],
    "ido": [
        [b.NT(10, 20, hide=[15]), _ST(10, 20), _TT(5)],
        [b.NT(10, 20, hide=[18]), _ST(10, 20), _TT(8)],
    ],
    "wedo": [
        [b.NT(14, 18, marker=16), b.NC(14, 18), b.RK(16)],
        [b.NT(10, 14, marker=12), b.NC(10, 14), b.RK(12)],
        [b.CT(16, 14, 17, 15), b.NT(14, 17), b.NC(14, 17, order="shuffle")],
        [b.NC(14, 18, hide=[16]), b.NT(14, 18, hide=[16]), _TT(6)],
    ],
    "youdo": [
        [b.NT(12, 16, hide=[14]), _ST(12, 16), _TT(4)],
        [b.NT(15, 20, marker=19, hide=[20]), _TT(10), b.RK(20)],
        [b.NT(15, 20, marker=20, hide=[19]), _TT(9), b.RK(19)],
        [b.CT(15, 16, 17, 18, 19), b.NT(15, 19, hide=[17]), _TT(7)],
    ],
    "exit": [
        [b.NT(11, 15, hide=[13]), _ST(11, 15), b.NC(11, 15, hide=[13])],
    ],
})
set_support_tools(L, {
    "warm": [(b.PS("table", [["ball", "on", "table"], ["ball", "under", "table"]], ask="on"), b.POS("ball")), (b.S3("cylinder", "cone", "cube", show=["faces2d"]), b.HUNT(["tin", "party hat", "dice"], ["cylinder"])),
             (_TT(3), b.NT(10, 20, marker=10, hide=[13])), (b.TF(7), b.PW(10, [7, "?"], answer=3))],
    "prereq": [(_TW(5), b.NT(10, 20, marker=10, hide=[15])), (b.CT(14), b.NT(12, 16, marker=14, hide=[15]))],
    "ido": [(_ST(10, 20), b.NT(10, 20, hide=[15])), (_ST(10, 20), b.NT(10, 20, hide=[18]))],
    "wedo": [(b.NT(14, 18, marker=16), b.NC(14, 18)), (b.NT(10, 14, marker=12), b.NC(10, 14)), (b.CT(16, 14, 17, 15), b.NT(14, 17)), (b.NC(14, 18, hide=[16]), b.NT(14, 18, hide=[16]))],
    "youdo": [(_ST(12, 16), b.NT(12, 16, hide=[14])), (b.NT(15, 20, marker=19, hide=[20]), _TT(10)), (b.NT(15, 20, marker=20, hide=[19]), _TT(9)), (b.CT(15, 16, 17, 18, 19), _TT(7))],
    "exit": [(_ST(11, 15), b.NT(11, 15, hide=[13]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the ball on the table.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the right picture', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to the cylinder.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the cylinder (on the left)', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone', 'cube'], 'show': ['faces2d'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13 (10 and 3)', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 (7 and 3 make 10)', tool={'k': 'tenframe', 'count': 7}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: 15 (10 and 5)', tool={'k': 'cube', 'towers': [10, 5]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: 15', tool={'k': 'numbertrack', 'from': 12, 'to': 16, 'marker': 14, 'hide': [15]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the tower that is missing.', correct_when='Points to 15. “15 comes after 14 and before 16.”', tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'hide': [15]}),
        dict(mode='point', prompt='Point to the one.', correct_when='Points to 18. “18 comes after 17 and before 19.”', tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'hide': [18]}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Point to each answer, one at a time.', steps=[{'prompt': '16 comes after ___.', 'choices': [14, 15, 17], 'answer': 15, 'card': 'number'}, {'prompt': '16 comes before ___.', 'choices': [15, 17, 18], 'answer': 17, 'card': 'number'}], correct_when='Points to 15, then 17: 16 comes after 15 and before 17', tool={'k': 'numbertrack', 'from': 14, 'to': 18, 'marker': 16}),
        dict(mode='tap', card='number', prompt='Point to each answer, one at a time.', steps=[{'prompt': '12 comes after ___.', 'choices': [10, 11, 13], 'answer': 11, 'card': 'number'}, {'prompt': '12 comes before ___.', 'choices': [11, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Points to 11, then 13: 12 comes after 11 and before 13', tool={'k': 'numbertrack', 'from': 10, 'to': 14, 'marker': 12}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to 14, 15, 16, 17 (shortest first)', tool={'k': 'cube', 'towers': [16, 14, 17, 15]}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to 16 is missing: 15, 16, 17', tool={'k': 'numcards', 'from': 14, 'to': 18, 'hide': [16]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to its number.', correct_when='Points to 14', tool={'k': 'numbertrack', 'from': 12, 'to': 16, 'hide': [14]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 19.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numbertrack', 'from': 15, 'to': 20, 'marker': 19, 'hide': [20]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes before 20.', choices=[18, 19, 20], answer=19, correct_when='Points to or taps 19: 19 (on the right)', tool={'k': 'numbertrack', 'from': 15, 'to': 20, 'marker': 20, 'hide': [19]}),
        dict(mode='build', prompt='Use cubes to show the missing tower.', correct_when='Builds it: 17 cubes: 10 yellow and 7 blue (17 comes after 16 and before 18)', tool={'k': 'cube', 'towers': [15, 16, 17, 18, 19]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13: “13 comes after 12 and before 14.” Then: after 18 is 19; before ...', tool={'k': 'numbertrack', 'from': 11, 'to': 15, 'hide': [13]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
# decision 7: a partly worked We Do 1 (the I Do 1 type): the count to the gap is done (10, 11, 12, then a gap); students name the missing tower
add_problem(L, "wedo", dict(prompt="The kangaroo takes a tower. Which tower is missing?", svg=stairs(10, 20, missing=(13,), s=18, gap=16),
                            work=_fr("10, 11, 12, then a gap. ___ is missing."), a="13. “13 comes after 12 and before 14.”",
                            notes="Partly worked: the count along the towers is already done to the gap: 10, 11, 12. Students say the missing tower: 13."),
            dict(intro="In this problem we finish the last step.", point="We count in order to find the gap: 12, then 13 is missing, then 14.",
                 steps=["Read the count with the class: 10, 11, 12.", "The next tower is missing. Say the next number: 13.", "Say: “13 comes after 12 and before 14.”"],
                 say="“10, 11, 12 ... then a gap. Which number is missing?”", student="“13 comes after 12 and before 14.”",
                 ell="Frame: “___ comes after 12.”", tier2="Build the towers with cubes and take 13 away.",
                 watch="Guessing by size. Response: “Count along: 10, 11, 12 ... What comes next?”",
                 stuck="Reteach the prerequisite: count from 10 to 20. Walk along a floor number track and say each number.", tools=[NT(10, 20, hide=[13]), BU(13)]),
            _gap(13, 10, 20), best=[b.NT(10, 20, hide=[13]), _ST(10, 20), _TT(3)], tools=(_ST(10, 20), b.NT(10, 20, hide=[13])),
            nopencil=dict(mode='point', prompt='Point to the tower that is missing.', correct_when='Points to 13. “13 comes after 12 and before 14.”',
                          tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'hide': [13]}), at=0)
# decision 7: 3 ★ problems of one type in a row (find the missing tower, circle its number): 14, a new 16, a new 19
for _m, _a, _z, _cs, _at in ((16, 15, 19, [16, 18], 1), (19, 16, 20, [17, 19], 2)):
    add_problem(L, "youdo", dict(stars=1, prompt="Find the missing tower. Circle its number.",
                                 svg=stack(stairs(_a, _z, missing=(_m,), s=20, gap=26), cards(_cs, w=88, h=100, fs=60, gap=60), gap=30, write=True),
                                 a=f"{_m}" + (" (on the right)" if _cs[1] == _m else "")),
                dict(intro="In this problem we find the missing tower.", steps=[f"Count along the towers: {', '.join(str(x) for x in range(_a, _m))}.", f"The next one is missing: {_m}.", f"Circle {_m}."],
                     tools=[NT(_a, _z, hide=[_m]), BU(_m)], point=f"★ Count in order: {_m - 1}, then {_m} is missing, then {_m + 1}.", ell=f"Frame: “{_m} comes after {_m - 1}.”",
                     tier2="Build the towers with cubes.", tell="“Count along the towers.”", watch=f"Circling {_cs[0] if _cs[1] == _m else _cs[1]}. Response: “Count along to the gap. What comes next?”",
                     stuck="Reteach the prerequisite: count from 10 to 20. Walk along a floor number track and say each number."),
                _gap(_m, _a, _z), best=[b.NT(_a, _z, hide=[_m]), _ST(_a, _z), _TT(_m - 10)], tools=(_ST(_a, _z), b.NT(_a, _z, hide=[_m])),
                nopencil=dict(mode='point', prompt='Point to its number.', correct_when=f'Points to {_m}', tool={'k': 'numbertrack', 'from': _a, 'to': _z, 'hide': [_m]}), at=_at)
set_stars(L["youdo"][3], 2)     # "Circle the number that comes after 19." follows as ★★
_N = "Reteach the prerequisite: count from 10 to 20. Walk along a floor number track and say each number."
_B = "Reteach the prerequisite: before and after. Stand on a number on a floor track. Step back: before. Step on: after."
_T = "Reteach the prerequisite: teen numbers are 10 and some more. Build 14 with a ten tower and 4 cubes."
fill_teacher(L, {
    "prereq": [(None, _T), (None, None)],
    "ido": [(None, _N), (None, _N)],
    "wedo": [(None, None), (None, _B), (None, _B), (None, _T), (None, _N)],
    "youdo": [(None, _N), (None, _N), (None, _N), (None, _B), (None, _B), (None, _T)],
    "exit": [("“Count along the towers. Which one is missing?”", _N)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Find the missing tower." problems
