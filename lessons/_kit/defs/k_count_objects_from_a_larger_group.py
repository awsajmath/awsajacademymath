"""Kindergarten · Count objects from a larger group.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 3 teaching slides, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Count out a given number of objects from a bigger group: touch each one once, stop at the
number, and the last number said is how many. Count only the red cubes in a mixed row; circle 3 cars from 8; how many
are not circled. Test format added (CCSS K Counting & Cardinality test Q3): count a picture set and WRITE the numeral.
Pictures are our own (mixed cube rows, cars, balls, apples, frogs, a ten frame with 2 colors). Year build yb77."""
from defs._k_w09 import trk
from defs._yb77 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, choices, group, mixcubes, ten_mix,
                        RED, YEL, BLU, GRN)


def row(kind, n, s=70, per=None, gap=14):
    """n pictures in one row (or rows of `per`) to count or circle from."""
    return nc(group(kind, n, s=s, per=per or n, gap=gap))


R, Y, B, G = RED, YEL, BLU, GRN
LAST = "The last number I said was {B}."

WARM4 = [
    Wm(wq("Count the apples.", row("apple", 4, s=70), "{B}"), "4", "Count the apples.", "Counting", "fluency"),
    Wm(wq("What comes next?", trk([3, 4, 5, None], cell=66, h=62, fs=32)), "6", "3, 4, 5, ___", "Counting", "last week"),
    Wm(wq("Count the dots.", ten_mix(6, R, 0, R, cell=56), "{B}"), "6", "Count the dots on the ten frame.", "Counting", "last week"),
    Wm(wq("What comes next?", trk([7, 8, 9, None], cell=66, h=62, fs=32)), "10", "7, 8, 9, ___", "Counting", "last month"),
]

