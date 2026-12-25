"""Grade 4 · Estimate capacity (G4 W32).
Sources: WRM Year 5 Summer Block 6 (Volume) Step 4 teaching slides, worksheet, answers, true or false and its Guide D
teaching guide (Curriculum Hub). Capacity is the most a container can hold when it is full; volume is the liquid
inside now. Estimate capacity from how full a container looks (half, quarter) and from a benchmark (a 1 L bottle, a
250 mL cup): “The capacity is about ___ mL.” Pictures: plain containers filled to a fraction (no scale), a measuring
pitcher. Simplified for Grade 4 (SPED / ELL). Test formats practised: 4-option multiple choice, True / False, ordering,
a 2-step word problem with its own working grid, "Explain". Year build yb64."""
import svg
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, cont, jug,
                        JUG_T, CONV_T, BAR_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"
TWO = lambda a, b: svg.side_by_side(a, b, gap=40)

WARM4 = [
    calc("9 × 6 =", "54", "Multiply", "fluency"),
    Wm(wq("Convert.", None, "3 gallons = {B} quarts"), "12", "3 gallons = ___ quarts", "Customary units", "last week"),
    Wm(f'2 km = ? m. Circle.{mc(["20", "200", "2,000"])}', "c) 2,000", "2 km = ___ m: 20, 200 or 2,000?", "Convert length", "last month"),
    Wm(wq("Find the area of a 6 cm by 4 cm rectangle.", None, "{B} square cm"), "24", "Area of a 6 cm by 4 cm rectangle = ___ square cm", "Area", "last term"),
]

