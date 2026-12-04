"""PK4 · Verbal counting beyond 20 (WRM Reception Summer Block 1 Step 5).
Sources: the teaching slides (the class sings "Catch, catch, catch a fish" and catches sea creatures in a net: How
many fish did we catch? 27 fish, 18 crabs, 21 starfish), the step page (notes and guidance, key questions, sentence
stems "___ comes after ___", "___ comes before ___", "I will start counting from ___"; adult-led learning: number
ping pong, the fishing rhyme, tap-a-leg to 30, a dice game taking objects from three ten frames) and its Guide D
teaching guide. Sea creatures are drawn in rows of 5 so children can touch and count. All pictures are redrawn."""
from defs._pk_a import side, stack, caption
from defs._pk_b7 import (wb, V, W4, finish, attach, warm_guide, gdict, _gd, rows5, net, ntrack, cards, teacher_kids)

NT = lambda a=1, b=30, **k: {"k": "numbertrack", "from": a, "to": b, **k}
HS = lambda **k: {"k": "hundred", "window": [1, 30], **k}
CT = lambda n: {"k": "counters", "n": n, "color": "red", "rows": 5}

L = dict(
    id="PK_Verbal_counting_beyond_20", warm_h=30, check_h=46,
    tools=["numbertrack", "hundred", "counters", "tenframe"],
    grade="PK4",
    title="Verbal counting beyond 20",
    ican="I can count past 20.",
    ccss="K.CC.A.1",
    wrm="WRM Reception · Summer Block 1 · Step 5",
    warm_domains=["Length", "Patterns", "Shapes", "Numbers to 20"],
    prereq=[
        dict(q=f'Count the fish. Circle how many.{V(stack(rows5("fish", 17, s=54, per=6), cards([16, 17, 18], w=80, h=92, fs=52, gap=40), gap=26))}',
             a="17", slide="Count the fish. Circle how many."),
        dict(q=f'Circle what comes after 19.{V(stack(ntrack(16, 20, s=66, hide=(20,)), cards([20, 10], w=90, h=104, fs=60, gap=60), gap=36))}',
             a="20", slide="16, 17, 18, 19 ... Circle what comes after 19."),
    ],
    intro=dict(
        vocab=[("count on", "keep going: 20, 21, 22"), ("after", "the next number"), ("in all", "the whole amount")],
        svg=ntrack(18, 24, s=84, ring=(21,)),
        rule="After 20 we keep counting: 21, 22, 23.",
        stem="___ comes after ___.",
    ),
    ido=[
        dict(prompt="Catch, catch, catch a fish! Count the fish.", svg=rows5("fish", 27, s=60),
             a="27. “... 20, 21, 22, 23, 24, 25, 26, 27.”",
             notes="Sing the rhyme: 'Catch, catch, catch a fish, hook it on your line. Reel it, reel it, reel it in, this one will be mine.' "
                   "Count the fish together, touching each row: '1, 2, 3 ...' Slow down at 20: 'twenty ... twenty-one, twenty-two.' SAY: 'It keeps going!' (27)"),
        dict(prompt="Count the crabs.", svg=rows5("crab", 18, s=60),
             a="18",
             notes="Sing again with crabs. Count each crab once, one row at a time. ASK: 'Did we get past 20?' (no: 18) "
                   "Frame: 'There are ___ crabs.'"),
    ],
    wedo=[
        dict(prompt="Count the starfish.", svg=rows5("starfish", 21, s=60),
             a="21. “21 comes after 20.”",
             notes="Count the starfish together. Stop at 20. ASK: 'What comes after 20?' (21) "
                   "SAY the full name: 'twenty-one', not 'twenty, one'."),
        dict(prompt="Number ping pong: I say 22. You say the next number.", svg=teacher_kids(22, "?", h=170),
             a="23",
             notes="Play ping pong: you say a number, the class says the next one. Go back and forth: '22?' '23!' '24?' '25!' "
                   "Change the start number: 18, 25, 27."),
        dict(prompt="Start at 23. Keep counting.", svg=ntrack(23, 30, s=80, ring=(23,)),
             a="23, 24, 25, 26, 27, 28, 29, 30",
             notes="Sit in a circle with legs out. Start at 23 and tap one leg for each number. SAY: 'I will start counting from 23.' "
                   "Slow down at 20. A child points along the track."),
        dict(prompt="Count back from 25.", svg=ntrack(20, 25, s=90, ring=(25,)),
             a="25, 24, 23, 22, 21, 20",
             notes="Point to 25 and count back along the track together. ASK: 'What comes before 21?' (20) "
                   "Frame: '___ comes before ___.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the fish. Circle how many.", svg=stack(rows5("fish", 22, s=56), cards([20, 22, 12], w=80, h=92, fs=52, gap=26), gap=30, write=True),
             a="22 (in the middle)"),
        dict(stars=1, prompt="Circle what comes after 26.", svg=stack(ntrack(23, 27, s=72, hide=(27,)), cards([27, 72], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="27"),
        dict(stars=2, prompt="Count the shells. Circle how many.", svg=stack(rows5("shell", 25, s=52), cards([24, 25, 52], w=80, h=92, fs=52, gap=26), gap=30, write=True),
             a="25 (in the middle)"),
        dict(stars=3, prompt="Find the missing number. Circle it.", svg=stack(ntrack(22, 27, s=70, hide=(25,)), cards([52, 25], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="25 (on the right)"),
    ],
    exit=[
        # picture fixes (4 Dec): number cards to circle (as in Extra 2); counting on aloud from 18 stays in the teacher note
        dict(wide=True, prompt="What comes after 24? Circle it.", svg=stack(ntrack(18, 26, s=90, hide=(25,)), cards([25, 52], w=90, h=104, fs=62, gap=70), gap=36), work="",
             a="25 (on the left; 52 = the digits swapped). Then: count on from 18 aloud: 18, 19, 20, 21, 22, 23, 24, 25"),
    ],
)

finish(L, [
    wb("count9", "fluency"),
    wb("square4", "last term"),
    wb("longer", "last term"),
    wb("teen16", "last week"),
], "In this lesson we will count past 20. We will say what comes after.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 1 · Step 5 · Verbal counting beyond 20"
L["guide_url"] = "https://drive.google.com/file/d/14KZBcwy7CKbx9oTZuOZwcSX-PpqShCt8/view"
L["guide"] = gdict(
    one="Counting keeps going past 20 in the same order. Children say each number out loud: “20, 21, 22, 23 ...” and “___ comes after ___.”",
    dnm="do not stop or start again at 20. Say the full names: “twenty-one, twenty-two”.",
    model="Real caught sea creatures counted one at a time; a number track 1 to 30 to point along.",
    avoid="Writing 2-digit numbers or tens and ones: this is counting out loud.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 9 counters (fluency), the shape with 4 sides (shapes), the longer ribbon (length), 16 as 10 and 6 (numbers to 20).",
    check=["Count 17 fish, touching each one.", "Say what comes after 19."],
    gate="if a child cannot count to 20 in order, keep counting to 20 every day before going past it.",
    words=[("count on", "keep going: 20, 21, 22"), ("after", "the next number"), ("in all", "the whole amount")],
    tw=["“What number comes after ___?”", "“What number comes before ___?”", "“What number shall we start counting from?”", "“Touch each one. How many in all?”"],
    routine="See it, touch it, say it (no writing).",
    ido=["Sing the rhyme; count 27 fish past 20.", "Count 18 crabs: one number for each crab."],
    ido_watch=("Stops or restarts at 20", "“Keep going: twenty, twenty-one, twenty-two ...”"),
    wedo="Count 21 starfish, number ping pong, tap-a-leg from 23 to 30, count back from 25.",
    wedo_watch=("Says “twenty-ten”", "Chant slowly: “twenty-eight, twenty-nine, thirty.”"),
    youdo="Read each prompt aloud. Children touch each picture as they count. A number track 1 to 30 on the tables.",
    skip="Protect: counting on past 20, one number for each object. Leave the shells (★★) and the missing number (★★★) until counting past 20 is secure.",
    exit_items=["On paper: “What comes after 24? Circle it.” (25)", "Then aloud: “Start at 18 and keep counting.” (18, 19, 20, 21, 22, 23 ...) “What comes before 30?” (29)"],
    showcall="Show one caught set. “Count them with me. How many in all?” Then: “What comes after 23?”",
    stems=["“___ comes after ___.”", "“___ comes before ___.”", "“I will start counting from ___.”"],
    support="Play number ping pong and tap-a-leg every day for extra counting past 20.",
    resources="WRM Reception Summer Block 1 Step 5 slides and adult-led ideas (the Catch a Fish rhyme, ping pong, tap-a-leg, three ten frames and a dice). Materials: toy sea creatures, a net or hoop, a number track 1 to 30, counters, three ten frames.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; trace the sides; lay real ribbons side by side.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: count on, after, in all.", point="After 20 we keep counting.",
                       ell="Pre-teach: count on (roll your hands forward), after (step forward), in all (sweep both arms round).",
                       student="“___ comes after ___.” Rehearse: choral count, partner count, on your own.",
                       tier2="Start counting at 18 so only the step past 20 is new.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count 17 fish.",
            steps=["Touch the first fish.", "Count along each row.", "Say the last number: 17.", "Circle 17."],
            tools=[CT(17)],
            point="Say one number for each fish, so each fish is counted once.", say="“Touch each one as you count.”", ell="Frame: “There are 17 fish.”",
            tier2="Put a counter on each fish.", watch="Counting a fish twice. Response: “Touch each one once.”"),
        _gd(intro="In this problem we say what comes after 19.",
            steps=["Point and say: 16, 17, 18, 19.", "Step to the gap.", "Circle 20."],
            tools=[NT(1, 20, hide=[20], marker=19)],
            point="Count on from 16: 17, 18, 19, 20. After 19 comes a new ten: twenty.", say="“What comes after 19?”", ell="Forced choice: “20 or 10?”",
            tier2="Count on with fingers from 16.", watch="Saying “ten-teen”. Response: “After 19 is twenty.”",
            stuck="Gate: if a child cannot count to 20, count to 20 every day before going past it."),
    ],
    ido=[
        _gd(intro="In this problem we count the fish.",
            steps=["Touch each fish once.", "Count along each row of 5.", "Slow down at 20.", "Say: 21, 22 ... 27."],
            tools=[CT(27), NT(1, 30)],
            point="Counting keeps going past 20: twenty-one, twenty-two. The ones come again: 1, 2, 3.", say="“It keeps going! After twenty comes twenty-one. How do you know?”", student="“There are 27 fish.”",
            ell="Choral count with you, touching each row.", tier2="Move each fish aside as it is counted.",
            watch="Stopping at 20. Response: “Keep going: twenty-one ...”"),
        _gd(intro="In this problem we count the crabs.",
            steps=["Touch each crab once.", "Count along each row.", "Say the last number: 18."],
            tools=[CT(18)],
            point="Count a new set and stop at the last crab. The last number tells how many.", say="“How many crabs?”", student="“There are 18 crabs.”",
            ell="Frame: “There are ___ crabs.”", tier2="Count one row at a time.",
            watch="Counting past 18. Response: “Stop when the crabs stop.”"),
    ],
    wedo=[
        _gd(intro="In this problem we count the starfish.",
            steps=["Count the rows of 5.", "Stop at 20.", "Say the next one: 21."],
            tools=[CT(21), NT(1, 30, marker=20)],
            point="21 comes after 20: twenty, then 1 more.", say="“What comes after 20?”", student="“21 comes after 20.”",
            ell="Say “twenty-one” slowly together.", tier2="Point along the track from 18.",
            watch="Saying “twenty, one”. Response: “Say it in one: twenty-one.”"),
        _gd(intro="In this problem we play number ping pong.",
            steps=["Listen: 22.", "Say the next number: 23.", "Keep going back and forth."],
            tools=[NT(20, 30, marker=22)],
            point="The next number is 1 more, so we go forward: after 22 comes 23.", say="“I say 22. You say?”", student="“23.”",
            ell="Point to yourself, then to the class.", tier2="Point to each number on the track.",
            watch="Saying 21. Response: “Next goes forward.”"),
        _gd(intro="In this problem we start at 23 and keep counting.",
            steps=["Say: “I will start counting from 23.”", "Tap a leg for each number.", "Slow down at 29.", "Stop at 30."],
            tools=[NT(20, 30, marker=23)],
            point="Count on from a number, not from 1. We already know the numbers before it. After 29 comes a new ten: 30.", say="“What number shall we start from?”", student="“I will start counting from 23.”",
            ell="Frame: “I will start counting from ___.”", tier2="Count only 23 to 26 first.",
            watch="Saying “twenty-ten” after 29. Response: “After 29 comes 30.”"),
        _gd(intro="In this problem we count back from 25.",
            steps=["Point to 25.", "Step back: 24, 23.", "Keep going to 20."],
            tools=[NT(30, 20, marker=25)],
            point="Count back: each number is 1 less. Before 21 comes 20.", say="“What comes before 21?”", student="“20 comes before 21.”",
            ell="Hand back for “before”.", tier2="Walk back along a floor track.",
            watch="Counting forward. Response: “Back goes down: 25, 24 ...”"),
    ],
    youdo=[
        _gd(intro="In this problem we count 22 fish.",
            steps=["Touch each fish once.", "Count the rows of 5.", "Keep going past 20.", "Circle 22."],
            tools=[CT(22), NT(1, 30)],
            point="Say one number for each fish and keep going past 20.", ell="Frame: “There are 22 fish.”", tier2="Put a counter on each fish.",
            tell="“One number for each fish.”", watch="Circling 12. Response: “Did you count past 20?”"),
        _gd(intro="In this problem we find the number after 26.",
            steps=["Point and say: 23, 24, 25, 26.", "Step forward.", "Circle 27."],
            tools=[NT(20, 30, hide=[27], marker=26)],
            point="Each step on the track is 1 more, so after twenty-six comes twenty-seven.", ell="Frame: “27 comes after 26.”", tier2="Forced choice: “27 or 72?”",
            tell="“Say the numbers. Then step forward.”", watch="Circling 72. Response: “Say it: twenty-seven. The 2 comes first.”"),
        _gd(intro="In this problem we count 25 shells.",
            steps=["Count each row of 5.", "Keep going past 20.", "Circle 25."],
            tools=[CT(25), NT(1, 30)],
            point="★★ Count 25 objects: one number for each, past 20. Twenty-five is written 2 then 5.", ell="Frame: “There are 25 shells.”", tier2="Cover the rows you have counted.",
            tell="“Touch each row.”", watch="Circling 52. Response: “Twenty-five: 2 then 5.”"),
        _gd(intro="In this problem we find the missing number.",
            steps=["Count along: 22, 23, 24.", "Stop at the gap.", "Say: 25.", "Circle 25."],
            tools=[NT(20, 30, hide=[25])],
            point="★★★ Count along the track. The gap is the number that comes next.", ell="Forced choice: “25 or 52?”", tier2="Count on a full track first.",
            tell="“Count, then find it.”", watch="Circling 52. Response: “Twenty-five: the 2 comes first.”",
            reveals="Counts on past 20 and reads 25. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we count on from 18.",
            steps=["Start at 18.", "Count on: 19, 20, 21 ...", "Stop at 24.", "What comes after 24? 25. Circle 25."],
            tools=[NT(18, 30, hide=[25], marker=18)],
            point="Count on across 20; say after and before in the 20s.", reveals="Counts 18 to 25 without stopping at 20; says 25 after 24 and 29 before 30. Note who restarts at 1.",
            ell="Frame: “___ comes after ___.”", tier2="Allow pointing along the track.",
            watch="Stopping at 20. Note it; do not correct during the exit ticket."),
    ],
)


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


def _CNT(n, item):
    """count a set: move each object into rows of 5 (ten frames), then say the last number."""
    return _S([f"Put a counter on each {item}, or use toy {item}.", "Move each one onto a ten frame as you say its number.", f"Fill a frame, then the next. Say the last number: {n}."],
              ["Touch each row of 5 in the picture.", "Keep counting past 20: twenty-one, twenty-two ...", f"Stop at the last one: {n}."],
              f"“One number for each {item}. The last number is how many: {n}.”", [CT(n), NT(1, 30, marker=n)] + ([{"k": "tenframe", "count": 10, "count2": n - 10}] if n <= 20 else [HS(shade=list(range(1, n + 1)))]))


_add26(L, {
    "prereq": [
        _CNT(17, "fish"),
        _S(["Stand on a floor number track at 16.", "Step and count: 17, 18, 19, 20."], ["Point to 16, 17, 18, 19 on the track.", "Say the next number: 20."],
           "“1 more than 19 is 20.”", [NT(10, 20, hide=[20], marker=19)]),
    ],
    "ido": [_CNT(27, "fish"), _CNT(18, "crabs")],
    "wedo": [
        _CNT(21, "starfish"),
        _S(["Take turns with a partner: you say 22, they say 23.", "Step along a floor track as you say each number."], ["Point to 22 on the track.", "Point to the next box: 23."],
           "“The next number is 1 more: after 22 comes 23.”", [NT(20, 30, marker=22)]),
        _S(["Sit with legs out. Start at 23.", "Tap one leg for each number up to 30."], ["Put a finger on 23 on the track.", "Move one box for each number to 30."],
           "“We start at 23. We do not go back to 1.”", [NT(20, 30, marker=23)]),
        _S(["Stand on 25 on a floor track.", "Step back one box for each number: 24, 23, 22, 21, 20."], ["Put a finger on 25 on the track.", "Move back one box at a time to 20."],
           "“Back is 1 less each time. Before 21 comes 20.”", [NT(30, 20, marker=25)]),
    ],
    "youdo": [
        _CNT(22, "fish"),
        _S(["Stand on 23 on a floor track.", "Step and count: 24, 25, 26, 27."], ["Point to 23, 24, 25, 26.", "Say the next number: 27."],
           "“After twenty-six comes twenty-seven: 2 then 7.”", [NT(20, 30, hide=[27], marker=26)]),
        _CNT(25, "shells"),
        _S(["Lay number cards 22 to 27 in a line with 25 turned over.", "Count along and say the hidden one."], ["Point to 22, 23, 24.", "Say the next number: 25."],
           "“After 24 comes 25: twenty-five, 2 then 5.”", [NT(20, 30, hide=[25], marker=24)]),
    ],
    "exit": [
        _S(["Stand on 18 on a floor track.", "Step and count on to 25."], ["Put a finger on 18.", "Move one box for each number. Say the one after 24."],
           "“After 24 comes 25.”", [NT(18, 30, hide=[25], marker=18)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["The top row is 5.", "Count on: 6, 7, 8, 9.", "Say: “9.”"],
        point="A full row is 5. Count on from 5: 6, 7, 8, 9.", ell="Count together: “5, 6, 7, 8, 9.”", tier2="Touch and count from 1.",
        watch="Counting the empty box. Response: “Count only the boxes with a counter.”", tools=[{"k": "tenframe", "count": 9}],
        support=_S(["Put 9 real counters on a ten frame.", "Count them off: 1 to 9."], ["Point to the full row: 5.", "Count on: 6, 7, 8, 9."],
                   "“5 and 4 more is 9. 1 box is empty.”", [{"k": "tenframe", "count": 9}, CT(9)])),
    _gd(intro="In this box we find the shape with 4 sides.", steps=["Look at the 3 shapes.", "Count the sides of each.", "Circle the square."],
        point="A square has 4 straight sides. A circle has none. A triangle has 3.", ell="Frame: “The square has 4 sides.”", tier2="Run a finger along each side of real tiles.",
        watch="Circling the triangle. Response: “Count its sides with me: 1, 2, 3.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}],
        support=_S(["Hold a real circle, triangle and square tile.", "Run a finger along each side and count."], ["Put a dot on each side in the picture.", "Circle the shape with 4 dots."],
                   "“1, 2, 3, 4 sides: a square.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd(intro="In this box we find the longer ribbon.", steps=["Look at the 2 ribbons.", "Check the ends line up.", "Circle the one that goes further."],
        point="Line up the ends. The longer one goes further.", ell="Frame: “The red ribbon is longer.”", tier2="Lay 2 real ribbons side by side.",
        watch="Circling the blue one. Response: “Line up the ends. Which goes further?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "red", "len": 7, "color": "red"}]}],
        support=_S(["Lay 2 real ribbons side by side, ends together.", "Run a finger to the end of each."], ["Draw a line where the ends start.", "Point to the one that goes further."],
                   "“Ends together. This one goes further, so it is longer.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "red", "len": 7, "color": "red"}]}])),
    _gd(intro="In this box we count 10 and 6 more.", steps=["The yellow cubes are 10.", "Count on the blue cubes: 11 to 16.", "Circle 16."],
        point="10 yellow cubes and 6 more make 16: 10 and 6.", ell="Frame: “10 and 6 is 16.”", tier2="Build the stick with real cubes.",
        watch="Circling 6. Response: “Count the yellow cubes too: 10, then 11, 12 ...”", tools=[{"k": "tenframe", "count": 10, "count2": 6}],
        support=_S(["Build a stick of 10 yellow cubes and 6 blue cubes.", "Say 10, then count on: 11 to 16."], ["Point to the 10 yellow cubes.", "Touch each blue cube: 11, 12, 13, 14, 15, 16."],
                   "“10 and 6 more is 16.”", [{"k": "tenframe", "count": 10, "count2": 6}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Counting beyond 20: the number track and the 100 square (built: the next number, 20 then
# 21, count back), countmat (planned: touch each fish once, past 20) and ten frames (2 full tens and some more).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
NT, HU, CM = bt.NT, bt.HU, bt.CM
TFS = lambda n: {"k": "tenframe", "count": n, "frames": 3}
C = lambda n, kind: [CM(n, kind, "scatter", done_side=True), TFS(n), NT(1, 30, marker=n)]
_sb(L, {
    "warm": [[bt.TF(9), CM(9, "counter", "line"), bt.FG(9)], [o("warm", 1, show=["sides", "vertices"]), bt.PB(["square", "triangle"])],
             [o("warm", 2), bt.ML(4, 7, "ribbon", mode="lengths")], [bt.TF(10, 6), bt.CU(10, 6), bt.RK(16)]],
    "prereq": [C(17, "fish"), [o("prereq", 1), HU(100, window=[11, 30], shade=[19, 20]), bt.NC(17, 20, hide=[20])]],
    "ido": [C(27, "fish"), C(18, "crab")],
    "wedo": [C(21, "starfish"), [NT(20, 30, marker=22), HU(100, window=[21, 30], shade=[22, 23]), bt.CS(1, **{"from": 20})],
             [NT(20, 30, marker=23), HU(100, window=[21, 30], shade=[23]), bt.CS(1, **{"from": 20})], [NT(30, 20, marker=25), HU(100, window=[11, 30], shade=[25]), bt.CS(1, **{"from": 20})]],
    "youdo": [C(22, "fish"), [o("youdo", 1), HU(100, window=[21, 30], hide=[27])], C(25, "shell"), [o("youdo", 3), HU(100, window=[21, 30], hide=[25]), bt.NC(20, 30, hide=[25])]],
    "exit": [[o("exit", 0), HU(100, window=[11, 30], hide=[25]), bt.CS(1, **{"from": 18})]],
})
_sst(L, {
    "warm": [(bt.TF(9), bt.FG(9)), (bt.PB(["square", "triangle"]), o("warm", 1)), (o("warm", 2), o("warm", 2)), (bt.CU(10, 6), bt.TF(10, 6))],
    "prereq": [(TFS(17), CM(17, "fish", "scatter", done_side=True)), (o("prereq", 1), HU(100, window=[11, 30], shade=[19, 20]))],
    "ido": [(TFS(27), NT(1, 30, marker=27)), (TFS(18), NT(1, 30, marker=18))],
    "wedo": [(TFS(21), NT(1, 30, marker=21)), (NT(20, 30, marker=22), HU(100, window=[21, 30], shade=[22, 23])), (NT(20, 30, marker=23), HU(100, window=[21, 30], shade=[23])), (NT(30, 20, marker=25), HU(100, window=[11, 30], shade=[25]))],
    "youdo": [(TFS(22), NT(1, 30, marker=22)), (o("youdo", 1), HU(100, window=[21, 30], hide=[27])), (TFS(25), NT(1, 30, marker=25)), (bt.NC(20, 30, hide=[25]), o("youdo", 3))],
    "exit": [(o("exit", 0), HU(100, window=[11, 30], hide=[25]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the shape with 4 sides.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the longer ribbon.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the red ribbon (at the bottom)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'blue', 'len': 4, 'color': 'blue'}, {'name': 'red', 'len': 7, 'color': 'red'}]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[15, 16, 17], answer=16, correct_when='Points to or taps 16: 16 (10 and 6)', tool={'k': 'tenframe', 'count': 10, 'count2': 6}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[16, 17, 18], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'countmat', 'n': 17, 'kind': 'fish', 'layout': 'scatter', 'done_side': True}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 19.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numbertrack', 'from': 1, 'to': 20, 'hide': [20], 'marker': 19}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[26, 27, 28], answer=27, correct_when='Shows 27 (the 27 card): 27. “... 20, 21, 22, 23, 24, 25, 26, 27.”', tool={'k': 'countmat', 'n': 27, 'kind': 'fish', 'layout': 'scatter', 'done_side': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the 18 card): 18', tool={'k': 'countmat', 'n': 18, 'kind': 'crab', 'layout': 'scatter', 'done_side': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 (the 21 card): 21. “21 comes after 20.”', tool={'k': 'countmat', 'n': 21, 'kind': 'starfish', 'layout': 'scatter', 'done_side': True}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[22, 23, 24], answer=23, correct_when='Points to or taps 23: 23', tool={'k': 'numbertrack', 'from': 20, 'to': 30, 'marker': 22}),
        dict(mode='build', prompt='Start at 23.', correct_when='Builds it: 23, 24, 25, 26, 27, 28, 29, 30', tool={'k': 'numbertrack', 'from': 20, 'to': 30, 'marker': 23}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the 25 card): 25, 24, 23, 22, 21, 20', tool={'k': 'numbertrack', 'from': 30, 'to': 20, 'marker': 25}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[21, 22, 23], answer=22, correct_when='Points to or taps 22: 22 (in the middle)', tool={'k': 'countmat', 'n': 22, 'kind': 'fish', 'layout': 'scatter', 'done_side': True}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 26.', choices=[26, 27, 28], answer=27, correct_when='Points to or taps 27: 27', tool={'k': 'numbertrack', 'from': 20, 'to': 30, 'hide': [27], 'marker': 26}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many shells.', choices=[24, 25, 26], answer=25, correct_when='Points to or taps 25: 25 (in the middle)', tool={'k': 'countmat', 'n': 25, 'kind': 'shell', 'layout': 'scatter', 'done_side': True}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[24, 25, 26], answer=25, correct_when='Points to or taps 25: 25 (on the right)', tool={'k': 'numbertrack', 'from': 20, 'to': 30, 'hide': [25]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that comes after 24.', choices=[25, 52], answer=25, correct_when='Points to or taps 25: 25 comes after 24', tool={'k': 'numbertrack', 'from': 18, 'to': 30, 'hide': [25], 'marker': 18}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
from defs._pk_a import frame as _frame  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do type): the first 20 crabs are counted (a box and 20); children count on: 21, 22, 23
add_problem(L, "wedo", dict(prompt="20 crabs are counted. Count on. How many crabs?",
                            svg=side(caption(_frame(rows5("crab", 20, s=52), pad=12, stroke="#2f6fd1"), "20", fs=44), rows5("crab", 3, s=52, per=1), gap=40),
                            a="23. “... 20, 21, 22, 23.”",
                            notes="Partly worked: the first 20 crabs are counted (in the box). Children touch the last 3 crabs and count on: 21, 22, 23."),
            dict(intro="In this problem we finish the last step.", point="20 are counted. Count on past 20: twenty-one, twenty-two, twenty-three. The last number is how many: 23.",
                 steps=["Point to the box: “20 crabs.”", "A child touches each crab outside the box: 21, 22, 23.", "All say: “There are 23 crabs.”"],
                 say="“20 are in the box. Count on: 21 ...”", student="“There are 23 crabs.”",
                 ell="Choral count on from 20, touching each crab.", tier2="Count on with fingers: hold 20 in your head, then 1 finger for each crab.",
                 watch="Starting again at 1. Response: “The box is 20. What comes after 20?”",
                 stuck="Reteach the prerequisite: count to 20. Count to 20 together every day, then say what comes after 20.", tools=[CT(23), NT(1, 30)]),
            _S(["Put 20 counters in a ten frame pair (2 full ten frames).", "Say “20.”", "Add 3 more, one at a time: 21, 22, 23."],
               ["Point to the box: 20.", "Touch each crab outside the box: 21, 22, 23."], "“20, then count on: 21, 22, 23.”", [TFS(23), NT(1, 30, marker=23)]),
            best=C(23, "crab"), tools=(TFS(23), NT(1, 30, marker=23)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many crabs.', choices=[21, 23, 32], answer=23,
                          correct_when='Points to or taps 23', tool={'k': 'numbertrack', 'from': 15, 'to': 30, 'marker': 20}),
            at=0)

# decision 7: 3 ★ problems of one type in a row (count, circle how many): fish 22, shells 25, and a new 24 starfish
move(L, "youdo", 2, 1)
set_stars(L["youdo"][1], 1)
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Count the starfish. Circle how many.",
                             svg=side(rows5("starfish", 24, s=44, gap=10), cards([14, 24, 42], w=80, h=92, fs=52, gap=26), gap=60), a="24 (in the middle)"),
            dict(intro="In this problem we count 24 starfish.", steps=["Touch each starfish once.", "Count along each row.", "Keep going past 20.", "Circle 24."],
                 point="★ Say one number for each starfish and keep going past 20: 21, 22, 23, 24.", ell="Frame: “There are 24 starfish.”", tier2="Put a counter on each starfish.",
                 tell="“One number for each starfish.”", watch="Circling 42. Response: “Twenty-four: the 2 comes first.”",
                 stuck="Reteach the prerequisite: count to 20, then say what comes after 20. Count on with a number track.", tools=[CT(24), NT(1, 30)]),
            _S(["Put a counter on each starfish.", "Move the counters into ten frames: 10, 20, then 4 more."], ["Touch each starfish.", "Point along a number track to 24."],
               "“20, then 21, 22, 23, 24.”", [TFS(24), NT(1, 30, marker=24)]),
            best=C(24, "starfish"), tools=(TFS(24), NT(1, 30, marker=24)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many starfish.', choices=[14, 24, 42], answer=24,
                          correct_when='Points to or taps 24: 24 (in the middle)', tool={'k': 'numbertrack', 'from': 15, 'to': 30, 'marker': 24}),
            at=2)
_C20 = "Reteach the prerequisite: count to 20. Count to 20 together every day, then say what comes after 20."
_ONE = "Reteach the prerequisite: one number for each object. Move each counter as you count it."
fill_teacher(L, {
    "prereq": [(None, _ONE), (None, None)],
    "ido": [(None, _C20), (None, _ONE)],
    "wedo": [(None, None), (None, _C20), (None, "Reteach the prerequisite: the next number. Play I say, you say with 1 to 10 first."),
             (None, "Reteach the prerequisite: count on from a number. Point to it on a track and say the next one."),
             (None, "Reteach the prerequisite: count back from 10. Walk back along a floor track.")],
    "youdo": [(None, _ONE), (None, _ONE), (None, None), (None, "Reteach the prerequisite: the next number. Say 21 to 26 along the track, then step forward."),
              (None, "Reteach the prerequisite: count along a full track first, then cover one number.")],
    "exit": [("“Start at 18. Count on. What comes after 24?”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count ... Circle how many" problems
