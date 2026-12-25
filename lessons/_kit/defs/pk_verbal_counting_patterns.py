"""PK4 · Verbal counting patterns (WRM Reception Summer Block 1 Step 6).
Sources: the teaching slides (Let's play "I count, you count": the number that comes after 10 is 11, after 19 is 20,
after 30 is 31), the step page (notes and guidance, key questions, sentence stems "___ comes after ___", "___ comes
before ___", "I will start counting from ___"; adult-led learning: counting snack fruit onto a ten frame, I count you
count with groups, a number line of number shapes, a hundred square chalked outside with numbers covered) and its
Guide D teaching guide. All pictures are redrawn."""
from defs._pk_a import side, stack
from defs._pk_b7 import (wb, V, finish, attach, warm_guide, gdict, _gd, ntrack, chart, cards, teacher_kids)

NT = lambda a=1, b=40, **k: {"k": "numbertrack", "from": a, "to": b, **k}
HS = lambda **k: {"k": "hundred", "window": [1, 40], **k}
LIGHT = "#fff1a8"

L = dict(
    id="PK_Verbal_counting_patterns", warm_h=30, check_h=46,
    tools=["hundred", "numbertrack", "counters", "tenframe"],
    grade="PK4",
    title="Verbal counting patterns",
    ican="I can say what comes after 19 and 29.",
    ccss="K.CC.A.1, K.CC.A.2",
    wrm="WRM Reception · Summer Block 1 · Step 6",
    warm_domains=["Patterns", "Capacity", "Time", "Numbers to 20"],
    prereq=[
        dict(q=f'Count on. Circle what comes next.{V(stack(ntrack(18, 21, s=70, hide=(21,)), cards([21, 30], w=90, h=104, fs=60, gap=60), gap=36))}',
             a="21", slide="18, 19, 20 ... Circle what comes next."),
        dict(q=f'Circle what comes after 9.{V(stack(ntrack(6, 10, s=66, hide=(10,)), cards([8, 10], w=90, h=104, fs=60, gap=60), gap=36))}',
             a="10 (on the right)", slide="6, 7, 8, 9 ... Circle what comes after 9."),
    ],
    intro=dict(
        vocab=[("after", "the next number"), ("before", "the number just before"), ("pattern", "it happens again: 1, 2, 3 then 21, 22, 23")],
        svg=chart(1, 30, s=56, fill={1: LIGHT, 2: LIGHT, 3: LIGHT, 11: LIGHT, 12: LIGHT, 13: LIGHT, 21: LIGHT, 22: LIGHT, 23: LIGHT}),
        rule="After 19 comes 20. After 29 comes 30.",
        stem="The number that comes after ___ is ___.",
    ),
    ido=[
        dict(prompt="I count, you count. I say 10. You say the next number.", svg=teacher_kids(10, "?", h=180),
             a="11. “The number that comes after 10 is 11.”",
             notes="Point to yourself and say '10'. Point to the class: they say '11'. Keep passing the count: 'I say 12, you say?' (13) "
                   "All say: 'The number that comes after 10 is 11.'"),
        dict(prompt="I say 19. You say the next number.", svg=teacher_kids(19, "?", h=180),
             a="20. “After 19 comes 20: a new ten.”",
             notes="Slow down: '17, 18, 19 ...' Point to the class: '20!' SAY: 'After 19 comes a new ten: twenty.' "
                   "Point to 19 and 20 on a hundred square: 20 ends the row."),
    ],
    wedo=[
        dict(prompt="I say 30. You say the next number.", svg=teacher_kids(30, "?", h=180),
             a="31. “The number that comes after 30 is 31.”",
             notes="Count with the class: '28, 29 ...' (30) Then: 'I say 30, you say?' (31) ASK: 'What do you hear?' "
                   "SAY: '21, 31: the same ending, 1.'"),
        dict(prompt="Find the missing number on the hundred square.", svg=chart(1, 30, s=56, hide=(20,)),
             a="20. “After 19 comes 20.”",
             notes="Cover 20 on a big hundred square. Count along the rows together. ASK: 'Which number is missing? How do you know?' "
                   "Frame: '20 comes after 19.' Count on from it: '20, 21, 22.'"),
        dict(prompt="Point and say: 1, 2, 3 ... 21, 22, 23.", svg=chart(1, 30, s=56, fill={1: LIGHT, 2: LIGHT, 3: LIGHT, 21: LIGHT, 22: LIGHT, 23: LIGHT}),
             a="the same pattern again: 21, 22, 23 sound like 1, 2, 3",
             notes="Point to 1, 2, 3, then 21, 22, 23. SAY: 'Listen: twenty-one, twenty-two, twenty-three. The same pattern again!' "
                   "ASK: 'What do you notice?'"),
        dict(prompt="Count back from 32.", svg=ntrack(26, 32, s=84, ring=(32,)),
             a="32, 31, 30, 29, 28, 27, 26",
             notes="Point to 32 and count back slowly. Stop at 30: 'What comes before 30?' (29) "
                   "One child picks the start number; another says 'on' or 'back'."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the number that comes after 39.", svg=stack(ntrack(36, 40, s=72, hide=(40,)), cards([40, 30], w=90, h=104, fs=62, gap=70), gap=36),
             a="40"),
        dict(stars=1, prompt="Circle the number that comes before 20.", svg=stack(ntrack(19, 22, s=72, hide=(19,)), cards([21, 19], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="19 (on the right)"),
        dict(stars=2, prompt="Find the missing number. Circle it.", svg=stack(chart(16, 30, per=5, s=64, hide=(23,)), cards([32, 23], w=84, h=96, fs=56, gap=70), gap=30, write=True),
             a="23 (on the right)"),
        dict(stars=3, prompt="Count on. Circle what comes next.", svg=stack(ntrack(1, 4, s=74, fill={1: LIGHT, 2: LIGHT, 3: LIGHT, 4: LIGHT}), ntrack(21, 24, s=74, hide=(24,)), cards([4, 24], w=90, h=104, fs=62, gap=70), gap=30, write=True),
             a="24 (on the right): 21, 22, 23, 24 is the same pattern as 1, 2, 3, 4"),
    ],
    exit=[
        # picture fixes (4 Dec): number cards under each track to circle, like every other item in the lesson
        dict(wide=True, prompt="Circle what comes next.",
             svg=side(stack(ntrack(17, 20, s=80, hide=(20,)), cards([20, 10], w=80, h=92, fs=56, gap=50), gap=24),
                      stack(ntrack(27, 30, s=80, hide=(30,)), cards([20, 30], w=80, h=92, fs=56, gap=50), gap=24), gap=70), work="",
             a="20 (after 19), then 30 (after 29)"),
    ],
)

finish(L, [
    wb("count6", "fluency"),
    wb("night", "last term"),
    wb("empty", "last term"),
    wb("teen16", "last week"),
], "In this lesson we will count past 20. We will hear the counting pattern.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 1 · Step 6 · Verbal counting patterns"
L["guide_url"] = "https://drive.google.com/file/d/1U7TYXeXq1zFSXCrX2fOQK_UJUMYtOkta/view"
L["guide"] = gdict(
    one="Counting numbers repeat a pattern: after each new ten come 1, 2, 3 again. Children say: “The number that comes after 19 is 20.”",
    dnm="the ten crossings: after 19 comes 20, after 29 comes 30. Never “twenty-ten”.",
    model="“I count, you count” out loud, and a hundred square (1 to 30) to point along the rows.",
    avoid="Making children read or write 2-digit numbers: the pattern is heard and pointed to.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 6 counters (fluency), the night sky (time), the empty pitcher (capacity), 16 as 10 and 6 (numbers to 20).",
    check=["Count on from 18: what comes next?", "Say what comes after 9."],
    gate="if a child cannot count past 20 (Step 5), secure that first. The pattern only makes sense once the count flows past 20.",
    words=[("after", "the next number"), ("before", "the number just before"), ("pattern", "it happens again: 1, 2, 3 then 21, 22, 23")],
    tw=["“I count, you count. I say 10, you say?”", "“What comes after 19? After 29?”", "“What number shall we start counting from?”", "“What do you notice about the pattern?”"],
    routine="Point to the number, say the next one, check on the hundred square.",
    ido=["I count, you count: after 10 is 11.", "Cross a ten: after 19 is 20."],
    ido_watch=("Stalls at 19", "“After 19 comes a new ten: 20.” Count it together."),
    wedo="After 30 is 31, the missing 20 on a hundred square, 1, 2, 3 and 21, 22, 23, count back from 32.",
    wedo_watch=("Says “twenty-ten” for 30", "“After twenty-nine comes thirty.”"),
    youdo="Read each prompt aloud. A hundred square on the tables. Children point and say the next number before they circle.",
    skip="Protect: after 39 and before 20. Leave the missing number (★★) and the 21, 22, 23 pattern (★★★) for children who cross a ten.",
    exit_items=["On paper: circle what comes after 19 and after 29. (20, 30)", "“Start at 27 and count on.” (27, 28, 29, 30, 31)"],
    showcall="Play one round of I count, you count across a ten. “I say 29. You say?” Then: “What do you notice?”",
    stems=["“The number that comes after ___ is ___.”", "“___ comes before ___.”", "“I will start counting from ___.”"],
    support="Count real objects (snack-time fruit onto a ten frame) so each number goes with a thing.",
    resources="WRM Reception Summer Block 1 Step 6 slides and adult-led ideas (I count you count, snack-time counting, a number shape line, a chalk hundred square with covered numbers). Materials: a hundred square, sticky notes to cover numbers, a number track 1 to 40, ten frames, counters, crayons.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; show a day and night photo; pour water into a pitcher.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: after, before, pattern.", point="After 19 comes 20. After 29 comes 30.",
                       ell="Pre-teach: after (step forward), before (step back), pattern (say 1, 2, 3 then 21, 22, 23).",
                       student="“The number that comes after ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Practice one ten crossing at a time: 19 to 20 first.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count on past 20.",
            steps=["Point and say: 18, 19, 20.", "Step to the gap.", "Circle 21."],
            tools=[NT(15, 25, hide=[21], marker=20)],
            point="Count on from 18: 19, 20, 21. After 20 the ones start again.", say="“Count on from 18.”", ell="Forced choice: “21 or 30?”",
            tier2="Count on with a counter on the track.", watch="Circling 30. Response: “After 20 is twenty-one.”"),
        _gd(intro="In this problem we say what comes after 9.",
            steps=["Point and say: 6, 7, 8, 9.", "Step to the gap.", "Circle 10."],
            tools=[NT(1, 10, hide=[10], marker=9)],
            point="After 9 comes 10: we have made the first ten.", say="“What comes after 9?”", ell="Frame: “10 comes after 9.”",
            tier2="Count on with fingers.", watch="Circling 8. Response: “After goes forward.”",
            stuck="Gate: if a child cannot count past 20, go back to the Step 5 counting games."),
    ],
    ido=[
        _gd(intro="In this problem we play I count, you count.",
            steps=["Teacher says 10.", "Class says the next number: 11.", "Keep passing the count."],
            tools=[HS(shade=[10, 11])],
            point="The next number is 1 more. After 10 comes 11.", say="“I say 10. You say?”", student="“The number that comes after 10 is 11.”",
            ell="Point to yourself, then to the class.", tier2="Point to the numbers on a hundred square.",
            watch="Waiting or guessing. Response: “Count with me: 9, 10 ... ?”"),
        _gd(intro="In this problem we say what comes after 19.",
            steps=["Count slowly: 17, 18, 19.", "Say the new ten: 20.", "Point to 20 on the hundred square."],
            tools=[HS(shade=[19, 20])],
            point="After 19 comes a new ten: twenty. The ones are full, so we start the next ten.", say="“I say 19. You say?”", student="“After 19 comes 20.”",
            ell="Stress “twen-ty”.", tier2="Practice just 18, 19, 20 three times.",
            watch="Saying “ten-teen”. Response: “After 19 comes twenty.”"),
    ],
    wedo=[
        _gd(intro="In this problem we say what comes after 30.",
            steps=["Count: 28, 29, 30.", "Say the next number: 31.", "Listen: 21 and 31 end the same."],
            tools=[HS(shade=[30, 31])],
            point="After a ten the ones start again: 30, then thirty-one.", say="“I say 30. You say?”", student="“The number that comes after 30 is 31.”",
            ell="Say 21 and 31 together.", tier2="Point along the row on a hundred square.",
            watch="Saying 40. Response: “After 30 comes thirty-one.”"),
        _gd(intro="In this problem we find the missing number on the hundred square.",
            steps=["Count along the rows.", "Stop at the gap.", "Say: 20.", "Count on: 20, 21, 22."],
            tools=[HS(hide=[20])],
            point="The numbers always come in the same order, so count along the row to find the missing one.", say="“How do you know?”", student="“20 comes after 19.”",
            ell="Frame: “___ comes after ___.”", tier2="Count only the second row.",
            watch="Saying 11. Response: “Count along this row: 18, 19 ...”"),
        _gd(intro="In this problem we hear the pattern again.",
            steps=["Point and say: 1, 2, 3.", "Point and say: 21, 22, 23.", "Say what you notice."],
            tools=[HS(shade=[1, 2, 3, 21, 22, 23])],
            point="The count repeats a pattern after each ten: one, two, three, then twenty-one, twenty-two, twenty-three.", say="“What do you notice?”", student="“It is the same pattern again.”",
            ell="Clap on 1, 2, 3 and on 21, 22, 23.", tier2="Point to one row at a time.",
            watch="Not hearing the repeat. Response: “Listen: one, twenty-one.”"),
        _gd(intro="In this problem we count back from 32.",
            steps=["Point to 32.", "Count back: 31, 30.", "Say what comes before 30: 29.", "Keep going to 26."],
            tools=[NT(40, 20, marker=32)],
            point="Count back across a ten: each step is 1 less. Before 30 comes 29.", say="“What comes before 30?”", student="“29 comes before 30.”",
            ell="Hand back for “before”.", tier2="Count back only 32, 31, 30, 29.",
            watch="Saying 20 before 30. Response: “Step back 1: 29.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the number after 39.",
            steps=["Point and say: 36, 37, 38, 39.", "Say the new ten.", "Circle 40."],
            tools=[NT(30, 45, hide=[40], marker=39)],
            point="The pattern goes on: after 19 comes 20, after 29 comes 30, so after 39 comes a new ten, 40.", ell="Frame: “The number that comes after 39 is 40.”", tier2="Forced choice: “40 or 30?”",
            tell="“After 39 comes a new ten.”", watch="Circling 30. Response: “Say it: thirty-nine, forty.”"),
        _gd(intro="In this problem we find the number before 20.",
            steps=["Point to 20.", "Step back 1.", "Say: 19.", "Circle 19."],
            tools=[NT(15, 25, hide=[19], marker=20)],
            point="Before means 1 back on the track. The number just before 20 is 19.", ell="Frame: “19 comes before 20.”", tier2="Count back with a counter on the track.",
            tell="“Step back 1.”", watch="Circling 21. Response: “21 comes after 20. Step back.”"),
        _gd(intro="In this problem we find the missing number on the hundred square.",
            steps=["Count along the rows: 21, 22.", "Stop at the gap.", "Say: 23.", "Circle 23."],
            tools=[HS(hide=[23])],
            point="★★ Count along the row: the numbers go in order, so the gap is the next one.", ell="Forced choice: “23 or 32?”", tier2="Count along one row with a finger.",
            tell="“Count along the row.”", watch="Circling 32. Response: “Twenty-three: the 2 comes first.”"),
        _gd(intro="In this problem we use the pattern 1, 2, 3, 4 to count on from 21.",
            steps=["Say the top row: 1, 2, 3, 4.", "Say: 21, 22, 23.", "Say the next: 24.", "Circle 24."],
            tools=[HS(shade=[1, 2, 3, 4, 21, 22, 23], hide=[24])],
            point="★★★ 21, 22, 23, 24 repeats the pattern 1, 2, 3, 4 inside the twenties.", ell="Frame: “It is the same pattern again.”", tier2="Point to 4, then to the gap.",
            tell="“Listen: 4 and twenty-4.”", watch="Circling 4. Response: “We are in the twenties: twenty-four.”",
            reveals="Uses the repeat to say the next number. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we cross a ten.",
            steps=["Point to 19. Say the next: 20. Circle 20.", "Point to 29. Say the next: 30. Circle 30.", "Then start at 27 and count on aloud."],
            tools=[NT(15, 35, hide=[20, 30])],
            point="Cross a ten; use the pattern to count on.", reveals="Says 20 after 19 and 30 after 29; counts 27 to 31. Note who says “twenty-ten”.",
            ell="Frame: “The number that comes after ___ is ___.”", tier2="Allow pointing on the track.",
            watch="Saying 21 after 19. Note it; do not correct during the exit ticket."),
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


def _AFT(a, nxt, lo, hi, say):
    """what comes after a: step along a floor track, then point on the number track."""
    return _S([f"Stand on {a} on a floor number track.", f"Take 1 step forward. Say the number: {nxt}."], [f"Put a finger on {a} on the track.", f"Move 1 box on: {nxt}."],
              say, [NT(lo, hi, hide=[nxt], marker=a)])


_add26(L, {
    "prereq": [
        _AFT(20, 21, 15, 25, "“After 20 comes 21: twenty-one.”"),
        _AFT(9, 10, 1, 12, "“After 9 comes 10.”"),
    ],
    "ido": [
        _AFT(10, 11, 5, 15, "“The number that comes after 10 is 11.”"),
        _S(["Make 19 with a full ten frame and 9 counters on another.", "Add 1 more: now both frames are full: 20."], ["Point to 19 at the end of a row on the hundred square.", "The next number starts the new row: 20."],
           "“After 19 comes a new ten: 20.”", [{"k": "tenframe", "count": 10, "count2": 9}, HS(shade=[19], hide=[20])]),
    ],
    "wedo": [
        _AFT(30, 31, 25, 35, "“After 30 comes 31. 21, 31: the same ending, 1.”"),
        _S(["Cover 20 on a big hundred square with a sticky note.", "Count along the row from 15 to the note."], ["Point to 19.", "Say the next number: 20. Lift the note to check."],
           "“After 19 comes 20.”", [HS(hide=[20])]),
        _S(["Lay number cards 1, 2, 3 in a row and 21, 22, 23 under them.", "Read the top row, then the bottom row."], ["Point to 1 and 21, 2 and 22, 3 and 23.", "Listen to the same ending."],
           "“Twenty-one, twenty-two, twenty-three: the same pattern as 1, 2, 3.”", [HS(shade=[1, 2, 3, 21, 22, 23])]),
        _S(["Stand on 32 on a floor number track.", "Step back one box for each number to 26."], ["Put a finger on 32 on the track.", "Move back one box at a time. Stop at 30: before it is 29."],
           "“Back is 1 less each time. Before 30 comes 29.”", [NT(35, 25, marker=32)]),
    ],
    "youdo": [
        _AFT(39, 40, 30, 45, "“After 39 comes a new ten: 40.”"),
        _S(["Stand on 20 on a floor track.", "Take 1 step back. Say the number: 19."], ["Put a finger on 20.", "Move 1 box back: 19."],
           "“Before 20 comes 19.”", [NT(15, 25, hide=[19], marker=20)]),
        _S(["Lay number cards 16 to 30 in rows of 5 with 23 face down.", "Count along the row and say the hidden one."], ["Point to 21, 22.", "Say the next number: 23."],
           "“After 22 comes 23: twenty-three, 2 then 3.”", [HS(hide=[23])]),
        _S(["Lay cards 1, 2, 3, 4. Lay 21, 22, 23 under them.", "Say both rows. What goes under 4?"], ["Point to 3 and 23, then 4.", "Say the number under 4: 24."],
           "“1, 2, 3, 4 and 21, 22, 23, 24: the same pattern.”", [HS(shade=[1, 2, 3, 4, 21, 22, 23], hide=[24])]),
    ],
    "exit": [
        _S(["Stand on 19 on a floor track. Step forward: 20.", "Stand on 29. Step forward: 30."], ["Point to 19, then the next box.", "Point to 29, then the next box."],
           "“After 19 comes 20. After 29 comes 30: a new ten.”", [NT(15, 35, hide=[20, 30])]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["The top row is 5.", "1 more on the bottom: 6.", "Say: “6.”"],
        point="A full row is 5. 1 more is 6.", ell="Count together: “5, 6.”", tier2="Touch and count from 1.",
        watch="Counting the empty boxes. Response: “Count only the boxes with a counter.”", tools=[{"k": "tenframe", "count": 6}],
        support=_S(["Put 6 real counters on a ten frame.", "Count them off: 1 to 6."], ["Point to the full row: 5.", "Count on: 6."],
                   "“5 and 1 more is 6.”", [{"k": "tenframe", "count": 6}, {"k": "counters", "n": 6, "color": "red", "rows": 5}])),
    _gd(intro="In this box we find the night sky.", steps=["Look at the 2 skies.", "Find the moon and stars.", "Circle the night sky."],
        point="At night the sky is dark and we see the moon and stars.", ell="Frame: “It is night. It is dark.”", tier2="Talk about bedtime: what do you see in the sky?",
        watch="Circling the sun. Response: “Is it dark? Do we see the moon?”", tools=[{"k": "clock", "time": "8:00"}],
        support=_S(["Turn off the lights: dark like night.", "Hold up a sun card and a moon card."], ["Point to the sun picture: day.", "Point to the moon picture: night."],
                   "“Dark sky, moon and stars: night.”", [{"k": "clock", "time": "8:00"}])),
    _gd(intro="In this box we find the empty pitcher.", steps=["Look at the 3 pitchers.", "Find the one with no water.", "Circle it."],
        point="Empty means nothing inside.", ell="Frame: “This pitcher is empty.”", tier2="Show a real empty pitcher and a full pitcher.",
        watch="Circling the half-full pitcher. Response: “Is there any water in it?”", tools=[{"k": "jug", "scale": False, "jugs": [0.5, 0, 1.0]}],
        support=_S(["Pour water into 2 real pitchers. Leave 1 with none.", "Tip each pitcher: does water come out?"], ["Point to each pitcher.", "Circle the one with no water."],
                   "“No water at all: empty.”", [{"k": "jug", "scale": False, "jugs": [0.5, 0, 1.0]}])),
    _gd(intro="In this box we count 10 and 6 more.", steps=["The yellow cubes are 10.", "Count on the blue cubes: 11 to 16.", "Circle 16."],
        point="10 yellow cubes and 6 more make 16: 10 and 6.", ell="Frame: “10 and 6 is 16.”", tier2="Build the stick with real cubes.",
        watch="Circling 6. Response: “Count the yellow cubes too: 10, then 11, 12 ...”", tools=[{"k": "tenframe", "count": 10, "count2": 6}],
        support=_S(["Build a stick of 10 yellow cubes and 6 blue cubes.", "Say 10, then count on: 11 to 16."], ["Point to the 10 yellow cubes.", "Touch each blue cube: 11 to 16."],
                   "“10 and 6 more is 16.”", [{"k": "tenframe", "count": 10, "count2": 6}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Counting patterns: the 100 square (built: 1, 2, 3 and 21, 22, 23 in the same column, a new
# ten after 9), the number track (count on and back), and the counting stick (planned: count along, then jump to 20, 30).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
NT, HU = bt.NT, bt.HU
_sb(L, {
    "warm": [[bt.TF(6), bt.CM(6, "counter", "line"), bt.FG(6)], [bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"]), o("warm", 1)],
             [o("warm", 2), bt.JG(1, 0)], [bt.TF(10, 6), bt.CU(10, 6), bt.RK(16)]],
    "prereq": [[o("prereq", 0), HU(100, window=[11, 30], hide=[21])], [o("prereq", 1), bt.TF(9, 1), bt.FG(10)]],
    "ido": [[o("ido", 0), NT(1, 20, marker=10, hide=[11]), bt.TF(10, 1)], [o("ido", 1), NT(10, 30, marker=19, hide=[20]), bt.CS(10, **{"from": 0})]],
    "wedo": [[o("wedo", 0), NT(20, 40, marker=30, hide=[31]), bt.CS(10, **{"from": 0})], [o("wedo", 1), NT(10, 30, hide=[20])],
             [o("wedo", 2), bt.NC(21, 23)], [NT(40, 20, marker=32), HU(100, window=[21, 40], shade=[32])]],
    "youdo": [[o("youdo", 0), HU(100, window=[31, 50], hide=[40]), bt.CS(10, **{"from": 0}, ask=[4])], [o("youdo", 1), HU(100, window=[11, 30], hide=[19])],
              [o("youdo", 2), NT(20, 30, hide=[23])], [o("youdo", 3), NT(20, 30, marker=23, hide=[24])]],
    "exit": [[o("exit", 0), HU(100, window=[11, 40], hide=[20, 30]), bt.CS(10, **{"from": 0}, ask=[2, 3])]],
})
_sst(L, {
    "warm": [(bt.TF(6), bt.FG(6)), (o("warm", 1), bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"])), (o("warm", 2), o("warm", 2)), (bt.CU(10, 6), bt.TF(10, 6))],
    "prereq": [(o("prereq", 0), HU(100, window=[11, 30], hide=[21])), (bt.FG(10), o("prereq", 1))],
    "ido": [(NT(1, 20, marker=10, hide=[11]), o("ido", 0)), (NT(10, 30, marker=19, hide=[20]), o("ido", 1))],
    "wedo": [(NT(20, 40, marker=30, hide=[31]), o("wedo", 0)), (NT(10, 30, hide=[20]), o("wedo", 1)), (bt.NC(21, 23), o("wedo", 2)), (o("wedo", 3), HU(100, window=[21, 40], shade=[32]))],
    "youdo": [(o("youdo", 0), HU(100, window=[31, 50], hide=[40])), (o("youdo", 1), HU(100, window=[11, 30], hide=[19])), (NT(20, 30, hide=[23]), o("youdo", 2)), (NT(20, 30, marker=23, hide=[24]), o("youdo", 3))],
    "exit": [(o("exit", 0), HU(100, window=[11, 40], hide=[20, 30]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='point', prompt='Point to the night sky.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the dark sky with the moon (on the right)', tool={'k': 'clock', 'time': '8:00'}),
        dict(mode='point', prompt='Point to the empty pitcher.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the empty pitcher (in the middle)', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 0, 1.0]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[15, 16, 17], answer=16, correct_when='Points to or taps 16: 16 (10 and 6)', tool={'k': 'tenframe', 'count': 10, 'count2': 6}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[20, 21, 22], answer=21, correct_when='Points to or taps 21: 21', tool={'k': 'numbertrack', 'from': 15, 'to': 25, 'hide': [21], 'marker': 20}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 9.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10 (on the right)', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'hide': [10], 'marker': 9}),
    ],
    "ido": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[10, 11, 12], answer=11, correct_when='Points to or taps 11: 11. “The number that comes after 10 is 11.”', tool={'k': 'hundred', 'window': [1, 40], 'shade': [10, 11]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20. “After 19 comes 20: a new ten.”', tool={'k': 'hundred', 'window': [1, 40], 'shade': [19, 20]}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[30, 31, 32], answer=31, correct_when='Points to or taps 31: 31. “The number that comes after 30 is 31.”', tool={'k': 'hundred', 'window': [1, 40], 'shade': [30, 31]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20. “After 19 comes 20.”', tool={'k': 'hundred', 'window': [1, 40], 'hide': [20]}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to the same pattern again: 21, 22, 23 sound like 1, 2, 3', tool={'k': 'hundred', 'window': [1, 40], 'shade': [1, 2, 3, 21, 22, 23]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the 32 card): 32, 31, 30, 29, 28, 27, 26', tool={'k': 'numbertrack', 'from': 40, 'to': 20, 'marker': 32}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that comes after 39.', choices=[39, 40, 41], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numbertrack', 'from': 30, 'to': 45, 'hide': [40], 'marker': 39}),
        dict(mode='tap', card='number', prompt='Point to the number that comes before 20.', choices=[18, 19, 20], answer=19, correct_when='Points to or taps 19: 19 (on the right)', tool={'k': 'numbertrack', 'from': 15, 'to': 25, 'hide': [19], 'marker': 20}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[22, 23, 24], answer=23, correct_when='Points to or taps 23: 23 (on the right)', tool={'k': 'hundred', 'window': [1, 40], 'hide': [23]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[23, 24, 25], answer=24, correct_when='Points to or taps 24: 24 (on the right): 21, 22, 23, 24 is the same pattern as 1, 2, 3, 4', tool={'k': 'hundred', 'window': [1, 40], 'shade': [1, 2, 3, 4, 21, 22, 23], 'hide': [24]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that comes after 29.', choices=[20, 30], answer=30, correct_when='Points to or taps 30 (and says 20 after 19)', tool={'k': 'numbertrack', 'from': 15, 'to': 35, 'hide': [20, 30]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do type: say the next number): 26, 27, 28, 29 are already said (shaded); children say 30
add_problem(L, "wedo", dict(prompt="We say 26, 27, 28, 29. You say the next number.", svg=ntrack(26, 30, s=90, hide=(30,), fill={n: LIGHT for n in range(26, 30)}),
                            a="30. “After 29 comes 30: a new ten.”",
                            notes="Partly worked: 26, 27, 28, 29 are said (the yellow boxes). Point along them together, then the class says the next number: 30."),
            dict(intro="In this problem we finish the last step.", point="26 to 29 are done. After 29 comes a new ten: thirty. It is like 19 and 20.",
                 steps=["Point to each yellow box and say it together: 26, 27, 28, 29.", "Point to the gap.", "The class says: “30.”"],
                 say="“26, 27, 28, 29 ... You say?”", student="“After 29 comes 30.”",
                 ell="Forced choice: “30 or 20?”", tier2="Count on along a floor track and step onto the gap.",
                 watch="Saying “twenty-ten”. Response: “After 19 comes 20. After 29 comes 30.”",
                 stuck="Reteach the prerequisite: after 19 comes 20. Count 15 to 20 on the hundred square, then 25 to 30.", tools=[HS(shade=[29, 30])]),
            _AFT(29, 30, 25, 31, "“After 29 comes a new ten: 30.”"),
            best=[NT(20, 40, marker=29, hide=[30]), HU(100, window=[21, 40], hide=[30]), bt.CS(10, **{"from": 0})], tools=(NT(25, 31, marker=29, hide=[30]), HU(100, window=[21, 40], hide=[30])),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that comes after 29.', choices=[20, 30, 31], answer=30,
                          correct_when='Points to or taps 30', tool={'k': 'numbertrack', 'from': 25, 'to': 31, 'hide': [30], 'marker': 29}),
            at=0)


# decision 7: 3 ★ problems of one type in a row (circle the number that comes after ...): after 39, then a new after 29 and a new after 30
def _after(a, lo, choices, at):
    n = a + 1
    add_problem(L, "youdo", dict(stars=1, prompt=f"Circle the number that comes after {a}.",
                                 svg=stack(ntrack(lo, n, s=72, hide=(n,)), cards(choices, w=90, h=104, fs=62, gap=70), gap=36), a=str(n)),
                dict(intro=f"In this problem we find the number after {a}.", steps=[f"Point and say: {', '.join(str(i) for i in range(lo, n))}.", "Step to the gap.", f"Circle {n}."],
                     point=f"★ The next number is 1 more. After {a} comes {n}.", ell=f"Frame: “{n} comes after {a}.”", tier2="Count on along a floor track.",
                     tell="“Say the numbers. Then step forward.”", watch=f"Circling {[c for c in choices if c != n][0]}. Response: “Say it with me: {', '.join(str(i) for i in range(lo, n))} ...?”",
                     stuck="Reteach the prerequisite: the next number. Play I say, you say from 10 to 20 first.", tools=[HS(shade=[a, n])]),
                _AFT(a, n, lo, n + 1, f"“After {a} comes {n}.”"),
                best=[NT(lo, n + 1, marker=a, hide=[n]), HU(100, window=[21, 40], hide=[n])], tools=(NT(lo, n + 1, marker=a, hide=[n]), HU(100, window=[21, 40], hide=[n])),
                nopencil=dict(mode='tap', card='number', prompt=f'Point to the number that comes after {a}.', choices=sorted(choices), answer=n,
                              correct_when=f'Points to or taps {n}', tool={'k': 'numbertrack', 'from': lo, 'to': n + 2, 'hide': [n], 'marker': a}),
                at=at)


_after(29, 26, [20, 30], 1)
_after(30, 27, [31, 13], 2)
_NX = "Reteach the prerequisite: the next number. Play I say, you say from 10 to 20 first."
_TEN = "Reteach the prerequisite: after 19 comes 20. Count 15 to 20 on the hundred square, then 25 to 30."
fill_teacher(L, {
    "prereq": [(None, _NX), (None, "Reteach the prerequisite: count to 10 on fingers, one finger for each number.")],
    "ido": [(None, "Reteach the prerequisite: count to 10 together, then say what comes after 10."), (None, _TEN)],
    "wedo": [(None, None), (None, _TEN), (None, _TEN), (None, "Reteach the prerequisite: say 1, 2, 3, then 21, 22, 23 while pointing on the hundred square."),
             (None, "Reteach the prerequisite: count back from 10. Walk back along a floor track.")],
    "youdo": [(None, _TEN), (None, None), (None, None), (None, "Reteach the prerequisite: count back 1. Stand on 20 on a floor track and step back: 19."),
              (None, "Reteach the prerequisite: count along a full track first, then cover one number."),
              (None, "Reteach the prerequisite: say 1, 2, 3, 4, then 21, 22, 23, 24 while pointing on the hundred square.")],
    "exit": [("“What comes after 19? What comes after 29?”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle the number that comes after ..." problems
