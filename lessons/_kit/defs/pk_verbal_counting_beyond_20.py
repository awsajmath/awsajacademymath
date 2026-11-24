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
        vocab=[("count on", "keep going: 20, 21, 22"), ("after", "the next number"), ("altogether", "the whole amount")],
        svg=ntrack(18, 24, s=84, ring=(21,)),
        rule="After 20 we keep counting: 21, 22, 23.",
        stem="___ comes after ___.",
    ),
    ido=[
        dict(prompt="Catch, catch, catch a fish! Count the fish we caught.", svg=rows5("fish", 27, s=60),
             a="27. “... 20, 21, 22, 23, 24, 25, 26, 27.”",
             notes="Sing the rhyme: 'Catch, catch, catch a fish, hook it on your line. Reel it, reel it, reel it in, this one will be mine.' "
                   "Count the fish together, touching each row: '1, 2, 3 ...' Slow down at 20: 'twenty ... twenty-one, twenty-two.' SAY: 'It keeps going!' (27)"),
        dict(prompt="Count the crabs we caught.", svg=rows5("crab", 18, s=60),
             a="18",
             notes="Sing again with crabs. Count each crab once, one row at a time. ASK: 'Did we get past 20?' (no: 18) "
                   "Frame: 'We caught ___ crabs.'"),
    ],
    wedo=[
        dict(prompt="Count the starfish we caught.", svg=rows5("starfish", 21, s=60),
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
        dict(wide=True, prompt="Start at 18. Count on. Say what comes after 24.", svg=ntrack(18, 26, s=90, hide=(25,)), work="",
             a="18, 19, 20, 21, 22, 23, 24, 25; 25 comes after 24"),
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
    words=[("count on", "keep going: 20, 21, 22"), ("after", "the next number"), ("altogether", "the whole amount")],
    tw=["“What number comes after ___?”", "“What number comes before ___?”", "“What number shall we start counting from?”", "“Touch each one. How many altogether?”"],
    routine="See it, touch it, say it (no writing).",
    ido=["Sing the rhyme; count 27 fish past 20.", "Count 18 crabs: one number for each crab."],
    ido_watch=("Stops or restarts at 20", "“Keep going: twenty, twenty-one, twenty-two ...”"),
    wedo="Count 21 starfish, number ping pong, tap-a-leg from 23 to 30, count back from 25.",
    wedo_watch=("Says “twenty-ten”", "Chant slowly: “twenty-eight, twenty-nine, thirty.”"),
    youdo="Read each prompt aloud. Children touch each picture as they count. A number track 1 to 30 on the tables.",
    skip="Protect: counting on past 20, one number for each object. Leave the shells (★★) and the missing number (★★★) until counting past 20 is secure.",
    exit_items=["“Start at 18 and keep counting.” (18, 19, 20, 21, 22, 23 ...)", "“What comes after 24? What comes before 30?” (25, 29)"],
    showcall="Show one caught set. “Count them with me. How many altogether?” Then: “What comes after 23?”",
    stems=["“___ comes after ___.”", "“___ comes before ___.”", "“I will start counting from ___.”"],
    support="Play number ping pong and tap-a-leg every day for extra counting past 20.",
    resources="WRM Reception Summer Block 1 Step 5 slides and adult-led ideas (the Catch a Fish rhyme, ping pong, tap-a-leg, three ten frames and a dice). Materials: toy sea creatures, a net or hoop, a number track 1 to 30, counters, three ten frames.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; trace the sides; lay real ribbons side by side.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: count on, after, altogether.", point="After 20 we keep counting.",
                       ell="Pre-teach: count on (roll your hands forward), after (step forward), altogether (sweep both arms round).",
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
        _gd(intro="In this problem we count the fish we caught.",
            steps=["Touch each fish once.", "Count along each row of 5.", "Slow down at 20.", "Say: 21, 22 ... 27."],
            tools=[CT(27), NT(1, 30)],
            point="Counting keeps going past 20: twenty-one, twenty-two. The ones come again: 1, 2, 3.", say="“It keeps going! After twenty comes twenty-one. How do you know?”", student="“We caught 27 fish.”",
            ell="Choral count with you, touching each row.", tier2="Move each fish aside as it is counted.",
            watch="Stopping at 20. Response: “Keep going: twenty-one ...”"),
        _gd(intro="In this problem we count the crabs.",
            steps=["Touch each crab once.", "Count along each row.", "Say the last number: 18."],
            tools=[CT(18)],
            point="Count a new set and stop at the last crab. The last number tells how many.", say="“How many crabs?”", student="“We caught 18 crabs.”",
            ell="Frame: “We caught ___ crabs.”", tier2="Count one row at a time.",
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
            steps=["Start at 18.", "Count on: 19, 20, 21 ...", "Stop at 24.", "Say what comes after 24: 25."],
            tools=[NT(18, 30, hide=[25], marker=18)],
            point="Count on across 20; say after and before in the 20s.", reveals="Counts 18 to 25 without stopping at 20; says 25 after 24 and 29 before 30. Note who restarts at 1.",
            ell="Frame: “___ comes after ___.”", tier2="Allow pointing along the track.",
            watch="Stopping at 20. Note it; do not correct during the exit ticket."),
    ],
)
