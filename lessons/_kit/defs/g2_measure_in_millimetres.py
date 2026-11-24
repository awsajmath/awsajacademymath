"""G2 · Measure in millimetres (WRM Y3 Spring Block 2 Step 2; site block 5 step 2).
Sources: the step's teaching slides (flashback: lines of 11 cm and 13 cm, best estimate for a pencil; the small marks
are millimeters, 10 mm in 1 cm; a 9 cm line is also 90 mm; 1 mm or 1 cm; 70 mm and 5 mm more is 75 mm; draw 68 mm),
the worksheet (lines on mm and cm rulers, arrows on a 0 to 20 mm line, Tiny's mistake, draw lines) and its Guide D.
Simplified for SPED/ELL: whole centimeters first (count in 10s), then count on the small marks. Pictures redrawn
(rulers with millimeter marks, a zoomed-in centimeter, a millimeter number line). US spelling in all text; the title
keeps the site's spelling."""
import svg
from lessons import BOX, choices
from defs._cc_b5 import frame, vis, guide, P, finish5, warm_note
from defs._wk14g2 import learn_note2, on_ruler, draw_on, zoom_cm, mm_line, arabic, BLUE, GRN, PUR

RL = lambda end, n=10, start=0: {"k": "ruler", "unit": "cm", "length": n, "start": start, "end": end}
ML = lambda hi, at, step=1: {"k": "numberline", "from": 0, "to": hi, "step": step, "labels": [v for v in range(0, hi + 1, 10)],
                            "marks": [{"at": at, "show": "?"}], "answer": at, "label": f"Number line in mm: 0 to {hi}"}
CV = lambda cm: {"k": "convert", "from": "cm", "to": "mm", "value": cm, "answer": cm * 10}
CMP = lambda a, b, ans: {"k": "compare", "left": a, "right": b, "answer": ans}

