"""G5 · Compare and order (numerator). WRM Y6 Autumn Block 3 (Fractions A) Step 4.
Sources: the step's Guide D teaching guide, teaching slides (bars with the same numerator: 4/9 and 4/5, 2/3 and 2/7;
3/7 and 6/11 by a common numerator or a common denominator; 2 3/8 and 2 1/5; 5/7, 3/8, 2/9 against 1/2) and worksheet
(strips and the rule, scores, mixed numbers, method choice). Pictures are our own: bars of the same length with the same
number of parts shaded, so the smaller parts show."""
from defs._yb20 import den_word
from defs._yb17 import (WORK, BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2, C3,
                        scale, n_gen, tools_fb, tools_fl, stack, MC, markall, vis, pcmp, cmp_bars, cmp_work, order_row, seq, W)

E = lambda *it, fs=40: xeq(list(it), fs=fs)
FL = lambda dens, marks=None: tools_fl(dens, 1, marks)


def bars3(fr):
    return fbars([R(t[1], t[0], fill=c, lab=t) for t, c in zip(fr, (C1, C2, C3))], unit=240, h=40, fs=28)


def cnum(a, b, N, fs=36):
    """common numerator working: 'a = N/□   b = N/□' then 'a ◯ b'."""
    lines = [xeq([t, "=", (N, None)], fs=fs) for t in (a, b) if t[0] != N]
    lines.append(xeq([a, "o", b], fs=fs + 6))
    return W(col(*lines, gap=8))


def machine(inp, ops):
    """a 2-step function machine: input box, two operation boxes, an output box to write in."""
    from defs._yb17 import T as _T, INK
    bw, gap = 88, 34
    x = 6
    body = ""
    items = [str(inp)] + ops + [None]
    for i, it in enumerate(items):
        fill = "#ffffff" if it is None else ("#fff3c4" if 0 < i < len(items) - 1 else "#eef5fc")
        cell = ' data-cell="1"' if it is None else ''
        body += f'<rect x="{x}" y="10" width="{bw}" height="64" rx="10" fill="{fill}" stroke="{INK}" stroke-width="3"{cell}/>'
        if it is not None:
            body += _T(x + bw / 2, 52, it, 28)
        if i < len(items) - 1:
            body += f'<path d="M {x + bw + 4} 42 L {x + bw + gap - 6} 42" stroke="{INK}" stroke-width="3"/><polygon points="{x + bw + gap - 4},42 {x + bw + gap - 14},35 {x + bw + gap - 14},49" fill="{INK}"/>'
        x += bw + gap
    import svg as _s
    return W(_s._svg(x - gap + 6, 84, body))


