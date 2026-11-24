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
        vocab=[("after", "the next number when we count"), ("next", "the number that comes now"), ("pattern", "it repeats: 10 and 1, 10 and 2, 10 and 3")],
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
        dict(prompt="Which number comes next? 11, 12, ...", svg=ntrack(9, 13, s=84, hide=(13,)),
             a="13. “13 is the next number.”",
             notes="Point and count along the track: '9, 10, 11, 12.' ASK: 'Which number comes next?' A child points to the gap. "
                   "All say: '13 is the next number.'"),
        dict(prompt="What do you notice? 10 and 1, 10 and 2, 10 and 3.", svg=_rows((11, 12, 13), s=40),
             a="11, 12, 13: a full ten and 1 more each time",
             notes="Point to the full ten frame in each row: 'ten.' Then the blue counters: '1, 2, 3.' SAY: '10 and 1 is 11. 10 and 2 is 12. 10 and 3 is 13.' "
                   "ASK: 'What pattern can you see?' (1 more each time)"),
        dict(prompt="Roll the dice. Count on to 13.", svg=ntrack(1, 13, s=60, ring=(10,)),
             a="from 10, roll 2: 11, 12. Land on 12",
             notes="Play the track game: a counter on 10. Roll a 1 to 3 dice: 2. Count on: '11, 12.' Do not count the square you are on. "
                   "ASK: 'What do you need to roll to get to 13?' (1) The first to land on 13 wins."),
        dict(prompt="Tiny counts: 10, 11, 13. Fix it.", svg=ntrack(9, 13, s=84, hide=(12,), q=True),
             a="12 is missing: 10, 11, 12, 13",
             notes="SAY: 'Tiny the puppet counts: 10, 11, 13.' ASK: 'Is that right?' Children count along: '10, 11, 12, 13.' "
                   "A child shows Tiny the gap: '12 comes after 11.'"),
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
        dict(wide=True, prompt="Say what comes after 10. Count on: 11, 12, ___.", svg=ntrack(9, 13, s=96, hide=(11, 13)), work="",
             a="11 comes after 10; 11, 12, 13"),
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
    words=[("after", "the next number when we count"), ("next", "the number that comes now"), ("pattern", "it repeats: 10 and 1, 10 and 2, 10 and 3")],
    tw=["“What number comes after ___?”", "“Which number comes next?”", "“What pattern can you see?”", "“What do you notice about that number?”"],
    routine="Point to the number, count on, say it, move the counter.",
    ido=["Count around the circle: what comes after 10?", "After 12: the child who says 13 sits down."],
    ido_watch=("Says 12 after 10", "“Point and count: 10 ... the next one is 11.”"),
    wedo="The next number on a track, the pattern 10 and 1, 10 and 2, 10 and 3, the dice track game to 13, Tiny the puppet makes a counting mistake.",
    wedo_watch=("Confuses after and before", "“After means the next one. Point that way.”"),
    youdo="Read each prompt aloud. A number track 1 to 13 and counters on the tables. Children point and say before they circle.",
    skip="Protect: what comes after 10 and the next number. Leave the missing number (★★) and drawing 13 (★★★) until after and next are secure.",
    exit_items=["Child says: “11 comes after 10.”", "Child counts on: “11, 12, 13.”"],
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
            point="12 is 10 and 2: the full frame is 10, then count on 2.", say="“How many altogether? How do you know the full frame is 10?”", ell="Frame: “I can see 1 ten and 2.”",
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
            steps=["Put a counter on 10.", "Roll the dice: 2.", "Count on: 11, 12.", "Say where you land."],
            tools=[NT(1, 13, marker=10), {"k": "dice"}],
            point="Count on the number we roll: each jump is 1 more.", say="“Where do you land? How do you know?”", student="“I land on 12.”",
            ell="Count each jump aloud.", tier2="Roll a 1 or 2 only.",
            watch="Counting the square you are on. Response: “That square is already counted. Jump to the next square first.”"),
        _gd(intro="In this problem we fix Tiny's counting.",
            steps=["Listen: 10, 11, 13.", "Count along the track: 10, 11, 12, 13.", "Find the gap: 12.", "Say: “12 comes after 11.”"],
            tools=[NT(9, 13, hide=[12])],
            point="Numbers keep the same order, each 1 more: 10, 11, 12, 13. We cannot skip one.", say="“Did Tiny count right? How do you know?”", student="“12 is missing.”",
            ell="Thumbs up or down: right or wrong?", tier2="Point to each number as you count.",
            watch="Missing the error. Response: “Count with me. Each number is 1 more. Which number did Tiny miss?”"),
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
        _gd(intro="In this problem we say what comes after 10 and count on.",
            steps=["Point to 10.", "Say: “11 comes after 10.”", "Count on: 11, 12, 13."],
            tools=[NT(9, 13, hide=[11, 13])],
            point="Say the number after 10 and keep counting on: each number is 1 more.", reveals="Says 11 after 10 and counts on to 13. Note who restarts at 1.",
            ell="Frame: “___ comes after ___.”", tier2="Allow pointing on the track.",
            watch="Saying 12 after 10. Note it; do not correct during the exit ticket."),
    ],
)
