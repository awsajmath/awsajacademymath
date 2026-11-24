"""G5 · Equivalent fractions on a number line. WRM Y6 Autumn Block 3 (Fractions A) Step 2.
Sources: the step's Guide D teaching guide, teaching slides (count the intervals; label lines in sixths, thirds, eighths;
one point, two names; a fraction strip over the line shows 1/3 = 3/9; count on in 3/5) and worksheet (label the lines,
match representations, count on and back, simplest form). Pictures are our own: number lines of the same length, one
over the other, so equal points line up."""
from defs._yb17 import (BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2, C3,
                        scale, n_gen, tools_fb, tools_fl, stack, MC, markall, vis, nline, fl, fl2, seq, W)

E = lambda *it, fs=40: xeq(list(it), fs=fs)
FL = lambda dens, marks=None, to=1: tools_fl(dens, to, marks)
NLf = lambda d, hi=1, jumps=None: {"k": "numberline", "from": 0, "to": hi, "den": d, **({"jumps": jumps} if jumps else {})}

L = dict(
    id="G5_Equivalent_fractions_on_a_number_line", warm_h=30, check_h=48,
    tools=["fractionlines", "numberline", "fractionbar", "multchart"],
    grade="Grade 5",
    title="Equivalent fractions on a number line",
    ican="I can name one point on a number line with equivalent fractions.",
    ccss="4.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 2",
    student_intro="In this lesson we will find equivalent fractions on a number line.",
    warm4=[
        dict(q='<p class="big">63 ÷ 9 =</p>', a="7", slide="63 ÷ 9 = ___", strand="Divide", when="fluency", calc=True),
        dict(q='<p class="big">4 + 6 × 2 =</p>', a="16", slide="4 + 6 × 2 = ___", strand="Order of operations", when="last month", calc=True),
        dict(q=f'The rule is add 3. Find the next 2 terms.<div class="vis">{seq([0, 3, 6, None, None], "+ 3", fs=34, bw=80, gap=40)}</div>', a="9, 12",
             slide="Rule: add 3. 0, 3, 6, ___, ___", strand="Sequences", when="last week"),
        dict(q='<p class="big">0.6 × 4 =</p>', a="2.4", slide="0.6 × 4 = ___", strand="Decimals", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Count the equal parts from 0 to 1.<div class="vis">{fl(6, w=420, fs=26)}</div><p class="frame">{BOX} equal parts</p>', a="6",
             slide="How many equal parts from 0 to 1?"),
        dict(q=f'Complete.<div class="vis">{scale(1, 3, 3, n2=None)}</div>', a="3/9", slide="1/3 = ___/9"),
        dict(q='<p class="big">4/10 =</p>', a="2/5", slide="Write 4/10 in its simplest form.", calc=True),
    ],
    intro=dict(
        vocab=[("equivalent fractions", "fractions with the same value: 2/6 = 1/3"), ("interval", "one equal gap between two marks"),
               ("simplify", "divide the numerator and the denominator by the same number")],
        svg=fl2(6, 3, 2, 1, w=480, fs=26, lab1={1, 3, 4, 5}, lab2={2}, given1=(2, 6), given2=(1, 3)),
        rule="Count the intervals from 0 to 1. Each interval is 1 out of that many. One point can have two names: they are equivalent fractions.",
        stem="The whole is split into ___ equal parts. Each part is ___. This point is ___, which is the same as ___.",
    ),
    ido=[
        dict(prompt="Write the fraction at the point.", svg=fl(6, w=480, k=4, lab={1, 2}), a="4/6"),
        dict(prompt="Write the point two ways.", svg=fl2(6, 3, 2, 1, w=480), a="2/6 = 1/3"),
        dict(prompt="Write the point two ways.", svg=fl2(3, 9, 1, 3, w=480, lab2={1, 2}), a="1/3 = 3/9"),
    ],
    wedo=[
        dict(prompt="Write the point two ways.", svg=fl2(4, 8, 3, 6, w=480), a="3/4 = 6/8"),
        dict(prompt="Write the point two ways.", svg=fl2(5, 10, 2, 4, w=480), a="2/5 = 4/10"),
        dict(prompt="Count on in 3/5. Write each fraction.", svg=nline(5, hi=2, w=500, labels="ends", hops=[(3, C1, None), (3, C2, None), (3, C3, None)]),
             a="3/5, 6/5 = 1 1/5, 9/5 = 1 4/5"),
        dict(prompt="Tiny says the point is 3/6. Is Tiny right?", svg=fl(5, w=480, k=3, given=(3, 6)), work=choices(["Yes", "No"]),
             a="No. There are 5 intervals, not 6. The point is 3/5."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the point two ways.", svg=fl2(4, 2, 2, 1, w=440, lab1={1, 3}), a="2/4 = 1/2"),
        dict(stars=1, prompt="Write the point two ways.", svg=fl2(3, 6, 2, 4, w=440, lab2={1, 2, 3, 5}), a="2/3 = 4/6"),
        dict(stars=1, prompt="Write the fraction at the point. Simplify it.", svg=stack(fl(8, w=440, k=2), E("=", (None, None), fs=36), gap=6), a="2/8 = 1/4"),
        dict(stars=2, prompt="Write the fraction at the point. Simplify it.", svg=stack(fl(12, w=480, k=9), E("=", (None, None), fs=36), gap=6), a="9/12 = 3/4"),
        dict(stars=2, prompt="Write the fraction at the point. Simplify it.", svg=stack(fl(10, w=480, k=8), E("=", (None, None), fs=36), gap=6), a="8/10 = 4/5"),
        dict(stars=2, prompt="Count on in 2/3. Write each fraction.", svg=nline(3, hi=2, w=480, labels="ends", hops=[(2, C1, None), (2, C2, None), (2, C3, None)]),
             a="2/3, 4/3 = 1 1/3, 6/3 = 2"),
        dict(stars=3, prompt="Write the point as a mixed number. Simplify it.", svg=stack(fl(8, hi=2, w=500, k=12), E("=", ("m", None, None, None), fs=36), gap=6),
             a="12/8 = 1 4/8 = 1 1/2"),
        dict(stars=3, prompt="The line is in eighths. Draw an arrow at 3/16.", svg=W(fl(8, w=520, lab={1, 2, 3, 4, 5, 6, 7})), a="halfway between 1/8 and 2/8 (1/8 = 2/16, 2/8 = 4/16)"),
    ],
    exit=[
        dict(prompt="Write the point two ways.", svg=fl2(6, 3, 4, 2, w=480), a="4/6 = 2/3"),
        dict(prompt="Write 6/10 in its simplest form.", svg=E((6, 10), "=", (None, None), fs=44), a="3/5 (÷ 2)"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 2 · Equivalent fractions on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1muIe0YX_Z-dFPlv8KCEm82VZeuw4GxN2/view"
L["guide"] = guide(
    one="The same point on a number line can have two names, because the same length can be split into more or fewer equal parts: “This point is 2/6, which is the same as 1/3.”",
    dnm="count the intervals (gaps), not the marks. Split the same length into more parts: the point stays, the name changes. × or ÷ the same number top and bottom.",
    model="Two number lines of the same length, one over the other (A and B), so equal points line up; a fraction strip over the line.",
    avoid="Teaching × and ÷ as a rule before the lines show why the value does not change. Counting the marks.",
    strands=["divide facts", "order of operations", "sequences", "multiply decimals"],
    checks=["Count the intervals from 0 to 1.", "Equivalent fractions: 1/3 = 3/9.", "Simplify: 4/10 = 2/5."],
    gate="if students cannot say what one interval is worth, stop: count the gaps (not the marks) on a halves line, then sixths (TA pre-teach).",
    vocab=[("equivalent fractions", "same value: 2/6 = 1/3"), ("interval", "one equal gap between two marks"),
           ("simplify", "divide the numerator and the denominator by the same number")],
    words=["“How many equal parts? What is one part worth?”", "“Split the same line into more parts. Is it the same point?”",
           "“What did you do to the top? Do the same to the bottom.”", "“Can you write it in its simplest form?”"],
    routine="Label 0 and 1, count the intervals, name one part, name the point, find its second name. Choral, partner, alone.",
    route=["Line in sixths: count the gaps, the point is 4/6.", "Sixths over thirds: 2/6 and 1/3 are the same point.", "Thirds over ninths: 1/3 = 3/9 (× 3)."],
    ido_watch=["<b>Counting marks</b> (7 marks, so sevenths): “Count the gaps from 0 to 1.”", "<b>Changing only the top</b> (1/3 = 3/3): “Do the same to the bottom.”"],
    talk="Partner A names the point on line A, partner B on line B; together write the equation. Stem: “This point is ___, which is the same as ___.”",
    wedo_watch=["<b>Losing count past 1</b>: “5/5 is 1 whole. 6/5 is 1 and 1/5.”", "<b>Agreeing with Tiny</b> (3/6): count the gaps: 5."],
    stuck="Forced choice: “Is this point 1/2 or 3/6? Both name it.” Then ask them to explain.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and rulers to line up the two lines.",
    skip="Protect: read a line, name the same point two ways, simplify. Leave the eighths to sixteenths problem for later.",
    exits=["4/6 = 2/3 on two lines. Shows: reads intervals and names an equivalent.", "6/10 = 3/5. Shows: simplifies with a common factor."],
    show="Show one point on a line in tenths (2/10). “Give me this point two ways, then the simplest form.” (2/10 = 1/5.)",
    stems="“The whole is split into ___ equal parts.” · “This point is ___, which is the same as ___.”",
    support="Fraction strips, a ruler to line up the two lines, the Compare fraction lines tool.",
)
L["warm_guide"] = warm_guide(["divide facts", "order of operations", "sequences", "multiply decimals"],
                             "Give a multiplication chart for box 1. For box 2: “Multiply first.”")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find equivalent fractions on a number line.",
    point="Line A has 6 equal parts, line B has 3. The point is 2 sixths and also 1 third: the same length from 0, so 2/6 = 1/3.",
    ell="Pre-teach equivalent fractions, interval, simplify. Point to one gap: “interval”. Frame: “This point is ___, which is the same as ___.”",
    student="“The point is 2/6. It is the same as 1/3.” Choral, partner, alone.",
    tier2="Lay a 1/3 strip on line A: it ends at 2/6.",
    watch="Students who count the marks. Response: “Count the gaps from 0 to 1.”")


def two(d1, d2, k1, k2, you=True, **kw):
    """note for naming one point on two lines."""
    a, b = (k1, d1), (k2, d2)
    big, small = (a, b) if d1 > d2 else (b, a)
    f = big[1] // small[1]
    st = [f"Line A: count the intervals from 0 to 1: {d1}.", f"Count to the point: {k1}/{d1}.", f"Line B: {d2} intervals, the point is {k2}/{d2}.",
          f"Write {k1}/{d1} = {k2}/{d2}."]
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    d = dict(intro="We write the point two ways.",
             point=f"Both lines are the same length. The point is {k1}/{d1} on line A and {k2}/{d2} on line B, so {k1}/{d1} = {k2}/{d2}. "
                   f"{small[0]}/{small[1]} × {f} top and bottom = {big[0]}/{big[1]}.",
             steps=st, ell="Frame: “This point is ___, which is the same as ___.” Point to the point on each line.",
             tier2=f"Lay a ruler down through the point on both lines. Count the gaps on each.",
             watch=f"Counting the marks ({d1 + 1}). Response: “Count the gaps from 0 to 1.”",
             tools=[{"k": "fractionlines", "dens": [d1, d2], "to": 1, "marks": [f"{k1}/{d1}"]}])
    if you:
        d["tell"] = kw.pop("tell", "“Count the gaps, not the marks.”")
    d.update(kw)
    return d


def one(d, k, sn=None, sd=None, you=True, hi=1, **kw):
    """note for reading one point (and simplifying it)."""
    st = [f"Count the intervals from 0 to 1: {d}.", f"Count to the point: {k} intervals.", f"Write {k}/{d}."]
    pt = f"The whole is split into {d} equal parts, so each interval is 1/{d}. The point is {k} intervals from 0: {k}/{d}."
    if sn:
        from math import gcd
        g = gcd(k, d)
        st.append(f"Simplify: ÷ {g} top and bottom: {sn}/{sd}.")
        pt += f" {k} and {d} can both be divided by {g}: {k}/{d} = {sn}/{sd}."
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    d_ = dict(intro=kw.pop("intro", "We write the fraction at the point."), point=pt, steps=st,
              ell="Frame: “The whole is split into ___ equal parts. Each part is ___.”",
              tier2=f"Put a finger on 0 and jump gap by gap, counting to {k}.",
              watch=kw.pop("watch", f"Counting the marks instead of the gaps. Response: “How many gaps from 0 to 1?”"),
              tools=[NLf(d, hi), FL([sd, d] if sn else [d], [f"{k}/{d}"], to=hi)])
    if you:
        d_["tell"] = kw.pop("tell", "“Count the gaps, not the marks.”")
    d_.update(kw)
    return d_


def hop(d, step, n, ans, you=True, **kw):
    st = [f"Each hop is {step}/{d}.", f"Hop 1: {step}/{d}.", f"Hop 2: {2 * step}/{d}. Hop 3: {3 * step}/{d}.", f"Write any past 1 as a mixed number: {ans}."]
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    d_ = dict(intro=f"We count on in {step}/{d}.", point=f"Each hop adds {step}/{d}: {ans}. {d}/{d} = 1, so past 1 we write a mixed number.",
              steps=st, ell=f"Frame: “{step}/{d}, {2 * step}/{d}, ___.” Count the hops aloud together.",
              tier2=f"Count the small gaps in each hop: {step}.", watch=f"Writing {2 * step}/{2 * d} for hop 2. Response: “The parts stay {d}ths. Add the numerators.”",
              tools=[NLf(d, 2, [[0, step / d, f"+{step}/{d}"], [step / d, 2 * step / d, f"+{step}/{d}"], [2 * step / d, 3 * step / d, f"+{step}/{d}"]])])
    if you:
        d_["tell"] = kw.pop("tell", "“Count the small gaps in each hop.”")
    d_.update(kw)
    return d_


finish(L, {
    "prereq": [
        n_gen("We count the equal parts.", "Count the gaps from 0 to 1: 6. Each gap is 1/6.", ["Put a finger on 0.", "Count each gap to 1.", "Write 6."],
              "Frame: “There are ___ equal parts.”", "Color the gaps one by one.", "Writing 7 (the marks). Response: “Count the gaps, not the marks.”",
              [NLf(6)], you=False, stuck="Gate: if students count marks, practice on a halves line first."),
        n_gen("We write 1/3 with denominator 9.", "3 × 3 = 9, so × 3 top and bottom: 1/3 = 3/9.", ["3 × 3 = 9.", "1 × 3 = 3.", "Write 3/9."],
              "Frame: “1/3 = ___/9.”", "Fraction lines in thirds and ninths.", "Writing 1/9. Response: “Same number, top and bottom.”", [FL([3, 9], ["1/3"])], you=False),
        n_gen("We simplify 4/10.", "2 is a common factor of 4 and 10: 4/10 = 2/5.", ["Common factor: 2.", "4 ÷ 2 = 2, 10 ÷ 2 = 5.", "Write 2/5."],
              "Frame: “Both 4 and 10 can be divided by ___.”", "Multiplication chart: column 2.", "Writing 2/10. Response: “Divide the bottom too.”", [FL([5, 10], ["4/10"])], you=False),
    ],
    "ido": [
        one(6, 4, you=False, say="“Count the gaps: 1, 2, 3, 4 sixths.”", student="“The point is 4/6.”"),
        two(6, 3, 2, 1, you=False, say="“Same line, cut into 3 parts. Is it the same point?”", student="“2/6 is the same as 1/3.”"),
        two(3, 9, 1, 3, you=False, say="“Each third is cut into 3. × 3 top and bottom.”", student="“1/3 = 3/9.”"),
    ],
    "wedo": [
        two(4, 8, 3, 6, you=False),
        two(5, 10, 2, 4, you=False),
        hop(5, 3, 3, "3/5, 6/5 = 1 1/5, 9/5 = 1 4/5", you=False),
        n_gen("We check what Tiny says.", "There are 5 intervals from 0 to 1 (6 marks). The point is 3 intervals from 0: 3/5, not 3/6.",
              ["Count the gaps: 5.", "Count to the point: 3.", "The point is 3/5.", "Circle No."], "Frame: “Tiny counted the ___.”",
              "Color each gap on the line.", "Agreeing because there are 6 marks. Response: “Count the gaps, not the marks.”", [NLf(5)], you=False),
    ],
    "youdo": [
        two(4, 2, 2, 1),
        two(3, 6, 2, 4),
        one(8, 2, 1, 4, tell="“Count the gaps. Then simplify.”"),
        one(12, 9, 3, 4, tell="“Count carefully: 12 gaps.”"),
        one(10, 8, 4, 5),
        hop(3, 2, 3, "2/3, 4/3 = 1 1/3, 6/3 = 2"),
        one(8, 12, 1, 2, hi=2, intro="We write the point as a mixed number.",
            point="Each interval is 1/8. The point is 12/8 = 1 4/8 (8 eighths make 1). 4/8 = 1/2, so 1 1/2.",
            steps=["1. Each gap is 1/8.", "2. Count to the point: 12/8.", "3. 8/8 = 1, so 1 4/8.", "4. Simplify 4/8: 1 1/2."],
            watch="Writing 12/16 (counting 0 to 2 as one whole). Response: “Each whole has 8 gaps.”", reveals="Names a point past 1 and simplifies."),
        n_gen("We place 3/16 on a line in eighths.", "Split each eighth in half: 1/8 = 2/16 and 2/8 = 4/16, so 3/16 is halfway between 1/8 and 2/8.",
              ["1/8 = 2/16.", "2/8 = 4/16.", "3/16 is between them.", "Draw the arrow halfway."], "Frame: “3/16 is between ___ and ___.”",
              "Draw a small mark in the middle of each eighth; count sixteenths.", "Drawing at 3/8. Response: “Sixteenths are smaller than eighths.”",
              [FL([8, 16], ["3/16"])], tell="“Cut each eighth in half.”", reveals="Splits the intervals again to place a fraction."),
    ],
    "exit": [
        two(6, 3, 4, 2, you=False, reveals="Reads intervals and names an equivalent."),
        n_gen("We simplify 6/10.", "2 is a common factor: 6/10 = 3/5.", ["Common factor: 2.", "6 ÷ 2 = 3, 10 ÷ 2 = 5.", "Write 3/5."],
              "Frame: “Both 6 and 10 can be divided by ___.”", "Multiplication chart: column 2.", "Writing 3/10. Response: “Divide the bottom too.”",
              [FL([5, 10], ["6/10"])], you=False, reveals="Simplifies with a common factor."),
    ],
})
