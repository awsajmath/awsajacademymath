"""Kindergarten · Subtraction on a number line.
Sources: WRM Y1 Autumn Block 2 Step 16 teaching slides, worksheet, TA pre-teach, true or false, answers and its
Guide D teaching guide (Curriculum Hub). Subtract on a 0 to 10 number line: circle the start (the whole), make 1 jump
backwards for each one taken away, and the number you land on is the answer. Pictures are redrawn: 0 to 10 number
lines with the start circled and red jumps backwards. Big and uncluttered for SPED/ELL Kindergarten."""
from lessons import BOX, SBOX
from defs.k_number_bonds_to_10 import wshapes, wlines
from defs._k_w09 import trk
from defs._cc_b5 import guide, P, finish5, warm_note, learn_note
from defs._wk14k import things, many, story, tfx, nlb, nl_jumps, sub, jumps_frame, fr, TF, choices, ar, M, RED, YEL, GRN, BLU
import svg

CT = lambda n: {"k": "counters", "n": n, "color": "red"}
TFR = lambda n: {"k": "tenframe", "count": n}
NL = lambda s, j: nl_jumps(s, j)
TRK = lambda a, b: {"k": "numbertrack", "from": a, "to": b, "marker": a}
STEM = "I start at ___. I make ___ jumps backwards. I land on ___."

