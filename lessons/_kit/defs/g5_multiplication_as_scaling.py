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
        dict(q='<p class="big">5,204 − 1,368 =</p>', a="3,836", slide="5,204 − 1,368 = ___", strand="Subtract", when="last month", calc=True),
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
             work=choices(["A: 4/5 × 1/4", "B: 4/5 × 1/2"]) + frame(f'Explain: 1/2 is {BOX} than 1/4.'),
             a="B · greater (1/2 is greater than 1/4, so 4/5 × 1/2 is greater)"),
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
    strands=["multiply facts", "add fractions", "subtract (4-digit)", "area (Grade 4)"],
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
L["warm_guide"] = warm_guide(["multiply facts", "add fractions", "subtract", "area"], "Give a multiplication chart for box 1 and fraction bars for box 2.")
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
        N("We compare 2 products without multiplying.", "★★ Both products start with 4/5. Half of 4/5 is more than 1 quarter of 4/5, because 1/2 is greater than 1/4. So B is greater.",
          ["Both products start with 4/5.", "Compare the other factors: 1/4 and 1/2.", "1/2 is greater: circle B.", "Write “greater” in the box."],
          "Frame: “1/2 is greater than 1/4, so B is greater.”", "Fraction strips: 1 half and 1 quarter under 1 whole. Ask: “Which part is longer?”",
          "Circling A because 4 is greater than 2. Response: “More equal parts make each part smaller. Look at the strips.”",
          tell="“Find the factor that changes. Compare it. Do not multiply.”", tools=[FB(5, 4), FB(2, 1), FB(4, 1)]),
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


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