L = dict(
    id="G4_Estimate_capacity", warm_h=30, check_h=46,
    tools=["jug", "convert", "barmodel"],
    grade="Grade 4",
    title="Estimate capacity",
    ican="I can estimate capacity from how full a container looks.",
    ccss="3.MD.A.2",
    wrm="WRM Year 5 · Summer Block 6 · Step 4",
    prereq=[
        dict(q=f'1 L = ? mL. Circle.{mc(["10", "100", "1,000"])}', a="c) 1,000", slide="1 L = ___ mL: 10, 100 or 1,000?"),
        calc("1,000 ÷ 2 =", "500", "Halve", "check"),
        calc("250 × 4 =", "1,000", "Multiply", "check"),
    ],
    intro=dict(
        vocab=[("capacity", "the most a container holds when it is full"), ("volume", "how much liquid is inside now"),
               ("estimate", "a good guess using what you know: about 400 mL")],
        svg=TWO(cont("bottle", 1, "full: 1 L"), cont("bottle", .5, "half full: 500 mL")),
        rule="Capacity is how much it holds when full. Find how full it is. Then scale up to full.",
        stem="It is ___ full. ___ mL is inside. The capacity is about ___ mL.",
    ),
    ido=[
        dict(prompt="The glass is half full. 200 mL is inside. Estimate the capacity.", svg=cont("glass", .5, None, mark=True, s=3.2),
             work=fr(SP.join(["half = 200 mL", "full = {B} mL"])), a="400 mL", notes="Half full. 2 halves make the whole glass: 200 + 200 = 400 mL."),
        dict(prompt="1 cup holds 250 mL. The bottle holds 4 cups. Estimate its capacity.", svg=TWO(cont("cup", 1, "1 cup", s=2.6, fs=40), cont("bottle", 1, "bottle", s=2.6, fs=40)),
             work=fr(SP.join(["4 × 250 = {B} mL", "= {B} L"])), a="1,000 mL = 1 L", notes="4 cups of 250 mL: 250, 500, 750, 1,000 mL. 1,000 mL is 1 L."),
    ],
    wedo=[
        dict(prompt="The pitcher is a quarter full. 100 mL is inside. Estimate the capacity.", svg=cont("jug", .25, s=3),
             work=fr("The capacity is about {B} mL."), a="400 mL"),
        dict(prompt="A and B have the same water inside. “B has the greater capacity.” Circle True or False.",
             svg=TWO(cont("glass", .9, "A", s=2.2, fs=44), cont("bucket", .3, "B", s=3.2, fs=34)), work=TF, a="True. A is nearly full; B is less than half full."),
        dict(prompt="Circle the best estimate for the capacity of a spoon.", work=mc(["5 mL", "50 mL", "500 mL", "5 L"]), a="a) 5 mL"),
    ],
    youdo=[
        dict(stars=1, prompt="The bottle is half full. 300 mL is inside. Estimate the capacity.", svg=cont("bottle", .5, None, mark=True, s=2.2),
             work=fr("about {B} mL"), a="600 mL"),
        dict(stars=1, prompt="Read the pitcher. The pitcher holds 1,000 mL when full.", svg=jug(600, 1000, h=440, w=200, fs=40), work=frs("Volume: {B} mL", "Capacity: {B} mL"),
             a="600 mL; 1,000 mL"),
        dict(stars=1, prompt="Circle the best estimate for the capacity of a bucket.", work=mc(["10 mL", "100 mL", "1 L", "10 L"]), a="d) 10 L"),
        dict(stars=2, prompt="The tank is a quarter full. 250 mL is inside. Estimate the capacity.", svg=cont("tank", .25, s=3),
             work=fr(SP.join(["{B} mL", "= {B} L"])), a="1,000 mL = 1 L"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("Capacity is the water inside now.", "A full pitcher: volume = capacity.", "1,000 mL = 1 L"),
             a="False, True, True"),
        dict(stars=2, prompt="Order the capacities from smallest to largest.", work=big("bucket · spoon · cup") + fr("{B}, {B}, {B}"), a="spoon, cup, bucket"),
        dict(stars=3, prompt="A bottle holds 1 L. Sara pours 3 glasses of 200 mL. How much water is left in the bottle?",
             work=frs("3 × 200 = {B} mL", "1,000 − {B} = {B} mL"), a="600 mL; 400 mL", multistep=True),
        dict(stars=3, prompt="A pitcher is half full with 200 mL inside. Jaber says: “The capacity is 200 mL.” Explain why Jaber is wrong.",
             work=fr(SP.join(["Volume: {B} mL", "Capacity: {B} mL"])), a="200 mL is the volume. The capacity is about 400 mL.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="A 500 mL carton fills a glass to half full. Estimate the capacity of the glass.", work=fr("about {B} mL"), a="1,000 mL (1 L)"),
        dict(wide=True, prompt="A bottle is a quarter full with 150 mL inside. Estimate its capacity.", work=fr("about {B} mL"), a="600 mL"),
    ],
)
L["student_intro"] = "In this lesson we will estimate capacity. We look at how full a container is, then think about full."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a conversion card for boxes 2 and 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 6 · Step 4 · Estimate capacity"
L["guide"] = guide(
    one="Capacity is the most a container can hold when full; estimate it from how full it looks: “The capacity is about ___ mL / ___ liters.”",
    dnm="volume is what is inside NOW; capacity is when FULL. Half full with 200 mL inside means a capacity of about 400 mL, not 200 mL.",
    model="Plain containers filled to a half or a quarter (a red line at half), and a benchmark: a 1 L bottle, a 250 mL cup.",
    avoid="Exact calculations of the volume of a rectangular prism (later); “the water inside” as the capacity; customary units in this lesson.",
    strands=["multiply (fluency)", "customary units (last week)", "convert length (last month)", "area (last term)"],
    checks=["1 L = 1,000 mL.", "1,000 ÷ 2 = 500.", "250 × 4 = 1,000."],
    gate="if 1 L = 1,000 mL is not secure, pour a 1 L bottle into 4 cups of 250 mL first.",
    vocab=[("capacity", "the most a container holds when full"), ("volume", "the liquid inside now"), ("estimate", "a good guess using what you know")],
    words=["“How full is it: full, half, a quarter?”", "“How much is inside now?”", "“How much would it hold when full?”"],
    routine="Say how full it is, say the volume inside, scale up to full, say “about ___ mL”.",
    route=["Volume (inside now) and capacity (when full).", "Benchmark: a 1 L bottle and a 250 mL cup.", "Half full, 200 mL inside: about 400 mL.",
           "4 cups of 250 mL: 1 L.", "A quarter full, 100 mL inside: about 400 mL.", "Same water, different capacity."],
    ido_watch=["<b>Writes 200 mL for the capacity:</b> “That is inside now. How much when full?”", "<b>Writes 1,000 L:</b> “1,000 mL is 1 L.”"],
    talk="Partner A says how full the container is; partner B estimates the capacity: “It is about ___ mL.”",
    wedo_watch=["<b>Writes 200 for a quarter full:</b> “How many quarters make a whole?”", "<b>Says A has the greater capacity (more water shows):</b> “Which one could hold more?”"],
    stuck="Use real containers and a measuring pitcher: pour, mark half, fill to the top.",
    indep="Check every student's first ★ problem within 2 minutes. Real containers and a pitcher on a side table.",
    skip="Protect: half full and reading the pitcher (★). Leave the word problem and Explain until volume and capacity are clear.",
    exits=["About 1,000 mL. Shows: scales half to full with a benchmark.", "About 600 mL (a quarter full, 150 mL inside). Shows: volume is not capacity."],
    show="Show the WR True / False: “Same water inside, so B has the greater capacity.” “True or false? How do you know?” (True: A is nearly full, B is under half full.)",
    stems="“It is ___ full.” “___ mL is inside.” “The capacity is about ___ mL.”",
    support="Real containers, a 1 L bottle, a 250 mL cup, a measuring pitcher, water or rice.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, volume, estimate.",
                      point="Half a bottle plus half a bottle fills the bottle, so 500 mL inside a half-full bottle means it holds about 1,000 mL.",
                      ell="Point: “inside now” (volume), then trace to the top: “when full” (capacity). Students echo.",
                      student="“It is half full. The capacity is about 1,000 mL.” Rehearse: choral, partner, on your own.",
                      tier2="Pour real water: fill to half, then to the top, and compare.",
                      watch="Students who give the volume as the capacity. Response: “How much when full?”")

attach(L, {
    "prereq": [
        N("In this problem we recall a fact.", "1 L = 1,000 mL.", ["1,000 mL fill 1 L.", "Circle 1,000."], "Frame: “1 L = ___ mL.”", "A 1 L bottle.",
          "Circling 100. Response: “1,000 mL make 1 L.”", stuck="Gate: if this is not secure, pour 1 L into 4 cups of 250 mL first.", tools=[{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3]}]),
        N("In this problem we halve 1,000.", "Half of 1,000 is 500.", ["1,000 ÷ 2 = 500."], "Frame: “Half of 1,000 is ___.”", "Count in 100s to 1,000.",
          "Writing 50. Response: “Half of 10 hundreds.”", tools=[BAR_T(1000, 2, 500)]),
        N("In this problem we multiply.", "4 × 250 = 1,000: 4 cups make 1 L.", ["250, 500, 750, 1,000."], "Frame: “250 × 4 = ___.”", "Count in 250s.",
          "Writing 800. Response: “Count in 250s.”", tools=[BAR_T(1000, 4, 250)]),
    ],
    "ido": [
        N("In this problem we scale half to full.", "The glass is half full; 2 halves make the whole, so 200 + 200 = 400 mL.",
          ["How full? Half.", "Inside now: 200 mL.", "Full: 2 × 200 = 400 mL."], "Point to the red half line, then the top.", "Real glass and water.",
          "Writing 200. Response: “That is inside now. How much when full?”", say="“How full is it?”", tools=[JUG_T(200, 400, 50)]),
        N("In this problem we use a benchmark.", "A cup is 250 mL; 4 cups is 1,000 mL = 1 L.", ["1 cup = 250 mL.", "4 × 250 = 1,000.", "1,000 mL = 1 L."],
          "Frame: “4 cups is about ___ mL.”", "Pour 4 cups into a bottle.", "Writing 1,000 L. Response: “1,000 mL is 1 L.”", student="“The capacity is about 1 L.”",
          tools=[JUG_T(1000)]),
    ],
    "wedo": [
        N("In this problem the pitcher is a quarter full.", "4 quarters make the whole: 4 × 100 = 400 mL.", ["How full? A quarter.", "4 quarters = full.", "4 × 100 = 400."],
          "Partners say “It is a quarter full.”", "Fold a paper strip into 4.", "Writing 200. Response: “How many quarters in a whole?”", tools=[JUG_T(100, 400, 50)]),
        N("In this problem we compare capacity.", "Same water: A is nearly full, B is less than half full, so B holds more when full. True.",
          ["Same volume inside.", "A is nearly full; B is not.", "B can hold more. Circle True."], "Frame: “B can hold more because ___.”",
          "Pour the same water into a small and a big cup.", "Saying A (looks fuller). Response: “Which one could hold more?”", tools=[JUG_T(300)]),
        N("In this problem we choose an estimate.", "A spoon holds a tiny amount: about 5 mL.", ["Small or big?", "Circle 5 mL."], "Frame: “A spoon holds about ___.”",
          "Show a real spoon and a 1 L bottle.", "Circling 500 mL. Response: “Half a bottle in a spoon?”", tools=[JUG_T(5, 100, 10)]),
    ],
    "youdo": [
        N("In this problem we scale half to full.", "2 × 300 = 600 mL.", ["Half full.", "2 × 300."], "Frame: “The capacity is about ___ mL.”",
          "Real bottle.", "Writing 300. Response: “How much when full?”", tell="“Half full: double it.”", tools=[JUG_T(300, 600, 100)]),
        N("In this problem we read a pitcher.", "The water is at 600 mL (volume). Full, it holds 1,000 mL (capacity).", ["Read the scale: 600.", "The top: 1,000."],
          "Frame: “Inside: ___ mL. Full: ___ mL.”", "Point to each mark.", "Swapping volume and capacity. Response: “Inside now, or full?”",
          tell="“Volume is inside now.”", tools=[JUG_T(600)]),
        N("In this problem we choose an estimate.", "A bucket holds about 10 L.", ["Small or big?", "Circle 10 L."], "Frame: “A bucket holds about ___.”",
          "Picture 10 bottles of 1 L.", "Circling 1 L. Response: “Only 1 bottle?”", tell="“Think of 1 L bottles.”", tools=[JUG_T(1000)]),
        N("In this problem the tank is a quarter full.", "4 × 250 = 1,000 mL = 1 L.", ["A quarter full.", "4 × 250.", "1,000 mL = 1 L."],
          "Frame: “4 quarters make ___.”", "Paper strip in 4.", "Writing 500. Response: “4 quarters, not 2.”", tell="“How many quarters make full?”",
          tools=[JUG_T(250)]),
        N("In this problem we check 3 statements.", "Capacity is when full (False); full pitcher: volume = capacity (True); 1,000 mL = 1 L (True).",
          ["Read each one.", "Circle."], "Frame: “This is false because ___.”", "Word cards: volume, capacity.", "Circling True for the first. Response: “Inside now is volume.”",
          tell="“Check each line.”", tools=[JUG_T(1000)]),
        N("In this problem we order capacities.", "spoon (5 mL), cup (250 mL), bucket (10 L).", ["Think of each one.", "Smallest first."],
          "Frame: “A ___ holds the least.”", "Real objects or pictures.", "Ordering by the words. Response: “Which holds the least?”", tell="“Picture each one full.”",
          tools=[JUG_T(250)]),
        N("In this problem water is poured out.", "3 × 200 = 600 mL; 1,000 − 600 = 400 mL left.", ["1 L = 1,000 mL.", "3 × 200 = 600.", "1,000 − 600 = 400."],
          "Pre-teach “pours”, “left”. Frame: “___ mL is left.”", "A bar model of 1,000 mL.", "Writing 1 − 600. Response: “Change 1 L to mL.”",
          tell="“2 steps: multiply, then subtract.”", reveals="Uses L and mL in a 2-step story. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [600, "?"], "unit": "mL"}]),
        N("In this problem we explain Jaber's mistake.", "200 mL is the volume inside now. Half full, so full is about 400 mL.",
          ["Inside now: 200 mL (volume).", "Half full: double it.", "Capacity: about 400 mL."], "Frame: “200 mL is the ___. The capacity is ___.”",
          "Real pitcher and water.", "Agreeing with Jaber. Response: “Is the pitcher full?”", tell="“Volume or capacity?”", reveals="Tells volume from capacity. Skip if overloaded.",
          tools=[JUG_T(200, 400, 50)]),
    ],
    "exit": [
        N("In this problem we use a carton.", "500 mL fills half, so full is about 1,000 mL.", ["Half: double it."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 500. Note it.", reveals="Scales half to full.", tools=[JUG_T(500, 1000, 100)]),
        N("In this problem we estimate a bottle.", "4 quarters make full: 4 × 150 = 600 mL.", ["A quarter full: 150 mL.", "4 quarters: 4 × 150 = 600."], "Read the question aloud.", "Read aloud.",
          "Writing 150 or 300. Note it.", reveals="Volume is not capacity; scales a quarter to full.", tools=[JUG_T(150, 600, 50), BAR_T(600, 4, 150)]),
    ],
})


# ---- 26 Nov additions (qw7): visual / concrete support card on every problem, warm-up guides, tools pre-loaded
def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = dict(getattr(p.get("guide"), "kw", {}) or {})
            assert kw, sec
            kw["support"] = s
            p["guide"] = gd(**kw)


def _scale(frac, parts, inside, cont_):
    full = parts * inside
    return _sup([f"Pour {inside} mL of water into a clear {cont_}: it is {frac} full.", f"Pour {inside} mL more, {parts - 1} more time{'s' if parts > 2 else ''}, until it is full.", f"Count: {' + '.join([str(inside)] * parts)} = {full} mL."],
                [f"Draw the {cont_}. Split it into {parts} equal parts with lines.", f"Write {inside} mL in each part. {parts} × {inside} = {full}."],
                f"“It is {frac} full. {parts} {'halves' if parts == 2 else 'quarters'} make it full: about {full} mL.”",
                [JUG_T(inside, full, 50 if full <= 600 else 100), BAR_T(full, parts, inside)])


_add_support(L, {
    "prereq": [
        _sup(["Pour a 1 L bottle into a measuring pitcher.", "Read the pitcher: 1,000 mL."], ["Draw a 1 L bottle next to a pitcher marked 0 to 1,000 mL."], "“1 L is 1,000 mL.”",
             [JUG_T(1000), {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3]}]),
        _sup(["Pour 1,000 mL into 2 equal cups.", "Each cup has 500 mL."], ["Bar of 1,000 split into 2 equal parts: 500 each."], "“Half of 10 hundreds is 5 hundreds.”", [BAR_T(1000, 2, 500)]),
        _sup(["Pour 4 cups of 250 mL into a pitcher.", "Read the pitcher: 250, 500, 750, 1,000."], ["Bar of 4 parts, 250 each: 1,000."], "“4 cups of 250 mL make 1 L.”", [BAR_T(1000, 4, 250), JUG_T(1000, 1000, 250)]),
    ],
    "ido": [
        _scale("half", 2, 200, "glass"),
        _sup(["Fill a 250 mL cup 4 times and pour each into a bottle.", "Count: 250, 500, 750, 1,000 mL."], ["Draw 4 cups beside the bottle: 4 × 250 = 1,000 mL = 1 L."],
             "“4 cups fill the bottle: about 1 L.”", [JUG_T(1000, 1000, 250), BAR_T(1000, 4, 250)]),
    ],
    "wedo": [
        _scale("a quarter", 4, 100, "jug"),
        _sup(["Pour the same water (300 mL) into a small glass and a big bucket.", "The glass is nearly full; the bucket is not. The bucket can hold more."],
             ["Draw both with the same water level marked. Shade the empty space: B has more space."], "“Same water inside. The one with more empty space holds more when full.”", [JUG_T(300)]),
        _sup(["Fill a spoon with water and pour it into a measuring pitcher: a tiny amount, about 5 mL.", "500 mL would be half a bottle."], ["Draw a spoon, a cup and a bottle in order of size."],
             "“A spoon holds a tiny amount: about 5 mL.”", [JUG_T(5, 100, 10)]),
    ],
    "youdo": [
        _scale("half", 2, 300, "bottle"),
        _sup(["Fill a 1,000 mL pitcher to 600 mL. Read the water: 600 mL (volume).", "Fill it to the top: 1,000 mL (capacity)."], ["Draw the pitcher. Shade to 600. Mark the top 1,000."],
             "“Volume is inside now. Capacity is when it is full.”", [JUG_T(600)]),
        _sup(["Fill a bucket with 1 L bottles: about 10 bottles.", "So a bucket holds about 10 L."], ["Draw a bucket and 10 bottles beside it."], "“Think of 1 L bottles.”",
             [{"k": "convert", "pair": "l-ml", "rows": [1, 10]}]),
        _scale("a quarter", 4, 250, "tank"),
        _sup(["Fill a pitcher halfway: that is the volume, not the capacity.", "Fill it to the top: now volume = capacity.", "Pour 1 L into a pitcher: 1,000 mL."], ["Word cards: volume = inside now, capacity = when full."],
             "“Check each sentence with the pitcher.”", [JUG_T(1000)]),
        _sup(["Fill a spoon, a cup and a bucket. Which needs the most water?", "Line them up: spoon, cup, bucket."], ["Draw them small to big: 5 mL, 250 mL, 10 L."],
             "“Picture each one full.”", [JUG_T(250)]),
        _sup(["Fill a 1 L bottle. Pour out 3 glasses of 200 mL.", "Measure what is left: 400 mL."], ["Bar: 1,000 mL. Parts: 200, 200, 200 and ?.", "1,000 − 600 = 400."],
             "“Change 1 L to 1,000 mL first.”", [{"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [200, 200, 200, "?"], "unit": "mL", "answer": 400}]),
        _scale("half", 2, 200, "jug"),
    ],
    "exit": [
        _scale("half", 2, 500, "glass"),
        _scale("a quarter", 4, 150, "bottle"),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 6.", steps=["Find 10 × 6 = 60.", "Take away 1 group of 6.", "60 − 6 = 54."],
       point="9 × 6 is 9 groups of 6: 10 groups of 6 is 60, and 1 group less is 54.", ell="Frame: “9 groups of 6 is 54.”",
       tier2="Multiplication chart: column 6, down to row 9.", watch="Writing 48 or 56. Response: “9 groups of 6.”", tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}],
       support=_sup(["Make 9 rows of 6 counters.", "Count 5 rows: 30. Add 4 rows: 24. 54."], ["Draw a 9 by 6 array. Split after 5 rows: 30 + 24."], "“9 sixes: 5 sixes and 4 sixes.”",
                    [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we convert 3 gallons to quarts.", steps=["1 gallon = 4 quarts.", "3 × 4 = 12.", "Write 12."],
       point="Each gallon is 4 quarts, so 3 gallons is 3 groups of 4 quarts: 12.", ell="Frame: “3 gallons = 12 quarts.”",
       tier2="Draw 3 pitchers with 4 quarts under each.", watch="Writing 7 (adding). Response: “3 groups of 4.”",
       tools=[{"k": "convert", "pair": "gal-qt", "rows": [1, 2, 3]}],
       support=_sup(["Put 4 quart cards under each of 3 gallon cards.", "Count: 4, 8, 12."], ["Bar: 3 parts of 4 quarts. 3 × 4 = 12."], "“Each gallon is 4 quarts.”",
                    [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "unit": "quarts", "answer": 12}])),
    gd(intro="In this box we convert 2 km to meters.", steps=["1 km = 1,000 m.", "2 × 1,000 = 2,000.", "Circle c)."],
       point="Kilo means 1,000, so each km is 1,000 m and 2 km is 2,000 m.", ell="Frame: “2 km = 2,000 m.”",
       tier2="Count in 1,000s: 1,000, 2,000.", watch="Circling 200. Response: “1 km is 1,000 m.”",
       tools=[{"k": "convert", "pair": "km-m", "rows": [1, 2]}],
       support=_sup(["Count 1,000 steps of 1 m as 1 km (or 10 laps of a 100 m track).", "Do it twice: 2,000 m."], ["Bar: 2 parts of 1,000 m."], "“Each km is 1,000 m.”",
                    [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 1000, "total": "?", "unit": "m", "answer": 2000}])),
    gd(intro="In this box we find the area of a 6 cm by 4 cm rectangle.", steps=["Count the rows: 4. Count the squares in a row: 6.", "4 × 6 = 24.", "Write 24 square cm."],
       point="Area is the squares inside: 4 rows of 6 squares is 24 square cm.", ell="Frame: “The area is 24 square cm.”",
       tier2="Draw it on grid paper and count.", watch="Writing 20 (perimeter). Response: “Count the squares inside.”",
       tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
       support=_sup(["Cover a 6 cm by 4 cm card with 1 cm squares.", "Count: 24."], ["Draw the rectangle on cm grid paper. Count rows of 6."], "“4 rows of 6 squares.”",
                    [{"k": "grid", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "convert", "pair": "gal-qt", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "gal"}, "bottom": {"from": 0, "to": 12, "step": 4, "label": "qt"}}, {"k": "ratiotable", "rows": ["gal", "qt"], "pairs": [[1, 4], [2, 8], [3, 12]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "m"}}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000]]}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [4, 6]}, {"k": "grid", "cols": 6, "rows": 4}],
    ],
    "prereq": [
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3]}, {"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "ml"}}],
        [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 2, "each": 500}, {"k": "barbuilder", "story": "1,000 ÷ 2 =", "target": {"mode": "share", "total": 1000, "groups": 2, "each": 500}}, {"k": "column", "op": "÷", "a": "1,000", "b": "2", "layout": "short"}],
        [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": 250}, {"k": "jug", "value": 1000, "max": 1000, "step": 250, "unit": "ml"}, {"k": "barbuilder", "story": "250 × 4 =", "target": {"mode": "share", "total": 1000, "groups": 4, "each": 250}}],
    ],
    "ido": [
        [{"k": "jug", "value": 200, "max": 400, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 400, "groups": 2, "each": 200}, {"k": "numberline", "from": 0, "to": 400, "step": 50, "labels": "all", "marks": [200]}],
        [{"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": 250}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [1000]}],
    ],
    "wedo": [
        [{"k": "jug", "value": 100, "max": 400, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 400, "groups": 4, "each": 100}, {"k": "numberline", "from": 0, "to": 400, "step": 50, "labels": "all", "marks": [100]}],
        [{"k": "jug", "value": 300, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [300]}],
        [{"k": "jug", "value": 5, "max": 100, "step": 10, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [5]}],
    ],
    "youdo": [
        [{"k": "jug", "value": 300, "max": 600, "step": 100, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 600, "groups": 2, "each": 300}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "all", "marks": [300]}],
        [{"k": "jug", "value": 600, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [600]}],
        [{"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}, {"k": "convert", "pair": "l-ml", "rows": [1, 10]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [1000]}],
        [{"k": "jug", "value": 250, "max": 1000, "step": 100, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": 250}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [250]}],
        [{"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [1000]}],
        [{"k": "jug", "value": 250, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [250]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [600, "?"], "unit": "mL"}, {"k": "barbuilder", "story": "A bottle holds 1 L. Sara pours 3 glasses of 200 mL. How much water is left in the bottle?", "target": {"mode": "partwhole", "whole": 1000, "parts": [600, "?"], "unit": "mL"}}],
        [{"k": "jug", "value": 200, "max": 400, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 400, "groups": 2, "each": 200}, {"k": "numberline", "from": 0, "to": 400, "step": 50, "labels": "all", "marks": [200]}],
    ],
    "exit": [
        [{"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 2, "each": 500}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [500]}],
        [{"k": "jug", "value": 150, "max": 600, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 600, "groups": 4, "each": 150}, {"k": "numberline", "from": 0, "to": 600, "step": 50, "labels": "all", "marks": [150]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "unit": "quarts", "answer": 12}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "unit": "quarts", "answer": 12}),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 1000, "total": "?", "unit": "m", "answer": 2000}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 1000, "total": "?", "unit": "m", "answer": 2000}),
        ({"k": "grid", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
    ],
    "prereq": [
        ({"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3]}),
        ({"k": "barmodel", "mode": "share", "total": 1000, "groups": 2, "each": 500}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 2, "each": 500}),
        ({"k": "jug", "value": 1000, "max": 1000, "step": 250, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": 250}),
    ],
    "ido": [
        ({"k": "jug", "value": 200, "max": 400, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 400, "groups": 2, "each": 200}),
        ({"k": "jug", "value": 1000, "max": 1000, "step": 250, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": 250}),
    ],
    "wedo": [
        ({"k": "jug", "value": 100, "max": 400, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 400, "groups": 4, "each": 100}),
        ({"k": "jug", "value": 300, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [300]}),
        ({"k": "jug", "value": 5, "max": 100, "step": 10, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [5]}),
    ],
    "youdo": [
        ({"k": "jug", "value": 300, "max": 600, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 600, "groups": 2, "each": 300}),
        ({"k": "jug", "value": 600, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [600]}),
        ({"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}, {"k": "convert", "pair": "l-ml", "rows": [1, 10]}),
        ({"k": "jug", "value": 250, "max": 1000, "step": 100, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": 250}),
        ({"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [1000]}),
        ({"k": "jug", "value": 250, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [250]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [200, 200, 200, "?"], "unit": "mL", "answer": 400}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [200, 200, 200, "?"], "unit": "mL", "answer": 400}),
        ({"k": "jug", "value": 200, "max": 400, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 400, "groups": 2, "each": 200}),
    ],
    "exit": [
        ({"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 2, "each": 500}),
        ({"k": "jug", "value": 150, "max": 600, "step": 50, "unit": "ml"}, {"k": "barmodel", "mode": "share", "total": 600, "groups": 4, "each": 150}),
    ],
})
# ---- end best tools ----
