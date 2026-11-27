"""Grade 4 · Cube numbers.
Sources: WRM Y5 Autumn Block 3 (Multiplication and division A) Step 7 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). A cube number fills a solid cube: n × n × n.
2³ = 2 × 2 × 2 = 8 (a solid), next to 2² = 2 × 2 = 4 (flat). Work it out in 2 steps: 4 × 4 = 16, then 16 × 4 = 64.
The small 3 means 3 of the same number multiplied, never "× 3". Pictures are our own: solid cubes built from small
cubes, a flat square beside a solid cube. Test formats: multiple choice, "circle all that apply", True / False with
"Explain", a missing number, a word problem with a working grid. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, solid, flat, side)

V = lambda n: {"k": "volume", "l": n, "w": n, "h": n, "unit": "cubes", "layers": True}
S3 = {"k": "shapes3d", "shape": "cube"}
MCH = lambda col: {"k": "multchart", "col": col, "upTo": 12}
COL = lambda a, b: {"k": "column", "op": "×", "a": a, "b": b, "mode": "steps"}

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Find the square number.") + fr("6² = {B}"), "36", "6 squared = ___", "Square numbers", "last week"),
    calc("3,476 + 2,315 =", "5,791", "Add 4-digit numbers", "last month"),
    Wm(wq("Find 1/4 of 20.") + big("{B}"), "5", "1/4 of 20 = ___", "Fractions of amounts", "last term"),
]

L = dict(
    id="G4_Cube_numbers", warm_h=30, check_h=46,
    tools=["volume", "shapes3d", "multchart", "column"],
    grade="Grade 4",
    title="Cube numbers",
    ican="I can find cube numbers: a number × itself × itself.",
    ccss="6.EE.A.1",
    wrm="WRM Year 5 · Autumn Block 3 · Step 7",
    prereq=[
        dict(q=wq("Find 3². It means 3 × 3.") + fr("3² = {B}"), a="9", slide="3 squared means 3 × 3. Find it."),
        calc("6 × 6 =", "36", "Multiply", "check"),
        calc("16 × 4 =", "64", "Multiply", "check"),
    ],
    intro=dict(
        vocab=[("cube number", "a number × itself × itself: 2 × 2 × 2 = 8"), ("cubed", "2³ means 2 × 2 × 2"),
               ("square", "flat: 2² = 2 × 2 = 4")],
        svg=side(flat(2, s=60, label="2² = 2 × 2 = 4"), solid(2, s=60, label="2³ = 2 × 2 × 2 = 8"), gap=90),
        rule="A cube number is a number × itself × itself. 4³ = 4 × 4 × 4 = 16 × 4 = 64. The small 3 never means × 3.",
        stem="___ is a cube number because ___ × ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="8 small cubes make a big cube. 6 small cubes cannot. Complete.", svg=side(solid(3, 2, 1, s=50, label="6 cubes"),
             solid(2, s=50, label="8 cubes")), work=fr("2 × 2 × 2 = {B}"), a="8",
             notes="6 cubes make a flat block, not a cube. 8 cubes make 2 long, 2 wide and 2 high: 2 × 2 × 2 = 8. 8 is a cube number."),
        dict(prompt="Find 4³. 1 layer is 4 × 4. There are 4 layers.", svg=solid(4, s=40), work=frs("4 × 4 = {B}", "{B} × 4 = {B}"),
             a="16; 64", notes="1 layer is 4 × 4 = 16 cubes. 4 layers: 16 × 4 = 64. 4³ = 64."),
        dict(prompt="Find 8³ in 2 steps.", work=frs("8 × 8 = {B}", "{B} × 8 = {B}"), a="64; 512",
             notes="8 × 8 = 64 (1 layer). 64 × 8 = 512 (8 layers). Use the column method for 64 × 8."),
    ],
    wedo=[
        dict(prompt="Find 3³. Count 1 layer, then all the layers.", svg=solid(3, s=48), work=frs("3 × 3 = {B}", "{B} × 3 = {B}"), a="9; 27"),
        dict(prompt="Tiny says: “5³ = 5 × 3 = 15.” Circle True or False. Explain.", work=TF + fr("5³ = {B}"),
             a="False. The small 3 means 3 fives multiplied: 5 × 5 × 5 = 125."),
        dict(prompt="Which is the same as 2³? Circle it.", work=mc(["2 × 3", "2 × 2", "2 × 2 × 2", "3 × 3"]), a="c) 2 × 2 × 2"),
        dict(prompt="Compare. Write <, > or =.", work=big("3² {B} 2³"), a="> (9 > 8)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count 1 layer. Then count all 3 layers.", svg=solid(3, s=48), work=frs("1 layer: {B} cubes", "3 layers: {B} cubes"),
             a="9 cubes; 27 cubes"),
        dict(stars=1, prompt="Find 1³.", work=big("1 × 1 × 1 = {B}"), a="1 (1 is a cube number)"),
        dict(stars=1, prompt="Find 5³ in 2 steps.", work=frs("5 × 5 = {B}", "{B} × 5 = {B}"), a="25; 125"),
        dict(stars=2, prompt="Find 6³ in 2 steps.", work=frs("6 × 6 = {B}", "{B} × 6 = {B}"), a="36; 216"),
        dict(stars=2, prompt="Circle all the cube numbers.", work=mc(["8", "9", "27", "36"]), a="a) 8 and c) 27"),
        dict(stars=2, prompt="A box is a cube. 1 layer has 5 rows of 5 small cubes. There are 5 layers. How many small cubes are in the box?",
             work=fr("{B} small cubes"), a="125 (5 × 5 = 25, 25 × 5 = 125)", multistep=True),
        dict(stars=3, prompt="Kim says: “1³ is 1, and 3³ is 9.” Circle True or False. Explain.", work=TF + fr("3³ = {B}"),
             a="False. 1³ = 1 is right, but 3³ = 3 × 3 × 3 = 27."),
        dict(stars=3, prompt="Find the missing number.", work=big("{B}³ = 1,000"), a="10 (10 × 10 × 10 = 1,000)"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr("3 × 3 × 3 = {B}, so {B} is a cube number."), a="27; 27"),
        dict(wide=True, prompt="3³ = 9. Circle True or False.", work=TF + fr("3³ = {B}"), a="False. 3³ = 27"),
    ],
)
L["student_intro"] = "In this lesson we will find cube numbers. A cube number is a number × itself × itself."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 2, a place value chart for box 3 and a bar model for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 7 · Cube numbers"
L["guide_url"] = "https://drive.google.com/file/d/1wy_h0FdHXlyOyxqUXx_gsRUX61g2Y8_s/view"
L["guide"] = guide(
    one="A cube number is a number multiplied by itself, then by itself again (n × n × n), shown as a solid cube: “___ is a cube number because ___ × ___ × ___ = ___.”",
    dnm="the small 3 means 3 of the same number multiplied: 5³ = 5 × 5 × 5 = 125, never 5 × 3 = 15. Work it out in 2 steps.",
    model="Interlocking cubes built into a solid cube (layer by layer), beside a flat square: 2² = 4 is flat, 2³ = 8 is solid.",
    avoid="Powers above 3; reading n³ as “n times 3”.",
    strands=["multiplication facts (fluency)", "square numbers (last week)", "add 4-digit numbers (last month)", "fractions of amounts (last term)"],
    checks=["3² = 3 × 3 = 9.", "6 × 6 = 36.", "16 × 4 = 64."],
    gate="if students read 5² as 5 × 2, stop. Build 5 × 5 squares with tiles, then say “5 squared is 5 × 5”.",
    vocab=[("cube number", "a number × itself × itself: 2 × 2 × 2 = 8"), ("cubed", "2³ means 2 × 2 × 2"), ("square", "flat: 2² = 2 × 2 = 4")],
    words=["“Can you make a solid cube with these? How many do you need?”", "“Cube it: multiply by itself, then by itself again.”",
           "“Does 3³ mean 3 × 3 or 3 × 3 × 3?”", "“Work out 8 × 8 first. Then × 8 again.”"],
    routine="Read it, build it (or picture the layers), say n × n × n, work out 1 layer, multiply by the layers, say the stem.",
    route=["Recap: n² = n × n (flat).", "Try to build a cube from 6 cubes: it fails.", "Build a cube from 8 cubes: 2 × 2 × 2 = 8.",
           "Write 2³ = 8, then 4³ = 4 × 4 × 4 = 64.", "Show the flat square beside the solid cube.", "Expose “5³ = 15”, then 8³ = 64 × 8 = 512."],
    ido_watch=["<b>Multiplies by 3:</b> “Cubed means 3 of them: 5 × 5 × 5. Build it.”", "<b>Stops at 4 × 4:</b> “That is 1 layer. How many layers?”"],
    talk="Partner A says the layer (n × n). Partner B multiplies by the layers and says the stem.",
    wedo_watch=["<b>Agrees with Tiny:</b> “5 × 3 is 3 fives added. 5³ is 5 × 5 × 5.”", "<b>Writes < for 3² and 2³:</b> “Work out both: 9 and 8.”"],
    stuck="Give interlocking cubes. Build 1 layer, count it, then stack the same layer again.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The box problem has a grid to work on.",
    skip="Protect: build, write n³, work out in 2 steps. Leave the missing number (★★★) until the 2 steps are secure.",
    exits=["3 × 3 × 3 = 27: 27 is a cube number.", "False: 3³ = 27."],
    show="Show Kim's “1³ is 1, and 3³ is 9.” “What mistake has she made? Why is 3³ = 27?”",
    stems="“___ cubed is ___ × ___ × ___.” “___ is a cube number because ___.” “1 layer is ___. ___ layers is ___.”",
    support="Interlocking cubes, a multiplication chart, the column method for the second step.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: cube number, cubed and square.",
                      point="2² is flat: 2 rows of 2 = 4. 2³ is solid: 2 layers of 2 × 2 = 8. The small number tells how many 2s we multiply.",
                      ell="Point to the flat square: “square”. Point to the solid: “cube”. Students echo and trace the layers.",
                      student="“8 is a cube number because 2 × 2 × 2 = 8.” Choral, partner, alone.",
                      tier2="Build the 2 × 2 square with cubes, then stack a second 2 × 2 layer on top.",
                      watch="Students who say 2³ = 6. Response: “Count the cubes in the solid: 8.”")

attach(L, {
    "prereq": [
        N("In this problem we write a square number.", "3² means 3 × 3: 3 rows of 3 = 9.", ["The small 2 means 2 threes.", "3 × 3 = 9."],
          "Frame: “3 squared is 3 × 3 = 9.”", "Draw 3 rows of 3 squares.", "Writing 3 × 2 = 6. Response: “The small 2 means 2 threes multiplied.”",
          tools=[MCH(3)]),
        N("In this problem we multiply.", "6 rows of 6 = 36.", ["Count in 6s 6 times.", "36."], "Frame: “6 × 6 = 36.”", "Multiplication chart: the 6 column.",
          "Writing 12. Response: “× means groups of.”", tools=[MCH(6)]),
        N("In this problem we multiply a 2-digit number.", "16 × 4: 10 × 4 = 40 and 6 × 4 = 24. 40 + 24 = 64.", ["10 × 4 = 40.", "6 × 4 = 24.", "64."],
          "Frame: “16 × 4 = 64.”", "Partition 16 into 10 and 6.", "Writing 44. Response: “6 × 4 is 24.”", tools=[COL(16, 4)]),
    ],
    "ido": [
        N("In this problem we build cubes.", "6 small cubes make a flat block. 8 make 2 long, 2 wide, 2 high: a cube. 2 × 2 × 2 = 8.",
          ["Try 6 cubes: no cube.", "Try 8 cubes: a cube.", "2 × 2 × 2 = 8."], "Frame: “8 is a cube number because 2 × 2 × 2 = 8.”",
          "Real interlocking cubes.", "Saying 6 is a cube number. Response: “Is it the same length, width and height?”",
          say="“Can you make a solid cube with these? How do you know?”", tools=[V(2)]),
        N("In this problem we find 4 cubed.", "1 layer is 4 × 4 = 16. There are 4 layers: 16 × 4 = 64.", ["1 layer: 4 × 4 = 16.", "4 layers: 16 × 4 = 64.", "4³ = 64."],
          "Frame: “4 cubed is 4 × 4 × 4 = 64.”", "Build 1 layer of 16, then point to each layer.", "Writing 12 (4 × 3). Response: “Cubed is not × 3. Count the layers.”",
          tools=[V(4)]),
        N("In this problem we find 8 cubed in 2 steps.", "8 × 8 = 64 cubes in 1 layer. 8 layers: 64 × 8 = 512.", ["8 × 8 = 64.", "64 × 8 = 512."],
          "Frame: “8 cubed is 64 × 8.”", "Column method for 64 × 8.", "Writing 64 × 64. Response: “× 8 again, not × 64.”", tools=[COL(64, 8)]),
    ],
    "wedo": [
        N("In this problem we find 3 cubed.", "1 layer: 3 × 3 = 9. 3 layers: 9 × 3 = 27.", ["3 × 3 = 9.", "9 × 3 = 27."], "Frame: “3 cubed is ___.”",
          "Point to each layer.", "Writing 9. Response: “That is 1 layer. How many layers?”", tools=[V(3)]),
        N("In this problem we test Tiny's answer.", "5 × 3 adds 3 fives. 5³ multiplies 3 fives: 5 × 5 × 5 = 25 × 5 = 125.",
          ["5 × 5 = 25.", "25 × 5 = 125.", "Circle False."], "Frame: “Tiny is wrong because ___.”", "Build 5 × 5 × 5 in the volume tool.",
          "Circling True. Response: “What does the small 3 tell us?”", tools=[V(5)]),
        N("In this problem we choose the same as 2 cubed.", "2³ means 3 twos multiplied: 2 × 2 × 2.", ["Count the 2s: 3.", "Circle c)."],
          "Frame: “2 cubed is 2 × 2 × 2.”", "Read each choice aloud.", "Circling a). Response: “2 × 3 is 6. 2³ is 8.”"),
        N("In this problem we compare a square and a cube.", "3² = 9. 2³ = 8. 9 > 8.", ["3² = 3 × 3 = 9.", "2³ = 2 × 2 × 2 = 8.", "9 > 8."],
          "Frame: “___ is greater than ___.”", "Draw the flat 3 × 3 and the solid 2 × 2 × 2.", "Writing < because 3 > 2 and 2 < 3. Response: “Work out both first.”"),
    ],
    "youdo": [
        N("In this problem we count layers.", "1 layer is 3 × 3 = 9. 3 layers: 9 × 3 = 27.", ["Count the top layer: 9.", "3 layers: 27."],
          "Frame: “1 layer is ___. 3 layers is ___.”", "Cover all but the top layer.", "Counting only the faces you see. Response: “Count 1 whole layer.”",
          tell="“1 layer first, then the layers.”", tools=[V(3)]),
        N("In this problem we find 1 cubed.", "1 × 1 × 1 = 1. 1 small cube is a cube, so 1 is a cube number.", ["1 × 1 = 1.", "1 × 1 = 1."],
          "Frame: “1 cubed is 1.”", "Hold up 1 cube.", "Writing 3. Response: “1 × 1 × 1. Multiply, do not add.”", tell="“Multiply, do not add.”"),
        N("In this problem we find 5 cubed in steps.", "5 × 5 = 25. 25 × 5 = 125.", ["5 × 5 = 25.", "25 × 5 = 125.", "5³ = 125."],
          "Frame: “5 cubed is ___.”", "Count in 25s 5 times.", "Writing 15. Response: “Is it 5 × 3? Look at the steps.”", tell="“Use your first answer in the next step.”",
          tools=[MCH(5)]),
        N("In this problem we find 6 cubed in 2 steps.", "6 × 6 = 36. 36 × 6 = 216.", ["6 × 6 = 36.", "36 × 6 = 216 (column method)."],
          "Frame: “6 cubed is ___.”", "Column method for 36 × 6.", "Writing 36 × 36. Response: “× 6 again.”", tell="“2 steps: 6 × 6, then × 6.”",
          tools=[COL(36, 6)]),
        N("In this problem we circle all the cube numbers.", "8 = 2 × 2 × 2 and 27 = 3 × 3 × 3. 9 and 36 are square numbers.", ["Test 1³, 2³, 3³ ...", "Circle 8 and 27."],
          "Frame: “___ is a cube number because ___.”", "List 1, 8, 27, 64.", "Circling 9. Response: “9 is 3 × 3. Is there a third 3?”",
          tell="“Make a list of cube numbers first.”"),
        N("In this problem we count cubes in a box.", "1 layer: 5 × 5 = 25. 5 layers: 25 × 5 = 125.", ["1 layer: 25.", "5 layers: 25 × 5 = 125."],
          "Point to “layer”. Frame: “The box has ___ small cubes.”", "Draw 1 layer on the grid.", "Writing 15 (5 × 3). Response: “How many in 1 layer?”",
          tell="“1 layer, then all the layers.”", tools=[V(5)]),
        N("In this problem we check Kim's answers.", "1³ = 1 × 1 × 1 = 1 is right. 3³ = 3 × 3 × 3 = 27, not 9.", ["Check 1³: 1.", "Check 3³: 27.", "Circle False."],
          "Frame: “Kim is wrong because ___.”", "Build 3 × 3 × 3 with cubes.", "Circling True. Response: “9 is 3 × 3. Cubed needs 1 more × 3.”",
          tell="“Check both numbers.”", reveals="Separates square and cube."),
        N("In this problem we find the missing number.", "10 × 10 = 100. 100 × 10 = 1,000. So 10³ = 1,000.", ["Try 10.", "10 × 10 × 10 = 1,000."],
          "Frame: “___ cubed is 1,000.”", "List cube numbers: 1, 8, 27 ... try 10.", "Writing 100. Response: “Test it: 100 × 100 × 100 is too big.”",
          tell="“Guess, then check.”", reveals="Works backwards from a cube number."),
    ],
    "exit": [
        N("In this problem we use the stem.", "3 × 3 × 3 = 27, so 27 is a cube number.", ["3 × 3 = 9.", "9 × 3 = 27."], "Read the stem aloud.",
          "Read aloud; no prompting.", "Writing 9. Note it.", reveals="Uses the stem; works out n × n × n."),
        N("In this problem we check a cube.", "3³ = 3 × 3 × 3 = 27, so 3³ = 9 is false.", ["Circle False.", "Write 27."], "Read the question aloud.",
          "Read aloud.", "Circling True. Note it.", reveals="Guards against “cubed = × 3”."),
    ],
})

# R7 (page room): You Do 6 and 8 go to Extra Practice so You Do 1 keeps room for its picture
for _i in (5, 7): L["youdo"][_i]["extra"] = True
