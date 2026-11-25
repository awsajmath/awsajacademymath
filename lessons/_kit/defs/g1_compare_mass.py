"""Grade 1 · Compare mass.
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 1 teaching slides, worksheet, answers, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). A balance scale compares mass: the heavier object pushes its
side down, the lighter side goes up, level means the same mass. Measure mass in cubes (the book balances 5 cubes) and
compare by the number of cubes. Bigger is not always heavier. Simplified for Grade 1 (SPED / ELL). CCSS K.MD.A.2 as
listed on the site. Test formats practised: "circle all that apply", True / False with "Explain why", 3-option
choices, a 2-step word problem with a working grid. Pictures are our own: balance scales with plain objects and
cubes. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, finish, W)
from defs._yb49 import balance as _bal
from defs._k_w09 import trk
from defs.g1_count_money_pence import C

SC = lambda l, r: {"k": "scale", "mode": "balance", "left": l, "right": r}
GR = {"k": "grid", "cols": 8, "rows": 5}
CUBES = lambda n: ["cube"] * n


def balance(left, right, tip, w=360):
    """a big balance scale (marked as a picture to look at closely, so the sheet gives it room)."""
    return W(_bal(left, right, tip, W=w))

WARM4 = [
    calc("9 + 6 =", "15", "Add within 20", "fluency"),
    Wm(wq("How much money?", C(10, 10, 5)) + big("{B} dh"), "25 dh", "How much money? 10 dh, 10 dh, 5 dh", "Money", "last month"),
    Wm(wq("Count in 5s.", trk([30, 35, 40, None, None], cell=64, h=60, fs=30)), "45, 50", "Count in 5s: 30, 35, 40, ___, ___", "Count in 5s", "last week"),
    Wm(wq("Compare. Write &lt;, &gt; or =.", None, None) + big("45 {B} 54"), "<", "45 ___ 54", "Compare numbers", "last term"),
]

L = dict(
    id="G1_Compare_mass", warm_h=30, check_h=46,
    tools=["scale", "cube", "counters", "numbertrack"],
    grade="Grade 1",
    title="Compare mass",
    ican="I can use a balance to find which is heavier or lighter.",
    ccss="K.MD.A.2",
    wrm="WRM Year 2 · Spring Block 4 · Step 1",
    prereq=[
        dict(q=wq("Circle the bigger number.", None, None) + choices(["7", "4"]), a="7", slide="Which is bigger: 7 or 4?"),
        calc("5 + 3 =", "8", "Add", "check"),
        dict(q=wq("Circle the word that means harder to lift.", None, None) + choices(["heavy", "light"]), a="heavy", slide="Harder to lift: heavy or light?"),
    ],
    intro=dict(
        vocab=[("heavier", "harder to lift: its side goes down"), ("lighter", "easier to lift: its side goes up"),
               ("balance", "level: they have the same mass")],
        svg=_bal("melon", "apple", "left", W=380),
        rule="The heavier side goes down. The lighter side goes up. Level means the same mass.",
        stem="The ___ is heavier than the ___. The ___ is lighter than the ___.",
    ),
    ido=[
        dict(prompt="Circle the heavier object.", svg=balance("melon", "apple", "left"), work=choices(["melon", "apple"]), a="melon",
             notes="The melon side is down, so the melon is heavier. The apple side is up: it is lighter."),
        dict(prompt="Count the cubes.", svg=balance("book", CUBES(5), "level", w=372), work=fr("The book balances {B} cubes."), a="5",
             notes="The scale is level, so the book and the cubes have the same mass. 5 cubes."),
        dict(prompt="The cup balances 2 cubes. The can balances 4 cubes. Circle the heavier.", svg=None, work=choices(["cup", "can"]), a="can",
             notes="4 cubes is more than 2 cubes, so the can is heavier. More cubes, more mass."),
    ],
    wedo=[
        dict(prompt="Complete. Circle the word.", svg=balance("apple", "pencil", "left"), work=fr("The pencil is ___ than the apple.") + choices(["heavier", "lighter"]),
             a="lighter"),
        dict(prompt="Count the cubes.", svg=balance("cup", CUBES(4), "level"), work=fr("The cup balances {B} cubes."), a="4"),
        dict(prompt="Circle True or False. The can is heavier than 3 cubes.", svg=balance("can", CUBES(3), "right"), work=TF, a="False (the cubes go down)"),
        dict(prompt="The apple balances 3 cubes. The ball balances 5 cubes. Circle the lighter.", svg=None, work=choices(["apple", "ball"]), a="apple"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the heavier object.", svg=balance("melon", "spoon", "left"), work=choices(["melon", "spoon"]), a="melon"),
        dict(stars=1, prompt="Circle the lighter object.", svg=balance("book", "pencil", "left"), work=choices(["book", "pencil"]), a="pencil"),
        dict(stars=1, prompt="Count the cubes.", svg=balance("car", CUBES(6), "level"), work=fr("The car balances {B} cubes."), a="6"),
        dict(stars=2, prompt="Circle the words.", svg=balance("cup", "apple", "level"), work=choices(["heavier", "lighter", "the same mass"]), a="the same mass"),
        dict(stars=2, prompt="The bag balances 6 cubes. The cup balances 2 cubes. Circle the lighter.", svg=None, work=choices(["bag", "cup"]), a="cup"),
        dict(stars=2, prompt="Circle all that are true.", svg=balance("bottle", "pencil", "left"),
             work=choices(["The bottle is heavier.", "The pencil is lighter.", "The pencil is heavier."]), a="The bottle is heavier. The pencil is lighter."),
        dict(stars=3, prompt="The bag balances 7 cubes. The book balances 4 cubes. 1. Circle the heavier. 2. Find how many more cubes.",
             multistep=True, work=True, a="the bag; 3 more cubes (7 − 4 = 3)"),
        dict(stars=3, prompt="Tiny says: “The ball is heavier. Its side is up.” Is Tiny right? Explain why.", svg=balance("ball", "book", "right"),
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="No: the book side is down, so the book is heavier"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the heavier object. Explain why.", svg=balance("ball", "apple", "left"), work=choices(["ball", "apple"]) + fr("I know because ___."),
             a="ball: its side is down"),
        dict(wide=True, prompt="The apple balances 3 cubes. The melon balances 5 cubes. Circle the heavier.", svg=None, work=choices(["apple", "melon"]),
             a="melon (5 cubes is more than 3)"),
    ],
)
L["student_intro"] = "In this lesson we will use a balance. We will find which is heavier and which is lighter."
finish_warm(L, WARM4, "Give cubes for box 1, coins for box 2, a number track for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 1 · Compare mass"
L["guide_url"] = "https://drive.google.com/file/d/128E8XUZPI5YeffvHwh4yOCRqBHhijBh6/view"
L["guide"] = guide(
    one="A balance scale compares mass: the heavier object pushes its side down, the lighter side goes up, and level means the same mass: “The ___ is heavier than the ___.”",
    dnm="down means heavier. Bigger is not always heavier: look at the scale, not the size.",
    model="A real balance scale with classroom objects and cubes; the pictures show the same.",
    avoid="Grams and kilograms (later); judging mass by size.",
    strands=["add within 20 (fluency)", "money (last month)", "count in 5s (last week)", "compare numbers (last term)"],
    checks=["7 is bigger than 4.", "5 + 3 = 8.", "Heavy means harder to lift."],
    gate="if heavier and lighter are not secure, stay here: lift 2 real objects, one in each hand, and say “heavier” and “lighter”.",
    vocab=[("heavier", "harder to lift: its side goes down"), ("lighter", "easier to lift: its side goes up"), ("balance", "level: the same mass")],
    words=["“Which side is down? So which is heavier?”", "“Is the scale level? What does that tell us?”", "“How many cubes balance the book?”"],
    routine="Look at the scale, find the side that is down, say the sentence, circle or write.",
    route=["Hold 2 objects: say heavier and lighter.", "Put them on a real balance: the heavier side goes down.",
           "Level: the 2 sides have the same mass.", "Measure with cubes: add cubes until the scale is level, count them.",
           "Compare by cubes: more cubes, heavier.", "Tiny’s mistake: a small object can be heavier."],
    ido_watch=["<b>Says the side that is up is heavier:</b> “Push down on one pan. Which side goes down? The heavy side.”",
               "<b>Counts cubes when the scale is not level:</b> “Is it level? Only level means the same.”"],
    talk="Partner A points to the side that is down, partner B says “The ___ is heavier than the ___.” Swap.",
    wedo_watch=["<b>Says heavier for the pencil:</b> “Its side is up. Up is lighter.”",
                "<b>Picks the object with fewer cubes as heavier:</b> “More cubes means more mass.”"],
    stuck="Use a real balance and real objects. Forced choice: “Down or up?” before “Heavier or lighter?”",
    indep="Check every student's first ★ problem within 2 minutes. A real balance on the table. Read each question aloud.",
    skip="Protect: down = heavier, up = lighter, level = same mass. Leave the 2-step cube problem and Explain item until reading the scale is secure.",
    exits=["ball: reads the scale and explains with “its side is down”.", "melon: compares with cube counts (5 &gt; 3)."],
    show="Show the ball and apple scale. “Which side is down? How do you know it is heavier?”",
    stems="“The ___ is heavier than the ___.” “The ___ is lighter than the ___.” “The ___ balances ___ cubes.”",
    support="A real balance scale, cubes, classroom objects (a book, a cup, an apple).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: heavier, lighter, balance.",
                      point="The heavier object pushes its side down; level means both sides have the same mass.",
                      ell="Push one hand down: “heavier”. Lift the other hand up: “lighter”. Hold both level: “balance”.",
                      student="“The melon is heavier than the apple.” Rehearse: choral, partner, on your own.",
                      tier2="Students hold a book and a pencil, one in each hand, then put them on a real balance.",
                      watch="Students who think up means heavier. Response: “The heavy one pulls its side down.”")

attach(L, {
    "prereq": [
        N("In this problem we find the bigger number.", "7 is more than 4.", ["Count to 7.", "Count to 4.", "Circle 7."],
          "Frame: “7 is bigger than 4.”", "Build 2 cube towers.", "Circling 4. Response: “Which tower is taller?”"),
        N("In this problem we add 5 and 3.", "5 and 3 more is 8.", ["Start at 5.", "Count on 3.", "Write 8."],
          "Frame: “5 + 3 = 8.”", "Use cubes.", "Writing 7. Response: “Count on from 5.”", tools=[GR]),
        N("In this problem we use the word heavy.", "Heavy things are harder to lift.", ["Lift a book.", "Lift a pencil.", "Circle heavy."],
          "Frame: “Heavy means harder to lift.”", "Hold 2 real objects.", "Circling light. Response: “Which is harder to lift?”"),
    ],
    "ido": [
        N("In this problem we read a balance.", "The melon pushes its side down because it is heavier.", ["Find the side that is down.", "It is the melon.", "Circle melon."],
          "Frame: “The melon is heavier than the apple.”", "Use a real balance.", "Circling apple. Response: “Which side is down?”",
          say="“Which side is down? So which is heavier?”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem we measure with cubes.", "The scale is level, so the book has the same mass as 5 cubes.", ["Is it level? Yes.", "Count the cubes.", "Write 5."],
          "Frame: “The book balances 5 cubes.”", "Add cubes to a real balance until it is level.", "Counting before it is level. Response: “Only level means the same.”",
          tools=[SC(["teddy"], CUBES(5))]),
        N("In this problem we compare cube counts.", "The can balances more cubes (4 &gt; 2), so it is heavier.", ["Cup: 2 cubes.", "Can: 4 cubes.", "4 is more: circle can."],
          "Frame: “The can is heavier because 4 is more than 2.”", "Build 2 towers: 2 and 4.", "Circling cup. Response: “Which has more cubes?”"),
    ],
    "wedo": [
        N("In this problem we use the word lighter.", "The pencil side is up, so the pencil is lighter.", ["Find the side that is up.", "It is the pencil.", "Circle lighter."],
          "Frame: “The pencil is lighter than the apple.”", "Use a real balance.", "Circling heavier. Response: “Up is lighter.”", tools=[SC(["apple"], ["leaf"])]),
        N("In this problem we measure with cubes.", "Level means the same mass: the cup has the mass of 4 cubes.", ["Is it level? Yes.", "Count the cubes.", "Write 4."],
          "Frame: “The cup balances 4 cubes.”", "Use a real balance.", "Writing 3. Response: “Touch each cube as you count.”", tools=[SC(["cup"], CUBES(4))]),
        N("In this problem we check a fact.", "The cubes side is down, so the cubes are heavier and the can is lighter.", ["Find the side that is down.", "It is the cubes.", "Circle False."],
          "Frame: “The can is lighter than 3 cubes.”", "Use a real balance.", "Circling True. Response: “Which side is down?”", tools=[SC(["cup"], CUBES(3))]),
        N("In this problem we compare cube counts.", "The apple balances fewer cubes (3 &lt; 5), so it is lighter.", ["Apple: 3.", "Ball: 5.", "Fewer cubes: circle apple."],
          "Frame: “The apple is lighter because 3 is less than 5.”", "Build 2 towers.", "Circling ball. Response: “Lighter has fewer cubes.”"),
    ],
    "youdo": [
        N("In this problem we read a balance.", "The melon side is down: it is heavier.", ["Find the side that is down.", "Circle it."], "Frame: “The melon is heavier.”",
          "Use a real balance.", "Circling spoon. Response: “Which side is down?”", tell="“Down is heavier.”"),
        N("In this problem we find the lighter object.", "The pencil side is up: it is lighter.", ["Find the side that is up.", "Circle it."], "Frame: “The pencil is lighter.”",
          "Use a real balance.", "Circling book. Response: “Lighter goes up.”", tell="“Up is lighter.”"),
        N("In this problem we measure with cubes.", "Level: the car has the mass of 6 cubes.", ["Check it is level.", "Count the cubes.", "Write 6."], "Frame: “The car balances 6 cubes.”",
          "Touch each cube.", "Writing 5. Response: “Count again.”", tell="“Touch each cube as you count.”", tools=[SC(["car"], CUBES(6))]),
        N("In this problem we read a level scale.", "Level means the same mass.", ["Is a side down? No.", "It is level.", "Circle the same mass."],
          "Frame: “The cup and the apple have the same mass.”", "Use a real balance.", "Circling heavier. Response: “Is one side down?”",
          tell="“Level means the same.”", tools=[SC(["cup"], ["apple"])]),
        N("In this problem we compare cube counts.", "2 is fewer than 6, so the cup is lighter.", ["Bag: 6.", "Cup: 2.", "Circle cup."],
          "Frame: “The cup is lighter because 2 is less than 6.”", "Build 2 towers.", "Circling bag. Response: “Lighter has fewer cubes.”",
          tell="“Fewer cubes is lighter.”"),
        N("In this problem we circle all that are true.", "The bottle is down (heavier) and the pencil is up (lighter): 2 are true.",
          ["Read each sentence.", "Check the scale.", "Circle all the true ones."], "Frame: “The bottle is heavier.”", "Read each sentence aloud.",
          "Circling only 1. Response: “Circle all that are true.”", tell="“There can be more than 1 answer.”"),
        N("In this problem we do 2 steps.", "7 cubes is more than 4, so the bag is heavier; 7 − 4 = 3 more cubes.",
          ["Compare 7 and 4.", "Circle the bag.", "Find the difference: 7 − 4 = 3."], "Frame: “The bag is heavier by 3 cubes.”",
          "Build towers of 7 and 4 on the grid.", "Writing 11 (7 + 4). Response: “How many more? Find the difference.”",
          tell="“Do step 1, then step 2.”", reveals="Compares mass with cubes. Skip if overloaded.", tools=[GR]),
        N("In this problem we check Tiny’s idea.", "Up means lighter: the ball side is up, so the book is heavier.", ["Find the side that is down: the book.", "So the ball is lighter.", "Circle No."],
          "Frame: “Tiny is wrong because the book side is down.”", "Use a real balance.", "Circling Yes. Response: “Is up heavier or lighter?”",
          tell="“Look at which side is down.”", tools=[SC(["ball"], ["teddy"])]),
    ],
    "exit": [
        N("In this problem we read a balance and explain.", "The ball side is down, so the ball is heavier.", ["Find the side that is down.", "Circle ball.", "Say why."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling apple. Note it.", reveals="Reads the scale and explains."),
        N("In this problem we compare cube counts.", "5 is more than 3, so the melon is heavier.", ["Compare 3 and 5.", "Circle melon."],
          "Read the question aloud.", "Read aloud.", "Circling apple. Note it.", reveals="Compares mass with cubes."),
    ],
})
finish(L)
