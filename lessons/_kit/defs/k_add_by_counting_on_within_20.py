"""Kindergarten · Add by counting on within 20.
Sources: WRM Y1 Spring Block 2 (site block 5) Step 1 teaching slides, worksheet, TA pre-teach, true or false, answers and
its Guide D teaching guide (Curriculum Hub). Keep the first number, say the NEXT number, count on the rest.
Pictures are redrawn: First / Then bands, a sweet jar, bar models, ten frames and short number lines (a window of
0 to 20) with jumps of 1."""
import svg
from lessons import _gd, SBOX  # noqa: F401
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, fr, TF
from defs._wk14k import choices, things, many
from defs._cc_b5 import guide, P, finish5, warm_note, learn_note
from defs._k_addition import icon_frame
from defs._b010 import jl, row, named, barm, jar, ar, RED

NL = lambda a, b, start, n=0: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": [start],
                               "jumps": [[start + i, start + i + 1, ""] for i in range(n)]}
TFR = lambda n: {"k": "tenframe", "count": n}
BM = lambda a, b: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [a, b]}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
NT = lambda a, b, hide=(), marker=None: dict({"k": "numbertrack", "from": a, "to": b, "hide": list(hide)}, **({"marker": marker} if marker is not None else {}))
STEM = "To work out ___ + ___, I count on from ___."
LN = dict(unit=50, fs=32)
PLUS = svg._svg(40, 48, '<text x="20" y="38" font-family="Andika, sans-serif" font-size="40" font-weight="700" text-anchor="middle" fill="#d12f2f">+</text>')          # a short number line window (11 numbers)

