"""Grade 1 · Measure in liters (US spelling in the title and text; the WRM step is "Measure in litres").
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 7 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Milliliters make too many for a big container, so we use a bigger unit: the
liter (L). Read a liter scale: find what each line is worth first (1, 2, 5 or 10 liters), then read the level; read
halfway between 2 lines; total equal bottles; capacity from a half-full bucket; choose liters for big amounts and
milliliters for small ones. All numbers 100 or less; no 1 L = 1,000 mL yet. Pictures are our own: buckets with a liter
scale and plain bottles. Test formats practiced: multiple choice, True / False with "Explain", shade a scale.
Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, jug, beaker)
from defs._yb46 import glasses
from defs._yb47 import bottles

JG = lambda v, mx, st: {"k": "jug", "value": v, "max": mx, "step": st, "minor": 1, "unit": "l"}


_K = [0]


def B(v, maxv=10, n=10, labels=None, **k):
    """a bucket with a liter scale: n equal lines from 0 to maxv liters, numbers on `labels` (mark indexes; "all").
    Each bucket is 1 px wider than the last so the sheet does not size every bucket on a page as one picture."""
    _K[0] += 1
    return jug(v, maxv=maxv, n=n, labels=labels, unit="L", fs=34, w=140 + _K[0], **k)


LINE = lambda: frs("Line = {B} L", "Volume = {B} L")
VOL = fr("{B} L")

WARM4 = [
    calc("8 + 7 =", "15", "Add within 20", "fluency"),
    Wm(wq("A car is 30 g. A ball is 50 g. Find the total mass.") + fr("{B} g"), "80 g", "A car is 30 g. A ball is 50 g. Total mass?", "Mass", "last week"),
    Wm(wq("Count in 5s: 5, 10, 15. What comes next? Circle it.") + mc(["16", "20", "25"]), "b) 20", "Count in 5s: 5, 10, 15, ___", "Count in 5s", "last month"),
    calc("16 − 5 =", "11", "Subtract within 20", "last term"),
]

L = dict(
    id="G1_Measure_in_litres", warm_h=30, check_h=46,
    tools=["jug", "numberline", "counters"],
    grade="Grade 1",
    title="Measure in liters",
    slug="g1-measure-in-litres",  # old title "Measure in litres" (UK spelling): the slug keeps the live URL
    ican="I can measure volume in liters. I find what each line is worth.",
    ccss="3.MD.A.2",
    wrm="WRM Year 2 · Spring Block 4 · Step 7",
    prereq=[
        dict(q=wq("Read the volume.", beaker(40, h=200, w=200)) + fr("{B} mL"), a="40 mL", slide="Read the volume in milliliters."),
        dict(q=wq("Count in 2s: 2, 4, 6. What comes next? Circle it.") + mc(["7", "8", "10"]), a="b) 8", slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=wq("Circle the full glass.", glasses([1, 0.4], labels="AB", s=0.8)) + choices(["A", "B"]), a="A", slide="Which glass is full?"),
    ],
    intro=dict(
        vocab=[("liter", "a unit for a lot of liquid. We write L."), ("capacity", "the most a container can hold"),
               ("volume", "how much liquid is in it now")],
        svg=B(6, labels=[2, 4, 6, 8, 10]),
        rule="Liters (L) measure big amounts of liquid. Find what each line is worth. Then read the level of the water.",
        stem="Each line is worth ___ L. The volume of water is ___ L.",
    ),
    ido=[
        dict(prompt="Read the volume.", svg=B(2, maxv=5, n=5, labels="all"), work=VOL, a="2 L",
             notes="The lines go up in 1 liter: 1, 2, 3, 4, 5. The water is on the 2 line. The volume is 2 L."),
        dict(prompt="Read the volume.", svg=B(8, n=5, labels="all"), work=LINE(), a="2 L; 8 L",
             notes="The numbers go 2, 4, 6. Each line is worth 2 liters. The water is on the 8 line: 8 L."),
        dict(prompt="Read the volume.", svg=B(3, n=5, labels="all"), work=VOL, a="3 L",
             notes="Each line is worth 2 L. The water is halfway between 2 and 4. Halfway is 3: 3 L."),
    ],
    wedo=[
        dict(prompt="Read the volume.", svg=B(15, maxv=20, n=4, labels="all"), work=LINE(), a="5 L; 15 L"),
        dict(prompt="Each bottle holds 2 L. Find the total.", svg=bottles(["2 L"] * 4, s=1.1, fs=28), work=frs("2, 4, 6, {B}", "{B} L"), a="8; 8 L"),
        dict(prompt="Rania says: “I measure a can of juice in liters.” Circle True or False.", work=TF + fr("A can is {B}. I use milliliters."),
             a="small · False"),
        dict(prompt="The bucket is half full. It has 3 L of water. Find the capacity of the bucket.", svg=B(3, maxv=6, n=6, labels=[3]),
             work=fr("The capacity is {B} L."), a="6 L"),
    ],
    youdo=[
        dict(stars=1, prompt="Read the volume.", svg=B(4, maxv=5, n=5, labels="all"), work=VOL, a="4 L"),
        dict(stars=1, prompt="Read the volume.", svg=B(7, labels=[2, 4, 6, 8, 10]), work=VOL, a="7 L"),
        dict(stars=1, prompt="Which holds about 1 liter? Circle it.", work=mc(["a spoon", "a big bottle", "a bath"]), a="b) a big bottle"),
        dict(stars=2, prompt="Read the volume.", svg=B(14, maxv=20, n=10, labels=[5, 10]), work=LINE(), a="2 L; 14 L"),
        dict(stars=2, prompt="Read the volume.", svg=B(35, maxv=50, n=5, labels="all"), work=VOL, a="35 L (halfway between 30 and 40)"),
        dict(stars=2, prompt="Each bottle holds 10 L. Find the total.", svg=bottles(["10 L"] * 3, s=1.1, fs=28), work=VOL, a="30 L"),
        dict(stars=3, prompt="Shade the bucket to show 6 L.", svg=B(None, n=5, labels="all", write=True), work="", a="Shade up to the 6 L line (the 3rd line)."),
        dict(stars=3, prompt="Khadija says: “Each line is worth 1 L, so the water is 3 L.” Circle True or False. Explain why.",
             svg=B(6, n=5, labels=[5]), work=TF + LINE(), a="False. Each line is worth 2 L, so the volume is 6 L."),
    ],
    exit=[
        dict(prompt="Each line is worth 2 L. Read the volume.", svg=B(4, n=5, labels="all"), work=VOL, a="4 L"),
        dict(prompt="Would you measure a bath in liters or milliliters? Circle it.", work=choices(["liters", "milliliters"]), a="liters"),
    ],
)
L["student_intro"] = "In this lesson we will measure liquid in liters. We find what each line is worth, then read the level."
finish_warm(L, WARM4, "Give cubes for box 1, a dial scale picture for box 2, a number line in 5s for box 3 and a ten frame for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 7 · Measure in liters"
L["guide_url"] = "https://drive.google.com/file/d/1tsrI5Ozt4g53ZzWoq-YbdazlGO-Aio0G/view"
L["guide"] = guide(
    one="Liters measure big amounts of liquid; read the liter scale by finding what each line is worth first: “Each line is worth ___ L. The volume of ___ in the ___ is ___ liters.”",
    dnm="not every scale goes up in 1: read 2 numbers and count the lines between them first. Liters for big amounts, milliliters for small.",
    model="A bucket or big pitcher with a liter scale; real 1 L and 2 L bottles beside a small can.",
    avoid="1 L = 1,000 mL and changing units; numbers over 100; reading the top of the bucket instead of the water.",
    strands=["add within 20 (fluency)", "mass (last week)", "count in 5s (last month)", "subtract within 20 (last term)"],
    checks=["40 mL on a beaker.", "2, 4, 6, 8.", "A full glass."],
    gate="if a child cannot say what each line is worth (“each line is 2 liters”), stop and read liter scales together, counting up from 0.",
    vocab=[("liter", "a unit for a lot of liquid. We write L."), ("capacity", "the most a container can hold"),
           ("volume", "how much liquid is in it now")],
    words=["“How much is each line worth? Count in 2s.”", "“Is it big or small: liters or milliliters?”",
           "“Half full is 3 liters, so the capacity is ...?”", "“The volume of water in the bucket is ___ liters.”"],
    routine="Find 2 numbers. Count the lines between them. Say what each line is worth. Find the water. Read it. Say L.",
    route=["A bucket of milliliters is too many: we need liters.", "Show real 1 L and 2 L bottles.", "Read a scale in 1s (2 L).",
           "Say the interval first: each line is 2 L (8 L).", "Read halfway between 2 lines (3 L).", "Total bottles; capacity from half full."],
    ido_watch=["<b>Reads 4 for 8 L (counts lines):</b> “Each line is worth 2. Count 2, 4, 6, 8.”", "<b>Says 2 or 4 for 3 L:</b> “The water is between. What is halfway?”"],
    talk="Partner A says what each line is worth. Partner B reads the level: “The volume is ___ L.” Swap.",
    wedo_watch=["<b>Counts bottles (4):</b> “Each bottle is 2 L. Count in 2s.”", "<b>Says the capacity is 3 L:</b> “3 L is half. What is the full amount?”"],
    stuck="Cover all but 2 numbered lines. “Is it 1 or 2 between them?” Then count up from 0 with a finger.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Real bottles and a bucket at a station.",
    skip="Protect: find what each line is worth and read on a line. Leave halfway (★★ 5) and shading (★★★ 7) until on-line reading is secure.",
    exits=["4 L: lines worth 2.", "Liters: a bath is a big amount."],
    show="Show Rania's can: “Should we measure a can of juice in liters? Why?” False: a can is small, use milliliters.",
    stems="“Each line is worth ___ L.” “The volume is ___ L.” “The capacity is ___ L.” “I use liters because it is a big amount.”",
    support="A bucket with a liter scale, 1 L and 2 L bottles, water or rice, a number line in 2s and 5s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: liter, capacity and volume.",
                      point="A liter is a big unit, so big containers need fewer of them. The capacity is the most the bucket can hold (10 L); the volume is the water in it now (6 L).",
                      ell="Hold a 1 L bottle: “1 liter.” Point to the top line: “capacity”; point to the water: “volume”. Students echo.",
                      student="“The volume of water in the bucket is 6 liters.” Choral, partner, alone.",
                      tier2="Pour 1 L bottles into a bucket one at a time and count the liters.",
                      watch="Students who say capacity for the water. Response: “Is the bucket full? The water now is the volume.”")

attach(L, {
    "prereq": [
        N("In this problem we read milliliters.", "The lines go up in 10: the water is on 40 mL.", ["Count up in 10s.", "40 mL."], "Frame: “The volume is ___ mL.”",
          "Finger on the water line.", "Reading 50 (the line above). Response: “Which line does the water touch?”", tools=[{"k": "jug", "value": 40, "max": 100, "step": 10, "minor": 1, "unit": "ml"}]),
        N("In this problem we count in 2s.", "Count on 2 each time: 8.", ["2, 4, 6, 8."], "Choral count.", "Number line in 2s.",
          "Writing 7. Response: “Each jump is 2.”", tools=[{"k": "numberline", "from": 0, "to": 10, "step": 2}]),
        N("In this problem we find full.", "Full means no more liquid can go in: A.", ["Look at the top.", "Circle A."], "Frame: “A is full.”",
          "Fill a real cup.", "Circling B. Response: “Can more water go in?”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0.4]}]),
    ],
    "ido": [
        N("In this problem we read a scale in 1s.", "The lines go 1, 2, 3, 4, 5 liters. The water is on 2: 2 L.", ["Count the lines: 1, 2.", "The water is on 2.", "2 L."],
          "Frame: “The volume is ___ L.”", "Pour 2 bottles of 1 L into a bucket.", "Reading 5 (the top). Response: “Find the water, not the top.”",
          say="“How much is each line worth?”", tools=[JG(2, 5, 1)]),
        N("In this problem the lines go up in 2s.", "The numbers are 2, 4, 6, 8, 10: each line is worth 2 liters. The water is on 8: 8 L.",
          ["Read 2 numbers: 2 and 4.", "Each line is 2 L.", "Count 2, 4, 6, 8."], "Frame: “Each line is worth 2 L.”",
          "Count in 2s on fingers.", "Reading 4 (counted lines). Response: “Each line is worth 2.”", tools=[JG(8, 10, 2)]),
        N("In this problem we read between lines.", "The water is halfway between 2 and 4. Halfway between 2 and 4 is 3: 3 L.",
          ["Find the lines below and above: 2 and 4.", "It is halfway.", "3 L."], "Frame: “Halfway between 2 and 4 is 3.”",
          "Number line 0 to 4.", "Reading 2 or 4. Response: “Is the water on a line?”", tools=[JG(3, 10, 2)]),
    ],
    "wedo": [
        N("In this problem the lines go up in 5s.", "5, 10, 15, 20: each line is worth 5 L. The water is on 15: 15 L.", ["Each line is 5 L.", "Count 5, 10, 15."],
          "Frame: “Each line is worth 5 L.”", "Count in 5s on fingers.", "Reading 3 (counted lines). Response: “Count in 5s.”", tools=[JG(15, 20, 5)]),
        N("In this problem we total liters.", "4 bottles of 2 L: 2, 4, 6, 8 L.", ["Touch each bottle.", "Count in 2s.", "8 L."],
          "Frame: “4 bottles of 2 L is 8 L.”", "Real 2 L bottles.", "Writing 4 (counted bottles). Response: “Count the liters, not the bottles.”",
          tools=[{"k": "numberline", "from": 0, "to": 10, "step": 2}]),
        N("In this problem we choose the unit.", "A can is small. Liters are for big amounts, so a can is measured in milliliters.",
          ["Is a can big or small?", "Small: milliliters.", "Circle False."], "Frame: “A can is small. I use milliliters.”",
          "Hold a can next to a 2 L bottle.", "Circling True. Response: “Is a can bigger than a big bottle?”"),
        N("In this problem we find capacity.", "Half full is 3 L. Full is 2 halves: 3 + 3 = 6 L. That is the capacity.",
          ["The water is half: 3 L.", "Full is 2 halves.", "3 + 3 = 6 L."], "Frame: “The capacity is ___ L.”",
          "Fill a half full bucket to the top with the same again.", "Writing 3. Response: “Is the bucket full? What is the most it holds?”",
          tools=[JG(3, 6, 1)]),
    ],
    "youdo": [
        N("In this problem we read a scale in 1s.", "Lines in 1s: the water is on 4: 4 L.", ["1. Count up from 0.", "2. Stop at the water.", "3. Write L."],
          "Frame: “The volume is ___ L.”", "Finger on each line.", "Reading 5. Response: “Find the water line.”",
          tell="“Count up from 0.”", tools=[JG(4, 5, 1)]),
        N("In this problem not every line has a number.", "Numbers 2, 4, 6: each line is 1 L. The water is 1 line above 6: 7 L.",
          ["1. Each line is 1 L.", "2. 6, then 7.", "3. 7 L."], "Frame: “The volume is ___ L.”", "Count every line from 0.",
          "Reading 8 (next number). Response: “Count the lines between 6 and 8.”", tell="“Check what each line is worth.”", tools=[JG(7, 10, 1)]),
        N("In this problem we choose a size.", "1 liter is a big bottle of water. A spoon is much less; a bath is much more.",
          ["1. Picture each one.", "2. Which is about 1 L?", "3. Circle b)."], "Frame: “A big bottle holds about 1 liter.”",
          "Show a real 1 L bottle.", "Circling a bath. Response: “A bath holds many bottles.”", tell="“Think: big or small?”"),
        N("In this problem the lines go up in 2s.", "5 lines from 0 to 10: each is 2 L. The water is 2 lines above 10: 14 L.",
          ["1. 0 to 10 is 5 lines: 2 L each.", "2. 10, 12, 14.", "3. 14 L."], "Frame: “Each line is worth 2 L.”",
          "Count in 2s from 0 with a finger.", "Reading 12 or 7. Response: “Count in 2s.”", tell="“Find what each line is worth first.”",
          tools=[JG(14, 20, 2)]),
        N("In this problem we read halfway.", "Lines in 10s. The water is halfway between 30 and 40: 35 L.", ["1. Lines are 10 L.", "2. Between 30 and 40.", "3. Halfway is 35 L."],
          "Frame: “Halfway between 30 and 40 is ___.”", "Number line 30 to 40.", "Reading 30 or 40. Response: “Is it on a line?”",
          tell="“Look: on a line or between?”", tools=[JG(35, 50, 10)]),
        N("In this problem we total liters.", "3 bottles of 10 L: 10, 20, 30 L.", ["1. Touch each bottle.", "2. Count in 10s.", "3. 30 L."],
          "Frame: “3 lots of 10 L is ___ L.”", "Ten rods.", "Writing 3 or 13. Response: “Count the liters.”", tell="“Count in 10s.”"),
        N("In this problem we shade a scale.", "Each line is 2 L. 6 L is the 3rd line: 2, 4, 6. Shade up to it.",
          ["1. Each line is 2 L.", "2. Count 2, 4, 6.", "3. Shade up to that line."], "Frame: “6 L is the 3rd line.”",
          "Finger walk up the lines.", "Shading to the 6th line. Response: “Each line is 2, not 1.”", tell="“Shade from the bottom.”",
          tools=[JG(6, 10, 2)], reveals="Uses the interval to place a volume."),
        N("In this problem we check Khadija's reading.", "The top is 10 L and there are 5 lines, so each line is 2 L. The water is on the 3rd line: 6 L.",
          ["1. 10 L in 5 lines: 2 L each.", "2. 2, 4, 6.", "3. Circle False."], "Frame: “Each line is worth 2 L. The volume is 6 L.”",
          "Count in 2s up the lines.", "Circling True. Response: “Count in 1s to 10: do you get 5 lines?”", tell="“Check what each line is worth.”",
          reveals="Finds the interval before reading."),
    ],
    "exit": [
        N("In this problem we read a scale in 2s.", "2, 4: 4 L.", ["Count in 2s to the water."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 2 (counted lines). Note it.", reveals="Finds the interval and reads.", tools=[JG(4, 10, 2)]),
        N("In this problem we choose the unit.", "A bath is big: liters.", ["Big amount: liters."], "Read the question aloud.", "Read aloud.",
          "Circling milliliters. Note it.", reveals="Chooses a sensible unit."),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)



def READ(v, mx, st, mid=False):
    c = ["Pour water from 1 L bottles into a bucket with a liter scale.", f"Read 2 numbers and count the lines between: each line is {st} L.",
         f"Count up the lines in {st}s to the water: {v} L."]
    if mid: c[-1] = f"The water is halfway between {v - st // 2} and {v + st // 2}: {v} L."
    return SUP(c, [f"Draw a number line from 0 to {mx} in {st}s, standing up.", f"Mark the water at {v}."],
               f"“Each line is worth {st} L, so we count in {st}s. The volume is {v} L.”",
               [JG(v, mx, st), {"k": "numberline", "from": 0, "to": mx, "step": st, "labels": "all", "marks": [v]}])


def TOTAL(n, each):
    return SUP([f"Line up {n} bottles of {each} L.", f"Touch each and count in {each}s: {', '.join(str(each * i) for i in range(1, n + 1))}."],
               [f"Draw a bar with {n} equal parts of {each}.", f"The whole is {n * each} L."], f"“Count the liters, not the bottles: {n} lots of {each} L is {n * each} L.”",
               [{"k": "barmodel", "mode": "equal", "groups": n, "each": each, "total": n * each, "unit": "L"},
                {"k": "numberline", "from": 0, "to": n * each, "step": each, "labels": "all", "jumps": [[each * i, each * (i + 1), f"+{each}"] for i in range(n)]}])


UNIT = lambda thing, big_: SUP([f"Hold a real {thing} next to a 1 L bottle.", "Bigger than the bottle: liters. Much smaller: milliliters."],
                               ["Draw a big bottle (1 L) and the thing next to it.", "Ring it: big or small?"],
                               f"“A {thing} is {'big' if big_ else 'small'}, so we use {'liters' if big_ else 'milliliters'}.”",
                               [{"k": "jug", "scale": False, "jugs": [0.9, 0.2], "label": "Big or small container"}])

add_support(L, {
    "prereq": [
        SUP(["Pour 40 mL into a beaker.", "Count the lines in 10s: 10, 20, 30, 40."], ["Put a finger on the water line.", "Read the number beside it: 40."], "“The lines go up in 10s. The water is on 40 mL.”",
            [{"k": "jug", "value": 40, "max": 100, "step": 10, "minor": 1, "unit": "ml"}]),
        SUP(["Make towers of 2 cubes.", "Count: 2, 4, 6, 8."], ["Jump in 2s on a number line to 8."], "“Each jump is 2 more.”",
            [{"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}]),
        SUP(["Fill a real cup to the top.", "Try to pour more: it spills. It is full."], ["Draw a line at the top of each glass.", "The water reaches the top line in A."],
            "“Full means no more can go in.”", [{"k": "jug", "scale": False, "jugs": [1, 0.4]}]),
    ],
    "ido": [READ(2, 5, 1), READ(8, 10, 2), READ(3, 10, 2, mid=True)],
    "wedo": [READ(15, 20, 5), TOTAL(4, 2), UNIT("can of juice", False),
             SUP(["Pour 3 L into an empty 6 L bucket: half full.", "Pour 3 L more: full.", "3 + 3 = 6 L."], ["Draw the bucket. Mark half: 3.", "Two halves make the whole: 6."],
                 "“Half full is 3 L. Full is 2 halves, so the capacity is 6 L.”", [JG(3, 6, 1), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 3], "answer": 6}])],
    "youdo": [READ(4, 5, 1), READ(7, 10, 1), UNIT("big bottle", True), READ(14, 20, 2), READ(35, 50, 10, mid=True), TOTAL(3, 10),
              SUP(["Use a bucket with 5 lines and 10 L at the top.", "Count in 2s up the lines: 2, 4, 6.", "Pour water to the 3rd line."], ["Count up 3 lines on the picture.", "Shade from the bottom to that line."],
                  "“Each line is 2 L, so 6 L is the 3rd line.”", [JG(6, 10, 2)]),
              SUP(["Count the lines from 0 to 10: 5 lines.", "So each line is 2 L, not 1.", "Count 2, 4, 6: 6 L."], ["Write 2, 4, 6, 8, 10 beside the lines.", "Read the water: 6."],
                  "“Khadija counted lines. Each line is worth 2 L, so the water is 6 L.”", [JG(6, 10, 2)])],
    "exit": [READ(4, 10, 2), UNIT("bath", True)],
})
for sec, i, t in [("wedo", 2, [{"k": "jug", "scale": False, "jugs": [0.9, 0.2], "label": "Big bottle and a can"}]), ("youdo", 2, [{"k": "jug", "value": 1, "max": 2, "step": 1, "minor": 2, "unit": "l"}]),
                  ("youdo", 5, [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 10, "total": 30, "unit": "L"}]), ("youdo", 7, [JG(6, 10, 2)]),
                  ("exit", 1, [{"k": "jug", "scale": False, "jugs": [0.9, 0.2], "label": "Big or small container"}])]:
    kw = dict(L[sec][i]["guide"].kw); kw["tools"] = t; L[sec][i]["guide"] = gd(**kw)
L["warm4_guides"] = [
    gd(intro="In this box we add 8 and 7.", steps=["8 needs 2 to make 10.", "Take 2 from 7: 5 left.", "10 + 5 = 15."], point="We make 10 first: 8 + 7 is the same as 10 + 5.",
       ell="Frame: “8 and 7 make 15.”", tier2="8 and 7 counters on 2 ten frames.", watch="Writing 14. Response: “Count on 7 from 8.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}],
       support=SUP(["Put 8 counters on a ten frame and 7 on another.", "Move 2 to fill the first frame.", "10 and 5: 15."], ["Jump from 8: 2 to 10, then 5 to 15."], "“Make 10 first.”",
                   [{"k": "numberline", "from": 5, "to": 20, "marks": [8, 15], "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
    gd(intro="In this box we add 2 masses.", steps=["30 g is 3 tens.", "50 g is 5 tens.", "8 tens: 80 g."], point="3 tens and 5 tens make 8 tens, just like 3 + 5 = 8, so 80 g.",
       ell="Frame: “The total mass is 80 g.”", tier2="3 rods and 5 rods.", watch="Writing 8. Response: “8 tens is 80.”", tools=[{"k": "bundles", "tens": 8, "ones": 0}],
       support=SUP(["Lay 3 ten rods (car) and 5 ten rods (ball).", "Count in 10s: 80."], ["Draw a part-whole model: 30 and 50.", "The whole is 80."], "“3 tens and 5 tens is 8 tens: 80 g.”",
                   [{"k": "partwhole", "whole": "?", "parts": [30, 50], "answer": 80}])),
    gd(intro="In this box we count in 5s.", steps=["Say 5, 10, 15.", "Next: 20.", "Circle b."], point="Each step adds 5, so 15 and 5 more is 20.", ell="Frame: “After 15 comes 20.”",
       tier2="Hands of 5 fingers.", watch="Circling 16. Response: “We count in 5s, not 1s.”", tools=[{"k": "hundred", "multiples": 5, "window": [1, 30]}],
       support=SUP(["Show 4 hands of 5 fingers.", "Count: 5, 10, 15, 20."], ["Jump in 5s on a number line: 5, 10, 15, 20."], "“Each jump is 5 more.”",
                   [{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}])),
    gd(intro="In this box we subtract 5 from 16.", steps=["16 is 10 and 6.", "6 − 5 = 1.", "10 and 1: 11."], point="We take the 5 from the 6 ones, so the ten stays: 16 − 5 = 11.",
       ell="Frame: “16 take away 5 is 11.”", tier2="16 counters on 2 ten frames; take 5 from the second.", watch="Writing 21 (added). Response: “Take away.”",
       tools=[{"k": "tenframe", "count": 10, "count2": 6}],
       support=SUP(["Put 16 counters on 2 ten frames: 10 and 6.", "Take 5 off the second frame.", "10 and 1: 11."], ["Jump back 5 on a number line from 16: 11."],
                   "“The full ten stays. 6 take away 5 is 1. 11.”", [{"k": "numberline", "from": 10, "to": 20, "marks": [16, 11], "jumps": [[16, 11, "−5"]]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Measuring volume in liters is Grade 3 (3.MD.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80 g', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 20, 25], answer=20, correct_when='Points to or taps 20: b) 20', tool={'k': 'hundred', 'multiples': 5, 'window': [1, 30]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 16 − 5 with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11', tool={'k': 'tenframe', 'count': 10, 'count2': 6}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40 mL', tool={'k': 'jug', 'value': 40, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 8, 10], answer=8, correct_when='Points to or taps 8: b) 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2}),
        dict(mode='point', prompt='Point to the full glass.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.4]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 L', tool={'k': 'jug', 'value': 2, 'max': 5, 'step': 1, 'minor': 1, 'unit': 'l'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Line = ___ L.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'Volume = ___ L.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 2 and 8 (or holds up the cards): 2 L; 8 L', tool={'k': 'jug', 'value': 8, 'max': 10, 'step': 2, 'minor': 1, 'unit': 'l'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 L', tool={'k': 'jug', 'value': 3, 'max': 10, 'step': 2, 'minor': 1, 'unit': 'l'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Line = ___ L.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'Volume = ___ L.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 5 and 15 (or holds up the cards): 5 L; 15 L', tool={'k': 'jug', 'value': 15, 'max': 20, 'step': 5, 'minor': 1, 'unit': 'l'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '___ L.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 8 and 8 (or holds up the cards): 8; 8 L', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2}),
        dict(mode='say', prompt='Tell me the answer.', frame='True False, A can is ___. I use milliliters.', correct_when='Says it (or points while the adult says it): small · False', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0.2], 'label': 'Big bottle and a can'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 L', tool={'k': 'jug', 'value': 3, 'max': 6, 'step': 1, 'minor': 1, 'unit': 'l'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 L', tool={'k': 'jug', 'value': 4, 'max': 5, 'step': 1, 'minor': 1, 'unit': 'l'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 L', tool={'k': 'jug', 'value': 7, 'max': 10, 'step': 1, 'minor': 1, 'unit': 'l'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['a spoon', 'a big bottle', 'a bath'], answer='a big bottle', correct_when='Points to or taps a big bottle: b) a big bottle', tool={'k': 'jug', 'value': 1, 'max': 2, 'step': 1, 'minor': 2, 'unit': 'l'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Line = ___ L.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'Volume = ___ L.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says 2 and 14 (or holds up the cards): 2 L; 14 L', tool={'k': 'jug', 'value': 14, 'max': 20, 'step': 2, 'minor': 1, 'unit': 'l'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35 L (halfway between 30 and 40)', tool={'k': 'jug', 'value': 35, 'max': 50, 'step': 10, 'minor': 1, 'unit': 'l'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30 L', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 3, 'each': 10, 'total': 30, 'unit': 'L'}),
        dict(mode='build', prompt='Use water in the pitcher to show 6 L.', correct_when='Builds it: Shade up to the 6 L line (the 3rd line).', tool={'k': 'jug', 'value': 6, 'max': 10, 'step': 2, 'minor': 1, 'unit': 'l'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Each line is worth 2 L, so the volume is 6 L.', tool={'k': 'jug', 'value': 6, 'max': 10, 'step': 2, 'minor': 1, 'unit': 'l'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 L', tool={'k': 'jug', 'value': 4, 'max': 10, 'step': 2, 'minor': 1, 'unit': 'l'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['liters', 'milliliters'], answer='liters', correct_when='Points to or taps liters: liters', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0.2], 'label': 'Big or small container'}),
    ],
})
