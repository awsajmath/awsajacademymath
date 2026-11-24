"""Kindergarten · Near doubles.
Sources: WRM Y1 Spring Block 2 (site block 5) Step 5 teaching slides, worksheet, TA pre-teach, true or false, answers and
its Guide D teaching guide (Curriculum Hub). A near double is a double and 1 more: the 2 parts are 1 apart, so double the
smaller number, then add 1. Pictures are redrawn: double ten frames (red top rows, yellow bottom rows) with the 1 extra
counter in blue. The "double, then subtract 1" route stays at ★★★ (Guide D: teach plus 1 first)."""
import svg  # noqa: F401
from lessons import SBOX, _gd
from defs.k_number_bonds_to_10 import wlines
from defs._k_w09 import trk, fr, TF
from defs._wk14k import choices, things, many
from defs._cc_b5 import guide, P, finish5, warm_note, learn_note
from defs._b010 import ar
from defs._b016 import dtf

TF10 = lambda n: {"k": "tenframe", "count": min(n, 10), **({"frames": 2, "count2": n - 10} if n > 10 else {})}
CT = lambda n: {"k": "counters", "n": n, "color": "red"}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
DI = lambda a, b: {"k": "dice", "dice": 2, "values": [a, b], "total": True}
STEM = "___ + ___ is double ___ plus 1."
C = 24

