"""Grade 5 · Solve problems with multiplication (G5 W03).
Sources: WRM Year 6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 8 teaching slides,
worksheet, answers and its Guide D teaching guide (Curriculum Hub). Choose a quick way to multiply instead of long
multiplication: split the multiplier (342 × 12 = 342 × 10 + 342 × 2), adjust (63 × 99 = 6,300 − 63), multiply by 10 and
halve for × 5 (628 × 5 = 6,280 ÷ 2), or use factors (16 × 6 = 8 × 12). Pictures: break apart bars with "× 10" and "× 2" over
the parts, and an area bar for × 99 (× 100, then take 1 group away). Simplified for Grade 5 (SPED / ELL). Test formats
practised: 4-option multiple choice, True / False rows, 2-step money and word problems with their own working grid,
"Explain why". Money in QR. Year build yb76."""
from defs._yb76_g5 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, pbar,
                           MUL_T, MC_T, PV_T, GRID_T)
from defs._yb48 import nc


def ADJ(n, m):
    """the whole bar is n × 100 (bracket on top); the blue part is n × 99 (bracket under it); the red part is the 1 group
    to take away."""
    x0, y0, w, h, sw = 60, 62, 440, 90, 60
    xs = x0 + w - sw
    F_ = 'font-family="Andika, sans-serif" font-weight="700" text-anchor="middle"'
    T_ = lambda x, y, t, fs, c="#222": f'<text x="{x}" y="{y}" {F_} font-size="{fs}" fill="{c}">{t}</text>'
    br = lambda a, b, y, d: f'<path d="M{a} {y} v{d} H{b} v{-d}" fill="none" stroke="#222" stroke-width="2.6"/>'
    b = (f'<rect x="{x0}" y="{y0}" width="{w - sw}" height="{h}" fill="#9fcbe8" stroke="#222" stroke-width="2.5"/>'
         f'<rect x="{xs}" y="{y0}" width="{sw}" height="{h}" fill="#f6c9c3" stroke="#C0392B" stroke-width="2.5" stroke-dasharray="6 4"/>'
         f'<line x1="{xs}" y1="{y0 + h}" x2="{xs + sw}" y2="{y0}" stroke="#C0392B" stroke-width="3"/>')
    b += T_(x0 - 28, y0 + h / 2 + 10, n, 28) + br(x0, x0 + w, y0 - 10, -10) + T_(x0 + w / 2, y0 - 30, f"{n} × 100", 30)
    b += br(x0, xs - 4, y0 + h + 10, 10) + T_((x0 + xs) / 2, y0 + h + 50, f"{n} × {m}", 30)
    b += T_(xs + sw / 2, y0 + h + 50, f"− {n}", 30, "#C0392B")
    return nc(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 530 214" width="530" height="214">{b}</svg>')


WARM4 = [
    calc("7 × 6 =", "42", "Multiply", "fluency"),
    calc("4,508 + 2,795 =", "7,303", "Add", "last month"),
    Wm(wq("Round 3,748,215 to the nearest 100,000.", None, "{B}"), "3,700,000", "Round 3,748,215 to the nearest 100,000.",
       "Place value", "last week"),
    Wm(wq("Write &lt;, &gt; or =.", None, "0.7 {B} 0.65"), "&gt;", "0.7 ___ 0.65", "Decimals", "last term"),
]

L = dict(
    id="G5_Solve_problems_with_multiplication", warm_h=30, check_h=46,
    tools=["column", "multchart", "pvchart", "grid"],
    grade="Grade 5",
    title="Solve problems with multiplication",
    ican="I can choose a quick way to multiply and solve word problems.",
    ccss="5.NBT.B.5, 4.OA.A.3",
    wrm="WRM Year 6 · Autumn Block 2 · Step 8",
    prereq=[
        calc("34 × 10 =", "340", "Multiply by 10", "check"),
        calc("6 × 100 =", "600", "Multiply by 100", "check"),
        dict(q=big("28 = 4 × {B}"), a="7", slide="28 = 4 × ___"),
    ],
    intro=dict(
        vocab=[("efficient", "quick, with fewer steps"), ("adjust", "change a little: × 100, then take 1 group away"),
               ("factor pair", "2 numbers that multiply to make a number: 4 × 7 = 28")],
        svg=pbar(342, [("× 10", 10, "3,420"), ("× 2", 2, "684")], total="342 × 12 = 3,420 + 684 = 4,104"),
        rule="Look at the numbers first. Split, adjust, × 10 then halve, or use factors. Pick the quickest way.",
        stem="I can multiply by ___ and then add (or subtract) ___. ___ = ___ × ___, so I multiply by ___, then by ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find 342 × 12. Split 12 into 10 and 2.", svg=pbar(342, [("× 10", 10, None), ("× 2", 2, None)]),
             work=frs("342 × 10 = {B}", "342 × 2 = {B}", "{B} + {B} = {B}"), a="3,420; 684; 4,104",
             notes="12 = 10 + 2. 342 × 10 = 3,420. 342 × 2 = 684. Add: 4,104."),
        dict(wide=True, prompt="Find 63 × 99. Use 63 × 100, then adjust.", svg=ADJ(63, 99), work=frs("63 × 100 = {B}", "{B} − 63 = {B}"),
             a="6,300; 6,300 − 63 = 6,237", notes="99 is 1 less than 100. 63 × 100 = 6,300 is 1 group of 63 too many. Take away 63: 6,237."),
        dict(prompt="Find 628 × 5. Multiply by 10, then halve.", work=frs("628 × 10 = {B}", "{B} ÷ 2 = {B}"),
             a="6,280; 6,280 ÷ 2 = 3,140", notes="5 is half of 10. 628 × 10 = 6,280. Half of 6,280 is 3,140."),
    ],
    wedo=[
        dict(prompt="Use factors. Complete.", work=frs("16 × 6 = 8 × 2 × 6", "16 × 6 = 8 × {B}", "16 × 6 = {B}"), a="12; 96"),
        dict(prompt="19 children go on a trip. A ticket costs QR 24. Find the total cost. Use 24 × 20, then adjust.",
             work=frs("24 × 20 = QR {B}", "QR {B} − QR 24 = QR {B}"), a="QR 480; QR 480 − QR 24 = QR 456", multistep=True),
        dict(prompt="Circle True or False.", work=tf_rows("64 × 5 = 640 ÷ 2", "6 × 24 = 12 × 12", "45 × 99 = 4,500 − 99"),
             a="True; True; False (45 × 99 = 4,500 − 45)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 514 × 21. Use the bar model.", svg=pbar(514, [("× 10", 10, None), ("× 10", 10, None), ("× 1", 1, None)]),
             work=frs("514 × 10 = {B}", "{B} + {B} + 514 = {B}"), a="5,140; 5,140 + 5,140 + 514 = 10,794"),
        dict(stars=1, prompt="Find 86 × 5. Multiply by 10, then halve.", work=frs("86 × 10 = {B}", "{B} ÷ 2 = {B}"), a="860; 430"),
        dict(stars=1, prompt="Find the answer.", work=big("126 × 5 ="), calc=True, a="630"),
        dict(stars=2, prompt="Use factors. Complete.", work=frs("36 × 4 = 12 × {B}", "36 × 4 = {B}"), a="12; 144"),
        dict(stars=2, prompt="Which is the same as 37 × 99? Circle.", work=mc(["3,700 − 99", "3,700 − 37", "3,700 + 37", "37 + 99"]),
             a="b) 3,700 − 37 (= 3,663)"),
        dict(stars=2, prompt="A bus has 44 seats. There are 6 buses. How many seats in all?", work=fr("{B} seats"),
             a="264 seats (44 × 6 = 44 × 2 × 3 = 88 × 3 = 264)", multistep=True),
        dict(stars=3, prompt="A laptop costs QR 1,999. A school buys 3 laptops. Find the total cost.", work=frs("QR 2,000 × 3 = QR {B}", "Total: QR {B}"),
             a="QR 6,000; QR 6,000 − QR 3 = QR 5,997", multistep=True),
        dict(stars=3, prompt="Explain why 32 × 25 = 8 × 100.", work=frs("32 = 8 × {B}", "{B} × 25 = 100", "32 × 25 = {B}"),
             a="4; 4; 800. 32 = 8 × 4 and 4 × 25 = 100, so 32 × 25 = 8 × 100 = 800.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 53 × 99. Use 53 × 100, then adjust.", svg=ADJ(53, 99), work=frs("53 × 100 = {B}", "{B} − 53 = {B}"), a="5,300; 5,247"),
        dict(wide=True, prompt="A machine packs 1,010 boxes in 1 day. There are 32 machines. How many boxes in 1 day?",
             svg=pbar(32, [("× 1,000", 6, None), ("× 10", 1.4, None)]), work=fr("{B} boxes"), a="32,320 boxes", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will choose a quick way to multiply. Then we solve word problems."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, grid paper for box 2, a place value chart for box 3 and a decimal grid for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 8 · Solve problems with multiplication"
L["guide_url"] = "https://drive.google.com/file/d/18c6fgXxYT-KDYME0wtn2kmMbsrxNs4Oh/view"
L["guide"] = guide(
    one="Many multiplications are quicker than long multiplication: split, adjust (× 99 = × 100 − 1 group), × 10 then halve (× 5), or use factors: “I can multiply by ___ and then subtract ___.”",
    dnm="when we adjust × 99 we take away 1 GROUP (63), not 1: 6,300 − 63. Look at the numbers before choosing.",
    model="A partition bar with “× 10” and “× 2” over the parts, and an area bar for × 99 with the extra group crossed out.",
    avoid="One “best” method for every problem; “add a zero” (say “× 10 makes each digit 10 times bigger”); division problems (later).",
    strands=["multiply (fluency)", "add (last month)", "place value (last week)", "decimals (last term)"],
    checks=["34 × 10 = 340.", "6 × 100 = 600.", "28 = 4 × 7."],
    gate="if × 10 and × 100 are not secure, practice them on a place value chart first.",
    vocab=[("efficient", "quick, with fewer steps"), ("adjust", "× 100, then take 1 group away"), ("factor pair", "2 numbers that multiply to make a number")],
    words=["“Look at the numbers. Is one close to 10 or 100?”", "“99 is 1 less than 100, so take away 1 group.”", "“5 is half of 10, so × 10, then halve.”"],
    routine="Look at the numbers, choose a way, say the way, work it, check with an estimate.",
    route=["342 × 12: split 12 into 10 and 2.", "63 × 99: × 100, then take away 63.", "628 × 5: × 10, then halve.",
           "We Do: factors (16 × 6 = 8 × 12), the train tickets, True or False."],
    ido_watch=["<b>6,300 − 1:</b> “We have 1 group of 63 too many. Take away 63.”", "<b>Forgets to add the 2 parts:</b> “Point to both parts of the bar.”"],
    talk="Partner A says the quick way, partner B works it; swap. Compare: “Which way was quicker? Why?”",
    wedo_watch=["<b>Takes away 1, not 24:</b> “19 tickets is 20 tickets minus 1 TICKET: QR 24.”", "<b>Circles True for 4,500 − 99:</b> “How many groups of 45 are too many?”"],
    stuck="Draw the bar: write the parts over it and find each part first.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and multiplication charts on the tables.",
    skip="Protect: split, adjust and × 5 (★). Leave the laptop problem and Explain until the ways are secure.",
    exits=["53 × 99 = 5,300 − 53 = 5,247. Shows: adjusts by 1 group.", "1,010 × 32 = 32,000 + 320 = 32,320. Shows: splits a number to multiply."],
    show="“Is 45 × 99 = 4,500 − 99?” (No: we take away 1 group of 45: 4,455.)",
    stems="“I can multiply by ___ and then subtract ___.” “___ = ___ × ___, so I multiply by ___, then by ___.” “The quicker way is ___ because ___.”",
    support="Grid paper (8 mm), a multiplication chart, a place value chart, bar model cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: efficient, adjust, factor pair.",
                      point="12 is 10 and 2, so 342 × 12 is 342 × 10 plus 342 × 2. The bar shows both parts: the whole is the sum of the parts.",
                      ell="Point to each part of the bar and say “× 10”, “× 2”. Students echo. Gesture “adjust”: a small twist of the hand.",
                      student="“I can multiply by 10 and by 2, then add.” Rehearse: choral, partner, on your own.",
                      tier2="Use place value counters for 342 × 10. Write each part under the bar before adding.",
                      watch="Students who multiply 342 × 1 for the “1” in 12. Response: “The 1 is 1 ten: 342 × 10.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 10.", "× 10 makes each digit 10 times bigger: 34 becomes 340.", ["Each digit moves 1 place left.", "0 holds the ones."],
          "Frame: “34 × 10 = ___.”", "Place value chart: move the counters 1 place.", "Writing 304. Response: “Each digit moves 1 place.”",
          stuck="Gate: if × 10 is not secure, practice on the chart first.", tools=[PV_T(340, ["H", "T", "O"])]),
        N("In this problem we multiply by 100.", "× 100 makes each digit 100 times bigger: 6 becomes 600.", ["Each digit moves 2 places left."],
          "Frame: “6 × 100 = ___.”", "Place value chart.", "Writing 60. Response: “× 100: 2 places.”", tools=[PV_T(600, ["H", "T", "O"])]),
        N("In this problem we find a factor pair.", "4 × 7 = 28, so 4 and 7 are a factor pair of 28.", ["Count in 4s to 28.", "7 jumps."],
          "Frame: “4 × ___ = 28.”", "Multiplication chart: read down the 4 column.", "Writing 6. Response: “4 × 6 = 24.”", tools=[MC_T(4)]),
    ],
    "ido": [
        N("In this problem we split 12 into 10 and 2.", "342 × 12 = 342 × 10 + 342 × 2 = 3,420 + 684 = 4,104: the bar is the 2 parts together.",
          ["12 = 10 + 2.", "342 × 10 = 3,420.", "342 × 2 = 684.", "Add: 4,104."], "Point to each part: “× 10”, “× 2”.",
          "Write each part under the bar.", "Forgetting to add. Response: “The whole bar is both parts.”", say="“What is 12 made of?”",
          tools=[MUL_T(342, 12)]),
        N("In this problem we adjust.", "63 × 99 is 1 group of 63 less than 63 × 100, so 6,300 − 63 = 6,237.",
          ["99 is 1 less than 100.", "63 × 100 = 6,300.", "Take away 1 group: 63.", "6,237."], "Frame: “99 is 1 less than 100.”",
          "Point to the crossed part of the bar.", "Writing 6,299. Response: “1 group of 63 too many.”", say="“How many 63s too many?”",
          tools=[MUL_T(63, 99)]),
        N("In this problem we multiply by 10, then halve.", "5 is half of 10, so 628 × 5 is half of 628 × 10: 6,280 ÷ 2 = 3,140.",
          ["628 × 10 = 6,280.", "Half of 6,280 = 3,140."], "Frame: “5 is half of 10.”", "Halve in parts: 6,000 and 280.",
          "Halving 628 instead. Response: “× 10 first.”", tools=[MUL_T(628, 5)]),
    ],
    "wedo": [
        N("In this problem we use factors.", "16 = 8 × 2, so 16 × 6 = 8 × 2 × 6 = 8 × 12 = 96.", ["16 = 8 × 2.", "2 × 6 = 12.", "8 × 12 = 96."],
          "Partners say: “16 is 8 × 2.”", "Multiplication chart.", "Writing 8 × 6. Response: “Where did the 2 go?”", tools=[MC_T(8)]),
        N("In this problem we adjust with money.", "19 tickets = 20 tickets − 1 ticket: QR 480 − QR 24 = QR 456.",
          ["24 × 20 = 480.", "1 ticket too many: − 24.", "QR 456."], "Pre-teach “ticket”, “total cost”. Frame: “The total cost is QR ___.”",
          "Bar of 20 tickets with 1 crossed out.", "QR 479. Response: “We take away 1 ticket: QR 24.”", tools=[MUL_T(24, 19)]),
        N("In this problem we check 3 statements.", "× 5 = × 10 then halve: true. 6 × 24 = 6 × 2 × 12 = 12 × 12: true. 45 × 99 = 4,500 − 45: so the last is false.",
          ["Check each way.", "Circle True or False."], "Frame: “It is ___ because ___.”", "Work each one on grid paper.",
          "Circling True for the last. Response: “Take away 1 group of 45.”", tools=[MUL_T(45, 99)]),
    ],
    "youdo": [
        N("In this problem we split 21.", "21 = 10 + 10 + 1: 5,140 + 5,140 + 514 = 10,794.", ["514 × 10 = 5,140.", "Twice: 10,280.", "Add 514: 10,794."],
          "Frame: “21 = 10 + 10 + 1.”", "Label each part of the bar.", "Forgetting the × 1 part. Response: “Count the parts: 3.”",
          tell="“Find each part, then add.”", tools=[MUL_T(514, 21)]),
        N("In this problem we use × 10, then halve.", "86 × 10 = 860; half is 430. So 86 × 5 = 430.", ["86 × 10 = 860.", "860 ÷ 2 = 430."],
          "Frame: “Half of ___ is ___.”", "Counters to halve.", "Writing 860. Response: “Now halve it.”", tell="“2 steps: × 10, then halve.”",
          tools=[MUL_T(86, 5)]),
        N("In this problem we choose a way.", "126 × 10 = 1,260; half is 630.", ["× 10: 1,260.", "Halve: 630."], "Frame: “126 × 5 = ___.”",
          "Grid paper.", "Writing 6,300. Response: “× 5 is half of × 10.”", tell="“× 5: × 10, then halve.”", tools=[MUL_T(126, 5)]),
        N("In this problem we use factors.", "36 = 12 × 3, so 36 × 4 = 12 × 3 × 4 = 12 × 12 = 144.", ["36 = 12 × 3.", "3 × 4 = 12.", "12 × 12 = 144."],
          "Frame: “36 = 12 × ___.”", "Multiplication chart.", "Writing 12 × 4. Response: “Where did the 3 go?”", tell="“Split 36 into 12 × 3.”",
          tools=[MC_T(12)]),
        N("In this problem we pick the same value.", "37 × 99 = 37 × 100 − 37 = 3,700 − 37.", ["37 × 100 = 3,700.", "Take away 1 group: 37.", "Circle b)."],
          "Frame: “Take away 1 group of ___.”", "The area bar for × 99.", "Circling a). Response: “1 group of 37, not 99.”", tell="“How many 37s too many?”",
          tools=[MUL_T(37, 99)]),
        N("In this problem we find the seats.", "44 × 6 = 44 × 2 × 3 = 88 × 3 = 264.", ["6 = 2 × 3.", "44 × 2 = 88.", "88 × 3 = 264."],
          "Pre-teach “seats”. Frame: “There are ___ seats.”", "Bar of 6 buses of 44.", "Adding 44 + 6. Response: “6 buses with 44 each: multiply.”",
          tell="“Equal groups: multiply.”", tools=[MUL_T(44, 6)]),
        N("In this problem we adjust money.", "QR 1,999 is QR 1 less than QR 2,000. 3 laptops: QR 6,000 − QR 3 = QR 5,997.",
          ["QR 2,000 × 3 = QR 6,000.", "1 riyal too many each: 3 riyals.", "QR 5,997."], "Pre-teach “laptop”. Frame: “The total is QR ___.”",
          "3 bars of QR 2,000, each with QR 1 crossed out.", "QR 5,999. Response: “Too many by QR 1 for each laptop.”",
          tell="“Round to QR 2,000, then adjust.”", reveals="Adjusts with money. Skip if overloaded.", tools=[MUL_T(1999, 3)]),
        N("In this problem we explain with factors.", "32 = 8 × 4 and 4 × 25 = 100, so 32 × 25 = 8 × 100 = 800.", ["32 = 8 × 4.", "4 × 25 = 100.", "8 × 100 = 800."],
          "Frame: “It is the same because ___.”", "4 groups of 25 counters make 100.", "Saying “32 is not 8.” Response: “32 is 8 groups of 4.”",
          tell="“Find 4 × 25 first.”", reveals="Explains factor strategies. Skip if overloaded.", tools=[MC_T(8)]),
    ],
    "exit": [
        N("In this problem we adjust.", "53 × 100 = 5,300; − 53 = 5,247.", ["× 100.", "Take away 1 group."], "Read the question aloud.",
          "Read aloud; no prompting.", "5,299. Note it.", reveals="Adjusts by 1 group."),
        N("In this problem we split a number.", "1,010 = 1,000 + 10: 32,000 + 320 = 32,320.", ["32 × 1,000.", "32 × 10.", "Add."],
          "Read the question aloud.", "Read aloud.", "3,232. Note it.", reveals="Splits a number to multiply."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

COLX = lambda a, b: {"k": "column", "op": "x", "a": a, "b": b}
def _split(n, parts, ans, how):
    return SC([f"Build {n} with base-10 pieces.", f"Make {how}.", f"Join them: {ans}."],
              [f"Bar model: {n} × " + " + ".join(str(p) for p in parts) + ".", f"Area model: one part for each piece, then add: {ans}."],
              "“We split the multiplier into friendly numbers. Every group is still counted once.”",
              [COLX(n, sum(parts)), {"k": "barmodel", "mode": "equal", "groups": sum(parts), "each": n, "total": "?"}])
def _adj(n, m, ans):
    return SC([f"Think of {m + 1} groups of {n}: {n * (m + 1):,} (place value counters, each digit moved).", f"We want {m} groups: take 1 group of {n} away: {ans}."],
              [f"Bar of {n} × {m + 1} with the last group crossed out.", f"{n * (m + 1):,} − {n} = {ans}."], f"“{m} is 1 less than {m + 1}, so 1 group of {n} is too many.”",
              [COLX(n, m), {"k": "barmodel", "mode": "equal", "groups": m, "each": n, "total": "?"}])
def _half(n):
    return SC([f"Build {n} × 10 = {n * 10:,} with place value counters (each digit 1 place left).", f"Share the counters into 2 equal groups: {n * 5:,}."],
              [f"Bar of {n} × 10 split in half: each half is {n} × 5.", f"{n * 10:,} ÷ 2 = {n * 5:,}."], "“5 is half of 10, so × 5 is half of × 10.”",
              [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": n * 10}, COLX(n, 5)])
def _fac(a, b, f1, f2, ans):
    return SC([f"Make {a} × {b} as an array of cubes.", f"Cut and move it: {a} = {f1} × {f2}, so it is {f1} groups of {f2 * b}.", f"Count: {ans}."],
              [f"Array {a} by {b}; regroup to {f1} by {f2 * b}.", f"{f1} × {f2 * b} = {ans}."], "“Factors let us change the order. The total stays the same.”",
              [{"k": "array", "rows": f1, "cols": f2 * b, "showTotal": True}, COLX(a, b)])
_support(L, {
    "prereq": [SC(["Build 34 with 3 tens and 4 ones. Make every piece 10 times bigger: 3 hundreds, 4 tens."], ["Place value chart: 34 → 340."], "“× 10: each digit moves 1 place to a bigger value.”",
                                            [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 340}]),
               SC(["6 ones become 6 hundreds: 600."], ["Place value chart: 6 → 600."], "“× 100: 2 places bigger.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 600}]),
               SC(["Take 28 counters. Make 4 rows: 7 in each."], ["Array 4 by 7."], "“4 and 7 are a factor pair of 28.”", [{"k": "array", "rows": 4, "cols": 7, "showTotal": True}])],
    "ido": [_split(342, [10, 2], "4,104", "10 groups of 342 (3,420) and 2 groups (684)"), _adj(63, 99, "6,237"), _half(628)],
    "wedo": [_fac(16, 6, 8, 2, 96), _adj(24, 19, "QR 456"),
             SC(["Check each with cubes or the column tool: 64 × 5 = 320 and 640 ÷ 2 = 320.", "6 × 24: regroup the array to 12 × 12 = 144.", "45 × 99: 4,500 − 45 = 4,455, not 4,500 − 99."],
                ["Draw the 3 bar models side by side."], "“Test each one: is it the same amount?”", [COLX(64, 5), {"k": "array", "rows": 12, "cols": 12, "showTotal": True}, COLX(45, 99)])],
    "youdo": [_split(514, [10, 10, 1], "10,794", "10 groups, 10 groups and 1 group of 514"), _half(86), _half(126), _fac(36, 4, 12, 3, 144), _adj(37, 99, "3,663"),
              SC(["Make 6 groups of 44 with base-10: double 44 = 88, then 3 lots of 88.", "88 × 3 = 264."], ["Bar of 6 parts of 44; pair them: 3 parts of 88."], "“6 = 2 × 3: double, then triple.”",
                                                       [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 44, "total": "?"}, COLX(44, 6)]),
              SC(["Play money: 3 laptops at QR 2,000 = QR 6,000.", "Each was QR 1 too much: give back QR 3: QR 5,997."], ["Bar of 3 parts of 2,000 with QR 1 cut from each.", "6,000 − 3 = 5,997."],
                                                       "“1,999 is 1 less than 2,000.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 1999, "total": "?", "unit": "QR"}, COLX(1999, 3)]),
              SC(["Make 4 groups of 25 counters (4 × 25 = 100): that is 1 hundred square.", "32 is 8 lots of 4, so we get 8 hundred squares: 800."], ["32 × 25 = 8 × 4 × 25 = 8 × 100."], "“Look for 4 × 25 = 100.”",
                 [{"k": "array", "rows": 4, "cols": 25, "showTotal": True}, COLX(32, 25)])],
    "exit": [_adj(53, 99, "5,247"), _split(32, [1000, 10], "32,320", "32 × 1,000 = 32,000 and 32 × 10 = 320")],
}, [
    dict(intro="In this box we multiply 7 by 6.", point="7 × 6 is 5 sixes (30) and 2 sixes (12): 42.", steps=["5 × 6 = 30.", "2 × 6 = 12.", "30 + 12 = 42."], ell="Frame: “7 times 6 is ___.”",
         tier2="Multiplication chart: the 6 column.", watch="Saying 36 or 48. Response: “5 sixes and 2 sixes.”", tools=[{"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}],
         support=SC(["Make 7 rows of 6 cubes; split after 5 rows: 30 + 12."], ["Array 7 by 6 split."], "“Split into facts you know.”", [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}])),
    dict(intro="In this box we add two 4-digit numbers.", point="Ones 8 + 5 = 13: regroup; tens 0 + 9 + 1 = 10: regroup; hundreds 5 + 7 + 1 = 13: regroup; thousands 4 + 2 + 1 = 7: 7,303.",
         steps=["Ones: 13. Write 3, regroup 1.", "Tens: 10. Write 0, regroup 1.", "Hundreds: 13. Write 3, regroup 1.", "Thousands: 7."], ell="Frame: “The total is ___.”", tier2="Place value counters.",
         watch="Not regrouping. Response: “More than 9 in a column?”", tools=[{"k": "column", "op": "+", "a": "4,508", "b": "2,795"}],
         support=SC(["Build both numbers with counters on a chart. Join each column and exchange 10 for 1."], ["Column method with each regrouped 1 written above."], "“10 of a place make 1 of the next.”",
                    [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,508"}, {"k": "column", "op": "+", "a": "4,508", "b": "2,795"}])),
    dict(intro="In this box we round to the nearest 100,000.", point="3,748,215 is between 3,700,000 and 3,800,000; 48,215 is less than halfway (50,000): 3,700,000.",
         steps=["Ends: 3,700,000 and 3,800,000.", "Halfway: 3,750,000.", "3,748,215 is just before halfway: 3,700,000."], ell="Frame: “It rounds to ___.”", tier2="Number line 3,700,000 to 3,800,000.",
         watch="Writing 3,800,000 (it is close to halfway). Response: “Is it past 3,750,000?”", tools=[{"k": "numberline", "from": 3700000, "to": 3800000, "step": 10000, "labels": [3700000, 3750000, 3800000], "marks": [3748215]}],
         support=SC(["Show the number on a place value chart. Look at the ten thousands: 4, less than 5: round down."], ["Number line 3,700,000 to 3,800,000 with halfway marked."], "“Round to the closer hundred thousand.”",
                    [{"k": "numberline", "from": 3700000, "to": 3800000, "step": 10000, "labels": [3700000, 3750000, 3800000], "marks": [3748215]}])),
    dict(intro="In this box we compare 2 decimals.", point="0.7 is 70 hundredths; 0.65 is 65 hundredths. 0.7 > 0.65.", steps=["Compare the tenths: 7 and 6.", "7 tenths is more: >."], ell="Frame: “0.7 is greater than 0.65.”",
         tier2="Shade both on a hundred grid.", watch="Writing < (65 > 7). Response: “Compare the tenths first.”", tools=[{"k": "decimalgrid", "shaded": 70}, {"k": "decimalgrid", "shaded": 65}],
         support=SC(["Shade 70 and 65 squares on two hundred grids."], ["Number line 0.6 to 0.8: 0.65 comes before 0.7."], "“Tenths first.”",
                    [{"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "labels": "ends", "marks": [0.65, 0.7]}])),
])

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel column areamodel pvchart array (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [7, 6]}, {"k": "areamodel", "a": 6, "b": 7, "split": [[6], [5, 2]]}],
        [{"k": "column", "op": "+", "a": "4,508", "b": "2,795"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,508"}, {"k": "base10", "a": 4508, "b": 2795, "op": "+"}],
        [{"k": "numberline", "from": 3700000, "to": 3800000, "step": 10000, "labels": [3700000, 3750000, 3800000], "marks": [3748215]}, {"k": "zoomline", "n": "3,748,215", "round": "100000"}, {"k": "pvchart", "digits": "3,748,215", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}],
        [{"k": "decimalgrid", "shaded": 70}, {"k": "pvchart", "digits": "0.70", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 700}],
    ],
    "prereq": [
        [{"k": "column", "op": "x", "a": "34", "b": "10", "mode": "steps"}, {"k": "areamodel", "a": 34, "b": 10, "split": "place"}, {"k": "pvchart", "digits": 340, "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "x", "a": "6", "b": "100", "mode": "steps"}, {"k": "areamodel", "a": 6, "b": 100, "split": "place"}, {"k": "pvchart", "digits": 600, "cols": ["H", "T", "O"]}],
        [{"k": "areamodel", "a": 4, "b": 7, "split": [[4], [5, 2]]}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 4}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "equal", "groups": 12, "each": 342, "total": "?"}, {"k": "column", "op": "×", "a": "342", "b": "12", "mode": "steps"}, {"k": "areamodel", "a": 342, "b": 12, "split": "place"}],
        [{"k": "barmodel", "mode": "equal", "groups": 99, "each": 63, "total": "?"}, {"k": "column", "op": "×", "a": "63", "b": "99", "mode": "steps"}, {"k": "areamodel", "a": 63, "b": 99, "split": "place"}],
        [{"k": "column", "op": "×", "a": "628", "b": "5", "mode": "steps"}, {"k": "areamodel", "a": 628, "b": 5, "split": "place"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6280}],
    ],
    "wedo": [
        [{"k": "column", "op": "x", "a": 16, "b": 6}, {"k": "areamodel", "a": 16, "b": 6, "split": "place"}, {"k": "pvchart", "digits": "16", "cols": ["T", "O"]}],
        [{"k": "barbuilder", "story": "19 children go on a trip. A ticket costs QR 24. Find the total cost. Use 24 × 20, then adjust.", "target": {"mode": "equal", "groups": 19, "each": 24, "total": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 19, "each": 24, "total": "?"}, {"k": "column", "op": "×", "a": "24", "b": "19", "mode": "steps"}],
        [{"k": "column", "op": "×", "a": "45", "b": "99", "mode": "steps"}, {"k": "areamodel", "a": 45, "b": 99, "split": "place"}, {"k": "pvchart", "digits": "45", "cols": ["T", "O"]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "equal", "groups": 21, "each": 514, "total": "?"}, {"k": "column", "op": "×", "a": "514", "b": "21", "mode": "steps"}, {"k": "areamodel", "a": 514, "b": 21, "split": "place"}],
        [{"k": "column", "op": "×", "a": "86", "b": "5", "mode": "steps"}, {"k": "areamodel", "a": 86, "b": 5, "split": "place"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 860}],
        [{"k": "column", "op": "×", "a": "126", "b": "5", "mode": "steps"}, {"k": "areamodel", "a": 126, "b": 5, "split": "place"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1260}],
        [{"k": "column", "op": "x", "a": 36, "b": 4}, {"k": "areamodel", "a": 36, "b": 4, "split": "place"}, {"k": "pvchart", "digits": "36", "cols": ["T", "O"]}],
        [{"k": "barmodel", "mode": "equal", "groups": 99, "each": 37, "total": "?"}, {"k": "column", "op": "×", "a": "37", "b": "99", "mode": "steps"}, {"k": "areamodel", "a": 37, "b": 99, "split": "place"}],
        [{"k": "barbuilder", "story": "A bus has 44 seats. There are 6 buses. How many seats in all?", "target": {"mode": "equal", "groups": 6, "each": 44, "total": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 44, "total": "?"}, {"k": "column", "op": "×", "a": "44", "b": "6", "mode": "steps"}],
        [{"k": "barbuilder", "story": "A laptop costs QR 1,999. A school buys 3 laptops. Find the total cost.", "target": {"mode": "equal", "groups": 3, "each": 1999, "total": "?", "unit": "QR", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 1999, "total": "?", "unit": "QR"}, {"k": "column", "op": "×", "a": "1999", "b": "3", "mode": "steps"}],
        [{"k": "column", "op": "x", "a": 32, "b": 25}, {"k": "areamodel", "a": 32, "b": 25, "split": "place"}, {"k": "pvchart", "digits": "32", "cols": ["T", "O"]}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "equal", "groups": 99, "each": 53, "total": "?"}, {"k": "column", "op": "x", "a": 53, "b": 99}, {"k": "areamodel", "a": 53, "b": 99, "split": "place"}],
        [{"k": "barbuilder", "story": "A machine packs 1,010 boxes in 1 day. There are 32 machines. How many boxes in 1 day?", "target": {"mode": "equal", "groups": 1010, "each": 32, "total": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 1010, "each": 32, "total": "?"}, {"k": "column", "op": "x", "a": 32, "b": 1010}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 42, "rows": 6}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,508"}, {"k": "column", "op": "+", "a": "4,508", "b": "2,795"}),
        ({"k": "pvchart", "digits": "3,748,215", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 3700000, "to": 3800000, "step": 10000, "labels": [3700000, 3750000, 3800000], "marks": [3748215]}),
        ({"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "labels": "ends", "marks": [0.65, 0.7]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 340}, {"k": "column", "op": "x", "a": "34", "b": "10", "mode": "steps"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 600}, {"k": "column", "op": "x", "a": "6", "b": "100", "mode": "steps"}),
        ({"k": "counters", "n": 28, "rows": 7}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "342", "cols": ["H", "T", "O"]}, {"k": "areamodel", "a": 342, "b": 12, "split": "place"}),
        ({"k": "pvchart", "digits": "63", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 99, "each": 63, "total": "?"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6280}, {"k": "column", "op": "x", "a": 628, "b": 5}),
    ],
    "wedo": [
        ({"k": "counters", "n": 96, "rows": 12}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}),
        ({"k": "pvchart", "digits": "24", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 19, "each": 24, "total": "?"}),
        ({"k": "array", "rows": 12, "cols": 12, "showTotal": True}, {"k": "column", "op": "x", "a": 64, "b": 5}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "514", "cols": ["H", "T", "O"]}, {"k": "areamodel", "a": 514, "b": 21, "split": "place"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 860}, {"k": "column", "op": "x", "a": 86, "b": 5}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1260}, {"k": "column", "op": "x", "a": 126, "b": 5}),
        ({"k": "array", "rows": 12, "cols": 12, "showTotal": True}, {"k": "column", "op": "x", "a": 36, "b": 4}),
        ({"k": "pvchart", "digits": "37", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 99, "each": 37, "total": "?"}),
        ({"k": "pvchart", "digits": "44", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 44, "total": "?"}),
        ({"k": "pvchart", "digits": "1999", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 1999, "total": "?", "unit": "QR"}),
        ({"k": "counters", "n": 100, "rows": 25}, {"k": "array", "rows": 4, "cols": 25, "showTotal": True}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "53", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 99, "each": 53, "total": "?"}),
        ({"k": "pvchart", "digits": "32", "cols": ["T", "O"]}, {"k": "areamodel", "a": 32, "b": 1010, "split": "place"}),
    ],
})
