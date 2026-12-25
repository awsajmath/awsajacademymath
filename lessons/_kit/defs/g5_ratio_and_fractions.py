"""Grade 5 · Ratio and fractions.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 4 teaching slides, worksheet, TA pre-teach, true or false and its Guide D
teaching guide (Curriculum Hub). A ratio compares part with part; a fraction compares a part with the whole. In
a : b the whole is a + b parts, so the fractions are a out of a + b and b out of a + b. 1 : 2 is not one half: there
are 3 parts, so the first part is one third. From a fraction back to a ratio: find the other part. All fractions are
stacked (sf() and stacked answer boxes). Test formats: circle 1 answer (a, b, c, d), circle all that apply,
True / False, "Explain". Pictures are our own: two-color counters, ratio bars split into the whole. Year build yb63."""
from defs._yb63 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, TF, wq, Wm, calc, mc, tf_rows,
                        finish, crow, rbars, fbar, segbar, W, RED, BLU, YEL, GRN, ORANGE, PURP)
from defs._yb35 import sf, SFB

FB = lambda den, shaded: {"k": "fractionbar", "den": den, "shaded": shaded}
BAR = lambda *parts: {"k": "barmodel", "mode": "partwhole", "whole": sum(parts), "parts": list(parts)}
WHOLE = fr("There are {B} parts altogether.")
FRAC = lambda w: fr(f"The fraction that is {w} is {SFB}")
RAT = lambda a, b: fr(f"{a} to {b}: {{B}} : {{B}}")

WARM4 = [
    calc("56 ÷ 7 =", "8", "Division", "fluency"),
    Wm(wq("Convert to centimeters.", None, "6 m = {B} cm"), "600", "6 m = ___ cm", "Measurement", "last week"),
    Wm(wq("How many edges does a cube have?", None, "{B}"), "12", "How many edges does a cube have?", "Geometry", "last term"),
    calc("3,605 + 2,798 =", "6,403", "Addition", "last month"),
]