L = dict(
    id="G5_Compare_and_order_numerator", warm_h=30, check_h=48,
    tools=["fractionlines", "fractionbar", "multchart", "compare"],
    grade="Grade 5",
    title="Compare and order (numerator)",
    ican="I can compare and order fractions with the same numerator.",
    ccss="4.NF.A.2",
    wrm="WRM Year 6 · Autumn Block 3 · Step 4",
    student_intro="In this lesson we will compare and order fractions with the same numerator.",
    warm4=[
        dict(q='<p class="big">96 ÷ 8 =</p>', a="12", slide="96 ÷ 8 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Find the output.<div class="vis">{machine(5, ["× 3", "+ 2"])}</div>', a="17", slide="Input 5, × 3, then + 2. Find the output.",
             strand="Function machines", when="last month"),
        dict(q=f'Find the next term.<div class="vis">{seq([2, 5, 8, 11, None], "+ 3", fs=34, bw=80, gap=40)}</div>', a="14",
             slide="2, 5, 8, 11, ___", strand="Sequences", when="last week"),
        dict(q=f'Write as a decimal.<p class="big">3 tenths and 6 hundredths = {BOX}</p>', a="0.36", slide="Write 3 tenths and 6 hundredths as a decimal.", strand="Decimals", when="last term"),
    ],
    prereq=[
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{E((3, 7), "o", (5, 7), fs=44)}</div>', a="3/7 &lt; 5/7", slide="3/7 ___ 5/7"),
        dict(q=f'Complete.<div class="vis">{scale(3, 7, 2, n2=None)}</div>', a="6/14", slide="3/7 = ___/14"),
        dict(q=f'Is 7/12 greater than 1/2? Circle.{choices(["Yes", "No"])}', a="Yes (1/2 = 6/12)", slide="Is 7/12 greater than 1/2? Circle Yes or No."),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: how many parts"), ("denominator", "the bottom number: the equal parts in 1 whole"),
               ("compare", "find which is greater or less")],
        svg=stack(cmp_bars((4, 9), (4, 5), unit=300), E((4, 9), "&lt;", (4, 5), fs=34)),
        rule="Same numerator: the greater the denominator, the smaller the parts, so the smaller the fraction.",
        stem="The numerators are the same. ___ has smaller parts, so ___ is less than ___.",
    ),
    ido=[
        pcmp((4, 9), (4, 5), split=False, a="4/9 &lt; 4/5 (ninths are smaller than fifths)"),
        pcmp((2, 3), (2, 7), split=False, a="2/3 &gt; 2/7 (thirds are bigger than sevenths)"),
        dict(prompt="Write &lt;, &gt; or =.", svg=cnum((3, 7), (6, 11), 6), a="3/7 = 6/14; 6/14 &lt; 6/11, so 3/7 &lt; 6/11"),
    ],
    wedo=[
        pcmp((3, 5), (3, 8), split=False, a="3/5 &gt; 3/8"),
        dict(prompt="Order from smallest to greatest.", svg=stack(bars3([(2, 3), (2, 9), (2, 5)]), order_row(3, "<", fs=36)), a="2/9, 2/5, 2/3"),
        dict(prompt="Write &lt;, &gt; or =.", svg=cnum((2, 5), (4, 9), 4), a="2/5 = 4/10; 4/10 &lt; 4/9, so 2/5 &lt; 4/9"),
        dict(prompt="Rania says 1/4 is less than 1/5 because 4 is less than 5. Is Rania right? Circle Yes or No.", svg=cmp_bars((1, 4), (1, 5)), work=choices(["Yes", "No"]),
             a="No. Fourths are bigger than fifths, so 1/4 &gt; 1/5."),
    ],
    youdo=[
        pcmp((5, 6), (5, 8), stars=1, split=False, a="5/6 &gt; 5/8"),
        pcmp((3, 10), (3, 4), stars=1, split=False, a="3/10 &lt; 3/4"),
        pcmp((1, 7), (1, 3), stars=1, split=False, a="1/7 &lt; 1/3"),
        dict(stars=2, prompt="Order 4/5, 4/11 and 4/7 from greatest to smallest.", svg=order_row(3, ">", fs=40, asc=False),
             a="4/5, 4/7, 4/11"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=cnum((2, 3), (4, 7), 4), a="2/3 = 4/6; 4/6 &gt; 4/7, so 2/3 &gt; 4/7"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=cnum((3, 8), (6, 13), 6), a="3/8 = 6/16; 6/16 &lt; 6/13, so 3/8 &lt; 6/13"),
        dict(stars=3, prompt="Compare each fraction with 1/2. Circle the greater fraction.", svg=E((5, 7), "and", (3, 8), fs=44),
             work=choices(["5/7", "3/8"]), a="5/7 (5/7 &gt; 1/2 and 3/8 &lt; 1/2)"),
        dict(stars=3, prompt="Write &lt;, &gt; or =.", svg=E(("m", 2, 3, 8), "o", ("m", 2, 1, 5), fs=44), **WORK,
             a="The wholes are the same. 3/8 = 3/8 and 1/5 = 3/15; 3/8 &gt; 3/15, so 2 3/8 &gt; 2 1/5"),
    ],
    exit=[
        dict(prompt="Write &lt;, &gt; or =.", svg=col(E((4, 7), "o", (4, 5), fs=42), E((3, 10), "o", (3, 11), fs=42), gap=10), a="4/7 &lt; 4/5; 3/10 &gt; 3/11"),
        dict(prompt="Order 3/8, 3/11 and 3/5 from smallest to greatest.", svg=order_row(3, "<", fs=40), a="3/11, 3/8, 3/5"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    pcmp((3, 7), (3, 5), stars=1, extra=True, split=False, a="3/7 &lt; 3/5"),
    pcmp((2, 9), (2, 11), stars=1, extra=True, split=False, a="2/9 &gt; 2/11"),
    dict(stars=2, extra=True, prompt="Order 5/6, 5/12 and 5/9 from smallest to greatest.", svg=order_row(3, "<", fs=40), a="5/12, 5/9, 5/6"),
    dict(stars=2, extra=True, prompt="Write &lt;, &gt; or =.", svg=cnum((3, 4), (6, 11), 6), a="3/4 = 6/8; 6/8 &gt; 6/11, so 3/4 &gt; 6/11"),
    dict(stars=3, extra=True, prompt="Maryam drinks 3/5 of a bottle of water. Khalid drinks 6/11 of the same size bottle. Who drinks more?",
         svg=cnum((3, 5), (6, 11), 6), work=choices(["Maryam", "Khalid"]), a="Maryam (3/5 = 6/10; 6/10 &gt; 6/11)"),
]
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 4 · Compare and order (numerator)"
L["guide_url"] = "https://drive.google.com/file/d/1xZBLyyR2izGRE7_5iN-b8XfwwUlQfViT/view"
L["guide"] = guide(
    one="When the numerators are the same, the greater the denominator, the smaller the fraction, because the whole is cut into more, smaller parts: “4/9 is less than 4/5.”",
    dnm="more parts means smaller parts: 1/4 > 1/5. With different numerators, make a common numerator (or a common denominator), or compare with 1/2.",
    model="Two bars of the same length with the same number of parts shaded: the bar with smaller parts has less shaded.",
    avoid="“Bigger denominator, bigger fraction.” Always reaching for a common denominator when a common numerator or 1/2 is quicker.",
    strands=["divide facts", "function machines", "sequences", "decimals"],
    checks=["Same denominator: 3/7 < 5/7.", "Equivalent fractions: 3/7 = 6/14.", "Compare with 1/2: 7/12 > 1/2."],
    gate="if students cannot make an equivalent fraction (× top and bottom), neither method works: re-teach with the instructional assistant pre-teach first.",
    vocab=[("numerator", "the top number: how many parts"), ("denominator", "the bottom number: the equal parts in 1 whole"), ("compare", "find which is greater or less")],
    words=["“What is the same and what is different about these bars?”", "“Which parts are smaller?”",
           "“Do you need to change one or both numerators?”", "“Is it greater or less than 1/2?”"],
    routine="Look at the numerators; same? compare the part sizes; different? make them the same, or use 1/2. Choral, partner, alone.",
    route=["4/9 and 4/5 on bars: ninths are smaller.", "2/3 and 2/7: thirds are bigger, so 2/3 > 2/7.", "3/7 and 6/11: × 2 to make 6/14; 6/14 < 6/11."],
    ido_watch=["<b>4/9 > 4/5 because 9 > 5</b>: “Cut a bar into 9 and into 5. Which parts are bigger?”", "<b>Changing only the numerator</b>: “× top and bottom.”"],
    talk="Partner A says which parts are smaller, partner B writes the sign; then swap. Stem: “___ has smaller parts, so ___ is less.”",
    wedo_watch=["<b>Ordering by the denominator</b> (2/3, 2/5, 2/9): “More parts, smaller parts.”", "<b>Agreeing with Rania</b>: look at the two bars."],
    stuck="Forced choice: “Which parts are bigger: fourths or fifths?” Then ask them to explain.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.",
    skip="Protect: the same-numerator rule and one way to make a common numerator. Leave the mixed numbers and the 1/2 problem for later.",
    exits=["4/7 < 4/5 and 3/10 > 3/11. Shows: the same-numerator rule.", "3/11, 3/8, 3/5. Shows: orders a set with the rule."],
    show="Show 5/7, 3/8, 2/9. “Which is greatest without changing them? How do you know?” (Only 5/7 is greater than 1/2.)",
    stems="“The numerators are the same.” · “___ has smaller parts, so ___ is less than ___.” · “I know ___ is greater than 1/2 because ___.”",
    support="Fraction strips, the Compare fraction lines tool, multiplication chart.",
)
L["warm_guide"] = warm_guide(["divide facts", "function machines", "sequences", "decimals"],
                             "Give a multiplication chart for box 1. Read box 2 aloud: “times 3, then add 2.”")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will compare and order fractions with the same numerator.",
    point="Both bars have 4 parts shaded. Ninths are smaller than fifths (the same whole cut into more parts), so 4/9 < 4/5.",
    ell="Pre-teach numerator, denominator, compare. Point to one ninth and one fifth: “smaller part, bigger part”. Frame: “___ has smaller parts.”",
    student="“The numerators are the same. Ninths are smaller, so 4/9 is less than 4/5.” Choral, partner, alone.",
    tier2="Fold two paper strips: one into 5, one into 9. Shade 4 parts on each and compare.",
    watch="Students who say 4/9 is greater because 9 > 5. Response: “More parts, so each part is smaller.”")


