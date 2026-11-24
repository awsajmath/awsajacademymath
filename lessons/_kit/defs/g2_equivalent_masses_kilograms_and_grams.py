"""Grade 2 · Equivalent masses (kilograms and grams).
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 4 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). 1 kg is equivalent to 1,000 g: ten 100 g weights balance 1 kg; combine grams
to make 1,000 g; count on to 1,000 g to find how many more grams make 1 kg; half a kilogram is 500 g and a quarter of a
kilogram is 250 g (bar model). Masses stay at or under 1 kg. Simplified for Grade 2 (SPED / ELL). Support lesson: the
site lists no CCSS code; we label it 2.NBT.B.7 (add and subtract within 1,000) with 3.MD.A.2 (grams and kilograms) as
the next step. Test formats practised: "circle all", True / False, a one-step mass word problem in grams (G3 MD test
style, with dates), a multi-step problem with grid paper. Pictures are our own. Year build yb47."""
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, nc,
                        bal, weights, dial2, bar1000, nline, trk, clock)

CV = {"k": "convert", "pair": "kg-g", "rows": [1]}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s}
PW = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "g"}
G1000 = lambda v: {"k": "scale", "mode": "dial", "value": v, "max": 1000, "step": 100, "minor": 2, "unit": "g"}
GR = {"k": "grid", "cols": 10, "rows": 6}
WORK = dict(multistep=True)

WARM4 = [
    calc("2 × 8 =", "16", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(11, 5, r=96), "{B} a.m."), "11:05", "What time does the clock show? It is the morning.", "Time", "last week"),
    dict(q='<p class="big">300 + 400</p>', a="700", slide="300 + 400 = ___", strand="Add hundreds", when="last term", calc=True),
    Wm(wq("Write the mass.", dial2(600, r=100), "{B} g"), "600", "What mass does the scale show?", "Mass", "last month"),
]