L = dict(
    id="K_Count_objects_from_a_larger_group", warm_h=30, check_h=48,
    tools=["objects", "counters", "tenframe", "numbertrack"],
    grade="Kindergarten",
    title="Count objects from a larger group",
    ican="I can count out some objects from a bigger group.",
    ccss="K.CC.B.5",
    wrm="WRM Year 1 · Autumn Block 1 · Step 3",
    prereq=[
        dict(q=wq("Count the balls.", row("ball", 5, s=60), "{B}"), a="5", slide="Count the balls."),
        dict(q=wq("What comes after 5?", trk([3, 4, 5, None], cell=64, h=60, fs=30)), a="6", slide="3, 4, 5, ___"),
        dict(q=wq("Count the cubes.", mixcubes([R] * 4, s=58), "{B}"), a="4", slide="Count the cubes."),
    ],
    intro=dict(
        vocab=[("count out", "take that many"), ("group", "all the objects together"), ("left", "still in the group")],
        svg=mixcubes([R, Y, R, R, Y, R, Y], s=62),
        rule="Count only the red cubes. Touch each red cube once. The last number you say is how many: 4 red cubes.",
        stem="I need to count ___. The last number I said was ___, so there are ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count only the red cubes.", svg=mixcubes([R, Y, R, R, Y, R, Y], s=70), work=fr("There are {B} red cubes."), a="4",
             notes="Touch only the red cubes: 1, 2, 3, 4. Skip the yellow ones. The last number is 4."),
        dict(wide=True, prompt="Circle 3 cars.", svg=row("car", 8, s=74, per=8, gap=10), work=fr(LAST), a="3 cars circled; 3",
             notes="Say 1, 2, 3 as you put each car in the ring. Stop at 3. A group of 3, not the 3rd car."),
    ],
    wedo=[
        dict(wide=True, prompt="Count only the yellow cubes.", svg=mixcubes([Y, R, Y, Y, R, R, Y, R, Y], s=62), work=fr("There are {B} yellow cubes."), a="5",
             notes="Touch only the yellow cubes: 1 to 5. The red cubes are not counted."),
        dict(wide=True, prompt="Circle 3 apples. How many apples are not circled?", svg=row("apple", 8, s=70, per=8, gap=10),
             work=fr("{B} are not circled."), a="3 circled; 5 not circled",
             notes="Circle 3: 1, 2, 3. Then count the rest: 1 to 5. 5 are not circled."),
        dict(wide=True, prompt="Tiny must circle 5 frogs. Tiny circles 1 frog. Circle True or False.", svg=row("frog", 7, s=70, per=7, gap=12),
             work=TF, a="False. Circle a group of 5 frogs.",
             notes="“Circle 5” means a group of 5, not the 5th frog. Count 1 to 5 inside the ring."),
        dict(prompt="Count the bears. Write the number.", svg=row("bear", 6, s=62, per=3), work=fr("{B}"), a="6",
             notes="This is a test question. Touch each bear once. The last number is 6. Write 6."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle 4 balls.", svg=row("ball", 7, s=72, per=7, gap=14), work=fr(LAST), a="4 balls circled; 4"),
        dict(stars=1, wide=True, prompt="Count only the red cubes.", svg=mixcubes([R, R, Y, R, Y, R, R, Y], s=64), work=fr("There are {B} red cubes."), a="5"),
        dict(stars=1, prompt="Count the apples. Write the number.", svg=row("apple", 7, s=60, per=4), work=fr("{B}"), a="7"),
        dict(stars=2, prompt="Count only the yellow counters.", svg=ten_mix(6, R, 3, YEL, cell=58), work=fr("{B} yellow"), a="3"),
        dict(stars=2, wide=True, prompt="Circle 6 cars.", svg=row("car", 9, s=68, per=9, gap=8), work=fr(LAST), a="6 cars circled; 6"),
        dict(stars=3, wide=True, prompt="Circle 2 frogs. How many frogs are not circled?", svg=row("frog", 6, s=72, per=6, gap=14),
             work=fr("{B} are not circled."), a="2 circled; 4 not circled"),
        dict(stars=3, wide=True, prompt="Jo must count out 4 cubes. Jo takes all the cubes. Circle True or False.",
             svg=mixcubes([B] * 7, s=62), work=TF + fr("Jo needs {B} cubes."), a="False. Jo needs only 4 cubes."),
    ],
    exit=[
        dict(wide=True, prompt="Circle 5 apples.", svg=row("apple", 7, s=62, per=7, gap=10), work=fr(LAST), a="5 apples circled; 5"),
        dict(wide=True, prompt="Circle 3 balls. How many balls are not circled?", svg=row("ball", 8, s=62, per=8, gap=10),
             work=fr("{B} are not circled."), a="3 circled; 5 not circled"),
    ],
)
L["student_intro"] = "In this lesson we will count out some objects from a bigger group. We stop when we say the number."
finish_warm(L, WARM4, "Touch each apple once; point along a number track; put a counter on each dot; chant 1 to 10.")

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 3 · Count objects from a larger group"
L["guide_url"] = ""
L["guide"] = guide(
    one="We count out a set number from a bigger group: touch each one once, stop at the number, and “The last number I said was ___, so there are ___.”",
    dnm="stop at the number: do not count the whole group. “Circle 3” means a group of 3, not the 3rd one. Keep the counted ones apart from the rest.",
    model="Real cubes and counters slid onto a mat; in pictures, a ring drawn round the counted ones.",
    avoid="Recounting the whole group to answer “how many?”. Letting counted objects mix back into the pile.",
    strands=["counting (fluency)", "counting on (last week)", "ten frame (last week)", "counting to 10 (last month)"],
    checks=["Count 5 balls.", "6 comes after 5.", "Count 4 cubes."],
    gate="if a child recounts the whole group when asked “how many?”, the last-number idea is not secure. Count a set, then ask “how many?” without starting again.",
    vocab=[("count out", "take that many"), ("group", "all the objects together"), ("left", "still in the group")],
    words=["“Count only the red cubes. Touch each one.”", "“What was the last number you said?”", "“Did you need to count them all?”",
           "“How many are left?”"],
    routine="Say the number you need, touch and say each one, stop at the number, ring or move them, say the total.",
    route=["Recap: count all in a small set.", "Count only the red cubes in a mixed row.", "Say the stem: the last number is how many.",
           "Circle 3 cars from 8: a group of 3.", "How many are not circled?", "Partner: count out a number of cubes from 10."],
    ido_watch=["<b>Counts the yellow cubes too:</b> “Touch only the red ones. Skip the yellow.”",
               "<b>Circles only the 3rd car:</b> “Circle a group. Say 1, 2, 3 as you go round them.”"],
    talk="Partner A says a number (up to 6). Partner B counts out that many cubes onto a mat. A checks: “The last number you said was ___.” Swap.",
    wedo_watch=["<b>Says 8 for “not circled”:</b> “Count only the ones outside the ring.”",
                "<b>Agrees with Tiny:</b> “Circle 5 means 5 frogs inside the ring. Count them.”"],
    stuck="Start with 3 from a group of 6. Slide each counted cube onto a mat so it cannot mix back in.",
    indep="Check every child's first ★ problem within 2 minutes. Read each question aloud. Cubes and a counting mat on every table.",
    skip="Protect: count out a number from a group and say how many. Leave “how many are not circled” and Jo (★★★) until counting out is secure.",
    exits=["Circles a group of 5 apples from 7 and says “The last number I said was 5.”", "Circles 3 of 8 balls; 5 are not circled."],
    show="Show a pile of counters. “Count out 4. How do you know you have 4? How many are left?”",
    stems="“I need to count ___.” “The last number I said was ___, so there are ___.” “There are ___ left.”",
    support="Cubes in 2 colors, counters, a counting mat or tray, a ten frame.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: count out, group and left.",
                      point="We touch only the red cubes and say one number for each, so the last number tells how many red cubes there are: 4. The yellow cubes are not part of this count.",
                      ell="Hold up a real group of cubes: “group.” Slide 4 out: “count out.” Point to the rest: “left.” Students echo each word.",
                      student="“I need to count the red cubes. The last number I said was 4, so there are 4.” Choral, partner, alone.",
                      tier2="Real red and yellow cubes in a line. Slide each red cube onto a mat as you count it.",
                      watch="Children who count every cube. Response: “Only the red ones. Touch the red cubes.”")

