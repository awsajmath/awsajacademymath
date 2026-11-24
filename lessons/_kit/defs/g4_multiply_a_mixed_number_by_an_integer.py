"""G4 · Multiply a mixed number by an integer.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 3 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub), plus the G4 CCSS Fractions test format (fraction × whole number with a mixed number answer).
Pictures are redrawn (defs/_yb34.py): a part-whole tree for the mixed number (whole part and fraction part) and bars
of equal parts with one color per lot. Partition, multiply both parts by the integer, then add; a fraction part
bigger than 1 is converted before adding. Every fraction is stacked; answer boxes are box over box.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, ffr, ffrs, choices, mc, tf_rows, frac_lots, mixed_tree, BOX,
                        note, attach, guide, gd, finish_warm, FBAR, MIX, GRID)

PW = lambda w, n, d: {"k": "partwhole", "whole": f"{w} {n}/{d}", "parts": [w, f"{n}/{d}"]}

L = dict(
    id="G4_Multiply_a_mixed_number_by_an_integer", warm_h=30, check_h=46,
    tools=["partwhole", "fractionbar", "mixedfrac", "grid"],
    grade="Grade 4",
    title="Multiply a mixed number by an integer",
    ican="I can multiply a mixed number by a whole number. I multiply both parts, then add.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 3",
    prereq=[
        dict(q=ffr("2/5 × 3 = {F}"), a="6/5", slide="2/5 × 3 = ___"),
        dict(q=big("4 × 3 ="), a="12", slide="4 × 3 = ___", calc=True),
        dict(q=f'Write 6/5 as a mixed number.{ffr("{M}")}', a="1 1/5", slide="Write 6/5 as a mixed number."),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 3/5"), ("partition", "split into parts"), ("integer", "a whole number")],
        svg=mixed_tree(2, 3, 5),
        rule="Partition the mixed number. Multiply the whole part. Multiply the fraction part. Add them. Fraction part more than 1? Convert it first.",
        stem="I partition ___ into ___ and ___. Whole × integer, fraction × integer, then add.",
    ),
    ido=[
        dict(prompt="Multiply 2 1/5 × 3. Partition first.", svg=mixed_tree(2, 1, 5),
             work=ffr("2 1/5 × 3 = {M}"), a="6 3/5 (2 × 3 = 6, 1/5 × 3 = 3/5)",
             notes="SAY: “I partition 2 1/5 into 2 and 1 fifth. 2 × 3 = 6. 1 fifth × 3 = 3 fifths. 6 and 3 fifths.”"),
        dict(prompt="Multiply 1 4/5 × 4. The fraction part is more than 1.", work=ffrs("4/5 × 4 = {F}", "1 4/5 × 4 = {M}"), a="16/5 (= 3 1/5). 7 1/5.",
             notes="THINK ALOUD: “1 × 4 = 4. 4 fifths × 4 = 16 fifths. That is more than 1: 15 fifths = 3, so 3 and 1 fifth. 4 + 3 1/5 = 7 1/5.”"),
        dict(wide=True, prompt="Use the bars. 1 1/4 × 3. Each color is 1 1/4.", svg=frac_lots(5, 4, 3, h=40, gap=10),
             work=ffr("1 1/4 × 3 = {M}"), a="3 3/4 (15 quarters)",
             notes="Count the colored quarters: 15. 4 quarters = 1 whole: 12 quarters = 3 wholes, 3 quarters left. Check by partitioning: 3 + 3/4."),
    ],
    wedo=[
        dict(prompt="Multiply 1 2/7 × 3. Partition first.", work=ffr("1 2/7 × 3 = {M}"), a="3 6/7 (3 + 6/7)",
             notes="Partners: A multiplies the whole part, B the fraction part. Together add: 3 6/7."),
        dict(prompt="Multiply 2 3/4 × 2.", work=ffr("2 3/4 × 2 = {M}"), a="5 2/4 (4 + 6/4 = 4 + 1 2/4)",
             notes="ASK: “Is 6 quarters more than 1?” Yes: 1 and 2 quarters. 4 + 1 2/4 = 5 2/4."),
        dict(prompt="Circle True or False for each one.", work=tf_rows("1 1/3 × 2 = 2 2/3", "2 1/4 × 3 = 6 1/4"), a="True. False (6 3/4).",
             notes="Row 2: “Did they multiply the fraction part?” 1/4 × 3 = 3/4, so 6 3/4."),
        dict(prompt="What is 3 × 1 3/8? Circle it.", work=mc(["3 3/8", "4 1/8", "3 9/8", "4 9/8"]), a="b) 4 1/8 (3 + 9/8 = 3 + 1 1/8)",
             notes="3 × 1 = 3. 3 × 3/8 = 9/8 = 1 1/8. 3 + 1 1/8 = 4 1/8. ASK: “Why is 3 9/8 not finished?”"),
    ],
    youdo=[
        dict(stars=1, prompt="Multiply 1 1/6 × 4. Partition first.", svg=mixed_tree(1, 1, 6), work=ffr("1 1/6 × 4 = {M}"),
             a="4 4/6 (4 + 4/6)"),
        dict(stars=1, prompt="Multiply.", work=ffr("2 1/9 × 3 = {M}"), a="6 3/9"),
        dict(stars=1, wide=True, prompt="Use the bars. 1 1/2 × 3. Each color is 1 1/2.", svg=frac_lots(3, 2, 3, h=40, gap=10, W=300),
             work=ffr("1 1/2 × 3 = {M}"), a="4 1/2"),
        dict(stars=2, prompt="A ribbon is 2 2/5 m long. Fatima needs 4 ribbons. How many meters of ribbon does she need?", work=True,
             a="2 × 4 = 8. 2/5 × 4 = 8/5 = 1 3/5. 8 + 1 3/5 = 9 3/5 m."),
        dict(stars=2, prompt="Multiply 1 3/4 × 3.", work=ffr("1 3/4 × 3 = {M}"), a="5 1/4 (3 + 9/4 = 3 + 2 1/4)"),
        dict(stars=2, prompt="What is 4 × 1 2/3? Circle it.", work=mc(["4 2/3", "4 8/3", "6 2/3", "5 2/3"]), a="c) 6 2/3 (4 + 8/3 = 4 + 2 2/3)"),
        dict(stars=3, prompt="Teddy says 2 3/5 × 3 = 6 9/5. Is the answer finished? Explain.", work=yes_no() + ffr("2 3/5 × 3 = {M}") + lines(1),
             a="No. 9/5 is more than 1: 9/5 = 1 4/5. 6 + 1 4/5 = 7 4/5."),
        dict(stars=3, prompt="Find the missing number.", work=ffr("{B} 1/4 × 3 = 9 3/4"), a="3 (3 × 3 = 9, 1/4 × 3 = 3/4)"),
    ],
    exit=[
        dict(wide=True, prompt="Multiply 1 1/7 × 3. Partition first.", work=ffr("1 1/7 × 3 = {M}"), a="3 3/7"),
        dict(wide=True, prompt="Multiply 3 × 2 2/5. Write a mixed number.", work=ffr("3 × 2 2/5 = {M}"), a="7 1/5 (6 + 6/5 = 6 + 1 1/5)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 3 · Multiply a mixed number by an integer"
L["guide_url"] = "https://drive.google.com/file/d/15ip-2ahlhlnN2fglUy7hmN2XHCx-fnOG/view"
L["guide"] = guide(
    one="Multiply a mixed number by an integer by partitioning it into a whole and a fraction, multiplying each part, then adding: “I partition ___ into ___ and ___. Whole × integer, fraction × integer, then add.”",
    dnm="multiply BOTH parts; a fraction part bigger than 1 is converted before adding (6 9/5 is not finished: 7 4/5).",
    model="A part-whole tree for the mixed number and bars of the lots.",
    avoid="Multiplying only the whole part. Always changing to an improper fraction when partitioning is quicker.",
    strands=[], checks=["2/5 × 3 = 6/5.", "4 × 3 = 12.", "6/5 = 1 1/5."],
    gate="if fraction × integer (the last lesson) is not secure, reteach it first: every method here uses it.",
    vocab=[("mixed number", "a whole number and a fraction"), ("partition", "split into parts"), ("integer", "a whole number")],
    words=["“Whole part and fraction part.”", "“Multiply both parts.”", "“Is the fraction part more than 1? Convert it.”"],
    routine="Partition → whole × integer → fraction × integer → convert if more than 1 → add → say the mixed number.",
    route=["2 1/5 × 3 = 6 + 3/5 = 6 3/5.", "1 4/5 × 4 = 4 + 16/5 = 4 + 3 1/5 = 7 1/5.", "1 1/4 × 3 on bars: 15 quarters = 3 3/4."],
    ido_watch=["<b>2 1/5 × 3 = 6 1/5:</b> “Did you multiply the fraction part?”", "<b>Leaves 4 16/5:</b> “16 fifths is more than 1. Convert.”"],
    talk="A multiplies the whole part. B multiplies the fraction part. Together they add and check. Swap.",
    wedo_watch=["<b>Calls 6 1/4 true:</b> “Multiply both parts.”", "<b>Circles 3 9/8:</b> “Is 9 eighths more than 1?”"],
    stuck="Draw the part-whole tree; write the whole part and the fraction part in the circles, then multiply each.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and part-whole mats on the tables. Grid areas: write each step.",
    skip="Protect: partition, multiply both parts, add. Leave ★★★ 8 (missing number) for fast finishers.",
    exits=["1 1/7 × 3 = 3 3/7: partitions and multiplies both parts.", "3 × 2 2/5 = 7 1/5: converts a fraction part bigger than 1."],
    show="Show Teddy's 6 9/5. “Is it finished? What do we do?”",
    stems="“I partition ___ into ___ and ___.” “Whole × integer, fraction × integer, then add.” “___ is more than 1, so I convert it.”",
    support="Part-whole mats, fraction strips, the mixed numbers tool.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: mixed number, partition and integer.",
                      point="A mixed number is a whole part and a fraction part. Each part is multiplied, because 3 lots of (2 and 1 fifth) is 3 lots of 2 and 3 lots of 1 fifth.",
                      ell="Point to each circle of the part-whole tree. Frame: “I partition ___ into ___ and ___.”",
                      student="“I partition 2 3/5 into 2 and 3 fifths.” Choral, partner, alone.",
                      tier2="Build 1 1/4 three times with fraction strips; group the wholes, then the quarters.")
finish_warm(L, [
    wcalc("9 × 6 =", "54", "Multiply", "fluency"),
    Wm(ffr("2/7 × 3 = {F}"), "6/7", "2/7 × 3 = ___", "Fraction × integer", "last week"),
    Wm(ffr("2 1/3 = {F}"), "7/3", "Write 2 1/3 as an improper fraction.", "Mixed numbers", "last month"),
    Wm(fr("34,567 to the nearest 1,000: {B}"), "35,000", "Round 34,567 to the nearest 1,000.", "Rounding", "last term"),
], "A times table chart for box 1; fraction strips for boxes 2 and 3; a number line for box 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we multiply a fraction by an integer.", "3 lots of 2 fifths: 6 fifths.", "Frame: “3 lots of 2 fifths is 6 fifths.”",
          "Fraction strips.", "Writing 6/15. Response: “Still fifths.”", tools=[FBAR(5, 6, 2)]),
        N("In this problem we multiply whole numbers.", "4 × 3 = 12.", "Frame: “4 times 3 is 12.”", "Times table chart.",
          "Writing 7 (added). Response: “The sign is times.”", tools=[GRID(8, 4)]),
        N("In this problem we convert 6 fifths.", "5 fifths = 1 whole; 1 fifth left: 1 1/5.", "Frame: “6 fifths is 1 whole and 1 fifth.”",
          "Mixed numbers tool.", "Writing 1 6/5. Response: “Take out 5 fifths for the whole.”",
          stuck="Gate: if fraction × integer is not secure, reteach the last lesson first.", tools=[MIX(6, 5)]),
    ],
    "ido": [
        N("In this problem we partition and multiply.", "2 × 3 = 6 and 1/5 × 3 = 3/5: 6 3/5.", "Frame: “I partition 2 1/5 into 2 and 1 fifth.”",
          "Part-whole tree with the 2 parts.", "Multiplying only the whole (6 1/5). Response: “Multiply both parts.”",
          steps="1. Partition: 2 and 1/5. 2. 2 × 3 = 6. 3. 1/5 × 3 = 3/5. 4. Add: 6 3/5.", student="“Whole × integer, fraction × integer, then add.”", tools=[PW(2, 1, 5)]),
        N("In this problem the fraction part becomes more than 1.", "1 × 4 = 4; 4/5 × 4 = 16/5 = 3 1/5; total 7 1/5.", "Frame: “16 fifths is more than 1, so I convert it.”",
          "Mixed numbers tool for 16 fifths.", "Writing 4 16/5. Response: “Is 16 fifths more than 1? Convert.”",
          steps="1. Partition: 1 and 4/5. 2. 1 × 4 = 4. 3. 4/5 × 4 = 16/5. 4. 16/5 = 3 1/5. 5. 4 + 3 1/5 = 7 1/5.", tools=[MIX(16, 5), PW(1, 4, 5)]),
        N("In this problem we use bars.", "3 lots of 5 quarters = 15 quarters = 3 3/4.", "Frame: “15 quarters is 3 wholes and 3 quarters.”",
          "Fraction strips in 3 colors.", "Counting wholes only (3). Response: “Count the quarters left.”",
          steps="1. Count the colored quarters: 15. 2. 4 quarters = 1 whole. 3. 3 wholes, 3 quarters left. 4. 3 3/4.", tools=[FBAR(4, 15, 4)]),
    ],
    "wedo": [
        N("In this problem we partition and multiply.", "1 × 3 = 3; 2/7 × 3 = 6/7; 3 6/7.", "Frame: “Whole × 3, fraction × 3.”", "Part-whole tree.",
          "Writing 3 2/7. Response: “Multiply the fraction part too.”", tools=[PW(1, 2, 7)]),
        N("In this problem the fraction part is more than 1.", "2 × 2 = 4; 3/4 × 2 = 6/4 = 1 2/4; 5 2/4.", "Frame: “6 quarters is 1 and 2 quarters.”",
          "Fraction strips: 6 quarters.", "Writing 4 6/4. Response: “Convert, then add.”", tools=[MIX(6, 4)]),
        N("In this problem we check 2 sentences.", "Row 1 is true. Row 2 is false: the fraction part was not multiplied (6 3/4).", "Teach: True = right. False = not right.",
          "Partition each on a tree first.", "Calling row 2 true. Response: “What is 1 quarter × 3?”", tools=[PW(2, 1, 4)]),
        N("In this problem we choose 3 × 1 3/8.", "3 + 9/8 = 3 + 1 1/8 = 4 1/8: b).", "Read the 4 choices aloud.", "Mixed numbers tool for 9 eighths.",
          "Circling 3 9/8. Response: “9 eighths is more than 1.”", tools=[MIX(9, 8)]),
    ],
    "youdo": [
        N("In this problem we partition and multiply.", "1 × 4 = 4; 1/6 × 4 = 4/6; 4 4/6.", "Frame: “I partition 1 1/6 into 1 and 1 sixth.”", "Part-whole tree.",
          "Writing 4 1/6. Response: “Multiply both parts.”", steps="1. Partition. 2. 1 × 4 = 4. 3. 1/6 × 4 = 4/6. 4. Add: 4 4/6.",
          tell="“Multiply both parts.”", tools=[PW(1, 1, 6)]),
        N("In this problem we multiply a mixed number.", "2 × 3 = 6; 1/9 × 3 = 3/9; 6 3/9.", "Frame: “Whole × 3, fraction × 3.”", "Draw the tree in the margin.",
          "Writing 6 1/9. Response: “Multiply the fraction part.”", steps="1. Partition: 2 and 1/9. 2. 6. 3. 3/9. 4. 6 3/9.",
          tell="“Partition in your head or draw the tree.”", tools=[PW(2, 1, 9)]),
        N("In this problem we use bars.", "3 lots of 3 halves = 9 halves = 4 1/2.", "Frame: “9 halves is 4 and 1 half.”", "Fraction strips in halves.",
          "Writing 3 1/2. Response: “Count all the halves.”", steps="1. Count the colored halves: 9. 2. 2 halves = 1. 3. 4 wholes, 1 half. 4. 4 1/2.",
          tell="“Count the parts. Make wholes.”", tools=[FBAR(2, 9, 5)]),
        N("In this problem we solve a 2-step word problem.", "2 × 4 = 8; 2/5 × 4 = 8/5 = 1 3/5; 9 3/5 m.", "Frame: “4 lots of 2 2/5 is ___.”",
          "Draw the part-whole tree on the grid.", "Writing 8 8/5. Response: “8 fifths is more than 1.”",
          steps="1. Partition: 2 and 2/5. 2. 2 × 4 = 8. 3. 2/5 × 4 = 8/5 = 1 3/5. 4. 8 + 1 3/5 = 9 3/5 m.", tell="“Partition, multiply, convert, add.”",
          tools=[PW(2, 2, 5), MIX(8, 5)]),
        N("In this problem the fraction part is more than 1.", "1 × 3 = 3; 3/4 × 3 = 9/4 = 2 1/4; 5 1/4.", "Frame: “9 quarters is 2 and 1 quarter.”",
          "Mixed numbers tool for 9 quarters.", "Writing 3 9/4. Response: “Convert, then add.”",
          steps="1. 3/4 × 3 = 9/4. 2. 9/4 = 2 1/4. 3. Whole: 1 × 3 = 3. 4. 3 + 2 1/4 = 5 1/4.", tell="“Check: is the fraction part more than 1?”", tools=[MIX(9, 4)]),
        N("In this problem we choose 4 × 1 2/3.", "4 + 8/3 = 4 + 2 2/3 = 6 2/3: c).", "Read the 4 choices aloud.", "Work it on the grid first.",
          "Circling 4 8/3. Response: “Is it finished?”", steps="1. 4 × 1 = 4. 2. 4 × 2/3 = 8/3 = 2 2/3. 3. 6 2/3. 4. Circle c.",
          tell="“Find the answer first. Then look.”", tools=[MIX(8, 3)]),
        N("In this problem we check Teddy's answer.", "6 9/5 is not finished: 9/5 = 1 4/5, so 7 4/5.", "Frame: “Teddy's answer is not finished because ___.”",
          "Mixed numbers tool for 9 fifths.", "Saying it is finished. Response: “Is 9 fifths more than 1?”",
          steps="1. 9/5 = 1 4/5. 2. 6 + 1 4/5 = 7 4/5. 3. Explain.", tell="“A fraction part must be less than 1.”", reveals="Converts a fraction part bigger than 1.", tools=[MIX(9, 5)]),
        N("In this problem we find a missing whole number.", "? × 3 = 9, so the whole part is 3; 1/4 × 3 = 3/4 checks.", "Frame: “___ × 3 = 9.”",
          "Times table chart.", "Writing 6 (9 − 3). Response: “It is ×, not +.”", steps="1. The whole parts: ? × 3 = 9. 2. 3. 3. Check the fraction part: 3/4.",
          tell="“Use a times table fact.”", tools=[GRID(10, 5)]),
    ],
    "exit": [
        N("In this problem we partition and multiply.", "3 + 3/7 = 3 3/7.", "Read it aloud.", "Allow a part-whole tree.",
          "Writing 3 1/7. Note it; reteach multiplying both parts.", reveals="Partitions and multiplies both parts."),
        N("In this problem the fraction part is more than 1.", "6 + 6/5 = 6 + 1 1/5 = 7 1/5.", "Read it aloud.", "Allow the mixed numbers tool.",
          "Writing 6 6/5. Note it; reteach converting before adding.", reveals="Converts a fraction part bigger than 1."),
    ],
})
