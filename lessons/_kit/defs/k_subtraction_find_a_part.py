"""Kindergarten · Subtraction - find a part.
Sources: WRM Y1 Autumn Block 2 Step 12 teaching slides, worksheet, TA pre-teach, true or false, answers and its
Guide D teaching guide (Curriculum Hub). The − sign is new in this step: whole − part = part. Pictures are redrawn:
part-whole models, rows of things split into 2 colors, counters in a cup. Big and uncluttered for SPED/ELL K."""
from lessons import BOX, SBOX
from defs.k_number_bonds_to_10 import wshapes, pw
from defs._k_w09 import tfn, trk
from defs._k_w13 import cup, crow
from defs._cc_b5 import guide, P, finish5, warm_note, learn_note
from defs._wk14k import things, many, sub, fr, TF, choices, vis, big, ar, M, RED, YEL, GRN, BLU
import svg

PW = lambda w, parts: {"k": "partwhole", "whole": w, "parts": parts}
CT = lambda n: {"k": "counters", "n": n, "color": "red"}
TFR = lambda n: {"k": "tenframe", "count": n}
BM = lambda w, parts: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": parts}
STEM = f"___ {M} ___ = ___. ___ minus ___ is ___."

L = dict(
    id="K_Subtraction_find_a_part", warm_h=30, check_h=48,
    tools=["partwhole", "counters", "tenframe", "barmodel"],
    grade="Kindergarten",
    title="Subtraction - find a part",
    ican="I can use subtraction to find a part.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 12",
    student_intro="In this lesson we will use the minus sign. We will find a part: whole minus part.",
    warm4=[
        dict(q=f'Count the counters.<div class="vis">{tfn(8, cell=46)}</div>', a="8", slide="Count the counters.",
             strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the <b>triangle</b>.<div class="vis">{wshapes("square", "tri", "circle")}</div>', a="the triangle (in the middle)",
             slide="Circle the triangle.", strand="Shape", when="last term", calc=False),
        dict(q=f'Circle the <b>greater</b> number.{choices([17, 13])}', a="17", slide="Circle the greater number: 17 or 13.",
             strand="Compare", when="last month", calc=False),
        dict(q=f'Count in 10s.<div class="vis">{trk([20, 30, 40, None], cell=62, h=58, fs=27)}</div>', a="50",
             slide="Count in 10s: 20, 30, 40, ___", strand="Count in 10s", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'2 and ___ make 6. Circle it.{choices([3, 4])}', a="4",
             slide="The whole is 6. One part is 2. What is the other part?"),
        dict(q=f'Circle the <b>whole</b>.<div class="vis">{svg.part_whole(8, [5, 3], r=28)}</div>', a="8",
             slide="Which number is the whole: 8, 5 or 3?"),
        dict(q='<p class="big">3 + 4 =</p>', a="7", slide="3 + 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[(f"minus {M}", "subtract: take a part from the whole"), ("whole", "all of it"), ("part", "some of it")],
        svg=svg.side_by_side(pw(7, [4, 3], r=52, fs=44), svg._svg(300, 120, f'<text x="150" y="78" font-family="Andika, sans-serif" font-size="56" font-weight="700" text-anchor="middle">7 {M} 4 = 3</text>'), gap=40),
        rule=f"whole {M} part = part. The whole comes first.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="There are 6 balloons. 2 are red. How many are not red?",
             svg=things(many("balloon", 2, RED) + many("balloon", 4, GRN), s=50), work=sub(6, 2, None), a=f"4. 6 {M} 2 = 4"),
        dict(prompt="The whole is 8. One part is 4. Find the other part.", svg=pw(8, [4, None], r=36, fs=32), work=sub(8, 4, None),
             a=f"4. 8 {M} 4 = 4"),
    ],
    wedo=[
        dict(prompt="There are 5 cars. 3 are red. How many are not red?",
             svg=things(many("car", 3, RED) + many("car", 2, BLU), s=50), work=sub(5, 3, None), a=f"2. 5 {M} 3 = 2"),
        dict(prompt="There are 6 shirts. 4 are blue. How many are not blue?",
             svg=things(many("shirt", 4, BLU) + many("shirt", 2, YEL), s=50), work=sub(6, 4, None), a=f"2. 6 {M} 4 = 2"),
        dict(prompt=f"Ron says: 5 {M} 2 = 3, so 2 {M} 5 = 3. True or false?", svg=pw(5, [2, 3], r=36, fs=32),
             work=TF, a=f"False. The whole comes first: 5 {M} 2 = 3."),
        dict(prompt="Complete the 2 subtractions.", svg=pw(9, [6, 3], r=36, fs=32), work=sub(9, 6, None) + sub(9, 3, None),
             a=f"9 {M} 6 = 3 and 9 {M} 3 = 6"),
    ],
    youdo=[
        dict(stars=1, prompt="There are 5 shirts. 2 have spots. How many do not have spots?",
             svg=things(many("spotty", 2) + many("shirt", 3, BLU), s=50), work=sub(5, 2, None), a=f"3. 5 {M} 2 = 3"),
        dict(stars=1, prompt="There are 7 apples. 3 are green. How many are not green?",
             svg=things(many("apple", 3, GRN) + many("apple", 4, RED), s=50), work=sub(7, 3, None), a=f"4. 7 {M} 3 = 4"),
        dict(stars=1, prompt="The whole is 8. One part is 7. Find the other part.", svg=pw(8, [7, None], r=36, fs=32),
             work=sub(8, 7, None), a=f"1. 8 {M} 7 = 1"),
        dict(stars=2, prompt="The whole is 10. One part is 3. Find the other part.", svg=pw(10, [3, None], r=36, fs=32),
             work=sub(10, 3, None), a=f"7. 10 {M} 3 = 7"),
        dict(stars=2, prompt="The whole is 9. One part is 9. Find the other part.", svg=pw(9, [9, None], r=36, fs=32),
             work=sub(9, 9, None), a=f"9 {M} 9 = 0. The other part is 0."),
        dict(stars=2, prompt="1. Complete the model. 2. Complete the subtraction.",
             svg=svg.stack(crow(5, 3, r=18, gap=42), pw(None, [None, None], r=50, fs=40), gap=16).replace('<svg ', '<svg data-write="1" ', 1),
             work=sub(8, 5, None), a=f"Whole 8, parts 5 and 3. 8 {M} 5 = 3"),
        dict(stars=3, prompt="Complete the 2 subtractions.", svg=crow(4, 2, r=24, gap=56),
             work=sub(6, 4, None) + sub(6, 2, None), a=f"6 {M} 4 = 2 and 6 {M} 2 = 4"),
        dict(stars=3, prompt="Kim has 10 counters. 6 are out of the cup. How many are in the cup?", svg=cup(6, "counter"),
             work=sub(10, 6, None), a=f"4. 10 {M} 6 = 4"),
    ],
    exit=[
        dict(wide=True, prompt="6 counters. 2 are red. Complete.", svg=things(many("counter", 2, RED) + many("counter", 4, YEL), s=40, per=6, gap=16),
             work=sub(6, 2, None), a=f"4. 6 {M} 2 = 4"),
        dict(wide=True, prompt="The whole is 5. One part is 3. Write the subtraction.",
             work=sub(), a=f"5 {M} 3 = 2 (the whole, 5, goes first)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 12 · Subtraction - find a part"
L["guide_url"] = "https://drive.google.com/file/d/1ZBSw4a-0iyj0i4vdCR8F0ERvnhRQayS7/view"
STRANDS = ["count", "shape", "compare", "count in 10s"]
L["guide"] = guide(
    one=f"The same part-whole can be written with the minus sign: whole {M} part = part. “___ minus ___ is ___.”",
    dnm=f"the whole comes first. 5 {M} 2 = 3, but 2 {M} 5 does not work.",
    model=f"A part-whole model with the whole on top. Trace it with a finger: whole, then part, then the other part.",
    avoid="Take away stories and crossing out: those are the next steps. Here we find a part.",
    strands=STRANDS,
    checks=["Find a part: whole 6, part 2, other part 4.", "Point to the whole: 8.", "3 + 4 = 7."],
    gate="if finding a part is shaky, stay in addition first (3 + ___ = 5) with the part-whole model and counters (TA pre-teach).",
    vocab=[(f"minus {M}", "subtract: take a part from the whole"), ("whole", "all of it"), ("part", "some of it")],
    words=["“What is the whole? What is one part?”", f"“This is minus. 7 {M} 4: start at the whole.”", f"“Does 2 {M} 5 make sense? Which is the whole?”"],
    routine="Read it, point to it on the model, say it, write it. Choral, then partner, then alone.",
    route=["Recap: find a part with the model.", f"Show {M} beside + and =. Say “minus”.", f"Balloons: 2 + 4 = 6 and 6 {M} 2 = 4.",
           f"Label the model: whole {M} part = part.", "Find a missing part with minus."],
    ido_watch=[f"<b>Part first (4 {M} 7):</b> “Point to the whole. The whole comes first.”"],
    talk=f"A points to the whole and one part. B says “___ minus ___ is ___.” Swap.",
    wedo_watch=[f"<b>Adds (6 + 4 = 10):</b> “This is minus. We take a part from the whole.”"],
    stuck=f"Forced choice: “Is it 6 {M} 2 or 2 {M} 6?” Then: “Which number is the whole?”",
    indep="Check every student's first ★ problem within 2 minutes. Counters and a part-whole mat on the tables.",
    skip="Protect: write whole minus part from a model. Leave the ★★★ counters and cup until this is secure.",
    exits=[f"6 {M} 2 = 4. Shows: reads minus and finds the part.", f"5 {M} 3 = 2. Shows: the whole goes first."],
    show=f"Show a model: whole 7, parts 2 and 5. “Write 2 subtractions.” (7 {M} 2 = 5, 7 {M} 5 = 2.)",
    stems=f"“___ minus ___ is ___.” “___ {M} ___ = ___.” “The whole comes first.”",
    support="Counters, a part-whole mat and mini whiteboards.",
)
L["warm_guide"] = warm_note(STRANDS, "Read every box aloud. Let students touch each counter, trace the shape and use a number track.")
L["learn_guide"] = learn_note([f"minus {M}", "whole", "part"], f"whole {M} part = part. The whole comes first.",
                              say=f"“7 {M} 4 = 3. The whole is 7. 4 is a part. 3 is the other part.”", student="“___ minus ___ is ___.”",
                              tier2="Trace the model with a finger: whole, part, other part. Then write.",
                              watch=f"Writing the part first. Response: “Point to the whole. The whole comes first.”", ar=["subtract", "whole"])

finish5(L, {
    "prereq": [
        P("In this problem we find the other part of 6.", "Find a part with a bond.", ["Show 6 counters.", "Hide 2 in your hand.", "Count the others: 4. Circle 4."],
          "“What goes with 2 to make 6?”", "“2 and ___ make 6.”", "Point to the whole, then the part. " + ar("whole", "part"),
          "Show 6 counters. Hide 2 in your hand.", "Writing 8 (adding). Response: “6 is the whole. Find the part.”", [PW(6, [2, "?"]), CT(6)]),
        P("In this problem we find the whole.", "The whole is all of it.", ["Find the top circle.", "Circle 8 in the model."],
          "“Point to the whole.”", "“The whole is ___.”", "Gesture: arms in a big circle for whole. " + ar("whole"),
          "Count 5 and 3 counters together: 8.", "Circling 5. Response: “The whole is all of them.”", [PW(8, [5, 3])]),
        P("In this problem we add 3 and 4.", "Add 2 parts.", ["Start at 3.", "Count on 4: 4, 5, 6, 7.", "Write 7."],
          "“3 add 4.”", "“3 + 4 = ___.”", "Count on with fingers. " + ar("equal"),
          "Use a ten frame: 3 red, 4 yellow.", "Writing 34. Response: “Count all the counters.”", [TFR(7), CT(7)]),
    ],
    "ido": [
        P("In this problem we find the balloons that are not red.", "Same picture, 2 sentences: 2 + 4 = 6 and 6 − 2 = 4.",
          ["Count all the balloons: 6.", "Count the red balloons: 2.", "Count the other balloons: 4.", f"Write 6 {M} 2 = 4."],
          f"“6 minus 2 is 4. Minus means take a part from the whole.”", "“6 minus 2 is ___.”",
          "Say “not red” with a head shake. " + ar("minus", "part"), "Use 2 red and 4 green counters.",
          "Writing 2. Response: “2 are red. How many are NOT red?”", [CT(6), PW(6, [2, 4])]),
        P("In this problem we find the other part of 8.", "Use minus to find a missing part.",
          ["The whole is 8.", "One part is 4.", f"8 {M} 4 = 4."],
          "“The whole is 8. 4 is a part. What is the other part?”", "“8 minus 4 is ___.”",
          "Say the stem together first. " + ar("subtract"), "Use the bond: 4 and 4 make 8.",
          "Writing 12. Response: “This is minus. Take a part away.”", [PW(8, [4, "?"]), TFR(8)]),
    ],
    "wedo": [
        P("In this problem we find the cars that are not red.", "The whole is all the cars.",
          ["Count all the cars: 5.", "Count the red cars: 3.", f"5 {M} 3 = 2."],
          "“How many cars are not red?”", "“5 minus 3 is ___.”", "Partners point to each car. " + ar("how many"),
          "Use 3 red and 2 blue counters.", "Writing 3. Response: “3 ARE red. Find the ones that are not red.”", [CT(5), PW(5, [3, "?"])]),
        P("In this problem we find the shirts that are not blue.", "whole − part = part.",
          ["Count all the shirts: 6.", "Count the blue shirts: 4.", f"6 {M} 4 = 2."],
          "“The whole is 6. 4 is a part.”", "“6 minus 4 is ___.”", "Point to blue, then not blue. " + ar("whole"),
          "Cover the blue shirts with a hand.", "Writing 10. Response: “Minus: take a part away.”", [PW(6, [4, "?"]), CT(6)]),
        P("In this problem we check what Ron says.", "Subtraction order matters.",
          [f"Read 5 {M} 2 = 3.", "Find the whole: 5.", f"2 {M} 5 starts with a part.", "Circle false."],
          f"“Does 2 {M} 5 make sense? Which is the whole?”", "“The whole comes first, so it is false.”",
          "Thumbs up for true, down for false. " + ar("whole"), "Show 2 counters. Can we take 5 away?",
          "Circling true. Response: “Can you take 5 from 2?”", [PW(5, [2, 3]), CT(5)]),
        P("In this problem we complete 2 subtractions for 1 model.", "One model gives 2 subtractions.",
          ["Point to the whole: 9.", f"9 {M} 6 = 3.", f"9 {M} 3 = 6."],
          "“The whole is first both times.”", "“9 minus 6 is 3. 9 minus 3 is 6.”",
          "Partners say one each. " + ar("part-whole model"), "Give the 3 numbers on cards to order.",
          f"Writing 6 {M} 9. Response: “Which is the whole?”", [PW(9, [6, 3]), BM(9, [6, 3])]),
    ],
    "youdo": [
        P("In this problem we find the shirts with no spots.", "★ whole − part = part.", ["Count all the shirts: 5.", "2 have spots.", "Write 3."],
          "“How many do NOT have spots?”", "“5 minus 2 is ___.”", "Point to spots and no spots. " + ar("minus"),
          "Use 5 counters, cover 2.", "Writing 2. Response: “2 HAVE spots. Count the others.”", [PW(5, [2, "?"]), CT(5)],
          tell="“Count the shirts with no spots.”"),
        P("In this problem we find the apples that are not green.", "★ The whole is all the apples.",
          ["Count all the apples: 7.", "3 are green.", "Write 4."],
          "“7 minus 3 is?”", "“7 minus 3 is ___.”", "Name the colors first. " + ar("how many"),
          "Use 7 counters: 3 green, 4 red.", "Writing 3. Response: “3 ARE green.”", [PW(7, [3, "?"]), CT(7)],
          tell="“Count the red apples to check.”"),
        P("In this problem we find the other part of 8.", "★ whole − part = part.", ["The whole is 8.", "One part is 7.", "Write 1."],
          "“What goes with 7 to make 8?”", "“8 minus 7 is ___.”", "Say the stem with a partner. " + ar("part"),
          "Use a ten frame with 8 counters.", f"Writing 15. Response: “This is minus.”", [PW(8, [7, "?"]), TFR(8)],
          tell="“The whole is first. Then take the part.”"),
        P("In this problem we find the other part of 10.", "★★ Use a bond to 10.", ["The whole is 10.", "One part is 3.", "Write 7."],
          "“What goes with 3 to make 10?”", "“10 minus 3 is ___.”", "Say the bond to 10 first. " + ar("whole"),
          "Use a full ten frame. Cover 3.", "Recounting from 1. Response: “Use the bond: 3 and 7 make 10.”", [TFR(10), PW(10, [3, "?"])],
          tell="“Think: what goes with 3 to make 10?”"),
        P("In this problem we take all of 9 away.", "★★ 9 − 9 = 0.", ["The whole is 9.", "One part is 9.", "Write 0."],
          "“If the part is all of it, what is left?”", "“9 minus 9 is 0.”", "Gesture: empty hands for 0. " + ar("subtract"),
          "Take all 9 counters off the ten frame.", "Writing 9. Response: “All 9 are taken. The other part is 0.”", [PW(9, [9, "?"]), TFR(9)],
          tell="“The other part can be 0.”"),
        P("In this problem we make the model, then subtract.", "★★ Counters to model to sentence.",
          ["Count all: 8. Write it on top.", "Write the parts: 5 and 3.", f"Complete 8 {M} 5 = 3."],
          "“How many altogether? That is the whole.”", "“8 minus 5 is ___.”", "Point to red, then yellow. " + ar("part-whole model"),
          "Move real counters into the model.", "Writing 5 on top. Response: “The whole is all of them.”", [PW(8, [5, 3]), CT(8)],
          tell="“Count all the counters first. That is the whole.”"),
        P("In this problem we complete 2 subtractions.", "★★★ Two subtractions from one picture.",
          ["Count all: 6. That is the whole.", "6 take away the 4 red: 2.", "6 take away the 2 yellow: 4."],
          "“Can you find another way?”", "“6 minus 4 is 2. 6 minus 2 is 4.”", "Partners write one each. " + ar("whole"),
          "Draw the part-whole model first.", f"Writing 4 {M} 6. Response: “The whole comes first.”", [PW(6, [4, 2]), CT(6)],
          tell="“Both subtractions start with 6.”", reveals="Knows both parts can be taken. Skip if overloaded."),
        P("In this problem we find the counters in the cup.", "★★★ 10 is the whole. 6 are out.",
          ["The whole is 10.", "6 are out: a part.", f"10 {M} 6 = 4 in the cup."],
          "“The whole is 10. You can see 6.”", "“10 minus 6 is ___.”", "Act it out with a real cup. " + ar("whole", "part"),
          "Use 10 counters and a cup.", "Writing 6. Response: “6 are out. How many are hidden?”", [PW(10, [6, "?"]), TFR(10)],
          tell="“You cannot see the counters in the cup. Use minus.”", reveals="Finds a hidden part. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we complete 6 minus 2.", "Reads minus and finds the part.", ["The whole is 6 counters.", "2 red counters are a part.", "Write 4."],
          "“Read it: 6 minus 2.”", "“6 minus 2 is ___.”", "Read the question aloud. " + ar("minus"),
          "Allow counters.", "Writing 8. Note it. Response: “6 is the whole. Find the part.”", [PW(6, [2, "?"])],
          reveals="4. Reads minus and finds a part."),
        P("In this problem we write a subtraction.", "The whole goes first.", ["Find the whole: 5.", f"Write 5 {M} 3.", "Write = 2."],
          "“Which number goes first?”", "“5 minus 3 is ___.”", "Read aloud; point to the whole. " + ar("whole"),
          "Allow the part-whole mat.", "Writing 3 − 5. Note it. Response: “Start at the whole.”", [PW(5, [3, "?"])],
          reveals=f"5 {M} 3 = 2. Knows whole minus part = part."),
    ],
})
