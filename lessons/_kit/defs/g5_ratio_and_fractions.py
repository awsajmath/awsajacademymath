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
BAR = lambda *parts: {"k": "barmodel", "mode": "parts", "parts": list(parts), "total": "?"}
WHOLE = fr("There are {B} parts altogether.")
FRAC = lambda w: fr(f"The fraction that is {w} is {SFB}")
RAT = lambda a, b: fr(f"{a} to {b}: {{B}} : {{B}}")

WARM4 = [
    calc("56 ÷ 7 =", "8", "Division", "fluency"),
    Wm(wq("red : blue = 3 : 2. Write blue : red.", None, "{B} : {B}"), "2 : 3", "red : blue = 3 : 2. blue : red = ___ : ___", "Ratio", "last week"),
    Wm(f'Write the fraction that is shaded.{vis(fbar(5, 2, cell=70))}{fr(SFB)}', "2/5", "What fraction is shaded? (2 of 5 parts)", "Fractions", "last term"),
    calc("2.4 + 3.85 =", "6.25", "Decimals", "last month"),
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
        dict(q=fr("2 : 3 has {B} parts."), a="5", slide="2 : 3 has ___ parts altogether."),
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
        dict(prompt="blue : green = 1 : 2. Is blue 1/2 of the counters?", svg=segbar([(1, BLU, "blue"), (2, GRN, "green")], cell=130, fs=30, total="the whole"),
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
        dict(prompt="Tiny says: “1 : 2 is the same as 1/2.” Circle True or False.", work=TF,
             a="False. 1 : 2 has 3 parts, so the first part is 1/3.", notes="Draw 1 red and 2 blue. Red is 1 of 3 counters."),
        dict(prompt=f"1/4 of a bar is blue. The rest is white. Which ratio is blue : white? Circle 1 answer.", svg=fbar(4, 1, cell=70),
             work=mc(["1 : 4", "1 : 3", "3 : 1"]), a="b) 1 : 3", notes="4 parts: 1 blue, 3 white. Part to part: 1 : 3."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the ratio and the fraction.", svg=crow([(1, RED), (3, YEL)], r=30),
             work=RAT("red", "yellow") + FRAC("red"), a="1 : 3; red is 1/4"),
        dict(stars=1, prompt="Write the fraction that is blue.", svg=rbars([("blue", 3, BLU), ("orange", 2, ORANGE)], cell=60),
             work=WHOLE + FRAC("blue"), a="5 parts; 3/5"),
        dict(stars=1, prompt="green : purple = 2 : 5. How many parts altogether?", work=WHOLE, a="7"),
        dict(stars=2, prompt="boys : girls = 4 : 5. What fraction are girls?", work=FRAC("girls"), a="5/9"),
        dict(stars=2, prompt=f"2/7 of the cars are red. The rest are white. Write red : white.", work=RAT("red", "white"), a="2 : 5"),
        dict(stars=2, wide=True, prompt="A ratio is 3 : 5. Circle all that are true.",
             work=mc([f"The first part is {sf(3, 8)}.", f"The first part is {sf(3, 5)}.", "There are 8 parts.", f"The second part is {sf(5, 8)}."]),
             a="a), c) and d)"),
        dict(stars=3, wide=True, prompt="Circle True or False.",
             work=tf_rows(f"In 2 : 3, the first part is {sf(2, 5)}.", f"1 : 1 means each part is {sf(1, 2)}.", f"In 1 : 2 : 3, the last part is {sf(3, 5)}."),
             a="True · True · False (3/6)"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt=f"A drink is juice and water in the ratio 1 : 3. 1. What fraction is juice? 2. The drink is 400 ml. How much juice is there?",
             a="1/4 is juice. 400 ÷ 4 = 100 ml of juice."),
    ],
    exit=[
        dict(wide=True, prompt="blue : green = 2 : 3. 1. How many parts altogether? 2. What fraction is blue?", work=WHOLE + FRAC("blue"), a="5; 2/5"),
        dict(wide=True, prompt="Circle True or False: 1 : 2 is the same as 1/2. Explain.", work=TF + fr("because {B}"),
             a="False. There are 3 parts, so it is 1/3."),
    ],
)
L["student_intro"] = "In this lesson we will see how a ratio and a fraction are linked."
finish_warm(L, WARM4, "Multiplication chart for box 1; counters for box 2; a fraction bar for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 4 · Ratio and fractions"
L["guide_url"] = "https://drive.google.com/file/d/1m3L0uybchL67RBR9UTVceJ9-luFTDYhj/view"
L["guide"] = guide(
    one="A ratio compares part with part, while a fraction compares a part with the whole, so a : b has a + b parts: “There are ___ parts altogether. The fraction that is ___ is ___.”",
    dnm="count the whole first: add the parts. 1 : 2 is not one half; there are 3 parts, so it is one third.",
    model="Counters or a bar split into all the parts; write the ratio and the fractions side by side.",
    avoid="Using one part of the ratio as the denominator. Scale drawing (a later step).",
    strands=["division (fluency)", "ratio symbol (last week)", "decimals (last month)", "fractions (last term)"],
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
    wedo_watch=["<b>Uses 4 as the whole in 1 : 2 : 4:</b> “Add all 3 parts: 7.”", "<b>Agrees with Tiny:</b> “Draw it. How many counters?”"],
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
        N("In this problem we check Tiny.", "1 : 2 has 3 parts, so the first part is one third. Tiny is wrong.", ["Draw 1 red, 2 blue.", "Count: 3.", "Circle False."],
          "Frame: “Tiny is wrong because there are 3 parts.”", "Counters.", "Circling True. Response: “Count the whole.”", tools=[FB(3, 1)]),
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
          reveals="Uses the link to solve a problem. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "parts", "parts": [100, 100, 100, 100], "total": 400}]),
    ],
    "exit": [
        N("In this problem we go from ratio to fraction.", "2 + 3 = 5; blue 2 fifths.", ["Add the parts.", "Write the fraction."], "Read the problem aloud.", "Allow counters.",
          "Writing 2 thirds. Note it for tomorrow.", reveals="5; 2 fifths. Ratio to whole to fraction."),
        N("In this problem we explain.", "False: 3 parts, so 1 third.", ["Decide.", "Explain."], "Read the problem aloud.", "Allow a sentence frame.",
          "Circling True. Note it for tomorrow.", reveals="False. Rejects the whole-ignoring error."),
    ],
})
finish(L)
