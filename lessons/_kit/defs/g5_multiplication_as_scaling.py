"""G5 · Multiplication as scaling. Custom CCSS lesson (5.NF.B.5, 5.NF.B.5.A, 5.NF.B.5.B), batch 5. No White Rose step.
Sources: the CCSS standard (compare the size of a product to the size of one factor without multiplying; multiplying by a
fraction greater than 1 gives a greater product, by a fraction less than 1 a smaller product, and a/b = (n × a)/(n × b)
is multiplying by n/n = 1). The site data lists no EE for 5.NF.B.5; Tier 2 notes use bar models and forced choice.
Pictures: a start bar and a scaled bar under it, our own."""
from lessons import BOX, choices, _gd
from defs._cc_b5 import (rect_sides, frame, vis, finish, warm_guide, N, guide, learn_guide)
from defs._cc_b5 import T, fr_txt, INK, RED, BLUE, FILL
import svg


def _mtxt(x, y, t, fs=26, fill=INK, anchor="middle"):
    """text such as '1/2 × 6' with every a/b drawn as a stacked fraction (no slash), centered on the line y."""
    toks = t.split()
    fw = lambda k: fs * 0.62 * max(len(k.split("/")[0]), len(k.split("/")[1])) + fs * 0.3 if "/" in k else fs * 0.56 * len(k)
    ws = [fw(k) for k in toks]
    tot = sum(ws) + fs * 0.3 * (len(toks) - 1)
    x0 = x - tot / 2 if anchor == "middle" else (x - tot if anchor == "end" else x)
    out = ""
    for k, w in zip(toks, ws):
        if "/" in k:
            n, d = k.split("/")
            out += fr_txt(x0 + w / 2, y - 2, n, d, fs * 0.78, fill)
        else:
            out += T(x0 + w / 2, y + fs * 0.36, k, fs, "700", fill)
        x0 += w + fs * 0.3
    return out


def scale_bars(base, factor_txt, scaled, h=64, base_lab="5", res_lab="?", top="Start", bot=None, span=300):
    """local copy of _cc_b5.scale_bars: a start bar and the scaled bar under it, lined up at the left, with labels
    that draw fractions stacked (Tim, 24 Nov: never a slash fraction in a picture)."""
    unit_w = span / max(base, scaled)
    lw = 128
    W = lw + max(base, scaled) * unit_w + 12
    s = _mtxt(lw - 10, 6 + h / 2, top, 24, INK, "end")
    s += f'<rect x="{lw}" y="6" width="{base*unit_w:.1f}" height="{h}" fill="{FILL["yellow"]}" stroke="{INK}" stroke-width="2.4"/>'
    s += _mtxt(lw + base * unit_w / 2, 6 + h / 2, base_lab, 28)
    y2 = 6 + h + 26
    s += _mtxt(lw - 10, y2 + h / 2, bot or factor_txt, 24, BLUE, "end")
    s += f'<rect x="{lw}" y="{y2}" width="{scaled*unit_w:.1f}" height="{h}" fill="{FILL["blue"]}" stroke="{INK}" stroke-width="2.4"/>'
    cx = (scaled / 2) if scaled <= base or abs(scaled / 2 - base) * unit_w > 50 else (base + scaled) / 2
    s += _mtxt(lw + cx * unit_w, y2 + h / 2, res_lab, 28, RED if res_lab == "?" else INK)
    xe = lw + base * unit_w
    s += f'<line x1="{xe:.1f}" y1="2" x2="{xe:.1f}" y2="{y2+h+6}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5"/>'
    return svg._svg(W, y2 + h + 10, s)