L = dict(
    id="G2_Measure_in_millimetres", warm_h=30, check_h=46,
    tools=["ruler", "numberline", "convert", "compare"],
    grade="Grade 2",
    title="Measure in millimeters",
    slug="g2-measure-in-millimetres",  # keep the pacing-title URL; title in US spelling
    ican="I can measure length in millimeters. I know 1 cm = 10 mm.",
    ccss="2.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 2",
    student_intro="In this lesson we will measure length in millimeters. We will count in 10s for each centimeter. Then we will count the small marks.",
    warm4=[
        dict(q='<p class="big">15 − 8 =</p>', a="7", slide="15 − 8 = ___", strand="Subtract", when="fluency", calc=True),
        dict(q=f'Find half of 18.<div class="vis">{svg.dots(18, per_row=9)}</div><p class="frame">half of 18 = {BOX}</p>', a="9",
             slide="Half of 18 = ___", strand="Halve", when="last week", calc=False),
        dict(q=f'Write the time.<div class="vis">{svg.clock(9, 30)}</div><p class="frame">half past {BOX}</p>', a="half past 9",
             slide="Write the time: half past ___", strand="Time", when="last term", calc=False),
        dict(q=f'Write the number.<div class="vis">{svg.base10_hto(2, 4, 6)}</div><p class="frame">{BOX}</p>', a="246",
             slide="2 hundreds, 4 tens, 6 ones = ___", strand="Place value", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Find the length of the line.<div class="vis">{on_ruler(4, n=8)}</div><p class="frame">{BOX} cm</p>', a="4 cm",
             slide="How long is the line? ___ cm"),
        dict(q=f'Count in 10s.<p class="big">40, 50, {BOX}, 70</p>', a="60", slide="Count in 10s: 40, 50, ___, 70"),
        dict(q=f'Circle the better estimate for a pencil.{choices(["1 m", "15 cm"])}', a="15 cm", slide="A pencil: 1 m or 15 cm?"),
    ],
    intro=dict(
        vocab=[("millimeter (mm)", "a very small unit of length"), ("centimeter (cm)", "1 cm = 10 mm"), ("length", "how long something is")],
        svg=zoom_cm(),
        rule="1 cm = 10 mm. Count in 10s for the whole centimeters. Then count on the small marks.",
        stem="The line is ___ mm long.",
    ),
    ido=[
        dict(wide=True, prompt="The line is 9 cm long. Write its length in mm.", svg=on_ruler(9, n=10, ppu=52), work=frame(f'9 cm = {BOX} mm'), a="90 mm"),
        dict(wide=True, prompt="Find the length of the line in mm.", svg=on_ruler(7.5, n=10, ppu=52), work=frame(f'The line is {BOX} mm long.'), a="75 mm"),
        dict(wide=True, prompt="Draw a line 68 mm long. Start at the dot.", svg=draw_on(10, ppu=52), work="", a="a line from 0 to 6 cm and 8 small marks (68 mm)"),
    ],
    wedo=[
        dict(wide=True, prompt="Find the length of the line.", svg=on_ruler(4, n=8, ppu=58, labels="mm", color=BLUE), work=frame(f'The line is {BOX} mm long.'), a="40 mm"),
        dict(prompt="Write the length in mm.", work=frame(f'6 cm = {BOX} mm'), a="60 mm"),
        dict(prompt="Circle the greater length.", work=choices(["1 mm", "1 cm"]), a="1 cm"),
        dict(wide=True, prompt="Find the length of the line in mm.", svg=on_ruler(5.3, n=8, ppu=58, color=PUR), work=frame(f'The line is {BOX} mm long.'), a="53 mm"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the line.", svg=on_ruler(3, n=4, ppu=62, labels="mm", color=GRN), work=frame(f'The line is {BOX} mm long.'), a="30 mm"),
        dict(stars=1, prompt="Write the length in mm.", work=frame(f'8 cm = {BOX} mm'), a="80 mm"),
        dict(stars=1, prompt="Find the length at the arrow.", svg=mm_line(0, 10, [("A", 7)], ppu=30, cm_labels=False), work=frame(f'A = {BOX} mm'), a="7 mm"),
        dict(stars=2, prompt="Find the length of the line in mm.", svg=on_ruler(4.6, n=5, ppu=62, color=BLUE), work=frame(f'The line is {BOX} mm long.'), a="46 mm"),
        dict(stars=2, wide=True, prompt="Find the length at the arrow.", svg=mm_line(0, 20, [("B", 16)]), work=frame(f'B = {BOX} mm'), a="16 mm"),
        dict(stars=2, prompt="Tiny says the line is 32 cm long. Circle the right length.", svg=on_ruler(3.2, n=4, ppu=62),
             work=choices(["32 cm", "32 mm"]), a="32 mm (Tiny counted the small marks as centimeters)"),
        dict(stars=3, prompt="Draw a line 45 mm long. Start at the dot.", svg=draw_on(5, ppu=62), work="", a="a line from 0 to 4 cm and 5 small marks (45 mm)"),
        dict(stars=3, prompt="Compare. Circle &lt;, &gt; or =.", work='<p class="big">70 mm ○ 7 cm</p>' + choices(["&lt;", "&gt;", "="]), a="= (7 cm = 70 mm)"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frame(f'1 cm = {BOX} mm'), a="10 mm"),
        dict(wide=True, prompt="Find the length of the line in mm.", work=vis(on_ruler(5.7, n=8, ppu=58)) + frame(f'The line is {BOX} mm long.'), a="57 mm"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 2 · Measure in millimetres"
L["guide_url"] = "https://drive.google.com/file/d/1YmZks_MgPIZdxsvEuV7cuYVTYHLzW9ov/view"
L["guide"] = guide(
    one="The small marks on a ruler are millimeters; 10 mm make 1 cm, so we count in 10s for the whole centimeters, then count on the small marks: “The line is ___ mm long.”",
    dnm="1 cm = 10 mm. Count the whole centimeters in 10s (70), then count on the extra small marks (71, 72 … 75).",
    model="A ruler with millimeter marks and the zoomed-in centimeter (10 small spaces).",
    avoid="Calling each small mark 1 cm. Rounding to the nearest cm. Saying a length in mm is always shorter: 90 mm and 9 cm are the same length.",
    strands=["subtract", "halve", "time", "place value"],
    checks=["Read a line in whole cm: 4 cm.", "Count in 10s: 60.", "A pencil is about 15 cm."],
    gate="if students cannot read a whole-cm length from 0, go back to Step 1 (TA pre-teach): line up with 0, read the end.",
    vocab=[("millimeter (mm)", "a very small unit of length"), ("centimeter (cm)", "1 cm = 10 mm"), ("length", "how long something is")],
    words=["“How many small spaces are in 1 cm?”", "“The line is 9 cm. How many mm is that?”", "“Count in 10s to 70. Then count on the small marks.”"],
    routine="Line up with 0. Count the whole cm in 10s. Count on the small marks. Say the stem. Rehearse: choral, partner, alone.",
    route=["Count the 10 small spaces in 1 cm: 1 cm = 10 mm.", "A 9 cm line: count in 10s to 90 mm.", "A line past 7 cm: 70, then 71 to 75: 75 mm.",
           "Draw 68 mm: 6 cm is 60 mm, then 8 small marks."],
    ido_watch=["<b>Each small mark is 1 cm:</b> “Count the small marks in 1 cm. There are 10. Each one is 1 mm.”", "<b>Writes 7 or 8:</b> “Count on the small marks after 70.”"],
    talk="A counts the whole cm in 10s. B counts on the small marks. Both say “The line is ___ mm long.” Swap.",
    wedo_watch=["<b>Reads the mm ruler as cm (40 cm):</b> “Look at the unit. This ruler is in mm.”", "<b>Picks 1 mm as greater:</b> show the two lengths with fingers."],
    stuck="Forced choice: “Is it 50 mm or 53 mm? Count the small marks after 50.” Use the zoomed-in centimeter.",
    indep="Check every student's first ★ problem within 2 minutes. Real rulers with mm marks on the tables.",
    skip="Protect: 1 cm = 10 mm, count in 10s, count on the small marks. Leave the ★★★ drawing and comparing until reading mm is secure.",
    exits=["1 cm = 10 mm. Shows: the core fact.", "The line is 57 mm long. Shows: reads part-centimeter lengths in mm."],
    show="Show a 90 mm line and a 9 cm line. “Which is longer?” They are the same length. “How do you know 90 mm = 9 cm?”",
    stems="“There are 10 mm in 1 cm.” “The line is ___ mm long.” “___ cm = ___ mm.” “1 mm is smaller than 1 cm.”",
    support="Rulers with millimeter marks, the zoomed-in centimeter on the board, a 10s number line.",
)
L["warm_guide"] = warm_note(["subtract", "halve", "time", "place value"], "Give counters for box 2, a clock for box 3 and base ten for box 4.")
L["learn_guide"] = learn_note2(
    ["millimeter (mm)", "centimeter (cm)", "length"], "1 cm = 10 mm. Count the whole cm in 10s, then count on the small marks.",
    say="“How many small spaces are in 1 cm?”", student="“There are 10 mm in 1 cm.”",
    tier2="Use the zoomed-in centimeter. Students touch and count the 10 small spaces.",
    watch="Calling each small mark 1 cm. Response: “Count the small marks in 1 cm. There are 10.”", ar=("millimeter", "centimeter", "length"))

A = arabic
finish5(L, {
    "prereq": [
        P("In this problem we measure a line in whole centimeters.", "Line up with 0. Read the end.", ["Check the line starts at 0.", "Read the end: 4.", "Write 4 cm."],
          "“Where does the line end?”", "“The line is ___ cm long.”",
          "Point to 0, then the end. " + A("line", "centimeter"), "Use a real ruler on the line.",
          "Writing 8 (the end of the ruler). Response: “Read the end of the line.”", [RL(4, 8)],
          stuck="Gate: if students do not start at 0, reteach Step 1 first."),
        P("In this problem we count in 10s.", "Count on in 10s: each cm is 10 mm.", ["Say 40, 50.", "Add 10: 60.", "Check: 60 and 10 more is 70."],
          "“40, 50 … what comes next?”", "“After 50 comes ___.”",
          "Count in 10s together with fingers. " + A("count"), "Count 10 rods, one at a time.",
          "Writing 51. Response: “We count in 10s. 50 and 10 more.”", [{"k": "numberline", "from": 40, "to": 70, "step": 10, "labels": [40, 50, 70], "marks": [{"at": 60, "show": "?"}], "answer": 60}]),
        P("In this problem we choose an estimate for a pencil.", "A pencil is shorter than a meter stick.", ["Show a pencil.", "Think: 1 m is a meter stick.", "Circle 15 cm."],
          "“Is a pencil as long as a meter stick?”", "“A pencil is about ___ long.”",
          "Hold a pencil next to a meter stick. " + A("estimate", "length"), "Measure a real pencil with a ruler.",
          "Circling 1 m. Response: “Is the pencil as long as the meter stick?”", [RL(15, 15), CMP("1 m", "15 cm", ">")]),
    ],
    "ido": [
        P("In this problem we write 9 cm in millimeters.", "Each cm is 10 mm: count in 10s.", ["Read the line: 9 cm.", "Count in 10s: 10, 20 … 90.", "Write 90 mm."],
          "“Each cm is 10 mm. Count in 10s with me.”", "“The line is 9 cm. It is also ___ mm.”",
          "Count in 10s aloud, touching each cm. " + A("millimeter", "centimeter"), "Count 9 rods of 10.",
          "Writing 9 mm. Response: “Each cm has 10 small marks. Count in 10s.”", [RL(9), CV(9)]),
        P("In this problem we measure a line in mm.", "Count the whole cm in 10s, then the small marks.", ["Count in 10s to 70.", "Count on the small marks: 71, 72, 73, 74, 75.", "Write 75 mm."],
          "“Count in 10s to 70. Then count on.”", "“The line is ___ mm long.”",
          "Say “70, then 5 more” with 5 fingers. " + A("millimeter", "count"), "Use the zoomed-in centimeter for the last part.",
          "Writing 7 or 8 (whole cm). Response: “Count on the small marks after 70.”", [RL(7.5), ML(80, 75)]),
        P("In this problem we draw a line 68 mm long.", "68 mm is 6 cm and 8 small marks.", ["Put the pencil on the dot at 0.", "Find 6 cm (60 mm). Count on 8 marks.", "Mark it. Join the dot and the mark."],
          "“60 mm is the same as 6 cm. Then 8 more marks.”", "“My line is 68 mm long.”",
          "Say each step as you draw. " + A("line", "mark"), "Hold the ruler still for the student.",
          "Stopping at 8 cm. Response: “68 mm is 6 cm and 8 small marks.”", [RL(6.8), ML(80, 68)]),
    ],
    "wedo": [
        P("In this problem we read a ruler marked in mm.", "This ruler counts in mm: 10, 20, 30, 40.", ["Look at the unit: mm.", "Read the end of the line: 40.", "Write 40 mm."],
          "“Look at the numbers. Are they cm or mm?”", "“The line is ___ mm long.”",
          "Point to “mm” on the ruler. " + A("millimeter", "ruler"), "Use a real mm ruler.",
          "Writing 40 cm. Response: “Look at the unit. This ruler is in mm.”", [ML(80, 40)]),
        P("In this problem we write 6 cm in mm.", "6 groups of 10 mm.", ["Each cm is 10 mm.", "Count in 10s six times: 60.", "Write 60 mm."],
          "“How many mm in 1 cm? In 6 cm?”", "“6 cm = ___ mm.”",
          "Partners count in 10s together. " + A("centimeter", "millimeter"), "Count 6 rods of 10.",
          "Writing 16 (6 + 10). Response: “6 groups of 10. Count in 10s.”", [CV(6), RL(6, 8)]),
        P("In this problem we compare 1 mm and 1 cm.", "1 cm is 10 mm, so 1 cm is greater.", ["Show 1 mm with your fingers.", "Show 1 cm.", "Circle 1 cm."],
          "“Which is greater: 1 mm or 1 cm?”", "“1 cm is greater than 1 mm.”",
          "Show both with your fingers. " + A("greater than", "millimeter", "centimeter"), "Point to one small space and one whole cm on a ruler.",
          "Circling 1 mm. Response: “How many mm make 1 cm?”", [CMP("1 mm", "1 cm", "<")]),
        P("In this problem we measure a line in mm.", "50, then 3 more marks: 53.", ["Count in 10s to 50.", "Count on 3 small marks.", "Write 53 mm."],
          "“Where is the last whole cm? Count on from there.”", "“The line is ___ mm long.”",
          "Say “50 and 3 more”. " + A("millimeter", "mark"), "Use the zoomed-in centimeter.",
          "Writing 5 or 6 (rounding). Response: “Count the small marks after 50.”", [RL(5.3, 8), ML(60, 53)]),
    ],
    "youdo": [
        P("In this problem we read a ruler marked in mm.", "★ Read the end of the line on a mm ruler.", ["Look at the unit: mm.", "Read the end: 30.", "Write 30 mm."],
          "“Is this ruler in cm or mm?”", "“The line is ___ mm long.”",
          "Point to the unit. " + A("millimeter"), "Use a real mm ruler.",
          "Writing 3 (reading cm). Response: “The numbers count in 10s. Read the number.”", [ML(40, 30)],
          tell="“Look at the unit on the ruler first.”"),
        P("In this problem we write 8 cm in mm.", "★ 8 groups of 10 mm.", ["Count in 10s eight times.", "Write 80 mm."],
          "“How many mm in 1 cm?”", "“8 cm = ___ mm.”",
          "Count in 10s on your fingers. " + A("centimeter", "millimeter"), "Count 8 rods of 10.",
          "Writing 18. Response: “8 groups of 10.”", [CV(8)],
          tell="“Each cm is 10 mm. Count in 10s.”"),
        P("In this problem we read an arrow on a mm number line.", "★ Count the small marks from 0.", ["Start at 0.", "Count each small mark to the arrow.", "Write 7 mm."],
          "“Count the jumps, not the lines.”", "“A is ___ mm.”",
          "Touch each mark as you count. " + A("mark", "count"), "Put a counter on each jump.",
          "Writing 8 (counting the 0 line). Response: “Start at 0. Count the jumps.”", [ML(10, 7)],
          tell="“Start at 0. Count the jumps.”"),
        P("In this problem we measure a line in mm.", "★★ 40, then 6 more marks: 46.", ["Count in 10s to 40.", "Count on 6 small marks.", "Write 46 mm."],
          "“Count in 10s, then count on.”", "“The line is ___ mm long.”",
          "Say “40 and 6 more”. " + A("millimeter"), "Use the zoomed-in centimeter.",
          "Writing 5 (rounding to the nearest cm). Response: “Count the small marks after 40.”", [RL(4.6, 5), ML(50, 46)],
          tell="“Find the last whole cm. Then count the small marks.”"),
        P("In this problem we read an arrow between 10 mm and 20 mm.", "★★ 10, then 6 more: 16.", ["Find 10 mm.", "Count on the small marks to the arrow: 6.", "Write 16 mm."],
          "“Start at 10. Count on.”", "“B is ___ mm.”",
          "Point to 10 mm, then count on. " + A("count", "millimeter"), "Put a counter on each jump after 10.",
          "Writing 6 (counting from 0, not 10). Response: “Start at 10. 10 and 6 more.”", [ML(20, 16)],
          tell="“Start at 10 mm. Count on to the arrow.”"),
        P("In this problem we find Tiny's mistake.", "★★ The small marks are mm, not cm.", ["Count the whole cm in 10s: 30.", "Count on 2 marks: 32.", "Circle 32 mm."],
          "“Tiny counted the small marks as cm. Is the line 32 cm?”", "“The line is ___ mm long.”",
          "Hold your fingers 32 mm apart. " + A("millimeter", "centimeter"), "Show a 32 cm book next to the line.",
          "Circling 32 cm. Response: “32 cm is longer than a ruler. Count the small marks.”", [RL(3.2, 4), ML(40, 32)],
          tell="“Think: is the line longer than a ruler?”", reveals="Knows the small marks are mm."),
        P("In this problem we draw a line 45 mm long.", "★★★ 45 mm is 4 cm and 5 small marks.", ["Put the pencil on the dot.", "Find 4 cm. Count on 5 marks.", "Mark it. Join the dot and the mark."],
          "“40 mm is 4 cm. Then 5 more marks.”", "“My line is 45 mm long.”",
          "Say “40 and 5 more” as you draw. " + A("line", "mark"), "Hold the ruler still. Use a real ruler.",
          "Stopping at 5 cm. Response: “45 mm is 4 cm and 5 small marks.”", [RL(4.5, 5), ML(50, 45)],
          tell="“Find 4 cm first. Then count 5 small marks.”", reveals="Draws a length in mm."),
        P("In this problem we compare 70 mm and 7 cm.", "★★★ 7 cm = 70 mm: they are equal.", ["Write 7 cm in mm: 70 mm.", "Compare 70 mm and 70 mm.", "Circle =."],
          "“Make both the same unit first.”", "“70 mm is equal to 7 cm.”",
          "Point to each unit. " + A("equal", "compare"), "Draw both lines on a ruler.",
          "Circling &gt; because 70 is bigger than 7. Response: “Make them the same unit. 7 cm is 70 mm.”", [CMP("70 mm", "7 cm", "="), CV(7)],
          tell="“Look at the units. Write 7 cm in mm first.”", reveals="Knows the same length can be written in mm or cm."),
    ],
    "exit": [
        P("In this problem we write how many mm are in 1 cm.", "1 cm = 10 mm.", ["Picture 1 cm on the ruler.", "Count the small spaces: 10.", "Write 10."],
          "“How many mm in 1 cm?”", "“There are ___ mm in 1 cm.”",
          "Read the prompt aloud once. " + A("millimeter", "centimeter"), "Allow a real ruler.",
          "Writing 100. Response: “Count the small spaces in 1 cm.”", [CV(1)],
          reveals="Knows the core fact 1 cm = 10 mm."),
        P("In this problem we measure a line in mm.", "50, then 7 more marks: 57.", ["Count in 10s to 50.", "Count on 7 small marks.", "Write 57 mm."],
          "“Count in 10s, then count on.”", "“The line is ___ mm long.”",
          "Read the prompt aloud once. " + A("millimeter", "line"), "Allow a real ruler.",
          "Writing 6 or 60 (rounding). Response: “Count the small marks after 50.”", [RL(5.7, 8)],
          reveals="Reads a part-centimeter length in mm."),
    ],
})
