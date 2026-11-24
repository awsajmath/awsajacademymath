"""G2 · Equivalent lengths (centimeters and millimeters) (WRM Y3 Spring Block 2 Step 6; site block 5 step 6).
Sources: the step's teaching slides (flashback: count in 10s, tens in 38, part-whole 72; a bar on a cm ruler and on
a mm ruler: 8 cm = 80 mm; a double number line cm over mm; bar models 4 cm = 40 mm, 20 mm = 2 cm; a scale 50 mm to
60 mm in cm and mm, 52 mm = 5 cm and 2 mm; arrows on a ruler; 5 cm and 3 mm = 53 mm with a part-whole), the
worksheet (bar models, arrows on a 0 to 20 mm line, the scissors, matching equivalent lengths, the cube towers,
part-whole bars) and its Guide D. Simplified for SPED/ELL: whole centimeters first (1 cm = 10 mm), then partition
into tens and the rest. US spelling in all text; the slug keeps the site's URL."""
import svg
from lessons import BOX, choices
from defs._cc_b5 import frame, guide, P, finish5, warm_note
from defs._wk14g2 import on_ruler, BLUE
from defs._b012 import bars, dnl, scale_line, cube_tower, arabic, learn_note3

CV = lambda v, f, t, ans: {"k": "convert", "from": f, "to": t, "value": v, "answer": ans}
PW = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}
BM = lambda n, ans: {"k": "barmodel", "mode": "equal", "groups": n, "each": 10, "total": "?", "unit": "mm", "answer": ans}
DL = lambda top, bot: {"k": "ratiotable", "mode": "line", "top": top, "bottom": bot, "labels": ["cm", "mm"]}
RL = lambda end, n=10: {"k": "ruler", "unit": "cm", "length": n, "start": 0, "end": end, "marks": "mm"}
CMM = f'{BOX} cm and {BOX} mm'
mmlab = lambda v: f"{v} mm"