def sn_(a, b, you=True, **kw):
    """note: same numerator."""
    s = "&lt;" if a[1] > b[1] else "&gt;"
    small, big = (a, b) if a[1] > b[1] else (b, a)
    st = [f"The numerators are the same: {a[0]}.", f"Compare the denominators: {a[1]} and {b[1]}.",
          f"{den_word(small[1])} are smaller parts, so {small[0]}/{small[1]} is less.", f"Write {a[0]}/{a[1]} {s} {b[0]}/{b[1]}."]
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    d = dict(intro=f"We compare {a[0]}/{a[1]} and {b[0]}/{b[1]}.",
             point=f"Same numerator. The whole cut into {small[1]} parts gives smaller parts than {big[1]} parts, so {small[0]}/{small[1]} < {big[0]}/{big[1]}.",
             steps=st, ell=f"Frame: “The numerators are the same. ___ has smaller parts.”",
             tier2=f"Fold one strip into {a[1]} and one into {b[1]}; shade {a[0]} parts on each.",
             watch=kw.pop("watch", f"Saying {small[0]}/{small[1]} is greater because {small[1]} > {big[1]}. Response: “More parts, so smaller parts.”"),
             tools=[{"k": "fractionlines", "dens": sorted({a[1], b[1]}), "to": 1, "marks": [f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"]}])
    if you:
        d["tell"] = kw.pop("tell", "“Same numerator: look at the size of the parts.”")
    d.update(kw)
    return d


def cn_(a, b, N, you=True, **kw):
    """note: make a common numerator N."""
    conv = [(t, N // t[0]) for t in (a, b) if t[0] != N]
    na = (N, a[1] * N // a[0]); nb = (N, b[1] * N // b[0])
    s = "&lt;" if na[1] > nb[1] else "&gt;"
    st = ["Make the numerators the same: " + ", ".join(f"{t[0]}/{t[1]} × {f} = {N}/{t[1] * f}" for t, f in conv) + ".",
          f"Compare {N}/{na[1]} and {N}/{nb[1]}: the greater denominator is the smaller fraction.", f"Write {a[0]}/{a[1]} {s} {b[0]}/{b[1]}."]
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    d = dict(intro=f"We compare {a[0]}/{a[1]} and {b[0]}/{b[1]}.",
             point=f"Make a common numerator {N}: {a[0]}/{a[1]} = {na[0]}/{na[1]}, {b[0]}/{b[1]} = {nb[0]}/{nb[1]}. Same number of parts; the smaller parts give the smaller fraction.",
             steps=st, ell="Frame: “I made a common numerator by multiplying top and bottom by ___.”",
             tier2=f"Use × arrows on the fraction that changes. Then compare the denominators.",
             watch=kw.pop("watch", "Multiplying only the numerator. Response: “× top and bottom by the same number.”"),
             tools=[{"k": "fractionlines", "dens": sorted({a[1], b[1]}), "to": 1, "marks": [f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"]}, MC(a[0])])
    if you:
        d["tell"] = kw.pop("tell", "“Make the numerators the same first.”")
    d.update(kw)
    return d


finish(L, {
    "prereq": [
        n_gen("We compare 3/7 and 5/7.", "Same denominator, same size parts: 3 parts < 5 parts.", ["The denominators are the same.", "Compare 3 and 5.", "Write &lt;."],
              "Frame: “3/7 is less than 5/7.”", "Shade 3 and 5 parts on bars of 7.", "Writing &gt;. Response: “Which has more parts?”", [FL([7], ["3/7", "5/7"])], you=False),
        n_gen("We write 3/7 with denominator 14.", "7 × 2 = 14, so × 2 top and bottom: 3/7 = 6/14.", ["7 × 2 = 14.", "3 × 2 = 6.", "Write 6/14."],
              "Frame: “3/7 = ___/14.”", "× arrows top and bottom.", "Writing 3/14. Response: “Same number, top and bottom.”", [FL([7, 14], ["3/7"])], you=False,
              stuck="Gate: if this is not secure, re-teach × top and bottom first."),
        n_gen("We compare 7/12 with 1/2.", "1/2 = 6/12. 7/12 is more than 6/12, so 7/12 > 1/2.", ["Half of 12 is 6: 1/2 = 6/12.", "7 > 6.", "Circle Yes."],
              "Frame: “Half of 12 is ___.”", "Fold a bar of 12 in half.", "Saying No because 7 < 12. Response: “Compare with half: 6.”", [FL([2, 12], ["7/12"])], you=False),
    ],
    "ido": [
        sn_((4, 9), (4, 5), you=False, say="“What is the same? 4 parts. What is different? The size of the parts.”", student="“Ninths are smaller, so 4/9 < 4/5.”"),
        sn_((2, 3), (2, 7), you=False, say="“Thirds or sevenths: which parts are bigger?”", student="“2/3 > 2/7.”"),
        cn_((3, 7), (6, 11), 6, you=False, say="“3 × 2 = 6. × 2 top and bottom: 6/14.”", student="“6/14 < 6/11, so 3/7 < 6/11.”"),
    ],
    "wedo": [
        sn_((3, 5), (3, 8), you=False),
        n_gen("We order 2/3, 2/9 and 2/5.", "Same numerator: the more parts, the smaller each part. Ninths are smallest: 2/9, 2/5, 2/3.",
              ["The numerators are the same: 2.", "The greatest denominator is the smallest: 2/9.", "Then 2/5, then 2/3."], "Frame: “The smallest is ___.”",
              "Look at the three bars: which shaded part is shortest?", "Ordering 2/3, 2/5, 2/9. Response: “Which bar has the least shaded?”",
              [FL([3, 5, 9], ["2/3", "2/9", "2/5"])], you=False),
        cn_((2, 5), (4, 9), 4, you=False),
        n_gen("We check what Rania says.", "Fourths are bigger than fifths (the whole cut into fewer parts), so 1/4 > 1/5. Rania is not right.",
              ["Look at the bars.", "1 fourth is longer than 1 fifth.", "1/4 &gt; 1/5.", "Circle No."], "Frame: “Rania is not right because ___.”",
              "Fold one strip into 4 and one into 5.", "Agreeing because 4 < 5. Response: “Which part is bigger?”", [FL([4, 5], ["1/4", "1/5"])], you=False),
    ],
    "youdo": [
        sn_((5, 6), (5, 8)),
        sn_((3, 10), (3, 4)),
        sn_((1, 7), (1, 3)),
        n_gen("We order 4/5, 4/11 and 4/7 from greatest to smallest.", "Same numerator: the fewer parts, the bigger each part. 4/5, 4/7, 4/11.",
              ["The numerators are the same: 4.", "The smallest denominator is the greatest: 4/5.", "Then 4/7, then 4/11."], "Frame: “The greatest is ___.”",
              "Draw three quick bars, cut into 5, 7 and 11.", "Writing 4/11 first. Response: “Greatest first: which has the biggest parts?”",
              [FL([5, 7, 11], ["4/5", "4/11", "4/7"])], tell="“Greatest first. Fewer parts means bigger parts.”"),
        cn_((2, 3), (4, 7), 4),
        cn_((3, 8), (6, 13), 6),
        n_gen("We compare with 1/2.", "5/7 > 1/2 (half of 7 is 3.5, and 5 > 3.5). 3/8 < 1/2 (half of 8 is 4, and 3 < 4). So 5/7 is greater.",
              ["Is 5/7 more than half? Yes.", "Is 3/8 more than half? No.", "Circle 5/7."], "Frame: “I know ___ is greater than 1/2 because ___.”",
              "Fold bars of 7 and 8 in half; is the shading past the fold?", "Changing both fractions first. Response: “Use 1/2. It is quicker.”",
              [FL([2, 7, 8], ["5/7", "3/8"])], tell="“Is each one more or less than half?”", reveals="Uses 1/2 as a benchmark."),
        n_gen("We compare 2 3/8 and 2 1/5.", "The wholes are the same (2), so compare the fractions. 1/5 = 3/15. 3/8 > 3/15 (eighths are bigger), so 2 3/8 > 2 1/5.",
              ["The wholes are the same: 2.", "Make the numerators the same: 1/5 = 3/15.", "3/8 &gt; 3/15.", "Write &gt;."], "Frame: “The wholes are the same, so I compare ___.”",
              "Cover the 2s with a finger; compare the fractions.", "Comparing 3 and 1 only. Response: “Are the parts the same size?”",
              [FL([5, 8], ["3/8", "1/5"])], tell="“Check the wholes first.”", reveals="Compares mixed numbers with equal wholes."),
        sn_((3, 7), (3, 5)),
        sn_((2, 9), (2, 11)),
        n_gen("We order 5/6, 5/12 and 5/9 from smallest to greatest.", "Same numerator: the more parts, the smaller each part. 5/12, 5/9, 5/6.",
              ["The numerators are the same: 5.", "The greatest denominator is the smallest: 5/12.", "Then 5/9, then 5/6."], "Frame: “The smallest is ___.”",
              "Draw three quick bars, cut into 6, 9 and 12.", "Writing 5/6 first. Response: “Smallest first: which has the smallest parts?”",
              [FL([6, 9, 12], ["5/6", "5/12", "5/9"])], tell="“Smallest first. More parts means smaller parts.”"),
        cn_((3, 4), (6, 11), 6),
        cn_((3, 5), (6, 11), 6, intro="We find who drinks more water.",
            steps=["1. Make the numerators the same: 3/5 = 6/10 (× 2 top and bottom).", "2. Compare 6/10 and 6/11: tenths are bigger than elevenths.", "3. 3/5 &gt; 6/11.", "4. Circle Maryam."],
            ell="Frame: “___ drinks more because ___ is greater than ___.”", tell="“Make the numerators the same first.”", reveals="Uses a common numerator in a context."),
    ],
    "exit": [
        n_gen("We compare two pairs.", "Same numerator each time: 4/7 < 4/5 (sevenths are smaller); 3/10 > 3/11 (tenths are bigger).",
              ["Pair 1: sevenths are smaller: &lt;.", "Pair 2: tenths are bigger: &gt;."], "Frame: “___ has smaller parts.”", "Allow fraction strips.",
              "Using the bigger denominator as bigger. Response: “More parts, smaller parts.”", [FL([5, 7], ["4/7", "4/5"])], you=False, reveals="Uses the same-numerator rule."),
        n_gen("We order 3/8, 3/11 and 3/5.", "Same numerator: 3/11 has the smallest parts, then 3/8, then 3/5.", ["Smallest parts: 3/11.", "Then 3/8.", "Then 3/5."],
              "Frame: “The smallest is ___.”", "Allow fraction strips.", "Ordering by the denominator. Response: “More parts, smaller parts.”",
              [FL([5, 8, 11], ["3/8", "3/11", "3/5"])], you=False, reveals="Orders a set with the rule."),
    ],
})


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _fb(n, d):
    return {"k": "fractionbar", "den": d, "shaded": n, "bars": 1, "labelParts": True}


def _sn(a, b):
    small = a if a[1] > b[1] else b
    s = "&lt;" if a[1] > b[1] else "&gt;"
    return _S([f"Take a strip cut into {a[1]} and a strip cut into {b[1]} (the same length).", f"Shade {a[0]} parts on each strip.",
               f"Put the strips one under the other: {den_word(small[1])} are smaller, so {small[0]}/{small[1]} covers less."],
              [f"Draw 2 bars the same length: one in {a[1]} parts, one in {b[1]} parts.", f"Shade {a[0]} on each. Write {a[0]}/{a[1]} {s} {b[0]}/{b[1]}."],
              "“Same number of parts shaded. More parts in the whole means smaller parts.”",
              [{"k": "fractionlines", "dens": sorted({a[1], b[1]}), "to": 1, "marks": [f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"]}, _fb(*a), _fb(*b)])


def _cn(a, b, N):
    ch = a if a[0] != N else b
    f = N // ch[0]
    s = "&lt;" if a[1] * N // a[0] > b[1] * N // b[0] else "&gt;"
    return _S([f"Shade {ch[0]}/{ch[1]} on a fraction strip.", f"Cut every part into {f}: now {N}/{ch[1] * f}, the same amount.",
               f"Now both fractions have {N} parts shaded: lay the strips together and compare the part sizes."],
              [f"Write {ch[0]}/{ch[1]} with × {f} arrows top and bottom: {N}/{ch[1] * f}.", f"Compare {N}/{a[1] * N // a[0]} and {N}/{b[1] * N // b[0]}: {a[0]}/{a[1]} {s} {b[0]}/{b[1]}."],
              "“× top and bottom by the same number: the same amount, cut into more parts.”",
              [{"k": "fractionlines", "dens": sorted({a[1], b[1], ch[1] * f}), "to": 1, "marks": [f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"]}, MC(ch[0])])


def _ord(fr, asc=True):
    n = fr[0][0]
    o = sorted(fr, key=lambda t: t[1], reverse=asc)
    txt = ", ".join(f"{t[0]}/{t[1]}" for t in o)
    return _S([f"Take strips cut into {', '.join(str(t[1]) for t in fr)} (the same length). Shade {n} parts on each.",
               "Line the strips up at the left end. Compare how far the shading reaches.", f"Order: {txt}."],
              [f"Draw the bars one under another. Shade {n} parts on each.", f"Draw a line at the end of each shading: {txt}."],
              "“Same numerator: fewer parts in the whole means bigger parts.”",
              [{"k": "fractionlines", "dens": sorted(t[1] for t in fr), "to": 1, "marks": [f"{t[0]}/{t[1]}" for t in fr]}])


SUP = {
    "prereq": [
        _S(["Take a strip cut into 7. Shade 3 parts.", "Take another 7ths strip. Shade 5 parts.", "Same size parts: 3 parts &lt; 5 parts."],
           ["Draw 2 bars of 7 parts. Shade 3 and 5.", "Write 3/7 &lt; 5/7."], "“Same denominator: same size parts. Count the parts.”", [_fb(3, 7), _fb(5, 7), FL([7], ["3/7", "5/7"])]),
        _S(["Shade 3/7 on a strip.", "Cut every seventh into 2: now 14 parts, 6 shaded.", "The shaded amount did not change: 3/7 = 6/14."],
           ["Draw a bar of 7, shade 3. Draw a line through the middle of each part.", "Count: 6 of 14."], "“× 2 top and bottom: same amount, 2 times as many parts.”",
           [FL([7, 14], ["3/7", "6/14"]), _fb(3, 7)]),
        _S(["Take a 12ths strip. Fold it in half: the fold is at 6/12.", "Shade 7 parts: the shading goes past the fold."], ["Draw a bar of 12. Mark half at 6.", "7 is past 6: 7/12 > 1/2."],
           "“Half of 12 parts is 6 parts.”", [FL([2, 12], ["7/12", "1/2"]), _fb(7, 12)]),
    ],
    "ido": [_sn((4, 9), (4, 5)), _sn((2, 3), (2, 7)), _cn((3, 7), (6, 11), 6)],
    "wedo": [_sn((3, 5), (3, 8)), _ord([(2, 3), (2, 9), (2, 5)]), _cn((2, 5), (4, 9), 4), _sn((1, 4), (1, 5))],
    "youdo": [_sn((5, 6), (5, 8)), _sn((3, 10), (3, 4)), _sn((1, 7), (1, 3)), _ord([(4, 5), (4, 11), (4, 7)], asc=False),
              _cn((2, 3), (4, 7), 4), _cn((3, 8), (6, 13), 6),
              _S(["Take a 7ths strip and an 8ths strip. Fold each in half.", "Shade 5/7: past the fold. Shade 3/8: before the fold.", "5/7 is greater."],
                 ["Draw bars of 7 and 8 with a half line.", "5 > 3.5 and 3 &lt; 4."], "“More than half beats less than half.”",
                 [FL([2, 7, 8], ["5/7", "3/8"]), _fb(5, 7), _fb(3, 8)]),
              _S(["Show 2 wholes with 2 full strips for each number: the wholes match.", "Change 1/5 to 3/15: cut each fifth into 3.", "3/8 and 3/15: eighths are bigger, so 2 3/8 > 2 1/5."],
                 ["Cover the 2 wholes. Draw bars for 3/8 and 3/15.", "Write 2 3/8 > 2 1/5."], "“Same wholes: compare the fractions.”",
                 [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 8}, {"k": "mixedfrac", "whole": 2, "num": 1, "den": 5}, FL([5, 8, 15], ["3/8", "1/5"])]),
              _sn((3, 7), (3, 5)), _sn((2, 9), (2, 11)), _ord([(5, 6), (5, 12), (5, 9)]), _cn((3, 4), (6, 11), 6), _cn((3, 5), (6, 11), 6)],
    "exit": [_S(["Shade 4 parts on a 7ths strip and a 5ths strip; then 3 parts on a 10ths and an 11ths strip.", "Line each pair up and compare."],
                ["Draw the 2 pairs of bars. Shade and compare.", "4/7 &lt; 4/5; 3/10 > 3/11."], "“More parts in the whole means smaller parts.”",
                [FL([5, 7], ["4/7", "4/5"]), FL([10, 11], ["3/10", "3/11"])]),
             _ord([(3, 8), (3, 11), (3, 5)])],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="We divide 96 by 8.", steps=["Think: 8 times what is 96?", "8 × 10 = 80, 8 × 2 = 16.", "10 + 2 = 12."], point="Division undoes multiplication: 96 shared into 8 equal groups.",
        ell="Frame: “96 divided by 8 is ___.”", tier2="Read down the 8 column of the chart to 96.", watch="Writing 11. Response: “Check: 8 × 11 = 88.”",
        tools=[{"k": "multchart", "col": 8, "hit": [12, 8]}, {"k": "barmodel", "mode": "share", "total": 96, "groups": 8, "each": "?", "answer": 12}],
        support=_S(["Take 96 cubes. Make groups of 8: 10 groups use 80.", "16 left: 2 more groups. 12 groups."], ["Draw a bar of 96: 80 and 16.", "80 ÷ 8 = 10, 16 ÷ 8 = 2."],
                   "“How many 8s make 96?”", [{"k": "barmodel", "mode": "group", "total": 96, "each": 8, "groups": "?", "answer": 12}])),
    _gd(intro="We use a function machine.", steps=["Input 5.", "× 3: 15.", "+ 2: 17."], point="The machine does the steps in order, so we multiply first, then add.",
        ell="Frame: “5 times 3 is 15. 15 add 2 is 17.”", tier2="Cover the second box until the first is done.", watch="Writing 21 (5 + 2, then × 3). Response: “Which box comes first?”",
        tools=[{"k": "ruletable", "rule": "× 3 + 2", "inputs": [5], "outputs": ["?"]}],
        support=_S(["Make 3 groups of 5 counters: 15.", "Add 2 more counters: 17."], ["Draw the 2 boxes with arrows. Write 15 after the first box, 17 after the second."],
                   "“First box, then second box.”", [{"k": "ruletable", "rule": "× 3 + 2", "inputs": [1, 2, 5], "outputs": ["?", "?", "?"]}])),
    _gd(intro="We find the next term.", steps=["Find the rule: + 3.", "11 + 3 = 14.", "Write 14."], point="Each term is 3 more than the term before.",
        ell="Frame: “The rule is add 3. The next term is ___.”", tier2="Jump on a number line in 3s.", watch="Writing 13. Response: “Check the jumps: each is 3.”",
        tools=[{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [2, 5, 8, 11], "jumps": [[2, 5, "+ 3"], [5, 8, "+ 3"], [8, 11, "+ 3"], [11, 14, "+ 3"]]}],
        support=_S(["Build towers of 2, 5, 8 and 11 cubes.", "Each tower is 3 more. Build the next: 14."], ["Draw the jumps of + 3 on a number line from 2 to 14."],
                   "“Same jump every time.”", [{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[2, 5, "+ 3"], [5, 8, "+ 3"], [8, 11, "+ 3"], [11, 14, "+ 3"]]}])),
    _gd(intro="We write tenths and hundredths as a decimal.", steps=["3 tenths: 3 in the tenths column.", "6 hundredths: 6 in the hundredths column.", "Write 0.36."],
        point="Each column is 10 times smaller than the one on its left: 3 tenths and 6 hundredths is 36 hundredths.", ell="Frame: “3 tenths and 6 hundredths is ___.”",
        tier2="Use the place value chart with O, t, h.", watch="Writing 3.6. Response: “3 tenths, not 3 ones.”",
        tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}, {"k": "decimalgrid", "shaded": 36}],
        support=_S(["Put 3 tenth counters and 6 hundredth counters on a place value chart.", "No ones: write 0. Read 0.36."], ["Shade 3 columns and 6 squares on a hundred grid: 36 of 100."],
                   "“Tenths after the point, then hundredths.”", [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}, {"k": "decimalgrid", "shaded": 36}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionstrips fractionlines fractionbar numberline multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [12, 8]}, {"k": "barmodel", "mode": "share", "total": 96, "groups": 8, "each": "?", "answer": 12}, {"k": "array", "rows": 12, "cols": 8, "showTotal": True}],
        [{"k": "ruletable", "rule": "× 3 + 2", "inputs": [5], "outputs": ["?"]}, {"k": "functionmachine", "input": 5, "rules": ["× 3", "+ 2"], "output": "?"}],
        [{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [2, 5, 8, 11], "jumps": [[2, 5, "+ 3"], [5, 8, "+ 3"], [8, 11, "+ 3"], [11, 14, "+ 3"]]}, {"k": "hundred", "start": 1, "end": 100, "shade": [2, 5, 8], "hide": [11]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}, {"k": "decimalgrid", "shaded": 36}, {"k": "numberline", "from": 0.3, "to": 0.4, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [0.36]}],
    ],
    "prereq": [
        [{"k": "fractionstrips", "dens": [1, 7], "line": "3/7"}, {"k": "fractionlines", "dens": [7], "to": 1, "marks": ["3/7", "5/7"]}, {"k": "fractionbar", "den": 7, "shaded": 3, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 7, 14], "line": "3/7"}, {"k": "fractionlines", "dens": [7, 14], "to": 1, "marks": ["3/7"]}, {"k": "fractionbar", "den": 7, "shaded": 3, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 2, 12], "line": "7/12"}, {"k": "fractionlines", "dens": [2, 12], "to": 1, "marks": ["7/12"]}, {"k": "fractionbar", "den": 12, "shaded": 7, "bars": 1, "labelParts": True}],
    ],
    "ido": [
        [{"k": "fractionstrips", "dens": [1, 5, 9], "line": "4/9"}, {"k": "fractionlines", "dens": [5, 9], "to": 1, "marks": ["4/9", "4/5"]}, {"k": "fractionbar", "den": 9, "shaded": 4, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 3, 7], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 7], "to": 1, "marks": ["2/3", "2/7"]}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 7, 11], "line": "3/7"}, {"k": "fractionlines", "dens": [7, 11], "to": 1, "marks": ["3/7", "6/11"]}, {"k": "multchart", "col": 3}],
    ],
    "wedo": [
        [{"k": "fractionstrips", "dens": [1, 5, 8], "line": "3/5"}, {"k": "fractionlines", "dens": [5, 8], "to": 1, "marks": ["3/5", "3/8"]}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 3, 5, 9], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 5, 9], "to": 1, "marks": ["2/3", "2/9", "2/5"]}],
        [{"k": "fractionstrips", "dens": [1, 5, 9], "line": "2/5"}, {"k": "fractionlines", "dens": [5, 9], "to": 1, "marks": ["2/5", "4/9"]}, {"k": "multchart", "col": 2}],
        [{"k": "fractionstrips", "dens": [1, 4, 5], "line": "1/4"}, {"k": "fractionlines", "dens": [4, 5], "to": 1, "marks": ["1/4", "1/5"]}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1, "labelParts": True}],
    ],
    "youdo": [
        [{"k": "fractionstrips", "dens": [1, 6, 8], "line": "5/6"}, {"k": "fractionlines", "dens": [6, 8], "to": 1, "marks": ["5/6", "5/8"]}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 4, 10], "line": "3/10"}, {"k": "fractionlines", "dens": [4, 10], "to": 1, "marks": ["3/10", "3/4"]}, {"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 3, 7], "line": "1/7"}, {"k": "fractionlines", "dens": [3, 7], "to": 1, "marks": ["1/7", "1/3"]}, {"k": "fractionbar", "den": 7, "shaded": 1, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 5, 7, 11], "line": "4/5"}, {"k": "fractionlines", "dens": [5, 7, 11], "to": 1, "marks": ["4/5", "4/11", "4/7"]}, {"k": "fractionbar", "den": 5, "shaded": 4, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 7], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 7], "to": 1, "marks": ["2/3", "4/7"]}, {"k": "multchart", "col": 2}],
        [{"k": "fractionstrips", "dens": [1, 8, 13], "line": "3/8"}, {"k": "fractionlines", "dens": [8, 13], "to": 1, "marks": ["3/8", "6/13"]}, {"k": "multchart", "col": 3}],
        [{"k": "fractionstrips", "dens": [1, 2, 7, 8], "line": "5/7"}, {"k": "fractionlines", "dens": [2, 7, 8], "to": 1, "marks": ["5/7", "3/8"]}, {"k": "fractionbar", "den": 7, "shaded": 5, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 5, 8], "line": "3/8"}, {"k": "fractionlines", "dens": [5, 8], "to": 1, "marks": ["3/8", "1/5"]}, {"k": "fractionbar", "den": 8, "shaded": 19, "bars": 3}],
        [{"k": "fractionstrips", "dens": [1, 5, 7], "line": "3/7"}, {"k": "fractionlines", "dens": [5, 7], "to": 1, "marks": ["3/7", "3/5"]}, {"k": "fractionbar", "den": 7, "shaded": 3, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 9, 11], "line": "2/9"}, {"k": "fractionlines", "dens": [9, 11], "to": 1, "marks": ["2/9", "2/11"]}, {"k": "fractionbar", "den": 9, "shaded": 2, "bars": 1, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 6, 9, 12], "line": "5/6"}, {"k": "fractionlines", "dens": [6, 9, 12], "to": 1, "marks": ["5/6", "5/12", "5/9"]}, {"k": "fractionbar", "den": 12, "shaded": 5, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 11], "line": "3/4"}, {"k": "fractionlines", "dens": [4, 11], "to": 1, "marks": ["3/4", "6/11"]}, {"k": "multchart", "col": 3}],
        [{"k": "fractionstrips", "dens": [1, 5, 11], "line": "3/5"}, {"k": "fractionlines", "dens": [5, 11], "to": 1, "marks": ["3/5", "6/11"]}, {"k": "multchart", "col": 3}],
    ],
    "exit": [
        [{"k": "fractionstrips", "dens": [1, 5, 7], "line": "4/7"}, {"k": "fractionlines", "dens": [5, 7], "to": 1, "marks": ["4/7", "4/5"]}],
        [{"k": "fractionstrips", "dens": [1, 5, 8, 11], "line": "3/8"}, {"k": "fractionlines", "dens": [5, 8, 11], "to": 1, "marks": ["3/8", "3/11", "3/5"]}, {"k": "fractionbar", "den": 8, "shaded": 3, "bars": 1}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "barmodel", "mode": "group", "total": 96, "each": 8, "groups": "?", "answer": 12}, {"k": "multchart", "col": 8, "hit": [12, 8]}),
        ({"k": "pvchart", "digits": "5,", "cols": ["O"]}, {"k": "ruletable", "rule": "× 3 + 2", "inputs": [1, 2, 5], "outputs": ["?", "?", "?"]}),
        ({"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[2, 5, "+ 3"], [5, 8, "+ 3"], [8, 11, "+ 3"], [11, 14, "+ 3"]]}, {"k": "hundred", "start": 1, "end": 100, "shade": [2, 5, 8], "hide": [11]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}, {"k": "decimalgrid", "shaded": 36}),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 7, "shaded": 3, "bars": 1, "labelParts": True}, {"k": "fractionlines", "dens": [7], "to": 1, "marks": ["3/7", "5/7"]}),
        ({"k": "fractionbar", "den": 7, "shaded": 3, "bars": 1, "labelParts": True}, {"k": "fractionlines", "dens": [7, 14], "to": 1, "marks": ["3/7", "6/14"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 12, "shade": 7}, {"k": "fractionbar", "den": 12, "shaded": 7, "bars": 1, "labelParts": True}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 5, 9], "line": "4/9"}, {"k": "fractionbar", "den": 9, "shaded": 4, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 3, 7], "line": "2/3"}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 7, 11, 14], "line": "3/7"}, {"k": "fractionlines", "dens": [7, 11, 14], "to": 1, "marks": ["3/7", "6/11"]}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 5, 8], "line": "3/5"}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 3, 5, 9], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 5, 9], "to": 1, "marks": ["2/3", "2/9", "2/5"]}),
        ({"k": "fractionstrips", "dens": [1, 5, 9, 10], "line": "2/5"}, {"k": "fractionlines", "dens": [5, 9, 10], "to": 1, "marks": ["2/5", "4/9"]}),
        ({"k": "fractionstrips", "dens": [1, 4, 5], "line": "1/4"}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1, "labelParts": True}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 6, 8], "line": "5/6"}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 4, 10], "line": "3/10"}, {"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 3, 7], "line": "1/7"}, {"k": "fractionbar", "den": 7, "shaded": 1, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 5, 7, 11], "line": "4/5"}, {"k": "fractionbar", "den": 5, "shaded": 4, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 6, 7], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 6, 7], "to": 1, "marks": ["2/3", "4/7"]}),
        ({"k": "fractionstrips", "dens": [1, 8, 13, 16], "line": "3/8"}, {"k": "fractionlines", "dens": [8, 13, 16], "to": 1, "marks": ["3/8", "6/13"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 5}, {"k": "fractionbar", "den": 7, "shaded": 5, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 5, 8, 15], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 19, "bars": 3}),
        ({"k": "fractionstrips", "dens": [1, 5, 7], "line": "3/7"}, {"k": "fractionbar", "den": 7, "shaded": 3, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 9, 11], "line": "2/9"}, {"k": "fractionbar", "den": 9, "shaded": 2, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 6, 9, 12], "line": "5/6"}, {"k": "fractionlines", "dens": [6, 9, 12], "to": 1, "marks": ["5/6", "5/12", "5/9"]}),
        ({"k": "fractionstrips", "dens": [1, 4, 8, 11], "line": "3/4"}, {"k": "fractionlines", "dens": [4, 8, 11], "to": 1, "marks": ["3/4", "6/11"]}),
        ({"k": "fractionstrips", "dens": [1, 5, 10, 11], "line": "3/5"}, {"k": "fractionlines", "dens": [5, 10, 11], "to": 1, "marks": ["3/5", "6/11"]}),
    ],
    "exit": [
        ({"k": "fractionlines", "dens": [5, 7], "to": 1, "marks": ["4/7", "4/5"]}, {"k": "fractionlines", "dens": [10, 11], "to": 1, "marks": ["3/10", "3/11"]}),
        ({"k": "fractionstrips", "dens": [1, 5, 8, 11], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 3, "bars": 1}),
    ],
})
