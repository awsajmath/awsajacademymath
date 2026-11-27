"""Grade 2 · Equivalent capacities and volumes (litres and millilitres).
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 9 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). 1 L = 1,000 mL: many amounts of mL combine to make 1 liter (5 × 200 mL,
2 × 500 mL); use number bonds to 1,000 (from bonds to 100, ten times bigger) to find how many more mL make 1 L; half a
liter is 500 mL and a quarter of a liter is 250 mL (bar model). Amounts stay within 1 liter. Lesson text uses US
spelling (liter, milliliter); the title keeps the site's spelling. Simplified for Grade 2 (SPED / ELL). Support lesson:
the site lists no CCSS code; we label it 2.NBT.B.7 (add and subtract within 1,000) with 3.MD.A.2 as the next step. Test
formats practised: "circle all", True / False with "Explain", a 2-step word problem with grid paper. Year build yb47."""
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, nc,
                        jug, L_lab, bar1000, bottles, trk, clock, kgline)

JG = lambda v, m=1000, st=100: {"k": "jug", "value": v, "max": m, "step": st, "minor": 2, "unit": "ml"}
CV = {"k": "convert", "pair": "l-ml", "rows": [1]}
PW = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "mL"}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s}
GR = {"k": "grid", "cols": 10, "rows": 6}
WORK = dict(multistep=True)
LW = "1 L = 1,000 mL"