L = dict(
    id="K_Subtraction_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "numbertrack", "counters", "tenframe"],
    grade="Kindergarten",
    title="Subtraction on a number line",
    ican="I can subtract by jumping backwards on a number line.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 16",
    student_intro="In this lesson we will subtract on a number line. We will jump backwards.",
    warm4=[
        dict(q=f'Count forwards.<div class="vis">{trk([12, 13, 14, None], cell=62, h=58, fs=27)}</div>', a="15",
             slide="Count forwards: 12, 13, 14, ___", strand="Count to 20", when="last month", calc=False),
        dict(q=f'Circle the <b>shorter</b> line.<div class="vis">{wlines(210, 120)}</div>', a="the bottom line",
             slide="Circle the shorter line.", strand="Length", when="last term", calc=False),
        dict(q=f'Circle the <b>greater</b> number.{choices([45, 54])}', a="54", slide="Circle the greater number: 45 or 54.",
             strand="Compare", when="last month", calc=False),
        dict(q=f'Count forwards.<div class="vis">{trk([88, 89, None], cell=62, h=58, fs=27)}</div>', a="90",
             slide="Count forwards: 88, 89, ___", strand="Count to 100", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Count backwards.<div class="vis">{trk([9, 8, 7, None], cell=50, h=50, fs=24)}</div>', a="6",
             slide="Count backwards: 9, 8, 7, ___"),
        dict(q=f'Cross out 4. How many are left?<div class="vis">{things(many("counter", 5, RED), s=34, per=5)}</div><p class="big">{SBOX} left</p>',
             a="1", slide=f"5 counters. Take away 4. How many are left?"),
        dict(q=f'<b>1 less</b> than 6 is<p class="big">{SBOX}</p>', a="5", slide="1 less than 6 is ___"),
    ],
    intro=dict(
        vocab=[("number line", "numbers in order on a line"), ("jump backwards", "move back 1 each time"),
               ("land on", "where the jumps stop: the answer")],
        svg=svg.stack(nlb(9, 2, unit=56, write=False, land=True),
                      svg._svg(300, 80, f'<text x="150" y="58" font-family="Andika, sans-serif" font-size="50" font-weight="700" text-anchor="middle">9 {M} 2 = 7</text>'), gap=6),
        rule="Circle the first number. Make 1 jump backwards for each one taken away. The number you land on is the answer.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="6 birds are on a tree. 2 fly away. Use the number line.", svg=nlb(6, 2, fs=42),
             work=sub(6, 2, None), a=f"4. 6 {M} 2 = 4"),
        dict(prompt=f"Find 7 {M} 3 on the number line.", svg=nlb(7, 3, fs=42),
             work=fr(f"I land on {BOX}."), a=f"I start at 7. I make 3 jumps backwards. I land on 4. 7 {M} 3 = 4"),
    ],
    wedo=[
        dict(prompt=f"Find 8 {M} 5 on the number line.", svg=nlb(8, 5, fs=42),
             work=sub(8, 5, None), a=f"3. 8 {M} 5 = 3"),
        dict(prompt=f"Kim jumps the wrong way. Find 5\u00a0{M}\u00a02.", svg=nlb(5, 0, 2, fs=42),
             work=sub(5, 2, None), a=f"3. Jump backwards: 5 {M} 2 = 3 (not 7)"),
        dict(prompt="Sam has 4 stickers. Sam gives away 2. Show it on the number line.", svg=nlb(None, fs=42),
             work=sub(4, 2, None), a=f"2. 4 {M} 2 = 2"),
        dict(prompt="Read the jumps. Complete.", svg=nlb(10, 4, fs=42),
             work=fr(f"I start at {BOX}.") + fr(f"I land on {BOX}."), a=f"Start 10, land on 6. 10 {M} 4 = 6"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the number line.", svg=nlb(5, 4, fs=42), work=sub(5, 4, None), a=f"1. 5 {M} 4 = 1"),
        dict(stars=1, prompt="Use the number line.", svg=nlb(6, 4, fs=42), work=sub(6, 4, None), a=f"2. 6 {M} 4 = 2"),
        dict(stars=1, prompt=f"Find 8 {M} 7. Where do you land?", svg=nlb(8, 7, fs=42),
             work=fr(f"I land on {BOX}."), a=f"1. 8 {M} 7 = 1"),
        dict(stars=2, prompt="Draw the jumps. Complete.", svg=nlb(None, fs=42), work=sub(6, 3, None), a=f"3. 6 {M} 3 = 3"),
        dict(stars=2, prompt="Draw the jumps. Complete.", svg=nlb(None, fs=42), work=sub(10, 8, None), a=f"2. 10 {M} 8 = 2"),
        dict(stars=2, prompt="Draw the jumps. Complete.", svg=nlb(None, fs=42), work=sub(7, 7, None), a=f"0. 7 {M} 7 = 0"),
        dict(stars=3, prompt="Find the missing number.", svg=nlb(None, fs=42), work=sub(None, 5, 4), a=f"9. 9 {M} 5 = 4"),
        dict(stars=3, prompt=f"Mo says 8 {M} 2 = 7. True or false?", svg=nlb(8, fs=42), work=TF,
             a=f"False. 2 jumps backwards from 8 land on 6. 8 {M} 2 = 6"),
    ],
    exit=[
        dict(wide=True, prompt="Circle 9. Make 3 jumps backwards. Ring where you land.", svg=nlb(None, unit=70, fs=34),
             a=f"6 (9 {M} 3 = 6)"),
        dict(wide=True, prompt="Start at 7. Jump back 3. Land on 4. Circle the answer to 7\u00a0−\u00a03.",
             work=choices([3, 4]), a="4 (the number you land on)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 16 · Subtraction on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1GJOohcIiYPcthOdGCjD2GbPOWFMbUHQD/view"
STRANDS = ["count to 20", "length", "compare", "count to 100"]
L["guide"] = guide(
    one=f"Subtract on a number line: start at the whole and jump backwards 1 for each one taken away. “{STEM}”",
    dnm="do not count the start. Say each number as you LAND on it: 6 ... 5 ... 4.",
    model="A 0 to 10 number line: circle the start, draw red jumps backwards, ring the number you land on.",
    avoid="Jumping forwards. Counting the start as a jump. Counting ticks instead of jumps.",
    strands=STRANDS,
    checks=["Count backwards: 9, 8, 7, 6.", "5 counters, cross out 4: 1 left.", "1 less than 6 is 5."],
    gate="if counting backwards from 10 is shaky, count back on a number track or counting stick first (TA pre-teach).",
    vocab=[("number line", "numbers in order on a line"), ("jump backwards", "move back 1 each time"), ("land on", "where the jumps stop: the answer")],
    words=["“Where do we start? Circle it.”", "“How many jumps backwards?”", "“Say the number as you land: 6, 5, 4.”"],
    routine="Circle the start, jump and say, ring where you land, write the subtraction. Choral, partner, alone.",
    route=["Link to a story: birds fly away.", "Circle the first number.", "Jump backwards, 1 jump for each.",
           "Say each number as you land.", "The land-on number is the answer."],
    ido_watch=["<b>Counts the start (5, 4 for 5 − 2):</b> “Do not count the start. Jump first, then say.”"],
    talk="A says the start and the jumps. B jumps a finger along the line and says where they land. Swap.",
    wedo_watch=["<b>Jumps forwards (5 − 2 = 7):</b> “Subtract: fewer. Jump backwards, to the smaller numbers.”"],
    stuck="Put a counter on the start. Hop it back 1 at a time and count the hops on fingers.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and a counter on the tables.",
    skip="Protect: circle, jump backwards, land on. Leave the missing start and Mo for later.",
    exits=[f"9 {M} 3: lands on 6. Shows: circles the start and jumps backwards.", "4. Shows: the land-on number is the answer."],
    show="“Start at 10. Make 3 jumps backwards. Where do you land?” (7.)",
    stems=f"“{STEM}” “___ {M} ___ = ___.”",
    support="0 to 10 number lines, a counter to hop, and a counting stick.",
)
L["warm_guide"] = warm_note(STRANDS, "Read every box aloud. Let students point to each number on the track and run a finger along each line.")
L["learn_guide"] = learn_note(["number line", "jump backwards", "land on"], "Start at the whole, jump backwards, the land-on number is the answer.",
                              say=f"“I start at 9. I make 2 jumps backwards: 8, 7. I land on 7. 9 {M} 2 = 7.”", student=f"“{STEM}”",
                              tier2="Hop a counter along a big floor number line. Say the number on each landing.",
                              watch="Counting the start as a jump. Response: “Jump first, then say the number.”", ar=["number line", "subtract"])

finish5(L, {
    "prereq": [
        P("In this problem we count backwards from 9.", "Backwards: 1 less each time.", ["Say 9, 8, 7.", "Say the next number: 6.", "Write 6."],
          "“9, 8, 7, ...?”", "“After 7 comes ___ when we count backwards.”", "Point down as you count backwards. " + ar("count backwards"),
          "Count down on fingers.", "Writing 8. Response: “Backwards: the numbers get smaller.”", [TRK(9, 0)]),
        P("In this problem we take away 4 counters.", "Cross out, count what is left.", ["Cross out 4 counters.", "Count the rest: 1.", "Write 1."],
          "“Cross out 4. How many are left?”", "“___ is left.”", "Draw an X in the air. " + ar("left"),
          "Use 5 real counters. Push 4 away.", "Writing 4. Response: “4 went. Count the others.”", [CT(5), TFR(5)]),
        P("In this problem we find 1 less than 6.", "1 less is 1 jump backwards.", ["Find 6 on the number line.", "Jump back 1.", "Write 5."],
          "“1 less than 6?”", "“1 less than 6 is ___.”", "Gesture: 1 step back. " + ar("number line"),
          "Step back 1 on a floor number line.", "Writing 7. Response: “Less: go back, not forwards.”", [NL(6, 1)]),
    ],
    "ido": [
        P("In this problem we show a bird story on the number line.", "Start at the whole, jump back for each one taken away.",
          ["Circle 6: 6 birds first.", "2 fly away: 2 jumps backwards.", "Land on 4.", f"Write 6 {M} 2 = 4."],
          "“I start at 6. I make 2 jumps backwards: 5, 4. I land on 4.”", f"“6 {M} 2 = ___.”",
          "Mime 2 birds flying away. " + ar("number line", "jump"), "Hop a counter back on a floor number line.",
          "Saying 6, 5 (counting the start). Response: “Jump first, then say the number.”", [NL(6, 2), CT(6)]),
        P("In this problem we find 7 minus 3 on the number line.", "Say each number as you land.",
          ["Circle 7.", "Jump backwards 3: 6, 5, 4.", "I land on 4."],
          "“Do not count 7. Jump, then say 6.”", f"“{STEM}”",
          "Say the stem together. " + ar("jump", "count backwards"), "Count the jumps on 3 fingers.",
          "Landing on 5. Response: “Count the jumps, not the numbers.”", [NL(7, 3), TRK(7, 0)]),
    ],
    "wedo": [
        P("In this problem we find 8 minus 5 on the number line.", "5 jumps backwards from 8.",
          ["Circle 8.", "Jump backwards 5: 7, 6, 5, 4, 3.", f"8 {M} 5 = 3."],
          "“How many jumps backwards?”", f"“8 {M} 5 = ___.”", "Partners count the jumps aloud. " + ar("jump"),
          "Count the jumps on 5 fingers.", "Landing on 4. Response: “Touch each jump. Count to 5.”", [NL(8, 5), TFR(8)]),
        P("In this problem we fix Kim's mistake.", "Subtract: jump backwards, to smaller numbers.",
          ["Kim jumps forwards: 7. Wrong way.", "Start at 5. Jump backwards 2.", "Land on 3."],
          "“Subtract means fewer. Which way do we jump?”", f"“5 {M} 2 = ___. Kim should jump backwards.”",
          "Point left for backwards. " + ar("subtract", "count backwards"), "Walk backwards 2 steps on a floor line.",
          "Writing 7. Response: “Is 7 more or fewer than 5?”", [NL(5, 2)]),
        P("In this problem we show Sam's stickers on the number line.", "A story on a number line.",
          ["Circle 4.", "Draw 2 jumps backwards.", "Land on 2."],
          "“Sam has 4. Gives away 2. Where do we start?”", f"“4 {M} 2 = ___.”", "Act it out with real stickers. " + ar("number line"),
          "Draw the jumps with a finger first.", "Starting at 2. Response: “Sam has 4 first. Start at 4.”", [NL(4, 2), CT(4)]),
        P("In this problem we read the start and the land-on number.", "Start, jumps, land on: 10 − 4 = 6.",
          ["The circle is the start: 10.", "Count the jumps: 4.", "Land on 6.", f"Say 10 {M} 4 = 6."],
          "“Where did we start? How many jumps?”", f"“10 {M} 4 = 6.”", "Point to circle, jumps, landing. " + ar("jump", "number sentence"),
          "Count the jumps with a finger.", "Writing 4 for the land-on number. Response: “4 is the jumps. Where do they stop?”", [NL(10, 4)]),
    ],
    "youdo": [
        P("In this problem we use the jumps to find 5 minus 4.", "★ Count the jumps. Land on 1.", ["Start at 5.", "Count 4 jumps.", "Land on 1."],
          "“Where do the jumps stop?”", f"“5 {M} 4 = ___.”", "Trace the jumps with a finger. " + ar("jump"),
          "Hop a counter along the jumps.", "Writing 4. Response: “4 is the jumps. Where do you land?”", [NL(5, 4)],
          tell="“The answer is where the last jump lands.”"),
        P("In this problem we use the jumps to find 6 minus 4.", "★ Same jumps, a new start.", ["Start at 6.", "Count 4 jumps.", "Land on 2."],
          "“Why is the answer different from 5 − 4?”", f"“6 {M} 4 = ___.”", "Say each landing number. " + ar("number line"),
          "Hop a counter along the jumps.", "Writing 1 (copying). Response: “Look at the start: 6.”", [NL(6, 4)],
          tell="“Look where the jumps start.”"),
        P("In this problem we find where 7 jumps land.", "★ The circle is the start.", ["Find the circle: 8.", "7 jumps backwards.", "Land on 1."],
          "“Where do the jumps start? Where do they stop?”", f"“8 {M} 7 = ___.”", "Point to start, then end. " + ar("jump"),
          "Hop a counter.", "Writing 0. Response: “Count the jumps again: 7.”", [NL(8, 7)],
          tell="“Follow the last jump down to the number.”"),
        P("In this problem we draw jumps for 6 minus 3.", "★★ Circle, jump, land.", ["Circle 6.", "Draw 3 jumps backwards.", "Land on 3."],
          "“Circle 6 first.”", f"“6 {M} 3 = ___.”", "Say the stem with a partner. " + ar("count backwards"),
          "Hop a counter, then draw.", "Drawing jumps forwards. Response: “Backwards: to the smaller numbers.”", [NL(6, 3)],
          tell="“Circle the start before you jump.”"),
        P("In this problem we draw jumps for 10 minus 8.", "★★ 8 jumps backwards from 10.", ["Circle 10.", "Draw 8 jumps backwards.", "Land on 2."],
          "“Count your jumps as you draw.”", f"“10 {M} 8 = ___.”", "Count the jumps aloud. " + ar("jump"),
          "Use 8 fingers to keep count.", "Landing on 3 (7 jumps). Response: “Count the jumps: 8?”", [NL(10, 8)],
          tell="“Count the jumps as you draw them.”"),
        P("In this problem we draw jumps for 7 minus 7.", "★★ 7 jumps backwards land on 0.", ["Circle 7.", "Draw 7 jumps backwards.", "Land on 0."],
          "“What if we take all 7 away?”", f"“7 {M} 7 = 0.”", "Empty hands for zero. " + ar("left"),
          "Hop a counter back to 0.", "Writing 7. Response: “Where do you land?”", [NL(7, 7)],
          tell="“0 is on the number line too.”"),
        P("In this problem we find the missing start.", "★★★ Jump forwards to check: 4 and 5 more is 9.",
          ["Circle 4: where we land.", "Count 5 forwards: 9.", f"Check: 9 {M} 5 = 4."],
          "“We land on 4 after 5 jumps. Where did we start?”", f"“___ {M} 5 = 4.”", "Say the stem with the class. " + ar("number line"),
          "Try a start: 8? 9? Jump back 5 to check.", "Writing 1. Response: “Is that a start or the jumps?”", [NL(9, 5)],
          tell="“Try a start. Jump back 5. Do you land on 4?”", reveals="Finds a missing start. Skip if overloaded."),
        P("In this problem we check what Mo says.", "★★★ Do not count the start.", ["Circle 8.", "Jump backwards 2: 7, 6.", "Land on 6. Circle false."],
          "“Did Mo count 8 as a jump?”", f"“Mo is wrong. 8 {M} 2 = ___.”", "Thumbs up for true, down for false. " + ar("jump"),
          "Hop a counter: jump, then say.", "Circling true. Response: “Jump first. Where do you land?”", [NL(8, 2)],
          tell="“Draw the 2 jumps before you choose.”", reveals="Knows the start is not a jump. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we subtract 3 from 9 on the number line.", "Circle, jump backwards, land on.",
          ["Circle 9.", "Draw 3 jumps backwards.", "Ring 6: where you land."],
          "“Circle 9. Make 3 jumps backwards.”", f"“9 {M} 3 = ___.”", "Read the question aloud. " + ar("number line"),
          "Allow a counter to hop.", "Ringing 7 (counts the start). Note it. Response: “Jump first, then say.”", [NL(9, 3)],
          reveals=f"6 (9 {M} 3 = 6). Circles the start and counts back."),
        P("In this problem we choose the answer: 3 or 4.", "The land-on number is the answer.",
          ["Start at 7.", "3 jumps backwards.", "Land on 4. Circle 4."],
          "“Is the answer the jumps or the landing?”", "“The answer is where I land.”", "Read aloud twice. " + ar("jump"),
          "Allow a number line.", "Circling 3. Note it. Response: “3 is the jumps.”", [NL(7, 3)],
          reveals="4. Knows the land-on number is the answer."),
    ],
})