OB = lambda kind, n: {"k": "objects", "kind": kind, "n": n}
TFR = lambda n: {"k": "tenframe", "count": n}
CT = lambda n: {"k": "counters", "n": n}
NT = lambda a, b: {"k": "numbertrack", "from": a, "to": b}
attach(L, {
    "prereq": [
        N("In this problem we count 5 balls.", "One touch, one number: the last number, 5, is how many.", ["Touch each ball.", "Say 1 to 5.", "Write 5."],
          "Frame: “There are 5 balls.”", "Put a counter on each ball.", "Counting a ball twice. Response: “One touch, one number.”", tools=[OB("ball", 5)]),
        N("In this problem we say the number after 5.", "Numbers go in order: after 5 comes 6.", ["Say 3, 4, 5.", "Say the next number.", "Write 6."],
          "Frame: “After 5 comes 6.”", "Point along a number track.", "Writing 4. Response: “After means the next one.”", tools=[NT(1, 10)]),
        N("In this problem we count 4 cubes.", "Count from the first cube to the last: 4.", ["Start at the first cube.", "Touch each one.", "Write 4."],
          "Frame: “There are 4 cubes.”", "Line up real cubes.", "Saying 5. Response: “Stop at the last cube.”", tools=[OB("cube", 4)],
          stuck="Gate: if a child recounts to answer “how many?”, practise: count, then say the last number."),
    ],
    "ido": [
        N("In this problem we count only the red cubes.", "We touch only the red cubes, one number each. The last number, 4, is how many red cubes. Yellow cubes are not counted.",
          ["Say: “I need to count the red cubes.”", "Touch each red cube: 1, 2, 3, 4.", "Skip the yellow cubes.", "Say: “There are 4 red cubes.”"],
          "Point to red, then yellow. Frame: “The last number I said was 4, so there are 4.”", "Real cubes: slide each red cube onto a mat.",
          "Counting all 7 cubes. Response: “Only the red ones. Is this one red?”",
          say="“Did we count all the cubes? No, only the red ones.”", student="“There are 4 red cubes.”", tools=[CT(7)]),
        N("In this problem we circle 3 cars.", "“Circle 3” means a group of 3 cars. We count 1, 2, 3 as the ring goes round them, then stop.",
          ["Touch the first car: 1.", "Touch the next: 2, 3.", "Stop at 3.", "Draw a ring round the 3 cars."],
          "Gesture: a ring with your arms. Frame: “I circled 3 cars.”", "Move 3 toy cars onto a mat first, then circle on the sheet.",
          "Circling only the 3rd car. Response: “3 cars inside the ring. Count them.”", tools=[OB("car", 8)]),
    ],
    "wedo": [
        N("In this problem we count only the yellow cubes.", "We touch only the yellow cubes: 1 to 5. Red cubes are part of the group, but not part of this count.",
          ["Touch each yellow cube.", "Say 1 to 5.", "Write 5."], "Frame: “There are 5 yellow cubes.”", "Real cubes: move the yellow ones onto a mat.",
          "Writing 9 (all cubes). Response: “Only yellow. Touch the yellow ones.”", tools=[CT(9)]),
        N("In this problem we circle 3 apples and count the rest.", "8 apples: 3 in the ring, so the ones outside are left. Count them: 5.",
          ["Circle 3 apples: 1, 2, 3.", "Count the apples outside the ring: 1 to 5.", "Write 5."],
          "Frame: “5 are not circled.” Teach “not circled” = outside the ring.", "Use 8 real counters: move 3 away, count the rest.",
          "Writing 8 or 3. Response: “Count only the apples outside the ring.”", tools=[CT(8)]),
        N("In this problem Tiny circles 1 frog.", "Circle 5 means a group of 5 frogs inside the ring, not the 5th frog.",
          ["Count 5 frogs: 1 to 5.", "A ring goes round all 5.", "Tiny is wrong: circle False."], "Frame: “Tiny is wrong. I circle 5 frogs.”",
          "Act it out: 5 children stand inside a hoop.", "Agreeing with Tiny. Response: “How many frogs are inside Tiny's ring? 1.”", tools=[OB("frog", 7)]),
        N("In this problem we count bears and write the number. This is a test question.", "Touch each bear once; the last number is 6. We write 6.",
          ["Count the top row: 1, 2, 3.", "Go on: 4, 5, 6.", "Write 6."], "Frame: “There are 6 bears.” Write 6.",
          "Cross each bear lightly as you count.", "Starting again on row 2. Response: “Keep going: 4, 5, 6.”", tools=[OB("bear", 6)]),
    ],
    "youdo": [
        N("In this problem we circle 4 balls.", "A group of 4: count 1 to 4 as you ring them, then stop.", ["Touch 1, 2, 3, 4.", "Stop at 4.", "Ring the 4 balls.", "Write 4."],
          "Frame: “The last number I said was 4.”", "Move 4 counters onto the balls first.", "Circling all 7. Response: “Stop at 4.”",
          tell="“Stop when you say 4.”", tools=[OB("ball", 7)]),
        N("In this problem we count only the red cubes.", "Touch only the red cubes: 5.", ["Touch each red cube.", "Skip the yellow.", "Write 5."],
          "Frame: “There are 5 red cubes.”", "Real cubes, red and yellow.", "Writing 8. Response: “Only red.”", tell="“Only the red cubes.”", tools=[CT(8)]),
        N("In this problem we count apples and write the number. This is a test question.", "Touch each apple once: 7. Write the numeral 7.",
          ["Count the top row.", "Keep going on the next row.", "Write 7."], "Frame: “There are 7 apples.”", "Cross each apple as you count.",
          "Writing 4 (one row). Response: “Count both rows.”", tell="“Count both rows. Write the number.”", tools=[OB("apple", 7)]),
        N("In this problem we count only the yellow counters.", "The frame has red and yellow counters. Touch only yellow: 3.", ["Find the yellow counters.", "Touch each one: 1, 2, 3.", "Write 3."],
          "Frame: “There are 3 yellow counters.”", "Real ten frame with 2 colors.", "Writing 9. Response: “Only yellow.”",
          tell="“Count only the yellow ones.”", tools=[TFR(9)]),
        N("In this problem we circle 6 cars.", "★★ A group of 6 from 9: count 1 to 6 and stop.", ["Touch 1 to 6.", "Stop at 6.", "Ring the 6 cars.", "Write 6."],
          "Frame: “The last number I said was 6.”", "Put a counter on each car as you count.", "Circling 9. Response: “Stop at 6.”",
          tell="“Stop when you say 6.”", tools=[OB("car", 9)]),
        N("In this problem we circle 2 frogs and count the rest.", "★★★ 6 frogs: 2 in the ring, 4 left outside.", ["Circle 2 frogs.", "Count the frogs outside the ring.", "Write 4."],
          "Frame: “4 are not circled.”", "6 counters: move 2 away, count the rest.", "Writing 6. Response: “Only the ones outside the ring.”",
          tell="“Count the frogs outside the ring.”", reveals="Finds how many are left. Skip if overloaded.", tools=[CT(6)]),
        N("In this problem Jo takes all the cubes.", "★★★ Count out 4 means take only 4, not the whole group.", ["Count 4 cubes.", "Jo took 7: circle False.", "Write 4."],
          "Frame: “Jo needs 4 cubes.”", "Act it out with 7 real cubes.", "Circling True. Response: “How many does Jo need? Stop at 4.”",
          tell="“Count out 4 means stop at 4.”", reveals="Knows to stop at the number. Skip if overloaded.", tools=[CT(7)]),
    ],
    "exit": [
        N("In this problem we circle 5 apples.", "A group of 5 from 7; the last number is 5.", ["Touch 1 to 5.", "Ring them.", "Write 5."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling 7. Note it.", reveals="Counts out a set number and says how many."),
        N("In this problem we circle 3 balls and count the rest.", "3 in the ring, 5 outside.", ["Circle 3.", "Count the rest.", "Write 5."], "Read the question aloud.",
          "Read aloud.", "Writing 8. Note it.", reveals="Selects an amount and finds how many are left."),
    ],
})
