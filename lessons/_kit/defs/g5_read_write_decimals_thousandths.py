"""G5 · Read and write decimals to thousandths in word form and expanded form.
Custom CCSS lesson (5.NBT.A.3.A), batch 5. No White Rose step. Sources: the CCSS standard (read and write decimals to
thousandths using base-ten numerals, number names and expanded form, e.g. 347.392 = 3 × 100 + 4 × 10 + 7 × 1 +
3 × (1/10) + 9 × (1/100) + 2 × (1/1000)) and its EE M.EE.5.NBT.3.a (compare whole numbers up to 100 with symbols) for
the Tier 2 notes. Pictures: place value charts (ones to thousandths), our own."""
from lessons import BOX, choices, _gd, lines
from defs._cc_b5 import (pv, rect_sides, frame, vis, finish, warm_guide, N, guide, learn_guide)
from defs._cc_b2 import frac_rect

PV = lambda d, cols=("O", "t", "h", "th"): {"k": "pvchart", "digits": d, "cols": list(cols)}
C4 = ["O", "t", "h", "th"]

L = dict(
    id="G5_Read_write_decimals_thousandths", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "multchart", "grid"],
    grade="Grade 5",
    title="Read and write decimals to thousandths in word form and expanded form",
    ican="I can read and write decimals to thousandths in word form and expanded form.",
    ccss="5.NBT.A.3.A",
    wrm="Custom CCSS lesson · #50",
    student_intro="In this lesson we will read decimals and write them in words and in expanded form.",
    warm4=[
        dict(q='<p class="big">7 × 8 =</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the fraction that is shaded.<div class="vis">{frac_rect(8, 3)}</div>{frame(BOX)}', a="3/8",
             slide="What fraction is shaded?", strand="Fractions", when="last term", calc=False),
        dict(q='<p class="big">4,325 + 1,248 =</p>', a="5,573", slide="4,325 + 1,248 = ___", strand="Add", when="last month", calc=True),
        dict(q=f'Find the area.<div class="vis">{rect_sides("6 cm", "4 cm", W=200, H=120)}</div>{frame(f"{BOX} cm²")}', a="24 cm²",
             slide="Find the area of a rectangle 6 cm by 4 cm.", strand="Area", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Write 7/10 as a decimal.{frame(BOX)}', a="0.7", slide="Write 7/10 as a decimal."),
        dict(q=f'Write the value of the 4 in 3.45.{frame(BOX)}', a="0.4", slide="What is the value of the 4 in 3.45?"),
        dict(q=f'Circle 6 hundredths.{choices(["0.6", "0.06", "6.00"])}', a="0.06", slide="Circle 6 hundredths: 0.6, 0.06, 6.00."),
    ],
    intro=dict(
        vocab=[("word form", "the number written in words"), ("expanded form", "the number as a sum of its place values"),
               ("thousandths", "the 3rd place after the decimal point")],
        svg=pv(C4, ["2", "3", "4", "5"]),
        rule="Read the whole number. Say “and” at the decimal point. Read the decimal part. Say the name of the last place.",
        stem="2.345 is 2 and 345 thousandths. 2.345 = 2 + 0.3 + 0.04 + 0.005.",
    ),
    ido=[
        dict(prompt="Write 0.456 in word form and in expanded form.", svg=pv(C4, ["0", "4", "5", "6"]),
             work=frame(f'{BOX} thousandths') + frame(f'0.456 = {BOX}') + frame(f'+ {BOX} + {BOX}'),
             a="456 thousandths (four hundred fifty-six thousandths); 0.4 + 0.05 + 0.006"),
        dict(prompt="Write 3.27 in word form and in expanded form.", svg=pv(["O", "t", "h"], ["3", "2", "7"]),
             work=frame(f'3 and {BOX} hundredths') + frame(f'3.27 = 3 + {BOX} + {BOX}'), a="3 and 27 hundredths (three and twenty-seven hundredths); 3 + 0.2 + 0.07"),
        dict(prompt="Write the number.", svg=pv(C4, [None, None, None, None]),
             work=f'<p class="big">5 + 0.3 + 0.008 = {BOX}</p>', a="5.308 (0 in the hundredths place)"),
    ],
    wedo=[
        dict(prompt="Write 0.384 in word form.", svg=pv(C4, ["0", "3", "8", "4"]), work=frame(f'{BOX} thousandths'), a="384 thousandths (three hundred eighty-four thousandths)"),
        dict(prompt="Write 4.62 in expanded form.", svg=pv(["O", "t", "h"], ["4", "6", "2"]), work=frame(f'4.62 = {BOX}') + frame(f'+ {BOX} + {BOX}'), a="4 + 0.6 + 0.02"),
        dict(prompt="Write the number: two and fifteen hundredths.", svg=pv(["O", "t", "h"], [None, None, None]), work=frame(BOX), a="2.15"),
        dict(prompt="Write the number.", svg=pv(C4, [None, None, None, None]), work=f'<p class="big">6 + 0.04 + 0.009 = {BOX}</p>',
             a="6.049 (0 in the tenths place)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the word form of 0.7.", svg=pv(["O", "t"], ["0", "7"]), work=choices(["7 tenths", "7 hundredths"]), a="7 tenths"),
        dict(stars=1, prompt="Write 0.25 in expanded form.", svg=pv(["O", "t", "h"], ["0", "2", "5"]), work=frame(f'0.25 = {BOX}') + frame(f'+ {BOX}'), a="0.2 + 0.05"),
        dict(stars=1, prompt="Write the number.", work=f'<p class="big">3 + 0.4 + 0.06 = {BOX}</p>', a="3.46", calc=False),
        dict(stars=2, prompt="Write 0.637 in word form.", svg=pv(C4, ["0", "6", "3", "7"]), work=frame(f'{BOX} thousandths'), a="637 thousandths (six hundred thirty-seven thousandths)"),
        dict(stars=2, prompt="Write 8.502 in expanded form.", svg=pv(C4, ["8", "5", "0", "2"]), work=frame(f'8.502 = {BOX}') + frame(f'+ {BOX} + {BOX}'), a="8 + 0.5 + 0.002"),
        dict(stars=2, prompt="Write the number: nine and forty-two thousandths.", svg=pv(C4, [None, None, None, None]), work=frame(BOX), a="9.042"),
        dict(stars=3, prompt="1. Complete the expanded form of 6.215. 2. Write 6.215 in words.", svg=pv(C4, ["6", "2", "1", "5"]),
             work=frame(f'6.215 = 6 × 1 + {BOX} × 1/10') + frame(f'+ {BOX} × 1/100 + {BOX} × 1/1000') + lines(1),
             a="2, 1, 5; six and two hundred fifteen thousandths"),
        dict(stars=3, prompt="Ali writes five and six hundredths as 5.6. 1. Circle. 2. Write the number.", svg=pv(["O", "t", "h"], [None, None, None]),
             work=choices(["Ali is right.", "Ali is wrong."]) + frame(BOX), a="Ali is wrong. 5.06 (5.6 is five and six tenths)."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the expanded form of 2.375.",
             work=frame(f'2.375 = 2 × 1 + {BOX} × 1/10') + frame(f'+ {BOX} × 1/100 + {BOX} × 1/1000'),
             a="3, 7, 5 (2 × 1 + 3 × 1/10 + 7 × 1/100 + 5 × 1/1000)"),
        dict(wide=True, prompt="Write 4.09 in words.", work=lines(1), a="four and nine hundredths"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NBT.A.3.A"
L["guide_url"] = ""
L["guide"] = guide(
    one="A decimal can be written in digits (2.345), in words (2 and 345 thousandths) and in expanded form (2 + 0.3 + 0.04 + 0.005).",
    dnm="say “and” only at the decimal point. The last place names the decimal part. A 0 holds an empty place (5.308).",
    model="A place value chart from ones to thousandths: one digit in each column, the decimal point between ones and tenths.",
    avoid="Reading 0.384 as “point three eight four” in steps, and saying “and” for whole numbers (“three hundred and five”).",
    strands=["multiply facts", "add", "fractions (Grade 4)", "area (Grade 4)"],
    checks=["7/10 = 0.7.", "The 4 in 3.45 is worth 0.4.", "6 hundredths = 0.06."],
    gate="if tenths and hundredths are mixed up, build them with a place value chart and counters before the lesson.",
    vocab=[("word form", "the number written in words"), ("expanded form", "the number as a sum of its place values"),
           ("thousandths", "the 3rd place after the decimal point")],
    words=["“Read the whole number. Say and. Read the decimal part.”", "“What is the last place? Say its name.”", "“What is each digit worth?”"],
    routine="Put the number in the chart. Read it. Write the words. Write each digit's value with + between them.",
    route=["0.456: word form, then expanded form.", "3.27: the whole number, “and”, then the decimal.", "Expanded form back to a number: 5.308 (a 0 holds the hundredths)."],
    ido_watch=["<b>5.38 for 5 + 0.3 + 0.008:</b> “Which place is empty? Write 0 there.”", "<b>Last place name wrong:</b> point to the last digit's column."],
    talk="A reads the number in words, B writes the expanded form. Swap.",
    wedo_watch=["<b>2.015 for two and fifteen hundredths:</b> “Hundredths is 2 places after the point.”"],
    stuck="Give the chart with the columns already labeled; students place one digit per column.",
    indep="Check every student's first ★ problem within 2 minutes. Charts on the tables.",
    skip="Protect: word form with the last place name and decimal expanded form. The × 1/10 form and the full words (★★★) are on the assessment: teach them on the exit if ★★★ is skipped.",
    exits=["2 × 1 + 3 × 1/10 + 7 × 1/100 + 5 × 1/1000. Shows: the assessment's expanded form.", "four and nine hundredths. Shows: word form with a 0 in the tenths place."],
    show="“Write 7.204 in words.” (7 and 204 thousandths.) “Which place has a 0?”",
    stems="“___ and ___ thousandths.” “___ = ___ + ___ + ___.”",
    support="A place value chart from ones to thousandths and digit cards.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add", "fractions", "area"], "Give a multiplication chart for box 1 and grid paper for box 2.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will write decimals in words and in expanded form.",
    point="Read the whole number, say “and”, read the decimal part with its last place name.",
    ell="Pre-teach word form, expanded form, thousandths. Point to the chart. Frame: “___ and ___ thousandths.”",
    student="“2 and 345 thousandths.” Choral, partner, alone.",
    tier2="EE access (M.EE.5.NBT.3.a): read the whole number part first and compare it with another number to 100.",
    watch="Saying “and” in the whole number. Response: “Say and only at the decimal point.”")

finish(L, {
    "prereq": [
        N("We write 7/10 as a decimal.", "7/10 is 7 tenths, and the tenths place is just after the point.", ["Say: 7 tenths.", "Write 0.7."],
          "Frame: “7 tenths is 0.7.”", "Use a tenths strip with 7 parts shaded.", "Writing 0.07. Response: “Tenths is 1 place after the point.”",
          tools=[PV("0.7", ["O", "t"])], stuck="Gate: if tenths are unclear, use a tenths strip first."),
        N("We find the value of the 4 in 3.45.", "The 4 is in the tenths place.", ["Find the 4.", "Read its place: tenths.", "Write 0.4."],
          "Frame: “The 4 is worth ___.”", "Put 3.45 in a place value chart.", "Writing 4 or 0.04. Response: “Which column is it in?”",
          tools=[PV("3.45", ["O", "t", "h"])]),
        N("We find 6 hundredths.", "6 hundredths: 0 tenths and 6 hundredths.", ["Hundredths is the 2nd place.", "Circle 0.06."],
          "Read the 3 choices aloud.", "Point to the hundredths column on a chart.", "Circling 0.6. Response: “That is 6 tenths.”",
          tools=[PV("0.06", ["O", "t", "h"])]),
    ],
    "ido": [
        N("We write 0.456 in word form and expanded form.", "The last place is thousandths, so it is 456 thousandths.",
          ["Read the last place: thousandths.", "Say: 456 thousandths.", "In words: four hundred fifty-six thousandths.", "Write each value: 0.4, 0.05, 0.006."],
          "Frame: “___ thousandths.” Point to each column.", "Cover all but one column at a time.",
          "Writing 0.4 + 0.5 + 0.6. Response: “Read the place of each digit.”", tools=[PV("0.456")],
          say="“What is the last place?”", student="“0.456 is 456 thousandths.”"),
        N("We write 3.27 in word form and expanded form.", "“and” stands for the decimal point: 3 wholes and 27 hundredths.",
          ["Read 3.", "Say “and” at the point.", "Read 27 hundredths.", "Write 3 + 0.2 + 0.07."],
          "Gesture: tap the decimal point when you say “and”.", "Read the whole number first with a finger under it.",
          "Saying “3 point 27” in word form. Response: “Say and at the point.”", tools=[PV("3.27", ["O", "t", "h"])]),
        N("We write the number for 5 + 0.3 + 0.008.", "There are no hundredths, so 0 keeps the 8 in the thousandths place.",
          ["Write 5 in the ones.", "Write 3 in the tenths.", "Hundredths is empty: write 0.", "Write 8 in the thousandths: 5.308."],
          "Frame: “The ___ place is empty, so I write 0.”", "Write each part in the chart first.",
          "Writing 5.38. Response: “0.008 is thousandths: 3 places after the point.”", tools=[PV("5.308")]),
    ],
    "wedo": [
        N("We write 0.384 in word form.", "The last place names the decimal: thousandths.", ["Find the last place: thousandths.", "Write 384."],
          "Partners say: “384 thousandths.”", "Point to the last column.", "Writing 384 hundredths. Response: “How many places after the point?”",
          tools=[PV("0.384")]),
        N("We write 4.62 in expanded form.", "Each digit has a value from its place: 6 tenths, 2 hundredths.", ["4 ones: 4.", "6 tenths: 0.6.", "2 hundredths: 0.02."],
          "Frame: “4.62 = 4 + ___ + ___.”", "Color each column a different color.", "Writing 4 + 6 + 2. Response: “What is the 6 worth?”",
          tools=[PV("4.62", ["O", "t", "h"])]),
        N("We write two and fifteen hundredths as a number.", "“and” separates the wholes from the parts: 2 wholes and 15 hundredths.", ["Write 2, then the point.", "15 hundredths: 2 places.", "Write 2.15."],
          "Underline “and”. Frame: “and means the decimal point.”", "Give the chart with 3 empty columns.",
          "Writing 2.015. Response: “Hundredths: 2 places after the point.”", tools=[PV("2.15", ["O", "t", "h"])]),
        N("We write the number for 6 + 0.04 + 0.009.", "The tenths place is empty: write 0.", ["Write 6.", "Tenths empty: 0.", "Write 4 and 9: 6.049."],
          "Frame: “The tenths place is empty, so I write 0.”", "Fill the chart first.", "Writing 6.49. Response: “Where does 0.04 go?”",
          tools=[PV("6.049")]),
    ],
    "youdo": [
        N("We find the word form of 0.7.", "★ 1 place after the point: tenths.", ["Find the last place: tenths.", "Circle 7 tenths."],
          "Read both choices aloud.", "Point to the tenths column.", "Circling hundredths. Response: “How many places after the point?”",
          tell="“Look at the last place. Say its name.”", tools=[PV("0.7", ["O", "t"])]),
        N("We write 0.25 in expanded form.", "★ 2 tenths and 5 hundredths: each digit has a value from its place.", ["2 tenths: 0.2.", "5 hundredths: 0.05."],
          "Frame: “0.25 = ___ + ___.”", "Use the chart.", "Writing 0.2 + 0.5. Response: “The 5 is in the hundredths.”",
          tell="“Write each digit's value. Use the chart.”", tools=[PV("0.25", ["O", "t", "h"])]),
        N("We write the number for 3 + 0.4 + 0.06.", "★ 3 ones, 4 tenths, 6 hundredths: each value goes in its place.", ["3 ones.", "4 tenths.", "6 hundredths: 3.46."],
          "Frame: “The number is ___.”", "Write each part in a chart.", "Writing 3.406. Response: “0.06 is 2 places after the point.”",
          tell="“Put each value in its own place.”", tools=[PV("3.46", ["O", "t", "h"])]),
        N("We write 0.637 in word form.", "★★ 3 places: thousandths.", ["Find the last place: thousandths.", "Write 637."],
          "Frame: “___ thousandths.”", "Point to the last column.", "Writing 637 hundredths.", tell="“Count the places after the point: 3, so thousandths.”",
          tools=[PV("0.637")]),
        N("We write 8.502 in expanded form.", "★★ There are 0 hundredths, so that part is worth 0: 8 + 0.5 + 0.002.", ["8 ones: 8.", "5 tenths: 0.5.", "0 hundredths: skip.", "2 thousandths: 0.002."],
          "Frame: “8.502 = 8 + ___ + ___.”", "Cover the 0 column.", "Writing 0.02. Response: “The 2 is in the thousandths.”",
          tell="“A 0 has no value to write. Look at where the 2 is.”", tools=[PV("8.502")]),
        N("We write nine and forty-two thousandths.", "★★ 42 thousandths is 0 tenths, 4 hundredths, 2 thousandths.", ["Write 9 and the point.", "42 thousandths: 3 places.", "Write 9.042."],
          "Underline “and” and “thousandths”.", "Give the chart with 4 columns.", "Writing 9.42. Response: “Thousandths needs 3 places.”",
          tell="“Thousandths: 3 places after the point. Look out for a 0.”", tools=[PV("9.042")]),
        N("We write 6.215 in expanded form with fractions, then in words.", "★★★ Each digit times its place value: 2 tenths is 2 × 1/10, because 1 tenth is 1/10 of 1 whole. The words name the last place: thousandths.",
          ["Read 6.215 in the chart.", "Tenths: 2 × 1/10. Hundredths: 1 × 1/100.", "Thousandths: 5 × 1/1000.", "Write: six and two hundred fifteen thousandths."],
          "Read 1/100 as “one hundredth”. Frame: “___ and ___ thousandths.” Give a word card for numbers to 999.", "Show 6.215 in the chart. Point to one column at a time.",
          "Writing 215 in one box, or “six point two one five”. Response: “One digit for each place. Say and at the point.”",
          tell="“Match each digit to its place. Then say it aloud before you write it.”", tools=[PV("6.215")]),
        N("We check Ali's number.", "★★★ 6 hundredths goes in the hundredths place, so tenths need a 0: 5.06.", ["Six hundredths is 0.06.", "Circle “Ali is wrong.”", "Write 5.06."],
          "Frame: “Ali is wrong because 5.6 is five and six tenths.”", "Forced choice: “Is 6 hundredths 0.6 or 0.06?”",
          "Agreeing with Ali. Response: “Read 5.6 aloud. What is the last place?”", tell="“Check the last place name.”", tools=[PV("5.06", ["O", "t", "h"])]),
    ],
    "exit": [
        N("We write 2.375 in expanded form with fractions.", "Each digit times its place value: 3 × 1/10, 7 × 1/100, 5 × 1/1000, because each place is 1/10 of the place to its left.",
          ["Tenths: 3.", "Hundredths: 7.", "Thousandths: 5."],
          "Read 1/10 as “one tenth”.", "Allow the chart.", "Writing 375 in one box. Note who ignores the places.",
          reveals="Writes a decimal to thousandths in expanded form with unit fractions."),
        N("We write 4.09 in words.", "The 0 holds the tenths place, so the last place is hundredths: four and nine hundredths.",
          ["Read 4. Say “and” at the point.", "The last place is hundredths.", "Write: four and nine hundredths."],
          "Read the number aloud once.", "Allow the chart and a word card.", "Writing “four and nine tenths”. Note who forgets the last place.",
          reveals="Reads a 0 as a place holder and names the last place."),
    ],
})

# ---------- CCSS test gap (G5 NBT test Q3): expanded form with multiplication and unit fractions, and word form (branch tgaps) ----------
from defs._tgaps import exit_swap
L["youdo"].insert(4, dict(stars=2, prompt="1. Write 7.462 in expanded form with fractions. 2. Write it in words.", svg=pv(C4, ["7", "4", "6", "2"]),
    work=frame('7 × 1') + frame(f'+ {BOX} × 1/10') + frame(f'+ {BOX} × 1/100') + frame(f'+ {BOX} × 1/1000') + frame(f'7 and {BOX} thousandths'),
    a="7 × 1 + 4 × 1/10 + 6 × 1/100 + 2 × 1/1000; seven and four hundred sixty-two thousandths",
    guide=_gd(intro="In this problem we write 7.462 as digits times place values. Then we write it in words.",
        point="★★ Each digit times its place value: 4 tenths is 4 × 1/10, the same as 0.4. The fraction names the place, "
              "and each place is 1/10 of the place to its left. In words, we say the last place: thousandths.",
        steps=["Read the chart: 7 ones, 4 tenths, 6 hundredths, 2 thousandths.", "Ones: 7 × 1.", "Tenths: 4 × 1/10.",
               "Hundredths: 6 × 1/100.", "Thousandths: 2 × 1/1000.", "Words: “seven and four hundred sixty-two thousandths.”"],
        tools=[PV("7.462")],
        tell="“Digit times place. The last place names the decimal part.”",
        ell="Read 1/10 as “one tenth”. Frame: “___ × 1/10 is ___ tenths.”",
        tier2="Show 7.462 in the chart. Point to each column and say “4 tenths is 4 × 1/10.”",
        watch="Writing 4 × 1/100 for the tenths. Response: “Which column is the 4 in? Tenths: 1/10.”")))
exit_swap(L, dict(wide=True, prompt="Write 5.093 in expanded form with fractions.", svg=pv(C4, ["5", "0", "9", "3"]),
    work=frame('5 × 1') + frame(f'+ {BOX} × 1/10') + frame(f'+ {BOX} × 1/100') + frame(f'+ {BOX} × 1/1000'), a="5 × 1 + 0 × 1/10 + 9 × 1/100 + 3 × 1/1000",
    guide=_gd(intro="In this problem we write 5.093 with fractions. The 0 holds the tenths place.",
        steps=["5 ones: 5 × 1.", "0 tenths: 0 × 1/10.", "9 hundredths: 9 × 1/100.", "3 thousandths: 3 × 1/1000."],
        tools=[PV("5.093")],
        point="Each digit times its place value. A 0 digit adds nothing.",
        reveals="9 and 3. Students who write 9 × 1/10 skipped the 0 place.",
        ell="Read 1/100 as “one hundredth”.", tier2="Read aloud; allow the chart.",
        watch="Writing 9 × 1/10. Note it for tomorrow.")), tell="“Find the place of each digit first.”")
# This sheet's exit ticket holds 1 problem: the test-format problem goes first (the other exit problem prints on Extra Practice).
L["exit"][0], L["exit"][1] = L["exit"][1], L["exit"][0]


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None, pt=None):
    """pt: the problem's own tools (pre-loaded), added in front of the note when the note has none."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if pt: d["_pt"] = pt
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            pt = s.pop("_pt", None)
            top = _gd_s(tools=pt) if pt and "gtools" not in str(g) else ""
            ng = type(g)(top + g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


P3 = lambda d: {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": d}
P2 = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
DGR = lambda n: {"k": "decimalgrid", "shaded": n}
B10 = "Use base 10 with the big cube as 1 whole: a flat is 1 tenth, a rod is 1 hundredth, a small cube is 1 thousandth."
_add_support(L, {
    "prereq": [
        _S(["Take a strip cut into 10 equal parts.", "Shade 7 parts: 7 tenths.", "Put 7 counters in the tenths column: 0.7."], ["Shade 7 columns of a hundred grid.", "Write 0.7 on a chart: 0 ones, 7 tenths."],
           "“7 tenths is 0 ones and 7 tenths: 0.7.”", [DGR(70), P2("0.7")]),
        _S(["Show 3.45 with counters: 3 ones, 4 tenths, 5 hundredths.", "Point to the 4: it is in the tenths column.", "Its value is 4 tenths: 0.4."], ["Draw the chart O | t | h.", "Write 3, 4, 5. Label the 4 as 0.4."],
           "“The column gives the value: 4 tenths.”", [P2("3.45")]),
        _S(["Shade 6 small squares on a hundred grid.", "That is 6 hundredths: 0.06.", "0.6 would be 6 whole columns."], ["Draw 0.06 and 0.6 on two grids.", "0.06 is much smaller."],
           "“Hundredths are the second place after the point.”", [DGR(6), DGR(60), P2("0.06")]),
    ],
    "ido": [
        _S([B10, "Show 0.456: 4 flats, 5 rods, 6 small cubes.", "Count it all in small cubes: 456 thousandths."], ["Chart O | t | h | th: 0, 4, 5, 6.", "Expanded: 0.4 + 0.05 + 0.006."],
           "“4 tenths, 5 hundredths, 6 thousandths: 456 thousandths.”", [P3("0.456")]),
        _S(["Show 3.27 with counters: 3 ones, 2 tenths, 7 hundredths.", "Read the ones, then the decimal part: 3 and 27 hundredths."], ["Shade 3 full grids and 27 squares of a 4th grid.", "3 + 0.2 + 0.07."],
           "“The ones, then ‘and’, then the decimal part.”", [P2("3.27"), DGR(27)]),
        _S([B10, "Show 5 big cubes, 3 flats and 8 small cubes.", "No rods: write 0 in the hundredths."], ["Chart O | t | h | th: 5, 3, 0, 8.", "Read 5.308."],
           "“No hundredths: we write 0 to hold the place.”", [P3("5.308")]),
    ],
    "wedo": [
        _S([B10, "Show 0.384: 3 flats, 8 rods, 4 small cubes.", "Count in small cubes: 384 thousandths."], ["Chart: 0, 3, 8, 4.", "Read the last place: thousandths."],
           "“The last digit is in the thousandths, so we say thousandths.”", [P3("0.384")]),
        _S(["Show 4.62 with counters: 4 ones, 6 tenths, 2 hundredths.", "Make a pile for each column."], ["Chart O | t | h: 4, 6, 2.", "4 + 0.6 + 0.02."],
           "“Each digit times its place value.”", [P2("4.62")]),
        _S(["Put 2 counters in the ones.", "Fifteen hundredths: 1 tenth and 5 hundredths.", "Read 2.15."], ["Shade 2 full grids and 15 squares.", "Write 2.15."],
           "“‘and’ is the decimal point.”", [P2("2.15"), DGR(15)]),
        _S([B10, "Show 6 big cubes, 4 rods, 9 small cubes.", "No flats: write 0 in the tenths."], ["Chart O | t | h | th: 6, 0, 4, 9.", "Read 6.049."],
           "“No tenths: 0 holds the place.”", [P3("6.049")]),
    ],
    "youdo": [
        _S(["Shade 7 columns of a hundred grid.", "7 columns are 7 tenths."], ["Chart: 7 in the tenths.", "Tenths, not hundredths."], "“The first place after the point is tenths.”", [DGR(70), P2("0.7")]),
        _S(["Show 0.25 with counters: 2 tenths, 5 hundredths.", "Split them into 2 piles: 0.2 and 0.05."], ["Shade 25 squares: 2 columns and 5 squares.", "0.2 + 0.05."],
           "“2 tenths and 5 hundredths.”", [P2("0.25"), DGR(25)]),
        _S(["Put 3 ones, 4 tenths, 6 hundredths on the chart.", "Read the number: 3.46."], ["Chart O | t | h: 3, 4, 6."], "“Each part goes in its column.”", [P2("3.46")]),
        _S([B10, "Show 0.637: 6 flats, 3 rods, 7 small cubes.", "Count in small cubes: 637 thousandths."], ["Chart: 0, 6, 3, 7."], "“Read the number, then the last place: thousandths.”", [P3("0.637")]),
        _S([B10, "Show 7.462: 7 cubes, 4 flats, 6 rods, 2 small cubes.", "Each pile is digit × place value."], ["Chart O | t | h | th: 7, 4, 6, 2.", "7 × 1 + 4 × 1/10 + 6 × 1/100 + 2 × 1/1000."],
           "“Each digit times the value of its place.”", [P3("7.462")]),
        _S([B10, "Show 8.502: 8 cubes, 5 flats, 2 small cubes.", "No rods: 0 hundredths."], ["Chart: 8, 5, 0, 2.", "8 + 0.5 + 0.002."], "“We skip the 0 in the expanded form.”", [P3("8.502")]),
        _S(["Put 9 counters in the ones.", "Forty-two thousandths: 0 tenths, 4 hundredths, 2 thousandths.", "Read 9.042."], ["Chart O | t | h | th: 9, 0, 4, 2."], "“42 thousandths needs 3 places: 0.042.”", [P3("9.042")]),
        _S(["Show 4.09: 4 ones, 0 tenths, 9 hundredths.", "Read: four and nine hundredths."], ["Shade 4 full grids and 9 squares.", "The last digit is hundredths."], "“The 0 holds the tenths place.”",
           [P2("4.09"), DGR(9)], pt=[P2("4.09"), DGR(9)]),
        _S([B10, "Show 6.215: 6 cubes, 2 flats, 1 rod, 5 small cubes."], ["Chart: 6, 2, 1, 5.", "6 × 1 + 2 × 1/10 + 1 × 1/100 + 5 × 1/1000."], "“Each digit times its place value.”", [P3("6.215")]),
        _S(["Show 5.6 and 5.06 on two charts.", "5.6 has 6 tenths. 5.06 has 6 hundredths.", "Six hundredths: 5.06."], ["Shade 60 squares and 6 squares on two grids.", "They are very different."],
           "“Hundredths need 2 places: 0 tenths, then 6.”", [P2("5.06"), P2("5.60")]),
    ],
    "exit": [
        _S([B10, "Show 5.093: 5 cubes, 9 rods, 3 small cubes.", "No flats: 0 tenths."], ["Chart: 5, 0, 9, 3."], "“Each digit times its place value.”", [P3("5.093")]),
        _S([B10, "Show 2.375: 2 cubes, 3 flats, 7 rods, 5 small cubes."], ["Chart: 2, 3, 7, 5."], "“Each digit times its place value.”", [P3("2.375")], pt=[P3("2.375")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 8.", steps=["Think 7 × 10 = 70.", "Take away 2 sevens: 14.", "70 − 14 = 56."],
        point="8 groups of 7 is 2 groups less than 10 groups of 7.", ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart: column 8, row 7.",
        watch="Writing 54 or 63. Response: “5 sevens is 35, 3 sevens is 21: 56.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8}],
        support=_S(["Make 7 rows of 8 counters.", "Count 5 rows (40) and 2 rows (16): 56."], ["Draw an array 7 by 8.", "Split it into 5 rows and 2 rows."], "“7 × 8 is 7 equal rows of 8.”",
                   [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}])),
    _gd(intro="In this box we write the shaded fraction.", steps=["Count all the equal parts: 8.", "Count the shaded parts: 3.", "Write 3/8."],
        point="The denominator counts the equal parts; the numerator counts the shaded parts.", ell="Frame: “___ out of 8 parts are shaded.”", tier2="Touch and count each part.",
        watch="Writing 3/5 (shaded over not shaded). Response: “Count all the parts for the denominator.”", tools=[{"k": "fractionbar", "den": 8, "shaded": 3}],
        support=_S(["Fold a strip into 8 equal parts.", "Color 3.", "3 of 8 parts: 3/8."], ["Draw a bar of 8, shade 3."], "“All parts below, shaded parts on top.”", [{"k": "fractionbar", "den": 8, "shaded": 3}])),
    _gd(intro="In this box we add 4,325 and 1,248.", steps=["Ones: 5 + 8 = 13: write 3, exchange 1 ten.", "Tens: 2 + 4 + 1 = 7.", "Hundreds: 3 + 2 = 5. Thousands: 4 + 1 = 5.", "Write 5,573."],
        point="We add each place; 10 ones make 1 ten, so we exchange.", ell="Frame: “4,325 plus 1,248 is ___.”", tier2="Place value counters for both numbers.",
        watch="Writing 5,563 (no exchange). Response: “13 ones: exchange 10 for 1 ten.”", tools=[{"k": "column", "op": "+", "a": "4,325", "b": "1,248"}],
        support=_S(["Show 4,325 and 1,248 with place value counters.", "Join each column.", "Exchange 10 ones for 1 ten."], ["Bar model: parts 4,325 and 1,248, whole ?.", "Number line: 4,325 + 1,000 + 248."],
                   "“10 ones make 1 ten.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5573}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4325, 1248], "answer": 5573}])),
    _gd(intro="In this box we find the area of the rectangle.", steps=["Area = length × width.", "Multiply the 2 side lengths.", "Write 24 cm²."],
        point="Area counts the squares that cover the shape: rows × columns.", ell="Frame: “The area is ___ square centimeters.”", tier2="Grid paper: draw it and count.",
        watch="Adding the sides (perimeter). Response: “Area is the squares inside.”", tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
        support=_S(["Cover the rectangle with square tiles.", "Count the tiles: 24."], ["Draw it on grid paper.", "Count the rows of squares."], "“Area is how many squares cover the shape.”",
                   [{"k": "grid", "cols": 6, "rows": 4}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart thousandgrid decimalgrid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8", "show": "?", "answer": "3/8"}]}],
        [{"k": "column", "op": "+", "a": "4,325", "b": "1,248"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5573}, {"k": "base10", "a": 4325, "b": 1248, "op": "+"}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 4}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "0.7", "cols": ["O", "t"]}, {"k": "thousandgrid", "shaded": 700}, {"k": "decimalgrid", "shaded": 70}],
        [{"k": "pvchart", "digits": "3.45", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 3.4, "to": 3.5, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [3.45]}, {"k": "base10", "a": "3.45", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "0.06", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 60}, {"k": "decimalgrid", "shaded": 6}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": "0.456", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 456}, {"k": "numberline", "from": 0.45, "to": 0.46, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.456]}],
        [{"k": "pvchart", "digits": "3.27", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 270}, {"k": "decimalgrid", "shaded": 27}],
        [{"k": "pvchart", "digits": "5.308", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "open": True, "from": 5, "to": 5.3, "jumps": [[5, 5.3, "+0.3"]]}, {"k": "base10", "a": "5", "b": "0.3", "op": "+", "whole": "flat"}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": "0.384", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 384}, {"k": "numberline", "from": 0.38, "to": 0.39, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.384]}],
        [{"k": "pvchart", "digits": "4.62", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [4.62]}, {"k": "base10", "a": "4.62", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "2.15", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 150}, {"k": "decimalgrid", "shaded": 15}],
        [{"k": "pvchart", "digits": "6.049", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "open": True, "from": 6, "to": 6.04, "jumps": [[6, 6.04, "+0.04"]]}, {"k": "base10", "a": "6", "b": "0.04", "op": "+", "whole": "flat"}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": "0.7", "cols": ["O", "t"]}, {"k": "thousandgrid", "shaded": 700}, {"k": "decimalgrid", "shaded": 70}],
        [{"k": "pvchart", "digits": "0.25", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 250}, {"k": "decimalgrid", "shaded": 25}],
        [{"k": "pvchart", "digits": "3.46", "cols": ["O", "t", "h"]}, {"k": "numberline", "open": True, "from": 3, "to": 3.4, "jumps": [[3, 3.4, "+0.4"]]}, {"k": "base10", "a": "3", "b": "0.4", "op": "+", "whole": "flat"}],
        [{"k": "pvchart", "digits": "0.637", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 637}, {"k": "numberline", "from": 0.63, "to": 0.64, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.637]}],
        [{"k": "pvchart", "digits": "7.462", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 7.46, "to": 7.47, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [7.462]}, {"k": "base10", "a": "7.462", "op": "show", "whole": "cube"}],
        [{"k": "pvchart", "digits": "8.502", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 8.5, "to": 8.51, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [8.502]}, {"k": "base10", "a": "8.502", "op": "show", "whole": "cube"}],
        [{"k": "pvchart", "digits": "9.042", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 9.04, "to": 9.05, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [9.042]}, {"k": "base10", "a": "9.042", "op": "show", "whole": "cube"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.09"}, {"k": "thousandgrid", "shaded": 90}, {"k": "decimalgrid", "shaded": 9}],
        [{"k": "pvchart", "digits": "6.215", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 6.21, "to": 6.22, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [6.215]}, {"k": "base10", "a": "6.215", "op": "show", "whole": "cube"}],
        [{"k": "pvchart", "digits": "5.06", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 5.0, "to": 5.1, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [5.06]}, {"k": "base10", "a": "5.06", "op": "show", "whole": "flat"}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "5.093", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 5.09, "to": 5.1, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [5.093]}, {"k": "base10", "a": "5.093", "op": "show", "whole": "cube"}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.375"}, {"k": "numberline", "from": 2.37, "to": 2.38, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [2.375]}, {"k": "base10", "a": "2.375", "op": "show", "whole": "cube"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5573}, {"k": "numberline", "open": True, "from": 4325, "to": 5573, "jumps": [[4325, 5573, "+1,248"]]}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}, {"k": "decimalgrid", "shaded": 70}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.45"}, {"k": "numberline", "from": 3.4, "to": 3.5, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [3.45]}),
        ({"k": "decimalgrid", "shaded": 6}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.06"}),
    ],
    "ido": [
        ({"k": "base10", "a": "0.456", "op": "show", "whole": "cube"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.456"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.27"}, {"k": "decimalgrid", "shaded": 27}),
        ({"k": "base10", "a": "5", "b": "0.3", "op": "+", "whole": "flat"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "5.308"}),
    ],
    "wedo": [
        ({"k": "base10", "a": "0.384", "op": "show", "whole": "cube"}, {"k": "thousandgrid", "shaded": 384}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.62"}, {"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [4.62]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.15"}, {"k": "decimalgrid", "shaded": 15}),
        ({"k": "base10", "a": "6", "b": "0.04", "op": "+", "whole": "flat"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "6.049"}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}, {"k": "decimalgrid", "shaded": 25}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.46"}, {"k": "numberline", "open": True, "from": 3, "to": 3.4, "jumps": [[3, 3.4, "+0.4"]]}),
        ({"k": "base10", "a": "0.637", "op": "show", "whole": "cube"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.637"}),
        ({"k": "base10", "a": "7.462", "op": "show", "whole": "cube"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "7.462"}),
        ({"k": "base10", "a": "8.502", "op": "show", "whole": "cube"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "8.502"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "9.042"}, {"k": "numberline", "from": 9.04, "to": 9.05, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [9.042]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.09"}, {"k": "decimalgrid", "shaded": 9}),
        ({"k": "base10", "a": "6.215", "op": "show", "whole": "cube"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "6.215"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.06"}, {"k": "numberline", "from": 5.0, "to": 5.1, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [5.06]}),
    ],
    "exit": [
        ({"k": "base10", "a": "5.093", "op": "show", "whole": "cube"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "5.093"}),
        ({"k": "base10", "a": "2.375", "op": "show", "whole": "cube"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.375"}),
    ],
})
