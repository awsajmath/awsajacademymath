"""G2 · Subtract lengths (WRM Y3 Spring Block 2 Step 9; site block 5 step 9).
Sources: the step's teaching slides (starter: 1 cm = 10 mm, 3 cm = 30 mm, the difference between 2 and 6, a fish on a
ruler 40 mm; a train and a van on rulers: the van does not start at 0, so 5 − 2 = 3 cm and the train is 3 cm longer;
two cars: 4 m 50 cm − 145 cm = 305 cm with an exchange; mixed units 3 cm − 10 mm = 2 cm, 9 cm − 80 mm = 10 mm,
1 m − 100 mm = 90 cm; a table where rows and columns make 1 m), the worksheet (a toy bus and boat on rulers, the rope
and the swing, three children's heights, ribbon left, number sentences, string used, the magic square) and its Guide D
(exit ticket: 4 m 50 cm − 145 cm, 3 cm − 10 mm). Simplified for SPED/ELL: check the units, convert, then subtract;
bar models for "left" and comparison bars for "difference"; the magic square is left out. Qatari names."""
import svg
from lessons import BOX, choices
from defs._cc_b5 import frame, guide, P, finish5, warm_note, calc
from defs._g2_w09 import bm, cmp
from defs._wk14g2 import on_ruler
from defs._b018 import ar, learn_note4

