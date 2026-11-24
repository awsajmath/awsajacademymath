"""G2 · Measure in centimetres and millimetres (WRM Y3 Spring Block 2 Step 3; site block 5 step 3).
Sources: the step's teaching slides (flashback: which measurements are lengths, 1 m = 100 cm, 1 cm = 10 mm; Tommy's tips:
use the cm side, line up with 0, look at the other end; the brick is 5 cm long and 2 cm and 8 mm tall; Tiny's crayon
pack is 95 mm, not 95 cm: 9 cm and 5 mm; lines between 5 and 6 cm), the worksheet (lines in cm and mm, Tiny and the
sweet chew, draw lines, the line 5 mm shorter) and its Guide D. Simplified for SPED/ELL: count the whole centimeters,
then the extra small marks; if it is exact, just say ___ cm. Pictures redrawn (rulers with millimeter marks).
US spelling in all text; the title keeps the site's spelling."""
from lessons import BOX, choices, coins_svg
from defs._cc_b5 import frame, vis, guide, P, finish5, warm_note
from defs._wk14g2 import learn_note2, on_ruler, draw_on, arabic, BLUE, GRN, PUR

RL = lambda end, n=10, start=0: {"k": "ruler", "unit": "cm", "length": n, "start": start, "end": end}
ML = lambda lo, hi, at: {"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": [v for v in range(lo, hi + 1, 10)],
                        "marks": [{"at": at, "show": "?"}], "answer": at, "label": f"Number line in mm: {lo} to {hi}"}
