"""G4 · Calculate a fraction of a quantity.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 4 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: one routine, "divide by the
denominator, multiply by the numerator", always on a bar model cut into equal parts (counters for the first problems).
Big numbers (84, 92) are shared by place value in the teacher notes only. Pictures are redrawn (defs/_b021.py)."""
from lessons import BOX, choices
from defs._b021 import (E, col, wline, qbar, groups, array, ofw, bubble, frame, vis, guide, P, finish5, warm_note, learn_note,
                        FB, SH, CT, EQ, PV, MC)

L = dict(
    id="G4_Calculate_a_fraction_of_a_quantity", warm_h=30, check_h=48,
    tools=["barmodel", "counters", "equalgroups", "pvchart", "multchart"],
    grade="Grade 4",
    title="Calculate a fraction of a quantity",
    ican="I can find a fraction of an amount. I divide by the denominator. I multiply by the numerator.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 4",
    student_intro="In this lesson we will find a fraction of an amount. We will cut the whole into equal parts.",
    warm4=[
        dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the next number.<p class="big">11, 15, 19, {BOX}</p>', a="23",
             slide="Write the next number: 11, 15, 19, ___", strand="Patterns", when="last month", calc=False),
        dict(q=f'Find the time 25 minutes after 3:50.{frame(BOX)}', a="4:15",
             slide="Find the time 25 minutes after 3:50.", strand="Time", when="last term", calc=False),
        dict(q='<p class="big">846 ÷ 3 =</p>', a="282", slide="846 ÷ 3 = ___", strand="Divide", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Share 20 into 5 equal groups.<div class="vis">{wline(["20", "÷", "5", "=", "box"], 48)}</div>', a="4", slide="20 ÷ 5 = ___"),
        dict(q=f'Circle the denominator.<div class="vis">{E((3, 5), fs=60)}</div>{choices(["3", "5"])}', a="5", slide="3/5: which number is the denominator?"),
        dict(q=f'Find 1/3 of 12.<div class="vis">{qbar(12, 3, vals=["box"] * 3, unit=300, h=70, fs=40)}</div>', a="4", slide="1/3 of 12 = ___"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: how many equal parts"), ("numerator", "the top number: how many parts we take"),
               ("unit fraction", "one equal part: 1/5")],
        svg=col(qbar(20, 5, 2, vals=["4"] * 5, unit=420, h=56, fs=30, lab="8"), E((2, 5), "of", "20", "=", "8", fs=34), gap=6),
        rule="Divide by the denominator. Multiply by the numerator.",
        stem="The whole is divided into ___ equal parts. One part is ___. ___ parts are ___.",
    ),
    ido=[
        dict(prompt="Find 1/3 of 15. Share the counters into 3 equal groups.", svg=col(groups(3, 5, r=13), ofw(1, 3, 15, fs=44), gap=10), a="15 ÷ 3 = 5. 1/3 of 15 = 5"),
        dict(prompt="Find 2/5 of 20.", svg=col(qbar(20, 5, 2, vals=["box"] * 5, unit=400, h=72, fs=40), ofw(2, 5, 20, fs=44), gap=8),
             a="20 ÷ 5 = 4. 4 × 2 = 8. 2/5 of 20 = 8"),
        dict(prompt="Find 3/4 of 84.", svg=col(qbar(84, 4, 3, vals=["box"] * 4, unit=400, h=72, fs=40), ofw(3, 4, 84, fs=44), gap=8),
             a="84 ÷ 4 = 21. 21 × 3 = 63. 3/4 of 84 = 63"),
    ],
    wedo=[
        dict(prompt="Find 1/6 of 24. Draw the counters.", svg=col(groups(6, 0, box_w=66, box_h=110), ofw(1, 6, 24, fs=44), gap=10), a="24 ÷ 6 = 4. 1/6 of 24 = 4"),
        dict(prompt="Find 5/6 of 24.", svg=col(qbar(24, 6, 5, vals=["box"] * 6, unit=420, h=72, fs=40), ofw(5, 6, 24, fs=44), gap=8),
             a="24 ÷ 6 = 4. 4 × 5 = 20. 5/6 of 24 = 20"),
        dict(prompt="Alex says 2/3 of 12 = 4. Find the mistake.", svg=bubble("Alex", [(2, 3), "of", "12", "=", "4"], fs=36),
             work=vis(ofw(2, 3, 12, fs=44)), a="Alex found 1/3 only. 12 ÷ 3 = 4. 4 × 2 = 8. 2/3 of 12 = 8"),
        dict(prompt="Find 3/4 of 92.", svg=col(qbar(92, 4, 3, vals=["box"] * 4, unit=400, h=72, fs=40), ofw(3, 4, 92, fs=44), gap=8),
             a="92 ÷ 4 = 23. 23 × 3 = 69. 3/4 of 92 = 69"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1/5 of 30.", svg=col(qbar(30, 5, 1, vals=["box"] * 5, unit=400, h=72, fs=40), ofw(1, 5, 30, fs=46), gap=8), a="6"),
        dict(stars=1, prompt="Find 3/8 of 32.", svg=col(qbar(32, 8, 3, vals=["box"] * 8, unit=440, h=72, fs=40), ofw(3, 8, 32, fs=46), gap=8),
             a="32 ÷ 8 = 4. 4 × 3 = 12"),
        dict(stars=1, prompt="Find 1/4 of 20. Use the array.", svg=col(array(5, 4, r=14, split=1), ofw(1, 4, 20, fs=46), gap=10), a="5"),
        dict(stars=2, prompt="Find 4/5 of 35.", svg=col(qbar(35, 5, 4, vals=["box"] * 5, unit=400, h=72, fs=40), ofw(4, 5, 35, fs=46), gap=8),
             a="35 ÷ 5 = 7. 7 × 4 = 28"),
        dict(stars=2, prompt="Find 2/5 of 55.", svg=ofw(2, 5, 55, fs=50), a="55 ÷ 5 = 11. 11 × 2 = 22"),
        dict(stars=2, prompt="A class has 28 students. 3/4 of them walk to school. Find how many walk.", svg=ofw(3, 4, 28, fs=50),
             a="28 ÷ 4 = 7. 7 × 3 = 21 students"),
        dict(stars=3, prompt="Tiny knows 1/3 of 96 = 32. Find 2/3 of 96.", svg=bubble("Tiny", [(1, 3), "of", "96", "=", "32"], fs=34),
             work=vis(E((2, 3), "of", "96", "=", "box", fs=50)), a="32 × 2 = 64"),
        dict(stars=3, prompt="Find 4/24 of 72.", svg=ofw(4, 24, 72, fs=50), a="72 ÷ 24 = 3. 3 × 4 = 12"),
    ],
    exit=[
        dict(prompt="1/5 of 15 = 3. Find 2/5 of 15.", svg=col(E((1, 5), "of", "15", "=", "3", fs=50), E((2, 5), "of", "15", "=", "box", fs=50), gap=6),
             a="3 × 2 = 6"),
        dict(prompt="Kim says 3/5 of 15 = 5. Is Kim correct? Circle.", svg=ofw(3, 5, 15, fs=46), work=choices(["correct", "not correct"]),
             a="Not correct. 15 ÷ 5 = 3. 3 × 3 = 9"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 4 · Calculate a fraction of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/1L_ehjXUI9YtUDGGfVO-CJDen2hVFJC7G/view"
L["guide"] = guide(
    one="To find a fraction of an amount, divide the whole by the denominator to find 1 equal part, then multiply by the numerator: “Divide by the denominator. Multiply by the numerator.”",
    dnm="the denominator tells how many equal parts to cut the whole into (never divide by the numerator), and a non-unit fraction needs more than 1 part.",
    model="A bar model: the whole on top, the bar cut into equal parts, the number in each part. Counters shared into equal groups first.",
    avoid="The written method before the bar is secure. Saying “times the bottom”: the bottom number is the divisor.",
    strands=["multiply facts", "patterns", "time", "divide"],
    checks=["20 ÷ 5 = 4 (share into equal groups).", "In 3/5 the denominator is 5 (fraction words).", "1/3 of 12 = 4 (unit fraction of an amount)."],
    gate="if a student divides by the numerator, stop and rebuild with the bar: the bottom number tells how many equal parts.",
    vocab=[("denominator", "the bottom number: how many equal parts"), ("numerator", "the top number: how many parts we take"),
           ("unit fraction", "one equal part: 1/5")],
    words=["“How many equal parts? Look at the denominator.”", "“Divide by the denominator, then multiply by the numerator.”",
           "“You know 1/5 of 20. How do you find 2/5 of 20?”", "“The tens do not share equally. Exchange 1 ten for 10 ones.”"],
    routine="Read the fraction. Cut the bar into equal parts (÷ denominator). Write 1 part in each. Take the numerator's parts (× numerator).",
    route=["1/3 of 15: share 15 counters into 3 equal groups: 5 each.", "2/5 of 20: 20 ÷ 5 = 4 in each part. 2 parts: 4 × 2 = 8.",
           "3/4 of 84: share 8 tens and 4 ones into 4 groups: 21. 21 × 3 = 63."],
    ido_watch=["<b>Dividing by the numerator (20 ÷ 2):</b> “The bottom number is how many equal parts. Cut the bar into 5.”",
               "<b>Stopping at 1 part (2/5 of 20 = 4):</b> “You found 1 part. 2/5 needs 2 parts.”"],
    talk="A divides by the denominator. B multiplies by the numerator. Swap.",
    wedo_watch=["<b>Alex's 4:</b> “Alex found 1/3. 2/3 is 2 parts: 8.”", "<b>92 ÷ 4:</b> “9 tens do not share into 4. Exchange 1 ten for 10 ones.”"],
    stuck="Forced choice: “For thirds, do we cut the bar into 3 parts or 2?” Then counters in each part.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, bar models and a multiplication chart on the tables.",
    skip="Protect: unit and simple non-unit fractions with the bar (1/5, 3/8). Leave the big numbers and 4/24 of 72 (★★★) for later.",
    exits=["2/5 of 15 = 6. Shows: uses 1 part (3) to find 2 parts.",
           "3/5 of 15 = 9, so Kim is not correct. Shows: divides by the denominator, then multiplies."],
    show="Ron says: “I cannot find 4/8 of 20. 20 does not share into 8.” Is Ron correct? (4/8 = 1/2, so 1/2 of 20 = 10.)",
    stems="“The whole is divided into ___ equal parts. One part is ___. ___ parts are ___.” “I divide by the denominator and multiply by the numerator.”",
    support="Counters, bar models, place value counters, a multiplication chart.",
)
L["warm_guide"] = warm_note(["multiply facts", "patterns", "time", "divide"], "Give a multiplication chart for box 1, a clock for box 3 and grid paper for box 4.")
L["learn_guide"] = learn_note(
    ["denominator", "numerator", "unit fraction"], "Divide the whole by the denominator to find 1 part. Multiply by the numerator.",
    say="“20 cut into 5 equal parts. How much in 1 part? In 2 parts?”", student="“The whole is divided into 5 equal parts. One part is 4. 2 parts are 8.”",
    tier2="Share 20 counters into the 5 parts of the bar. Count 1 part, then 2 parts.",
    watch="Dividing by 2 (the numerator). Response: “The bottom number tells how many equal parts.”",
    ar=["denominator", "numerator", "unit fraction"])


def of(n, d, t, star="", tell=None, intro=None, tools=None, watch=None, tier2=None, unit="", **kw):
    """teacher wording for n/d of t."""
    one = t // d
    ans = one * n
    steps = [f"Cut the whole into {d} equal parts.", f"Divide by the denominator: {t} ÷ {d} = {one}."]
    if n > 1:
        steps.append(f"Multiply by the numerator: {one} × {n} = {ans}{unit}.")
    steps.append(f"{n}/{d} of {t} = {ans}{unit}.")
    return P(intro or f"In this problem we find {n}/{d} of {t}.",
             (star + " " if star else "") + ("Divide by the denominator. Multiply by the numerator." if n > 1 else "Divide by the denominator: 1 part."),
             steps,
             f"“How many equal parts? Look at the denominator: {d}.”" + (f" “How many parts do we take?”" if n > 1 else ""),
             f"“The whole is divided into {d} equal parts. One part is {one}." + (f" {n} parts are {ans}.”" if n > 1 else "”"),
             "Point to the denominator, then each equal part of the bar.",
             tier2 or f"Share {t} counters into {d} equal parts of a bar. Count {n} part{'s' if n > 1 else ''}.",
             watch or (f"Dividing by {n} (the numerator). Response: “The bottom number is how many equal parts: {d}.”" if n > 1 else
                       f"Writing {t} − {d} or {t} × {d}. Response: “Share {t} into {d} equal groups.”"),
             tools or [SH(t, d), CT(t) if t <= 40 else PV(t)],
             ar=("denominator", "numerator", "divide"), tell=tell, **kw)


finish5(L, {
    "prereq": [
        P("In this problem we share 20 into 5 equal groups.", "Share means divide into equal groups.",
          ["Draw 5 groups.", "Put 1 counter in each group, again and again.", "Count 1 group: 4."],
          "“How many in each group?”", "“20 shared into 5 equal groups is ___.”",
          "Pre-teach “share” with a gesture.", "Share 20 real counters into 5 cups.",
          "Writing 15. Response: “Share, do not subtract. 5 equal groups.”", [EQ(5, 4), CT(20)], ar=["divide", "equal parts"],
          stuck="Gate: run the TA pre-teach (share counters into 2, then 4 equal groups)."),
        P("In this problem we find the denominator of 3/5.", "The denominator is the bottom number: how many equal parts.",
          ["Point to the bottom number.", "The denominator is 5."],
          "“Which number tells how many equal parts?”", "“The denominator is ___.”",
          "Point: top = numerator, bottom = denominator.", "Shade 3/5 on a bar. Count all the parts: 5.",
          "Circling 3. Response: “3 is the numerator: the parts we take.”", [FB(5, 3)], ar=["numerator", "denominator"]),
        P("In this problem we find 1/3 of 12.", "Divide by the denominator: 12 ÷ 3.",
          ["Cut the bar into 3 equal parts.", "12 ÷ 3 = 4 in each part.", "1/3 of 12 = 4."],
          "“How many equal parts?”", "“12 shared into 3 is ___. 1/3 of 12 is ___.”",
          "Point to each part of the bar.", "Share 12 counters on the bar.",
          "Writing 36. Response: “Is 1 part bigger than the whole?”", [SH(12, 3), CT(12)], ar=["unit fraction", "divide"]),
    ],
    "ido": [
        of(1, 3, 15, tools=[CT(15, 5), EQ(3, 5)], tier2="Share 15 counters into 3 cups, 1 at a time."),
        of(2, 5, 20),
        of(3, 4, 84, tools=[PV(84), SH(84, 4)], tier2="Share 8 tens and 4 ones counters into 4 groups: 2 tens and 1 one each."),
    ],
    "wedo": [
        of(1, 6, 24, tools=[EQ(6, 4), CT(24)]),
        of(5, 6, 24),
        P("In this problem we find Alex's mistake: 2/3 of 12 = 4.", "Alex found 1 part. 2/3 needs 2 parts.",
          ["Divide by the denominator: 12 ÷ 3 = 4.", "4 is 1/3. Alex stopped here.", "Multiply by the numerator: 4 × 2 = 8."],
          "“How many parts does 2/3 need?”", "“Alex found ___. 2/3 of 12 is ___.”",
          "Pre-teach “mistake”. Point to the numerator 2.", "Share 12 counters into 3 groups. Circle 2 groups.",
          "Agreeing with Alex. Response: “4 is 1 part. Look at the numerator.”", [SH(12, 3), CT(12, 4)], ar=["numerator", "unit fraction"]),
        of(3, 4, 92, tools=[PV(92), SH(92, 4)], tier2="Share 9 tens into 4: 2 each, 1 ten left. Exchange it for 10 ones.",
           watch="Stopping at 9 tens. Response: “Exchange 1 ten for 10 ones. Then share.”"),
    ],
    "youdo": [
        of(1, 5, 30, star="★", tell="“Cut the bar into 5 equal parts. Write 1 part in each box.”"),
        of(3, 8, 32, star="★", tell="“Divide by 8 first. Then take 3 parts.”"),
        of(1, 4, 20, star="★", tools=[EQ(4, 5), CT(20, 4)], tell="“The array has 4 equal groups. Count 1 group.”"),
        of(4, 5, 35, star="★★", tell="“Divide by the denominator. Multiply by the numerator.”"),
        of(2, 5, 55, star="★★", tools=[SH(55, 5), MC(5)], tell="“Use the 5 column of the chart: 55 ÷ 5.”"),
        of(3, 4, 28, star="★★", unit=" students", intro="In this problem we find 3/4 of 28 students.",
           tell="“The whole is 28 students. Cut it into 4 equal parts.”"),
        P("In this problem we use 1/3 of 96 = 32 to find 2/3 of 96.", "★★★ 2/3 is 2 parts. Each part is 32.",
          ["1/3 of 96 = 32: 1 part.", "2/3 is 2 parts: 32 × 2 = 64."],
          "“How many parts is 2/3?”", "“1 part is ___. 2 parts are ___.”",
          "Point to the numerator 2.", "Draw a bar in 3 parts. Write 32 in each part.",
          "Writing 32 again. Response: “That is 1 part. 2/3 needs 2 parts.”", [SH(96, 3), PV(96)], ar=["numerator", "unit fraction"],
          tell="“Tiny found 1 part. How many parts do you need?”"),
        of(4, 24, 72, star="★★★", tools=[SH(72, 24), MC(3)], tier2="Use the multiplication chart: 3 × 24 = 72.",
           tell="“Cut 72 into 24 equal parts. Then take 4 parts.”"),
    ],
    "exit": [
        P("In this problem we use 1/5 of 15 = 3 to find 2/5 of 15.", "2/5 is 2 parts of 3.",
          ["1/5 of 15 = 3: 1 part.", "2 parts: 3 × 2 = 6."],
          "“How many parts is 2/5?”", "“1 part is 3. 2 parts are ___.”",
          "Point to the numerator 2.", "Draw a bar in 5 parts. Write 3 in each.",
          "Writing 3. Response: “That is 1 part. Take 2 parts.”", [SH(15, 5), CT(15, 5)], ar=["numerator", "unit fraction"],
          reveals="Uses 1 part to find a non-unit fraction (multiplies by the numerator)."),
        of(3, 5, 15, intro="In this problem we check Kim: 3/5 of 15 = 5.",
           reveals="Divides by the denominator, multiplies by the numerator, and sees 5 is wrong (9)."),
    ],
})