WARM4 = [
    calc("6 + 7 =", "13", "Add", "fluency"),
    Wm(wq("Write the mass.", kgline(1, 2, 10, arrows=[4], w=360), "{B} kg {B} g"), "1 kg 400 g", "What mass does the scale show?", "Mass", "last week"),
    dict(q='<p class="big">93 − 48</p>', a="45", slide="93 − 48 = ___ (column method)", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Write the time.", clock(1, 35, r=96), "{B} p.m."), "1:35", "What time does the clock show? It is the afternoon.", "Time", "last month"),
]

L = dict(
    id="G2_Equivalent_capacities_and_volumes_litres_and_millilitres", warm_h=30, check_h=46,
    tools=["jug", "barmodel", "numberline", "convert", "grid"],
    grade="Grade 2",
    title="Equivalent capacities and volumes (litres and millilitres)",
    ican="I can make 1 liter with milliliters.",
    ccss="2.NBT.B.7, 3.MD.A.2",
    wrm="WRM Year 3 · Spring Block 4 · Step 9",
    prereq=[
        calc("100 − 30 =", "70", "Subtract tens", "check"),
        dict(q=wq("Write the milliliters in 1 liter.", None, "{B} mL"), a="1,000", slide="1 liter = ___ milliliters"),
        calc("1,000 ÷ 4 =", "250", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("equivalent", "the same amount, shown in a different way"), ("liter", "a unit of liquid volume (L)"),
               ("milliliter", "a small unit of liquid volume (mL)")],
        svg=bar1000([200] * 5, whole=LW),
        rule="1 L is equivalent to 1,000 mL. Use number bonds to 1,000 to make 1 L.",
        stem="___ mL + ___ mL = 1,000 mL = 1 L. I need ___ more mL to make 1 L.",
    ),
    ido=[
        dict(prompt="Complete.", svg=bottles(["200 mL"] * 5), work=big("5 × 200 mL = {B} mL"), a="1,000 mL",
             notes="5 bottles of 200 mL: 200, 400, 600, 800, 1,000. 1,000 mL is equivalent to 1 L."),
        dict(prompt="Complete.", wide=True, svg=bar1000([750, None], whole=LW), work=fr("750 mL + {B} mL = 1 L"), a="250",
             notes="The whole bar is 1,000 mL. 750 + 250 = 1,000, so 250 mL more makes 1 L."),
        dict(prompt="Use the bond to 100. Complete.", svg=None, work=big("30 + 70 = 100") + big("300 + {B} = 1,000"), a="700",
             notes="30 + 70 = 100, so 300 + 700 = 1,000: the same bond, ten times bigger."),
    ],
    wedo=[
        dict(prompt="Find how many more mL make 1 L.", svg=jug(350, n=20, labels=[10, 20], lab=L_lab), work=fr("{B} mL more"), a="650 mL", **WORK),
        dict(prompt="Complete.", svg=bar1000([250, 250, 250, 250], whole=LW), work=big("1/4 L = {B} mL"), a="250"),
        dict(prompt="Circle all that make 1 L.", svg=None, work=mc(["500 mL + 500 mL", "600 mL + 300 mL", "200 mL + 800 mL", "450 mL + 450 mL"]),
             a="a) and c)"),
        dict(prompt="Tiny says: “100 mL = 1 L.” Circle True or False.", svg=None, work=TF + fr("1 L = {B} mL"), a="False; 1,000"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=bar1000([500, None], whole=LW), work=fr("500 mL + {B} mL = 1 L"), a="500"),
        dict(stars=1, prompt="Complete.", svg=bar1000([500, 500], whole=LW), work=big("1/2 L = {B} mL"), a="500"),
        dict(stars=1, prompt="Complete.", svg=bottles(["500 mL"] * 2), work=big("2 × 500 mL = {B} mL"), a="1,000"),
        dict(stars=2, prompt="Complete.", svg=None, work=fr("600 mL + {B} mL = 1 L"), a="400"),
        dict(stars=2, prompt="Find how many more mL make 1 L.", svg=jug(450, n=20, labels=[10, 20], lab=L_lab), work=fr("{B} mL more"), a="550 mL", **WORK),
        dict(stars=2, prompt="Circle all that make 1 L.", svg=None, work=mc(["250 mL + 750 mL", "400 mL + 500 mL", "800 mL + 200 mL", "1,000 mL"]),
             a="a), c) and d)"),
        dict(stars=3, prompt="A bottle has 1 L of water. Sara pours out 200 mL. Then she pours out 300 mL. How much water is left?", svg=None,
             work=fr("{B} mL"), a="500 mL (200 + 300 = 500; 1,000 − 500 = 500)", **WORK),
        dict(stars=3, prompt="Is 1/4 L the same as 250 mL? Circle True or False. Explain.", svg=None, work=TF + big("1,000 ÷ 4 = {B}"), a="True; 250"),
    ],
    exit=[
        dict(wide=True, prompt="A bottle holds 350 mL. How many more mL make 1 L?", svg=None, work=fr("{B} mL"), a="650 mL"),
        dict(wide=True, prompt="Is 1/4 L the same as 250 mL? Circle True or False.", svg=None, work=TF + big("1,000 ÷ 4 = {B}"), a="True; 250"),
    ],
)
L["student_intro"] = "In this lesson we will make 1 liter with milliliters. We use number bonds to 1,000."
finish_warm(L, WARM4, "Give a ten frame for box 1, a kg scale strip for box 2, grid paper for box 3 and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 9 · Equivalent capacities and volumes (litres and millilitres)"
L["guide_url"] = "https://drive.google.com/file/d/1GjhQ6DDGgnFAwF-SQEXI4JHaTrqMmy3G/view"
L["guide"] = guide(
    one="1 L = 1,000 mL, so amounts in mL that add to 1,000 make 1 liter; we use number bonds to 1,000: “___ mL + ___ mL = 1,000 mL = 1 L.”",
    dnm="1 L is 1,000 mL, not 100 mL (that is the cm and m fact). Use a bond, not counting every mark: 350 + 650 = 1,000.",
    model="A bar model with the whole as 1,000 mL and the parts in mL; a jug scale as a number line.",
    avoid="Amounts over 1 liter; decimals; counting up the whole scale when a bond is quicker.",
    strands=["add (fluency)", "mass (last week)", "subtract 2-digit numbers (last term)", "time (last month)"],
    checks=["100 − 30 = 70.", "1 L = 1,000 mL.", "1,000 ÷ 4 = 250."],
    gate="if a student says 100 mL = 1 L, stop and pour ten 100 mL cups into a 1 L jug before going on.",
    vocab=[("equivalent", "the same amount, shown in a different way"), ("liter", "a unit of liquid volume (L)"),
           ("milliliter", "a small unit of liquid volume (mL)")],
    words=["“How many milliliters are equivalent to 1 liter?”", "“How much more do you need to make 1 liter?”",
           "“How can you use number bonds to 100 to help?”"],
    routine="Read the whole (1,000), shade the part, find the gap, say the bond.",
    route=["Pour ten 100 mL cups: 1,000 mL = 1 L.", "2 ways to make 1 L: 5 × 200 and 2 × 500.", "How much more to 1 L? Use a bond to 1,000.",
           "Bonds to 100 help: 30 + 70, so 300 + 700.", "Half a liter is 500 mL; a quarter is 250 mL (bar).", "Stay within 1 liter."],
    ido_watch=["<b>Says 100 mL = 1 L:</b> “Count the cups: 100, 200 ... 1,000.”",
               "<b>Adds 750 + 250 and gets 900:</b> “750 + 200 = 950, then 50 more.”"],
    talk="Partner A says an amount in mL, partner B says the bond to 1,000. Check on the bar together.",
    wedo_watch=["<b>Writes the jug reading (350):</b> “That is in the jug. How much MORE to 1,000?”",
                "<b>Circles 450 + 450:</b> “Add them: is it 1,000?”"],
    stuck="Bonds to 100 first (30 + 70), then ten times bigger. Forced choice: “250 or 500 more?”",
    indep="Check every student's first ★ problem within 2 minutes. A 1 L jug, cups and a bar mat at a station. Read each question aloud.",
    skip="Protect: 1 L = 1,000 mL and bonds to 1,000. Leave the word problem and the quarter until bonds are secure.",
    exits=["650 mL: bond to 1,000.", "True, 250 mL: a quarter of a liter."],
    show="Show 500 mL, 200 mL and 100 mL bottles. “How many ways can you fill a 1 liter jug?” (500 + 200 + 200 + 100 ...)",
    stems="“There are 1,000 mL in 1 L.” “___ mL + ___ mL = 1,000 mL = 1 L.” “I need ___ more mL to make 1 L.”",
    support="A 1 L jug, 100 mL cups, water, a 1,000 bar mat, base ten flats.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equivalent, liter, milliliter.",
                      point="1,000 mL fill exactly 1 liter, so 1 L and 1,000 mL are equivalent: the same amount of water in 2 units.",
                      ell="Pour ten 100 mL cups into a 1 L jug while counting: “1,000 mL, 1 liter”. Students echo.",
                      student="“1,000 mL is equivalent to 1 L.” Rehearse: choral, partner, on your own.",
                      tier2="Students pour 100 mL cups into a 1 L jug and count in 100s to 1,000.",
                      watch="Students who say 100 mL = 1 L. Response: “Count the cups to fill 1 L.”")

attach(L, {
    "prereq": [
        N("In this problem we subtract from 100.", "10 tens take away 3 tens leaves 7 tens: 70.", ["Think 10 − 3 = 7.", "So 100 − 30 = 70.", "Write 70."],
          "Frame: “100 − 30 = 70, so 30 + 70 = 100.”", "Use 10 rods of 10.", "Writing 7. Response: “Tens: 7 tens.”", tools=[NL(0, 100, 10)]),
        N("In this problem we use 1 L = 1,000 mL.", "1,000 mL fill 1 liter.", ["Remember 1 L = 1,000 mL.", "Write 1,000."],
          "Frame: “1 L is 1,000 mL.”", "Pour ten 100 mL cups.", "Writing 100. Response: “Count the cups.”", tools=[CV]),
        N("In this problem we divide 1,000 by 4.", "1,000 in 4 equal parts: half is 500, half again is 250.", ["Halve 1,000: 500.", "Halve 500: 250.", "Write 250."],
          "Frame: “1,000 ÷ 4 = 250.”", "Fold a 1,000 strip into 4.", "Writing 400. Response: “Half of half.”", tools=[PW(1000, [250, 250, 250, 250])]),
    ],
    "ido": [
        N("In this problem 5 bottles make 1 L.", "5 × 200 mL = 1,000 mL, which is equivalent to 1 L.", ["Count in 200s: 5 bottles.", "200, 400, 600, 800, 1,000.", "Write 1,000."],
          "Frame: “5 × 200 mL = 1,000 mL = 1 L.”", "Pour 5 cups of 200 mL into a 1 L jug.", "Writing 205. Response: “5 groups of 200.”",
          say="“How many milliliters are equivalent to 1 liter?”", tools=[PW(1000, [200, 200, 200, 200, 200])]),
        N("In this problem we find the missing part.", "The whole is 1,000 mL; 750 + 250 = 1,000.", ["Whole: 1,000.", "Part: 750.", "Count on: 750 to 1,000 is 250."],
          "Frame: “750 mL + 250 mL = 1,000 mL = 1 L.”", "Count on with base ten flats and rods.", "Writing 350. Response: “Count on from 750.”", tools=[PW(1000, [750, "?"])]),
        N("In this problem a bond to 100 helps.", "30 + 70 = 100, so 300 + 700 = 1,000: the same bond, ten times bigger.", ["Say 30 + 70 = 100.", "Make each ten times bigger.", "Write 700."],
          "Frame: “30 + 70 = 100, so 300 + 700 = 1,000.”", "Show 3 rods and 7 rods, then 3 flats and 7 flats.", "Writing 70. Response: “Hundreds now.”",
          student="“I use the bond to 100.”", tools=[PW(1000, [300, "?"])]),
    ],
    "wedo": [
        N("In this problem we read, then count on.", "The jug has 350 mL; 350 + 650 = 1,000, so 650 mL more.", ["1. Read the jug: 350 mL.", "2. Bond: 350 + 650 = 1,000.", "Write 650."],
          "Frame: “I need 650 more mL to make 1 L.”", "Use a bar: 1,000 with 350 shaded.", "Writing 350. Response: “How much MORE?”", tools=[JG(350), PW(1000, [350, "?"]), GR]),
        N("In this problem we find a quarter of a liter.", "1,000 mL in 4 equal parts: 250 mL each.", ["1 L = 1,000 mL.", "4 equal parts.", "Write 250."],
          "Frame: “A quarter of a liter is 250 mL.”", "Fold a strip into 4.", "Writing 400. Response: “4 equal parts make 1,000.”", tools=[PW(1000, [250, 250, 250, 250])]),
        N("In this problem we circle all that fit.", "500 + 500 and 200 + 800 make 1,000; 900 and 900 do not.", ["Add each pair.", "Is it 1,000?", "Circle a) and c)."],
          "Frame: “It is equivalent to 1 L because it is 1,000 mL.”", "Check each with flats.", "Circling one only. Response: “Check every one.”", tools=[NL(0, 1000, 100)]),
        N("In this problem we check Tiny's idea.", "1 L is 1,000 mL; 100 mL is only a cup.", ["Remember 1 L = 1,000 mL.", "Circle False.", "Write 1,000."],
          "Frame: “1 L is 1,000 mL, not 100 mL.”", "Pour one 100 mL cup into a 1 L jug.", "Circling True. Response: “Does 1 cup fill the jug?”", tools=[CV]),
    ],
    "youdo": [
        N("In this problem we find the missing part.", "500 + 500 = 1,000.", ["Whole: 1,000.", "Part: 500.", "Write 500."],
          "Frame: “500 mL + 500 mL = 1 L.”", "Use flats.", "Writing 1,500. Response: “The whole is 1,000.”", tell="“The bar is 1 L: 1,000 mL.”", tools=[PW(1000, [500, "?"])]),
        N("In this problem we find half a liter.", "1,000 mL in 2 equal parts: 500 mL.", ["1 L = 1,000 mL.", "Half of 1,000.", "Write 500."],
          "Frame: “Half a liter is 500 mL.”", "Fold a strip.", "Writing 50. Response: “Half of 1,000.”", tell="“Half means 2 equal parts.”", tools=[PW(1000, [500, 500])]),
        N("In this problem 2 bottles make 1 L.", "2 × 500 mL = 1,000 mL = 1 L.", ["Add 500 and 500.", "Write 1,000."],
          "Frame: “2 × 500 mL = 1,000 mL = 1 L.”", "Pour 2 bottles into a 1 L jug.", "Writing 502. Response: “2 groups of 500.”", tell="“2 groups of 500.”", tools=[PW(1000, [500, 500])]),
        N("In this problem we use a bond to 1,000.", "6 + 4 = 10, so 600 + 400 = 1,000.", ["Think 6 + 4 = 10.", "Ten times bigger: 600 + 400.", "Write 400."],
          "Frame: “600 mL + 400 mL = 1 L.”", "Use flats.", "Writing 40. Response: “Hundreds.”", tell="“1 L is 1,000 mL.”", tools=[PW(1000, [600, "?"])]),
        N("In this problem we read, then count on.", "The jug has 450 mL; 450 + 550 = 1,000.", ["1. Read the jug: 450.", "2. Count on to 1,000.", "Write 550."],
          "Frame: “I need 550 more mL to make 1 L.”", "Use a bar: 1,000 with 450 shaded.", "Writing 450. Response: “How much MORE?”",
          tell="“Read first. Then count on to 1,000.”", tools=[JG(450), PW(1000, [450, "?"]), GR]),
        N("In this problem we circle all that fit.", "250 + 750, 800 + 200 and 1,000 mL all make 1 L.", ["Add each pair.", "Is it 1,000?", "Circle a), c) and d)."],
          "Frame: “It is equivalent to 1 L.”", "Check each with flats.", "Missing d). Response: “Is 1,000 mL 1 L?”", tell="“There can be more than 1 answer.”", tools=[NL(0, 1000, 100)]),
        N("In this problem we solve 2 steps.", "Sara pours out 200 + 300 = 500 mL; 1,000 − 500 = 500 mL left.", ["1. Add what she pours: 500.", "2. Take it from 1,000.", "Write 500 mL."],
          "Frame: “There are 500 mL left.”", "Draw a bar: 1,000 with parts 200, 300, ?.", "Stopping after step 1. Response: “How much is LEFT?”",
          tell="“2 steps. Write mL in the answer.”", reveals="Solves a 2-step problem. Skip if overloaded.", tools=[PW(1000, [200, 300, "?"]), GR]),
        N("In this problem we explain.", "1,000 ÷ 4 = 250, so a quarter of a liter is 250 mL: True.", ["1 L = 1,000 mL.", "1,000 ÷ 4 = 250.", "Circle True."],
          "Frame: “It is true because 1,000 ÷ 4 = 250.”", "Fold a strip into 4.", "Circling False. Response: “Halve, then halve again.”",
          tell="“Prove it with 1,000 ÷ 4.”", reveals="Explains a quarter of a liter. Skip if overloaded.", tools=[PW(1000, [250, 250, 250, 250])]),
    ],
    "exit": [
        N("In this problem we use a bond to 1,000.", "350 + 650 = 1,000.", ["Count on to 1,000."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 350 or 750. Note it.", reveals="Bonds to 1,000 mL."),
        N("In this problem we check a quarter of a liter.", "1,000 ÷ 4 = 250: True.", ["Divide.", "Circle."], "Read the question aloud.",
          "Read aloud.", "Circling False. Note it.", reveals="Knows a quarter of a liter."),
    ],
})
