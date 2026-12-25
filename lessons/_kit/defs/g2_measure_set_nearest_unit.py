"""G2 · Measure lengths of a set of objects to the nearest whole unit. Custom CCSS lesson #16 (2.MD.D.9).
No White Rose step. Sources: the CCSS standard (generate measurement data by measuring several objects to the nearest
whole unit), its EE M.EE.2.MD.9 ("Create physical bar graphs from sorted objects (e.g., line up different colored toy
cars)."), MW4K "Length · 02 Measuring Objects with a Ruler Customary Units", "Length · 01 Measuring Objects with a Ruler
Metric Units" and "Length · 04 Measuring the Length of Bars in Customary Units" (ideas only, all redrawn).
Pictures: objects whose end falls between two marks, red dashed lines to the ruler; sets of objects A, B, C over one
ruler."""
from lessons import BOX, SBOX, choices, _gd, coins_svg
from defs._cc_b2 import (measure, measure_set, objects_row, nl_arrow, poly, frame, finish, sheet_guide, warm_guide)

NL = lambda a, b, marks=(): {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": list(marks)}
SET3 = lambda u: frame(f'A: {SBOX} {u}&nbsp;&nbsp; B: {SBOX} {u}&nbsp;&nbsp; C: {SBOX} {u}')

L = dict(
    id="G2_Measure_set_of_objects_nearest_unit", warm_h=30, check_h=46,
    tools=["numberline", "cube", "grid", "counters"],
    grade="Grade 2",
    title="Measure lengths of a set of objects to the nearest whole unit",
    ican="I can measure objects to the nearest inch or centimeter.",
    ccss="2.MD.D.9",
    wrm="Custom CCSS lesson · #16",
    student_intro="In this lesson we will measure objects to the nearest inch or centimeter.",
    warm4=[
        dict(q=f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 5], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="30 dirhams", slide="Count the money: 10 dh, 10 dh, 5 dh, 5 dh. ___ dirhams", strand="Money", when="last term"),
        dict(q=f'A pentagon has {SBOX} sides.', a="5", slide="A pentagon has ___ sides.", strand="Shapes", when="last term"),
        dict(q=f'<p class="big">5 × 6 = {SBOX}</p>', a="30", slide="5 × 6 = ___", strand="Multiply", when="last month", calc=True),
        dict(q=f'<p class="big">52 − 28 = {SBOX}</p>', a="24", slide="52 − 28 = ___", strand="Add and subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Find the length.<div class="vis">{measure("pencil", 4, "in", n=5, word=False)}</div><p class="big">{SBOX} in</p>', a="4 inches", slide="How long is the pencil? ___ inches"),
        dict(q=f'Circle the closer number.<div class="vis">{nl_arrow(3, 5, 1, 3.2, unit=80)}</div>{choices(["3", "4"])}', a="3", slide="The arrow is between 3 and 4. Which is closer?"),
        dict(q=f'Circle the longer length.{choices(["5 inches", "8 inches"])}', a="8 inches", slide="Which is longer: 5 inches or 8 inches?"),
    ],
    intro=dict(
        vocab=[("nearest", "the closest whole number"), ("about", "close to the number, not exact"), ("length", "how long something is")],
        svg=measure("pencil", 5.2, "in", n=7),
        rule="Start at 0. Look at the end. Find the closest whole number. It is about that many units.",
        stem="The end is between ___ and ___. It is closer to ___. It is about ___ inches.",
    ),
    ido=[
        dict(prompt="Find the length of the pencil to the nearest inch.", svg=measure("pencil", 5.2, "in", n=7),
             work=frame(f'{BOX} inches'), a="about 5 inches"),
        dict(prompt="Find the length of the crayon to the nearest centimeter.", svg=measure("crayon", 7.8, "cm", n=10),
             work=frame(f'{BOX} cm'), a="about 8 cm"),
        dict(prompt="Find the length of each object to the nearest inch.", wide=True,
             svg=measure_set([("A", "pencil", 3.1), ("B", "straw", 5.8), ("C", "crayon", 2.2)], "in", n=7),
             work=SET3("in"), a="A: 3 in · B: 6 in · C: 2 in"),
    ],
    wedo=[
        dict(prompt="Find the length of the marker to the nearest inch.", svg=measure("marker", 4.8, "in", n=6),
             work=frame(f'{BOX} inches'), a="about 5 inches"),
        dict(prompt="Find the length of the ribbon to the nearest centimeter.", svg=measure("ribbon", 9.2, "cm", n=11),
             work=frame(f'{BOX} cm'), a="about 9 cm"),
        dict(prompt="Find the length of each object to the nearest centimeter.",
             svg=measure_set([("A", "eraser", 4.1), ("B", "glue", 6.9), ("C", "stick", 8.2)], "cm", n=10),
             work=SET3("cm"), a="A: 4 cm · B: 7 cm · C: 8 cm"),
        dict(prompt="Yusuf says the pencil is about 6 inches. Is Yusuf right? Circle.", svg=measure("pencil", 5.3, "in", n=7),
             work=choices(["Yes", "No"]), a="No: the end is closer to 5, so it is about 5 inches."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the crayon to the nearest inch.", svg=measure("crayon", 3.1, "in", n=5),
             work=frame(f'{BOX} inches'), a="about 3 inches"),
        dict(stars=1, prompt="Find the length of the stick to the nearest centimeter.", svg=measure("stick", 6.2, "cm", n=8),
             work=frame(f'{BOX} cm'), a="about 6 cm"),
        dict(stars=1, prompt="Find the length of the straw to the nearest inch.", svg=measure("straw", 4.9, "in", n=6),
             work=frame(f'{BOX} inches'), a="about 5 inches"),
        dict(stars=2, prompt="Find the length of each object to the nearest inch.",
             svg=measure_set([("A", "crayon", 2.8), ("B", "pencil", 5.1), ("C", "ribbon", 4.2)], "in", n=6),
             work=SET3("in"), a="A: 3 in · B: 5 in · C: 4 in"),
        dict(stars=2, prompt="Find the length of the glue stick to the nearest centimeter.", svg=measure("glue", 7.2, "cm", n=9),
             work=frame(f'{BOX} cm'), a="about 7 cm"),
        dict(stars=2, prompt="Find the length of each object to the nearest centimeter.",
             svg=measure_set([("A", "eraser", 3.2), ("B", "marker", 9.1), ("C", "straw", 6.8)], "cm", n=10),
             work=SET3("cm"), a="A: 3 cm · B: 9 cm · C: 7 cm"),
        dict(stars=3, prompt="The pencil starts at 2. Find its length to the nearest inch.", svg=measure("pencil", 4.1, "in", n=7, start=2),
             work=frame(f'{BOX} inches'), a="about 4 inches (from 2 to about 6)"),
        dict(stars=3, prompt="1. Find each length to the nearest inch. 2. Circle the longest.",
             svg=measure_set([("A", "straw", 4.2), ("B", "crayon", 3.9), ("C", "pencil", 4.8)], "in", n=6),
             work=SET3("in") + choices(["A", "B", "C"]), a="A: 4 in · B: 4 in · C: 5 in · C is the longest"),
    ],
    exit=[
        dict(prompt="Find the length of the ribbon to the nearest inch.", svg=measure("ribbon", 6.2, "in", n=8),
             work=frame(f'{BOX} inches'), a="about 6 inches"),
        dict(prompt="Find the length of the crayon to the nearest centimeter.", svg=measure("crayon", 8.8, "cm", n=11),
             work=frame(f'{BOX} cm'), a="about 9 cm"),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 2.MD.D.9"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Measure each object from 0 and write the closest whole number: “It is closer to ___. It is about ___ inches.”</p>
<div class="dnm"><b>Do not miss:</b> start at 0; the end is often between two marks; choose the closer mark and say “about”. Measure every object in a set the same way.</div>
<h4>Key model</h4><p>One object over a ruler with red dashed lines from its ends; a set of objects A, B, C lined up at 0 over one ruler.</p>
<h4>Avoid</h4><p>Halves and fractions of an inch (Grade 3). Ends exactly halfway.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: money, shapes, multiply, subtract 2-digit numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read an inch ruler from 0.</li><li>Which whole number is closer?</li><li>Compare lengths by eye.</li></ul>
<div class="dnm"><b>Gate:</b> if “closer” is not secure, practice on a number line with an arrow first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>nearest</b> = the closest whole number</li><li><b>about</b> = close to the number, not exact</li><li><b>length</b> = how long something is</li></ul>
<h4>Teacher words</h4><ul><li>“Where does it start? Where does it end?”</li><li>“The end is between ___ and ___. Which is closer?”</li></ul>
<h4>Routine</h4><p>Start at 0, follow the red line, say the two marks, pick the closer one, say “about”. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One pencil in inches: about 5.</li><li>One crayon in centimeters: about 8.</li><li>A set of 3 objects over one ruler.</li></ol>
<h4>Watch for</h4><ul><li><b>Always rounds down</b> (writes the mark before the end): “Which mark is closer, not which mark is before?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A follows the red line, B says “between ___ and ___, closer to ___”.</p>
<h4>Watch for</h4><ul><li><b>Mixing up the objects in a set</b>: “Use the letter. Follow that object's red line.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Real rulers and objects on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one object to the nearest unit and one set. Leave the ★★★ start-at-2 problem for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Ribbon: about 6 inches. Shows: rounds to the closer mark.</li><li>Crayon: about 9 cm. Shows: rounds up when the end is past halfway.</li></ul>
<h4>Show call</h4><p>Show a crayon ending just before 7 cm. “About 6 or about 7? How do you know?”</p>""",
    "Sheet": sheet_guide("“The end is between ___ and ___.” “It is closer to ___.” “It is about ___ inches.”", "Inch and centimeter rulers, real pencils, crayons and straws."),
}
L["warm_guide"] = warm_guide(["money", "shapes", "multiply", "subtract 2-digit numbers"], "Give play coins for box 1, a shape card for box 2 and base ten for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will measure objects to the nearest inch or centimeter.",
    point="The end is between two marks: write the closer whole number and say “about”.",
    ell="Pre-teach nearest, about, length. Gesture “close” with hands. Frame: “It is about ___ inches.”",
    student="“It is closer to ___. It is about ___ inches.” Choral, partner, alone.",
    tier2="EE access (M.EE.2.MD.9): line up real objects from one start line and sort them shortest to longest before measuring.",
    watch="Students who read the mark before the end every time. Response: “Which mark is closer?”")

finish(L, {
    "prereq": [
        dict(intro="We find the length of the pencil.", point="Start at 0: the ruler counts units from 0, so the end number is the length.",
             steps=["Find 0.", "Follow the red line at the tip.", "Read 4."],
             ell="Frame: “It is ___ inches.”", tier2="Count the inch spaces: 1, 2, 3, 4.",
             watch="Reading 5 (the last number). Response: “Read the number at the red line.”", tools=[NL(0, 5, [4])],
             stuck="Gate: practice “start at 0” with a real ruler."),
        dict(intro="We find the closer number.", point="The arrow is a short way past 3 and a long way from 4, so 3 is the closer whole number.",
             steps=["Find the two numbers: 3 and 4.", "Look where the arrow is.", "It is very close to 3."],
             ell="Gesture “close” and “far”. Frame: “The arrow is closer to ___.”", tier2="Forced choice: point to 3, then 4. “Which is near the arrow?”",
             watch="Circling 4 because it is the next number. Response: “Is the arrow near 3 or near 4?”", tools=[NL(3, 4)]),
        dict(intro="We find the longer length.", point="Same unit: the bigger number is longer.",
             steps=["Both are in inches.", "8 is more than 5.", "Circle 8 inches."],
             ell="Frame: “___ inches is longer.”", tier2="Show 5 and 8 on a ruler.",
             watch="Circling 5 inches. Response: “Which number is bigger? Same unit, so that one is longer.”", tools=[NL(0, 8, [5, 8])]),
    ],
    "ido": [
        dict(intro="We find the length of the pencil to the nearest inch.", point="The end is between 5 and 6, closer to 5: about 5 inches.",
             steps=["Start at 0.", "Follow the red line: between 5 and 6.", "Closer to 5.", "Write about 5 inches."],
             say="“Between which two marks? Which is closer?”", student="“It is closer to 5. It is about 5 inches.”",
             ell="Point to “about”. Frame: “It is about ___ inches.”", tier2="Put two fingers on 5 and 6. Which finger is near the line?",
             watch="Writing 6 (the mark after the end). Response: “Which mark is closer to the red line?”", tools=[NL(0, 7, [5])]),
        dict(intro="We find the length of the crayon to the nearest centimeter.", point="Between 7 and 8, closer to 8: about 8 cm.",
             steps=["Start at 0.", "Find the red line: between 7 and 8.", "Closer to 8.", "Write about 8 cm."],
             say="“Is it nearer 7 or 8?”", student="“It is closer to 8. It is about 8 centimeters.”",
             ell="Frame: “It is about ___ centimeters.”", tier2="Forced choice: “7 or 8?”",
             watch="Writing 7 (always the mark before). Response: “Closer, not before.”", tools=[NL(0, 10, [8])]),
        dict(intro="We measure a set of 3 objects on one ruler.", point="Each object starts at 0; follow its own red line.",
             steps=["Find object A.", "Follow its red line down.", "Write the closer number.", "Do B, then C."],
             say="“A ends between 3 and 4. Closer to 3.”", student="“A is about 3 inches.”",
             ell="Point to each letter. Frame: “___ is about ___ inches.”", tier2="Cover B and C. Do one object at a time.",
             watch="Reading another object's line. Response: “Put your finger on A. Follow that line down.”", tools=[NL(0, 7, [3, 6, 2])]),
    ],
    "wedo": [
        dict(intro="We find the length of the marker to the nearest inch.", point="Between 4 and 5, past the middle, so it is closer to 5: about 5 inches.",
             steps=["Start at 0.", "Follow the red line.", "Pick the closer mark: 5."],
             ell="Partners: A points, B says “closer to ___”.", tier2="Real marker on a real ruler.",
             watch="Writing 4. Response: “Is the line nearer 4 or 5?”", tools=[NL(0, 6, [5])]),
        dict(intro="We find the length of the ribbon to the nearest centimeter.", point="Between 9 and 10, before the middle, so it is closer to 9: about 9 cm.",
             steps=["Start at 0.", "Follow the red line.", "Pick the closer mark: 9."],
             ell="Frame: “It is about ___ centimeters.”", tier2="Forced choice: “9 or 10?”",
             watch="Writing 10. Response: “Look closely: just past 9.”", tools=[NL(0, 11, [9])]),
        dict(intro="We measure a set of 3 objects in centimeters.", point="One ruler, one red line for each object.",
             steps=["A: closer to 4.", "B: closer to 7.", "C: closer to 8."],
             ell="Partners take turns: “___ is about ___ centimeters.”", tier2="Cover two rows with paper.",
             watch="Writing 6 for B (the mark before). Response: “Closer, not before.”", tools=[NL(0, 10, [4, 7, 8])]),
        dict(intro="We check Yusuf's answer.", point="The end is closer to 5, so Yusuf is not right.",
             steps=["Follow the red line: between 5 and 6.", "Closer to 5.", "Circle No."],
             say="“Yusuf says 6. Do you agree?”", student="“No. It is closer to 5.”",
             ell="Frame: “I agree / I do not agree because ___.”", tier2="Forced choice: point to 5 and 6.",
             watch="Agreeing because the end is past 5. Response: “Past 5, but is it closer to 5 or 6?”"),
    ],
    "youdo": [
        dict(intro="Find the length of the crayon to the nearest inch.", point="The end is just past 3, before the middle, so it is closer to 3: about 3 inches.",
             steps=["1. Start at 0.", "2. Follow the red line.", "3. Write the closer number."],
             tell="“Is the end nearer 3 or 4?”", ell="Frame: “It is about ___ inches.”",
             tier2="Real ruler beside the picture.", watch="Writing 4. Response: “Closer, not after.”", tools=[NL(0, 5, [3])]),
        dict(intro="Find the length of the stick to the nearest centimeter.", point="The end is just past 6, before the middle, so it is closer to 6: about 6 cm.",
             steps=["1. Start at 0.", "2. Follow the red line.", "3. Write the closer number."],
             tell="“Look at the end, not the middle.”", ell="Frame: “It is about ___ centimeters.”",
             tier2="Forced choice: “6 or 7?”", watch="Writing 7. Response: “Is it nearer 6 or 7?”", tools=[NL(0, 8, [6])]),
        dict(intro="Find the length of the straw to the nearest inch.", point="The end is just before 5, past the middle, so it is closer to 5: about 5 inches.",
             steps=["1. Start at 0.", "2. Follow the red line.", "3. Write the closer number."],
             tell="“Just before a mark still counts. Which is closer?”", ell="Frame: “It is about ___ inches.”",
             tier2="Put fingers on 4 and 5.", watch="Writing 4 (the mark before). Response: “Closer, not before.”", tools=[NL(0, 6, [5])]),
        dict(intro="Find the length of each object to the nearest inch.", point="Each object starts at 0, so read each end and round to the closer mark: A 3, B 5, C 4.",
             steps=["1. Find A.", "2. Follow its red line.", "3. Write the closer number.", "4. Do B, then C."],
             tell="“Use one red line at a time.”", ell="Frame: “___ is about ___ inches.”",
             tier2="Cover two rows. Do one row at a time.", watch="Writing 2 for A. Response: “A is almost at 3. Which is closer?”", tools=[NL(0, 6, [3, 5, 4])]),
        dict(intro="Find the length of the glue stick to the nearest centimeter.", point="The end is just past 7, before the middle, so it is closer to 7: about 7 cm.",
             steps=["1. Start at 0.", "2. Follow the red line.", "3. Write the closer number."],
             tell="“Look at the end of the cap.”", ell="Frame: “It is about ___ centimeters.”",
             tier2="Forced choice: “7 or 8?”", watch="Writing 8. Response: “Is it nearer 7 or 8?”", tools=[NL(0, 9, [7])]),
        dict(intro="Find the length of each object to the nearest centimeter.", point="Each object starts at 0, so read each end and round to the closer mark: A 3, B 9, C 7.",
             steps=["1. Find A.", "2. Follow its red line.", "3. Write the closer number.", "4. Do B, then C."],
             tell="“Each object has its own red line.”", ell="Frame: “___ is about ___ centimeters.”",
             tier2="Cover two rows.", watch="Writing 6 for C. Response: “C is almost at 7. Which is closer?”", tools=[NL(0, 10, [3, 9, 7])]),
        dict(intro="The pencil starts at 2. Find its length.", point="From 2 to about 6 is 4 inches.",
             steps=["1. Find the start: 2.", "2. Find the end: about 6.", "3. Count the inch spaces: 4."],
             tell="“It does not start at 0. Count the spaces.”", ell="Frame: “It starts at ___. It ends at about ___. It is about ___ inches.”",
             tier2="Jump a finger from 2: 1, 2, 3, 4.", watch="Writing 6 (the end number). Response: “Start at 2. Count the jumps.”",
             tools=[{"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "jumps": [[2, 3, ""], [3, 4, ""], [4, 5, ""], [5, 6, ""]]}],
             reveals="Measures when the object does not start at 0."),
        dict(intro="Find each length. Then circle the longest.", point="Round each end to the closer mark: A 4, B 4, C 5. 5 is the biggest, so C is the longest.",
             steps=["1. Find each length.", "2. Compare the numbers.", "3. Circle the longest."],
             tell="“B is almost 4. A is just past 4.”", ell="Frame: “___ is the longest. It is about ___ inches.”",
             tier2="Cover two rows. Do one row at a time.", watch="Writing B as 3. Response: “B is almost 4. Which is closer?”",
             tools=[NL(0, 6, [4, 5])], reveals="Measures a set and compares the data."),
    ],
    "exit": [
        dict(intro="Find the length of the ribbon to the nearest inch.", point="The end is just past 6, before the middle, so it is closer to 6: about 6 inches.",
             ell="Read aloud. Frame: “It is about ___ inches.”", tier2="Allow a real ruler.",
             watch="Writing 7. Response: “Is the red line nearer 6 or 7?”", reveals="Rounds to the closer mark.", tools=[NL(0, 8, [6])]),
        dict(intro="Find the length of the crayon to the nearest centimeter.", point="The end is past the middle of 8 and 9, so it is closer to 9: about 9 cm.",
             ell="Frame: “It is about ___ centimeters.”", tier2="Forced choice: “8 or 9?”",
             watch="Writing 8. Response: “Closer, not before.”", reveals="Rounds up when the end is past halfway.", tools=[NL(0, 11, [9])]),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, RUL, NL, EQ, ARR, COL, BUN, MONEY, SH2

_U = {"in": ("inch", "inches", 12), "cm": ("cm", "cm", 15)}


def _near(v, u, obj="pencil", start=0):
    one, many, ln = _U[u]
    end = start + v
    lo, hi = int(end), int(end) + 1
    near = round(end)
    return S([f"Lay a real {obj} on a ruler. One end on {start}.", f"The end is between {lo} and {hi}.", f"Which mark is closer? {near}." +
              (f" From {start} to {near} is {near - start} {many}." if start else "")],
             [f"Draw a line from {lo} to {hi}. Mark the half way point.", f"The end is on the {near} side of half way: about {near - start} {many}."],
             "“Find the 2 marks. Which one is the end closer to?”", [RUL(round(end * 4) / 4 if u == "in" else end, start=start, unit=u, length=ln, obj=obj),
                                                                     NL(lo, hi, 1, marks=[near])])


def _set(items, u):
    one, many, ln = _U[u]
    ns = [round(v) for _, v in items]
    names = ", ".join(f"{k}: about {n}" for (k, _), n in zip(items, ns))
    return S(["Measure one object at a time. One end on 0.", "Find the 2 marks around its end. Pick the closer one.", names + f" {many}."],
             ["Draw each end between 2 marks.", "Circle the closer mark for each one."], "“One object at a time. Which mark is closer?”",
             [RUL(round(items[0][1] * 4) / 4 if u == "in" else items[0][1], unit=u, length=ln), NL(0, max(ns) + 1, 1, marks=ns)])


sup(L, {
    "prereq": [
        S(["Lay a pencil on a ruler. One end on 0.", "Count the inch spaces: 4."], ["Draw a ruler line. Shade 4 spaces from 0."],
          "“Start at 0. Count the spaces.”", [RUL(4, unit="in", length=6, obj="pencil"), NL(0, 5, marks=[4])]),
        S(["Put a counter on the arrow on a number line from 3 to 4.", "Slide it to the nearest whole number: 3."],
          ["Draw 3 and 4 with a half way mark.", "The arrow is before half way: 3."], "“Before half way: go back. After half way: go on.”", [NL(3, 4, 1, marks=[3])]),
        S(["Cut strips of 5 inches and 8 inches.", "Line up the ends: 8 inches sticks out."], ["Draw 2 bars from the same start.", "The longer bar is 8."],
          "“Line up the ends. The longer one sticks out.”", [NL(0, 8, marks=[5, 8]), RUL(8, unit="in", length=10)]),
    ],
    "ido": [_near(5.2, "in"), _near(7.8, "cm", "crayon"), _set([("A", 3.1), ("B", 5.8), ("C", 2.2)], "in")],
    "wedo": [
        _near(4.8, "in", "marker"), _near(9.2, "cm", "ribbon"), _set([("A", 4.1), ("B", 6.9), ("C", 8.2)], "cm"),
        S(["Lay a pencil on a ruler. The end is between 5 and 6.", "It is just past 5: closer to 5."], ["Draw 5 and 6 with a half way mark.", "The end is before half way: about 5."],
          "“Is the end closer to 5 or to 6?”", [RUL(5.25, unit="in", length=7, obj="pencil"), NL(5, 6, 1, marks=[5])]),
    ],
    "youdo": [
        _near(3.1, "in", "crayon"), _near(6.2, "cm", "stick"), _near(4.9, "in", "straw"),
        _set([("A", 2.8), ("B", 5.1), ("C", 4.2)], "in"), _near(7.2, "cm", "stick"),
        _set([("A", 3.2), ("B", 9.1), ("C", 6.8)], "cm"), _near(4.1, "in", "pencil", start=2),
        S(["Measure A, B and C one at a time: about 4, 4 and 5 inches.", "Lay them side by side: C sticks out."], ["Draw 3 bars from the same start.", "Write about 4, 4, 5. Circle C."],
          "“Measure each one. The biggest number is the longest.”", [RUL(4.75, unit="in", length=6), NL(0, 6, 1, marks=[4, 5])]),
    ],
    "exit": [_near(6.2, "in", "ribbon"), _near(8.8, "cm", "crayon")],
})

warm(L, [
    W("In this box we count the money.", ["Start with the 10s: 10, 20.", "Count on the 5s: 25, 30.", "Write 30 dirhams."],
      "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
      "Writing 4 (the number of coins). Response: “Read the value on each coin.”", [MONEY(coins=[10, 10, 5, 5])],
      S(["Lay out 10 dh, 10 dh, 5 dh, 5 dh.", "Count on as you touch: 10, 20, 25, 30."], ["Draw the 4 coins. Jump on a number line: 10, 20, 25, 30."],
        "“Big coins first. Count on.”", [MONEY(coins=[10, 10, 5, 5]), NL(0, 30, 5, marks=[10, 20, 25, 30])])),
    W("In this box we count the sides of a pentagon.", ["Put a dot on one side.", "Count each side once, round the shape.", "Stop at the dot: 5."],
      "A pentagon has 5 straight sides.", "Frame: “A pentagon has ___ sides.”", "Trace each side of a pentagon card with a finger.",
      "Counting a side twice. Response: “Mark where you start.”", [SH2(["pentagon"])],
      S(["Make a pentagon with 5 straws.", "Count the straws: 5 sides."], ["Draw a pentagon. Check off each side as you count."],
        "“5 sides: a pentagon.”", [SH2(["pentagon"])])),
    W("In this box we find 5 × 6.", ["6 groups of 5.", "Count in 5s 6 times: 5, 10, 15, 20, 25, 30.", "Write 30."],
      "5 × 6 is 6 equal groups of 5, so we count in 5s.", "Frame: “6 groups of 5 is ___.”", "Count in 5s on fingers, one hand at a time.",
      "Writing 11 (5 + 6). Response: “× means groups. Count in 5s 6 times.”", [EQ(6, 5), ARR(6, 5)],
      S(["Make 6 groups of 5 counters.", "Count in 5s: 5, 10 ... 30."], ["Draw 6 rows of 5 dots. Write 5, 10 ... 30."],
        "“6 fives is 30.”", [EQ(6, 5), ARR(6, 5)])),
    W("In this box we subtract 28 from 52.", ["Ones: 2 take 8? Not enough.", "Exchange 1 ten: 12 − 8 = 4.", "Tens: 4 − 2 = 2. Write 24."],
      "When there are not enough ones, exchange 1 ten for 10 ones.", "Frame: “I exchange 1 ten for 10 ones.”", "Build 52 with base 10.",
      "Writing 36 (8 − 2). Response: “We take 8 from 2: not enough. Exchange.”", [COL("-", 52, 28)],
      S(["Build 52 with 5 rods and 2 cubes.", "Swap 1 rod for 10 cubes. Take away 2 rods and 8 cubes.", "Count what is left: 24."],
        ["Draw 5 sticks and 2 dots.", "Cross out 1 stick, draw 10 dots. Cross out 2 sticks and 8 dots."], "“Not enough ones: exchange a ten.”",
        [BUN(52), COL("-", 52, 28)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The ruler first, then the number line (nearest whole unit), then units laid end to end.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "coins", "coins": [10, 10, 5, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [10, 20, 25, 30]}],
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
        [{"k": "column", "op": "-", "a": 52, "b": 28}, {"k": "bundles", "tens": 5, "ones": 2}, {"k": "base10", "a": 52, "b": 28, "op": "-"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [4]}, {"k": "estimateline", "from": 0, "to": 5, "n": 4, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 1, "labels": "all", "marks": []}, {"k": "estimateline", "from": 3, "to": 4, "n": 3, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "in", "length": 10, "start": 0, "end": 8, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [5, 8]}, {"k": "estimateline", "from": 0, "to": 8, "n": 5, "half": True, "ticks": "none"}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 5.25, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [5]}, {"k": "estimateline", "from": 0, "to": 7, "n": 5, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7.8, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [8]}, {"k": "estimateline", "from": 0, "to": 10, "n": 8, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 3.0, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [3, 6, 2]}, {"k": "estimateline", "from": 0, "to": 7, "n": 3, "half": True, "ticks": "none"}],
    ],
    "wedo": [
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 4.75, "object": "marker"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [5]}, {"k": "estimateline", "from": 0, "to": 6, "n": 5, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9.2, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "all", "marks": [9]}, {"k": "estimateline", "from": 0, "to": 11, "n": 9, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 4.1, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4, 7, 8]}, {"k": "estimateline", "from": 0, "to": 10, "n": 4, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "in", "length": 7, "start": 0, "end": 5.25, "object": "pencil"}, {"k": "numberline", "from": 5, "to": 6, "step": 1, "labels": "all", "marks": [5]}, {"k": "estimateline", "from": 5, "to": 6, "n": 5, "half": True, "ticks": "none"}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 3.0, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [3]}, {"k": "estimateline", "from": 0, "to": 5, "n": 3, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6.2, "object": "stick"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [6]}, {"k": "estimateline", "from": 0, "to": 8, "n": 6, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 5.0, "object": "straw"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [5]}, {"k": "estimateline", "from": 0, "to": 6, "n": 5, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 2.75, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [3, 5, 4]}, {"k": "estimateline", "from": 0, "to": 6, "n": 3, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7.2, "object": "stick"}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": "all", "marks": [7]}, {"k": "estimateline", "from": 0, "to": 9, "n": 7, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 3.2, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [3, 9, 7]}, {"k": "estimateline", "from": 0, "to": 10, "n": 3, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "in", "length": 12, "start": 2, "end": 6.0, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "jumps": [[2, 3, ""], [3, 4, ""], [4, 5, ""], [5, 6, ""]]}, {"k": "estimateline", "from": 6, "to": 7, "n": 6, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4.75, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [4, 5]}, {"k": "estimateline", "from": 0, "to": 6, "n": 4, "half": True, "ticks": "none"}],
    ],
    "exit": [
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 6.25, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [6]}, {"k": "estimateline", "from": 0, "to": 8, "n": 6, "half": True, "ticks": "none"}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8.8, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "all", "marks": [9]}, {"k": "estimateline", "from": 0, "to": 11, "n": 9, "half": True, "ticks": "none"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "coins", "coins": [10, 10, 5, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [10, 20, 25, 30]}),
        ({"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}, {"k": "dots"}),
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
        ([{"k": "base10", "a": 52, "b": 28, "op": "-"}, {"k": "pvchart", "digits": 52}], {"k": "bundles", "tens": 5, "ones": 2}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [4]}),
        ({"k": "numberline", "from": 3, "to": 4, "step": 1, "labels": "all", "marks": []}, [{"k": "estimateline", "from": 3, "to": 4, "n": 3, "half": True, "ticks": "none"}, {"k": "numberline", "from": 3, "to": 4, "step": 1, "labels": "all", "marks": []}]),
        ({"k": "ruler", "unit": "in", "length": 10, "start": 0, "end": 8, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [5, 8]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 5.25, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7.8, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [8]}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 3.0, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [3, 6, 2]}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 4.75, "object": "marker"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9.2, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "all", "marks": [9]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 4.1, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": "all", "marks": [4, 7, 8]}),
        ({"k": "ruler", "unit": "in", "length": 7, "start": 0, "end": 5.25, "object": "pencil"}, {"k": "numberline", "from": 5, "to": 6, "step": 1, "labels": "all", "marks": [5]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 3.0, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [3]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6.2, "object": "stick"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [6]}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 5.0, "object": "straw"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 2.75, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [3, 5, 4]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7.2, "object": "stick"}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": "all", "marks": [7]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 3.2, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [3, 9, 7]}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 2, "end": 6.0, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "jumps": [[2, 3, ""], [3, 4, ""], [4, 5, ""], [5, 6, ""]]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4.75, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [4, 5]}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 6.25, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [6]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8.8, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "all", "marks": [9]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['20 dirhams', '30 dirhams', '40 dirhams'], answer='30 dirhams', correct_when='Points to or taps 30 dirhams: 30 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 6 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': '?', 'answer': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 52 − 28 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'bundles', 'tens': 5, 'ones': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches (fingers or the 4 card): 4 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 4, 'object': 'pencil'}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'numberline', 'from': 3, 'to': 4, 'step': 1, 'labels': 'all', 'marks': []}),
        dict(mode='hold_up', card='word', prompt='Show the card: 5 inches or 8 inches?', choices=['5 inches', '8 inches'], answer='8 inches', correct_when='Shows 8 inches: 8 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 10, 'start': 0, 'end': 8, 'object': 'ribbon'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 inches (fingers or the 5 card): 5 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 5.25, 'object': 'pencil'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 cm (fingers or the 8 card): 8 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 7.8, 'object': 'crayon'}),
        dict(mode='point', prompt='Point to the length of each object to the nearest inch.', correct_when='Points to A: 3 in · B: 6 in · C: 2 in', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 3.0, 'object': 'ribbon'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 inches (fingers or the 5 card): 5 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 4.75, 'object': 'marker'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 cm (fingers or the 9 card): 9 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 9.2, 'object': 'ribbon'}),
        dict(mode='point', prompt='Point to the length of each object to the nearest centimeter.', correct_when='Points to A: 4 cm · B: 7 cm · C: 8 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 4.1, 'object': 'ribbon'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Yusuf right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: the end is closer to 5, so it is about 5 inches.', tool={'k': 'ruler', 'unit': 'in', 'length': 7, 'start': 0, 'end': 5.25, 'object': 'pencil'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 inches (fingers or the 3 card): 3 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 3.0, 'object': 'crayon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 cm (fingers or the 6 card): 6 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 6.2, 'object': 'stick'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 inches (fingers or the 5 card): 5 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 5.0, 'object': 'straw'}),
        dict(mode='point', prompt='Point to the length of each object to the nearest inch.', correct_when='Points to A: 3 in · B: 5 in · C: 4 in', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 2.75, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 cm (fingers or the 7 card): 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 7.2, 'object': 'stick'}),
        dict(mode='point', prompt='Point to the length of each object to the nearest centimeter.', correct_when='Points to A: 3 cm · B: 9 cm · C: 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 3.2, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches (fingers or the 4 card): 4 inches (from 2 to about 6)', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 2, 'end': 6.0, 'object': 'pencil'}),
        dict(mode='point', prompt='Point to the longest.', correct_when='Points to A: 4 in · B: 4 in · C: 5 in · C is the longest', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 4.75, 'object': 'ribbon'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 inches (fingers or the 6 card): 6 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 6.25, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 cm (fingers or the 9 card): 9 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 8.8, 'object': 'crayon'}),
    ],
})