L = dict(
    id="G2_Equivalent_masses_kilograms_and_grams", warm_h=30, check_h=46,
    tools=["scale", "barmodel", "numberline", "convert", "grid"],
    grade="Grade 2",
    title="Equivalent masses (kilograms and grams)",
    ican="I can show that 1 kg is equivalent to 1,000 g.",
    ccss="2.NBT.B.7, 3.MD.A.2",
    wrm="WRM Year 3 · Spring Block 4 · Step 4",
    prereq=[
        calc("1,000 − 600 =", "400", "Subtract hundreds", "check"),
        dict(q=wq("Complete.", None, "1/2 of 1,000 = {B}"), a="500", slide="Half of 1,000 = ___"),
        dict(q=wq("Count in 100s.", trk([700, 800, 900, None], cell=88, h=60, fs=28)), a="1,000", slide="700, 800, 900, ___"),
    ],
    intro=dict(
        vocab=[("equivalent", "the same amount, shown in a different way"), ("kilogram", "a big unit of mass (kg)"),
               ("gram", "a small unit of mass (g)")],
        svg=bal(["1 kg"], ["100 g"] * 10, "level", caps=("1 kg", "10 × 100 g")),
        rule="1 kg is equivalent to 1,000 g. Grams that add up to 1,000 g make 1 kg.",
        stem="___ g + ___ g = 1,000 g = 1 kg. I need ___ more grams to make 1 kg.",
    ),
    ido=[
        dict(prompt="Circle the heavier mass.", svg=bal(["1 kg"], ["100 g"], "left"), work=choices(["1 kg", "100 g"]), a="1 kg",
             notes="The 1 kg side goes down, so 1 kg is heavier than 100 g."),
        dict(prompt="Complete.", svg=bal(["1 kg"], ["100 g"] * 10, "level", caps=("1 kg", "10 × 100 g")),
             work=big("10 × 100 g = {B} g"), a="1,000 g",
             notes="Ten 100 g weights balance 1 kg: 100, 200 ... 1,000. So 1,000 g is equivalent to 1 kg."),
        dict(prompt="Do the weights make 1 kg? Circle Yes or No.", svg=weights(["500 g", "200 g", "200 g", "100 g"], gap=20),
             work=big("500 + 200 + 200 + 100 = {B}") + choices(["Yes", "No"]), a="1,000; Yes",
             notes="Add the grams: 500 + 200 + 200 + 100 = 1,000 g. That is equivalent to 1 kg."),
    ],
    wedo=[
        dict(prompt="Complete.", svg=bar1000([650, None], whole="1 kg = 1,000 g"), work=fr("650 g + {B} g = 1 kg"), a="350"),
        dict(prompt="Complete.", svg=bar1000([500, 500], whole="1 kg = 1,000 g"), work=big("1/2 kg = {B} g"), a="500"),
        dict(prompt="Complete.", svg=bar1000([250, 250, 250, 250], whole="1 kg = 1,000 g"), work=big("1/4 kg = {B} g"), a="250"),
        dict(prompt="Tiny says: “1,000 kg = 1 g.” Circle True or False.", svg=None, work=TF + fr("1 kg = {B} g"), a="False; 1,000"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=None, work=big("1 kg = {B} g"), a="1,000"),
        dict(stars=1, prompt="Do the weights make 1 kg? Circle Yes or No.", svg=weights(["500 g", "500 g"]), work=choices(["Yes", "No"]), a="Yes (500 + 500 = 1,000)"),
        dict(stars=1, prompt="Complete.", svg=bar1000([400, None], whole="1 kg = 1,000 g"), work=fr("400 g + {B} g = 1 kg"), a="600"),
        dict(stars=2, prompt="Find how many more grams make 1 kg.", svg=weights(["200 g", "200 g", "100 g"]), work=fr("{B} g more"), a="500 g", **WORK),
        dict(stars=2, prompt="Circle all that make 1 kg.", svg=None,
             work=mc(["500 g + 500 g", "700 g + 200 g", "250 g + 750 g", "600 g + 300 g"]), a="a) and c)"),
        dict(stars=2, prompt="Circle the mass equivalent to 1/4 kg.", svg=None, work=mc(["25 g", "250 g", "400 g", "4 g"]), a="b) 250 g"),
        dict(stars=3, prompt="Find how many more grams make 1 kg.", svg=dial2(750, r=110), work=fr("{B} g more"), a="250 g", **WORK),
        dict(stars=3, prompt="Noor has 300 g of dates. She buys 450 g more. How many more grams make 1 kg?", svg=None,
             work=fr("{B} g"), a="250 g (300 + 450 = 750; 1,000 − 750 = 250)", **WORK),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=None, work=fr("400 g + {B} g = 1 kg"), a="600"),
        dict(wide=True, prompt="Complete.", svg=None, work=big("1/2 kg = {B} g") + big("1/4 kg = {B} g"), a="500; 250"),
    ],
)
L["student_intro"] = "In this lesson we will show that 1 kg is the same as 1,000 g. We make 1 kg with grams."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, hundred flats for box 3 and a kitchen scale for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 4 · Equivalent masses (kilograms and grams)"
L["guide_url"] = "https://drive.google.com/file/d/1Ck5AK_L5d8jMlw1D-up04wqDx6boezfy/view"
L["guide"] = guide(
    one="1 kg is equivalent to 1,000 g: the same mass in 2 units, so grams that add to 1,000 make 1 kg: “___ g + ___ g = 1,000 g = 1 kg.”",
    dnm="the bigger unit takes the smaller number: 1 kg = 1,000 g, never 1,000 kg = 1 g. Always write the unit (500 g, not 500).",
    model="A balance with 1 kg on one side and ten 100 g weights on the other; a 0 to 1,000 g number line to count on; a bar of 1,000 g in halves and quarters.",
    avoid="Masses over 1 kg; changing kg to g with a rule; decimals.",
    strands=["multiply (fluency)", "time (last week)", "add hundreds (last term)", "mass (last month)"],
    checks=["600 + 400 = 1,000.", "Half of 1,000 is 500.", "Counts 700, 800, 900, 1,000."],
    gate="if 1 kg = 1,000 g is not secure, put 1 kg on a balance and add 100 g weights until it is level: “How many grams now?”",
    vocab=[("equivalent", "the same amount, shown in a different way"), ("kilogram", "a big unit of mass (kg)"),
           ("gram", "a small unit of mass (g)")],
    words=["“How many grams are equivalent to 1 kilogram?”", "“Does this add up to 1,000 g? Is it equivalent to 1 kg?”",
           "“How many more grams are needed to make 1 kg?”"],
    routine="Read it, show it on the balance or number line, say the equivalence, solve, check the unit.",
    route=["Compare: 1 kg is heavier than 100 g.", "Build it: ten 100 g balance 1 kg, so 1,000 g = 1 kg.", "Make 1 kg other ways: add grams to 1,000.",
           "Count on to 1,000 g: how many more grams?", "Half a kg is 500 g; a quarter is 250 g (bar).", "Stay at or under 1 kg."],
    ido_watch=["<b>Says 10 weights make 10 kg:</b> “Each weight is 100 g. Count 100, 200 ... 1,000.”",
               "<b>Adds to 900 and says Yes:</b> “Is it exactly 1,000?”"],
    talk="Partner A says a mass, partner B says how many more grams make 1 kg. Count on together on the number line.",
    wedo_watch=["<b>Counts on past 1,000 or stops at 700:</b> “650 to 700 is 50. 700 to 1,000 is 300. 50 + 300 = 350.”",
                "<b>Mixes up half and a quarter:</b> “Half: 2 equal parts. A quarter: 4 equal parts.”"],
    stuck="Start from 900 g (100 g short). Use friendly hundreds first. Forced choice: “Is it equivalent to 1 kg: yes or no?”",
    indep="Check every student's first ★ problem within 2 minutes. A balance and 100 g weights at a station. Read each question aloud.",
    skip="Protect: 1 kg = 1,000 g and making 1 kg from grams. Leave the dial and the word problem until the bonds to 1,000 are secure.",
    exits=["600 g: bond to 1,000, keeps the unit.", "500 g and 250 g: half and a quarter of a kilogram."],
    show="Show weights that make 1,000 g and weights that make 750 g. “Which is equivalent to 1 kg? How do you know?”",
    stems="“___ g is equivalent to ___ kg.” “___ g + ___ g = 1,000 g = 1 kg.” “I need ___ more grams to make 1 kg.”",
    support="A balance, a 1 kg weight, ten 100 g weights, a 0 to 1,000 number line, a paper strip to fold in halves and quarters.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equivalent, kilogram, gram.",
                      point="Ten 100 g weights balance 1 kg, so 1,000 g and 1 kg are the same mass: equivalent means the same amount in a different unit.",
                      ell="Point to the level balance: “equivalent, the same”. Students echo and show level hands.",
                      student="“1,000 g is equivalent to 1 kg.” Rehearse: choral, partner, on your own.",
                      tier2="Students add 100 g weights to a balance until it is level with 1 kg, counting in 100s.",
                      watch="Students who write 1,000 kg = 1 g. Response: “Which unit is bigger? It needs the small number.”")