L = dict(
    id="K_Add_by_counting_on_within_20", warm_h=30, check_h=48,
    tools=["numberline", "tenframe", "barmodel", "rekenrek", "numbertrack"],
    grade="Kindergarten",
    title="Add by counting on within 20",
    ican="I can add by counting on within 20.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 1",
    student_intro="In this lesson we will add by counting on. We start at a number and keep going.",
    warm4=[
        dict(q=f'Count the balloons.<div class="vis">{things(many("balloon", 8, RED), s=50, per=4)}</div>', a="8", slide="Count the balloons.",
             strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the <b>triangle</b>.<div class="vis">{wshapes("square", "circle", "tri")}</div>', a="the triangle (on the right)",
             slide="Circle the triangle.", strand="Shape", when="last term", calc=False),
        dict(q=f'Circle the <b>greater</b> number.{choices([19, 9])}', a="19", slide="Circle the greater number: 19 or 9.",
             strand="Compare", when="last month", calc=False),
        dict(q=f'Count backwards.<div class="vis">{trk([62, 61, 60, None], cell=62, h=58, fs=27)}</div>', a="59",
             slide="Count backwards: 62, 61, 60, ___", strand="Count to 100", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'What comes next?<div class="vis">{trk([11, 12, 13, None], cell=36, h=40, fs=22)}</div>', a="14",
             slide="What comes next? 11, 12, 13, ___"),
        dict(q=f'How many?<div class="vis">{tfn(17, cell=20, per=1)}</div><p class="big">{SBOX}</p>', a="17",
             slide="1 full ten frame and 7 more. How many?"),
        dict(q=f'What is 5 + 3?<p class="big">{SBOX}</p>', a="8", slide="First 5. Then 3 more. What is 5 + 3?"),
    ],
    intro=dict(
        vocab=[("count on", "start at a number and keep going"), ("more", "the number we add on"), ("altogether", "all of them: the total")],
        svg=jl(5, 15, start=7, n=5, land=True, write=False, unit=52, fs=30),
        rule="Start at the first number. Say the next number. 1 jump for each number we add.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="First there are 5 red cars. Then 3 blue cars come. How many cars now?",
             svg=icon_frame([("car", RED)] * 5 + [("car", "#1f5fbf")] * 3, cell=60), work=fr("5 + 3 = {B}"), a="8. Count on from 5: 6, 7, 8."),
        dict(prompt="Kim has 7 sweets in a jar. Mo gives Kim 6 more. How many now?",
             svg=svg.side_by_side(jar(7, w=100, h=120, fs=40), row("sweet", 6, s=46, per=3), gap=30), work=fr("7 + 6 = {B}"),
             a="13. Count on from 7: 8, 9, 10, 11, 12, 13."),
    ],
    wedo=[
        dict(prompt="Count on to work out 7 + 5.", svg=jl(6, 14, start=7, **LN), work=fr("7 + 5 = {B}"), a="12. Start at 7: 8, 9, 10, 11, 12."),
        dict(prompt="Alex has 13 marbles. Then Alex gets 5 more. How many now?", svg=barm(13, 5, unit=20, h=60), work=fr("13 + 5 = {B}"),
             a="18. Count on from 13: 14, 15, 16, 17, 18."),
        dict(prompt="5 + 9. Jo starts at 5. Kim starts at 9. Who makes fewer jumps? Circle.", work=choices(["Jo", "Kim"]) + fr("5 + 9 = {S}"),
             a="Kim (5 jumps, not 9). 5 + 9 = 14."),
        dict(prompt="11 + 7. Mo says: 11, 12, 13, 14, 15, 16, 17. Ron says: 12, 13, 14, 15, 16, 17, 18. Who is right? Circle.",
             work=choices(["Mo", "Ron"]), a="Ron. 11 + 7 = 18. Mo counted 11 again."),
    ],
    youdo=[
        dict(stars=1, prompt="Count on 3 from 14. Jump 3 times.", svg=jl(13, 19, start=14, **LN), work=fr("14 + 3 = {B}"), a="15, 16, 17. 14 + 3 = 17"),
        dict(stars=1, prompt="Sam has 12 sweets. Then Sam gets 3 more. How many now?", svg=barm(12, 3, unit=22, h=60),
             work=fr("Sam has {B}."), a="15"),
        dict(stars=1, prompt="First 8 children are on the bus. Then 3 more get on. Draw 3 more.", svg=tfn(8, cell=36, frames=2, per=2, write=True),
             work=fr("8 + 3 = {B}"), a="11"),
        dict(stars=2, prompt="Count on to work out 6 + 7.", svg=jl(5, 15, **LN), work=fr("6 + 7 = {B}"), a="13. Start at 6: 7, 8, 9, 10, 11, 12, 13."),
        dict(stars=2, prompt="First 9 children are on the bus. Then 5 more get on. Draw 5 more.", svg=tfn(9, cell=36, frames=2, per=2, write=True),
             work=fr("9 + 5 = {B}"), a="14"),
        dict(stars=2, prompt="Count on to work out 11 + 6.", svg=jl(10, 19, **LN), work=fr("11 + 6 = {B}"), a="17. Start at 11: 12, 13, 14, 15, 16, 17."),
        dict(stars=3, prompt="2 + 13. Start at the greater number. Count on.", svg=jl(11, 17, **LN), work=fr("2 + 13 = {B}"),
             a="15. Start at 13: 14, 15."),
        dict(stars=3, prompt="Ron works out 15 + 3. Ron says: “15, 16, 17.” Is 15 + 3 = 17? Circle.", work=TF + fr("15 + 3 = {B}"),
             a="False. Ron counted 15 again. 15 + 3 = 18."),
    ],
    exit=[
        dict(wide=True, prompt="Count on to work out 9 + 6.", svg=jl(8, 18, unit=60, fs=32, write=False, room=False), work=fr("9 + 6 = {B}"),
             a="15. Start at 9: 10, 11, 12, 13, 14, 15."),
        dict(wide=True, prompt="3 + 11. Circle the number you start at.", work=choices([3, 11]),
             a="11 (the greater number). 3 + 11 = 14."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 1 · Add by counting on within 20"
L["guide_url"] = "https://drive.google.com/file/d/1sg6ll2w2CroCpErqbABbv9h8ZZubuHVC/view"
STRANDS = ["count", "shape", "compare", "count to 100"]
L["guide"] = guide(
    one="We add by counting on from one number, not counting all: “To work out ___ + ___, I count on from ___.”",
    dnm="keep the first number and say the NEXT number as jump 1. 7 + 6: 8, 9, 10, 11, 12, 13.",
    model="Number line jumps (also a ten frame, a bead string and a bar model). Ring the start, then 1 jump for each number we add.",
    avoid="Column addition and number bond recall. Counting the start number as 1. Loose counters that invite counting all from 1.",
    strands=STRANDS,
    checks=["Say the next number: 11, 12, 13, 14.", "1 ten and 7 ones is 17.", "First 5, then 3 more: 8."],
    gate="counting on is impossible if a student can only count from 1. Ask: “Start at 13. Say the next 4 numbers.” If they start at 1, run the TA pre-teach first.",
    vocab=[("count on", "start at a number and keep going"), ("more", "the number we add on"), ("altogether", "all of them: the total")],
    words=["“First there were ___. Then ___ more. What is the number sentence?”", "“Touch the start. Now say the NEXT number.”",
           "“Is it quicker to start at 5 or at 9? Why?”"],
    routine="See it, touch the start, say the next number, count on, write it. Choral, then partner, then alone.",
    route=["Tell the First, Then story. Name the 2 numbers.", "Say the stem: “I count on from ___.”",
           "Touch the start. Say the NEXT number as jump 1.", "Count on the second number: 1 jump for each.", "Ten frame, then bar model, then number line."],
    ido_watch=["<b>Counts the start as 1 (7, 8, 9 ... 12 for 7 + 6):</b> “Touch 7. The first jump is 8.”",
               "<b>Counts all from 1:</b> “Keep 7 in your head. Only count the 6 more.”"],
    talk="A says a number sentence. B touches the start and counts on aloud. A checks the jumps on fingers. Swap.",
    wedo_watch=["<b>Always starts at the first number:</b> “5 + 9 = 9 + 5. Start at 9: fewer jumps.”",
                "<b>Loses track of the jumps:</b> “Put up 1 finger for each jump.”"],
    stuck="Put the start number on a card in their hand. Count only the more on fingers. Then check on the number line.",
    indep="Check every student's first ★ problem within 2 minutes. A 0 to 20 number line and a bead string on the tables.",
    skip="Protect: count on from a number on the track, bar and line. Leave “start at the greater number” until counting on is secure.",
    exits=["9 + 6 = 15. Shows: starts at 9, says 10 first.", "Start at 11 for 3 + 11 = 14. Shows: starts at the greater number."],
    show="Show 12 + 5 on a number line. “Ron says 12, 13, 14, 15, 16. Is Ron right? What is the first jump?” (13; 12 + 5 = 17.)",
    stems="“To work out ___ + ___, I count on from ___.” “I start on ___ and count on: ___, ___, ___.” “Now there are ___ altogether.”",
    support="A 0 to 20 number line, a bead string, ten frames and mini whiteboards.",
)
L["warm_guide"] = warm_note(STRANDS, "Read every box aloud. Let students touch each balloon, trace each shape and point along the number track.")
L["learn_guide"] = learn_note(["count on", "more", "altogether"], "Keep the first number. Say the next number. Count on the more.",
                              say="“7 + 5. I start on 7. 8, 9, 10, 11, 12. I land on 12.”", student="“To work out ___ + ___, I count on from ___.”",
                              tier2="Hold the start number on a card. Put up 1 finger for each jump. Say each number you land on.",
                              watch="Counting 7 as jump 1. Response: “Touch 7. The first jump is 8.”", ar=["number line", "add"])

finish5(L, {
    "prereq": [
        P("In this problem we say the next number after 13.", "The next number is 1 more.", ["Read 11, 12, 13.", "Say the next number: 14.", "Write 14."],
          "“11, 12, 13 ... what comes next?”", "“After 13 comes ___.”", "Point along the track as you count. " + ar("next"),
          "Count along a 0 to 20 number line, pointing.", "Writing 31. Response: “Say it: four-teen. 1 ten and 4 ones.”", [NT(11, 14, hide=[14], marker=11), NL(10, 20, 13)]),
        P("In this problem we count 1 ten and 7 ones.", "A full ten frame is 10.", ["The full ten frame is 10.", "Count on the 7: 11 to 17.", "Write 17."],
          "“10 ... 11, 12, 13, 14, 15, 16, 17.”", "“1 ten and 7 ones is ___.”", "Point to the full frame: “ten.” " + ar("ten frame", "count on"),
          "Give a bundle of 10 straws and 7 single straws.", "Writing 71. Response: “The ten comes first: seventeen, 17.”", [TFR(17), RK(17)]),
        P("In this problem we add 5 and 3.", "Add: start at 5, then 3 more.", ["Start at 5.", "Say 3 more: 6, 7, 8.", "Write 8."],
          "“First 5. Then 3 more. How many now?”", "“5 + 3 = ___.”", "Hold 5 fingers, then add 3. " + ar("more", "how many"),
          "Run the TA pre-teach story with counters.", "Writing 3. Response: “How many now? Count all of them.”", [TFR(8), NL(0, 10, 5, 3)]),
    ],
    "ido": [
        P("In this problem we add 3 more cars to 5 cars.", "First, then more: we add.", ["First: 5 cars.", "Then 3 more: count on 6, 7, 8.", "Write 5 + 3 = 8."],
          "“First there were 5. Then 3 more. What is the number sentence?”", "“Now there are ___ cars.”", "Gesture: hold 5 in a fist, then add 3 fingers. " + ar("more", "add"),
          "Put 5 counters in a ten frame. Add 3 yellow.", "Counting all from 1. Response: “Keep 5. Count on the 3 more.”", [TFR(8), NL(0, 10, 5, 3)]),
        P("In this problem we count on from 7.", "Keep the first number. Say the next number.", ["Touch the jar: 7.", "Count on 6: 8, 9, 10, 11, 12, 13.", "Write 7 + 6 = 13."],
          "“I will count on from 7. 8, 9, 10, 11, 12, 13.”", "“To work out 7 + 6, I count on from 7.”", "Tap the jar for 7, then each sweet. " + ar("count on"),
          "Put up 1 finger for each sweet.", "Saying 7 as the first count (gets 12). Response: “7 is in the jar. The first count is 8.”",
          [NL(5, 15, 7, 6), RK(13), TFR(13)]),
    ],
    "wedo": [
        P("In this problem we count on from 7 on the number line.", "1 jump for each number we add.", ["Ring 7.", "Jump 5 times: 8, 9, 10, 11, 12.", "Write 12."],
          "“Start at 7. The first jump lands on 8.”", "“7 + 5 = ___.”", "Partners say each number they land on. " + ar("number line", "jump"),
          "Move a finger 1 number for each jump. Count jumps on fingers.", "Writing 11. Response: “Did you land ON 8 for jump 1?”", [NL(6, 14, 7, 5), RK(12)]),
        P("In this problem we count on from 13 on a bar.", "The bar shows the first number and the more.", ["The long bar is 13.", "Count on the 5 cells: 14 to 18.", "Write 18."],
          "“Keep 13. Count on 5.”", "“Now there are ___ altogether.”", "Point: long bar, then the small cells. " + ar("bar model", "altogether"),
          "Touch each small cell as you count on.", "Counting 13 again (gets 17). Response: “13 is the bar. The first cell is 14.”", [BM(13, 5), NL(10, 20, 13, 5)]),
        P("In this problem we choose where to start.", "Start at the greater number: fewer jumps.", ["Jo: 5 then 9 jumps.", "Kim: 9 then 5 jumps.", "Kim makes fewer jumps. Both get 14."],
          "“Is it quicker to start at 5 or at 9?”", "“It is quicker to start at the greater number.”", "Hold up 9 fingers, then 5 fingers. " + ar("greater than", "jump"),
          "Show both on a number line. Count the jumps.", "Circling Jo. Response: “Count the jumps: 9 or 5?”", [NL(0, 20, 9, 5), NL(0, 20, 5, 9)]),
        P("In this problem we check how Mo and Ron count on.", "Do not count the start again.", ["Start at 11.", "The first jump is 12.", "7 jumps: land on 18. Ron is right."],
          "“Start at 11. What is the first jump?”", "“Ron is right. 11 + 7 = ___.”", "Read each count aloud with the class. " + ar("count on"),
          "Put up 1 finger for each number Ron says.", "Choosing Mo. Response: “Mo said 11 again. 11 is the start.”", [NL(10, 20, 11, 7), RK(18)]),
    ],
    "youdo": [
        P("In this problem we count on 3 from 14.", "★ Count on along a track.", ["Ring 14.", "Jump 3 times: 15, 16, 17.", "Write 17."],
          "“Start at 14. Say the next number.”", "“14 + 3 = ___.”", "Point to each jump. " + ar("count on"),
          "Put up 1 finger for each jump.", "Writing 16 (counts 14 as jump 1). Response: “14 is the start. Jump 1 is 15.”", [NL(13, 19, 14, 3), NT(14, 17, hide=[15, 16, 17], marker=14)],
          tell="“Jump 1 lands on the next number after 14.”"),
        P("In this problem we count on from 12 on a bar.", "★ Keep 12, count on 3.", ["The bar is 12.", "Count on the cells: 13, 14, 15.", "Write 15."],
          "“Keep 12. Count on 3.”", "“Sam has ___ sweets.”", "Point: bar, then cells. " + ar("bar model", "more"),
          "Touch each small cell.", "Writing 3. Response: “How many now? Count on from 12.”", [BM(12, 3), NL(10, 20, 12, 3)],
          tell="“Do not count the 12 again.”"),
        P("In this problem we draw 3 more children.", "★ Count on from 8 on ten frames.", ["8 are on the bus.", "Draw 3 more counters.", "Count on: 9, 10, 11. Write 11."],
          "“Start at 8. Count on as you draw.”", "“8 + 3 = ___.”", "Say each number as you draw. " + ar("ten frame", "add"),
          "Use real counters on 2 ten frames.", "Counting all from 1. Response: “You know 8. Count on.”", [TFR(11), NL(5, 15, 8, 3)],
          tell="“Fill the first ten frame first.”"),
        P("In this problem we count on from 6.", "★★ Ring the start. 1 jump for each number.", ["Ring 6.", "Jump 7 times.", "Land on 13. Write 13."],
          "“Ring 6 first.”", "“To work out 6 + 7, I count on from 6.”", "Partners count the jumps. " + ar("number line", "jump"),
          "Count the jumps on fingers.", "Writing 12. Response: “Is jump 1 on 7?”", [NL(5, 15, 6, 7), RK(13)],
          tell="“Count your jumps. Did you make 7?”"),
        P("In this problem we draw 5 more children.", "★★ Count on from 9 across 10.", ["9 are on the bus.", "Draw 5 more counters.", "Count on: 10 to 14. Write 14."],
          "“Start at 9. Count on 5.”", "“9 + 5 = ___.”", "Say each number as you draw. " + ar("count on"),
          "Use real counters on 2 ten frames.", "Writing 13. Response: “Count the counters you drew: 5?”", [TFR(14), NL(5, 15, 9, 5)],
          tell="“Fill the first ten frame, then go to the next.”"),
        P("In this problem we count on from 11.", "★★ Count on 6 on the line.", ["Ring 11.", "Jump 6 times: 12 to 17.", "Write 17."],
          "“Start at 11. The first jump is 12.”", "“11 + 6 = ___.”", "Point to each jump. " + ar("jump", "add"),
          "Count the jumps on fingers.", "Writing 16. Response: “11 is the start. Jump 1 is 12.”", [NL(10, 19, 11, 6), RK(17)],
          tell="“Say the next number for jump 1.”"),
        P("In this problem we start at the greater number.", "★★★ Start at 13: only 2 jumps.", ["Circle 13: it is greater.", "Count on 2: 14, 15.", "Write 15."],
          "“Which number is greater? Start there.”", "“It is quicker to start at the greater number.”", "Point to 13, then 2. " + ar("greater than", "count on"),
          "Give 2 + 13 and 13 + 2 cards. Show they match.", "Starting at 2 (13 jumps). Response: “Start at 13. Only 2 jumps.”", [NL(11, 17, 13, 2), RK(15)],
          tell="“Start at the greater number. Fewer jumps.”", reveals="Starts at the greater number. Skip if overloaded."),
        P("In this problem we check how Ron counts on.", "★★★ Do not count the start again.", ["Ron says 15 again.", "Start at 15. Jump 1 is 16.", "16, 17, 18. Circle false. Write 18."],
          "“Did Ron count 15 again?”", "“It is false. 15 + 3 = ___.”", "Thumbs up true, thumbs down false. " + ar("count on"),
          "Show 15 + 3 on the number line.", "Circling true. Response: “15 is the start. Count 3 jumps.”", [NL(10, 20, 15, 3), RK(18)],
          tell="“Check: the first number Ron says must be 16.”", reveals="Spots counting the start again. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we count on from 9.", "Counts on and says the next number first.", ["Ring 9.", "Jump 6 times: 10 to 15.", "Write 15."],
          "“Read it with me.”", "“9 + 6 = ___.”", "Read the question aloud. " + ar("count on"),
          "Allow fingers to count the jumps.", "Writing 14. Note it. Response: “Jump 1 lands on 10.”", [NL(8, 18, 9, 6)],
          reveals="15. Counts on and says the next number first."),
        P("In this problem we choose where to start for 3 + 11.", "Starts at the greater number.", ["Find the greater number: 11.", "Circle 11.", "Say: “12, 13, 14.”"],
          "“Which number do you start at?”", "“I count on from 11.”", "Read aloud; point to 11. " + ar("greater than"),
          "Allow the number line.", "Circling 3. Note it. Response: “Start at the greater number.”", [NL(10, 20, 11, 3)],
          reveals="Start at 11; 14. Starts at the greater number."),
    ],
})