CT = lambda n: {"k": "counters", "n": n}
_add_support(L, {
    "prereq": [
        _S(["Take 6 counters.", "Share them into 2 equal groups.", "One group is 3."], ["Draw a bar of 6 cut into 2 equal parts.", "One part is 3."],
           "“1/2 × 6 is half of 6.”", [CT(6), {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3}]),
        _S(["Fold a paper square in half: 1/2.", "Fold it into 4 the other way. Shade 3 of the 4 in one half.", "Open it: 3 of 8 parts."],
           ["Draw an area model 4 columns by 2 rows.", "Shade 3 columns in 1 row: 3 eighths."], "“3/4 of a half: the half is cut into 4, we take 3.”",
           [{"k": "array", "rows": 2, "cols": 4}, FB(8, 3)]),
        _S(["Take 4 quarter strips: 1 whole.", "Add 1 more quarter.", "5 quarters is more than 1 whole."], ["Draw 1 whole bar of 4 quarters.", "Draw 1 more quarter after it."],
           "“4 quarters make 1. 5 quarters is more than 1.”", [FB(4, 5), {"k": "numberline", "from": 0, "to": 2, "den": 4, "marks": ["5/4"]}]),
    ],
    "ido": [
        _S(["Make a train of 6 cubes.", "Make 2 trains of 6 and join them: 12.", "It is longer than 6."], ["Draw the 6 bar.", "Draw 2 bars of 6 under it: twice as long."],
           "“× 2 makes 2 copies. The product is greater.”", [BM(6, "2 × 6", 12), {"k": "array", "rows": 2, "cols": 6}]),
        _S(["Make a train of 6 cubes.", "Break it into 2 equal parts.", "One part is 3: shorter than 6."], ["Draw the 6 bar.", "Draw half of it under: 3."],
           "“× 1/2 takes half. The product is less.”", [BM(6, "1/2 × 6", 3), CT(6)]),
        _S(["Make a train of 8 cubes.", "Split it into 4 equal parts of 2.", "Keep 3 parts: 6, less than 8."], ["Draw a bar of 8 in 4 parts.", "Shade 3 parts: not the whole bar."],
           "“3/4 is not a whole, so 3/4 of 8 is less than 8.”", [FB(4, 3), BM(8, "3/4 × 8", 6)]),
    ],
    "wedo": [
        _S(["Make a train of 10 cubes: that is 4 quarters.", "Split it into 4 parts and add 1 more part.", "It is longer than 10."], ["Draw 1 whole bar of 4 quarters, then 1 more quarter.", "5/4 is more than 1."],
           "“5/4 is more than 1 whole, so the product is greater.”", [FB(4, 5), BM(10, "5/4 × 10", 12.5)]),
        _S(["Make a train of 9 cubes.", "Split it into 3 parts of 3.", "Keep 2 parts: 6, less than 9."], ["Draw a bar of 9 in 3 parts.", "Shade 2 parts."],
           "“2/3 is less than 1, so 2/3 of 9 is less than 9.”", [FB(3, 2), BM(9, "2/3 × 9", 6)]),
        _S(["Make a train of 12 cubes.", "Split it into 4 parts. Keep all 4.", "It is still 12."], ["Draw a bar of 4 quarters, all shaded.", "4/4 is 1 whole."],
           "“4/4 is 1. × 1 keeps it the same.”", [FB(4, 4), BM(12, "4/4 × 12", 12)]),
        _S(["Cut a red paper strip of 8 squares.", "Make 3 red strips end to end: the blue rope.", "Count: 24."], ["Draw the red bar 8 m.", "Draw 3 bars of 8 under it: 24 m."],
           "“3 times as long means × 3, not + 3.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?", "unit": "m", "answer": 24}]),
    ],
    "youdo": [
        _S(["Make a train of 4 cubes.", "Make 3 trains of 4 and join them: 12."], ["Draw the 4 bar and 3 copies under it.", "12 is longer than 4."],
           "“3 is greater than 1, so 3 × 4 is greater than 4.”", [BM(4, "3 × 4", 12), {"k": "array", "rows": 3, "cols": 4}]),
        _S(["Make a train of 10 cubes.", "Break it in half: 5."], ["Draw the 10 bar.", "Draw half of it: 5."],
           "“1/2 is less than 1, so the product is less.”", [BM(10, "1/2 × 10", 5), CT(10)]),
        _S(["Make a train of 7 cubes.", "Ask: “Is 1 third of it the whole train?” No."], ["Draw a bar of 3 parts, 1 shaded.", "Not the whole bar: less than 1."],
           "“1/3 of 7 is a part of 7, so less than 7.”", [FB(3, 1), {"k": "numberline", "from": 0, "to": 7, "marks": [7], "jumps": [[0, 2.33, "1/3 of 7"]]}]),
        _S(["Take 5 fifth strips: 1 whole. Add 1 more fifth.", "6/5 is more than 1 whole.", "So 6/5 of 20 is more than 20."], ["Draw a bar of 20 in 5 parts of 4.", "Add 1 more part: 24."],
           "“6/5 is 1 whole and 1 fifth more.”", [FB(5, 6), BM(20, "6/5 × 20", 24)]),
        _S(["Take fraction strips for 3/4, 5/3 and 1/10.", "Lay each next to a whole strip.", "Only 5/3 is longer than 1 whole."], ["Draw a number line 0 to 2.", "Mark 1/10, 3/4 and 5/3. Only 5/3 is past 1."],
           "“Only a factor greater than 1 makes the product greater than 15.”", [{"k": "fractionlines", "dens": [3, 4, 10], "to": 2, "marks": ["5/3", "3/4", "1/10"]}, FB(3, 5)]),
        _S(["Shade 4/5 on 2 paper strips.", "Fold one strip in half, one in quarters.", "Half of it is a bigger piece than a quarter of it."], ["Draw a half strip and a quarter strip under 1 whole.", "The half is longer: B is greater."],
           "“Same 4/5. Half of it is more than a quarter of it.”", [FB(5, 4), FB(2, 1), FB(4, 1)]),
        _S(["Shade 3/8 on 2 paper strips.", "Fold one in half, one in thirds.", "The half piece is bigger: A."], ["Draw 1 half and 1 third under 1 whole.", "1/2 is longer, so A is greater."],
           "“Same 3/8. Half of it is more than a third of it.”", [FB(8, 3), FB(2, 1), FB(3, 1)]),
        _S(["Make a 30 cm strip of paper.", "Fold it into 3 equal parts of 10 cm.", "Keep 2 parts: 20 cm, shorter."], ["Draw Mona's bar 30 in 3 parts.", "Omar's bar: 2 parts, 20 cm."],
           "“2/3 is less than 1, so Omar's plant is shorter.”", [{"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "unit": "cm", "answer": 10}, BM(30, "2/3 × 30", 20, "cm")]),
        _S(["Make a train of 8 cubes.", "Break it in half: 4.", "4 is less than 8, so × can make less."], ["Draw the 8 bar.", "Draw half of it: 4."],
           "“× 1/2 makes less. One example shows Khalid is wrong.”", [BM(8, "8 × 1/2", 4), CT(8)]),
    ],
    "exit": [
        _S(["Make a train of 40 cubes in 5 parts of 8.", "Keep 3 parts: 24, less than 40."], ["Draw a bar of 5 parts, 3 shaded.", "Not the whole: less than 1."],
           "“3/5 is less than 1, so the product is less.”", [FB(5, 3), BM(40, "3/5 × 40", 24)]),
        _S(["Take 9 quarter strips.", "4 quarters make 1 whole: 9 quarters is 2 wholes and 1 quarter.", "More than 1, so the product is more than 40."],
           ["Draw 2 whole bars and 1 quarter.", "Number line: 9/4 is past 2."], "“9/4 is greater than 1, so the product is greater.”",
           [FB(4, 9), BM(40, "9/4 × 40", 90)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 7.", steps=["Think 10 × 7 = 70.", "Take away one 7: 63.", "Write 63."],
        point="9 groups of 7 is one group less than 10 groups of 7.", ell="Frame: “9 times 7 is ___.”", tier2="Multiplication chart: column 7, row 9.",
        watch="Writing 56 or 72. Response: “10 sevens is 70. Take one 7 away.”", tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7}],
        support=_S(["Make 9 rows of 7 counters.", "Count 10 rows of 7, then take 1 row away."], ["Draw an array 9 by 7.", "Split it: 10 by 7 minus 1 row."],
                   "“9 × 7 is 9 equal rows of 7.”", [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd(intro="In this box we add eighths.", steps=["Same denominator: eighths.", "3 + 2 = 5.", "Write 5/8."],
        point="Eighths and eighths: the parts stay eighths, we count them all.", ell="Frame: “3 eighths and 2 eighths is ___ eighths.”", tier2="Fraction bar of 8: shade 3, then 2.",
        watch="Writing 5/16. Response: “The parts are still eighths.”", tools=[FB(8, 5)],
        support=_S(["Take 3 eighth strips and 2 more.", "Count: 5 eighths."], ["Draw a bar of 8. Shade 3, then 2 more.", "5 shaded parts."],
                   "“We count the parts. The size stays eighths.”", [FB(8, 5), {"k": "numberline", "from": 0, "to": 1, "den": 8, "jumps": [[0.375, 0.625, "+ 2/8"]]}])),
    _gd(intro="In this box we subtract 1,368 from 5,204.", steps=["Ones: 4 − 8 cannot; exchange a ten: 14 − 8 = 6.", "Tens: 9 − 6 = 3 (after exchanging a hundred).", "Hundreds: 11 − 3 = 8. Thousands: 4 − 1 = 3.", "Write 3,836."],
        point="When a column is too small we exchange 1 from the next place for 10, so the value stays the same.", ell="Frame: “5,204 take away 1,368 is ___.”",
        tier2="Place value counters for 5,204.", watch="Writing 4,164 (taking the small digit from the big one). Response: “Top take away bottom. Exchange if you need to.”",
        tools=[{"k": "column", "op": "-", "a": "5,204", "b": "1,368"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5204}],
        support=_S(["Show 5,204 with place value counters.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 1,368 column by column."],
                   ["Bar model: whole 5,204, part 1,368, part ?", "Count up on a number line: 1,368 to 5,368 is 4,000; back 164: 3,836."], "“Exchange keeps the value the same.”",
                   [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5204}, {"k": "barmodel", "mode": "partwhole", "whole": 5204, "parts": [1368, "?"], "answer": 3836}])),
    _gd(intro="In this box we find the area of a rectangle 8 cm by 3 cm.", steps=["Area = length × width.", "8 × 3 = 24.", "Write 24 cm²."],
        point="Area counts the squares inside: 3 rows of 8 squares.", ell="Frame: “The area is ___ square centimeters.”", tier2="Grid paper: draw 8 by 3 and count.",
        watch="Writing 22 cm (the perimeter). Response: “Area is the squares inside.”", tools=[{"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 3}],
        support=_S(["Cover the rectangle with square tiles: 3 rows of 8.", "Count the tiles: 24."], ["Draw the rectangle on grid paper.", "Count in 8s: 8, 16, 24."],
                   "“Area is how many squares cover the shape.”", [{"k": "grid", "cols": 8, "rows": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel fractionbar numberline counters array (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "jumps": [[0.375, 0.625, "+ 2/8"]]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}],
        [{"k": "column", "op": "-", "a": "5,204", "b": "1,368"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5204}, {"k": "base10", "a": 5204, "b": 1368, "op": "-"}],
        [{"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 3}, {"k": "multchart", "col": 8, "hit": [3, 8]}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "counters", "n": 6}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8", "show": "?", "answer": "3/8"}]}, {"k": "counters", "n": 8, "rows": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 5}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "marks": ["5/4"]}, {"k": "fractionstrips", "dens": [1, 4]}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 6}, {"label": "2 × 6", "value": 12}], "diff": "?", "unit": ""}, {"k": "counters", "n": 12, "rows": 6}, {"k": "array", "rows": 2, "cols": 6}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 6}, {"label": "1/2 × 6", "value": 3}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "counters", "n": 6}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 8}, {"label": "3/4 × 8", "value": 6}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 10}, {"label": "5/4 × 10", "value": 12.5}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 4, "shaded": 5}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": [{"at": "5/4", "show": "?", "answer": "5/4"}]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 9}, {"label": "2/3 × 9", "value": 6}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "2/3", "show": "?", "answer": "2/3"}]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 12}, {"label": "4/4 × 12", "value": 12}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "4/4", "show": "?", "answer": "4/4"}]}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?", "unit": "m", "answer": 24}, {"k": "barbuilder", "story": "A red rope is 8 m long. A blue rope is 3 times as long. Find the length of the blue rope.", "target": {"mode": "equal", "groups": 3, "each": 8, "total": "?", "unit": "m", "answer": 24, "k": "barmodel"}}, {"k": "equalgroups", "groups": 3, "each": 8, "total": "?"}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 4}, {"label": "3 × 4", "value": 12}], "diff": "?", "unit": ""}, {"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 10}, {"label": "1/2 × 10", "value": 5}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "counters", "n": 10}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "numberline", "from": 0, "to": 7, "marks": [7], "jumps": [[0, 2.33, "1/3 of 7"]]}, {"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 1}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 20}, {"label": "6/5 × 20", "value": 24}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 5, "shaded": 6}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "6/5", "show": "?", "answer": "6/5"}]}],
        [{"k": "fractionbar", "den": 3, "shaded": 5}, {"k": "numberline", "from": 0, "to": 2, "den": 3, "labels": "ends", "marks": [{"at": "5/3", "show": "?", "answer": "5/3"}]}, {"k": "fractionstrips", "dens": [1, 3, 4, 10], "line": "5/3"}],
        [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "4/5", "show": "?", "answer": "4/5"}]}, {"k": "fractionstrips", "dens": [1, 2, 4, 5], "shade": {"5": 4, "2": 1, "4": 1}}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8", "show": "?", "answer": "3/8"}]}, {"k": "fractionstrips", "dens": [1, 2, 3, 8], "shade": {"8": 3, "2": 1, "3": 1}}],
        [{"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "unit": "cm", "answer": 10}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1}, {"k": "barbuilder", "target": {"mode": "share", "total": 30, "groups": 3, "each": "?", "unit": "cm", "answer": 10, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 8}, {"label": "8 × 1/2", "value": 4}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "counters", "n": 8}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 40}, {"label": "3/5 × 40", "value": 24}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?", "answer": "3/5"}]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 40}, {"label": "9/4 × 40", "value": 90}], "diff": "?", "unit": ""}, {"k": "fractionbar", "den": 4, "shaded": 9}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "9/4", "show": "?", "answer": "9/4"}]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 7}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}, {"k": "fractionbar", "den": 8, "shaded": 5}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5204}, {"k": "numberline", "open": True, "from": 3836, "to": 5204, "jumps": [[5204, 3836, "−1,368"]]}),
        ({"k": "areatiles", "cols": 8, "rows": 3}, {"k": "grid", "cols": 8, "rows": 3}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "areamodel", "mode": "fraction", "a": "3/4", "b": "1/2"}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 5}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "2", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 6}, {"label": "2 × 6", "value": 12}], "diff": "?", "unit": ""}),
        ({"k": "pvchart", "digits": "2", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 6}, {"label": "1/2 × 6", "value": 3}], "diff": "?", "unit": ""}),
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 8}, {"label": "3/4 × 8", "value": 6}], "diff": "?", "unit": ""}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 10}, {"label": "5/4 × 10", "value": 12.5}], "diff": "?", "unit": ""}),
        ({"k": "pvchart", "digits": "3", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 9}, {"label": "2/3 × 9", "value": 6}], "diff": "?", "unit": ""}),
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 12}, {"label": "4/4 × 12", "value": 12}], "diff": "?", "unit": ""}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?", "unit": "m", "answer": 24}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "3", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 4}, {"label": "3 × 4", "value": 12}], "diff": "?", "unit": ""}),
        ({"k": "pvchart", "digits": "2", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 10}, {"label": "1/2 × 10", "value": 5}], "diff": "?", "unit": ""}),
        ({"k": "pvchart", "digits": "3", "cols": ["O"]}, {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 20}, {"label": "6/5 × 20", "value": 24}], "diff": "?", "unit": ""}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 10], "line": "5/3"}, {"k": "numberline", "from": 0, "to": 2, "den": 3, "labels": "ends", "marks": [{"at": "5/3", "show": "?", "answer": "5/3"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 4}, {"k": "fractionbar", "den": 5, "shaded": 4}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "unit": "cm", "answer": 10}),
        ({"k": "counters", "n": 8}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 8}, {"label": "8 × 1/2", "value": 4}], "diff": "?", "unit": ""}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "5", "cols": ["O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "start", "value": 40}, {"label": "3/5 × 40", "value": 24}], "diff": "?", "unit": ""}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "9/4", "show": "?", "answer": "9/4"}]}),
    ],
})