L = dict(
    id="G5_Ratio_and_fractions", warm_h=30, check_h=46,
    tools=["fractionbar", "barmodel", "counters"],
    grade="Grade 5",
    title="Ratio and fractions",
    ican="I can find the fractions in a ratio, and a ratio from a fraction.",
    ccss="6.RP.A.1",
    wrm="WRM Year 6 · Spring Block 1 · Step 4",
    prereq=[
        dict(q=f'What fraction is shaded? Circle 1 answer.{vis(fbar(4, 3, cell=64))}{mc(["3/4", "1/4", "3/1"])}', a="a) 3/4", slide="What fraction is shaded?"),
        dict(q=wq("Write the ratio of red to blue.", crow([(2, RED), (5, BLU)], r=22), "{B} : {B}"), a="2 : 5", slide="red : blue = ___ : ___"),
        dict(q=wq("Find the number of parts altogether.", None, "2&nbsp;:&nbsp;3 has {B} parts"), a="5", slide="2 : 3 has ___ parts altogether."),
    ],
    intro=dict(
        vocab=[("ratio", "compares a part with a part"), ("fraction", "compares a part with the whole"),
               ("whole", "all the parts added together")],
        svg=crow([(3, RED), (4, YEL)], r=28),
        rule=f"Count the whole first. The fraction is a part out of the whole. The ratio is part to part.",
        stem="There are ___ parts altogether. The fraction that is ___ is ___.",
    ),
    ido=[
        dict(prompt="3 red and 4 yellow. Write the ratio and the fractions.", svg=crow([(3, RED), (4, YEL)], r=28),
             work=RAT("red", "yellow") + WHOLE + FRAC("red"), a="3 : 4; 7 parts; red is 3/7, yellow is 4/7",
             notes="Ratio: part to part, 3 : 4. Whole: 3 + 4 = 7. Fraction red: 3 out of 7."),
        dict(prompt="blue : green = 1 : 2. Is blue 1/2 of the bar? Find the fraction that is blue.", svg=segbar([(1, BLU, "blue"), (2, GRN, "green")], cell=130, fs=30, total="the whole"),
             work=WHOLE + FRAC("blue"), a="No. 3 parts altogether, so blue is 1/3.",
             notes="1 : 2 is not one half. Count the whole: 1 + 2 = 3 parts. Blue is 1 out of 3."),
        dict(prompt=f"4/9 of the fruit are apples. The rest are pears. Write apples : pears.", svg=fbar(9, 4, cell=56, col=RED),
             work=RAT("apples", "pears"), a="4 : 5",
             notes="9 parts in the whole. Apples 4, so pears are 9 − 4 = 5. Ratio part to part: 4 : 5."),
    ],
    wedo=[
        dict(prompt="Write the fraction that is green.", svg=crow([(2, GRN), (3, PURP)], r=28), work=WHOLE + FRAC("green"), a="5 parts; 2/5",
             notes="Whole: 2 + 3 = 5. Green is 2 out of 5."),
        dict(prompt="A : B : C = 1 : 2 : 4. Write each fraction of the whole.", svg=W(segbar([(1, RED, "A"), (2, BLU, "B"), (4, YEL, "C")], total="the whole")),
             work=fr(f"A = {SFB} &nbsp; B = {SFB} &nbsp; C = {SFB}"), a="1/7, 2/7, 4/7",
             notes="Add all the parts: 1 + 2 + 4 = 7. Each fraction is out of 7."),
        dict(prompt="Laith says: “1 : 2 is the same as 1/2.” Circle True or False.", work=TF,
             a="False. 1 : 2 has 3 parts, so the first part is 1/3.", notes="Draw 1 red and 2 blue. Red is 1 of 3 counters."),
        dict(prompt=f"1/4 of a bar is blue. The rest is white. Which ratio is blue : white? Circle 1 answer.", svg=fbar(4, 1, cell=70),
             work=mc(["1 : 4", "1 : 3", "3 : 1"]), a="b) 1 : 3", notes="4 parts: 1 blue, 3 white. Part to part: 1 : 3."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the ratio and the fraction.", svg=crow([(1, RED), (3, YEL)], r=30),
             work=RAT("red", "yellow") + FRAC("red"), a="1 : 3; red is 1/4"),
        dict(stars=1, prompt="Write the fraction that is blue.", svg=rbars([("blue", 3, BLU), ("orange", 2, ORANGE)], cell=60),
             work=WHOLE + FRAC("blue"), a="5 parts; 3/5"),
        dict(stars=1, prompt="green : purple = 2 : 5. Find how many parts there are altogether.", work=WHOLE, a="7"),
        dict(stars=2, prompt="boys : girls = 4 : 5. Find the fraction that is girls.", work=FRAC("girls"), a="5/9"),
        dict(stars=2, prompt=f"2/7 of the cars are red. The rest are white. Write red : white.", work=RAT("red", "white"), a="2 : 5"),
        dict(stars=2, wide=True, prompt="A ratio is 3 : 5. Circle all that are true.",
             work=mc([f"The first part is 3/8.", f"The first part is 3/5.", "There are 8 parts.", f"The second part is 5/8."]),
             a="a), c) and d)"),
        dict(stars=3, wide=True, prompt="Circle True or False.",
             work=tf_rows(f"In 2 : 3, the first part is 2/5.", f"1 : 1 means each part is 1/2.", f"In 1 : 2 : 3, the last part is 3/5."),
             a="True; True; False (3/6)"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt=f"A drink is juice and water in the ratio 1 : 3. Find the fraction that is juice. The drink is 400 ml. Find how much juice there is.",
             a="1/4 is juice. 400 ÷ 4 = 100 ml of juice."),
    ],
    exit=[
        dict(wide=True, prompt="blue : green = 2 : 3. Find the number of parts and the fraction that is blue.", work=WHOLE + FRAC("blue"), a="5; 2/5"),
        dict(wide=True, prompt="Circle True or False: 1 : 2 is the same as 1/2. Explain.", work=TF + fr("because {B}"),
             a="False. There are 3 parts, so it is 1/3."),
    ],
)
L["student_intro"] = "In this lesson we will see how a ratio and a fraction are linked."
finish_warm(L, WARM4, "Multiplication chart for box 1; a meter stick for box 2; a cube to touch for box 3; place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 4 · Ratio and fractions"
L["guide_url"] = "https://drive.google.com/file/d/1m3L0uybchL67RBR9UTVceJ9-luFTDYhj/view"
L["guide"] = guide(
    one="A ratio compares part with part, while a fraction compares a part with the whole, so a : b has a + b parts: “There are ___ parts altogether. The fraction that is ___ is ___.”",
    dnm="count the whole first: add the parts. 1 : 2 is not one half; there are 3 parts, so it is one third.",
    model="Counters or a bar split into all the parts; write the ratio and the fractions side by side.",
    avoid="Using one part of the ratio as the denominator. Scale drawing (a later step).",
    strands=["division (fluency)", "measurement (last week)", "addition (last month)", "geometry (last term)"],
    checks=["3 out of 4 parts shaded.", "red : blue = 2 : 5.", "2 : 3 has 5 parts."],
    gate="if a student says 1 : 2 is one half, stop: 12 counters in a cup; the denominator counts all the counters, not one part.",
    vocab=[("ratio", "compares a part with a part"), ("fraction", "compares a part with the whole"), ("whole", "all the parts added together")],
    words=["“How many counters are there altogether? That is the whole.”", "“The fraction compares one part with the whole; the ratio compares part with part.”",
           "“In 2 : 3, how many parts altogether?”", "“Is 1 : 2 the same as one half? Count the whole and show me.”"],
    routine="Count the whole, write each fraction over the whole, write the ratio part to part, say what is the same and different.",
    route=["Counters: 3 red, 4 yellow: ratio 3 : 4.", "Whole: 7, so 3 sevenths and 4 sevenths.", "1 : 2 is not one half: 3 parts.",
           "Three-part ratio: three fractions over the total.", "Fraction to ratio: find the other part."],
    ido_watch=["<b>1 : 2 = one half:</b> “Count the whole: 3 parts. Red is 1 of 3.”", "<b>Fraction to ratio as 1 : 4:</b> “Count the OTHER part: 3.”"],
    talk="Partner A says the ratio (part to part); partner B says the fraction (part out of the whole). Swap.",
    wedo_watch=["<b>Uses 4 as the whole in 1 : 2 : 4:</b> “Add all 3 parts: 7.”", "<b>Agrees with Laith:</b> “Draw it. How many counters?”"],
    stuck="Shade a bar, count all the parts aloud, then name the fraction.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars on the tables.",
    skip="Protect: ratio to fractions using the whole, and 1 : 2 is not one half. Leave the three-part and drink problems until the two-part link is secure.",
    exits=["2 : 3: 5 parts, blue is 2 fifths: ratio to whole to fraction.", "1 : 2 is not one half: rejects the whole-ignoring error."],
    show="Show 1 red and 2 blue counters. “What fraction are red? Is 1 : 2 the same as one half? Prove it.”",
    stems="“There are ___ parts altogether.” “The fraction that is ___ is ___.” “The ratio of ___ to ___ is ___ : ___.” “1 : 2 is not one half, because there are 3 parts.”",
    support="Two-color counters, fraction bars, bar model, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ratio, fraction, whole.",
                      point="The ratio leaves the whole hidden; adding the parts finds the whole, and the whole is the denominator of each fraction.",
                      ell="Point to the whole set: “whole”. Point to the red: “part”. Chorus “part to part” and “part out of the whole”.",
                      student="“There are 7 parts altogether. The fraction that is red is 3 sevenths.” Choral, partner, alone.",
                      tier2="Counters in a cup: tip them out, count all, then count one color.",
                      watch="Students who use one part as the denominator. Response: “Count the whole first.”")

attach(L, {
    "prereq": [
        N("In this problem we name a fraction.", "3 of the 4 equal parts are shaded: 3 quarters.", ["Count all parts: 4.", "Count shaded: 3.", "Circle a)."],
          "Frame: “3 out of 4 parts are shaded.”", "Fraction bar tool.", "Circling c) (shaded over not shaded). Response: “The bottom is ALL the parts.”", tools=[FB(4, 3)]),
        N("In this problem we write a ratio.", "Red first: 2. Blue: 5. 2 : 5.", ["Count red.", "Count blue.", "Write 2 : 5."],
          "Frame: “The ratio of red to blue is 2 to 5.”", "Counters.", "Writing 5 : 2. Response: “Red is first.”", tools=[{"k": "counters", "n": 7}]),
        N("In this problem we find the whole.", "2 parts and 3 parts make 5 parts.", ["2 + 3.", "5 parts."], "Frame: “There are 5 parts altogether.”", "Bar model.",
          "Writing 3. Response: “Add both parts.”", stuck="Gate: if students use one part as the whole, count real counters first.", tools=[BAR(2, 3)]),
    ],
    "ido": [
        N("In this problem we write a ratio and a fraction.", "The ratio compares red with yellow (3 : 4); the fraction compares red with all 7 counters (3 sevenths).",
          ["Ratio: 3 : 4.", "Whole: 3 + 4 = 7.", "Red: 3 out of 7.", "Yellow: 4 out of 7."], "Point to the whole set, then the red; chorus.", "Counters to count.",
          "Writing red as 3 quarters. Response: “Count the whole first.”", say="“How many counters altogether? That is the whole.”",
          student="“There are 7 parts altogether. The fraction that is red is 3 sevenths.”", tools=[FB(7, 3)]),
        N("In this problem we test 1 : 2 and one half.", "1 : 2 hides the whole. 1 + 2 = 3 parts, so blue is 1 third, not 1 half.",
          ["Count the parts: 3.", "Blue: 1 of 3.", "Write 1 over 3."], "Frame: “1 : 2 is not one half because there are 3 parts.”", "1 blue, 2 green counters.",
          "Saying one half. Response: “How many counters altogether?”", tools=[FB(3, 1)]),
        N("In this problem we go from a fraction to a ratio.", "The whole is 9 parts; apples 4, so pears 5; ratio part to part: 4 : 5.",
          ["Whole: 9.", "Apples: 4.", "Pears: 9 − 4 = 5.", "Write 4 : 5."], "Frame: “The other part is ___.”", "Shade 4 of 9 on a bar.", "Writing 4 : 9. Response: “Part to part, not part to whole.”", tools=[FB(9, 4)]),
    ],
    "wedo": [
        N("In this problem we find a fraction.", "Whole 5, green 2: 2 fifths.", ["Count all: 5.", "Count green: 2.", "Write 2 over 5."],
          "Partner A counts the whole; B writes.", "Counters.", "Writing 2 thirds. Response: “Count ALL the counters.”", tools=[FB(5, 2)]),
        N("In this problem the ratio has 3 parts.", "Add all parts: 7. Each fraction is out of 7.", ["Add: 1 + 2 + 4 = 7.", "A: 1 out of 7.", "B: 2 out of 7.", "C: 4 out of 7."],
          "Frame: “There are 7 parts altogether.”", "Bar model with 7 parts.", "Using 4 as the whole. Response: “Add all 3 parts.”", tools=[BAR(1, 2, 4)]),
        N("In this problem we check Laith.", "1 : 2 has 3 parts, so the first part is one third. Laith is wrong.", ["Draw 1 red, 2 blue.", "Count: 3.", "Circle False."],
          "Frame: “Laith is wrong because there are 3 parts.”", "Counters.", "Circling True. Response: “Count the whole.”", tools=[FB(3, 1)]),
        N("In this problem we circle 1 answer.", "1 of 4 parts blue, 3 white: 1 : 3.", ["Whole: 4.", "Blue 1, white 3.", "Circle b)."],
          "Read each choice aloud.", "Shade the bar.", "Choosing 1 : 4. Response: “Part to part: how many are white?”", tools=[FB(4, 1)]),
    ],
    "youdo": [
        N("In this problem we write a ratio and a fraction.", "1 : 3; whole 4; red is 1 quarter.", ["1. Ratio: 1 : 3.", "2. Whole: 4.", "3. Red: 1 out of 4."],
          "Frame: “The fraction that is red is 1 quarter.”", "Counters.", "Writing 1 third. Response: “Count the whole.”", tell="“Count the whole first.”", tools=[FB(4, 1)]),
        N("In this problem we find a fraction from bars.", "3 + 2 = 5; blue 3 fifths.", ["1. Add the parts: 5.", "2. Blue: 3.", "3. Write 3 over 5."],
          "Frame: “There are 5 parts altogether.”", "Bar model.", "Writing 3 halves. Response: “The bottom is the whole.”", tell="“Add the parts for the bottom number.”", tools=[BAR(3, 2)]),
        N("In this problem we find the whole.", "2 + 5 = 7.", ["1. Add the parts.", "2. Write 7."], "Frame: “7 parts altogether.”", "Bar model.",
          "Writing 5. Response: “Add both parts.”", tell="“Whole = all the parts added.”", tools=[BAR(2, 5)]),
        N("In this problem we find a fraction from a ratio.", "★★ 4 + 5 = 9; girls 5 ninths.", ["1. Whole: 9.", "2. Girls: 5.", "3. Write 5 over 9."],
          "Frame: “The fraction that is girls is 5 ninths.”", "Draw a bar of 9.", "Writing 5 quarters. Response: “Count the whole.”", tell="“Girls are the second part.”", tools=[BAR(4, 5)]),
        N("In this problem we find a ratio from a fraction.", "★★ Whole 7, red 2, white 5: 2 : 5.", ["1. Whole: 7.", "2. White: 7 − 2 = 5.", "3. Write 2 : 5."],
          "Frame: “The other part is 5.”", "Fraction bar of 7.", "Writing 2 : 7. Response: “Part to part.”", tell="“Find the other part first.”", tools=[FB(7, 2)]),
        N("In this problem we circle all that apply.", "★★ 3 : 5 has 8 parts: 3 eighths and 5 eighths.", ["1. Whole: 8.", "2. Check each statement.", "3. Circle a), c), d)."],
          "Read: “circle ALL”.", "Bar model of 8.", "Circling b). Response: “Is 5 the whole?”", tell="“There can be more than 1 answer.”", tools=[BAR(3, 5)]),
        N("In this problem we decide true or false.", "★★★ 2 : 3 has 5 parts (true); 1 : 1 has 2 parts, so halves (true); 1 : 2 : 3 has 6 parts, so the last is 3 sixths (false).",
          ["1. Add the parts each time.", "2. Check the fraction.", "3. Circle True or False."], "Read each line aloud.", "Bar models.", "Calling the last one true. Response: “Add all 3 parts.”",
          tell="“Find the whole each time.”", reveals="Reasons about part and whole. Skip if overloaded.", tools=[BAR(1, 2, 3)]),
        N("In this problem we use a fraction of an amount.", "★★★ 1 : 3 has 4 parts, so juice is 1 quarter; 400 ÷ 4 = 100 ml.", ["1. Whole: 4 parts.", "2. Juice: 1 quarter.", "3. 400 ÷ 4 = 100 ml."],
          "Frame: “Juice is 1 quarter of the drink.”", "Bar model of 400 in 4 parts.", "Writing 400 ÷ 3. Response: “How many parts altogether?”", tell="“Find the whole in parts first.”",
          reveals="Uses the link to solve a problem. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": 400, "groups": 4, "each": "?", "unit": "ml", "answer": 100}]),
    ],
    "exit": [
        N("In this problem we go from ratio to fraction.", "2 + 3 = 5; blue 2 fifths.", ["Add the parts.", "Write the fraction."], "Read the problem aloud.", "Allow counters.",
          "Writing 2 thirds. Note it for tomorrow.", reveals="5; 2 fifths. Ratio to whole to fraction."),
        N("In this problem we explain.", "False: 3 parts, so 1 third.", ["Decide.", "Explain."], "Read the problem aloud.", "Allow a sentence frame.",
          "Circling True. Note it for tomorrow.", reveals="False. Rejects the whole-ignoring error."),
    ],
})
finish(L)


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only; fractions in words) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


