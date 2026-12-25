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
    dict(q='<p class="big">93 − 48 =</p>', a="45", slide="93 − 48 = ___", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Write the time.", clock(1, 35, r=96), "{B} p.m."), "1:35", "What time does the clock show? It is the afternoon.", "Time", "last month"),
]

L = dict(
    id="G2_Equivalent_capacities_and_volumes_litres_and_millilitres", warm_h=30, check_h=46,
    tools=["jug", "barmodel", "numberline", "convert", "grid"],
    grade="Grade 2",
    title="Equivalent capacities and volumes (liters and milliliters)",
    slug="g2-equivalent-capacities-and-volumes-litres-and-millilitres",  # old title "Equivalent capacities and volumes (litres and millilitres)" (UK spelling): the slug keeps the live URL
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
        dict(prompt="Find how many more mL make 1 L.", svg=jug(350, n=20, labels=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], lab=L_lab, fs=34, h=560, w=170), work=fr("{B} mL more"), a="650 mL"),
        dict(prompt="Complete.", svg=bar1000([250, 250, 250, 250], whole=LW), work=big("1/4 L = {B} mL"), a="250"),
        dict(prompt="Circle all that make 1 L.", svg=None, work=mc(["500 mL + 500 mL", "600 mL + 300 mL", "200 mL + 800 mL", "450 mL + 450 mL"]),
             a="a) and c)"),
        dict(prompt="Tariq says: “100 mL = 1 L.” Circle True or False.", svg=None, work=TF + fr("1 L = {B} mL"), a="False; 1,000"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=bar1000([500, None], whole=LW), work=fr("500 mL + {B} mL = 1 L"), a="500"),
        dict(stars=1, prompt="Complete.", svg=bar1000([500, 500], whole=LW), work=big("1/2 L = {B} mL"), a="500"),
        dict(stars=1, prompt="Complete.", svg=bottles(["500 mL"] * 2), work=big("2 × 500 mL = {B} mL"), a="1,000"),
        dict(stars=2, prompt="Complete.", svg=None, work=fr("600 mL + {B} mL = 1 L"), a="400"),
        dict(stars=2, prompt="Find how many more mL make 1 L.", svg=jug(450, n=20, labels=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], lab=L_lab, fs=34, h=560, w=170), work=fr("{B} mL more"), a="550 mL"),
        dict(stars=2, wide=True, prompt="Circle all that make 1 L.", svg=None, work=mc(["250 mL + 750 mL", "400 mL + 500 mL", "800 mL + 200 mL", "1,000 mL"]),
             a="a), c) and d)"),
        dict(stars=3, prompt="A bottle has 1 L of water. Sara pours out 200 mL. Then Sara pours out 300 mL. Find how much water is left.", svg=None,
             work=fr("{B} mL"), a="500 mL (200 + 300 = 500; 1,000 − 500 = 500)", **WORK),
        dict(stars=3, prompt="Is 1/4 L the same as 250 mL? Circle True or False. Explain.", svg=None, work=TF + big("1,000 ÷ 4 = {B}"), a="True; 250"),
    ],
    exit=[
        dict(wide=True, prompt="A bottle holds 350 mL. Find how many more mL make 1 L.", svg=None, work=fr("{B} mL"), a="650 mL"),
        dict(wide=True, prompt="Circle all that make 1 L.", svg=None, work=mc(["300 mL + 700 mL", "550 mL + 550 mL", "100 mL + 900 mL"]), a="a) and c)"),
    ],
)
L["student_intro"] = "In this lesson we will make 1 liter with milliliters. We use number bonds to 1,000."
finish_warm(L, WARM4, "Give a ten frame for box 1, a kg scale strip for box 2, grid paper for box 3 and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 9 · Equivalent capacities and volumes (liters and milliliters)"
L["guide_url"] = "https://drive.google.com/file/d/1GjhQ6DDGgnFAwF-SQEXI4JHaTrqMmy3G/view"
L["guide"] = guide(
    one="1 L = 1,000 mL, so amounts in mL that add to 1,000 make 1 liter; we use number bonds to 1,000: “___ mL + ___ mL = 1,000 mL = 1 L.”",
    dnm="1 L is 1,000 mL, not 100 mL (that is the cm and m fact). Use a bond, not counting every mark: 350 + 650 = 1,000.",
    model="A bar model with the whole as 1,000 mL and the parts in mL; a pitcher scale as a number line.",
    avoid="Amounts over 1 liter; decimals; counting up the whole scale when a bond is quicker.",
    strands=["add (fluency)", "mass (last week)", "subtract 2-digit numbers (last term)", "time (last month)"],
    checks=["100 − 30 = 70.", "1 L = 1,000 mL.", "1,000 ÷ 4 = 250."],
    gate="if a student says 100 mL = 1 L, stop and pour ten 100 mL cups into a 1 L pitcher before going on.",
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
    wedo_watch=["<b>Writes the pitcher reading (350):</b> “That is in the pitcher. How much MORE to 1,000?”",
                "<b>Circles 450 + 450:</b> “Add them: is it 1,000?”"],
    stuck="Bonds to 100 first (30 + 70), then ten times bigger. Forced choice: “250 or 500 more?”",
    indep="Check every student's first ★ problem within 2 minutes. A 1 L pitcher, cups and a bar mat at a station. Read each question aloud.",
    skip="Protect: 1 L = 1,000 mL and bonds to 1,000. Leave the word problem and the quarter until bonds are secure.",
    exits=["650 mL: bond to 1,000.", "a) 300 + 700 and c) 100 + 900: bonds to 1,000; 550 + 550 is too much."],
    show="Show 500 mL, 200 mL and 100 mL bottles. “How many ways can you fill a 1 liter pitcher?” (500 + 200 + 200 + 100 ...)",
    stems="“There are 1,000 mL in 1 L.” “___ mL + ___ mL = 1,000 mL = 1 L.” “I need ___ more mL to make 1 L.”",
    support="A 1 L pitcher, 100 mL cups, water, a 1,000 bar mat, base ten flats.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equivalent, liter, milliliter.",
                      point="1,000 mL fill exactly 1 liter, so 1 L and 1,000 mL are equivalent: the same amount of water in 2 units.",
                      ell="Pour ten 100 mL cups into a 1 L pitcher while counting: “1,000 mL, 1 liter”. Students echo.",
                      student="“1,000 mL is equivalent to 1 L.” Rehearse: choral, partner, on your own.",
                      tier2="Students pour 100 mL cups into a 1 L pitcher and count in 100s to 1,000.",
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
          "Frame: “5 × 200 mL = 1,000 mL = 1 L.”", "Pour 5 cups of 200 mL into a 1 L pitcher.", "Writing 205. Response: “5 groups of 200.”",
          say="“How many milliliters are equivalent to 1 liter?”", tools=[PW(1000, [200, 200, 200, 200, 200])]),
        N("In this problem we find the missing part.", "The whole is 1,000 mL; 750 + 250 = 1,000.", ["Whole: 1,000.", "Part: 750.", "Count on: 750 to 1,000 is 250."],
          "Frame: “750 mL + 250 mL = 1,000 mL = 1 L.”", "Count on with base ten flats and rods.", "Writing 350. Response: “Count on from 750.”", tools=[PW(1000, [750, "?"])]),
        N("In this problem a bond to 100 helps.", "30 + 70 = 100, so 300 + 700 = 1,000: the same bond, ten times bigger.", ["Say 30 + 70 = 100.", "Make each ten times bigger.", "Write 700."],
          "Frame: “30 + 70 = 100, so 300 + 700 = 1,000.”", "Show 3 rods and 7 rods, then 3 flats and 7 flats.", "Writing 70. Response: “Hundreds now.”",
          student="“I use the bond to 100.”", tools=[PW(1000, [300, "?"])]),
    ],
    "wedo": [
        N("In this problem we read, then count on.", "The pitcher has 350 mL; 350 + 650 = 1,000, so 650 mL more.", ["1. Read the pitcher: 350 mL.", "2. Bond: 350 + 650 = 1,000.", "Write 650."],
          "Frame: “I need 650 more mL to make 1 L.”", "Use a bar: 1,000 with 350 shaded.", "Writing 350. Response: “How much MORE?”", tools=[JG(350), PW(1000, [350, "?"]), GR]),
        N("In this problem we find a quarter of a liter.", "1,000 mL in 4 equal parts: 250 mL each.", ["1 L = 1,000 mL.", "4 equal parts.", "Write 250."],
          "Frame: “A quarter of a liter is 250 mL.”", "Fold a strip into 4.", "Writing 400. Response: “4 equal parts make 1,000.”", tools=[PW(1000, [250, 250, 250, 250])]),
        N("In this problem we circle all that fit.", "500 + 500 and 200 + 800 make 1,000; 900 and 900 do not.", ["Add each pair.", "Is it 1,000?", "Circle a) and c)."],
          "Frame: “It is equivalent to 1 L because it is 1,000 mL.”", "Check each with flats.", "Circling one only. Response: “Check every one.”", tools=[NL(0, 1000, 100)]),
        N("In this problem we check Tariq's idea.", "1 L is 1,000 mL; 100 mL is only a cup.", ["Remember 1 L = 1,000 mL.", "Circle False.", "Write 1,000."],
          "Frame: “1 L is 1,000 mL, not 100 mL.”", "Pour one 100 mL cup into a 1 L pitcher.", "Circling True. Response: “Does 1 cup fill the pitcher?”", tools=[CV]),
    ],
    "youdo": [
        N("In this problem we find the missing part.", "500 + 500 = 1,000.", ["Whole: 1,000.", "Part: 500.", "Write 500."],
          "Frame: “500 mL + 500 mL = 1 L.”", "Use flats.", "Writing 1,500. Response: “The whole is 1,000.”", tell="“The bar is 1 L: 1,000 mL.”", tools=[PW(1000, [500, "?"])]),
        N("In this problem we find half a liter.", "1,000 mL in 2 equal parts: 500 mL.", ["1 L = 1,000 mL.", "Half of 1,000.", "Write 500."],
          "Frame: “Half a liter is 500 mL.”", "Fold a strip.", "Writing 50. Response: “Half of 1,000.”", tell="“Half means 2 equal parts.”", tools=[PW(1000, [500, 500])]),
        N("In this problem 2 bottles make 1 L.", "2 × 500 mL = 1,000 mL = 1 L.", ["Add 500 and 500.", "Write 1,000."],
          "Frame: “2 × 500 mL = 1,000 mL = 1 L.”", "Pour 2 bottles into a 1 L pitcher.", "Writing 502. Response: “2 groups of 500.”", tell="“2 groups of 500.”", tools=[PW(1000, [500, 500])]),
        N("In this problem we use a bond to 1,000.", "6 + 4 = 10, so 600 + 400 = 1,000.", ["Think 6 + 4 = 10.", "Ten times bigger: 600 + 400.", "Write 400."],
          "Frame: “600 mL + 400 mL = 1 L.”", "Use flats.", "Writing 40. Response: “Hundreds.”", tell="“1 L is 1,000 mL.”", tools=[PW(1000, [600, "?"])]),
        N("In this problem we read, then count on.", "The pitcher has 450 mL; 450 + 550 = 1,000.", ["1. Read the pitcher: 450.", "2. Count on to 1,000.", "Write 550."],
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
        N("In this problem we circle all that make 1 L.", "300 + 700 and 100 + 900 make 1,000 mL; 550 + 550 is 1,100.", ["Add each pair.", "Circle the ones that make 1,000."], "Read the question aloud.",
          "Read aloud.", "Circling 550 + 550 (5 + 5 = 10). Note it.", reveals="Uses bonds to 1,000 mL.", tools=[NL(0, 1000, 100)]),
    ],
})


# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
from lessons import _gd as _gdl
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = str(p.get("guide", "")) + _gdl(support=s)
POUR = lambda a: [f"Pour {a} mL of water into a 1 L pitcher.", "Add 100 mL cups until the water reaches 1 L.", "Count the mL you added."]
BAR = lambda a: ["Draw a bar for 1,000 mL.", f"Shade {a} mL.", f"The gap is 1,000 − {a} = {1000 - a} mL."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Lay out 10 rods: 100.", "Take away 3 rods.", "Count the rods left: 7 tens, 70."], ["Number line 0 to 100 in tens.", "Jump back 30 from 100 to 70."], "“10 tens take away 3 tens is 7 tens.”", [NL(0, 100, 10), {"k": "bundles", "tens": 10, "ones": 0}]),
    (["Pour ten 100 mL cups into a 1 L pitcher.", "Count in 100s: 100, 200 ... 1,000."], ["Draw a pitcher with 10 marks.", "Label each mark 100, 200 ... 1,000."], "“1 L is 1,000 mL.”", [JG(1000), CV]),
    (["Fill a 1 L pitcher and pour it into 4 equal cups.", "Each cup has 250 mL."], ["Draw a bar of 1,000.", "Split it in half: 500, 500. Split again: 250 each."], "“Half of 1,000 is 500. Half of 500 is 250.”", [PW(1000, [250, 250, 250, 250])]),
    (["Pour 5 cups of 200 mL into a 1 L pitcher.", "Count in 200s: 200, 400, 600, 800, 1,000."], ["Draw a bar of 1,000 with 5 equal parts.", "Write 200 in each part."], "“5 × 200 mL fills 1 L.”", [PW(1000, [200, 200, 200, 200, 200]), JG(1000)]),
    (POUR(750), BAR(750), "“750 and 250 make 1,000.”", [JG(750), PW(1000, [750, "?"])]),
    (["Show 3 rods and 7 rods: 100.", "Swap each rod for a flat: 3 flats and 7 flats: 1,000."], ["Number line 0 to 1,000 in hundreds.", "Jump from 300 to 1,000: 7 jumps of 100."], "“Same bond, ten times bigger.”", [PW(1000, [300, "?"]), NL(0, 1000, 100)]),
    (POUR(350), BAR(350), "“350 and 650 make 1,000.”", [JG(350), PW(1000, [350, "?"])]),
    (["Fill a 1 L pitcher. Pour it into 4 equal cups.", "Measure one cup: 250 mL."], ["Draw a bar of 1,000 in 4 equal parts.", "One part is 250."], "“A quarter of a liter is 250 mL.”", [PW(1000, [250, 250, 250, 250]), {"k": "fractionbar", "den": 4, "shaded": 1}]),
    (["Use flats for 100 mL.", "Build each pair with flats (100) and rods (10).", "Keep the pairs that make exactly 10 flats."], ["Number line 0 to 1,000.", "Jump each pair. Circle the ones that land on 1,000."], "“1 L is 1,000 mL: the pair must make 1,000.”", [PW(1000, [500, 500]), PW(1000, [200, 800]), NL(0, 1000, 100)]),
    (["Pour one 100 mL cup into a 1 L pitcher.", "It is nearly empty: 100 mL is not 1 L."], ["Draw a pitcher with 10 marks.", "Shade only 1 mark: 100 mL."], "“10 cups of 100 mL make 1 L.”", [JG(100), CV]),
    (POUR(500), BAR(500), "“500 and 500 make 1,000.”", [JG(500), PW(1000, [500, "?"])]),
    (["Fill a 1 L pitcher. Pour it into 2 equal cups.", "Measure one cup: 500 mL."], ["Draw a bar of 1,000 in 2 equal parts.", "One part is 500."], "“Half a liter is 500 mL.”", [PW(1000, [500, 500]), {"k": "fractionbar", "den": 2, "shaded": 1}]),
    (["Pour 2 bottles of 500 mL into a 1 L pitcher.", "It is full: 1,000 mL."], ["Draw a bar of 1,000 with 2 parts of 500."], "“2 × 500 mL = 1,000 mL = 1 L.”", [PW(1000, [500, 500]), JG(1000)]),
    (["Show 6 flats.", "Add flats to make 10 flats: 4.", "4 flats is 400."], BAR(600), "“6 + 4 = 10, so 600 + 400 = 1,000.”", [PW(1000, [600, "?"]), NL(0, 1000, 100)]),
    (POUR(450), BAR(450), "“450 and 550 make 1,000.”", [JG(450), PW(1000, [450, "?"])]),
    (["Use flats for 100 mL.", "Make 250 + 750, 400 + 500, 800 + 200 and 1,000.", "Keep the ones that make 10 flats."], ["Number line 0 to 1,000.", "Jump each pair. Circle the ones that land on 1,000."], "“There can be more than 1 answer.”", [PW(1000, [250, 750]), PW(1000, [800, 200]), NL(0, 1000, 100)]),
    (["Fill a 1 L pitcher.", "Pour out 200 mL, then 300 mL.", "Read the pitcher: 500 mL left."], ["Draw a bar of 1,000: parts 200, 300 and ?.", "200 + 300 = 500. 1,000 − 500 = 500."], "“She poured out 500 mL. 500 mL is left.”", [PW(1000, [200, 300, "?"]), JG(500)]),
    (["Fill a 1 L pitcher. Pour it into 4 equal cups.", "Measure one cup: 250 mL."], ["Draw a bar of 1,000 in 4 equal parts.", "1,000 ÷ 4 = 250."], "“A quarter of 1,000 mL is 250 mL, so True.”", [PW(1000, [250, 250, 250, 250]), {"k": "fractionbar", "den": 4, "shaded": 1}]),
    (POUR(350), BAR(350), "“350 and 650 make 1,000.”", [JG(350), PW(1000, [350, "?"])]),
    (["Use flats for 100 mL.", "Build each pair with flats (100) and rods (10).", "Keep the ones that make exactly 10 flats."], ["Number line 0 to 1,100.", "Jump each pair: 550 + 550 goes past 1,000."], "“Bonds to 1,000 make 1 L.”", [PW(1000, [300, 700]), PW(1000, [100, 900]), NL(0, 1100, 100)]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gdl(intro="In this box we find 6 + 7.", steps=["Make 10: 6 + 4 = 10.", "3 more: 13.", "Write 13."],
         point="Split 7 into 4 and 3 to make 10 first: 10 and 3 is 13.", ell="Frame: “6 + 7 = ___.”",
         tier2="Use 2 ten frames.", watch="Writing 12. Response: “Count on from 6: 7, 8 ... 13.”",
         tools=[{"k": "tenframe", "count": 6, "count2": 7}],
         support=dict(concrete=["Put 6 and 7 counters on 2 ten frames.", "Move 4 to fill the first frame: 10 and 3."], visual=["Number line 0 to 15.", "Jump 4 from 6 to 10, then 3 to 13."],
                      say="“6 and 4 make 10. 10 and 3 is 13.”", tools=[{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[6, 10, "+4"], [10, 13, "+3"]]}])),
    _gdl(intro="In this box we read a mass scale.", steps=["Find 1 kg and 2 kg.", "10 steps between: each is 100 g.", "Count 4 steps: 1 kg 400 g."],
         point="1 kg is 1,000 g, so 10 equal steps are 100 g each; the arrow is 4 steps past 1 kg.", ell="Frame: “The mass is ___ kg ___ g.”",
         tier2="Count the steps with a finger.", watch="Writing 1 kg 4 g. Response: “Each step is 100 g.”",
         tools=[{"k": "scale", "mode": "dial", "value": 1400, "max": 2000, "step": 100, "minor": 1, "unit": "g"}],
         support=dict(concrete=["Put a 1 kg bag and four 100 g weights on a scale.", "Count: 1 kg, then 100, 200, 300, 400 g."], visual=["Draw the line 1 kg to 2 kg with 10 steps.", "Label the steps 100 g, 200 g ... Find the arrow."],
                      say="“1 kg and 4 hundred grams.”", tools=[{"k": "scale", "mode": "dial", "value": 1400, "max": 2000, "step": 100, "minor": 1, "unit": "g"}])),
    _gdl(intro="In this box we find 93 − 48.", steps=["Subtract 40: 93 − 40 = 53.", "Subtract 8: 53 − 3 = 50, 50 − 5 = 45.", "Write 45."],
         point="Take the tens, then the ones; crossing the ten in 2 small jumps keeps it easy.", ell="Frame: “93 − 48 = ___.”",
         tier2="Build 93 with base 10; exchange a ten for 10 ones.", watch="Writing 55 (8 − 3). Response: “3 take away 8? Exchange a ten.”",
         tools=[{"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[93, 53, "−40"], [53, 50, "−3"], [50, 45, "−5"]]}, {"k": "column", "op": "-", "a": 93, "b": 48}],
         support=dict(concrete=["Build 93: 9 rods, 3 cubes.", "Take away 4 rods. Exchange 1 rod for 10 cubes.", "Take away 8 cubes: 4 rods and 5 cubes."], visual=["Open number line.", "Jump back 40 to 53, 3 to 50, 5 to 45."],
                      say="“93 take away 48 is 45.”", tools=[{"k": "bundles", "tens": 9, "ones": 3}])),
    _gdl(intro="In this box we read the time.", steps=["The short hand is past 1.", "The long hand is on 7: count in 5s to 35.", "Write 1:35."],
         point="The minute hand on 7 means 7 jumps of 5 minutes: 35 minutes past 1.", ell="Frame: “It is ___ : ___.”",
         tier2="Count in 5s around the clock.", watch="Writing 7:05 (swaps the hands). Response: “The short hand tells the hour.”",
         tools=[{"k": "clock", "time": "1:35"}],
         support=dict(concrete=["Set a clock to 1:35.", "Move the long hand from 12, counting in 5s to 7: 35."], visual=["Draw a clock.", "Write 5, 10 ... 35 to the 7."],
                      say="“35 minutes past 1: 1:35.”", tools=[{"k": "clock", "time": "1:35"}])),
]

# every problem gets a Tools row: problems without one take the pre-loaded tools of their support card
import re as _re
for _k in ("prereq", "ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        _g = str(_p.get("guide", ""))
        if "data-tools" not in _g.split("<details")[0]:
            _m = _re.search(r'<details class="gsupport"><summary>[^<]*</summary><div class="gtools" data-tools="([^"]*)"', _g)
            if _m: _p["guide"] = f'<div class="gtools" data-tools="{_m.group(1)}"></div>' + _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Converting liters and milliliters is Grade 4 (4.MD.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 7 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 6, 'count2': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 kg ___ g.', 'choices': [399, 400, 401], 'answer': 400, 'card': 'number'}], correct_when='Says 1 kg 400 g (or holds up 1 and 400): 1 kg 400 g', tool={'k': 'scale', 'mode': 'dial', 'value': 1400, 'max': 2000, 'step': 100, 'minor': 1, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 93 − 48 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'numberline', 'from': 40, 'to': 100, 'step': 10, 'labels': 'all', 'open': True, 'jumps': [[93, 53, '−40'], [53, 50, '−3'], [50, 45, '−5']]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['1:30', '1:35', '1:40'], answer='1:35', correct_when='Points to or taps 1:35: 1:35', tool={'k': 'clock', 'time': '1:35'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 30 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'convert', 'pair': 'l-ml', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 ÷ 4 with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 (number cards, arrow cards or base ten): 250', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [250, 250, 250, 250], 'unit': 'mL'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 200 with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [200, 200, 200, 200, 200], 'unit': 'mL'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 (number cards, arrow cards or base ten): 250', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [750, '?'], 'unit': 'mL'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 (number cards, arrow cards or base ten): 700', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [300, '?'], 'unit': 'mL'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[640, 650, 660], answer=650, correct_when='Shows 650 mL (number cards, arrow cards or base ten): 650 mL', tool={'k': 'jug', 'value': 350, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 (number cards, arrow cards or base ten): 250', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [250, 250, 250, 250], 'unit': 'mL'}),
        dict(mode='tap', card='word', prompt='Point to all that make 1 L.', choices=['500 mL + 500 mL', '600 mL + 300 mL', '200 mL + 800 mL', '450 mL + 450 mL'], answers=['500 mL + 500 mL', '200 mL + 800 mL'], correct_when='Points to a) and c)', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False; 1,000', tool={'k': 'convert', 'pair': 'l-ml', 'rows': [1]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 (number cards, arrow cards or base ten): 500', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [500, '?'], 'unit': 'mL'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 (number cards, arrow cards or base ten): 500', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [500, 500], 'unit': 'mL'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 500 with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [500, 500], 'unit': 'mL'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 (number cards, arrow cards or base ten): 400', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [600, '?'], 'unit': 'mL'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[540, 550, 560], answer=550, correct_when='Shows 550 mL (number cards, arrow cards or base ten): 550 mL', tool={'k': 'jug', 'value': 450, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'ml'}),
        dict(mode='tap', card='word', prompt='Point to all that make 1 L.', choices=['250 mL + 750 mL', '400 mL + 500 mL', '800 mL + 200 mL', '1,000 mL'], answers=['250 mL + 750 mL', '800 mL + 200 mL', '1,000 mL'], correct_when='Points to a), c) and d)', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 mL (number cards, arrow cards or base ten): 500 mL (200 + 300 = 500; 1,000 − 500 = 500)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [200, 300, '?'], 'unit': 'mL'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True; 250', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [250, 250, 250, 250], 'unit': 'mL'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[640, 650, 660], answer=650, correct_when='Shows 650 mL (number cards, arrow cards or base ten): 650 mL', tool={'k': 'jug', 'value': 350, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'ml'}),
        dict(mode='tap', card='word', prompt='Point to all that make 1 L.', choices=['300 mL + 700 mL', '550 mL + 550 mL', '100 mL + 900 mL'], answers=['300 mL + 700 mL', '100 mL + 900 mL'], correct_when='Points to a) and c)', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
    ],
})

# g2-sheet-pictures (5 Dec): the picture the child reads prints large on paper, as on the slide (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 60, 160, which=[('wedo', 0)])