L = dict(
    id="G2_Equivalent_lengths_centimetres_and_millimetres", warm_h=30, check_h=46,
    slug="g2-equivalent-lengths-centimetres-and-millimetres",  # keep the pacing-title URL; title in US spelling
    tools=["convert", "ruler", "barmodel", "partwhole", "ratiotable"],
    grade="Grade 2",
    title="Equivalent lengths (centimeters and millimeters)",
    ican="I can write a length in centimeters and millimeters in a different way. 1 cm = 10 mm.",
    ccss="2.MD.A.1, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 6",
    student_intro="In this lesson we will write equivalent lengths. 1 cm = 10 mm. We will change centimeters to millimeters and millimeters to centimeters.",
    warm4=[
        dict(q='<p class="big">15 − 7 =</p>', a="8", slide="15 − 7 = ___", strand="Subtract", when="fluency", calc=True),
        dict(q=f'Circle the best unit for a door.{choices(["mm", "cm", "m"])}', a="m", slide="A door: mm, cm or m?",
             strand="Length", when="last week", calc=False),
        dict(q=f'Complete.<div class="vis">{svg.dot_array(3, 4)}</div><p class="frame">3 × 4 = {BOX}</p>', a="12",
             slide="3 rows of 4. 3 × 4 = ___", strand="Multiply", when="last month", calc=False),
        dict(q=f'Write the time.<div class="vis">{svg.clock(9, 0)}</div><p class="frame">{BOX} o\'clock</p>', a="9 o'clock",
             slide="Write the time: ___ o'clock", strand="Time", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Count in 10s.<p class="big">30, 40, {BOX}</p>', a="50", slide="Count in 10s: 30, 40, ___"),
        dict(q=f'<p class="big">38 =</p><p class="big">{BOX} tens</p><p class="big">{BOX} ones</p>', a="3 tens 8 ones", slide="38 = ___ tens ___ ones"),
        dict(q=f'<p class="big">1 cm =</p><p class="big">{BOX} mm</p>', a="10", slide="1 cm = ___ mm"),
    ],
    intro=dict(
        vocab=[("equivalent", "equal: the same length"), ("centimeter (cm)", "1 cm = 10 mm"), ("millimeter (mm)", "10 mm make 1 cm")],
        svg=bars(4, "1 cm", "10 mm", W=560),
        rule="1 cm = 10 mm. Equivalent means equal. 4 cm is equivalent to 40 mm.",
        stem="1 cm is equivalent to 10 mm, so ___ cm = ___ mm.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the bar model. Write 5 cm in mm.", svg=bars(5, "1 cm", "10 mm", show_bot=False),
             work=frame(f'5 cm = {BOX} mm'), a="50 mm"),
        dict(wide=True, prompt="Find 70 mm on the line. Write 70 mm in cm.", svg=dnl("cm", "mm", 10, blank_top=(7,), ring=7),
             work=frame(f'70 mm = {BOX} cm'), a="7 cm"),
        dict(wide=True, prompt="Partition 47 mm into tens and the rest. Write 47 mm in cm and mm.",
             svg=svg.part_whole("47 mm", [None, None], r=52), work=frame(f'47 mm = {CMM}'), a="4 cm and 7 mm"),
    ],
    wedo=[
        dict(prompt="Write 3 cm in mm.", svg=bars(3, "1 cm", "10 mm", show_bot=False, W=420), work=frame(f'3 cm = {BOX} mm'), a="30 mm"),
        dict(prompt="Write 20 mm in cm.", svg=bars(2, "1 cm", "10 mm", show_top=False, W=360), work=frame(f'20 mm = {BOX} cm'), a="2 cm"),
        dict(wide=True, prompt="Find the length of the line. Write it 2 ways.", svg=on_ruler(4.5, n=6, ppu=70, color=BLUE),
             work=frame(f'The line is {CMM}.') + frame(f'The line is {BOX} mm.'), a="4 cm and 5 mm · 45 mm"),
        dict(prompt="Write 5 cm and 3 mm in mm. 1. Write 5 cm in mm. 2. Add 3 mm.",
             svg=svg.part_whole(None, ["5 cm", "3 mm"], r=48),
             work=frame(f'5 cm = {BOX} mm') + frame(f'5 cm and 3 mm = {BOX} mm'), a="50 mm · 53 mm"),
    ],
    youdo=[
        dict(stars=1, prompt="Write 6 cm in mm.", work=frame(f'6 cm = {BOX} mm'), a="60 mm"),
        dict(stars=1, prompt="Write 90 mm in cm.", work=frame(f'90 mm = {BOX} cm'), a="9 cm"),
        dict(stars=1, prompt="Circle the length equal to 1 cm.", work=choices(["1 mm", "10 mm", "100 mm"]), a="10 mm"),
        dict(stars=2, prompt="Write 36 mm in cm and mm.", svg=svg.part_whole("36 mm", [None, None], r=50), work=frame(f'36 mm = {CMM}'),
             a="3 cm and 6 mm"),
        dict(stars=2, prompt="Write 8 cm and 1 mm in mm. 1. Write 8 cm in mm. 2. Add 1 mm.",
             work=frame(f'8 cm = {BOX} mm') + frame(f'8 cm and 1 mm = {BOX} mm'), a="80 mm · 81 mm"),
        dict(stars=2, wide=True, prompt="Find the length at the arrow. Write it 2 ways.",
             svg=scale_line(20, 1, 10, mmlab, arrows=[("A", 13)]), work=frame(f'A = {CMM}') + frame(f'A = {BOX} mm'),
             a="1 cm and 3 mm · 13 mm"),
        dict(stars=3, wide=True, prompt="Omar builds a tower of 4 cubes. Each cube is 3 cm tall. 1. Find the height in cm. 2. Write it in mm.",
             svg=cube_tower(4), work=frame(f'{BOX} cm') + frame(f'{BOX} mm'), a="12 cm · 120 mm"),
        dict(stars=3, prompt="Circle the length that is not equal to 30 mm.", work=choices(["3 cm", "3 cm and 0 mm", "300 mm"]), a="300 mm"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frame(f'7 cm = {BOX} mm{"&nbsp;" * 6}40 mm = {BOX} cm'), a="70 mm · 4 cm"),
        dict(wide=True, prompt="Write 52 mm in cm and mm.", work=frame(f'52 mm = {CMM}'), a="5 cm and 2 mm"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 6 · Equivalent lengths (centimetres and millimetres)"
L["guide_url"] = "https://drive.google.com/file/d/1dr7JIVT6XQUfcMq9qizndH--M8tucL3y/view"
L["guide"] = guide(
    one="Equivalent means equal. 1 cm = 10 mm lets us change centimeters to millimeters and back: 5 cm = 50 mm, 70 mm = 7 cm, 47 mm = 4 cm and 7 mm.",
    dnm="each cm is 10 mm (not 100). Partition a mm length into tens and the rest: 52 mm = 50 mm and 2 mm = 5 cm and 2 mm.",
    model="Bar models (1 cm over 10 mm), a double number line (cm over mm), a ruler with mm marks, a part-whole model.",
    avoid="Bringing in meters. Reading 72 mm as 70 cm and 2 mm. A “move the digits” trick: build every change on 1 cm = 10 mm.",
    strands=["subtract", "length", "multiply", "time"],
    checks=["Count in 10s to 50.", "38 = 3 tens and 8 ones.", "1 cm = 10 mm."],
    gate="if 1 cm = 10 mm is not secure, stay here: count the 10 small marks in 1 cm on a ruler, then count in 10s.",
    vocab=[("equivalent", "equal: the same length"), ("centimeter (cm)", "1 cm = 10 mm"), ("millimeter (mm)", "10 mm make 1 cm")],
    words=["“Equivalent means equal. 1 cm is equivalent to 10 mm.”", "“How many tens of mm? That is how many cm.”",
           "“Whole cm first, then the extra mm.”"],
    routine="Read it. Show it on the bars or the ruler. Say the equivalence. Write it. Rehearse: choral, partner, alone.",
    route=["5 cm: 5 bars of 10 mm. 5 cm = 50 mm.", "70 mm on the double number line: 7 cm.", "47 mm = 40 mm and 7 mm = 4 cm and 7 mm."],
    ido_watch=["<b>5 cm = 500 mm:</b> “Each cm is 10 mm, not 100. Count in 10s.”",
               "<b>47 mm = 47 cm:</b> “47 mm is less than 5 cm. Find the tens: 4 cm.”"],
    talk="A says a length in cm. B says it in mm. Both say “___ cm is equivalent to ___ mm.” Swap.",
    wedo_watch=["<b>Mixes the units:</b> “mm is the small mark. cm is the big number on the ruler.”",
                "<b>5 cm and 3 mm = 8 mm:</b> “Change 5 cm to mm first: 50. Then add 3.”"],
    stuck="Forced choice: “Is 1 cm equal to 10 mm or 100 mm?” Count the small marks in 1 cm on a ruler.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the 1 cm = 10 mm bar on the board.",
    skip="Protect: 1 cm = 10 mm and whole cm to mm and back. Leave the ★★★ cube tower and the “not equal” problem until the rest is secure.",
    exits=["7 cm = 70 mm and 40 mm = 4 cm. Shows: whole cm to mm and back.", "52 mm = 5 cm and 2 mm. Shows: partition into tens and the rest."],
    show="Show 63 mm on a ruler. “How many whole cm? How many extra mm?” (6 cm and 3 mm.)",
    stems="“1 cm is equivalent to 10 mm.” “___ cm = ___ mm.” “___ mm = ___ cm and ___ mm.”",
    support="Rulers with mm marks, bar model cards (1 cm over 10 mm), a part-whole mat and cubes.",
)
L["warm_guide"] = warm_note(["subtract", "length", "multiply", "time"], "Show a door and a ruler for box 2, counters for box 3 and a clock for box 4.")
L["learn_guide"] = learn_note3(
    ["equivalent", "centimeter (cm)", "millimeter (mm)"], "Equivalent means equal. 1 cm = 10 mm, so 4 cm = 40 mm.",
    say="“1 cm is equivalent to 10 mm. How many mm in 4 cm?”", student="“1 cm is equivalent to 10 mm, so ___ cm = ___ mm.”",
    tier2="Count the small marks in 1 cm on a ruler: 10. Then count 4 cm in 10s.",
    watch="Counting in 1s (4 cm = 4 mm). Response: “Each cm is 10 mm. Count in 10s.”", ar=("equivalent", "centimeter", "millimeter"))

A = arabic
finish5(L, {
    "prereq": [
        P("In this problem we count in 10s.", "Each jump is 10 more.", ["Say 30, 40 together.", "What comes after 40? 50.", "Write 50."],
          "“Count in 10s with me.”", "“After 40 comes ___.”",
          "Point to each number as you say it. " + A("tens"), "Count ten rods in 10s.",
          "Writing 41. Response: “We jump 10 each time, not 1.”", [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}],
          stuck="Gate: count ten rods in 10s."),
        P("In this problem we find the tens and ones in 38.", "38 = 3 tens and 8 ones.", ["Find the tens digit: 3.", "Find the ones digit: 8.", "Write 3 and 8."],
          "“How many tens in 38? How many ones?”", "“38 has ___ tens and ___ ones.”",
          "Point to each digit. " + A("tens", "ones"), "Build 38 with base ten.",
          "Writing 8 tens. Response: “The 3 is in the tens place.”", [{"k": "pvchart", "cols": ["T", "O"], "digits": 38}]),
        P("In this problem we say how many mm are in 1 cm.", "1 cm = 10 mm.", ["Find 1 cm on a ruler.", "Count the small marks: 10.", "Write 10."],
          "“How many mm in 1 cm?”", "“There are ___ mm in 1 cm.”",
          "Point to the small marks. " + A("centimeter", "millimeter"), "Count the small marks with a finger.",
          "Writing 100. Response: “Count the small marks in 1 cm. There are 10.”", [CV(1, "cm", "mm", 10), RL(1, 2)]),
    ],
    "ido": [
        P("In this problem we write 5 cm in mm.", "Each cm is 10 mm.", ["Write 10 mm under each 1 cm.", "Count in 10s: 10, 20, 30, 40, 50.", "Write 50."],
          "“Each cm is 10 mm. Count in 10s.”", "“5 cm is equivalent to ___ mm.”",
          "Point to each bar as you count. " + A("equivalent", "centimeter", "millimeter"), "Count 5 cm on a ruler in 10s.",
          "Writing 5 or 500. Response: “Each cm is 10 mm. Count in 10s.”", [BM(5, 50), CV(5, "cm", "mm", 50)]),
        P("In this problem we write 70 mm in cm.", "Read across the double number line.", ["Find 70 on the mm line.", "Look up to the cm line: 7.", "Write 7."],
          "“How many tens of mm? That is how many cm.”", "“70 mm is equivalent to ___ cm.”",
          "Point from 70 up to the box. " + A("number line", "centimeter"), "Find 70 mm on a ruler.",
          "Writing 70 cm. Response: “Look up from 70. The cm line says 7.”", [DL([4, 5, 6, "?"], [40, 50, 60, 70]), CV(70, "mm", "cm", 7)]),
        P("In this problem we write 47 mm in cm and mm.", "Partition into tens and the rest.", ["Write 40 mm in one part.", "Write 7 mm in the other part.", "40 mm = 4 cm.", "Write 4 cm and 7 mm."],
          "“Partition into tens and the rest. 40 mm is 4 cm.”", "“47 mm = ___ cm and ___ mm.”",
          "Point to each part of the part-whole. " + A("partition", "centimeter", "millimeter"), "Find 47 mm on a ruler.",
          "Writing 40 cm and 7 mm. Response: “40 mm is 4 cm. Count the tens.”", [PW(47, [40, 7]), RL(4.7, 6)]),
    ],
    "wedo": [
        P("In this problem we write 3 cm in mm.", "3 cm: 3 lots of 10 mm.", ["Write 10 mm under each 1 cm.", "Count: 10, 20, 30.", "Write 30."],
          "“How many mm in 3 cm?”", "“3 cm is equivalent to ___ mm.”",
          "Partners count in 10s together. " + A("centimeter", "millimeter"), "Count 3 cm on a ruler.",
          "Writing 3. Response: “Each cm is 10 mm.”", [BM(3, 30), CV(3, "cm", "mm", 30)]),
        P("In this problem we write 20 mm in cm.", "2 tens of mm: 2 cm.", ["Count the 10 mm bars: 2.", "Each bar is 1 cm.", "Write 2."],
          "“How many tens in 20? That is how many cm.”", "“20 mm is equivalent to ___ cm.”",
          "Point to each bar. " + A("equivalent", "centimeter"), "Find 20 mm on a ruler.",
          "Writing 20 cm. Response: “Count the bars. There are 2.”", [CV(20, "mm", "cm", 2), DL([1, "?"], [10, 20])]),
        P("In this problem we write a length 2 ways.", "Whole cm, then the extra mm.", ["Count the whole cm: 4.", "Count the extra small marks: 5.", "4 cm and 5 mm = 45 mm."],
          "“How many whole cm? How many extra mm?”", "“The line is ___ cm and ___ mm. It is ___ mm.”",
          "Partners point to the marks. " + A("centimeter", "millimeter"), "Use a real ruler on the line.",
          "Writing 5 cm. Response: “The line did not reach 5. Count the marks after 4.”", [RL(4.5, 6), PW(45, [40, 5])]),
        P("In this problem we write 5 cm and 3 mm in mm.", "Change the cm first, then add the mm.", ["5 cm = 50 mm.", "Add 3 mm: 53 mm.", "Write 50, then 53."],
          "“Change 5 cm to mm first. Then add 3.”", "“5 cm and 3 mm = ___ mm.”",
          "Point to each part, then the whole. " + A("whole", "millimeter"), "Find 5 cm and 3 small marks on a ruler.",
          "Writing 8 mm. Response: “5 cm is 50 mm. 50 and 3 is 53.”", [PW("?", [50, 3]), CV(5, "cm", "mm", 50)]),
    ],
    "youdo": [
        P("In this problem we write 6 cm in mm.", "★ Each cm is 10 mm.", ["Count in 10s 6 times.", "Write 60."],
          "“How many mm in 6 cm?”", "“6 cm is equivalent to ___ mm.”",
          "Show 6 fingers. Count in 10s. " + A("centimeter", "millimeter"), "Count 6 cm on a ruler in 10s.",
          "Writing 6. Response: “Each cm is 10 mm.”", [BM(6, 60), CV(6, "cm", "mm", 60)],
          tell="“Count in 10s: 6 tens.”"),
        P("In this problem we write 90 mm in cm.", "★ 9 tens of mm: 9 cm.", ["How many tens in 90? 9.", "Write 9."],
          "“How many tens of mm?”", "“90 mm is equivalent to ___ cm.”",
          "Count 10, 20 ... 90 on fingers. " + A("centimeter", "tens"), "Find 90 mm on a ruler.",
          "Writing 90. Response: “How many tens? That is how many cm.”", [CV(90, "mm", "cm", 9)],
          tell="“How many tens? That is how many cm.”"),
        P("In this problem we find the length equal to 1 cm.", "★ 1 cm = 10 mm.", ["Think: 1 cm = 10 mm.", "Circle 10 mm."],
          "“Which length is the same as 1 cm?”", "“1 cm is equal to ___ mm.”",
          "Point to 1 cm on a ruler. " + A("equal", "millimeter"), "Count the small marks in 1 cm.",
          "Circling 100 mm. Response: “Count the small marks in 1 cm.”", [CV(1, "cm", "mm", 10), RL(1, 2)],
          tell="“1 cm = 10 mm.”"),
        P("In this problem we write 36 mm in cm and mm.", "★★ Partition into tens and the rest.", ["Write 30 mm and 6 mm in the parts.", "30 mm = 3 cm.", "Write 3 cm and 6 mm."],
          "“Partition into tens and the rest.”", "“36 mm = ___ cm and ___ mm.”",
          "Point to each part. " + A("partition", "part"), "Find 36 mm on a ruler.",
          "Writing 30 cm and 6 mm. Response: “30 mm is 3 cm.”", [PW(36, [30, 6]), RL(3.6, 5)],
          tell="“Take out the tens first.”"),
        P("In this problem we write 8 cm and 1 mm in mm.", "★★ cm to mm first, then add.", ["8 cm = 80 mm.", "80 and 1 is 81.", "Write 80, then 81."],
          "“Change 8 cm to mm first.”", "“8 cm and 1 mm = ___ mm.”",
          "Point to 8 cm, then 1 mm. " + A("centimeter", "millimeter"), "Find 8 cm and 1 small mark on a ruler.",
          "Writing 9 mm. Response: “8 cm is 80 mm. Then add 1.”", [PW("?", [80, 1]), CV(8, "cm", "mm", 80)],
          tell="“8 cm is 80 mm. Then add 1.”"),
        P("In this problem we read a length on a mm line.", "★★ 10 mm, then count on 3 more.", ["Find 10 mm: 1 cm.", "Count 3 small marks after it.", "Write 1 cm and 3 mm, then 13 mm."],
          "“Where is 10 mm? Count the small marks after it.”", "“A is ___ cm and ___ mm. A is ___ mm.”",
          "Point to 10, then each small mark. " + A("number line", "millimeter"), "Use a ruler next to the line.",
          "Writing 3 mm. Response: “Start at 10 mm. Count on 3.”", [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 10, 20], "marks": [13]}, PW(13, [10, 3])],
          tell="“Find 10 mm. Count on.”"),
        P("In this problem we find the height of a cube tower.", "★★★ 4 cubes of 3 cm: 12 cm.", ["Count in 3s: 3, 6, 9, 12.", "The tower is 12 cm.", "12 cm = 120 mm."],
          "“Count in 3s. Then change cm to mm.”", "“The tower is ___ cm. That is ___ mm.”",
          "Point to each cube as you count. " + A("height", "centimeter", "millimeter"), "Build the tower with 4 cubes.",
          "Writing 12 mm. Response: “12 cm. Each cm is 10 mm.”", [{"k": "numberline", "from": 0, "to": 12, "step": 3, "labels": "all", "jumps": [[0, 3, "3"], [3, 6, "3"], [6, 9, "3"], [9, 12, "3"]]}, CV(12, "cm", "mm", 120)],
          tell="“Count in 3s first.”", reveals="Two steps: height in cm, then mm. Skip if overloaded."),
        P("In this problem we find the length that is not equal to 30 mm.", "★★★ 30 mm = 3 cm.", ["3 cm = 30 mm.", "3 cm and 0 mm = 30 mm.", "Circle 300 mm."],
          "“Change each one to mm. Which is not 30?”", "“___ is not equal to 30 mm.”",
          "Point to each card. " + A("equal", "millimeter"), "Find 3 cm on a ruler.",
          "Circling 3 cm. Response: “3 cm is 30 mm. It is equal.”", [CV(3, "cm", "mm", 30), RL(3, 4)],
          tell="“Change each one to mm.”", reveals="Reasons about equal lengths."),
    ],
    "exit": [
        P("In this problem we change whole cm and whole mm.", "1 cm = 10 mm.", ["7 cm: count in 10s 7 times.", "40 mm: 4 tens.", "Write 70 and 4."],
          "“How many mm in 7 cm? How many cm in 40 mm?”", "“7 cm = ___ mm. 40 mm = ___ cm.”",
          "Read the prompt aloud once. " + A("centimeter", "millimeter"), "Allow a ruler.",
          "Writing 7 or 400. Response: “Each cm is 10 mm.”", [CV(7, "cm", "mm", 70), CV(40, "mm", "cm", 4)],
          reveals="Changes whole cm to mm and back."),
        P("In this problem we write 52 mm in cm and mm.", "Partition into tens and the rest.", ["50 mm = 5 cm.", "2 mm are left.", "Write 5 cm and 2 mm."],
          "“Partition into tens and the rest.”", "“52 mm = ___ cm and ___ mm.”",
          "Read the prompt aloud once. " + A("partition", "millimeter"), "Allow a ruler.",
          "Writing 50 cm and 2 mm. Response: “50 mm is 5 cm. 2 mm are left.”", [PW(52, [50, 2])],
          reveals="Partitions a length into cm and mm."),
    ],
})