BM = lambda base, f, res, unit="": {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": base}, {"label": f, "value": res}], "diff": "?", "unit": unit}
FB = lambda den, shaded: {"k": "fractionbar", "den": den, "shaded": shaded}
CMP = choices(["&lt;", "&gt;", "="])


def cmp(expr, other):
    return f'<p class="big">{expr} ○ {other}</p>' + CMP


L = dict(
    id="G5_Multiplication_as_scaling", warm_h=30, check_h=46,
    tools=["barmodel", "fractionbar", "numberline", "multchart"],
    grade="Grade 5",
    title="Multiplication as scaling",
    ican="I can tell if a product is greater or less than a factor without multiplying.",
    ccss="5.NF.B.5, 5.NF.B.5.A, 5.NF.B.5.B",
    wrm="Custom CCSS lesson · #58",
    student_intro="In this lesson we will see how multiplying makes a number greater or less.",
    warm4=[
        dict(q='<p class="big">9 × 7 =</p>', a="63", slide="9 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'<p class="big">3/8 + 2/8 = {BOX}</p>', a="5/8", slide="3/8 + 2/8 = ___", strand="Fractions", when="last week", calc=False),
        dict(q='<p class="big">4 + 3 × 5 =</p>', a="19", slide="4 + 3 × 5 = ___", strand="Order of operations", when="last month", calc=True),
        dict(q=f'Find the area.<div class="vis">{rect_sides("8 cm", "3 cm", W=210, H=110)}</div>{frame(f"{BOX} cm²")}', a="24 cm²",
             slide="Find the area of a rectangle 8 cm by 3 cm.", strand="Area", when="last term", calc=False),
    ],
    prereq=[
        dict(q='<p class="big">1/2 × 6 =</p>', a="3", slide="1/2 × 6 = ___", calc=True),
        dict(q='<p class="big">3/4 × 1/2 =</p>', a="3/8", slide="3/4 × 1/2 = ___", calc=True),
        dict(q=f'Circle. Is 5/4 greater or less than 1?{choices(["greater", "less"])}', a="greater", slide="Is 5/4 greater than 1 or less than 1?"),
    ],
    intro=dict(
        vocab=[("scale", "make greater or less by multiplying"), ("factor", "a number we multiply"), ("product", "the answer when we multiply")],
        svg=scale_bars(6, "× 1/2", 3, base_lab="6", res_lab="3", top="6", bot="1/2 × 6"),
        rule="Multiply by a number greater than 1: the product is greater. Multiply by a number less than 1: the product is less. Multiply by 1: the product is the same.",
        stem="___ is less than 1, so the product is less than ___.",
    ),
    ido=[
        dict(prompt="Circle. Is 2 × 6 greater or less than 6?", svg=scale_bars(6, "× 2", 12, base_lab="6", res_lab="2 × 6", top="6", bot="2 × 6"),
             work=choices(["greater", "less"]), a="greater (2 is greater than 1)"),
        dict(prompt="Circle. Is 1/2 × 6 greater or less than 6?", svg=scale_bars(6, "× 1/2", 3, base_lab="6", res_lab="1/2 × 6", top="6", bot="1/2 × 6"),
             work=choices(["greater", "less"]), a="less (1/2 is less than 1)"),
        dict(prompt="Compare. Do not multiply. Circle >, < or =.", work=cmp("3/4 × 8", "8"), a="< (3/4 is less than 1)"),
    ],
    wedo=[
        dict(prompt="Compare. Circle >, < or =.", work=cmp("5/4 × 10", "10"), a="> (5/4 is greater than 1)"),
        dict(prompt="Compare. Circle >, < or =.", work=cmp("2/3 × 9", "9"), a="< (2/3 is less than 1)"),
        dict(prompt="Compare. Circle >, < or =.", work=cmp("4/4 × 12", "12"), a="= (4/4 = 1)"),
        dict(prompt="A red rope is 8 m long. A blue rope is 3 times as long. Find the length of the blue rope.",
             svg=scale_bars(8, "× 3", 24, base_lab="8 m", res_lab="?", top="red", bot="blue"), work=frame(f'{BOX} m'), a="24 m"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle. Is 3 × 4 greater or less than 4?", svg=scale_bars(4, "× 3", 12, base_lab="4", res_lab="3 × 4", top="4", bot="3 × 4"),
             work=choices(["greater", "less"]), a="greater"),
        dict(stars=1, prompt="Circle. Is 1/2 × 10 greater or less than 10?", svg=scale_bars(10, "× 1/2", 5, base_lab="10", res_lab="1/2 × 10", top="10", bot="1/2 × 10"),
             work=choices(["greater", "less"]), a="less"),
        dict(stars=1, prompt="Compare. Circle >, < or =.", work=cmp("1/3 × 7", "7"), a="<"),
        dict(stars=2, prompt="Compare. Circle >, < or =.", work=cmp("6/5 × 20", "20"), a=">"),
        dict(stars=2, prompt="Circle the product that is greater than 15.", work=choices(["3/4 × 15", "5/3 × 15", "1/10 × 15"]), a="5/3 × 15"),
        dict(stars=2, prompt="Do not multiply. Circle the greater product. Explain.",
             work=choices(["A: 3/8 × 1/2", "B: 3/8 × 1/3"]) + frame(f'Explain: 1/2 is {BOX} than 1/3.'),
             a="A · greater (1/2 is greater than 1/3, so 3/8 × 1/2 is greater)"),
        dict(stars=3, prompt="Mona's plant is 30 cm tall. Omar's plant is 2/3 as tall. 1. Circle. 2. Find the height of Omar's plant.",
             svg=scale_bars(30, "× 2/3", 20, base_lab="30 cm", res_lab="?", top="Mona", bot="Omar"),
             work=choices(["taller", "shorter"]) + frame(f'{BOX} cm'), a="shorter · 20 cm"),
        dict(stars=3, prompt="Khalid says: “Multiplying always makes a number greater.” 1. Circle. 2. Write an example.",
             work=choices(["Khalid is right.", "Khalid is wrong."]) + frame(f'{BOX} × 1/2 = {BOX}'), a="Khalid is wrong. For example 8 × 1/2 = 4, and 4 is less than 8."),
    ],
    exit=[
        dict(wide=True, prompt="Compare. Do not multiply. Circle >, < or =.", work=cmp("3/5 × 40", "40"), a="< (3/5 is less than 1)"),
        dict(wide=True, prompt="Compare. Do not multiply. Circle >, < or =.", work=cmp("9/4 × 40", "40"), a="> (9/4 is greater than 1)"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NF.B.5"
L["guide_url"] = ""
L["guide"] = guide(
    one="Multiplying by a number greater than 1 makes the product greater; by a number less than 1 makes it less; by 1 keeps it the same.",
    dnm="compare the factor with 1 first. Students do not need to multiply to answer “greater or less?”.",
    model="A start bar and the scaled bar under it, lined up at the left, with a dashed line at the end of the start bar.",
    avoid="“Multiplying always makes bigger.” Show 1/2 × 6 = 3 with the bars.",
    strands=["multiply facts", "add fractions", "order of operations", "area (Grade 4)"],
    checks=["1/2 × 6 = 3.", "3/4 × 1/2 = 3/8.", "5/4 is greater than 1."],
    gate="if students cannot tell whether a fraction is greater or less than 1, compare the numerator and denominator with fraction bars first.",
    vocab=[("scale", "make greater or less by multiplying"), ("factor", "a number we multiply"), ("product", "the answer when we multiply")],
    words=["“Is the factor greater than 1, less than 1, or equal to 1?”", "“So is the product greater or less?”", "“Look at the bars.”"],
    routine="Find the fraction. Compare it with 1. Say the rule. Circle. Check with the bars.",
    route=["2 × 6: bar twice as long.", "1/2 × 6: bar half as long.", "3/4 × 8 ○ 8 without multiplying."],
    ido_watch=["<b>Multiplying first every time:</b> “Can we answer without multiplying? Look at the fraction.”"],
    talk="A says if the fraction is greater or less than 1. B says what happens to the product. Swap.",
    wedo_watch=["<b>4/4 seen as greater than 1:</b> “4 out of 4 is 1 whole.”", "<b>Choosing > for 2/3 × 9 (9 is big):</b> “Look at the fraction, not the 9.”"],
    stuck="Forced choice: “Is 2/3 more than 1 whole or less?” Show a fraction bar.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars on the tables.",
    skip="Protect: compare the factor with 1, then the rule. Leave the ★★★ explain problem for later.",
    exits=["3/5 × 40 < 40. Shows: a factor less than 1 makes it less.", "9/4 × 40 > 40. Shows: a factor greater than 1 makes it greater."],
    show="“Is 7/8 × 100 greater or less than 100? How do you know?” (Less: 7/8 is less than 1.)",
    stems="“___ is less than 1, so the product is less than ___.” “___ is greater than 1, so the product is greater than ___.”",
    support="Fraction bars to compare a fraction with 1, and the start bar picture.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add fractions", "order of operations", "area"], "Give a multiplication chart for box 1 and fraction bars for box 2.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will see how multiplying can make a number greater or less.",
    point="Compare the factor with 1: greater than 1 makes it greater, less than 1 makes it less.",
    ell="Pre-teach scale, factor, product. Gesture: hands apart for greater, hands together for less. Frame: “___ is less than 1, so ___.”",
    student="“Less than 1, the product is less.” Choral, partner, alone.",
    tier2="No EE is listed for 5.NF.B.5. Use the bars: build 6 with cubes, then 2 groups of 6 and half of 6.",
    watch="Saying multiplying always makes greater. Response: “Look: 1/2 × 6 is 3. Is 3 greater than 6?”")

finish(L, {
    "prereq": [
        N("We find 1/2 of 6.", "1/2 × 6 is half of 6.", ["Split 6 into 2 equal parts.", "One part is 3."],
          "Frame: “1/2 times 6 is ___.”", "Share 6 counters into 2 groups.", "Writing 12. Response: “Half of 6. Is it more or less than 6?”",
          tools=[{"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3}], stuck="Gate: if halving is weak, share counters first."),
        N("We multiply 3/4 by 1/2.", "3/4 of 1/2: cut the half into 4, take 3 of those parts: 3/8.", ["3 × 1 = 3.", "4 × 2 = 8.", "Write 3/8."],
          "Frame: “3 times 1 is 3. 4 times 2 is 8.”", "Use an area model: 4 columns, 2 rows.", "Adding: 4/6. Response: “Multiply, do not add.”",
          tools=[FB(8, 3)]),
        N("We compare 5/4 with 1.", "The numerator is greater than the denominator, so it is greater than 1.", ["4/4 is 1 whole.", "5/4 is 1 more quarter.", "Circle greater than 1."],
          "Frame: “5/4 is greater than 1.”", "Fraction bar: 4 quarters, then 1 more.", "Circling less than 1. Response: “How many quarters make 1?”",
          tools=[FB(4, 5)]),
    ],
    "ido": [
        N("We compare 2 × 6 with 6.", "× 2: the bar is 2 times as long.", ["Look at the bars.", "The 2 × 6 bar is longer.", "2 is greater than 1: greater."],
          "Gesture hands apart: greater. Frame: “2 is greater than 1, so the product is greater.”", "Build 6 cubes, then 2 rows of 6.",
          "Saying less. Response: “Which bar is longer?”", tools=[BM(6, "2 × 6", 12)], say="“Is 2 greater or less than 1?”", student="“2 × 6 is greater than 6.”"),
        N("We compare 1/2 × 6 with 6.", "× 1/2: the bar is half as long.", ["Look at the bars.", "The 1/2 × 6 bar is shorter.", "1/2 is less than 1: less."],
          "Gesture hands together: less. Frame: “1/2 is less than 1, so the product is less.”", "Cut a 6-cube train in half.",
          "Saying greater (multiplying makes greater). Response: “Look: 3 is less than 6.”", tools=[BM(6, "1/2 × 6", 3)]),
        N("We compare 3/4 × 8 with 8 without multiplying.", "3/4 × 8 is 3/4 of 8, and part of 8 is less than 8.", ["Find the fraction: 3/4.", "Compare with 1: less.", "Circle <."],
          "Frame: “3/4 is less than 1, so 3/4 × 8 is less than 8.”", "Fraction bar: is 3/4 a full bar?",
          "Multiplying first and getting stuck. Response: “Look at 3/4 only.”", tools=[FB(4, 3), BM(8, "3/4 × 8", 6)]),
    ],
    "wedo": [
        N("We compare 5/4 × 10 with 10.", "5/4 is greater than 1, so the product is greater.", ["Compare 5/4 with 1: greater.", "Circle >."],
          "Partners: “5/4 is greater than 1, so ___.”", "Fraction bar: 4 quarters and 1 more.", "Circling <. Response: “Is 5/4 more than 1 whole?”",
          tools=[FB(4, 5)]),
        N("We compare 2/3 × 9 with 9.", "2/3 is less than 1, so the product is less.", ["Compare 2/3 with 1: less.", "Circle <."],
          "Frame: “2/3 is less than 1.”", "Forced choice: “Is 2/3 more or less than 1 whole?”", "Circling > because 9 is big. Response: “Look at the fraction, not the 9.”",
          tools=[FB(3, 2), BM(9, "2/3 × 9", 6)]),
        N("We compare 4/4 × 12 with 12.", "4/4 = 1, so the product is the same.", ["4/4 is 1 whole.", "× 1: the same.", "Circle =."],
          "Frame: “4/4 is 1, so the product is the same.”", "Show 4 quarters making 1 bar.", "Circling >. Response: “How many quarters make 1 whole?”",
          tools=[FB(4, 4)]),
        N("We find the length of the blue rope.", "“3 times as long” means × 3.", ["Read: 3 times as long.", "8 × 3 = 24.", "Write 24 m."],
          "Pre-teach “times as long”. Frame: “The blue rope is ___ m.”", "Draw 3 red bars end to end.", "Writing 11 (8 + 3). Response: “3 times, not 3 more.”",
          tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?", "unit": "m", "answer": 24}]),
    ],
    "youdo": [
        N("We compare 3 × 4 with 4.", "★ 3 groups of 4 is more than 1 group of 4.", ["Look at the bars.", "3 is greater than 1: greater.", "Circle."],
          "Frame: “3 is greater than 1, so ___.”", "Build 4 cubes, then 3 rows of 4.", "Circling less.",
          tell="“Look at the bars. Which one is longer?”", tools=[BM(4, "3 × 4", 12)]),
        N("We compare 1/2 × 10 with 10.", "★ Half of 10 is less than all of 10.", ["Look at the bars.", "1/2 is less than 1: less.", "Circle."],
          "Frame: “1/2 is less than 1, so ___.”", "Cut a 10-cube train in half.", "Circling greater.",
          tell="“Compare the fraction with 1 first.”", tools=[BM(10, "1/2 × 10", 5)]),
        N("We compare 1/3 × 7 with 7.", "★ 1/3 of 7 is a part of 7, so it is less than 7.", ["Compare 1/3 with 1: less.", "Circle <."],
          "Frame: “1/3 is less than 1.”", "Fraction bar with 3 parts, 1 shaded.", "Circling >.",
          tell="“Do not multiply. Look at the fraction.”", tools=[FB(3, 1)]),
        N("We compare 6/5 × 20 with 20.", "★★ 6/5 is 1 and 1/5, so 6/5 of 20 is all of 20 and a bit more.", ["Numerator 6, denominator 5: greater than 1.", "Circle >."],
          "Frame: “6/5 is greater than 1.”", "Fraction bar: 5 fifths and 1 more.", "Circling < (fractions make less). Response: “Is 6/5 more than 1 whole?”",
          tell="“Look out: some fractions are greater than 1.”", tools=[FB(5, 6)]),
        N("We find the product greater than 15.", "★★ Only 5/3 is more than 1 whole, so only 5/3 × 15 is more than 15.", ["Check each fraction with 1.", "5/3 is greater than 1.", "Circle 5/3 × 15."],
          "Read the 3 choices aloud.", "Sort the fractions: less than 1, greater than 1.", "Circling 3/4 × 15. Response: “Is 3/4 more than 1?”",
          tell="“Find the fraction greater than 1.”", tools=[FB(3, 5)]),
        N("We compare 2 products without multiplying.", "★★ Both products start with 3/8. Half of 3/8 is more than 1 third of 3/8, because 1/2 is greater than 1/3. So A is greater.",
          ["Both products start with 3/8.", "Compare the other factors: 1/2 and 1/3.", "1/2 is greater: circle A.", "Write “greater” in the box."],
          "Frame: “1/2 is greater than 1/3, so A is greater.”", "Fraction strips: 1 half and 1 third under 1 whole. Ask: “Which part is longer?”",
          "Circling B because 3 is greater than 2. Response: “More equal parts make each part smaller. Look at the strips.”",
          tell="“Find the factor that changes. Compare it. Do not multiply.”", tools=[FB(2, 1), FB(3, 1)]),
        N("We find the height of Omar's plant.", "★★★ 2/3 is less than 1, so shorter; 2/3 of 30 = 20.", ["2/3 is less than 1: shorter.", "30 ÷ 3 = 10.", "10 × 2 = 20 cm."],
          "Pre-teach “as tall”. Frame: “Omar's plant is shorter. It is ___ cm.”", "Bar of 30 in 3 equal parts.", "Writing 45 (30 + 15). Response: “2/3 as tall: less than 1.”",
          tell="“Circle first. Then find the height.”", tools=[{"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "unit": "cm", "answer": 10}]),
        N("We check what Khalid says.", "★★★ × 1/2 takes half, so the product is less: Khalid is wrong.", ["Pick a fraction less than 1: 1/2.", "8 × 1/2 = 4.", "4 is less than 8: Khalid is wrong."],
          "Frame: “Khalid is wrong because ___ × 1/2 = ___.”", "Give the example 8 × 1/2 to complete.", "Agreeing with Khalid. Response: “Try 8 × 1/2.”",
          tell="“Find one example that shows Khalid is wrong.”", tools=[BM(8, "8 × 1/2", 4)]),
    ],
    "exit": [
        N("We compare 3/5 × 40 with 40.", "3/5 of 40 is part of 40, so it is less than 40.", ["Compare 3/5 with 1.", "Circle <."],
          "Remind once: look at the fraction.", "Allow a fraction bar.", "Circling >. Note who multiplies first.", reveals="Uses the factor to predict the product."),
        N("We compare 9/4 × 40 with 40.", "9/4 is more than 2 wholes, so 9/4 of 40 is more than 40.", ["Compare 9/4 with 1.", "Circle >."],
          "Read the problem aloud once.", "Allow a fraction bar.", "Circling < (any fraction makes less).", reveals="Knows a fraction can be greater than 1."),
    ],
})

# ---------- CCSS test gap (G5 NF test Q9): compare 2 products with the same first factor, without multiplying, and explain (branch tgaps) ----------
from lessons import lines
L["youdo"].insert(6, dict(stars=3, prompt="Do not multiply. Which product is greater? Circle it. Explain.",
    work='<p class="big">A: 3/8 × 1/2 &nbsp;&nbsp; B: 3/8 × 1/3</p>' + choices(["A", "B", "They are equal"])
         + frame("It is greater because") + lines(1),
    a="A. Both start with 3/8. 1/2 is greater than 1/3, so 3/8 × 1/2 is greater (half of 3/8 is more than a third of 3/8).",
    guide=_gd(intro="In this problem both products start with 3/8. We compare the second factors to find the greater product.",
        point="★★★ Multiplying by a fraction scales: 3/8 × 1/2 is half of 3/8, and 3/8 × 1/3 is one third of 3/8. "
              "Half of an amount is more than a third of the same amount, because 1/2 is greater than 1/3. So A is greater.",
        steps=["Find what is the same: 3/8 in both.", "Find what is different: 1/2 and 1/3.", "Compare: 1/2 is greater than 1/3.",
               "So half of 3/8 is more than a third of 3/8. Circle A.", "Explain: “A is greater because 1/2 is greater than 1/3.”"],
        tools=[FB(8, 3), FB(2, 1), FB(3, 1)],
        tell="“Same first factor. Compare the second factors.”",
        ell="Frame: “A is greater because 1/2 is greater than 1/3.” Read 1/2 as “one half”.",
        tier2="Fold 2 paper strips with 3/8 shaded. Fold one in half and one in thirds. Which piece is bigger?",
        watch="Circling B because 3 is greater than 2. Response: “Is 1 third bigger or smaller than 1 half? Fold a strip.”")))