L = dict(
    id="K_Near_doubles", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "rekenrek", "dice"],
    grade="Kindergarten",
    title="Near doubles",
    ican="I can use a double to work out a near double.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 5",
    student_intro="In this lesson we will use doubles. A near double is a double and 1 more.",
    warm4=[
        dict(q=f'Count the stars.<div class="vis">{things(many("star", 8), s=50, per=4)}</div>', a="8",
             slide="Count the stars.", strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the <b>longer</b> line.<div class="vis">{wlines(210, 120)}</div>', a="the top line",
             slide="Circle the longer line.", strand="Length", when="last term", calc=False),
        dict(q=f'Write the missing number.<div class="vis">{trk([15, 16, None, 18], cell=62, h=58, fs=27)}</div>', a="17",
             slide="Write the missing number: 15, 16, ___, 18", strand="Number track", when="last month", calc=False),
        dict(q=f'Count in 10s.<div class="vis">{trk([70, 80, 90, None], cell=62, h=58, fs=27)}</div>', a="100",
             slide="Count in 10s: 70, 80, 90, ___", strand="Count in 10s", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Double 5 is<div class="vis">{dtf(5, 5, cell=24)}</div><p class="big">{SBOX}</p>', a="10", slide="Double 5 is ___"),
        dict(q=f'<b>1 more</b> than 15 is<p class="big">{SBOX}</p>', a="16", slide="1 more than 15 is ___"),
        dict(q=f'<b>1 less</b> than 9 is<p class="big">{SBOX}</p>', a="8", slide="1 less than 9 is ___"),
    ],
    intro=dict(
        vocab=[("double", "add the same number again"), ("near double", "a double and 1 more"), ("1 more", "the next number")],
        svg=dtf(3, 4, cell=56, extra=True),
        rule="In a near double the 2 parts are 1 apart. Double the smaller number. Then add 1. 3 + 4 is double 3 plus 1.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="Use a double. Work out 5 + 6.", svg=dtf(5, 6, cell=C, extra=True, vert=True),
             work=fr("Double {S} plus 1 = {S}"), a="5 + 6 is double 5 plus 1. Double 5 is 10. 5 + 6 = 11."),
        dict(prompt="Use a double. Work out 8 + 9.", svg=dtf(8, 9, cell=C, extra=True, vert=True),
             work=fr("Double {S} plus 1 = {S}"), a="8 + 9 is double 8 plus 1. Double 8 is 16. 8 + 9 = 17."),
    ],
    wedo=[
        dict(prompt="Use a double. Work out 6 + 7.", svg=dtf(6, 7, cell=C, extra=True, vert=True),
             work=fr("Double {S} plus 1 = {S}"), a="6 + 7 is double 6 plus 1. 12 + 1 = 13."),
        dict(prompt="Tiny works out 5 + 4. Tiny says: “Double 5 is 10. Plus 1 is 11.” True or false? Circle.",
             svg=dtf(5, 4, cell=C, extra=True, vert=True), work=TF + fr("5 + 4 = {B}"),
             a="False. 4 is the smaller number. Double 4 is 8. Plus 1 is 9. 5 + 4 = 9."),
        dict(prompt="Which is greater? Circle.", work=choices(["double 6", "6 + 7"]),
             a="6 + 7. 6 + 7 is double 6 plus 1. 13 is greater than 12."),
    ],
    youdo=[
        dict(stars=1, prompt="Double 1 is 2. Work out 1 + 2.", svg=dtf(1, 2, cell=50, extra=True), work=fr("1 + 2 = {B}"), a="3"),
        dict(stars=1, prompt="Use a double. Work out 4 + 3.", svg=dtf(4, 3, cell=50, extra=True),
             work=fr("Double {S} plus 1 = {S}"), a="Double 3 plus 1. 4 + 3 = 7."),
        dict(stars=1, prompt="This is double 4. Draw 1 more counter. Work out 4 + 5.", svg=dtf(4, 4, cell=50, frames=1, write=True),
             work=fr("4 + 5 = {B}"), a="Draw 1 on the bottom row. 8 + 1 = 9."),
        dict(stars=2, prompt="Use a double. Work out 6 + 5.", svg=dtf(6, 5, cell=C, extra=True, vert=True),
             work=fr("Double {S} plus 1 = {S}"), a="Double 5 plus 1. 10 + 1 = 11."),
        dict(stars=2, prompt="Use a double. Work out 9 + 8.", svg=dtf(9, 8, cell=C, extra=True, vert=True),
             work=fr("Double {S} plus 1 = {S}"), a="Double 8 plus 1. 16 + 1 = 17."),
        dict(stars=2, prompt="Use a double. Work out 7 + 6.", work=fr("Double {S} plus 1 = {S}"),
             a="Double 6 plus 1. 12 + 1 = 13."),
        dict(stars=3, prompt="Sam knows: double 6 is 12. Use it. Work out 6 + 5.", svg=dtf(6, 6, cell=C, vert=True),
             work=fr("6 + 5 = {B}"), a="11. 5 is 1 less than 6. 12 subtract 1 is 11."),
        dict(stars=3, prompt="Ron says: “3 + 4 is double 4 plus 1.” True or false? Circle.", work=TF + fr("3 + 4 = {B}"),
             a="False. 3 + 4 is double 3 plus 1. 3 + 4 = 7."),
    ],
    exit=[
        dict(wide=True, prompt="Use a double. Work out 9 + 10.", svg=dtf(9, 10, cell=30, extra=True),
             work=fr("Double {S} plus 1 = {S}"), a="9 + 10 is double 9 plus 1. 18 + 1 = 19."),
        dict(wide=True, prompt="Is 15 double 7 plus 1? Circle true or false.", work=TF,
             a="True. Double 7 is 14. 14 plus 1 is 15."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 5 · Near doubles"
L["guide_url"] = "https://drive.google.com/file/d/1ulTAu7Td0UKwXKl6JamEcikpD_79YChX/view"
STRANDS = ["count", "length", "number track", "count in 10s"]
L["guide"] = guide(
    one="A near double is a double we know, and 1 more: “___ + ___ is double ___ plus 1.”",
    dnm="double the SMALLER number, then add 1. 5 + 4 is double 4 plus 1 (9), not double 5 plus 1 (11).",
    model="Double ten frame: the double in red and yellow, the 1 extra counter in blue.",
    avoid="Counting all from 1. The × sign and “times”. The “double, then subtract 1” route before plus 1 is secure (★★★ only).",
    strands=STRANDS,
    checks=["Double 5 is 10.", "1 more than 15 is 16.", "1 less than 9 is 8."],
    gate="if doubles to 10 are not secure, near doubles cannot work. Run the TA pre-teach: build double 4 = 8, then add 1 more: 9.",
    vocab=[("double", "add the same number again"), ("near double", "a double and 1 more"), ("1 more", "the next number")],
    words=["“What double is this close to?”", "“Which number is smaller? Double it.”", "“Build the double. Then add 1.”",
           "“___ + ___ is double ___ plus 1.”"],
    routine="See it, touch it, say it, write it. Choral, then partner, then alone.",
    route=["Recap: double ___ is ___ on the ten frame.", "Show a near double: “3 + 4. The parts are 1 apart.”",
           "Find the smaller number. Build its double.", "Add the 1 extra counter: 3 + 4 = 7.",
           "Say the stem: “___ + ___ is double ___ plus 1.”", "Only then: Tiny's mistake, compare, and Sam's “subtract 1”."],
    ido_watch=["<b>Doubles the greater number, then adds 1:</b> “Which number is smaller? Double that one.”",
               "<b>Loses count past 10:</b> “1 full ten and how many more?”"],
    talk="A says a near double. B finds the smaller number and says the double. Together: “___ + ___ is double ___ plus 1.” Swap.",
    wedo_watch=["<b>Tiny's mistake (5 + 4 = 11):</b> “4 is smaller. Double 4 is 8. Plus 1 is 9.”",
                "<b>Counts all from 1:</b> “What double do you know? Start there.”"],
    stuck="Forced choice: “5 + 6: double 5 or double 6?” Then build it on the ten frame and add the blue counter.",
    indep="Check every student's first ★ problem within 2 minutes. Ten frames and red, yellow and blue counters on the tables.",
    skip="Protect: plus 1 near doubles on the ten frame. Leave Sam's “subtract 1” and the true or false until plus 1 is secure.",
    exits=["9 + 10 = 19. Shows: doubles the smaller number and adds 1.", "15 is double 7 plus 1: true. Shows: reasons with a double."],
    show="Show Tiny: “5 + 4. Double 5 is 10. Plus 1 is 11.” “What mistake did Tiny make?” (Double the smaller number: 8 + 1 = 9.)",
    stems="“___ + ___ is double ___ plus 1.” “___ is the smaller number.” “Double ___ is ___.”",
    support="2 ten frames, red, yellow and blue counters, a bead string and mini whiteboards.",
)
L["warm_guide"] = warm_note(STRANDS, "Read every box aloud. Let students touch each star, trace each line and point along the tracks.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: double, near double, 1 more.",
                       point="A near double is a double and 1 more. Double the smaller number. Then add 1.",
                       steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                              "Say the stem: choral, partner, alone."],
                       say="“3 + 4. 3 is smaller. Double 3 is 6. Plus 1 is 7.”", student="“3 + 4 is double 3 plus 1.”",
                       ell="Say each word. Students repeat. Point to the picture. " + ar("double", "1 more"),
                       tier2="Build double 3 with red and yellow counters. Add 1 blue counter. Count the total.",
                       watch="Doubling 4 (gets 9). Response: “Which number is smaller? Double that one.”")

finish5(L, {
    "prereq": [
        P("In this problem we say double 5.", "Double 5 is 5 + 5.", ["Count the top row: 5.", "Count on the bottom row: 6 to 10.", "Write 10."],
          "“Double 5 is 5 + 5.”", "“Double 5 is ___.”", "Hold up 5 fingers on each hand. " + ar("double"),
          "Build 5 and 5 on a ten frame.", "Writing 7 (adds 2). Response: “Double means 5 again.”", [TF10(10), DI(5, 5)]),
        P("In this problem we find 1 more than 15.", "1 more is the next number.", ["Find 15 on the bead string.", "Say the next number.", "Write 16."],
          "“What is 1 more than 15?”", "“1 more than 15 is ___.”", "Point up for 1 more. " + ar("1 more"),
          "Slide 15 beads, then 1 more.", "Writing 14. Response: “1 more is the next number, going up.”", [RK(16), TF10(16)]),
        P("In this problem we find 1 less than 9.", "1 less is the number before.", ["Show 9.", "Take 1 away.", "Write 8."],
          "“What is 1 less than 9?”", "“1 less than 9 is ___.”", "Point down for 1 less. " + ar("1 less"),
          "Take 1 counter off 9 on a ten frame.", "Writing 10. Response: “1 less goes down: 8.”", [TF10(9), CT(9)]),
    ],
    "ido": [
        P("In this problem we use double 5 to work out 5 + 6.", "6 is 1 more than 5. Double 5, then add 1.", ["Find the smaller number: 5.", "Double 5 is 10.", "Add the blue counter: 11."],
          "“6 is 1 more than 5. So double 5 and add 1.”", "“5 + 6 is double 5 plus 1.”", "Point to red, yellow, then blue. " + ar("double", "1 more"),
          "Build double 5 with counters. Add 1 blue counter.", "Saying 12 (double 6). Response: “5 is smaller. Double 5, then 1 more.”", [TF10(11), CT(11)]),
        P("In this problem we use double 8 to work out 8 + 9.", "9 is 1 more than 8. Double 8, then add 1.", ["Find the smaller number: 8.", "Double 8 is 16.", "Add the blue counter: 17."],
          "“1 full ten and 6 is 16. Plus 1 is 17.”", "“8 + 9 is double 8 plus 1.”", "Point to the full frame: “ten.” " + ar("double", "ten frame"),
          "Build double 8 on 2 ten frames. Add 1 blue counter.", "Saying 18. Response: “Double 8, not double 9.”", [TF10(17), RK(17)]),
    ],
    "wedo": [
        P("In this problem we use double 6 to work out 6 + 7.", "Double the smaller number, then add 1.", ["Find the smaller number: 6.", "Double 6 is 12.", "Plus 1 is 13."],
          "“What double is this close to?”", "“6 + 7 is double 6 plus 1.”", "Partners say the stem. " + ar("double", "1 more"),
          "Build double 6. Add 1 blue counter.", "Saying 14 (double 7). Response: “Which number is smaller?”", [TF10(13), RK(13)]),
        P("In this problem we check Tiny. Tiny works out 5 + 4.", "Double the smaller number: 4.", ["4 is smaller than 5.", "Double 4 is 8.", "Plus 1 is 9. Circle false."],
          "“Did Tiny double the smaller number?”", "“It is false. 5 + 4 = 9.”", "Thumbs up true, thumbs down false. " + ar("double"),
          "Build 5 and 4 on a ten frame. Count.", "Circling true. Response: “Count the counters: 9 or 11?”", [TF10(9), CT(9)]),
        P("In this problem we compare double 6 and 6 + 7.", "6 + 7 is double 6 and 1 more.", ["Double 6 is 12.", "6 + 7 is double 6 plus 1: 13.", "13 is greater. Circle 6 + 7."],
          "“Which is greater: double 6 or 6 + 7?”", "“6 + 7 is greater. It is 1 more.”", "Point up for greater. " + ar("greater than", "double"),
          "Build both on ten frames. Compare.", "Circling double 6. Response: “6 + 7 has 1 more counter.”", [TF10(12), TF10(13)]),
    ],
    "youdo": [
        P("In this problem we use double 1 to work out 1 + 2.", "★ Double 1, then add 1.", ["Double 1 is 2.", "Add the blue counter.", "Write 3."],
          "“Double 1 is 2. Plus 1?”", "“1 + 2 = ___.”", "Point to red, yellow, then blue. " + ar("double", "1 more"),
          "Use 3 real counters.", "Writing 2. Response: “Count the blue counter too.”", [TF10(3), CT(3)],
          tell="“Count the blue counter too.”"),
        P("In this problem we use double 3 to work out 4 + 3.", "★ Double the smaller number: 3.", ["3 is smaller.", "Double 3 is 6.", "Plus 1 is 7."],
          "“Which number is smaller?”", "“4 + 3 is double 3 plus 1.”", "Point to the smaller number. " + ar("double"),
          "Build double 3. Add 1.", "Writing 4. Response: “Write the number you double: 3.”", [TF10(7), RK(7)],
          tell="“Double the smaller number.”"),
        P("In this problem we draw 1 more to make 4 + 5.", "★ Double 4 and 1 more.", ["Double 4 is 8.", "Draw 1 more on the bottom row.", "Count: 9. Write 9."],
          "“Double 4 is 8. Draw 1 more.”", "“4 + 5 = ___.”", "Say “1 more” as you draw. " + ar("1 more"),
          "Use real counters first.", "Drawing 2. Response: “Only 1 more.”", [TF10(9), CT(9)],
          tell="“Draw only 1 counter.”"),
        P("In this problem we use double 5 to work out 6 + 5.", "★★ Double the smaller number: 5.", ["5 is smaller.", "Double 5 is 10.", "Plus 1 is 11."],
          "“Which number is smaller?”", "“6 + 5 is double 5 plus 1.”", "Partners say the stem. " + ar("double", "1 more"),
          "Build double 5. Add 1 blue counter.", "Writing 12 (double 6). Response: “5 is smaller. Double 5.”", [TF10(11), RK(11)],
          tell="“The blue counter is the 1 more.”"),
        P("In this problem we use double 8 to work out 9 + 8.", "★★ Double 8, then add 1.", ["8 is smaller.", "Double 8 is 16.", "Plus 1 is 17."],
          "“1 full ten and 6 is 16.”", "“9 + 8 is double 8 plus 1.”", "Point to the full frame: “ten.” " + ar("double", "ten frame"),
          "Build double 8 on 2 ten frames.", "Writing 18. Response: “Double 8, not double 9.”", [TF10(17), RK(17)],
          tell="“Count the full ten frame as 10.”"),
        P("In this problem we use double 6 to work out 7 + 6.", "★★ No picture: say the double.", ["6 is smaller.", "Double 6 is 12.", "Plus 1 is 13."],
          "“Say the double first.”", "“7 + 6 is double 6 plus 1.”", "Say the double to a partner. " + ar("double", "1 more"),
          "Build it on ten frames.", "Writing 14. Response: “Double 6, not double 7.”", [TF10(13), RK(13)],
          tell="“Say the double before you write.”"),
        P("In this problem we use double 6 to work out 6 + 5.", "★★★ 5 is 1 less than 6: subtract 1.", ["Double 6 is 12.", "5 is 1 less than 6.", "12 subtract 1 is 11."],
          "“5 is 1 less than 6. So subtract 1.”", "“6 + 5 is double 6 subtract 1.”", "Point down for 1 less. " + ar("double", "1 less"),
          "Build double 6. Take 1 yellow counter away.", "Writing 13 (adds 1). Response: “5 is 1 less. Subtract 1.”", [TF10(11), CT(12)],
          tell="“Is 5 more or less than 6?”", reveals="Uses a greater double and subtracts 1. Skip if overloaded."),
        P("In this problem we check Ron. Ron says 3 + 4 is double 4 plus 1.", "★★★ Double the smaller number.", ["3 is smaller.", "3 + 4 is double 3 plus 1.", "Circle false. Write 7."],
          "“Did Ron double the smaller number?”", "“It is false. 3 + 4 = 7.”", "Thumbs up or down. " + ar("double"),
          "Build 3 and 4 on a ten frame.", "Circling true. Response: “Double 4 plus 1 is 9. Count 3 + 4.”", [TF10(7), DI(3, 4)],
          tell="“Find the smaller number first.”", reveals="Spots doubling the greater number. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we use double 9 to work out 9 + 10.", "Doubles the smaller number, then adds 1.", ["9 is smaller.", "Double 9 is 18.", "Plus 1 is 19."],
          "“Read it with me.”", "“9 + 10 is double 9 plus 1.”", "Read the question aloud. " + ar("double"),
          "Allow counters on ten frames.", "Writing 20. Note it. Response: “Double the smaller number.”", [TF10(19)],
          reveals="Double 9 plus 1, 19. Chooses the double and adds 1."),
        P("In this problem we check if 15 is double 7 plus 1.", "Reasons with a double.", ["Double 7 is 14.", "Plus 1 is 15.", "Circle true."],
          "“Is 15 double 7 plus 1?”", "“Double 7 is 14. Plus 1 is 15.”", "Thumbs up true, thumbs down false. " + ar("double"),
          "Allow counters.", "Circling false. Note it. Response: “Work out double 7 first.”", [TF10(15)],
          reveals="True, 14 + 1 = 15. Reasons with a double."),
    ],
})