PW = lambda mm: {"k": "partwhole", "whole": mm, "parts": [mm // 10 * 10, mm % 10]}
CV = lambda v, f, t, ans: {"k": "convert", "from": f, "to": t, "value": v, "answer": ans}
CMP = lambda a, b, ans: {"k": "compare", "left": a, "right": b, "answer": ans}
CM_MM = f'{BOX} cm and {BOX} mm'

L = dict(
    id="G2_Measure_in_centimetres_and_millimetres", warm_h=30, check_h=46,
    tools=["ruler", "numberline", "partwhole", "convert"],
    grade="Grade 2",
    title="Measure in centimeters and millimeters",
    slug="g2-measure-in-centimetres-and-millimetres",  # keep the pacing-title URL; title in US spelling
    ican="I can measure length in centimeters and millimeters.",
    ccss="2.MD.A.1, 2.MD.A.2, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 3",
    student_intro="In this lesson we will measure in centimeters and millimeters. We will count the whole centimeters. Then we will count the small marks.",
    warm4=[
        dict(q='<p class="big">7 + 6 =</p>', a="13", slide="7 + 6 = ___", strand="Add", when="fluency", calc=True),
        dict(q=f'Circle the word for 27.{choices(["odd", "even"])}', a="odd", slide="Is 27 odd or even?", strand="Odd and even", when="last week", calc=False),
        dict(q=f'Count in 2s.<p class="big">2, 4, 6, {BOX}, 10</p>', a="8", slide="Count in 2s: 2, 4, 6, ___, 10", strand="Multiply", when="last month", calc=False),
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 10, 10, 1], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="71 dirhams",
             slide="Count the money: 50 dh, 10 dh, 10 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'<p class="big">1 m =</p><p class="big">{BOX} cm</p>', a="100", slide="1 m = ___ cm"),
        dict(q=f'<p class="big">1 cm =</p><p class="big">{BOX} mm</p>', a="10", slide="1 cm = ___ mm"),
        dict(q=f'<p class="big">36 =</p><p class="big">{BOX} tens</p><p class="big">{BOX} ones</p>', a="3 tens 6 ones", slide="36 = ___ tens ___ ones"),
    ],
    intro=dict(
        vocab=[("centimeter (cm)", "1 cm = 10 mm"), ("millimeter (mm)", "the small marks on a ruler"), ("whole centimeters", "the big numbers on the ruler")],
        svg=on_ruler(4.2, n=6, ppu=62),
        rule="Start at 0. Count the whole centimeters. Then count the small marks after them: ___ cm and ___ mm.",
        stem="The ___ is ___ cm and ___ mm long.",
    ),
    ido=[
        dict(prompt="Find the length of the glue stick.", svg=on_ruler(5, n=7, ppu=62, kind="glue"), work=frame(f'{BOX} cm'), a="5 cm (exactly 5 cm, no extra mm)"),
        dict(prompt="Find the length of the line.", svg=on_ruler(2.8, n=4, ppu=80, color=BLUE), work=frame(CM_MM), a="2 cm and 8 mm"),
        dict(wide=True, prompt="The crayon box is 95 mm long. Write it in cm and mm.", svg=on_ruler(9.5, n=10, ppu=52, labels="mm", kind="ribbon"),
             work=frame(f'95 mm = {CM_MM}'), a="9 cm and 5 mm"),
    ],
    wedo=[
        dict(prompt="Find the length of the line.", svg=on_ruler(5.6, n=6, ppu=62, color=GRN), work=frame(CM_MM), a="5 cm and 6 mm"),
        dict(prompt="Find the length of the line.", svg=on_ruler(3.2, n=4, ppu=62, color=PUR), work=frame(CM_MM), a="3 cm and 2 mm"),
        dict(prompt="Write 47 mm in cm and mm.", work=frame(f'47 mm = {CM_MM}'), a="4 cm and 7 mm"),
        dict(prompt="Find the length of the crayon.", svg=on_ruler(4.3, n=5, ppu=62, kind="crayon"), work=frame(CM_MM), a="4 cm and 3 mm"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the line.", svg=on_ruler(6.3, n=7, ppu=58, color=GRN), work=frame(CM_MM), a="6 cm and 3 mm"),
        dict(stars=1, prompt="Find the length of the line.", svg=on_ruler(3.9, n=5, ppu=62, color=BLUE), work=frame(CM_MM), a="3 cm and 9 mm"),
        dict(stars=1, wide=True, prompt="Find the length of the eraser.", svg=on_ruler(4.5, n=6, ppu=62, kind="eraser"), work=frame(f'The eraser is {CM_MM} long.'), a="4 cm and 5 mm"),
        dict(stars=2, prompt="Draw a line 5 cm and 7 mm long. Start at the dot.", svg=draw_on(6, ppu=62), work="", a="a line from 0 to 5 cm and 7 small marks"),
        dict(stars=2, prompt="Write 62 mm in cm and mm.", work=frame(f'62 mm = {CM_MM}'), a="6 cm and 2 mm"),
        dict(stars=2, wide=True, prompt="The snack bar starts at 1. Tiny says it is 8 cm and 4 mm long. Find the real length.",
             svg=on_ruler(7.4, start=1, n=9, ppu=56, kind="ribbon"), work=frame(f'The snack bar is {CM_MM} long.'), a="7 cm and 4 mm"),
        dict(stars=3, prompt="Mariam's line is 5 cm and 4 mm. Omar's line is 5 mm shorter. Find Omar's line.",
             svg=on_ruler(5.4, n=6, ppu=62, color=PUR), work=frame(CM_MM), a="4 cm and 9 mm"),
        dict(stars=3, prompt="Circle the 2 lengths greater than 80 mm.", work=choices(["7 cm and 5 mm", "9 cm", "8 cm and 2 mm"]), a="9 cm and 8 cm and 2 mm"),
    ],
    exit=[
        dict(wide=True, prompt="Find the length of the line.", work=vis(on_ruler(3.5, n=5, ppu=62)) + frame(f'The line is {CM_MM} long.'), a="3 cm and 5 mm"),
        dict(wide=True, prompt="Is 85 mm the same length as 8 cm and 5 mm? Circle.", work=choices(["Yes", "No"]), a="Yes (85 mm = 80 mm + 5 mm = 8 cm and 5 mm)"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 3 · Measure in centimetres and millimetres"
L["guide_url"] = "https://drive.google.com/file/d/1OZVviIOocMvOlwtkNCRtmFquojgf1kHS/view"
L["guide"] = guide(
    one="We line up with 0, count the whole centimeters, then count the extra small marks, and write “The ___ is ___ cm and ___ mm long.”",
    dnm="whole cm first, then the extra mm. If the end is exactly on a cm mark, just say ___ cm. 95 mm is 9 cm and 5 mm, not 95 cm.",
    model="A ruler with millimeter marks; the part-whole model (47 mm = 40 mm + 7 mm = 4 cm and 7 mm).",
    avoid="Reading a mm ruler as cm. Starting at the edge of the ruler, not 0. Writing “5 cm and 0 mm”.",
    strands=["add", "odd and even", "multiply", "money"],
    checks=["1 m = 100 cm.", "1 cm = 10 mm.", "36 = 3 tens 6 ones (like 3 cm and 6 mm)."],
    gate="if 1 cm = 10 mm is not secure, go back to Step 2: count the 10 small spaces in 1 cm.",
    vocab=[("centimeter (cm)", "1 cm = 10 mm"), ("millimeter (mm)", "the small marks on a ruler"), ("whole centimeters", "the big numbers on the ruler")],
    words=["“How many whole centimeters? How many extra small marks?”", "“Is this ruler in cm or mm?”", "“It is exactly 5 cm. Do we need the mm?”"],
    routine="Line up with 0. Count the whole cm. Count the extra small marks. Say the stem. Rehearse: choral, partner, alone.",
    route=["Line up with 0. The glue stick is exactly 5 cm.", "A line: 2 whole cm and 8 small marks: 2 cm and 8 mm.",
           "95 mm on a mm ruler: 90 mm is 9 cm, and 5 mm: 9 cm and 5 mm."],
    ido_watch=["<b>Says 95 cm:</b> “Look at the unit. The ruler is in mm. 95 mm = 9 cm and 5 mm.”", "<b>Writes 5 cm and 0 mm:</b> “It is exact. Just say 5 cm.”"],
    talk="A says the whole cm. B counts the extra mm. Both say “The line is ___ cm and ___ mm long.” Swap.",
    wedo_watch=["<b>Writes 6 cm for 5 cm and 6 mm:</b> “Which whole cm did the line pass? Count the small marks after it.”",
                "<b>47 mm = 47 cm:</b> “How many tens in 47? Each 10 mm is 1 cm.”"],
    stuck="Forced choice: “Is it 3 cm and 2 mm or 2 cm and 3 mm?” Point to the last whole cm first.",
    indep="Check every student's first ★ problem within 2 minutes. Real rulers with mm marks on the tables.",
    skip="Protect: count whole cm, then the extra mm, and record. Leave the ★★★ Mariam and Omar and the sorting problem until recording is secure.",
    exits=["The line is 3 cm and 5 mm long. Shows: reads whole cm plus extra mm.", "Yes: 85 mm = 8 cm and 5 mm. Shows: the same length written two ways."],
    show="Show Tiny's “95 cm” crayon box on a mm ruler. “Do you agree? Why not?” It is 95 mm: 9 cm and 5 mm.",
    stems="“The ___ is ___ cm and ___ mm long.” “It is exactly ___ cm.” “___ mm = ___ cm and ___ mm.”",
    support="Rulers with millimeter marks, a part-whole model card, the zoomed-in centimeter on the board.",
)
L["warm_guide"] = warm_note(["add", "odd and even", "multiply", "money"], "Give counters for box 2 and play dirham coins (50, 10, 1 dh) for box 4.")
L["learn_guide"] = learn_note2(
    ["centimeter (cm)", "millimeter (mm)", "whole centimeters"], "Count the whole centimeters, then the extra small marks.",
    say="“How many whole centimeters? How many extra small marks?”", student="“The line is ___ cm and ___ mm long.”",
    tier2="Use a real ruler. Students touch the last whole cm, then count the small marks after it.",
    watch="Reading only the whole cm (4 cm). Response: “Count the small marks after 4.”", ar=("centimeter", "millimeter", "length"))

A = arabic
finish5(L, {
    "prereq": [
        P("In this problem we write how many cm are in 1 m.", "1 m = 100 cm.", ["Show a meter stick.", "It has 100 cm.", "Write 100."],
          "“How many cm in 1 meter?”", "“There are ___ cm in 1 m.”",
          "Point along a meter stick. " + A("meter", "centimeter"), "Count the 10s on a meter stick: 10, 20 … 100.",
          "Writing 10. Response: “10 cm is short. Count the 10s on the meter stick.”", [CV(1, "m", "cm", 100)],
          stuck="Gate: if the unit facts are not secure, count along a meter stick and a ruler first."),
        P("In this problem we write how many mm are in 1 cm.", "1 cm = 10 mm.", ["Look at 1 cm on a ruler.", "Count the small spaces: 10.", "Write 10."],
          "“How many small spaces in 1 cm?”", "“There are ___ mm in 1 cm.”",
          "Touch each small space. " + A("millimeter", "centimeter"), "Use the zoomed-in centimeter.",
          "Writing 100. Response: “Count the small spaces in 1 cm.”", [CV(1, "cm", "mm", 10), RL(1, 2)]),
        P("In this problem we partition 36 into tens and ones.", "36 is 3 tens and 6 ones, like 3 cm and 6 mm.", ["Find the tens digit: 3.", "Find the ones digit: 6.", "Write 3 tens 6 ones."],
          "“How many tens in 36? How many ones?”", "“36 is ___ tens and ___ ones.”",
          "Show 3 rods and 6 cubes. " + A("count"), "Build 36 with base ten.",
          "Writing 6 tens 3 ones. Response: “The tens digit is first: 3 tens.”", [{"k": "bundles", "tens": 3, "ones": 6}, PW(36)]),
    ],
    "ido": [
        P("In this problem we measure a glue stick that ends on a whole cm.", "Exactly 5 cm: no extra mm.", ["Line up with 0.", "The end is on 5.", "Write 5 cm."],
          "“It is exactly 5 cm. Do we need the mm?”", "“The glue stick is exactly ___ cm long.”",
          "Say “exactly” and point to the 5. " + A("centimeter"), "Measure a real glue stick.",
          "Writing 5 cm and 0 mm. Response: “It is exact. Just say 5 cm.”", [RL(5, 7)]),
        P("In this problem we measure a line in cm and mm.", "Whole cm first, then the small marks.", ["Count the whole cm: 2.", "Count the small marks after 2: 8.", "Write 2 cm and 8 mm."],
          "“How many whole cm? How many extra small marks?”", "“The line is ___ cm and ___ mm long.”",
          "Hold up 2 fingers, then count 8 marks. " + A("centimeter", "millimeter"), "Use the zoomed-in centimeter for the last part.",
          "Writing 3 cm (rounding). Response: “The line did not reach 3. Count the marks after 2.”", [RL(2.8, 4), ML(0, 30, 28)]),
        P("In this problem we write 95 mm in cm and mm.", "90 mm = 9 cm, then 5 mm.", ["Look at the unit: mm.", "90 mm is 9 cm.", "5 mm more: 9 cm and 5 mm."],
          "“Is this ruler in cm or mm?”", "“95 mm is ___ cm and ___ mm.”",
          "Point to the “mm” on the ruler. " + A("millimeter", "ruler"), "Partition 95 into 90 and 5 with base ten.",
          "Writing 95 cm (Tiny's mistake). Response: “Look at the unit. 95 mm is 9 cm and 5 mm.”", [PW(95), ML(80, 100, 95)]),
    ],
    "wedo": [
        P("In this problem we measure a line in cm and mm.", "5 whole cm, then 6 small marks.", ["Count the whole cm: 5.", "Count the marks after 5: 6.", "Write 5 cm and 6 mm."],
          "“Which whole cm did the line pass?”", "“The line is ___ cm and ___ mm long.”",
          "Partners point and count together. " + A("centimeter", "millimeter"), "Use a real ruler on the line.",
          "Writing 6 cm (rounding up). Response: “The line did not reach 6. Count the marks after 5.”", [RL(5.6, 6), ML(50, 60, 56)]),
        P("In this problem we measure a short line in cm and mm.", "3 whole cm, then 2 small marks.", ["Count the whole cm: 3.", "Count the marks after 3: 2.", "Write 3 cm and 2 mm."],
          "“How many whole cm? How many extra marks?”", "“The line is ___ cm and ___ mm long.”",
          "Say the stem together. " + A("line", "mark"), "Use the zoomed-in centimeter.",
          "Writing 2 cm and 3 mm (swapped). Response: “Whole cm first: 3. Then the marks: 2.”", [RL(3.2, 4)]),
        P("In this problem we write 47 mm in cm and mm.", "40 mm = 4 cm, then 7 mm.", ["Partition 47: 40 and 7.", "40 mm is 4 cm.", "Write 4 cm and 7 mm."],
          "“How many 10s in 47? Each 10 mm is 1 cm.”", "“47 mm is ___ cm and ___ mm.”",
          "Show 4 tens and 7 ones with base ten. " + A("millimeter", "centimeter"), "Use base ten: 4 rods and 7 cubes.",
          "Writing 47 cm. Response: “How many tens in 47? Each 10 mm is 1 cm.”", [PW(47), RL(4.7, 5)]),
        P("In this problem we measure a crayon in cm and mm.", "4 whole cm, then 3 small marks.", ["Line up with 0.", "Count the whole cm: 4.", "Count the marks after 4: 3."],
          "“Look at the very end of the crayon.”", "“The crayon is ___ cm and ___ mm long.”",
          "Point to the tip of the crayon. " + A("length", "centimeter"), "Measure a real crayon.",
          "Reading the start of the tip. Response: “Read the very end of the tip.”", [RL(4.3, 5)]),
    ],
    "youdo": [
        P("In this problem we measure a line in cm and mm.", "★ 6 whole cm, then 3 small marks.", ["Count the whole cm: 6.", "Count the marks after 6: 3.", "Write 6 cm and 3 mm."],
          "“Whole cm first, then the marks.”", "“The line is ___ cm and ___ mm long.”",
          "Say the stem with a partner. " + A("centimeter", "millimeter"), "Use a real ruler on the line.",
          "Writing 7 cm. Response: “The line did not reach 7. Count the marks after 6.”", [RL(6.3, 7)],
          tell="“Find the last whole cm. Then count the small marks.”"),
        P("In this problem we measure a line that is nearly 4 cm.", "★ 3 whole cm, then 9 small marks.", ["Count the whole cm: 3.", "Count the marks after 3: 9.", "Write 3 cm and 9 mm."],
          "“Did the line reach 4?”", "“The line is ___ cm and ___ mm long.”",
          "Count the 9 marks aloud. " + A("mark", "count"), "Use the zoomed-in centimeter.",
          "Writing 4 cm. Response: “It did not reach 4. Count the marks after 3.”", [RL(3.9, 5)],
          tell="“Check: did the line reach the next whole cm?”"),
        P("In this problem we measure an eraser.", "★ 4 whole cm, then 5 small marks.", ["Line up with 0.", "Count the whole cm: 4.", "Count the marks after 4: 5."],
          "“The long mark in the middle is 5 mm.”", "“The eraser is ___ cm and ___ mm long.”",
          "Point to the middle mark. " + A("length", "millimeter"), "Measure a real eraser.",
          "Writing 4 cm. Response: “Count the marks after 4.”", [RL(4.5, 6)],
          tell="“The middle mark between two numbers is 5 mm.”"),
        P("In this problem we draw a line 5 cm and 7 mm long.", "★★ Find 5 cm, then 7 small marks.", ["Put the pencil on the dot.", "Find 5. Count on 7 marks.", "Mark it. Join the dot and the mark."],
          "“Find 5 first. Then count 7 marks.”", "“My line is 5 cm and 7 mm long.”",
          "Say each step as you draw. " + A("line", "mark"), "Hold the ruler still. Use a real ruler.",
          "Stopping at 7 cm. Response: “5 whole cm, then 7 small marks.”", [RL(5.7, 6)],
          tell="“Whole cm first. Then count the small marks.”"),
        P("In this problem we write 62 mm in cm and mm.", "★★ 60 mm = 6 cm, then 2 mm.", ["Partition 62: 60 and 2.", "60 mm is 6 cm.", "Write 6 cm and 2 mm."],
          "“How many 10s in 62?”", "“62 mm is ___ cm and ___ mm.”",
          "Show 6 rods and 2 cubes. " + A("millimeter", "centimeter"), "Use base ten: 6 rods and 2 cubes.",
          "Writing 62 cm. Response: “Each 10 mm is 1 cm. How many 10s in 62?”", [PW(62), RL(6.2, 7)],
          tell="“Each 10 mm is 1 cm. Find the 10s first.”"),
        P("In this problem we find Tiny's mistake.", "★★ The bar starts at 1, so count from 1.", ["Find the start: 1.", "Find the end: 8 cm and 4 mm.", "Count from 1: 7 cm and 4 mm."],
          "“The bar does not start at 0. Count the whole cm from 1.”", "“The snack bar is ___ cm and ___ mm long.”",
          "Count the jumps from 1 aloud. " + A("zero", "count"), "Slide a real object to 0 and measure again.",
          "Writing 8 cm and 4 mm (Tiny's answer). Response: “It starts at 1. Count the whole cm from 1 to 8.”", [RL(8.4, 9, 1)],
          tell="“Look where the bar starts. It is not at 0.”", reveals="Knows a length is from the start to the end."),
        P("In this problem we find a line 5 mm shorter.", "★★★ Count back 5 small marks.", ["Find Mariam's end: 5 cm and 4 mm.", "Count back 5 small marks.", "Write 4 cm and 9 mm."],
          "“Shorter means count back. Count back 5 marks.”", "“Omar's line is ___ cm and ___ mm long.”",
          "Gesture “shorter” with your hands. " + A("shorter", "millimeter"), "Draw Mariam's line. Count back 5 marks with a finger.",
          "Writing 5 cm and 9 mm (adding). Response: “Shorter: count back, not on.”", [RL(4.9, 6), ML(40, 60, 49)],
          tell="“Shorter means less. Count back 5 marks.”", reveals="Works across a whole cm in cm and mm."),
        P("In this problem we sort lengths greater than 80 mm.", "★★★ Write each in mm, then compare with 80 mm.", ["7 cm and 5 mm is 75 mm.", "9 cm is 90 mm.", "8 cm and 2 mm is 82 mm."],
          "“Write each one in mm first.”", "“___ is greater than 80 mm.”",
          "Point to each card and say it in mm. " + A("greater than", "millimeter"), "Show each length on a ruler.",
          "Circling 7 cm and 5 mm (5 looks big). Response: “Write it in mm: 75 mm. Is 75 greater than 80?”", [CMP("82 mm", "80 mm", ">"), ML(70, 90, 82)],
          tell="“There are 2 answers. Write each one in mm first.”", reveals="Compares cm and mm lengths. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we measure a line in cm and mm.", "3 whole cm, then 5 small marks.", ["Count the whole cm: 3.", "Count the marks after 3: 5.", "Write 3 cm and 5 mm."],
          "“Whole cm first, then the marks.”", "“The line is ___ cm and ___ mm long.”",
          "Read the prompt aloud once. " + A("centimeter", "millimeter"), "Allow a real ruler.",
          "Writing 4 cm or 35 cm. Response: “Count the whole cm, then the small marks.”", [RL(3.5, 5)],
          reveals="Reads whole cm plus extra mm and records it."),
        P("In this problem we check if 85 mm is the same as 8 cm and 5 mm.", "80 mm = 8 cm, then 5 mm: the same.", ["Partition 85: 80 and 5.", "80 mm is 8 cm.", "Circle Yes."],
          "“Is it the same length written two ways?”", "“85 mm is the same as 8 cm and 5 mm.”",
          "Read the prompt aloud once. " + A("equal"), "Allow a ruler to check.",
          "Circling No. Response: “80 mm is 8 cm. Then 5 mm.”", [PW(85)],
          reveals="Sees one length written two ways."),
    ],
})