PW = lambda whole, parts, ans: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": "cm", "answer": ans}
CMPB = lambda a, va, b, vb, ans: {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": va}, {"label": b, "value": vb}], "diff": "?", "unit": "cm", "answer": ans}
COL = lambda a, b: {"k": "columnmethod", "op": "-", "a": a, "b": b}
CV = lambda v, f, t, ans: {"k": "convert", "from": f, "to": t, "value": v, "answer": ans}
RL = lambda s, e, obj="crayon", n=12: {"k": "ruler", "unit": "cm", "length": n, "start": s, "end": e, "object": obj, "marks": "mm"}
NL = lambda lo, hi, a, b: {"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all", "jumps": [[a, b, "?"]]}

L = dict(
    id="G2_Subtract_lengths", warm_h=30, check_h=46,
    tools=["barmodel", "ruler", "columnmethod", "convert", "numberline"],
    grade="Grade 2",
    title="Subtract lengths",
    ican="I can subtract lengths. I make the units the same first.",
    ccss="2.MD.B.5",
    wrm="WRM Year 3 · Spring Block 2 · Step 9",
    student_intro="In this lesson we will subtract lengths. We find how much is left and the difference.",
    warm4=[
        calc("6 + 9 =", "15", slide="6 + 9 = ___", strand="Add", when="fluency"),
        dict(q=f'Complete.<div class="vis">{svg.dot_array(4, 4)}</div><p class="frame">4 × 4 = {BOX}</p>', a="16",
             slide="4 rows of 4. 4 × 4 = ___", strand="Multiply", when="last month", calc=False),
        dict(q=f'Circle the greater number.{choices(["452", "425"])}', a="452", slide="Which is greater: 452 or 425?",
             strand="Place value", when="last term", calc=False),
        dict(q=f'Write the time.<div class="vis">{svg.clock(3, 30)}</div><p class="frame">half past {BOX}</p>', a="half past 3",
             slide="The clock shows half past ___.", strand="Time", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Complete.<p class="big">3 cm = {BOX} mm</p>', a="30", slide="3 cm = ___ mm"),
        dict(q=f'Find the difference between 2 and 6.<p class="frame">{BOX}</p>', a="4", slide="The difference between 2 and 6 is ___."),
        calc("72 − 35 =", "37", slide="72 − 35 = ___"),
    ],
    intro=dict(
        vocab=[("difference", "how much longer or shorter"), ("convert", "change to another unit: 10 mm = 1 cm"), ("shorter", "has less length")],
        svg=cmp("Van", "3 cm", "Train", "6 cm", wa=3, wb=6, W=360),
        rule="Same unit first. Then subtract. 3 cm − 10 mm = 3 cm − 1 cm = 2 cm. The train is 6 cm. The van is 3 cm. The difference is 3 cm.",
        stem="The difference between the lengths is ___.",
    ),
    ido=[
        dict(prompt="The crayon does not start at 0. Find its length.", svg=on_ruler(3, start=2, n=7, kind="crayon", ppu=52),
             work=frame(f'Start: {BOX}') + frame(f'Length: {BOX} cm'), a="Start 2, end 5, so 5 − 2 = 3 cm"),
        dict(prompt="A rope is 3 m and 60 cm long. 125 cm is cut off. How much is left?",
             svg=bm("3 m and 60 cm", ["125 cm", "?"], widths=[125, 235]),
             work=frame(f'Left: {BOX} cm') + frame(f'{BOX} m') + frame(f'{BOX} cm'), a="235 cm = 2 m and 35 cm"),
        dict(prompt="Find 9 cm − 80 mm. Write the answer in mm.", work=frame(f'9 cm = {BOX} mm') + frame(f'9 cm − 80 mm = {BOX} mm'),
             a="90 mm, so 90 − 80 = 10 mm"),
    ],
    wedo=[
        dict(prompt="The pencil does not start at 0. Find its length.", svg=on_ruler(7, start=3, n=11, kind="pencil", ppu=40),
             work=frame(f'Length: {BOX} cm'), a="10 − 3 = 7 cm"),
        dict(prompt="Find 1 m − 100 mm in cm.", work=frame(f'100 mm = {BOX} cm') + frame(f'Answer: {BOX} cm'), a="10 cm, so 100 − 10 = 90 cm"),
        dict(prompt="Find the difference between the ribbons.", svg=cmp("Red", "9 cm", "Blue", "15 cm", wa=9, wb=15, W=300, h=66),
             work=frame(f'15 cm − 9 cm = {BOX} cm'), a="6 cm"),
        dict(prompt="Fatima is 135 cm tall. Aisha is 1 m and 15 cm tall. Find the difference.",
             work=frame(f'Aisha: {BOX} cm') + frame(f'Difference: {BOX} cm'), a="115 cm, so 135 − 115 = 20 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="The marker does not start at 0. Find its length.", svg=on_ruler(6, start=1, n=8, kind="marker", ppu=44),
             work=frame(f'Length: {BOX} cm'), a="7 − 1 = 6 cm"),
        dict(stars=1, prompt="Complete. 2 m is 200 cm.", work=frame(f'2 m − 50 cm = {BOX} cm'), a="150 cm"),
        dict(stars=1, prompt="Complete. Convert 2 cm to mm first.", work=frame(f'85 mm − 2 cm = {BOX} mm'), a="65 mm"),
        dict(stars=2, prompt="A rope is 4 m and 50 cm long. 2 m is used for a swing. How much is left?",
             svg=bm("4 m and 50 cm", ["2 m", "?"], widths=[200, 250]),
             work=frame(f'{BOX} m') + frame(f'{BOX} cm'), a="450 − 200 = 250 cm = 2 m and 50 cm"),
        dict(stars=2, prompt="Maryam is 128 cm tall. Noora is 30 mm shorter. Find Noora's height.",
             work=frame(f'30 mm = {BOX} cm') + frame(f'Noora: {BOX} cm'), a="3 cm, so 128 − 3 = 125 cm"),
        dict(stars=2, prompt="Complete. 100 mm is 10 cm.", work=frame(f'100 mm − {BOX} cm = 6 cm'), a="4 cm"),
        dict(stars=3, prompt="Amna has 5 m of ribbon. Amna uses 78 cm. How much is left? Write it in m and cm.",
             work=frame(f'Left: {BOX} cm') + frame(f'{BOX} m') + frame(f'{BOX} cm'), a="422 cm = 4 m and 22 cm"),
        dict(stars=3, prompt="Yousef has 10 m of string. 7 m and 45 cm is left. How much string did Yousef use?",
             svg=bm("10 m", ["7 m and 45 cm", "?"], widths=[745, 255]),
             work=frame(f'{BOX} m') + frame(f'{BOX} cm'), a="1,000 − 745 = 255 cm = 2 m and 55 cm"),
    ],
    exit=[
        dict(wide=True, prompt="Find 4 m and 50 cm − 145 cm. Write the answer in m and cm.",
             work=frame(f'4 m and 50 cm = {BOX} cm') + frame(f'Answer: {BOX} m and {BOX} cm'), a="450 cm; 450 − 145 = 305 cm = 3 m and 5 cm"),
        dict(wide=True, prompt="Complete. Convert 10 mm first.", work=frame(f'10 mm = {BOX} cm') + frame(f'3 cm − 10 mm = {BOX} cm'),
             a="1 cm, so 3 − 1 = 2 cm"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 9 · Subtract lengths"
L["guide_url"] = "https://drive.google.com/file/d/1sIG-6BbEkCgyznJ30Uxj5AhhmZXNhuu4/view"
L["guide"] = guide(
    one="To subtract lengths or find a difference we put them in the same unit first, then subtract: “The difference between the lengths is ___.”",
    dnm="a ruler reading is the length only when the object starts at 0 (from 2 to 5 is 3 cm, not 5 cm). Convert before subtracting: 3 cm − 10 mm = 3 cm − 1 cm = 2 cm. Give the answer in the unit the question asks for.",
    model="A bar model: the whole with a part cut off (left), or a long bar and a short bar (difference). Column subtraction beside it.",
    avoid="Reading the end number of a ruler when the object does not start at 0. Subtracting the numbers with mixed units. Long magic-square puzzles.",
    strands=["add", "multiply", "place value", "time"],
    checks=["3 cm = 30 mm.", "The difference between 2 and 6 is 4.", "72 − 35 = 37 (an exchange)."],
    gate="if converting mm, cm and m is not secure, stay with a ruler and a meter stick first. Every length must be in one unit before subtracting.",
    vocab=[("difference", "how much longer or shorter"), ("convert", "change to another unit: 10 mm = 1 cm"), ("shorter", "has less length")],
    words=["“Does it start at zero? If not, subtract.”", "“Which unit does the answer need? Convert first.”", "“How much longer? How much shorter? We subtract.”"],
    routine="Read it. Find the unit the answer needs. Convert. Draw the bars. Subtract. Say the difference. Rehearse: choral, partner, alone.",
    route=["Crayon from 2 to 5 on a ruler: 5 − 2 = 3 cm.", "Rope: 360 cm − 125 cm = 235 cm = 2 m and 35 cm (exchange).",
           "9 cm − 80 mm: 90 mm − 80 mm = 10 mm."],
    ido_watch=["<b>Says the crayon is 5 cm:</b> “Where does it start? 2 to 5: subtract.”",
               "<b>Forgets to exchange (0 − 5 written as 5):</b> “Exchange 1 ten for 10 ones, then subtract.”"],
    talk="A points to the two lengths and says “same unit?” B converts and subtracts. Both say “The difference between the lengths is ___.” Swap.",
    wedo_watch=["<b>Adds for “difference” (24 cm):</b> “The gap between the bars is the difference. Subtract.”",
                "<b>Answer in the wrong unit:</b> “The question says cm. Convert your answer.”"],
    stuck="Forced choice: “Does the pencil start at 0 or at 3?” Then count the cm from 3 to 10.",
    indep="Check every student's first ★ problem within 2 minutes. Keep 1 cm = 10 mm and 1 m = 100 cm on the board.",
    skip="Protect: convert, subtract in the same unit, find the difference. Leave the ★★★ ribbon and string problems until same-unit subtraction is secure.",
    exits=["4 m and 50 cm − 145 cm = 305 cm = 3 m and 5 cm. Shows: converts, subtracts with an exchange, writes m and cm.",
           "3 cm − 10 mm = 2 cm. Shows: converts before subtracting."],
    show="Show the crayon on a ruler from 2 to 5. “Is it 5 cm? Why not? What is it really?” (3 cm.)",
    stems="“It does not start at 0, so I subtract.” “3 cm is the same as 30 mm.” “The difference between the lengths is ___.”",
    support="Rulers with mm marks, a meter stick, the unit facts card and bar model cards (whole and part, long and short bar).",
)
L["warm_guide"] = warm_note(["add", "multiply", "place value", "time"], "Give counters for box 2, base ten for box 3 and a clock for box 4.")
L["learn_guide"] = learn_note4(
    ["difference", "convert", "shorter"], "Same unit first, then subtract. The gap between a long bar and a short bar is the difference.",
    say="“How much longer is the train? We subtract.”", student="“The difference between the lengths is ___.”",
    tier2="Lay a 6 cm strip and a 3 cm strip side by side. Point to the gap.",
    watch="Adding 6 and 3. Response: “Difference means the gap. Subtract: 6 − 3.”", ar_words=("difference", "convert", "shorter"))

finish5(L, {
    "prereq": [
        P("In this problem we convert 3 cm to mm.", "1 cm = 10 mm, so 3 cm = 30 mm.", ["1 cm is 10 mm.", "Count in 10s: 10, 20, 30.", "Write 30."],
          "“How many mm in 1 cm? In 3 cm?”", "“3 cm is ___ mm.”",
          "Point to 3 cm on a ruler. " + ar("millimeter", "centimeter"), "Count the mm marks in 10s on a ruler.",
          "Writing 3 or 300. Response: “Each cm is 10 mm. 10, 20, 30.”", [CV(3, "cm", "mm", 30), RL(0, 3, "crayon", 5)],
          stuck="Gate: count 10 small marks in 1 cm on a ruler."),
        P("In this problem we find the difference between 2 and 6.", "Count on from 2 to 6.", ["Start at 2.", "Count on to 6: 3, 4, 5, 6.", "That is 4 jumps. Write 4."],
          "“How many from 2 to 6?”", "“The difference between 2 and 6 is ___.”",
          "Show 2 and 6 fingers. " + ar("difference", "subtract"), "Count on along a number line from 2 to 6.",
          "Writing 8 (adds). Response: “Difference: how many from 2 to 6? Count on.”", [NL(0, 8, 2, 6), {"k": "numbertrack", "from": 0, "to": 10, "marker": 2}]),
        P("In this problem we subtract 35 from 72.", "Exchange 1 ten for 10 ones.", ["2 − 5: not enough ones.", "Exchange 1 ten: 12 ones.", "12 − 5 = 7. 6 − 3 = 3.", "Write 37."],
          "“Not enough ones. What do we exchange?”", "“72 − 35 = ___.”",
          "Point to the ones, then the tens. " + ar("subtract", "difference"), "Build 72 with base ten. Take away 35.",
          "Writing 43 (5 − 2). Response: “Start with the top number: 2 − 5. Exchange a ten.”", [COL(72, 35), {"k": "pvchart", "cols": ["T", "O"], "digits": 72}]),
    ],
    "ido": [
        P("In this problem we find the length of a crayon.", "It does not start at 0: end − start.", ["Find the start: 2.", "Find the end: 5.", "Subtract: 5 − 2 = 3 cm."],
          "“Does it start at zero? If not, subtract.”", "“It starts at ___ and ends at ___. It is ___ cm long.”",
          "Point to the start and the end. " + ar("ruler", "length"), "Use a real ruler and crayon. Slide it to 0 to check.",
          "Saying 5 cm. Response: “Where does it start? 2 to 5 is 3 cm.”", [RL(2, 5, "crayon", 10), NL(0, 7, 2, 5)]),
        P("In this problem we find how much rope is left.", "Same unit: 3 m and 60 cm = 360 cm.", ["Convert: 3 m and 60 cm = 360 cm.", "Subtract: 360 − 125. Exchange 1 ten.", "Left: 235 cm.", "Write 2 m and 35 cm."],
          "“Not enough ones: exchange a ten for ten ones.”", "“235 cm is 2 m and 35 cm.”",
          "Show “cut off” with a scissor gesture. " + ar("left", "subtract"), "Use a bar strip. Fold off the 125 cm part.",
          "Writing 245 (0 − 5 as 5). Response: “0 − 5: exchange 1 ten for 10 ones.”", [PW(360, [125, "?"], 235), COL(360, 125)]),
        P("In this problem we subtract 80 mm from 9 cm.", "The answer is in mm: convert 9 cm.", ["Convert: 9 cm = 90 mm.", "Subtract: 90 − 80 = 10.", "Write 10 mm."],
          "“Which unit does the answer need? Convert first.”", "“9 cm is 90 mm. The difference is ___ mm.”",
          "Point to the unit in the answer. " + ar("convert", "millimeter"), "Find 9 cm and 80 mm on a ruler.",
          "Writing 1 (9 − 8) or 71. Response: “9 cm is 90 mm. 90 − 80.”", [CV(9, "cm", "mm", 90), CMPB("9 cm", 90, "80 mm", 80, 10)]),
    ],
    "wedo": [
        P("In this problem we find the length of a pencil.", "End − start: 10 − 3.", ["Find the start: 3.", "Find the end: 10.", "Subtract: 10 − 3 = 7 cm."],
          "“Where does it start? Where does it end?”", "“It is ___ cm long.”",
          "Partners point to the start and the end. " + ar("ruler", "length"), "Count the cm spaces from 3 to 10.",
          "Saying 10 cm. Response: “It starts at 3. 10 − 3.”", [RL(3, 10, "pencil", 12), NL(0, 11, 3, 10)]),
        P("In this problem we subtract 100 mm from 1 m.", "Write both in cm: 100 cm − 10 cm.", ["Convert: 100 mm = 10 cm.", "1 m = 100 cm.", "Subtract: 100 − 10 = 90 cm."],
          "“Same unit first. Which unit?”", "“1 m − 100 mm is ___ cm.”",
          "Show a meter stick and 10 cm. " + ar("convert", "meter"), "Cover 10 cm of a meter stick. Count the rest.",
          "Writing 0 (100 − 100). Response: “100 mm is 10 cm, not 100 cm.”", [CV(100, "mm", "cm", 10), PW(100, [10, "?"], 90)]),
        P("In this problem we find the difference between 2 ribbons.", "Difference: subtract the short from the long.", ["Both are cm.", "Subtract: 15 − 9 = 6.", "Write 6 cm."],
          "“How much longer is the blue ribbon?”", "“The difference between the lengths is ___ cm.”",
          "Point to the gap in the bars. " + ar("difference", "longer"), "Lay 15 cm and 9 cm strips side by side.",
          "Writing 24 (adds). Response: “The gap is the difference. Subtract.”", [CMPB("Blue", 15, "Red", 9, 6), NL(8, 16, 9, 15)]),
        P("In this problem we find the difference in height.", "Same unit: 1 m and 15 cm = 115 cm.", ["Convert: 1 m and 15 cm = 115 cm.", "Subtract: 135 − 115 = 20.", "Write 20 cm."],
          "“Same unit first. Then subtract.”", "“The difference is ___ cm.”",
          "Gesture “tall” and “shorter”. " + ar("height", "difference"), "Mark 115 cm and 135 cm on a wall tape.",
          "Writing 120 (135 − 15). Response: “1 m and 15 cm is 115 cm.”", [CV(1, "m", "cm", 100), CMPB("Fatima", 135, "Aisha", 115, 20)]),
    ],
    "youdo": [
        P("In this problem we find the length of a marker.", "★ End − start: 7 − 1.", ["Find the start: 1.", "Find the end: 7.", "Subtract: 7 − 1 = 6 cm."],
          "“Where does it start?”", "“It is ___ cm long.”",
          "Point to the start. " + ar("ruler", "length"), "Count the cm spaces from 1 to 7.",
          "Writing 7. Response: “It starts at 1, not 0. 7 − 1.”", [RL(1, 7, "marker", 10)],
          tell="“Look at the start. It is not 0.”"),
        P("In this problem we subtract 50 cm from 2 m.", "★ 2 m = 200 cm.", ["Convert: 2 m = 200 cm.", "Subtract: 200 − 50 = 150.", "Write 150."],
          "“How many cm in 2 m?”", "“2 m − 50 cm is ___ cm.”",
          "Show 2 meter sticks. " + ar("meter", "subtract"), "Use 2 meter sticks. Cover 50 cm.",
          "Writing 48 (50 − 2). Response: “2 m is 200 cm. 200 − 50.”", [CV(2, "m", "cm", 200), PW(200, [50, "?"], 150)],
          tell="“Convert 2 m to cm first.”"),
        P("In this problem we subtract 2 cm from 85 mm.", "★ 2 cm = 20 mm.", ["Convert: 2 cm = 20 mm.", "Subtract: 85 − 20 = 65.", "Write 65."],
          "“The answer is in mm. Convert 2 cm.”", "“85 mm − 2 cm is ___ mm.”",
          "Point to mm and cm. " + ar("convert", "millimeter"), "Find 85 mm on a ruler. Count back 2 cm.",
          "Writing 83. Response: “2 cm is 20 mm. 85 − 20.”", [CV(2, "cm", "mm", 20), COL(85, 20)],
          tell="“Look out: mm and cm. Convert first.”"),
        P("In this problem we find how much rope is left.", "★★ 4 m and 50 cm = 450 cm. 2 m = 200 cm.", ["Convert: 450 cm and 200 cm.", "Subtract: 450 − 200 = 250.", "Write 2 m and 50 cm."],
          "“How much is left? Subtract.”", "“There is ___ m and ___ cm left.”",
          "Use a scissor gesture for “used”. " + ar("left", "meter"), "Fold a paper strip. Cover the 2 m part.",
          "Writing 2 m and 48 cm (50 − 2). Response: “Same unit: 450 cm − 200 cm.”", [PW(450, [200, "?"], 250), CV(2, "m", "cm", 200)],
          tell="“Write both lengths in cm first.”"),
        P("In this problem we find Noora's height.", "★★ Shorter means subtract. 30 mm = 3 cm.", ["Convert: 30 mm = 3 cm.", "Shorter: subtract 128 − 3.", "Noora is 125 cm."],
          "“Noora is shorter. Add or subtract?”", "“Noora is ___ cm tall.”",
          "Gesture “shorter” with your hand. " + ar("shorter", "height"), "Show 128 cm on a wall tape. Count back 3 cm.",
          "Writing 98 (128 − 30). Response: “30 mm is 3 cm. 128 − 3.”", [CV(30, "mm", "cm", 3), CMPB("Maryam", 128, "Noora", 125, 3)],
          tell="“Look out: 30 mm is only 3 cm.”"),
        P("In this problem we find a missing length in cm.", "★★ 100 mm = 10 cm.", ["Convert: 100 mm = 10 cm.", "10 − ___ = 6.", "Write 4."],
          "“10 cm take away what makes 6 cm?”", "“100 mm − ___ cm = 6 cm.”",
          "Count back with fingers. " + ar("convert", "centimeter"), "Find 10 cm on a ruler. Count back to 6.",
          "Writing 94 (100 − 6). Response: “100 mm is 10 cm. 10 − 6.”", [CV(100, "mm", "cm", 10), NL(0, 10, 6, 10)],
          tell="“Convert 100 mm to cm first.”"),
        P("In this problem we find how much ribbon is left.", "★★★ 5 m = 500 cm. Subtract 78.", ["Convert: 5 m = 500 cm.", "Subtract: 500 − 78 = 422.", "Write 4 m and 22 cm."],
          "“Exchange: no tens and no ones. Start with the hundreds.”", "“There is ___ m and ___ cm left.”",
          "Hold up a ribbon. " + ar("left", "subtract"), "Count on from 78 to 100 (22), then add 400 cm.",
          "Writing 482 or 4 m 78 cm. Response: “500 − 78: count on from 78 to 500.”", [COL(500, 78), PW(500, [78, "?"], 422)],
          tell="“5 m is 500 cm. You can count on from 78.”", reveals="Subtracts across zeros. Skip if overloaded."),
        P("In this problem we find how much string was used.", "★★★ 10 m = 1,000 cm. 7 m and 45 cm = 745 cm.", ["Convert: 1,000 cm and 745 cm.", "Count on: 745 to 1,000 is 255.", "Write 2 m and 55 cm."],
          "“Used and left make the whole 10 m.”", "“Yousef used ___ m and ___ cm.”",
          "Point to the whole bar and the parts. " + ar("whole", "left"), "Count on in 5s and 100s on a number line from 745.",
          "Writing 3 m and 55 cm. Response: “Count on: 745 to 1,000 is 255 cm.”", [PW(1000, [745, "?"], 255), {"k": "numberline", "from": 700, "to": 1000, "step": 50, "labels": "all", "jumps": [[745, 1000, "?"]]}],
          tell="“The whole is 10 m. Find the missing part.”", reveals="Finds a missing part with m and cm. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we subtract 145 cm from 4 m and 50 cm.", "Convert, subtract, then write m and cm.", ["Convert: 4 m and 50 cm = 450 cm.", "Subtract: 450 − 145 = 305.", "Write 3 m and 5 cm."],
          "“Same unit first. Then subtract.”", "“The answer is 3 m and ___ cm.”",
          "Read the prompt aloud once. " + ar("convert", "subtract"), "Allow base ten and a bar model.",
          "Writing 315 (5 − 0). Response: “0 − 5: exchange 1 ten.”", [COL(450, 145), PW(450, [145, "?"], 305)],
          reveals="Converts, subtracts with an exchange, writes m and cm."),
        P("In this problem we subtract 10 mm from 3 cm.", "10 mm = 1 cm.", ["Convert: 10 mm = 1 cm.", "Subtract: 3 − 1 = 2 cm."],
          "“Same unit first.”", "“3 cm − 10 mm is ___ cm.”",
          "Read the prompt aloud once. " + ar("convert", "millimeter"), "Allow a ruler.",
          "Writing −7 or 7. Response: “10 mm is 1 cm. 3 − 1.”", [CV(10, "mm", "cm", 1), RL(0, 3, "crayon", 5)],
          reveals="Converts before subtracting."),
    ],
})