def RS(names, parts, ask, say):
    """a ratio with these parts: cubes in 2 or 3 colors snapped into one tower, then the bar of the whole."""
    w = sum(parts)
    lst = " and ".join(f"{n} {c}" for c, n in zip(names, parts))
    return _S([f"Snap {lst} cubes into one tower.", f"Count the whole tower: {w} cubes.", ask],
              [f"Draw a bar of {w} equal parts. Color {lst}.", "Write the ratio under the colors and each fraction over the whole bar."], say,
              [BAR(*parts), FB(w, parts[0])])


_add_support(L, {
    "prereq": [
        _S(["Fold a paper strip into 4 equal parts. Color 3.", "Count all the parts (4), then the colored ones (3)."], ["Draw the bar; write 3 over 4."], "“The bottom number counts all the parts.”", [FB(4, 3)]),
        _S(["Put out 2 red and 5 blue counters in 2 rows.", "Say red first: 2 to 5."], ["Draw the 2 rows. Write 2 : 5."], "“Ratio: part to part, in the order of the words.”", [{"k": "counters", "n": 7}, BAR(2, 5)]),
        _S(["Snap 2 red and 3 blue cubes into a tower.", "Count the tower: 5."], ["Bar of 2 and 3 parts: 5 altogether."], "“Add the parts to find the whole.”", [BAR(2, 3)]),
    ],
    "ido": [RS(["red", "yellow"], [3, 4], "Red is 3 of the 7 cubes: 3 sevenths.", "“Ratio: 3 : 4. Fraction: 3 out of 7.”"),
            RS(["blue", "green"], [1, 2], "Blue is 1 of the 3 cubes: 1 third, not 1 half.", "“1 : 2 has 3 parts, so blue is 1 third.”"),
            RS(["apple", "pear"], [4, 5], "Take the 4 apple cubes away: 5 pear cubes are left. 4 : 5.", "“9 parts in all. Apples 4, so pears 5.”")],
    "wedo": [RS(["green", "purple"], [2, 3], "Green is 2 of 5: 2 fifths.", "“Count the whole first: 5.”"),
             RS(["A", "B", "C"], [1, 2, 4], "A is 1 of 7, B is 2 of 7, C is 4 of 7.", "“Add all 3 parts: 7.”"),
             RS(["red", "blue"], [1, 2], "Red is 1 of 3 cubes: 1 third. Laith is wrong.", "“1 : 2 has 3 parts.”"),
             RS(["blue", "white"], [1, 3], "1 blue, 3 white: 1 : 3.", "“1 quarter blue means 1 blue part and 3 white parts.”")],
    "youdo": [RS(["red", "yellow"], [1, 3], "Red is 1 of 4: 1 quarter.", "“Ratio 1 : 3, whole 4.”"),
              RS(["blue", "orange"], [3, 2], "Blue is 3 of 5: 3 fifths.", "“Add the bars: 5 parts.”"),
              RS(["green", "purple"], [2, 5], "Count the tower: 7.", "“2 and 5 make 7 parts.”"),
              RS(["boy", "girl"], [4, 5], "Girls are 5 of 9: 5 ninths.", "“The whole is 4 + 5 = 9.”"),
              RS(["red", "white"], [2, 5], "2 red of 7, so 5 white: 2 : 5.", "“7 − 2 = 5 white.”"),
              RS(["first", "second"], [3, 5], "8 cubes: first 3 eighths, second 5 eighths.", "“3 : 5 has 8 parts.”"),
              _S(["Build towers for 2 : 3, 1 : 1 and 1 : 2 : 3.", "Count each tower: 5, 2, 6.", "Check each fraction against its tower."], ["Draw 3 bars: 5, 2 and 6 parts."],
                 "“Find the whole each time: 1 : 2 : 3 has 6 parts.”", [BAR(2, 3), BAR(1, 2, 3)]),
              _S(["Pour 1 cup of juice and 3 cups of water into a pitcher: 4 cups.", "Juice is 1 of 4 cups: 1 quarter.", "Share 400 ml into 4 equal parts: 100 ml."],
                 ["Bar of 400 ml in 4 parts: 1 part juice."], "“1 : 3 has 4 parts. 1 quarter of 400 is 100.”",
                 [{"k": "barmodel", "mode": "share", "total": 400, "groups": 4, "each": "?", "unit": "ml", "answer": 100}, FB(4, 1)])],
    "exit": [RS(["blue", "green"], [2, 3], "5 cubes; blue is 2 fifths.", "“Add the parts: 5.”"), RS(["red", "blue"], [1, 2], "3 cubes; red is 1 third.", "“1 : 2 is not 1 half: 3 parts.”")],
})

