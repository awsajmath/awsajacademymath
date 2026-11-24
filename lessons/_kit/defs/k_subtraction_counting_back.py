"""Kindergarten · Subtraction - counting back.
Sources: WRM Y1 Spring Block 2 (site block 5) Step 7 teaching slides, worksheet, TA pre-teach, true or false, answers and
its Guide D teaching guide (Curriculum Hub). Subtract by counting backwards on a number line within 20: circle the start,
make 1 jump backwards for each one we subtract, the number we land on is the answer. Pictures are redrawn: number line
windows (part of 0 to 20) with the start circled and red jumps backwards. K words: "count backwards", "jump backwards"."""
import svg
from lessons import SBOX
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, fr, TF
from defs._wk14k import choices, things, many, M
from defs._cc_b5 import guide, P, finish5, warm_note, learn_note
from defs._b010 import jl, ar, RED

NL = lambda a, b, start, n=0: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": [start],
                               "jumps": [[start - i, start - i - 1, ""] for i in range(n)]}
NT = lambda a, b: {"k": "numbertrack", "from": a, "to": b, "marker": a}
CT = lambda n: {"k": "counters", "n": n, "color": "red"}
TFR = lambda n: {"k": "tenframe", "count": min(n, 10), **({"frames": 2, "count2": n - 10} if n > 10 else {})}
STEM = "I start at ___. I make ___ jumps backwards. I land on ___."
LN = dict(unit=50, fs=30)

