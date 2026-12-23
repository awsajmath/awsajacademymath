"""PK4 · Continue patterns beyond 10 (10-13) (WRM Reception Summer Block 1 Step 2).
Sources: the teaching slides (children count around a circle saying one number each; the child who says 13 sits down;
What number comes after 10? After 12? Which number comes next?), the step page (notes and guidance, key questions,
sentence stems "I can see 1 ten and ___", "___ and ___ makes ___", "___ comes after ___"; adult-led learning: What's
the time, Mr Wolf?, counting around the circle to 13, throwing balls into crates, a 1 to 13 track with a 1 to 3 dice)
and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_a import side, stack, caption, numcard
from defs._g1_shapes import solid
from defs._pk_b4 import vessel
from defs._pk_b7 import (wb, V, W4, finish, attach, warm_guide, gdict, _gd, tf, frames, cards, ntrack, kids_count, opts, darrow,
                         RED, BLU, EXTRA)

NT = lambda a=1, b=13, **k: {"k": "numbertrack", "from": a, "to": b, **k}
TF = lambda n: {"k": "tenframe", "count": 10, "count2": n - 10, "frames": 2}


def _rows(ns, s=40):
    """10 and 1, 10 and 2, 10 and 3: a row of two ten frames for each number, with its numeral."""
    return stack(*[side(frames(n, s=s, gap=14), numcard(n, w=70, h=78, fs=48, fill="#fff3c4"), gap=24) for n in ns], gap=18)


def _draw_rows(s=40):
    """10 and 1, 10 and 2, then a full ten and an empty frame to draw in."""
    last = side(side(tf(10, s=s), tf(0, s=s, paper="white"), gap=14), numcard(13, w=70, h=78, fs=48, fill="#fff3c4"), gap=24)
    return stack(*[side(frames(n, s=s, gap=14), numcard(n, w=70, h=78, fs=48, fill="#fff3c4"), gap=24) for n in (11, 12)], last, gap=18, write=True)


L = dict(
    id="PK_Continue_patterns_beyond_10_10_13", warm_h=30, check_h=46,
    tools=["numbertrack", "tenframe", "counters", "dice"],
    grade="PK4",
    title="Continue patterns beyond 10 (10-13)",
    ican="I can say what comes after 10, 11 and 12.",
    ccss="K.CC.A.2, K.CC.B.4",
    wrm="WRM Reception · Summer Block 1 · Step 2",
    warm_domains=["3-D shapes", "Capacity"],
    prereq=[
        dict(q=f'Count on. Circle what comes next.{V(stack(ntrack(6, 10, s=66, hide=(10,)), cards([10, 8], w=84, h=96, fs=56, gap=60), gap=36))}',
             a="10", slide="6, 7, 8, 9 ... Circle what comes next."),
        dict(q=f'Count the counters. Circle the number.{V(stack(frames(12, s=34, gap=12, vertical=True), cards([12, 2], w=84, h=96, fs=56, gap=60), gap=30))}',
             a="12 (10 and 2)", slide="Count the counters. Circle the number."),
    ],
    intro=dict(
        vocab=[("after", "the next number when we count"), ("next", "the number that comes now"), ("pattern", "it follows a rule: 1 more each time")],
        svg=kids_count([10, 11, 12, 13], h=150, gap=110),
        rule="After 10 we say 11, 12, 13.",
        stem="___ comes after ___.",
    ),
    ido=[
        dict(prompt="The children count around the circle. What comes after 10?", svg=kids_count([8, 9, 10, "?"], h=160, gap=120),
             a="11. “11 comes after 10.”",
             notes="Stand in a circle. Each child says one number. Stop at 10. ASK: 'What comes after 10?' Point along a number track: '10 ... 11.' "
                   "All say: '11 comes after 10.'"),
        dict(prompt="What comes after 12? The child who says 13 sits down.", svg=kids_count([10, 11, 12, "?"], h=160, gap=120),
             a="13. “13 comes after 12.”",
             notes="Count around the circle again from 10. ASK: 'What comes after 12?' (13) The child who says 13 sits down. "
                   "Start again from 0. Keep going until one child is standing."),
    ],
    wedo=[
        dict(prompt="Which number comes next? 11, 12, ... Say it.", svg=ntrack(9, 13, s=84, hide=(13,)),
             a="13. “13 is the next number.”",
             notes="Point and count along the track: '9, 10, 11, 12.' ASK: 'Which number comes next?' A child points to the gap. "
                   "All say: '13 is the next number.'"),
        dict(prompt="What do you notice? 10 and 1, 10 and 2, 10 and 3.", svg=_rows((11, 12, 13), s=40),
             a="11, 12, 13: a full ten and 1 more each time",
             notes="Point to the full ten frame in each row: 'ten.' Then the blue counters: '1, 2, 3.' SAY: '10 and 1 is 11. 10 and 2 is 12. 10 and 3 is 13.' "
                   "ASK: 'What pattern can you see?' (1 more each time)"),
        dict(prompt="Roll the dice. Count on to 13.", svg=ntrack(1, 13, s=60, ring=(10,)),
             a="from 10, roll 3: 11, 12, 13. If you roll 1 or 2, count on that many, then roll again.",
             notes="Play the track game: a counter on 10. Roll a 1 to 3 dice: 3. Count on: '11, 12, 13.' Do not count the square you are on. "
                   "ASK: 'What do you need to roll from 10 to get to 13?' (3) If the roll is 1 or 2, count on that many, then roll again. The first to land on 13 wins."),
        dict(prompt="Eman counts: 10, 11, 13. Fix it.", svg=ntrack(9, 13, s=84, hide=(12,), q=True),
             a="12 is missing: 10, 11, 12, 13",
             notes="SAY: 'Eman counts: 10, 11, 13.' ASK: 'Is that right?' Children count along: '10, 11, 12, 13.' "
                   "A child shows Eman the gap: '12 comes after 11.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the number that comes after 11.", svg=stack(ntrack(9, 12, s=78, hide=(12,)), cards([12, 10], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="12"),
        dict(stars=1, prompt="Count on. Circle what comes next.", svg=stack(ntrack(10, 13, s=78, hide=(13,)), cards([13, 10], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="13"),
        dict(stars=2, prompt="Find the missing number. Circle it.", svg=stack(ntrack(9, 13, s=70, hide=(11,)), cards([11, 10], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="11"),
        dict(stars=3, prompt="Draw the counters for 13.", svg=_draw_rows(s=40),
             a="3 counters in the empty frame: 10 and 3 is 13"),
    ],
    exit=[
        dict(wide=True, prompt="Count on: 10, 11, 12. Say what comes next.", svg=ntrack(10, 13, s=96, hide=(13,)), work="",
             a="13: 10, 11, 12, 13"),
    ],
)

finish(L, [
    wb("cube", "last month"),
    wb("full", "last term"),
    wb("pattern", "last week"),
    wb("double", "fluency"),
], "In this lesson we will count past 10. We will say what comes after.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 1 · Step 2 · Continue patterns beyond 10 (10-13)"
L["guide_url"] = "https://drive.google.com/file/d/1LeEk66yBf3Yun9Z4ng8SxorVSAyLSNHz/view"
L["guide"] = gdict(
    one="Counting keeps going past 10 in the same order: 11, 12, 13. Children say: “11 comes after 10.” “13 is the next number.”",
    dnm="say the numbers in order and count on from the given number. Do not start again at 1.",
    model="A number track 1 to 13 (and a bead string): point and count on.",
    avoid="Counting past 13. Writing numerals: the focus is saying the order.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: the cube (3-D shapes), the full glass (capacity), the pattern (patterns), the double (doubles).",
    check=["Count on: 6, 7, 8, 9, what comes next?", "Show 12 as 10 and 2."],
    gate="if a child cannot count 0 to 10 in order, count on and back to 10 on a number track before asking what comes after 10.",
    words=[("after", "the next number when we count"), ("next", "the number that comes now"), ("pattern", "it follows a rule: 1 more each time")],
    tw=["“What number comes after ___?”", "“Which number comes next?”", "“What pattern can you see?”", "“What do you notice about that number?”"],
    routine="Point to the number, count on, say it, move the counter.",
    ido=["Count around the circle: what comes after 10?", "After 12: the child who says 13 sits down."],
    ido_watch=("Says 12 after 10", "“Point and count: 10 ... the next one is 11.”"),
    wedo="The next number on a track, the pattern 10 and 1, 10 and 2, 10 and 3, the dice track game to 13, Eman makes a counting mistake.",
    wedo_watch=("Confuses after and before", "“After means the next one. Point that way.”"),
    youdo="Read each prompt aloud. A number track 1 to 13 and counters on the tables. Children point and say before they circle.",
    skip="Protect: what comes after 10 and the next number. Leave the missing number (★★) and drawing 13 (★★★) until after and next are secure.",
    exit_items=["Child counts on: “10, 11, 12, 13.”", "Child says: “13 comes after 12.”"],
    showcall="Point to 12 on the track. “What comes after 12? How do you know?” (13: I counted on 1)",
    stems=["“___ comes after ___.”", "“___ is the next number.”", "“I can see 1 ten and ___.”"],
    support="Build a cube train and point along it as you count on 11, 12, 13.",
    resources="WRM Reception Summer Block 1 Step 2 slides and adult-led ideas (counting around the circle, What's the time, Mr Wolf?, crates and balls, a 1 to 13 track with a 1 to 3 dice). Materials: a number track 1 to 13, a 1 to 3 dice, counters, ten frames, a puppet.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: hold a real cube and ball; pour water into a real glass.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: after, next, pattern.", point="After 10 we say 11, 12, 13.",
                       ell="Pre-teach: after (point forward along the track), next (step forward), pattern (10 and 1, 10 and 2, 10 and 3).",
                       student="“___ comes after ___.” Rehearse: choral, partner, on your own.",
                       tier2="Walk along a floor track and say each number.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count on and say the next number.",
            steps=["Point and say: 6, 7, 8, 9.", "Step to the gap.", "Say the next number: 10.", "Circle 10."],
            tools=[NT(1, 10, hide=[10], marker=9)],
            point="Count on: each number is 1 more. After 9 comes 10.", say="“What comes next? How do you know?”", ell="Frame: “10 comes next.”",
            tier2="Count on with fingers: 6, 7, 8, 9, 10.", watch="Circling 8. Response: “8 comes before 9. Count on from 9. What is next?”"),
        _gd(intro="In this problem we find 12: a full ten and 2.",
            steps=["Point to the full frame: 10.", "Count on: 11, 12.", "Circle 12."],
            tools=[TF(12)],
            point="12 is 10 and 2: the full frame is 10, then count on 2.", say="“How many in all? How do you know the full frame is 10?”", ell="Frame: “I can see 1 ten and 2.”",
            tier2="Build it with real counters.", watch="Circling 2. Response: “Count the full frame too: 10. Then 11, 12.”",
            stuck="Gate: if a child cannot count to 10 in order, count on and back to 10 every day first."),
    ],
    ido=[
        _gd(intro="In this problem we say what comes after 10.",
            steps=["Each child says one number.", "Stop at 10.", "Point to the next one.", "Say: “11 comes after 10.”"],
            tools=[NT(hide=[11], marker=10)],
            point="11 comes after 10: it is 1 more than 10, a full ten and 1.", say="“What comes after 10? How do you know?”", student="“11 comes after 10.”",
            ell="Point forward on the track for “after”.", tier2="Walk from 10 to 11 on a floor track.",
            watch="Saying 12. Response: “After means just 1 more: 10 ... 11.”"),
        _gd(intro="In this problem we say what comes after 12.",
            steps=["Count around: 10, 11, 12.", "Say the next number: 13.", "The child who says 13 sits down."],
            tools=[NT(hide=[13], marker=12)],
            point="13 comes after 12. It is 1 more than 12: a ten and 3.", say="“Who says 13? Why 13?”", student="“13 comes after 12.”",
            ell="Stress “thir-teen”.", tier2="Hold a number card for your number.",
            watch="Saying “thirty”. Response: “Thir-teen: a ten and 3. Say it with me.”"),
    ],
    wedo=[
        _gd(intro="In this problem we find the next number.",
            steps=["Point and count: 9, 10, 11, 12.", "Stop at the gap.", "Say: “13 is the next number.”"],
            tools=[NT(9, 13, hide=[13], marker=12)],
            point="The next number is 1 more: after 12 comes 13.", say="“Which number comes next? How do you know?”", student="“13 is the next number.”",
            ell="Forced choice: “12 or 13?”", tier2="Move a counter along the track.",
            watch="Going back to 1. Response: “Start on 12. Count on 1: 13.”"),
        _gd(intro="In this problem we see the pattern 10 and 1, 10 and 2, 10 and 3.",
            steps=["Point to the full frame: 10.", "Count the blue counters: 1, 2, 3.", "Say: “10 and 1 is 11.”", "Say 12 and 13 the same way."],
            tools=[TF(11), TF(13)],
            point="After a full ten the ones go 1, 2, 3 again: 10 and 1 is 11, 10 and 2 is 12, 10 and 3 is 13.", say="“What pattern can you see? What changes each time?”", student="“10 and 2 is 12.”",
            ell="Frame: “I can see 1 ten and ___.”", tier2="Build each row with counters.",
            watch="Counting the full frame each time. Response: “It is full: 10. It does not change. Count on.”"),
        _gd(intro="In this problem we roll the dice and count on.",
            steps=["Put a counter on 10.", "Roll the dice: 3.", "Count on: 11, 12, 13.", "Say where you land."],
            tools=[NT(1, 13, marker=10), {"k": "dice", "n": 1, "value": 3}],
            point="Count on the number we roll: each jump is 1 more.", say="“Where do you land? How do you know?”", student="“I land on 13.”",
            ell="Count each jump aloud.", tier2="Roll a 1 or 2 first, then roll again.",
            watch="Counting the square you are on. Response: “That square is already counted. Jump to the next square first.”"),
        _gd(intro="In this problem we fix Eman's counting.",
            steps=["Listen: 10, 11, 13.", "Count along the track: 10, 11, 12, 13.", "Find the gap: 12.", "Say: “12 comes after 11.”"],
            tools=[NT(9, 13, hide=[12])],
            point="Numbers keep the same order, each 1 more: 10, 11, 12, 13. We cannot skip one.", say="“Did Eman count right? How do you know?”", student="“12 is missing.”",
            ell="Thumbs up or down: right or wrong?", tier2="Point to each number as you count.",
            watch="Missing the error. Response: “Count with me. Each number is 1 more. Which number did Eman miss?”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the number after 11.",
            steps=["Point and say: 9, 10, 11.", "Step to the gap.", "Circle 12."],
            tools=[NT(1, 13, hide=[12], marker=11)],
            point="12 comes after 11: 1 more than 11, a ten and 2.", ell="Frame: “12 comes after 11.”", tier2="Step along a floor track.",
            tell="“Count on 1.”", watch="Circling 10. Response: “10 is before 11. After means the next one: 1 more.”"),
        _gd(intro="In this problem we count on to 13.",
            steps=["Point and say: 10, 11, 12.", "Say the next number.", "Circle 13."],
            tools=[NT(9, 13, hide=[13], marker=12)],
            point="13 comes after 12: 1 more than 12.", ell="Frame: “13 is the next number.”", tier2="Move a counter along the track.",
            tell="“What comes after 12?”", watch="Circling 10. Response: “Count on, not back. 12 and 1 more?”"),
        _gd(intro="In this problem we find the missing number.",
            steps=["Count along: 9, 10.", "Stop at the gap.", "Say: 11.", "Circle 11."],
            tools=[NT(9, 13, hide=[11])],
            point="★★ Find the missing number: each number is 1 more than the one before. 11 is 1 more than 10.", ell="Forced choice: “10 or 11?”", tier2="Count on a full number track first.",
            tell="“Say every number.”", watch="Circling 10. Response: “10 is before the gap. Count on 1 from 10: 11.”"),
        _gd(intro="In this problem we draw the counters for 13.",
            steps=["Say: 10 and 1, 10 and 2.", "Say: 10 and 3.", "Draw 3 counters."],
            tools=[TF(13)],
            point="★★★ 10 and 1, 10 and 2, 10 and 3: each frame has 1 more. 13 is 10 and 3.", ell="Frame: “10 and 3 is 13.”", tier2="Put real counters on the frame first.",
            tell="“The ten stays full. 1 more each time.”", watch="Drawing 13 counters. Response: “The ten is full. Draw just the extra ones.”",
            reveals="Sees 11, 12, 13 as a ten and 1, 2, 3. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we count on from 10 and say what comes next.",
            steps=["Point to 10.", "Count on: 10, 11, 12.", "Say: “13 comes after 12.”"],
            tools=[NT(10, 13, hide=[13])],
            point="Count on from 10: each number is 1 more. After 12 comes 13.", reveals="Counts on from 10 and says 13. Note who restarts at 1.",
            ell="Frame: “___ comes after ___.”", tier2="Allow pointing on the track.",
            watch="Saying 14 or 12. Note it; do not correct during the exit ticket."),
    ],
)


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


def _after(n, a=9, b=13):
    """what comes after n (n + 1), counted on along a track and built as 10 and some more."""
    m = n + 1
    return _S([f"Build {n} with cubes: a train of 10 and {n - 10} more." if n >= 10 else f"Build a cube train of {n}.", f"Add 1 more cube. Count on from {n}: {m}."],
              [f"Point to {n} on the number track.", f"Step 1 box on: {m}."],
              f"“{m} comes after {n}. It is 1 more.” Counting keeps going in the same order.",
              [NT(a, b, marker=n, hide=[m]), TF(m) if m > 10 else {"k": "tenframe", "count": m}])


_add26(L, {
    "prereq": [_after(9, 1, 10),
               _S(["Put 10 counters in one ten frame and 2 in the next.", "Say “10” for the full frame. Count on: 11, 12."], ["Point to the full frame: 10.", "Count on the 2 more: 11, 12. Circle 12."],
                  "“10 and 2 is 12.” A full frame is 10, so we do not count it in ones.", [TF(12), NT(8, 13, marker=10, hide=[12])])],
    "ido": [_S(["Stand in a circle. Each child says the next number.", "At 10, the next child says 11.", "Check on a floor number track."],
               ["Point along the number track: 8, 9, 10.", "The next box is 11."], "“11 comes after 10.”", [NT(8, 13, marker=10, hide=[11]), TF(11)]),
            _S(["Count around the circle from 10: 10, 11, 12.", "The next child says 13 and sits down."],
               ["Point along the number track: 10, 11, 12.", "The next box is 13."], "“13 comes after 12.”", [NT(10, 13, marker=12, hide=[13]), TF(13)])],
    "wedo": [_after(12),
             _S(["Make 10 and 1, 10 and 2, 10 and 3 with counters in ten frames.", "Say each one: 11, 12, 13."],
                ["Point to the full frame in each row: 10.", "Count the extra counters: 1, 2, 3. 1 more each time."],
                "“10 and 1 is 11. 10 and 2 is 12. 10 and 3 is 13.” Each number is 1 more.", [TF(11), TF(12), TF(13)]),
             _S(["Put a counter on 10 on a floor number track.", "Roll the dice: 3. Step on 3 boxes: 11, 12, 13.", "Do not count the box you are on."],
                ["Draw 3 jumps on the number track from 10.", "Land on 13."], "“I am on 10. I count on 3: 11, 12, 13.”",
                [NT(1, 13, marker=10, jumps=[[10, 11, ""], [11, 12, ""], [12, 13, ""]]), {"k": "dice", "n": 1, "value": 3}]),
             _S(["Lay number cards 9 to 13 in a line, without 12.", "Count along: 10, 11, ... the gap!", "Put the 12 card in the gap."],
                ["Point to each box on the track.", "11, then 12, then 13. Write 12 in the gap."], "“12 comes after 11. Eman missed 12.”",
                [NT(9, 13, hide=[12]), {"k": "numcards", "from": 9, "to": 13, "hide": [12]}])],
    "youdo": [_after(11, 9, 12), _after(12, 10, 13),
              _S(["Lay number cards 9 to 13 with 11 face down.", "Count along: 9, 10, ... Turn it over: 11."], ["Point to 10 on the track.", "Step 1 box on: 11. Circle 11."],
                 "“11 comes after 10 and before 12.”", [NT(9, 13, hide=[11]), {"k": "numcards", "from": 9, "to": 13, "hide": [11]}]),
              _S(["Fill one ten frame with 10 counters.", "Put 3 counters in the next frame.", "Say “10” and count on: 11, 12, 13."],
                 ["Draw 3 counters in the empty frame.", "10 and 3 is 13."], "“10 and 3 is 13.”", [TF(13), {"k": "bundles", "tens": 1, "ones": 3}])],
    "exit": [_S(["Walk along a floor number track from 9.", "Say each number as you step: 10, 11, 12, 13."], ["Point to 10 on the track.", "Step on: 11, 12, 13."],
                "“10, 11, 12, 13. 13 comes after 12.”", [NT(10, 13, marker=12, hide=[13]), TF(13)])],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the cube.", steps=["Look at the 3 shapes.", "Find the shape with flat square faces.", "Circle the cube."],
          point="A cube has 6 flat square faces. A sphere is round all over.", ell="Frame: “This is a cube. It has flat faces.”", tier2="Hold a real cube, ball and tin.",
          watch="Circling the cylinder. Response: “Does it have square faces all around?”", tools=[{"k": "shapes3d", "shapes": ["sphere", "cube", "cylinder"]}],
          support=_S(["Hold a real cube, ball and tin.", "Feel the flat faces. The cube has squares on every side."], ["Point to a square face on each shape.", "Circle the cube."],
                     "“A cube has flat square faces.”", [{"k": "shapes3d", "shapes": ["sphere", "cube", "cylinder"], "show": ["faces2d"]}])),
    _gd26(intro="In this box we find the full glass.", steps=["Look at both glasses.", "Find the glass filled to the top.", "Circle it."],
          point="Full means filled to the top. Nearly empty has only a little.", ell="Frame: “This glass is full.”", tier2="Pour water into a real glass.",
          watch="Circling the nearly empty glass. Response: “Is the water at the top?”", tools=[{"k": "jug", "scale": False, "jugs": [0.2, 1]}],
          support=_S(["Pour a little water into a glass.", "Keep pouring to the top: full."], ["Point to the water line in each glass.", "To the top: full. Circle it."],
                     "“Full is to the top.”", [{"k": "jug", "scale": False, "jugs": [0.2, 1]}])),
    _gd26(intro="In this box we find the pattern.", steps=["Look at both strips.", "Say each strip aloud.", "Circle the one that repeats."],
          point="A pattern repeats in the same order: circle, triangle, circle, triangle.", ell="Frame: “Circle, triangle. It repeats.”", tier2="Build it with real shapes.",
          watch="Circling the jumbled strip. Response: “Say it aloud. Does it repeat?”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 0, "items": "shapes"}],
          support=_S(["Lay out circle, triangle, circle, triangle with real shapes.", "Say it aloud. Point to the part that repeats."], ["Ring each circle, triangle pair.", "The same each time: a pattern."],
                     "“Circle, triangle, again and again. It is a pattern.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 0, "items": "shapes"}])),
    _gd26(intro="In this box we find the double.", steps=["Look at each ladybug.", "Count the spots on each wing.", "Circle 3 and 3."],
          point="A double has the same number on both sides: 3 and 3.", ell="Frame: “3 and 3 is a double.”", tier2="Put counters on each wing.",
          watch="Circling 3 and 2. Response: “Are both wings the same?”", tools=[{"k": "dice", "n": 2, "values": [3, 3], "doubles": True}],
          support=_S(["Put 3 counters on each wing of a paper ladybug.", "Match them one to one: none left over."], ["Draw a line from each spot to a spot on the other wing.", "All match: a double."],
                     "“Same on both wings: a double.”", [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}, {"k": "dice", "n": 2, "values": [3, 3], "doubles": True}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_TT = lambda n: b.TF(10, n, frames=2)
set_best(L, {
    "warm": [
        [b.S3("sphere", "cube", "cylinder", show=["faces2d"], hide=True), b.HUNT(["dice", "ball", "tin"], ["cube"], ask="cube")],
        [b.JUG(0.2, 1), b.POUR(["glass", "glass"], [0.2, 1], ask="full")],
        [b.PAT("AB", repeats=2, blanks=0, items="shapes"), b.PAT("AB", repeats=2, blanks=0, items="colors")],
        [b.DI(3, 3, doubles=True), b.DC(6, "domino", parts=[3, 3]), b.ML(3, 3)],
    ],
    "prereq": [
        [b.NT(1, 10, marker=9, hide=[10]), b.TF(9), b.NC(6, 10, hide=[10])],
        [_TT(2), b.RK(12), b.NT(8, 13, marker=10, hide=[12])],
    ],
    "ido": [
        [b.NT(8, 13, marker=10, hide=[11]), _TT(1), b.RK(11)],
        [b.NT(10, 13, marker=12, hide=[13]), _TT(3), b.NC(10, 13, hide=[13])],
    ],
    "wedo": [
        [b.NT(9, 13, marker=12, hide=[13]), b.CT(10, 2), _TT(3)],
        [_TT(1), _TT(3), b.RK(12)],
        [b.NT(1, 13, marker=10, jumps=[[10, 11, ""], [11, 12, ""], [12, 13, ""]]), b.DI(3), {"k": "numberline", "from": 8, "to": 13, "marks": [10], "jumps": [[10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"]]}],
        [b.NC(9, 13, hide=[12]), b.NT(9, 13, hide=[12]), _TT(2)],
    ],
    "youdo": [
        [b.NT(9, 12, marker=11, hide=[12]), b.CT(10, 1), _TT(2)],
        [b.NT(10, 13, marker=12, hide=[13]), _TT(3), b.RK(13)],
        [b.NC(9, 13, hide=[11]), b.NT(9, 13, hide=[11]), _TT(1)],
        [_TT(3), b.CT(10, 3), b.RK(13)],
    ],
    "exit": [
        [b.NT(10, 13, marker=12, hide=[13]), b.NC(10, 13, hide=[13]), _TT(3)],
    ],
})
set_support_tools(L, {
    "warm": [(b.S3("sphere", "cube", "cylinder", show=["faces2d"]), b.HUNT(["dice", "ball", "tin"], ["cube"])), (b.POUR(["glass"], [0.2], ask="full"), b.JUG(0.2, 1)),
             (b.PAT("AB", repeats=2, blanks=0, items="shapes"), b.PAT("AB", repeats=2, blanks=0, items="shapes")), (b.ML(3, 3, "spot", "spot"), b.DC(6, "domino", parts=[3, 3]))],
    "prereq": [(b.CT(9), b.NT(1, 10, marker=9, hide=[10])), (_TT(2), b.NT(8, 13, marker=10, hide=[12]))],
    "ido": [(b.NT(8, 13, marker=10, hide=[11]), b.NT(8, 13, marker=10, hide=[11])), (b.NT(10, 13, marker=12, hide=[13]), _TT(3))],
    "wedo": [(b.CT(10, 3), b.NT(9, 13, marker=12, hide=[13])), ([_TT(1), _TT(3)], [_TT(1), _TT(3)]), (b.DI(3), b.NT(1, 13, marker=10, jumps=[[10, 11, ""], [11, 12, ""], [12, 13, ""]])),
             (b.NC(9, 13, hide=[12]), b.NT(9, 13, hide=[12]))],
    "youdo": [(b.CT(10, 2), b.NT(9, 12, marker=11, hide=[12])), (b.CT(10, 3), b.NT(10, 13, marker=12, hide=[13])), (b.NC(9, 13, hide=[11]), b.NT(9, 13, hide=[11])), (_TT(3), _TT(3))],
    "exit": [(b.NT(10, 13, marker=12, hide=[13]), b.NT(10, 13, marker=12, hide=[13]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the cube.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the cube (in the middle)', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube', 'cylinder'], 'show': ['faces2d'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the full glass.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the full glass (on the right)', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 1]}),
        dict(mode='point', prompt='Point to the pattern.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top strip (circle, triangle, circle, triangle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 0, 'repeats': 2}),
        dict(mode='point', prompt='Point to the double.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the ladybug with 3 and 3 (on the right)', tool={'k': 'dice', 'n': 2, 'values': [3, 3], 'doubles': True}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 9, 'hide': [10]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[11, 12, 13], answer=12, correct_when='Points to or taps 12: 12 (10 and 2)', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
    ],
    "ido": [
        dict(mode='tap', card='number', prompt='Point to the number that comes after 10.', choices=[10, 11, 12], answer=11, correct_when='Points to or taps 11: 11. “11 comes after 10.”', tool={'k': 'numbertrack', 'from': 8, 'to': 13, 'marker': 10, 'hide': [11]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 12.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13. “13 comes after 12.”', tool={'k': 'numbertrack', 'from': 10, 'to': 13, 'marker': 12, 'hide': [13]}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13. “13 is the next number.”', tool={'k': 'numbertrack', 'from': 9, 'to': 13, 'marker': 12, 'hide': [13]}),
        dict(mode='say', prompt='What do you notice?', frame='It is ___.', correct_when='Says it (or points while the adult says it): 11, 12, 13: a full ten and 1 more each time', tool={'k': 'tenframe', 'count': 10, 'count2': 1, 'frames': 2}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Counts on from 10 for the roll. For a roll of 3: 11, 12, 13', tool={'k': 'numbertrack', 'from': 1, 'to': 13, 'marker': 10, 'jumps': [[10, 11, ''], [11, 12, ''], [12, 13, '']]}),
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[11, 12, 14], answer=12, correct_when='Points to or taps 12: 12 is missing: 10, 11, 12, 13', tool={'k': 'numcards', 'from': 9, 'to': 13, 'hide': [12]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number that comes after 11.', choices=[11, 12, 13], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'numbertrack', 'from': 9, 'to': 12, 'marker': 11, 'hide': [12]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number that comes after 12.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the 13 card): 13', tool={'k': 'numbertrack', 'from': 10, 'to': 13, 'marker': 12, 'hide': [13]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number that comes after 10.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the 11 card): 11', tool={'k': 'numcards', 'from': 9, 'to': 13, 'hide': [11]}),
        dict(mode='build', prompt='Put the counters for 13.', correct_when='Builds it: 3 counters in the empty frame: 10 and 3 is 13', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number that comes after 12.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the 13 card): 10, 11, 12, 13', tool={'k': 'numbertrack', 'from': 10, 'to': 13, 'marker': 12, 'hide': [13]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
# decision 7: a partly worked We Do 1 (the I Do 1 type): the children have counted 9, 10, 11; students say the next number
add_problem(L, "wedo", dict(prompt="The children count. What comes after 11?", svg=kids_count([9, 10, 11, "?"], h=130, gap=110),
                            work=_fr("9, 10, 11 ... After 11 comes ___."), a="12. “12 comes after 11.”",
                            notes="Partly worked: the count 9, 10, 11 is already said. Students say the next number: 12. All say: '12 comes after 11.'"),
            dict(intro="In this problem we finish the last step.", point="Counting keeps going in the same order: after 11 comes 12. 12 is 10 and 2.",
                 steps=["Read the count with the class: 9, 10, 11.", "Point to the next child.", "Say: “12 comes after 11.”"],
                 say="“9, 10, 11 ... What comes next?”", student="“12 comes after 11.”",
                 ell="Frame: “___ comes after 11.”", tier2="Step along a floor number track: 9, 10, 11, 12.",
                 watch="Saying 13 or 21. Response: “Say it with me from 9: 9, 10, 11 ... 12.”",
                 stuck="Reteach the prerequisite: count to 10 and say what comes next. Count 7, 8, 9 on a track and step to 10.", tools=[NT(9, 13, marker=11, hide=[12]), TF(12)]),
            _after(11, 9, 13), best=[b.NT(9, 13, marker=11, hide=[12]), _TT(2), b.RK(12)], tools=(b.CT(10, 2), b.NT(9, 13, marker=11, hide=[12])),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that comes after 11.', choices=[11, 12, 13], answer=12,
                          correct_when='Points to or taps 12: 12. “12 comes after 11.”', tool={'k': 'numbertrack', 'from': 9, 'to': 13, 'marker': 11, 'hide': [12]}), at=0)
# decision 7: 3 ★ problems of one type in a row (what comes next, circle it): after 11, after 12, and a new after 10
add_problem(L, "youdo", dict(stars=1, prompt="Circle the number that comes after 10.", svg=stack(ntrack(8, 11, s=78, hide=(11,)), cards([9, 11], w=90, h=104, fs=62, gap=70), gap=36, write=True),
                             a="11 (on the right)"),
            dict(intro="In this problem we find the number after 10.", steps=["Count along the track: 8, 9, 10.", "Say the next number: 11.", "Circle 11."],
                 tools=[NT(8, 11, marker=10, hide=[11]), TF(11)], point="★ After 10 comes 11: 10 and 1 more.", ell="Frame: “11 comes after 10.”",
                 tier2="Step along a floor number track.", tell="“Count along, then say the next number.”", watch="Circling 9. Response: “9 comes before 10. What comes after?”",
                 stuck="Reteach the prerequisite: count to 10 and say what comes next. Count 7, 8, 9 on a track and step to 10."),
            _after(10, 8, 11), best=[b.NT(8, 11, marker=10, hide=[11]), _TT(1), b.RK(11)], tools=(b.CT(10, 1), b.NT(8, 11, marker=10, hide=[11])),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that comes after 10.', choices=[9, 10, 11], answer=11,
                          correct_when='Points to or taps 11: 11', tool={'k': 'numbertrack', 'from': 8, 'to': 11, 'marker': 10, 'hide': [11]}), at=2)
_N = "Reteach the prerequisite: count to 10 and say what comes next. Count 7, 8, 9 on a track and step to 10."
_T = "Reteach the prerequisite: 10 and some more. Fill a ten frame, then add 1, 2 or 3 counters and count on from 10."
fill_teacher(L, {
    "prereq": [(None, _N), (None, None)],
    "ido": [(None, _N), (None, _N)],
    "wedo": [(None, None), (None, _N), (None, _T), (None, "Reteach the prerequisite: count on from a number. Put a counter on 10 and step 1, 2."), (None, _N)],
    "youdo": [(None, _N), (None, _N), (None, _N), (None, "Reteach the prerequisite: find a gap in a count. Lay number cards 9 to 12 with one face down."), (None, _T)],
    "exit": [("“Say what comes after 10. Then count on: 11, 12 ...”", _N)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "what comes next" problems
