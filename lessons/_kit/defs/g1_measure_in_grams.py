"""Grade 1 · Measure in grams (support block).
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 2 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Cubes and marbles give different answers, so we use a standard unit: the gram
(g). Total the gram weights that balance an object; read where the pointer points on a dial scale, on a mark and
between two marks. Whole grams up to 100 g only; no kilograms yet. Pictures are our own: balance scales with gram
weights and round dial scales. Test formats: multiple choice, true or false, "Explain why". Year build yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, pick, TF, mc, labeled,
                        balance, wbal, dial2, nc, svg, strips, RED, BLU)

G = lambda v, r=120, item=None: dial2(v, maxv=100, major=10, minor=2, label_every=10, r=r, item=item)
MASS = fr("{B} g")
DL = lambda v: {"k": "scale", "mode": "dial", "value": v, "max": 100, "step": 10, "minor": 4, "unit": "g"}
SC = lambda l, r: {"k": "scale", "mode": "balance", "left": l, "right": r}

WARM4 = [
    calc("8 + 5 =", "13", "Add within 20", "fluency"),
    Wm(wq("Circle the heavier one.", balance("melon", "apple", "left", s=80, W=320)) + choices(["melon", "apple"]), "melon",
       "Which side went down? Which is heavier?", "Mass", "last week"),
    Wm(wq("Write &lt;, &gt; or =.", None, "45 {B} 54"), "<", "45 ___ 54", "Compare numbers", "last month"),
    dict(q='<p class="big">36 + 22</p>', a="58", slide="36 + 22 = ___ (column method)", strand="Add 2-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G1_Measure_in_grams", warm_h=30, check_h=46,
    tools=["scale", "numberline", "counters"],
    grade="Grade 1",
    title="Measure in grams",
    ican="I can measure mass in grams. I can read a scale.",
    ccss="K.MD.A.2, 2.MD.A.1 (readiness)",
    wrm="WRM Year 2 · Spring Block 4 · Step 2",
    prereq=[
        dict(q=wq("Circle the lighter one.", balance("book", "apple", "left", s=80, W=320)) + choices(["book", "apple"]), a="apple",
             slide="Which side went up? Which is lighter?"),
        dict(q=big("50 + 20 = {B}"), a="70", slide="50 + 20 = ___"),
        dict(q=wq("Count in 2s.", None, "10, 12, 14, {B}"), a="16", slide="Count in 2s: 10, 12, 14, ___"),
    ],
    intro=dict(
        vocab=[("mass", "how heavy something is"), ("gram", "a unit of mass. We write g."), ("scale", "a tool to measure mass")],
        svg=wbal("clip", ["1 g"], s=90),
        rule="Grams (g) measure mass. Add the weights that balance. Or read where the pointer points.",
        stem="The pointer points to ___, so the mass is ___ g.",
    ),
    ido=[
        dict(prompt="Add the weights. Write the mass.", svg=wbal("pencil", ["10 g", "2 g", "1 g"]),
             work=frs("10 + 2 + 1 = {B}", "{B} g"), a="13; 13 g", multistep=False,
             notes="The scale is level, so the pencil has the same mass as the weights. 10 + 2 + 1 = 13. The pencil is 13 g."),
        dict(prompt="Read the scale.", svg=G(22), work=MASS, a="22 g",
             notes="Each number goes up in 10. Each small mark is 2 g. The pointer is 1 mark past 20: 22 g."),
        dict(prompt="Read the scale.", svg=G(55), work=MASS, a="55 g",
             notes="The pointer is halfway between 50 and 60. Halfway is 55, so the mass is 55 g."),
    ],
    wedo=[
        dict(prompt="Add the weights. Write the mass.", svg=wbal("apple", ["50 g", "20 g", "5 g"]), work=MASS, a="75 g", multistep=False),
        dict(prompt="Read the scale.", svg=G(36), work=MASS, a="36 g"),
        dict(prompt="Circle the heavier fruit.", svg=labeled([G(40, r=95, item="apple"), G(70, r=95, item="pear")], gap=30), work=choices(["A", "B"]), a="B (70 g)"),
        dict(prompt="Eman says: “The pointer is on 4, so the mass is 4 g.” Circle True or False.", svg=G(14), work=TF + MASS,
             a="False. 14 g."),
    ],
    youdo=[
        dict(stars=1, prompt="Add the weights. Write the mass.", svg=wbal("ball", ["10 g", "10 g"]), work=MASS, a="20 g", multistep=False),
        dict(stars=1, prompt="Read the scale.", svg=G(30), work=MASS, a="30 g"),
        dict(stars=1, prompt="A paper clip has a mass of about ... Circle it.", svg=None, work=mc(["1 g", "50 g", "100 g"]), a="a) 1 g"),
        dict(stars=2, prompt="Read the scale.", svg=G(46), work=MASS, a="46 g"),
        dict(stars=2, prompt="Add the weights. Write the mass.", svg=wbal("cup", ["50 g", "10 g", "2 g", "1 g"]), work=MASS, a="63 g",
             multistep=False),
        dict(stars=2, prompt="Read the scale. Circle the mass.", svg=G(65), work=mc(["60 g", "65 g", "70 g", "56 g"]), a="b) 65 g"),
        dict(stars=3, wide=True, prompt="Circle the lightest fruit.", svg=labeled([G(58, r=100, item="apple"), G(85, r=100, item="pear"), G(38, r=100, item="orange")], gap=30), work=choices(["A", "B", "C"]),
             a="C (38 g)"),
        dict(stars=3, wide=True, prompt="Majid uses cubes. Sara uses grams. Explain why grams are better.", svg=None,
             work=frs("Cubes can be {B} sizes.", "A gram is always the {B}."), a="different; same"),
    ],
    exit=[
        dict(wide=True, prompt="Read the scale.", svg=G(44), work=MASS, a="44 g"),
        dict(wide=True, prompt="Add the weights. Write the mass.", svg=wbal("book", ["50 g", "20 g", "2 g"]), work=MASS, a="72 g",
             multistep=False),
    ],
)
L["student_intro"] = "In this lesson we will measure mass in grams. We add weights and read a scale."
finish_warm(L, WARM4, "Give cubes for box 1, a balance for box 2, a hundred square for box 3 and base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 2 · Measure in grams"
L["guide_url"] = "https://drive.google.com/file/d/104lSYhH8nCZVqaF_fFPrw4Ytt1oPdMXc/view"
L["guide"] = guide(
    one="Mass is measured in grams (g), a standard unit: total the weights that balance, or read the pointer: “The pointer points to ___, so the mass is ___ g.”",
    dnm="find what each small mark is worth before reading the pointer. Between 20 and 30 the marks go up in 2s, so one mark past 20 is 22 g.",
    model="A balance with 1, 2, 5, 10, 20 and 50 g weights, then a round dial scale with a pointer.",
    avoid="Kilograms and numbers over 100 g (later); saying heavier or lighter instead of giving a gram value.",
    strands=["add within 20 (fluency)", "mass (last week)", "compare numbers (last month)", "add 2-digit numbers (last term)"],
    checks=["Lighter on a balance.", "10 + 5 + 2 = 17.", "Count in 2s."],
    gate="if heavier and lighter on a balance are not secure, compare real objects on a balance first.",
    vocab=[("mass", "how heavy something is"), ("gram", "a unit of mass. We write g."), ("scale", "a tool to measure mass")],
    words=["“Cubes and marbles give different answers. Grams are the same for everyone.”", "“What is each mark worth?”",
           "“The pointer points to ___, so the mass is ___ g.”"],
    routine="Find 0. Count the numbers. Find what each mark is worth. Read the pointer. Say the unit.",
    route=["Cubes and marbles give different answers: we need one fair unit.", "Meet the gram: a paper clip is about 1 g.",
           "A level balance: add the weights.", "A dial scale: the pointer on a number.", "The pointer between numbers: count the marks in 2s.",
           "Halfway between 2 numbers: 55 g."],
    ido_watch=["<b>Reads 4 g for 14 g:</b> “Which numbers is the pointer between? 10 and 20.”",
               "<b>Counts each mark as 1:</b> “Count the marks from 20 to 30. 5 jumps make 10, so each is 2.”"],
    talk="Partner A reads the scale. Partner B checks: “The pointer is between ___ and ___.” Swap.",
    wedo_watch=["<b>Agrees with Eman:</b> “The pointer is past 10. Count on: 12, 14.”", "<b>Forgets a weight:</b> “Touch each weight as you add.”"],
    stuck="Cover the dial except the 2 numbers the pointer is between. Count the marks aloud in 2s.",
    indep="Check every student's first ★ problem within 2 minutes. A balance and gram weights at a station. Read each question aloud.",
    skip="Protect: add the weights, read a pointer on a number. Leave halfway and Explain why until reading marks is secure.",
    exits=["44 g: counts the marks in 2s past 40.", "72 g: totals 50 + 20 + 2."],
    show="Show the dial at 14 g. “Eman says 4 g. Who is right? How do you know?”",
    stems="“The pointer points to ___, so the mass is ___ g.” “Each mark is worth ___.” “50 + 20 + 2 = ___ g.”",
    support="A balance, gram weights, paper clips (about 1 g each), a kitchen dial scale, a number line to 100.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mass, gram, scale.",
                      point="A gram is a standard unit: 1 g is the same for everyone, so our answers match. Cubes and marbles are not all the same.",
                      ell="Hold a paper clip: “about 1 gram”. Point to g on a weight. Students echo “gram, g”.",
                      student="“The mass is ___ g.” Rehearse: choral, partner, on your own.",
                      tier2="Students hold a 1 g clip and a 50 g weight, then put the clip on the balance against a 1 g weight.",
                      watch="Students who say a number with no unit. Response: “13 what? 13 g.”")

attach(L, {
    "prereq": [
        N("In this problem we read a balance.", "The lighter side goes up.", ["Find the side that is up.", "Circle apple."],
          "Frame: “The apple is lighter.”", "Use a real balance.", "Circling book. Response: “Which side went up?”", tools=[SC(["teddy"], ["apple"])]),
        N("In this problem we add 2 tens numbers.", "5 tens and 2 tens make 7 tens: 70.", ["Start at 50.", "Count on 2 tens: 60, 70.", "Write 70."],
          "Frame: “5 tens and 2 tens is 7 tens.”", "Use ten rods.", "Answer 52. Response: “How many tens?”", tools=[{"k": "numberline", "from": 0, "to": 100}]),
        N("In this problem we count in 2s.", "Each jump is 2, like the marks on the scale.", ["Say 10, 12, 14.", "Jump 2 more: 16."],
          "Choral count with claps.", "Use a number line in 2s.", "Writing 15. Response: “Jump 2, not 1.”", tools=[{"k": "numberline", "from": 10, "to": 20}]),
    ],
    "ido": [
        N("In this problem we add the weights.", "The balance is level, so the pencil and the weights have the same mass.", ["The scale is level.", "Add 10 + 2 + 1.", "Write 13 g."],
          "Frame: “The pencil is 13 g.”", "Put real weights on a balance.", "Writing 3 (only the weights it counted). Response: “Touch each weight.”",
          say="“The scale is level. What does that tell us?”", tools=[SC(["teddy"], ["cube", "cube"])]),
        N("In this problem we read a dial scale.", "The numbers go up in 10. 5 marks make 10, so each mark is 2 g.", ["Find 20.", "Count 1 mark: 22.", "Write 22 g."],
          "Frame: “The pointer points to 22, so the mass is 22 g.”", "Trace the marks with a finger.", "Writing 21. Response: “What is each mark worth?”",
          say="“What is each mark worth?”", tools=[DL(22)]),
        N("In this problem the pointer is halfway.", "Halfway between 50 and 60 is 55.", ["Find 50 and 60.", "The pointer is in the middle.", "Write 55 g."],
          "Frame: “Halfway between 50 and 60 is 55.”", "Use a number line from 50 to 60.", "Writing 50. Response: “Is it on 50 or past it?”", tools=[DL(55)]),
    ],
    "wedo": [
        N("In this problem we add 3 weights.", "50 + 20 + 5 = 75. The apple balances 75 g.", ["Add 50 + 20.", "Add 5.", "Write 75 g."],
          "Partner touches each weight.", "Use base ten: 5 tens, 2 tens, 5 ones.", "Writing 70. Response: “Did you add the 5 g?”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem we read between the numbers.", "The pointer is past 30. 3 marks: 32, 34, 36.", ["Find 30.", "Count marks in 2s.", "Write 36 g."],
          "Frame: “The pointer points to 36.”", "Cover the rest of the dial.", "Writing 33. Response: “Count in 2s.”", tools=[DL(36)]),
        N("In this problem we compare 2 masses.", "A is 40 g, B is 70 g. 70 g is more, so B is heavier.", ["Read A.", "Read B.", "Circle the heavier."],
          "Frame: “B is heavier than A.”", "Read each dial with a partner.", "Circling A. Response: “Which mass is greater?”", tools=[DL(40), DL(70)]),
        N("In this problem we check Eman.", "The pointer is past 10, so the mass is more than 10 g: 14 g.", ["Find 10.", "Count marks: 12, 14.", "Circle False."],
          "Frame: “False. The mass is 14 g.”", "Point to 10 first.", "Agreeing with Eman. Response: “Which number did it pass?”", tools=[DL(14)]),
    ],
    "youdo": [
        N("In this problem we add 2 weights.", "10 + 10 = 20.", ["Add the weights.", "Write 20 g."], "Frame: “The ball is 20 g.”",
          "Use 2 ten rods.", "Writing 10. Response: “How many weights?”", tell="“Add every weight.”",
          tools=[SC(["ball"], ["cube", "cube"])]),
        N("In this problem the pointer is on a number.", "The pointer is on 30.", ["Find the pointer.", "Read 30.", "Write 30 g."],
          "Frame: “The mass is 30 g.”", "Trace the pointer.", "Writing 3. Response: “Read the whole number.”", tell="“Read the number the pointer is on.”", tools=[DL(30)]),
        N("In this problem we choose how heavy a paper clip is.", "1 g is very light. A paper clip is about 1 g.", ["A paper clip is very light.", "1 g is a very small mass.", "Circle a) 1 g."],
          "Frame: “A paper clip is about 1 g.”", "Choice of 2: 1 g or 100 g.", "Choosing 100 g. Response: “Hold it. Is it very light or heavy?”", tell="“Say the unit: grams.”", tools=[DL(80)]),
        N("In this problem we count the marks.", "Past 40: 42, 44, 46.", ["Find 40.", "Count 3 marks in 2s.", "Write 46 g."],
          "Frame: “Each mark is 2.”", "Cover the rest of the dial.", "Writing 43. Response: “Count in 2s.”", tell="“Each mark is 2 g.”", tools=[DL(46)]),
        N("In this problem we add 4 weights.", "50 + 10 + 2 + 1 = 63.", ["Start with 50.", "Add 10: 60.", "Add 2 and 1: 63."],
          "Frame: “The cup is 63 g.”", "Use base ten.", "Missing the 1 g. Response: “Touch each weight.”", tell="“Start with the biggest weight.”", tools=[SC(["cup"], ["cube"])]),
        N("In this problem the pointer is halfway.", "Halfway between 60 and 70 is 65.", ["Find 60 and 70.", "Halfway: 65.", "Circle b."],
          "Frame: “Halfway is 65.”", "Use a number line from 60 to 70.", "Circling 56 (digits turned). Response: “Which numbers is it between?”",
          tell="“Check the 2 numbers first.”", tools=[DL(65)]),
        N("In this problem we compare 3 masses.", "58 g, 85 g, 38 g: 38 g is the least, so C is lightest.", ["Read A, B, C.", "Find the least mass.", "Circle C."],
          "Frame: “C is the lightest.”", "Write each mass on a card.", "Circling B. Response: “Lightest means the least grams.”",
          tell="“Lightest is the smallest number of grams.”",
          reveals="Reads and compares. Skip if overloaded.", tools=[DL(58), DL(85), DL(38)]),
        N("In this problem we explain why.", "Cubes can be different sizes; a gram is always the same, so everyone gets the same answer.",
          ["Think: are all cubes the same?", "Write different.", "Write same."], "Frame: “A gram is always the same.”",
          "Show a big cube and a small cube.", "Writing “cubes are heavy”. Response: “Is every cube the same?”", tell="“Think: is it fair?”", reveals="Explains a standard unit. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we read a dial.", "Past 40: 42, 44.", ["Find 40.", "Count in 2s.", "Write 44 g."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 42 or 48. Note it.", reveals="Reads marks worth 2."),
        N("In this problem we add 3 weights.", "50 + 20 + 2 = 72.", ["Add 50 + 20.", "Add 2.", "Write 72 g."], "Read the question aloud.",
          "Read aloud.", "Writing 70. Note it.", reveals="Totals gram weights."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, COL, CMP, SCALE, BAL  # noqa: E402
_D = lambda v: SCALE(v, 100, "g", 10, 4)


def _read(v, say=None):
    lo = v // 10 * 10
    if v == lo:
        return S(["Put a toy on a kitchen scale.", f"Follow the pointer to the number: {v}.", f"Write the unit: {v} g."],
                 ["Draw the dial. Write 0, 10, 20 ... 100.", f"Color from 0 to the pointer. It stops at {v}."],
                 say or f"“The pointer is on {v}: {v} g.”", [_D(v), NL(0, 100, step=10, marks=[v])])
    return S(["Put a toy on a kitchen scale.", f"Find the 10 just before the pointer: {lo}.", f"Count on the small marks to the pointer: {v} g."],
             [f"Draw the dial. Write 0, 10, 20 ... 100.", f"Color from 0 to the pointer. It stops at {v}."],
             say or f"“Find the 10 before. Count on: {v} g.”", [_D(v), NL(lo, lo + 10, marks=[v])])


def _add(obj, ws, say=None):
    t = sum(ws); steps = []; run = 0
    for w in ws: steps.append(f"{run + w}"); run += w
    return S([f"Put the {obj} on one side of a balance.", f"Add weights to the other side: {', '.join(f'{w} g' for w in ws)}.", "Level? Add the weights: " + ", ".join(steps) + " g."],
             [f"Draw the weights in a row: {' + '.join(str(w) for w in ws)}.", f"Count on from the biggest: {t} g."],
             say or f"“The {obj} balances {t} g of weights. Its mass is {t} g.”", [BAL([obj if obj in ("teddy", "apple", "ball", "cup") else "teddy"], ["cube"] * len(ws)),
                                                                                   NL(0, max(t + 5, 20), *[[sum(ws[:i]), sum(ws[:i + 1]), f"+{ws[i]}"] for i in range(len(ws))])])


add_support(L, {
    "prereq": [
        S(["Put a book and an apple on a balance.", "The apple side goes up.", "Up means lighter."], ["Draw the balance tipped.", "Circle the side that is up."], "“The side that goes up is lighter.”",
          [BAL(["teddy"], ["apple"])]),
        S(["Put out 5 rods, then 2 more rods.", "Count in 10s: 70."], ["Draw a number line in 10s.", "Start at 50. Jump 2 tens: 70."], "“5 tens and 2 tens is 7 tens.”",
          [BUN(70), NL(0, 100, [50, 70, "+20"], step=10, labels="all")]),
        S(["Put out pairs of cubes.", "Count on in 2s from 10: 12, 14, 16."], ["Draw jumps of 2 on a number line."], "“2 more each time.”", [NL(10, 20, [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"])]),
    ],
    "ido": [
        _add("pencil", [10, 2, 1]),
        _read(22),
        _read(55),
    ],
    "wedo": [
        _add("apple", [50, 20, 5]),
        _read(36),
        S(["Put 2 fruits on a balance.", "The heavier side goes down.", "Read both scales: 40 g and 70 g."], ["Draw 2 bars: 40 and 70.", "The longer bar is heavier."],
          "“70 g is more than 40 g: B is heavier.”", [_D(40), _D(70), CMP(40, 70)]),
        _read(14, "“The pointer is past 10. Count on: 14 g, not 4 g.”"),
    ],
    "youdo": [
        _add("ball", [10, 10]),
        _read(30),
        S(["Hold a paper clip in one hand.", "Hold a bag of 100 g in the other.", "The clip is very light: about 1 g."], ["Draw a tiny clip and a big bag.", "Write 1 g under the clip."],
          "“1 g is very light, like a paper clip.”", [_D(1), BAL(["cube"], ["cube"])]),
        _read(46),
        _add("cup", [50, 10, 2, 1]),
        _read(65),
        S(["Read each scale: 58 g, 85 g, 38 g.", "Line up the numbers. The smallest is lightest."], ["Draw 3 bars: 58, 85, 38.", "The shortest bar is lightest."],
          "“The smallest mass is the lightest: 38 g.”", [_D(58), _D(85), _D(38)]),
        S(["Weigh a toy with big cubes, then with small cubes.", "The number of cubes changes.", "Weigh it in grams: always the same."], ["Draw big and small cubes.", "A gram is always one size."],
          "“Cubes can be different sizes. A gram is always the same.”", [BAL(["teddy"], ["cube", "cube", "cube"]), _D(30)]),
    ],
    "exit": [
        _read(44),
        _add("book", [50, 20, 2]),
    ],
})

warm_guides(L, [
    W("In this box we add 8 and 5.", ["Show 8 on a ten frame.", "Move 2 from the 5 to fill it.", "10 and 3 is 13."], "Make 10 first: 5 is 2 and 3.",
      "Frame: “8 + 5 = ___.”", "Use two ten frames.", "Writing 12 or 14. Response: “Fill the frame. How many are left?”", [TF(8, 5)],
      S(["Put 8 and 5 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 3 is 13."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 3 more."],
        "“Make 10. 10 and 3 is 13.”", [TF(8, 5), NL(0, 20, [8, 10, "+2"], [10, 13, "+3"])])),
    W("In this box we find the heavier one.", ["Look at the balance.", "The melon side went down.", "Down means heavier: circle melon."], "The heavier side goes down.",
      "Frame: “The melon is heavier.”", "Use a real balance.", "Circling the apple (it is up high). Response: “Down is heavier.”", [BAL(["ball"], ["apple"])],
      S(["Put 2 objects on a balance.", "Watch which side goes down."], ["Draw the balance tipped.", "Circle the side that is down."], "“The side that goes down is heavier.”", [BAL(["ball"], ["apple"])])),
    W("In this box we compare 45 and 54.", ["Look at the tens first.", "45 has 4 tens. 54 has 5 tens.", "Write <."], "Compare the tens first.",
      "Frame: “45 is less than 54.”", "Build both with rods and cubes.", "Writing > (5 is big). Response: “Which has more tens?”", [CMP(45, 54), BUN(45), BUN(54)],
      S(["Build 45 and 54 with rods and cubes.", "54 has 1 more rod."], ["Find both on a hundred square.", "45 comes first: it is less."], "“Fewer tens means less.”", [BUN(54), HUND([45, 54])])),
    W("In this box we add 36 and 22.", ["Ones: 6 + 2 = 8.", "Tens: 3 + 2 = 5.", "Write 58."], "Add the ones, then the tens.",
      "Frame: “36 + 22 = ___.”", "Build both with base ten.", "Writing 14 (adding the digits). Response: “Ones with ones, tens with tens.”", [COL("+", 36, 22), BUN(36), BUN(22)],
      S(["Build 36 and 22 with rods and cubes.", "Push the ones together: 8. The tens: 5."], ["Draw sticks and dots for both.", "Count: 58."], "“Ones with ones. Tens with tens.”",
        [COL("+", 36, 22), BUN(58)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Measuring mass in grams is Grade 3 (3.MD.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 5}),
        dict(mode='tap', card='word', prompt='Point to the heavier one.', choices=['melon', 'apple'], answer='melon', correct_when='Points to or taps melon: melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['apple']}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: <', tool={'k': 'compare', 'a': 45, 'b': 54}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[57, 58, 59], answer=58, correct_when='Shows 58 (the number cards): 58', tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the lighter one.', choices=['book', 'apple'], answer='apple', correct_when='Points to or taps apple: apple', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['apple']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 + 20 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'numberline', 'from': 0, 'to': 100}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[14, 16, 18], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'numberline', 'from': 10, 'to': 20}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 + 2 + 1 = ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}, {'prompt': '___ g.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Says 13 and 13 (or holds up the cards): 13; 13 g', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[21, 22, 23], answer=22, correct_when='Shows 22 (the number cards): 22 g', tool={'k': 'scale', 'mode': 'dial', 'value': 22, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): 55 g', tool={'k': 'scale', 'mode': 'dial', 'value': 55, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75 g', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36 g', tool={'k': 'scale', 'mode': 'dial', 'value': 36, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='point', prompt='Point to the heavier fruit.', at=2, correct_when='Points to B (70 g)', tool={'k': 'scale', 'mode': 'dial', 'value': 40, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 14 g.', tool={'k': 'scale', 'mode': 'dial', 'value': 14, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 g', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30 g', tool={'k': 'scale', 'mode': 'dial', 'value': 30, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['1 g', '50 g', '100 g'], answer='1 g', correct_when='Points to or taps 1 g: a) 1 g', tool={'k': 'scale', 'mode': 'dial', 'value': 80, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 (the number cards): 46 g', tool={'k': 'scale', 'mode': 'dial', 'value': 46, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[62, 63, 64], answer=63, correct_when='Shows 63 (the number cards): 63 g', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube']}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['60 g', '65 g', '70 g', '56 g'], answer='65 g', correct_when='Points to or taps 65 g: b) 65 g', tool={'k': 'scale', 'mode': 'dial', 'value': 65, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='point', prompt='Point to the lightest.', at=3, correct_when='Points to C (38 g)', tool={'k': 'scale', 'mode': 'dial', 'value': 58, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='say', prompt='Tell me the answer and how you know.', frame='Cubes can be ___ sizes., A gram is always the ___.', correct_when='Says it (or points while the adult says it): different; same', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[43, 44, 45], answer=44, correct_when='Shows 44 (the number cards): 44 g', tool={'k': 'scale', 'mode': 'dial', 'value': 44, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[71, 72, 73], answer=72, correct_when='Shows 72 (the number cards): 72 g', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube', 'cube']}),
    ],
})