L = dict(
    id="K_Subtraction_counting_back", warm_h=30, check_h=48,
    tools=["numberline", "numbertrack", "counters", "tenframe"],
    grade="Kindergarten",
    title="Subtraction - counting back",
    ican="I can subtract by counting backwards on a number line.",
    ccss="K.OA.A.1, 1.OA.C.5",
    wrm="WRM Year 1 · Spring Block 2 · Step 7",
    student_intro="In this lesson we will subtract. We start at a number and count backwards.",
    warm4=[
        dict(q=f'Count the cars.<div class="vis">{things(many("car", 6, RED), s=60, per=3)}</div>', a="6",
             slide="Count the cars.", strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the <b>square</b>.<div class="vis">{wshapes("circle", "tri", "square")}</div>', a="the square (on the right)",
             slide="Circle the square.", strand="Shape", when="last term", calc=False),
        dict(q=f'Circle the <b>greater</b> number.{choices([15, 18])}', a="18", slide="Circle the greater number: 15 or 18.",
             strand="Compare", when="last month", calc=False),
        dict(q=f'Count forwards.<div class="vis">{trk([57, 58, 59, None], cell=62, h=58, fs=27)}</div>', a="60",
             slide="Count forwards: 57, 58, 59, ___", strand="Count to 100", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'<b>1 less</b> than 11 is<p class="big">{SBOX}</p>', a="10", slide="1 less than 11 is ___"),
        dict(q=f'What is 12 {M} 2?<div class="vis">{tfn(12, take=2, cell=22)}</div><p class="big">{SBOX}</p>', a="10",
             slide="12 counters. 2 are crossed out. What is 12 − 2?"),
        dict(q=f'Count backwards.<p class="big">15, 14, 13, {SBOX}</p>', a="12",
             slide="Count backwards: 15, 14, 13, ___"),
    ],
    intro=dict(
        vocab=[("subtract", "take away"), ("count backwards", "say the numbers going down"), ("jump", "1 move on the number line")],
        svg=jl(4, 9, start=8, n=2, back=True, land=True, write=False, unit=60, fs=32),
        rule="Circle the first number. Make 1 jump backwards for each one we subtract. We land on the answer.",
        stem=STEM,
    ),
    ido=[
        dict(prompt=f"There are 15 cookies. 4 cookies are eaten. How many cookies are left?",
             svg=svg.stack(things(many("cookie", 15), gone=4, s=40, per=8), jl(9, 16, start=15, **LN), gap=14),
             work=fr(f"15 {M} 4 = {{B}}"), a="11. Start at 15. 4 jumps backwards: 14, 13, 12, 11."),
        dict(prompt="Tiny has 13 stars. Tiny gives 5 stars to Fay. How many stars does Tiny have now?",
             svg=jl(6, 14, start=13, **LN), work=fr(f"13 {M} 5 = {{B}}"), a="8. Start at 13. 5 jumps backwards: 12, 11, 10, 9, 8."),
    ],
    wedo=[
        dict(prompt=f"Count backwards to work out 20 {M} 7.", svg=jl(11, 20, start=20, **LN), work=fr(f"20 {M} 7 = {{B}}"),
             a="13. Start at 20: 19, 18, 17, 16, 15, 14, 13."),
        dict(prompt=f"Ron works out 15 {M} 3. Ron says: “15 {M} 3 = 12.” True or false? Circle.",
             svg=jl(10, 16, start=15, n=3, back=True, write=False, **LN), work=TF, a="True. 3 jumps backwards from 15: 14, 13, 12."),
        dict(prompt="Find the missing number.", svg=jl(7, 13, start=12, **LN), work=fr(f"12 {M} {{B}} = 9"),
             a="3. From 12 to 9 is 3 jumps backwards."),
        dict(prompt=f"Mo works out 17 {M} 0. Circle the answer.", work=choices([17, 0]),
             a="17. We subtract 0: no jumps. We stay on 17."),
    ],
    youdo=[
        dict(stars=1, prompt=f"Count backwards to work out 14 {M} 3.", svg=jl(9, 15, start=14, **LN), work=fr(f"14 {M} 3 = {{B}}"),
             a="11. Start at 14: 13, 12, 11."),
        dict(stars=1, prompt=f"Count backwards to work out 16 {M} 2.", svg=jl(12, 17, start=16, **LN), work=fr(f"16 {M} 2 = {{B}}"),
             a="14. Start at 16: 15, 14."),
        dict(stars=1, prompt=f"Count backwards to work out 9 {M} 3.", svg=jl(3, 10, start=9, **LN), work=fr(f"9 {M} 3 = {{B}}"),
             a="6. Start at 9: 8, 7, 6."),
        dict(stars=2, prompt=f"Count backwards to work out 13 {M} 6.", svg=jl(5, 14, start=13, **LN), work=fr(f"13 {M} 6 = {{B}}"),
             a="7. Start at 13: 12, 11, 10, 9, 8, 7."),
        dict(stars=2, prompt="Dan has 15 stickers. Dan gives 7 stickers to Kay. How many stickers does Dan have now?",
             svg=jl(6, 16, **LN), work=fr("Dan has {B} stickers now."), a="8. 15 − 7 = 8."),
        dict(stars=2, prompt=f"Count backwards to work out 19 {M} 5.", svg=jl(12, 20, **LN), work=fr(f"19 {M} 5 = {{B}}"),
             a="14. Start at 19: 18, 17, 16, 15, 14."),
        dict(stars=3, prompt="There are 14 toys in a box. Ann takes some toys out. Now 9 toys are left. How many toys did Ann take?",
             svg=jl(8, 15, **LN), work=fr(f"14 {M} {{B}} = 9"), a="5. From 14 to 9 is 5 jumps backwards."),
        dict(stars=3, prompt="Circle the greater answer. Do not work them out.", work=choices([f"17 {M} 5", f"12 {M} 5"]),
             a="17 − 5. Both subtract 5. 17 is the greater start."),
    ],
    exit=[
        dict(wide=True, prompt=f"Use the number line. Work out 16 {M} 9.", svg=jl(6, 16, start=16, unit=56, fs=30, write=False, room=False),
             work=fr(f"16 {M} 9 = {{B}}"), a="7. Start at 16. 9 jumps backwards."),
        dict(wide=True, prompt="Find the missing number.", work=fr(f"13 {M} {{B}} = 8"),
             a="5. From 13 to 8 is 5 jumps backwards."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 7 · Subtraction - counting back"
L["guide_url"] = "https://drive.google.com/file/d/1-J8_VIHhyT_2VaW3jSxako1n37ULFNQ-/view"
STRANDS = ["count", "shape", "compare", "count to 100"]
L["guide"] = guide(
    one="We subtract by counting backwards on a number line: “I start at ___. I make ___ jumps backwards. I land on ___.”",
    dnm="the first jump lands on the number BEFORE the start. 15 − 4: 14, 13, 12, 11. Do not count 15 as jump 1.",
    model="A number line (a window of 0 to 20). Circle the start, draw 1 jump backwards for each one we subtract.",
    avoid="Column subtraction. 1 big jump for the whole amount. Writing it the wrong way round (4 − 15).",
    strands=STRANDS,
    checks=["1 less than 11 is 10.", "12 − 2 = 10 with counters crossed out.", "Count backwards: 15, 14, 13, 12."],
    gate="if counting backwards on the line is shaky, stay here. Run the TA pre-teach: a 0 to 10 line, circle 7, count back 3.",
    vocab=[("subtract", "take away"), ("count backwards", "say the numbers going down"), ("jump", "1 move on the number line")],
    words=["“Find the first number. Circle it. That is where we start.”", "“How many do we subtract? So how many jumps?”",
           "“The first jump lands on the number before.”", "“Where did we land? That is the answer.”"],
    routine="See it, touch the start, jump and count, say the answer. Choral, then partner, then alone.",
    route=["Read the story: first ___, then ___ taken away.", "Find the first number on the line. Circle it.",
           "1 jump backwards for each one we subtract. Count the jumps aloud.", "Say where we land: the answer.",
           "Say the stem. Then 20 − 7 and the missing number."],
    ido_watch=["<b>Counts the start as jump 1 (gets 12 for 15 − 4):</b> “Say 15 quietly. The first jump lands on 14.”",
               "<b>Loses count of the jumps:</b> “Draw each jump. Count: 1, 2, 3, 4.”"],
    talk="A says a subtraction. B circles the start and counts the jumps aloud. A checks on fingers. Swap.",
    wedo_watch=["<b>Jumps forwards:</b> “Subtract means take away. We go backwards, to the left.”",
                "<b>17 − 0 feels like no answer:</b> “0 taken away: no jumps. We stay on 17.”"],
    stuck="Forced choice: “Does the first jump land on 15 or 14?” Then draw it on the line.",
    indep="Check every student's first ★ problem within 2 minutes. A 0 to 20 number line and counters on the tables.",
    skip="Protect: circle the start, jump backwards, read the answer. Leave “Circle the greater answer” until counting backwards is secure.",
    exits=["16 − 9 = 7. Shows: the right number of jumps backwards.", "13 − 5 = 8. Shows: finds a missing part by counting the jumps."],
    show="Show 13 − 5 on a 0 to 20 line. “Where do we start? How many jumps? Where do we land?” (Start at 13, land on 8.)",
    stems="“I start at ___.” “I make ___ jumps backwards.” “I land on ___.” “___ − ___ = ___.”",
    support="A 0 to 20 number line, a number track, counters and mini whiteboards.",
)
L["warm_guide"] = warm_note(STRANDS, "Read every box aloud. Let students touch each car, trace each shape and point along the track.")
L["learn_guide"] = learn_note(["subtract", "count backwards", "jump"], "Circle the start. 1 jump backwards for each one we subtract. We land on the answer.",
                              say="“8 − 2. I start at 8. 7, 6. I land on 6.”", student="“I start at ___. I make ___ jumps backwards. I land on ___.”",
                              tier2="Move a finger along a printed line. Put up 1 finger for each jump.",
                              watch="Counting 8 as jump 1. Response: “Touch 8. The first jump lands on 7.”", ar=["number line", "subtract"])

finish5(L, {
    "prereq": [
        P("In this problem we find 1 less than 11.", "1 less is the number before.", ["Find 11 on the number line.", "Go back 1.", "Write 10."],
          "“What is 1 less than 11?”", "“1 less than 11 is ___.”", "Point down for 1 less. " + ar("1 less"),
          "Count backwards on a track: 11, 10.", "Writing 12. Response: “1 less goes back.”", [NT(11, 8), NL(5, 15, 11, 1)]),
        P("In this problem we work out 12 − 2.", "Take away 2. Count what is left.", ["12 counters. 2 are crossed out.", "Count the ones left.", "Write 10."],
          "“12 take away 2.”", "“12 − 2 = ___.”", "Act out taking away. " + ar("subtract", "left"),
          "Use 12 real counters. Take 2 away.", "Writing 14. Response: “Take away means fewer.”", [TFR(12), CT(12)]),
        P("In this problem we count backwards from 15.", "Count backwards: 1 less each time.", ["Read 15, 14, 13.", "Say the number before 13.", "Write 12."],
          "“15, 14, 13 ... what comes next?”", "“___ comes before 13.”", "Point down as you count. " + ar("count backwards"),
          "Move a counter back on a track.", "Writing 14. Response: “Backwards: the numbers get smaller.”", [NT(15, 12), NL(10, 16, 15, 3)]),
    ],
    "ido": [
        P("In this problem we take away 4 cookies from 15.", "Count backwards: 1 jump for each cookie eaten.", ["Circle 15 on the line.", "Make 4 jumps backwards: 14, 13, 12, 11.", "Write 11."],
          "“Start at 15. The first jump lands on 14.”", "“I start at 15. I make 4 jumps backwards. I land on 11.”",
          "Point to each jump. " + ar("count backwards", "jump"), "Cross out 1 cookie for each jump.",
          "Saying 12 (counts 15 as jump 1). Response: “15 is the start. Jump 1 lands on 14.”", [NL(9, 16, 15, 4), CT(15)]),
        P("In this problem we subtract 5 stars from 13.", "Circle the start. 5 jumps backwards.", ["Circle 13.", "Make 5 jumps backwards: 12, 11, 10, 9, 8.", "Write 8."],
          "“How many do we subtract? So how many jumps?”", "“13 − 5 = 8.”", "Count jumps on fingers. " + ar("subtract", "jump"),
          "Put up 1 finger for each jump.", "Writing 9 (4 jumps). Response: “Count the jumps again: 5?”", [NL(6, 14, 13, 5), NT(13, 8)]),
    ],
    "wedo": [
        P("In this problem we count backwards from 20.", "7 jumps backwards from 20.", ["Circle 20.", "Make 7 jumps backwards.", "Land on 13. Write 13."],
          "“Start at 20. How many jumps?”", "“20 − 7 = ___.”", "Partners count the jumps aloud. " + ar("number line", "jump"),
          "Put up 1 finger for each jump.", "Writing 14. Response: “Did you make 7 jumps?”", [NL(11, 20, 20, 7), NT(20, 13)]),
        P("In this problem we check Ron. Ron works out 15 − 3.", "Check the jumps: 3 jumps backwards.", ["Find the start: 15.", "Count the jumps: 3.", "Land on 12. Circle true."],
          "“Did Ron start at 15? Did Ron make 3 jumps?”", "“It is true. 15 − 3 = 12.”", "Thumbs up true, thumbs down false. " + ar("jump"),
          "Trace each jump with a finger.", "Circling false. Response: “Count the jumps with me: 1, 2, 3.”", [NL(10, 16, 15, 3), NT(15, 12)]),
        P("In this problem we find how many we subtract from 12.", "Count the jumps from 12 to 9.", ["Circle 12. Find 9.", "Jump backwards to 9: 11, 10, 9.", "3 jumps. Write 3."],
          "“How many jumps from 12 to 9?”", "“12 − 3 = 9.”", "Count each jump aloud. " + ar("jump", "subtract"),
          "Put up 1 finger for each jump.", "Writing 9 or 21. Response: “Count the jumps, not the numbers.”", [NL(7, 13, 12, 3), NT(12, 9)]),
        P("In this problem we subtract 0 from 17.", "Subtract 0: no jumps.", ["Start at 17.", "We subtract 0: 0 jumps.", "We stay on 17. Circle 17."],
          "“0 taken away. How many jumps?”", "“17 − 0 = 17.”", "Show an empty hand for 0. " + ar("subtract"),
          "Show 17 counters. Take none away.", "Circling 0. Response: “We took nothing away. We stay on 17.”", [NL(10, 20, 17, 0), CT(17)]),
    ],
    "youdo": [
        P("In this problem we count backwards from 14.", "★ 3 jumps backwards.", ["Circle 14.", "Make 3 jumps backwards: 13, 12, 11.", "Write 11."],
          "“Start at 14. The first jump lands on 13.”", "“14 − 3 = ___.”", "Point to each jump. " + ar("count backwards"),
          "Put up 1 finger for each jump.", "Writing 12. Response: “14 is the start. Jump 1 lands on 13.”", [NL(9, 15, 14, 3), NT(14, 11)],
          tell="“Do not count 14. Jump 1 lands on 13.”"),
        P("In this problem we count backwards from 16.", "★ 2 jumps backwards.", ["Circle 16.", "Make 2 jumps backwards: 15, 14.", "Write 14."],
          "“2 jumps. Where do you land?”", "“16 − 2 = ___.”", "Point to each jump. " + ar("jump"),
          "Put up 1 finger for each jump.", "Writing 18 (jumps forwards). Response: “Subtract: go backwards.”", [NL(12, 17, 16, 2), NT(16, 14)],
          tell="“Backwards means to the left.”"),
        P("In this problem we count backwards from 9.", "★ 3 jumps backwards.", ["Circle 9.", "Make 3 jumps backwards: 8, 7, 6.", "Write 6."],
          "“Start at 9.”", "“9 − 3 = ___.”", "Point to each jump. " + ar("count backwards"),
          "Use 9 counters. Take 3 away.", "Writing 7. Response: “Count the jumps: 3?”", [NL(3, 10, 9, 3), CT(9)],
          tell="“Draw 1 jump for each one you subtract.”"),
        P("In this problem we count backwards from 13.", "★★ 6 jumps backwards.", ["Circle 13.", "Make 6 jumps backwards.", "Land on 7. Write 7."],
          "“How many jumps?”", "“13 − 6 = ___.”", "Count jumps on fingers. " + ar("jump", "subtract"),
          "Put up 1 finger for each jump.", "Writing 8 (5 jumps). Response: “Count your jumps: 6?”", [NL(5, 14, 13, 6), NT(13, 7)],
          tell="“Count your jumps. Did you make 6?”"),
        P("In this problem we work out how many stickers Dan has now.", "★★ The story is 15 − 7.", ["Circle 15. Dan gives away 7.", "Make 7 jumps backwards.", "Land on 8. Write 8."],
          "“Dan gives stickers away. Do we add or subtract?”", "“Dan has 8 stickers now.”", "Act out giving away. " + ar("subtract", "left"),
          "Use 15 counters. Take 7 away.", "Writing 22 (adds). Response: “Dan gives away: subtract.”", [NL(6, 16, 15, 7), CT(15)],
          tell="“Find the start first: 15.”"),
        P("In this problem we count backwards from 19.", "★★ Circle the start yourself.", ["Circle 19.", "Make 5 jumps backwards.", "Land on 14. Write 14."],
          "“Where do you start?”", "“19 − 5 = ___.”", "Point to 19 first. " + ar("number line"),
          "Put up 1 finger for each jump.", "Writing 15. Response: “Count the jumps: 5?”", [NL(12, 20, 19, 5), NT(19, 14)],
          tell="“Circle 19 before you jump.”"),
        P("In this problem we find how many toys Ann took.", "★★★ Count the jumps from 14 to 9.", ["Circle 14. Find 9.", "Jump backwards to 9.", "5 jumps. Write 5."],
          "“How many jumps from 14 to 9?”", "“14 − 5 = 9.”", "Count each jump aloud. " + ar("jump", "left"),
          "Use 14 counters. Take away until 9 are left.", "Writing 9. Response: “9 are left. How many did Ann take?”", [NL(8, 15, 14, 5), CT(14)],
          tell="“Count the jumps, not the numbers.”", reveals="Finds a missing part. Skip if overloaded."),
        P("In this problem we compare 17 − 5 and 12 − 5.", "★★★ Same jumps: the greater start lands higher.", ["Both subtract 5.", "17 is greater than 12.", "Circle 17 − 5."],
          "“Both make 5 jumps. Which starts higher?”", "“17 − 5 is greater.”", "Point up for greater. " + ar("greater than", "subtract"),
          "Show both on one number line.", "Circling 12 − 5. Response: “Which start is greater?”", [NL(5, 18, 17, 5), NL(5, 18, 12, 5)],
          tell="“Look at the start numbers.”", reveals="Reasons about subtraction without working out. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we count backwards from 16.", "Makes the right number of jumps.", ["Circle 16.", "Make 9 jumps backwards.", "Land on 7. Write 7."],
          "“Read it with me.”", "“16 − 9 = ___.”", "Read the question aloud. " + ar("count backwards"),
          "Allow fingers to count the jumps.", "Writing 8. Note it. Response: “Count the jumps: 9?”", [NL(6, 16, 16, 9)],
          reveals="7. Counts back the right number of jumps."),
        P("In this problem we find how many we subtract from 13.", "Finds a missing part on the line.", ["Circle 13. Find 8.", "Count the jumps from 13 to 8.", "5 jumps. Write 5."],
          "“How many jumps from 13 to 8?”", "“13 − 5 = 8.”", "Read aloud; point to 13 and 8. " + ar("jump"),
          "Allow the number line.", "Writing 8 or 21. Note it. Response: “Count the jumps.”", [NL(7, 13, 13, 5)],
          reveals="5. Finds a missing part by counting back."),
    ],
})