L["warm4_guides"] = [
    gd(intro="In this box we divide 56 by 7.", steps=["Think: 7 times what is 56?", "7 × 8 = 56.", "Write 8."],
       point="Division undoes multiplication: 56 shared into 7 equal groups is 8 each.", ell="Frame: “56 divided by 7 is ___.”", tier2="Multiplication chart: column 7, find 56.",
       watch="Writing 7 or 9. Response: “Check: 7 × 8 = 56.”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 7, "cols": 8}],
       support=_S(["Take 56 counters.", "Share them into 7 rows.", "Count one row: 8."], ["Draw 56 as 7 rows of 8."], "“56 shared into 7 groups.”", [{"k": "array", "rows": 7, "cols": 8}])),
    gd(intro="In this box we convert 6 meters to centimeters.", steps=["1 m = 100 cm.", "6 m = 6 × 100 cm.", "Write 600."],
       point="Each meter is 100 centimeters, so 6 meters is 6 groups of 100.", ell="Frame: “6 meters is ___ centimeters.”", tier2="Conversion table: 1 to 6 m.",
       watch="Writing 60 or 6,000. Response: “1 meter is 100 centimeters.”", tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4, 5, 6]}],
       support=_S(["Lay 6 meter sticks end to end.", "Count in 100s: 100 ... 600."], ["Draw 6 bars of 100 cm."], "“6 meters is 6 hundred centimeters.”",
                  [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4, 5, 6]}])),
    gd(intro="In this box we add 3,605 + 2,798.", steps=["Ones: 5 + 8 = 13. Exchange 10 ones.", "Tens: 0 + 9 + 1 = 10. Exchange.", "Hundreds: 6 + 7 + 1 = 14. Exchange.", "Thousands: 3 + 2 + 1 = 6. Write 6,403."],
       point="10 in a place makes 1 of the next place.", ell="Frame: “3,605 plus 2,798 is ___.”", tier2="Place value counters on a chart.",
       watch="Writing 5,393 (no exchanges). Response: “13 ones: exchange 10 for 1 ten.”", tools=[{"k": "column", "op": "+", "a": "3,605", "b": "2,798"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3605}],
       support=_S(["Show both numbers with place value counters.", "Join each place, ones first.", "Exchange 10 for 1 in the next place."], ["Column method on squared paper."],
                  "“We exchange when a place has 10 or more.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3605}, {"k": "column", "op": "+", "a": "3,605", "b": "2,798"}])),
    gd(intro="In this box we count the edges of a cube.", steps=["4 edges on the top face.", "4 on the bottom face.", "4 going up the sides.", "4 + 4 + 4 = 12."],
       point="An edge is where 2 faces meet; a cube has 12.", ell="Frame: “A cube has ___ edges.”", tier2="A real cube: run a finger along each edge.",
       watch="Writing 6 (faces) or 8 (vertices). Response: “Edges are the lines where faces meet.”", tools=[{"k": "shapes3d", "shape": "cube", "show": ["edges"]}],
       support=_S(["Build a cube from 12 straws and connectors.", "Count the straws: 12."], ["Draw a cube. Color the edges in 3 groups of 4."], "“Each straw is one edge.”",
                  [{"k": "shapes3d", "shape": "cube", "show": ["edges"]}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Ratio is Grade 6 (6.RP.A.1)."
