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
        dict(stars=1, prompt="Circle the number that comes after 39.", svg=stack(ntrack(36, 40, s=72, hide=(40,)), cards([40, 30], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="40"),
        dict(stars=1, prompt="Circle the number that comes before 20.", svg=stack(ntrack(19, 22, s=72, hide=(19,)), cards([21, 19], w=90, h=104, fs=62, gap=70), gap=36, write=True),
             a="19 (on the right)"),
        dict(stars=2, prompt="Find the missing number. Circle it.", svg=stack(chart(16, 30, per=5, s=64, hide=(23,)), cards([32, 23], w=84, h=96, fs=56, gap=70), gap=30, write=True),
             a="23 (on the right)"),
        dict(stars=3, prompt="Count on. Circle what comes next.", svg=stack(ntrack(1, 4, s=74, fill={1: LIGHT, 2: LIGHT, 3: LIGHT, 4: LIGHT}), ntrack(21, 24, s=74, hide=(24,)), cards([4, 24], w=90, h=104, fs=62, gap=70), gap=30, write=True),
             a="24 (on the right): 21, 22, 23, 24 is the same pattern as 1, 2, 3, 4"),
    ],
    exit=[
        dict(wide=True, prompt="Say what comes after 19. Say what comes after 29.", svg=stack(ntrack(17, 20, s=90, hide=(20,)), ntrack(27, 30, s=90, hide=(30,)), gap=40), work="",
             a="20 and 30"),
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
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 6 counters (fluency), the night sky (time), the empty jug (capacity), 16 as 10 and 6 (numbers to 20).",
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
    exit_items=["“What comes after 19? What comes after 29?” (20, 30)", "“Start at 27 and count on.” (27, 28, 29, 30, 31)"],
    showcall="Play one round of I count, you count across a ten. “I say 29. You say?” Then: “What do you notice?”",
    stems=["“The number that comes after ___ is ___.”", "“___ comes before ___.”", "“I will start counting from ___.”"],
    support="Count real objects (snack-time fruit onto a ten frame) so each number goes with a thing.",
    resources="WRM Reception Summer Block 1 Step 6 slides and adult-led ideas (I count you count, snack-time counting, a number shape line, a chalk hundred square with covered numbers). Materials: a hundred square, sticky notes to cover numbers, a number track 1 to 40, ten frames, counters, crayons.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; show a day and night photo; pour water into a jug.")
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
            tools=[HS(shade=[1, 2, 3, 4, 21, 22, 23, 24])],
            point="★★★ 21, 22, 23, 24 repeats the pattern 1, 2, 3, 4 inside the twenties.", ell="Frame: “It is the same pattern again.”", tier2="Point to 4, then to the gap.",
            tell="“Listen: 4 and twenty-4.”", watch="Circling 4. Response: “We are in the twenties: twenty-four.”",
            reveals="Uses the repeat to say the next number. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we cross a ten.",
            steps=["Point to 19. Say the next: 20.", "Point to 29. Say the next: 30.", "Start at 27 and count on."],
            tools=[NT(15, 35, hide=[20, 30])],
            point="Cross a ten; use the pattern to count on.", reveals="Says 20 after 19 and 30 after 29; counts 27 to 31. Note who says “twenty-ten”.",
            ell="Frame: “The number that comes after ___ is ___.”", tier2="Allow pointing on the track.",
            watch="Saying 21 after 19. Note it; do not correct during the exit ticket."),
    ],
)