attach(L, {
    "prereq": [
        N("In this problem we subtract from 1,000.", "10 hundreds take away 6 hundreds leaves 4 hundreds: 400.", ["Think 10 − 6 = 4.", "So 1,000 − 600 = 400.", "Write 400."],
          "Frame: “1,000 − 600 = 400.”", "Use 10 hundred flats.", "Writing 4. Response: “Hundreds, not ones.”", tools=[NL(0, 1000, 100)]),
        N("In this problem we halve 1,000.", "1,000 in 2 equal parts is 500 each.", ["Split 1,000 into 2.", "Write 500."],
          "Frame: “Half of 1,000 is 500.”", "Fold a 1,000 strip in half.", "Writing 50. Response: “How many hundreds in each half?”", tools=[PW(1000, [500, 500])]),
        N("In this problem we count in 100s.", "900 and 100 more is 1,000.", ["Say 700, 800, 900.", "100 more.", "Write 1,000."],
          "Frame: “After 900 comes 1,000.”", "Count on a number line.", "Writing 910. Response: “Each jump is 100.”", tools=[NL(0, 1000, 100)]),
    ],
    "ido": [
        N("In this problem we read a balance.", "The 1 kg side goes down: 1 kg is heavier than 100 g.", ["Find the lower side.", "Circle 1 kg."],
          "Frame: “1 kg is heavier than 100 g.”", "Hold a 1 kg bag and a 100 g weight.", "Circling 100 g. Response: “Which side went down?”",
          say="“Which has more mass? How do you know?”", tools=[{"k": "scale", "mode": "balance"}]),
        N("In this problem we balance 1 kg.", "Ten 100 g weights balance 1 kg, so 1,000 g is equivalent to 1 kg.", ["Count the weights: 10.", "Count 100, 200 ... 1,000.", "Write 1,000."],
          "Frame: “1,000 g is equivalent to 1 kg.”", "Add real 100 g weights one at a time.", "Writing 10. Response: “Each weight is 100 g.”", tools=[CV, NL(0, 1000, 100)]),
        N("In this problem we make 1 kg another way.", "500 + 200 + 200 + 100 = 1,000 g, so the weights make 1 kg.", ["Add 500 and 200: 700.", "Add 200: 900. Add 100: 1,000.", "Circle Yes."],
          "Frame: “500 g + 200 g + 200 g + 100 g = 1,000 g = 1 kg.”", "Use hundred flats for each weight.", "Adding to 900. Response: “Did you add every weight?”",
          student="“It is equivalent to 1 kg.”", tools=[PW(1000, [500, 200, 200, 100])]),
    ],
    "wedo": [
        N("In this problem we count on to 1,000.", "650 to 700 is 50; 700 to 1,000 is 300; 50 + 300 = 350.", ["Jump to 700: 50.", "Jump to 1,000: 300.", "50 + 300 = 350."],
          "Frame: “I need 350 more grams to make 1 kg.”", "Draw the 2 jumps on a number line.", "Writing 450. Response: “Count the jumps again.”", tools=[NL(600, 1000, 50), PW(1000, [650, "?"])]),
        N("In this problem we find half a kilogram.", "1,000 g in 2 equal parts: 500 g each.", ["1 kg = 1,000 g.", "Split into 2.", "Write 500."],
          "Frame: “Half a kilogram is 500 g.”", "Fold a strip in half.", "Writing 2 or 50. Response: “Half of 1,000.”", tools=[PW(1000, [500, 500])]),
        N("In this problem we find a quarter of a kilogram.", "1,000 g in 4 equal parts: 250 g each (half of 500).", ["1,000 in 4 parts.", "Half of half.", "Write 250."],
          "Frame: “A quarter of a kilogram is 250 g.”", "Fold a strip in half, then half again.", "Writing 400. Response: “4 equal parts make 1,000.”", tools=[PW(1000, [250, 250, 250, 250])]),
        N("In this problem we check Tiny's idea.", "The bigger unit takes the smaller number: 1 kg = 1,000 g.", ["Which unit is bigger? kg.", "So 1 kg = 1,000 g.", "Circle False."],
          "Frame: “1 kg is 1,000 g.”", "Hold a 1 kg bag and a paper clip.", "Circling True. Response: “Is 1 gram heavy?”", tools=[CV]),
    ],
    "youdo": [
        N("In this problem we write the fact.", "1 kg is 1,000 g.", ["Remember: kilo means 1,000.", "Write 1,000."],
          "Frame: “1 kg = 1,000 g.”", "Balance 1 kg with 100 g weights.", "Writing 100. Response: “Kilo means 1,000.”", tell="“Kilo means 1,000.”", tools=[CV]),
        N("In this problem we add 2 weights.", "500 + 500 = 1,000 g = 1 kg.", ["Add the weights.", "Is it 1,000?", "Circle Yes."],
          "Frame: “500 g + 500 g = 1 kg.”", "Use hundred flats.", "Circling No. Response: “Add them: 500 + 500.”", tell="“Add, then check: is it 1,000?”", tools=[PW(1000, [500, 500])]),
        N("In this problem we find the missing part.", "The bar is 1,000 g; 400 g is one part, so the other is 600 g.", ["Whole: 1,000.", "Part: 400.", "1,000 − 400 = 600."],
          "Frame: “400 g + 600 g = 1,000 g = 1 kg.”", "Count on in 100s from 400.", "Writing 1,400. Response: “The whole is 1,000.”", tell="“The bar is 1 kg: 1,000 g.”", tools=[PW(1000, [400, "?"])]),
        N("In this problem we add, then count on.", "200 + 200 + 100 = 500 g; 500 more makes 1,000 g.", ["1. Add the weights: 500 g.", "2. Count on to 1,000.", "Write 500."],
          "Frame: “I need 500 more grams to make 1 kg.”", "Use hundred flats on a 1,000 mat.", "Writing 500 for the total only. Response: “How many more to 1,000?”",
          tell="“2 steps: add, then count on.”", tools=[PW(1000, [200, 200, 100, "?"]), GR]),
        N("In this problem we circle all that fit.", "500 + 500 and 250 + 750 make 1,000; 900 and 900 do not.", ["Add each pair.", "Is it 1,000?", "Circle a) and c)."],
          "Frame: “It is equivalent to 1 kg because it is 1,000 g.”", "Check each with hundred flats.", "Circling one only. Response: “Check every one.”",
          tell="“There can be more than 1 answer.”", tools=[NL(0, 1000, 100)]),
        N("In this problem we find a quarter of a kilogram.", "1,000 g in 4 equal parts is 250 g (half of 500).", ["1 kg = 1,000 g.", "Halve: 500. Halve again: 250.", "Circle 250 g."],
          "Frame: “A quarter of a kilogram is 250 g.”", "Fold a strip in half, then half again.", "Circling 4 g or 400 g. Response: “4 equal parts of 1,000.”", tell="“1 kg is 1,000 g first.”", tools=[PW(1000, [250, 250, 250, 250])]),
        N("In this problem we read, then count on.", "The dial shows 750 g; 750 + 250 = 1,000.", ["1. Read the dial: 750 g.", "2. Count on to 1,000.", "Write 250."],
          "Frame: “I need 250 more grams to make 1 kg.”", "Count on a number line: 800, 900, 1,000 then 50 back.", "Writing 750. Response: “How many MORE?”",
          tell="“Read first. Then count on.”", reveals="Reads a scale and counts on. Skip if overloaded.", tools=[G1000(750), NL(700, 1000, 50), GR]),
        N("In this problem we solve a word problem.", "300 + 450 = 750 g of dates; 1,000 − 750 = 250 g more.", ["1. Add: 300 + 450 = 750.", "2. Count on: 750 to 1,000.", "Write 250 g."],
          "Frame: “Noor needs 250 more grams.”", "Draw a bar: 1,000 with parts 300, 450, ?.", "Stopping at 750. Response: “How many MORE to 1 kg?”",
          tell="“2 steps. Write g in the answer.”", reveals="Solves a 2-step mass problem. Skip if overloaded.", tools=[PW(1000, [300, 450, "?"]), GR]),
    ],
    "exit": [
        N("In this problem we find the missing part.", "400 + 600 = 1,000.", ["Count on to 1,000."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 1,400 or 6. Note it.", reveals="Bonds to 1,000 g."),
        N("In this problem we find half and a quarter.", "1,000 ÷ 2 = 500; 1,000 ÷ 4 = 250.", ["Halve.", "Halve again."], "Read the question aloud.",
          "Read aloud.", "Swapping 500 and 250. Note it.", reveals="Knows fractions of a kilogram."),
    ],
})
