"""G2 · Equivalent lengths (meters and centimeters) (WRM Y3 Spring Block 2 Step 5; site block 5 step 5).
Sources: the step's teaching slides (flashback: count in 100s, hundreds in 870, part-whole 490; equivalent = equal;
a double number line m over cm; bar models 4 m = 400 cm, 200 cm = 2 m; a scale 500 cm to 600 cm in m and cm;
135 cm and 1 m 30 cm on a 0 to 2 m line; 3 m and 16 cm = 316 cm with a part-whole), the worksheet (bar models,
the table 310 cm to 3 m and 10 cm, missing measurements on a 0 to 2 m line, part-whole bars, 319 cm = 3 m and 19 cm,
2 m and 15 cm = 215 cm, the sunflower) and its Guide D. Simplified for SPED/ELL: whole meters first (1 m = 100 cm),
then partition into 100 and the rest. Half meters left out. US spelling in all text; the slug keeps the site's URL."""
import svg
from lessons import BOX, choices
from defs._cc_b5 import frame, guide, P, finish5, warm_note
from defs._cc_b2 import table
from defs._wk14g2 import on_ruler
from defs._b012 import bars, dnl, scale_line, arabic, learn_note3

CV = lambda v, f, t, ans: {"k": "convert", "from": f, "to": t, "value": v, "answer": ans}
PW = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}
BM = lambda n, ans: {"k": "barmodel", "mode": "equal", "groups": n, "each": 100, "total": "?", "unit": "cm", "answer": ans}
DL = lambda top, bot: {"k": "ratiotable", "mode": "line", "top": top, "bottom": bot, "labels": ["m", "cm"]}
NL = lambda mark: {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": [0, 100, 200], "marks": [mark]}
MC = f'{BOX} m and {BOX} cm'
mlab = lambda v: f"{v // 100} m"

L = dict(
    id="G2_Equivalent_lengths_metres_and_centimetres", warm_h=30, check_h=46,
    slug="g2-equivalent-lengths-metres-and-centimetres",  # keep the pacing-title URL; title in US spelling
    tools=["convert", "barmodel", "partwhole", "ratiotable", "numberline"],
    grade="Grade 2",
    title="Equivalent lengths (meters and centimeters)",
    ican="I can write a length in meters and centimeters in a different way. 1 m = 100 cm.",
    ccss="2.MD.A.1, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 5",
    student_intro="In this lesson we will write equivalent lengths. 1 m = 100 cm. We will change meters to centimeters and centimeters to meters.",
    warm4=[
        dict(q='<p class="big">8 + 9 =</p>', a="17", slide="8 + 9 = ___", strand="Add", when="fluency", calc=True),
        dict(q=f'Find the length of the line.<div class="vis">{on_ruler(6, n=8)}</div><p class="frame">{BOX} cm</p>', a="6 cm",
             slide="The line is ___ cm long.", strand="Length", when="last week", calc=False),
        dict(q=f'Complete.<div class="vis">{svg.dot_array(4, 5)}</div><p class="frame">4 × 5 = {BOX}</p>', a="20",
             slide="4 rows of 5. 4 × 5 = ___", strand="Multiply", when="last month", calc=False),
        dict(q=f'Find 100 more than 352.<div class="vis">{svg.base10_hto(3, 5, 2)}</div><p class="frame">{BOX}</p>', a="452",
             slide="100 more than 352 is ___", strand="Place value", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Count in 100s.<p class="big">200, 300, {BOX}</p>', a="400", slide="Count in 100s: 200, 300, ___"),
        dict(q=f'<p class="big">1 m =</p><p class="big">{BOX} cm</p>', a="100", slide="1 m = ___ cm"),
        dict(q=f'Complete. Use 100 and the rest.<div class="vis">{svg.part_whole(145, [100, None], r=40)}</div>', a="45",
             slide="Partition 145: 100 and ___"),
    ],
    intro=dict(
        vocab=[("equivalent", "equal: the same length"), ("meter (m)", "1 m = 100 cm"), ("centimeter (cm)", "100 cm make 1 m")],
        svg=bars(3, "1 m", "100 cm", W=540),
        rule="1 m = 100 cm. Equivalent means equal. 3 m is equivalent to 300 cm.",
        stem="1 m is equivalent to 100 cm, so ___ m = ___ cm.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the bar model. Write 4 m in cm.", svg=bars(4, "1 m", "100 cm", show_bot=False),
             work=frame(f'4 m = {BOX} cm'), a="400 cm"),
        dict(wide=True, prompt="Find 500 cm on the line. Write 500 cm in m.", svg=dnl("m", "cm", 100, blank_top=(5,), ring=5),
             work=frame(f'500 cm = {BOX} m'), a="5 m"),
        dict(wide=True, prompt="Partition 135 cm into 100 cm and the rest. Write 135 cm in m and cm.",
             svg=svg.part_whole("135 cm", [None, None], r=52), work=frame(f'135 cm = {MC}'), a="1 m and 35 cm"),
    ],
    wedo=[
        dict(prompt="Write 2 m in cm.", svg=bars(2, "1 m", "100 cm", show_bot=False, W=360), work=frame(f'2 m = {BOX} cm'), a="200 cm"),
        dict(prompt="Write 300 cm in m.", svg=bars(3, "1 m", "100 cm", show_top=False, W=420), work=frame(f'300 cm = {BOX} m'), a="3 m"),
        dict(prompt="Write 120 cm in m and cm.", svg=svg.part_whole("120 cm", [None, None], r=50), work=frame(f'120 cm = {MC}'),
             a="1 m and 20 cm"),
        dict(wide=True, prompt="Write 2 m and 15 cm in cm. 1. Write 2 m in cm. 2. Add 15 cm.",
             svg=svg.part_whole(None, ["2 m", "15 cm"], r=50),
             work=frame(f'2 m = {BOX} cm') + frame(f'2 m and 15 cm = {BOX} cm'), a="200 cm · 215 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Write 7 m in cm.", work=frame(f'7 m = {BOX} cm'), a="700 cm"),
        dict(stars=1, prompt="Write 800 cm in m.", work=frame(f'800 cm = {BOX} m'), a="8 m"),
        dict(stars=1, prompt="Circle the length equal to 1 m.", work=choices(["1 cm", "10 cm", "100 cm"]), a="100 cm"),
        dict(stars=2, prompt="Write 145 cm in m and cm.", svg=svg.part_whole("145 cm", [None, None], r=50), work=frame(f'145 cm = {MC}'),
             a="1 m and 45 cm"),
        dict(stars=2, prompt="Write 3 m and 20 cm in cm. 1. Write 3 m in cm. 2. Add 20 cm.",
             work=frame(f'3 m = {BOX} cm') + frame(f'3 m and 20 cm = {BOX} cm'), a="300 cm · 320 cm"),
        dict(stars=2, wide=True, prompt="Complete the table.",
             svg=table(["cm", "m and cm"], [["310 cm", "3 m and 10 cm"], ["320 cm", None], ["330 cm", None]], w=(170, 300), rh=56, fs=26),
             work="", a="3 m and 20 cm · 3 m and 30 cm"),
        dict(stars=3, wide=True, prompt="Find the length at the arrow. Write it in cm.",
             svg=scale_line(200, 10, 100, mlab, arrows=[("A", 140)]), work=frame(f'A = {BOX} cm'), a="140 cm (1 m and 40 cm)"),
        dict(stars=3, prompt="Circle the length that is not equal to 205 cm.",
             work=choices(["2 m and 5 cm", "205 cm", "2 m and 50 cm"]), a="2 m and 50 cm"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frame(f'3 m = {BOX} cm{"&nbsp;" * 6}500 cm = {BOX} m'), a="300 cm · 5 m"),
        dict(wide=True, prompt="Write 319 cm in m and cm.", work=frame(f'319 cm = {MC}'), a="3 m and 19 cm"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 5 · Equivalent lengths (metres and centimetres)"
L["guide_url"] = "https://drive.google.com/file/d/1HbEpmUyxp9VPuz8IpUA4Vx8soM-oiaXC/view"
L["guide"] = guide(
    one="Equivalent means equal. 1 m = 100 cm lets us change meters to centimeters and back: 4 m = 400 cm, 500 cm = 5 m, 135 cm = 1 m and 35 cm.",
    dnm="partition into 100 and the rest (135 = 100 + 35), not by place value (100 + 30 + 5). Whole meters need no extra cm: 400 cm = 4 m.",
    model="Bar models (1 m over 100 cm), a double number line (m over cm), a part-whole model for mixed lengths, a meter stick.",
    avoid="Bringing in millimeters. A “move the digits” trick: build every change on 1 m = 100 cm. 4 m = 40 cm (each meter is 100 cm, not 10).",
    strands=["add", "length", "multiply", "place value"],
    checks=["Count in 100s to 500.", "1 m = 100 cm.", "Partition 145 into 100 and 45."],
    gate="if 1 m = 100 cm or “100 and the rest” is not secure, stay here: count in 100s and partition 145, 239, 412 first.",
    vocab=[("equivalent", "equal: the same length"), ("meter (m)", "1 m = 100 cm"), ("centimeter (cm)", "100 cm make 1 m")],
    words=["“Equivalent means equal. 1 m is equivalent to 100 cm.”", "“How many hundreds of cm? That is how many meters.”",
           "“Partition into 100 and the rest.”"],
    routine="Read it. Show it on the bars or the part-whole. Say the equivalence. Write it. Rehearse: choral, partner, alone.",
    route=["4 m: 4 bars of 100 cm. 4 m = 400 cm.", "500 cm on the double number line: 5 m.", "135 cm = 100 cm and 35 cm = 1 m and 35 cm."],
    ido_watch=["<b>4 m = 40 cm:</b> “Each meter is 100 cm. Count in 100s.”",
               "<b>135 cm = 100 + 30 + 5:</b> “Partition into 100 and the rest. 100 cm = 1 m.”"],
    talk="A says a length in m. B says it in cm. Both say “___ m is equivalent to ___ cm.” Swap.",
    wedo_watch=["<b>Writes 2 m and 0 cm:</b> “No extra cm. Just say 2 m.”", "<b>2 m and 15 cm = 2,015 cm or 17 cm:</b> “Write 2 m in cm first: 200. Then add 15.”"],
    stuck="Forced choice: “Is 1 m equal to 10 cm or 100 cm?” Lay a meter stick under the bar model.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the 1 m = 100 cm bar on the board.",
    skip="Protect: equivalent = equal, whole m to cm and back, then m and cm. Leave the ★★★ number line and the “not equal” problem until the rest is secure.",
    exits=["3 m = 300 cm and 500 cm = 5 m. Shows: whole m to cm and back.", "319 cm = 3 m and 19 cm. Shows: partition into 100s and the rest."],
    show="Show 230 cm in a part-whole. “Partition into 200 and 30. How many m and cm?” (2 m and 30 cm.)",
    stems="“1 m is equivalent to 100 cm.” “___ m = ___ cm.” “___ cm = ___ m and ___ cm.”",
    support="Meter sticks, a 100 cm strip, bar model cards (1 m over 100 cm) and a part-whole mat.",
)
L["warm_guide"] = warm_note(["add", "length", "multiply", "place value"], "Give a ruler for box 2, counters for box 3 and base ten for box 4.")
L["learn_guide"] = learn_note3(
    ["equivalent", "meter (m)", "centimeter (cm)"], "Equivalent means equal. 1 m = 100 cm, so 3 m = 300 cm.",
    say="“1 m is equivalent to 100 cm. How many cm in 3 m?”", student="“1 m is equivalent to 100 cm, so ___ m = ___ cm.”",
    tier2="Lay 3 meter sticks end to end. Count the cm in 100s: 100, 200, 300.",
    watch="Counting in 10s (3 m = 30 cm). Response: “Each meter is 100 cm. Count in 100s.”", ar=("equivalent", "meter", "centimeter"))

A = arabic
finish5(L, {
    "prereq": [
        P("In this problem we count in 100s.", "Each jump is 100 more.", ["Say 100, 200, 300 together.", "What comes after 300? 400.", "Write 400."],
          "“Count in 100s with me.”", "“After 300 comes ___.”",
          "Point to each number as you say it. " + A("hundreds"), "Use 5 hundred flats and count them.",
          "Writing 310. Response: “We jump 100 each time, not 10.”", [{"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}],
          stuck="Gate: count hundred flats in 100s."),
        P("In this problem we say how many cm are in 1 m.", "1 m = 100 cm.", ["Show a meter stick.", "Count the cm in 10s to 100.", "Write 100."],
          "“How many cm in 1 m?”", "“There are ___ cm in 1 m.”",
          "Hold up a meter stick. " + A("meter", "centimeter"), "Count along a meter stick in 10s.",
          "Writing 10. Response: “10 cm is a short part. Count to the end of the meter stick.”", [CV(1, "m", "cm", 100)]),
        P("In this problem we partition 145 into 100 and the rest.", "145 = 100 + 45.", ["Take 100 away from 145.", "45 is left.", "Write 45."],
          "“145 is 100 and how many more?”", "“145 is 100 and ___.”",
          "Point to the whole, then each part. " + A("partition", "part", "whole"), "Build 145 with base ten. Move the 100 flat.",
          "Writing 40 and 5 (place value). Response: “Use 100 and the rest. 145 is 100 and 45.”", [PW(145, [100, "?"])]),
    ],
    "ido": [
        P("In this problem we write 4 m in cm.", "Each meter is 100 cm.", ["Write 100 cm under each 1 m.", "Count in 100s: 100, 200, 300, 400.", "Write 400."],
          "“Each meter is 100 cm. Count in 100s.”", "“4 m is equivalent to ___ cm.”",
          "Point to each bar as you count. " + A("equivalent", "meter", "centimeter"), "Lay 4 meter sticks end to end.",
          "Writing 40 cm. Response: “Each meter is 100 cm, not 10. Count in 100s.”", [BM(4, 400), CV(4, "m", "cm", 400)]),
        P("In this problem we write 500 cm in m.", "Read across the double number line.", ["Find 500 on the cm line.", "Look up to the m line: 5.", "Write 5."],
          "“How many hundreds of cm? That is how many meters.”", "“500 cm is equivalent to ___ m.”",
          "Point from 500 up to the box. " + A("number line", "meter"), "Count 5 meter sticks.",
          "Writing 50 m. Response: “Look up from 500. The m line says 5.”", [DL([1, 2, 3, 4, "?"], [100, 200, 300, 400, 500]), CV(500, "cm", "m", 5)]),
        P("In this problem we write 135 cm in m and cm.", "Partition into 100 and the rest.", ["Write 100 cm in one part.", "Write 35 cm in the other part.", "100 cm = 1 m.", "Write 1 m and 35 cm."],
          "“Partition into 100 and the rest. 100 cm is 1 m.”", "“135 cm = ___ m and ___ cm.”",
          "Point to each part of the part-whole. " + A("partition", "meter", "centimeter"), "Show a meter stick and 35 cm on a ruler.",
          "Writing 13 m and 5 cm. Response: “Take 100 out first. 100 cm = 1 m.”", [PW(135, [100, 35]), NL(135)]),
    ],
    "wedo": [
        P("In this problem we write 2 m in cm.", "2 meters: 2 lots of 100 cm.", ["Write 100 cm under each 1 m.", "Count: 100, 200.", "Write 200."],
          "“How many cm in 2 m?”", "“2 m is equivalent to ___ cm.”",
          "Partners count in 100s together. " + A("meter", "centimeter"), "Lay 2 meter sticks end to end.",
          "Writing 20. Response: “Each meter is 100 cm.”", [BM(2, 200), CV(2, "m", "cm", 200)]),
        P("In this problem we write 300 cm in m.", "3 hundreds of cm: 3 m.", ["Count the 100 cm bars: 3.", "Each bar is 1 m.", "Write 3."],
          "“How many hundreds in 300? That is how many meters.”", "“300 cm is equivalent to ___ m.”",
          "Point to each bar. " + A("equivalent", "meter"), "Count 3 meter sticks.",
          "Writing 30 m. Response: “Count the bars. There are 3.”", [CV(300, "cm", "m", 3), DL([1, 2, "?"], [100, 200, 300])]),
        P("In this problem we write 120 cm in m and cm.", "100 and the rest: 100 cm and 20 cm.", ["Write 100 cm and 20 cm in the parts.", "100 cm = 1 m.", "Write 1 m and 20 cm."],
          "“Partition into 100 and the rest.”", "“120 cm = ___ m and ___ cm.”",
          "Partners point to each part. " + A("partition", "part"), "Show a meter stick and 20 cm more.",
          "Writing 12 m. Response: “Only 100 cm make 1 m. 20 cm are left.”", [PW(120, [100, 20]), NL(120)]),
        P("In this problem we write 2 m and 15 cm in cm.", "Change the meters first, then add the cm.", ["2 m = 200 cm.", "Add 15 cm: 215 cm.", "Write 200, then 215."],
          "“Change 2 m to cm first. Then add 15.”", "“2 m and 15 cm = ___ cm.”",
          "Point to each part, then the whole. " + A("whole", "centimeter"), "Show 2 meter sticks and 15 cm on a ruler.",
          "Writing 17 cm or 2,015 cm. Response: “2 m is 200 cm. 200 and 15 is 215.”", [PW("?", [200, 15]), CV(2, "m", "cm", 200)]),
    ],
    "youdo": [
        P("In this problem we write 7 m in cm.", "★ Each meter is 100 cm.", ["Count in 100s 7 times.", "Write 700."],
          "“How many cm in 7 m?”", "“7 m is equivalent to ___ cm.”",
          "Show 7 fingers. Count in 100s. " + A("meter", "centimeter"), "Draw 7 bars of 100 cm.",
          "Writing 70. Response: “Each meter is 100 cm.”", [BM(7, 700), CV(7, "m", "cm", 700)],
          tell="“Count in 100s: 7 hundreds.”"),
        P("In this problem we write 800 cm in m.", "★ 8 hundreds of cm: 8 m.", ["How many hundreds in 800? 8.", "Write 8."],
          "“How many hundreds of cm?”", "“800 cm is equivalent to ___ m.”",
          "Count 100, 200 ... 800 on fingers. " + A("meter", "hundreds"), "Use 8 hundred flats.",
          "Writing 80. Response: “How many hundreds? That is how many meters.”", [CV(800, "cm", "m", 8)],
          tell="“How many hundreds? That is how many meters.”"),
        P("In this problem we find the length equal to 1 m.", "★ 1 m = 100 cm.", ["Think: 1 m = 100 cm.", "Circle 100 cm."],
          "“Which length is the same as 1 m?”", "“1 m is equal to ___ cm.”",
          "Show a meter stick. " + A("equal", "meter"), "Count along a meter stick in 10s.",
          "Circling 10 cm. Response: “10 cm is a short part of the meter stick.”", [CV(1, "m", "cm", 100)],
          tell="“1 m = 100 cm.”"),
        P("In this problem we write 145 cm in m and cm.", "★★ Partition into 100 and the rest.", ["Write 100 cm and 45 cm in the parts.", "100 cm = 1 m.", "Write 1 m and 45 cm."],
          "“Partition into 100 and the rest.”", "“145 cm = ___ m and ___ cm.”",
          "Point to each part. " + A("partition", "part"), "Show a meter stick and 45 cm on a ruler.",
          "Writing 1 m and 4 cm 5 cm. Response: “100 and the rest: 45.”", [PW(145, [100, 45])],
          tell="“Take out 100 cm first.”"),
        P("In this problem we write 3 m and 20 cm in cm.", "★★ Meters to cm first, then add.", ["3 m = 300 cm.", "300 and 20 is 320.", "Write 300, then 320."],
          "“Change 3 m to cm first.”", "“3 m and 20 cm = ___ cm.”",
          "Point to 3 m, then 20 cm. " + A("meter", "centimeter"), "Draw a part-whole: 300 and 20.",
          "Writing 23 cm. Response: “3 m is 300 cm. Then add 20.”", [PW("?", [300, 20]), CV(3, "m", "cm", 300)],
          tell="“3 m is 300 cm. Then add 20.”"),
        P("In this problem we complete a table of equivalent lengths.", "★★ The cm go up by 10 each row.", ["Read 310 cm = 3 m and 10 cm.", "320 cm: 300 and 20.", "330 cm: 300 and 30."],
          "“What changes in each row?”", "“___ cm = ___ m and ___ cm.”",
          "Read each row aloud together. " + A("table", "equivalent"), "Cover the 300 part with a card.",
          "Writing 32 m. Response: “Take out 300 cm: 3 m. Then the rest.”", [PW(320, [300, 20]), PW(330, [300, 30])],
          tell="“Take out 300 cm. That is 3 m.”"),
        P("In this problem we read a length on a line from 0 m to 2 m.", "★★★ 1 m, then count the 10s.", ["Find 1 m: 100 cm.", "Count on in 10s to the arrow: 4 jumps.", "Write 140."],
          "“Where is 1 m? Count the 10s after it.”", "“A is ___ cm.”",
          "Point to 1 m, then each small mark. " + A("number line", "centimeter"), "Lay a meter stick and a ruler on the floor.",
          "Writing 104 or 14. Response: “Each small mark is 10 cm. 100 and 40.”", [NL(140), CV(140, "cm", "m and cm", "1 m and 40 cm")],
          tell="“Each small mark is 10 cm.”", reveals="Reads a scale in m and cm. Skip if overloaded."),
        P("In this problem we find the length that is not equal to 205 cm.", "★★★ 205 = 200 and 5.", ["205 cm = 2 m and 5 cm.", "2 m and 50 cm = 250 cm.", "Circle 2 m and 50 cm."],
          "“Change each one to cm. Which is not 205?”", "“___ is not equal to 205 cm.”",
          "Point to each card. " + A("equal", "centimeter"), "Show 2 meter sticks and 5 cm.",
          "Circling 2 m and 5 cm. Response: “2 m is 200 cm. 200 and 5 is 205.”", [PW(205, [200, 5]), CV(250, "cm", "m and cm", "2 m and 50 cm")],
          tell="“Change each one to cm.”", reveals="Reasons about equal lengths."),
    ],
    "exit": [
        P("In this problem we change whole meters and whole cm.", "1 m = 100 cm.", ["3 m: count in 100s 3 times.", "500 cm: 5 hundreds.", "Write 300 and 5."],
          "“How many cm in 3 m? How many m in 500 cm?”", "“3 m = ___ cm. 500 cm = ___ m.”",
          "Read the prompt aloud once. " + A("meter", "centimeter"), "Allow a meter stick.",
          "Writing 30 or 50. Response: “Each meter is 100 cm.”", [CV(3, "m", "cm", 300), CV(500, "cm", "m", 5)],
          reveals="Changes whole m to cm and back."),
        P("In this problem we write 319 cm in m and cm.", "Partition into 300 and the rest.", ["300 cm = 3 m.", "19 cm are left.", "Write 3 m and 19 cm."],
          "“Partition into 300 and the rest.”", "“319 cm = ___ m and ___ cm.”",
          "Read the prompt aloud once. " + A("partition", "meter"), "Allow a part-whole mat.",
          "Writing 31 m and 9 cm. Response: “300 cm is 3 m. 19 cm are left.”", [PW(319, [300, 19])],
          reveals="Partitions a length into m and cm."),
    ],
})
