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


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, BAR_PW, CONV, NLJ, PV, EQG, ARR, CLK  # noqa: E402


def _bp(parts):
    return BAR_PW(1000, parts, "g")


def _dial(v):
    return {"k": "scale", "mode": "dial", "value": v, "max": 1000, "step": 100, "minor": 2, "unit": "g"}


def _to1(a):
    return S([f"Put {a} g on a kitchen scale (rice or cubes).", f"Add more until it shows 1,000 g. How much did you add? {1000 - a} g."],
             [f"Draw a bar of 1,000 g. Shade {a} g.", "Count on in 100s to 1,000."], "“1 kg is 1,000 g. The 2 parts make 1,000.”",
             [_bp([a, "?"]), NLJ(0, 1000, 100, [[a, 1000, f"+{1000 - a}"]], labels=[0, a, 1000])])


close_gaps(L, {
    "prereq": [
        S(["Put out 10 flats: 1,000. Take away 6 flats.", "4 flats are left: 400."], ["Draw a line 0 to 1,000 in 100s. Jump from 600 to 1,000."], "“6 and 4 make 10, so 600 and 400 make 1,000.”", [NLJ(0, 1000, 100, [[600, 1000, "+400"]])]),
        S(["Share 10 flats into 2 equal groups: 5 flats each."], ["Draw a bar of 1,000. Split it into 2 equal parts."], "“Half of 10 is 5, so half of 1,000 is 500.”", [_bp([500, 500])]),
        S(["Put out 7 flats. Add 1 at a time: 8, 9, 10 flats.", "10 hundreds is 1,000."], ["Draw a line in 100s. Jump 100 from 900."], "“10 hundreds make 1,000.”", [NLJ(0, 1000, 100, [[900, 1000, "+100"]]), PV(1000)]),
    ],
    "ido": [
        S(["Hold a 1 kg bag of rice and a 100 g pack.", "Put them on a balance: 1 kg goes down."], ["Draw 1 kg as 10 blocks of 100 g. 100 g is 1 block."], "“1 kg is 1,000 g, more than 100 g.”", [{"k": "scale", "mode": "balance"}, CONV("kg-g", [1])]),
        S(["Put ten 100 g weights on a scale, one at a time.", "Count in 100s: 1,000 g."], ["Draw 10 blocks of 100 g. Count in 100s."], "“10 hundreds make 1,000.”", [CONV("kg-g", [1]), NLJ(0, 1000, 100, [[i * 100, i * 100 + 100, ""] for i in range(10)])]),
        S(["Put the weights on a scale: 500, 200, 200, 100.", "It shows 1,000 g."], ["Draw a 1,000 g bar. Fill it with the 4 parts."], "“Do the parts fill the bar?”", [_bp([500, 200, 200, 100])]),
    ],
    "wedo": [
        _to1(650),
        S(["Share 1 kg of rice into 2 equal bags. Weigh one: 500 g."], ["Draw a 1,000 g bar. Split it in 2."], "“Half of 1,000 g is 500 g.”", [_bp([500, 500])]),
        S(["Share 1 kg of rice into 4 equal bags. Weigh one: 250 g."], ["Draw a 1,000 g bar. Split it in 4."], "“Half of 500 is 250.”", [_bp([250, 250, 250, 250])]),
        S(["Hold a 1 kg bag. It is 1,000 g, not 1 g."], ["Draw 1 kg as 10 blocks of 100 g."], "“1 kg is 1,000 g.”", [CONV("kg-g", [1])]),
    ],
    "youdo": [
        S(["Put ten 100 g weights on a scale.", "It shows 1 kg."], ["Draw 10 blocks of 100 g. Count in 100s."], "“10 hundreds make 1,000.”", [CONV("kg-g", [1])]),
        S(["Put the 2 weights on a scale: 1,000 g."], ["Draw a 1,000 g bar. Fill it with 500 and 500."], "“2 halves make 1 kg.”", [_bp([500, 500])]),
        _to1(400),
        S(["Put the weights on a scale: 200, 200, 100 is 500 g.", "Add weights to 1,000 g: 500 g more."], ["Draw a 1,000 g bar. Fill in the parts. What is left?"], "“The parts make 1,000.”", [_bp([200, 200, 100, "?"])]),
        S(["Add each pair on a scale. Does it show 1,000 g?"], ["Add the hundreds first. Then the rest."], "“Exactly 1,000: 1 kg.”", [_bp([500, 500]), _bp([250, 750])]),
        S(["Share 1 kg of rice into 4 equal bags. Weigh one: 250 g."], ["Draw a 1,000 g bar. Split it in 4."], "“1 quarter of 1,000 g is 250 g.”", [_bp([250, 250, 250, 250])]),
        S(["Set a scale to 750 g. Add rice to 1,000 g.", "How much did you add? 250 g."], ["Draw the dial. Count on from 750 to 1,000."], "“Count on to 1,000.”", [_dial(750), NLJ(700, 1000, 50, [[750, 1000, "+250"]])]),
        S(["Put 300 g and 450 g on a scale: 750 g.", "Add rice to 1,000 g: 250 g more."], ["Draw a 1,000 g bar: 300, 450 and ?."], "“Add first. Then count on to 1,000.”", [_bp([300, 450, "?"])]),
    ],
    "exit": [
        _to1(400),
        S(["Share 1 kg of rice into 2 bags, then into 4 bags.", "Weigh one: 500 g, then 250 g."], ["Draw a 1,000 g bar. Split it in 2, then in 4."], "“Half is 500 g. A quarter is 250 g.”", [_bp([500, 500]), _bp([250, 250, 250, 250])]),
    ],
}, [
    dict(intro="In this box we find 2 × 8.", steps=["2 groups of 8.", "Double 8: 16."], point="2 × 8 is double 8.",
         ell="Frame: “2 groups of 8 is ___.”", tier2="Use 2 ten frames of 8.", watch="Writing 10 (adds). Response: “2 groups of 8.”", tools=[EQG(2, 8)],
         support=S(["Make 2 towers of 8 cubes. Count all: 16."], ["Draw 2 rows of 8 dots."], "“Double 8 is 16.”", [ARR(2, 8)])),
    dict(intro="In this box we read the time.", steps=["The short hand is just past 11: 11.", "The long hand is on 1: 5 minutes.", "Write 11:05."], point="The long hand on 1 is 5 minutes past.",
         ell="Frame: “It is ___ in the morning.”", tier2="Count in 5s round a clock.", watch="Writing 1:55. Response: “Which hand is short?”", tools=[CLK("11:05")],
         support=S(["Set a clock to 11:00. Move the long hand to 1: 5 minutes."], ["Draw the clock. Write 5 by the 1."], "“Long hand on 1: 5 past.”", [CLK("11:05")])),
    dict(intro="In this box we add 300 + 400.", steps=["3 hundreds and 4 hundreds.", "7 hundreds: 700."], point="Add hundreds like ones: 3 + 4 = 7.",
         ell="Frame: “3 hundreds and 4 hundreds is ___.”", tier2="Use flats.", watch="Writing 7. Response: “7 hundreds. Write 700.”", tools=[PV(700)],
         support=S(["Put out 3 flats and 4 flats. Count in 100s."], ["Draw 3 squares and 4 squares."], "“7 hundreds is 700.”", [PV(700)])),
    dict(intro="In this box we read a scale.", steps=["Find the numbers: 0, 100, 200 ...", "The pointer is on 600.", "Write 600 g."], point="Read the number the pointer points to.",
         ell="Frame: “The mass is ___ g.”", tier2="Count in 100s round the dial.", watch="Writing 6. Response: “Read the whole number: 600.”", tools=[_dial(600)],
         support=S(["Put a 600 g bag on a kitchen scale. Read the pointer."], ["Draw the dial. Count in 100s to the pointer."], "“Count in 100s to the pointer.”", [_dial(600)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Converting kilograms and grams is Grade 4 (4.MD.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 8 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'equalgroups', 'groups': 2, 'each': 8, 'total': 16}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['11:00', '11:05', '11:10'], answer='11:05', correct_when='Points to or taps 11:05: 11:05', tool={'k': 'clock', 'time': '11:05'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 + 400 with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 (number cards, arrow cards or base ten): 700', tool={'k': 'pvchart', 'digits': 700}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 (number cards, arrow cards or base ten): 600', tool={'k': 'scale', 'mode': 'dial', 'value': 600, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 − 600 with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 (number cards, arrow cards or base ten): 400', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 (number cards, arrow cards or base ten): 500', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [500, 500], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 kg (fingers or the 1 card): 1 kg', tool={'k': 'scale', 'mode': 'balance'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 100 with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000 g', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1]}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[900, 1000, 1100], answer=1000, correct_when='Points to or taps 1000: 1,000; Yes', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [500, 200, 200, 100], 'unit': 'g'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[340, 350, 360], answer=350, correct_when='Shows 350 (number cards, arrow cards or base ten): 350', tool={'k': 'numberline', 'from': 600, 'to': 1000, 'step': 50}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 (number cards, arrow cards or base ten): 500', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [500, 500], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 (number cards, arrow cards or base ten): 250', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [250, 250, 250, 250], 'unit': 'g'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False; 1,000', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do the weights make 1 kg?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (500 + 500 = 1,000)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [500, 500], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 (number cards, arrow cards or base ten): 600', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [400, '?'], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 g (number cards, arrow cards or base ten): 500 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [200, 200, 100, '?'], 'unit': 'g'}),
        dict(mode='tap', card='word', prompt='Point to all that make 1 kg.', choices=['500 g + 500 g', '700 g + 200 g', '250 g + 750 g', '600 g + 300 g'], answers=['500 g + 500 g', '250 g + 750 g'], correct_when='Points to a) and c)', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['25 g', '250 g', '400 g', '4 g'], answer='250 g', correct_when='Points to or taps 250 g: b) 250 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [250, 250, 250, 250], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 g (number cards, arrow cards or base ten): 250 g', tool={'k': 'scale', 'mode': 'dial', 'value': 750, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show how many more grams make 1 kg with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 g (number cards, arrow cards or base ten): 250 g (300 + 450 = 750; 1,000 − 750 = 250)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [300, 450, '?'], 'unit': 'g'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 (number cards, arrow cards or base ten): 600'),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}, {'prompt': '500 and ___.', 'choices': [249, 250, 251], 'answer': 250, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 500; 250'),
    ],
})
