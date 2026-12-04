"""Grade 3 · Pounds, tens, ones and pence (site title "Riyals, tens, ones and dirhams"; the WRM step is "Write money
using decimals").
Sources: WRM Y4 Summer Block 2 (Money) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Money is Qatari, not UK or US (Tim, 24 Nov): plain QR notes and plain
coins labeled in dirhams (50 dh, 25 dh, 10 dh, 5 dh, 1 dh); QR 1 = 100 dirhams. Grade 3 writes money with NO decimal
point (CCSS: decimals start in Grade 4; Tim, 27 Nov): riyals and dirhams, "QR 4 and 54 dh". Notes make the riyals
(QR 10 notes are tens, QR 1 notes are ones); coins make the dirhams (10 dh coins are tens, 1 dh coins are ones).
Pictures redrawn: hundred squares (1 square = 1 dh, 100 squares = QR 1), money in rows, a riyals and dirhams chart
(riyals: QR 10 · QR 1 | dirhams: 10 dh · 1 dh). Test formats added: lettered multiple choice, circle all that apply,
true or false with "Explain why", a 2-step word problem with its own grid. Year build yb50 (24 Nov), no decimals 27 Nov.
The money pictures (mon, mbox, rdc, rdrows) are also used by g3_compare_amounts_of_money."""
import svg
from lessons import lines
DRAW = '<div class="drawbox"></div>'
from defs._yb18 import N, attach, finish_warm, guide, gd, big, fr, wq, Wm, calc, TF, choices
from defs._yb22 import mc
from defs._yb19 import keep_amounts
from defs._yb37_dec import hsq
from defs._yb37 import W, _t, INK
from defs._g3_fractions import cbar

SS = svg.side_by_side

# ---------------------------------------------------------------- money pictures, Grade 3 (no decimal point)
NOTE_FILL, COIN_FILL = "#f4f4f4", "#efefef"
CR = {1: 30, 5: 33, 10: 35, 25: 38, 50: 41}          # coin radius by dirham value (bigger value, bigger coin)
# riyals and dirhams chart columns: (group, name, value, fill)
RDC = [("riyals", "Tens", "QR 10", "#fdeebd"), ("riyals", "Ones", "QR 1", "#f8cfca"),
       ("dirhams", "Tens", "10 dh", "#d6ecd0"), ("dirhams", "Ones", "1 dh", "#d7e6f7")]


def _note(x, y, v, w=118, h=64):
    return (f'<rect data-cell="0" x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="6" fill="{NOTE_FILL}" stroke="#333" stroke-width="2.4"/>'
            f'<rect data-cell="0" x="{x+7:.1f}" y="{y+7:.1f}" width="{w-14}" height="{h-14}" rx="4" fill="none" stroke="#999" stroke-width="1.4"/>'
            + _t(x + w / 2, y + h / 2 + 10, f"QR {v}", 28))


def _coin(cx, cy, v):
    r = CR.get(v, 34)
    return (f'<circle data-cell="0" cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{COIN_FILL}" stroke="#333" stroke-width="2.4"/>'
            + _t(cx, cy + 7, f"{v} dh", 19))


def _layout(items, x0, y0, per, gap=14):
    """place notes and coins in rows of `per`; returns (svg body, width, height)."""
    b, rows = "", [items[i:i + per] for i in range(0, len(items), per)] or [[]]
    rh, wmax, y = 82, 0, y0
    for row in rows:
        x = x0
        for k, v in row:
            if k == "n":
                b += _note(x, y + 9, v); x += 118 + gap
            else:
                r = CR.get(v, 34); b += _coin(x + r, y + rh / 2, v); x += 2 * r + gap
        wmax = max(wmax, x - gap - x0)
        y += rh + 6
    return b, wmax, y - y0 - 6


def _items(notes, coins):
    return [("n", v) for v in notes] + [("c", v) for v in coins]


def mon(notes=(), coins=(), per=6):
    """notes then coins in rows of `per` (a note counts as one place); coins read "25 dh"."""
    b, w, h = _layout(_items(notes, coins), 6, 4, per)
    return svg._svg(w + 12, h + 8, b)


def mbox(sets, per=4, labels="AB", gap=40):
    """money in boxes side by side, each box labeled A, B ... above it. sets = [(notes, coins), ...]."""
    b, x, H = "", 4, 0
    parts = []
    for i, (nt, cn) in enumerate(sets):
        body, w, h = _layout(_items(nt, cn), x + 14, 46, per)
        parts.append((x, w + 28, h, body, labels[i]))
        x += w + 28 + gap
        H = max(H, h)
    for x0, w, h, body, lab in parts:
        b += (f'<rect data-cell="0" x="{x0}" y="36" width="{w}" height="{H + 22}" rx="12" fill="white" stroke="#2f6fd1" stroke-width="3"/>'
              + _t(x0 + w / 2, 28, lab, 28, "#2f6fd1") + body)
    return svg._svg(x - gap + 8, H + 64, b)


def _digits(r, d):
    """tens and ones of the riyals, tens and ones of the dirhams (blank when there are none)."""
    out = ["", "", "", ""]
    if r is not None:
        if r >= 10: out[0] = str(r // 10)
        out[1] = str(r % 10)
    if d is not None:
        if d >= 10: out[2] = str(d // 10)
        out[3] = str(d % 10)
    return out


def rdc(r=None, d=None, cw=110, blank=False, gap=18):
    """a riyals and dirhams chart: riyals (Tens = QR 10, Ones = QR 1), a gap, dirhams (Tens = 10 dh, Ones = 1 dh).
    r, d: the amount (QR r and d dh) written in, or blank=True for empty boxes to write in."""
    gh, nh, vh, bh = 36, 36, 30, 84
    dg = ["", "", "", ""] if blank else _digits(r, d)
    X = lambda i: 3 + i * cw + (gap if i >= 2 else 0)
    b = ""
    for g, i in (("riyals", 0), ("dirhams", 2)):
        b += (f'<rect data-cell="0" x="{X(i)}" y="3" width="{2 * cw}" height="{gh}" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
              + _t(X(i) + cw, 3 + gh / 2 + 8, g, 22))
    for i, (g, name, val, fill) in enumerate(RDC):
        x = X(i)
        b += (f'<rect data-cell="0" x="{x}" y="{3+gh}" width="{cw}" height="{nh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + _t(x + cw / 2, 3 + gh + nh / 2 + 7, name, 21)
              + f'<rect data-cell="0" x="{x}" y="{3+gh+nh}" width="{cw}" height="{vh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + _t(x + cw / 2, 3 + gh + nh + vh / 2 + 7, val, 19, weight="400")
              + f'<rect x="{x}" y="{3+gh+nh+vh}" width="{cw}" height="{bh}" fill="white" stroke="{INK}" stroke-width="2"/>')
        if dg[i]:
            b += _t(x + cw / 2, 3 + gh + nh + vh + bh / 2 + 17, dg[i], 50, weight="400")
    s = svg._svg(6 + 4 * cw + gap, 6 + gh + nh + vh + bh, b)
    return W(s) if blank else s


def rdrows(amounts, cw=96, rh=62, fs=40, hl=None, labels=None, gap=18):
    """several amounts (r, d) in one riyals and dirhams chart, one row each, riyals under riyals and dirhams under
    dirhams (to compare or order). hl: a column index 0..3 shaded yellow (the column that decides)."""
    lw = 70 if labels else 0
    gh, hh = 36, 40
    X = lambda i: 3 + lw + i * cw + (gap if i >= 2 else 0)
    b = ""
    for g, i in (("riyals", 0), ("dirhams", 2)):
        b += (f'<rect data-cell="0" x="{X(i)}" y="3" width="{2 * cw}" height="{gh}" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
              + _t(X(i) + cw, 3 + gh / 2 + 8, g, 22))
    for i, (g, name, val, fill) in enumerate(RDC):
        b += (f'<rect data-cell="0" x="{X(i)}" y="{3+gh}" width="{cw}" height="{hh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + _t(X(i) + cw / 2, 3 + gh + hh / 2 + 7, val, 20))
    for k, (r, d) in enumerate(amounts):
        y = 3 + gh + hh + k * rh
        dg = _digits(r, d)
        if labels:
            b += _t(3 + lw / 2, y + rh / 2 + 10, labels[k], 26)
        for i in range(4):
            fill = "#fff3a6" if i == hl else "white"
            b += f'<rect data-cell="0" x="{X(i)}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            if dg[i]: b += _t(X(i) + cw / 2, y + rh / 2 + fs * 0.36, dg[i], fs, weight="400")
    return svg._svg(6 + lw + 4 * cw + gap, 6 + gh + hh + len(amounts) * rh, b)


# player tools preloaded with each problem's numbers (Grade 3: coins read "25 dh", amounts in dirhams)
def COINS(notes=(), coins=()):
    return {"k": "coins", "bills": list(notes), "coins": list(coins), "grade": 3}


def PVD(dh):
    """a hundreds, tens, ones chart of an amount in dirhams (454 dh: 4 hundreds = QR 4)."""
    return {"k": "pvchart", "cols": ["H", "T", "O"], "digits": dh}


# ---------------------------------------------------------------- the lesson
WARM4 = [
    calc("8 × 7 =", "56", "Multiplication", "fluency"),
    Wm(wq("What fraction is shaded?", cbar(8, [3], w=240, h=46), "{B}"), "3/8", "3 of 8 equal parts are shaded. What fraction is shaded?", "Fractions", "last week"),
    Wm(wq("A square has sides of 6&nbsp;cm. Find the perimeter.", None, "{B} cm"), "24 cm", "A square has sides of 6&nbsp;cm. Find the perimeter.",
       "Perimeter", "last month"),
    Wm(big("Round 4,362 to the nearest 100. {B}"), "4,400", "Round 4,362 to the nearest 100.", "Place value", "last term"),
]

L = dict(
    id="G3_Pounds_tens_ones_and_pence", warm_h=30, check_h=46,
    tools=["coins", "pvchart", "column", "numberline"],
    grade="Grade 3",
    title="Pounds, tens, ones and pence (US: dollars & cents)",
    ican="I can write an amount of money in riyals and dirhams.",
    ccss="2.MD.C.8",
    wrm="WRM Year 4 · Summer Block 2 · Step 1",
    prereq=[
        dict(q=wq("How many dirhams make QR 1?", None, "{B} dh"), a="100", slide="How many dirhams make QR 1?"),
        dict(q=wq("1 small square = 1 dh. How many dirhams?", hsq(34, cell=12), "{B}"), a="34 dh",
             slide="Each small square is 1 dirham. How many dirhams are shaded?"),
        dict(q=big("What is the 7 worth in 376? {B}"), a="70 (7 tens)", slide="What is the 7 worth in 376?"),
    ],
    intro=dict(
        vocab=[("riyal", "Qatar money: QR 1 = 100 dirhams"), ("dirham", "dh: 100 dirhams make QR 1"),
               ("tens and ones", "QR 10 is a ten, QR 1 is a one; 10 dh is a ten, 1 dh is a one")],
        svg=rdc(4, 54),
        rule="Notes make the riyals. Coins make the dirhams. 4 riyals and 54 dirhams: we write QR 4 and 54 dh.",
        stem="There is QR ___ and ___ dh.",
    ),
    ido=[
        dict(prompt="Each hundred square is QR 1. Each small square is 1 dirham. Write the amount.",
             svg=svg.stack(SS(hsq(100, cell=12), hsq(100, cell=12), gap=16), hsq(34, cell=12), gap=16),
             work=fr("QR {B} and {B} dh") + fr("{B} dh in all"), a="QR 2 and 34 dh = 234 dh in all",
             notes="2 whole squares = QR 2. 34 small squares = 34 dh. QR 2 and 34 dh. All the small squares: 234."),
        dict(prompt="Count the coins in dirhams. Then write the amount.", svg=mon((5,), (50, 25, 10, 1, 1), per=2),
             work=fr("{B} dh") + fr("QR {B} and {B} dh"), a="87 dh; QR 5 and 87 dh",
             notes="Notes: QR 5. Coins: 50 + 25 + 10 + 1 + 1 = 87 dh. QR 5 and 87 dh."),
        dict(prompt="Write each amount.", svg=mbox([((1,), (10,)), ((1,), (1,))], per=1),
             work=fr("A: QR {B} and {B} dh") + fr("B: QR {B} and {B} dh"), a="A: QR 1 and 10 dh. B: QR 1 and 1 dh",
             notes="A has a 10 dh coin: 1 ten of dirhams. B has a 1 dh coin: 1 one. They are not the same amount."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the money in the chart. Then write the amount.", svg=W(svg.stack(mon((10, 1, 1, 1), (5,), per=5), rdc(blank=True, cw=110), gap=24)),
             work=fr("QR {B} and {B} dh"), a="Riyals: 1 ten, 3 ones. Dirhams: 0 tens, 5 ones. QR 13 and 5 dh",
             notes="QR 10 = 1 ten. Three QR 1 = 3 ones. No 10 dh coins. 5 dh = 5 ones. QR 13 and 5 dh."),
        dict(prompt="Sara has QR 7 and 41 dh. Split the dirhams into tens and ones.", work=fr("41 dh = {B} dh + {B} dh"), a="40 dh + 1 dh",
             notes="The riyals are 7. The dirhams are 41: 4 tens (40 dh) and 1 one (1 dh)."),
    ],
    youdo=[
        dict(stars=1, prompt="Each small square is 1 dirham. How many dirhams?", svg=hsq(59, cell=14), work=fr("{B} dh"), a="59 dh"),
        dict(stars=1, prompt="Write the amount. 6 notes of QR 1 and 3 coins of 10 dh.", work=fr("QR {B} and {B} dh"), a="QR 6 and 30 dh"),
        dict(stars=1, prompt="Write the amount.", svg=mon((10, 1), (50, 10, 10), per=3), work=fr("QR {B} and {B} dh"), a="QR 11 and 70 dh"),
        dict(stars=2, prompt="Which is the same as QR 3 and 7 dh? Circle one.", work=mc(["QR 3 + 70 dh", "QR 3 + 7 dh", "QR 37", "QR 7 + 3 dh"]), a="b) QR 3 + 7 dh"),
        dict(stars=2, prompt="Circle all the amounts that equal QR 2 and 50 dh.",
             work=choices(["QR 2 + 50 dh", "QR 2 and 5 dh", "QR 1 + QR 1 + 50 dh", "QR 25"]), a="QR 2 + 50 dh. QR 1 + QR 1 + 50 dh."),
        dict(stars=2, prompt="True or false? QR 1 and 10 dh is the same as QR 1 and 1 dh. Explain why.", work=TF + fr("because") + lines(1),
             a="False. 10 dh is 1 ten of dirhams. 1 dh is 1 one. 10 dh is more."),
        dict(stars=3, prompt="Huda has a QR 5 note and 3 coins of 25 dh. Ali has a QR 1 note and 2 coins of 10 dh. How much money do they have altogether?",
             work=fr("QR {B} and {B} dh"), a="Huda QR 5 and 75 dh. Ali QR 1 and 20 dh. Altogether QR 6 and 95 dh.", multistep=True),
        dict(stars=3, prompt="Mariam has 4 coins. They make QR 1 and 10 dh. Draw the 4 coins.", work=DRAW,
             a="For example: 50 dh, 25 dh, 25 dh, 10 dh (or 50 dh, 50 dh, 5 dh, 5 dh)."),
    ],
    exit=[
        dict(wide=True, prompt="There are 3 notes of QR 1 and 2 coins of 10 dh. Write the amount.", work=fr("QR {B} and {B} dh"), a="QR 3 and 20 dh"),
        dict(wide=True, prompt="There are 4 notes of QR 1 and one 5 dh coin. Write the amount.", work=fr("QR {B} and {B} dh"), a="QR 4 and 5 dh"),
    ],
)
L["student_intro"] = "In this lesson we will write money in riyals and dirhams. Notes are riyals. Coins are dirhams."
finish_warm(L, WARM4, "Use counters on a times table for 8 × 7; count the shaded parts and all the parts; count 6 four times; use a number line for rounding.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 1 · Write money (taught in Grade 3 as riyals and dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1DziGQm44DLZcpMvcRtAZRypY3r80O7ch/view"
L["guide"] = guide(
    one="QR 1 = 100 dirhams: notes make the riyals (QR 10 notes are tens, QR 1 notes are ones) and coins make the dirhams, and we write both parts: “There is QR ___ and ___ dh.”",
    dnm="QR 1 = 100 dh, and the dirhams have their own tens and ones: QR 4 and 5 dh has 5 ones of dirhams, not 50 dh. Always say and write both parts: “QR 4 and 5 dh”.",
    model="A hundred square is QR 1 (each small square = 1 dh), then plain notes and coins sorted into riyals and dirhams, then a riyals and dirhams chart (riyals: QR 10 · QR 1 | dirhams: 10 dh · 1 dh).",
    avoid="Writing riyals and dirhams as one number with a dot: Grade 3 always writes “QR 4 and 54 dh”. Converting amounts to dirhams (375 dh = QR 3 and 75 dh): that is the next step. Adding or subtracting money (later steps).",
    strands=["multiplication (fluency)", "fractions (last week)", "perimeter (last month)", "place value (last term)"],
    checks=["QR 1 = 100 dirhams.", "34 small squares = 34 dh.", "In 376 the 7 is worth 70."],
    gate="if QR 1 = 100 dh is not secure, amounts mean nothing: run the instructional assistant pre-teach (make QR 3 and 54 dh with notes and coins, then swap a QR 1 note for 100 dh of coins: “What is the same?”).",
    vocab=[("riyal", "Qatar money: QR 1 = 100 dirhams"), ("dirham", "dh: 100 dirhams make QR 1"),
           ("tens and ones", "QR 10 is a ten, QR 1 is a one; 10 dh is a ten, 1 dh is a one")],
    words=["“How many dirhams make QR 1?”", "“How many riyals? How many dirhams?”",
           "“Is it a ten or a one?”", "“Say it: QR ___ and ___ dh.”"],
    routine="Sort it (notes, then coins), put it in the chart, say it (“QR ___ and ___ dh”), write it (QR ___ and ___ dh).",
    route=["Recap: QR 1 = 100 dh.", "A hundred square is QR 1; one small square is 1 dh.",
           "Read 2 whole squares and 34 small squares: QR 2 and 34 dh.", "Sort notes and coins: QR 5 and 87 dh.",
           "Compare QR 1 and 10 dh with QR 1 and 1 dh: 10 dh is a ten, 1 dh is a one."],
    ido_watch=["<b>Writes QR 1 and 10 dh for a QR 1 note and a 1 dh coin:</b> “Is the coin 10 dh or 1 dh? Read the coin.”",
               "<b>Counts the coins (5 coins) not their value:</b> “What is each coin worth? Count in dirhams.”"],
    talk="Partner A sorts the notes and says the riyals. Partner B counts the coins and says the dirhams. Together say “There is QR ___ and ___ dh.” Swap.",
    wedo_watch=["<b>Writes QR 13 and 50 dh for QR 13 and 5 dh:</b> “Is the 5 dh coin a ten or a one? Put it in the Ones column.”",
                "<b>Mixes riyals and dirhams:</b> “Notes first, then coins.”"],
    stuck="Use a round amount first (QR 3 and 20 dh), then an awkward one (QR 4 and 5 dh). Lay the notes and coins in the chart columns.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the riyals and dirhams chart, hundred squares and coins on the tables. Read each question aloud.",
    skip="Protect: write an amount as QR ___ and ___ dh. Leave the ★★★ problems until writing one amount is secure.",
    exits=["QR 3 and 20 dh: splits riyals and dirhams.", "QR 4 and 5 dh: 5 dh is 5 ones, not 50."],
    show="Show a QR 1 note and a 1 dh coin. “Is this QR 1 and 10 dh or QR 1 and 1 dh? How do you know?” (QR 1 and 1 dh: the coin is 1 dh.)",
    stems="“There is QR ___ and ___ dh.” “The notes make QR ___. The coins make ___ dh.” “100 dh make QR 1.”",
    support="Plain QR notes and coins, hundred squares and the riyals and dirhams chart on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, dirham, tens and ones.",
                      point="QR 1 = 100 dh. The chart shows the riyals (tens and ones) and the dirhams (tens and ones) apart: 4 riyals and 54 dirhams is QR 4 and 54 dh.",
                      ell="Hold up a note: “riyal”. Hold up a coin: “dirham”. Point to the Tens and Ones columns: “tens and ones”. Students echo.",
                      student="“There is QR 4 and 54 dh.” Choral, partner, alone.",
                      tier2="Lay 4 QR 1 notes in the riyals Ones column, 5 coins of 10 dh in the dirhams Tens, 4 coins of 1 dh in the dirhams Ones. Read the chart.")

attach(L, {
    "prereq": [
        N("In this problem we remember riyals and dirhams.", "100 dirhams make 1 riyal.", ["Look at QR 1.", "Say “QR 1 = 100 dh.”", "Write 100."],
          "Hold up a note and coins: “QR 1 = 100 dirhams.”", "Swap a QR 1 note for two 50 dh coins.", "Writing 10. Response: “Count the 1 dh coins: 100 make QR 1.”",
          tools=[COINS((1,), (50, 50))]),
        N("In this problem we read a hundred square.", "Each small square is 1 dh. 3 full columns of 10 and 4 more: 34 dh.", ["Count full columns: 10, 20, 30.", "Count the extra squares: 4.", "Write 34."],
          "Frame: “___ small squares = ___ dh.”", "Count the columns of 10, then the single squares.", "Writing 43. Response: “Count the tens first.”",
          tools=[COINS((), (10, 10, 10, 1, 1, 1, 1))]),
        N("In this problem we find the value of a digit.", "The 7 is in the tens place, so it is worth 7 tens: 70.", ["Find the ones: 6.", "The place before it is tens.", "7 tens = 70."],
          "Point: hundreds, tens, ones.", "Put 376 in a place value chart.", "Writing 7 or 700. Response: “Which column is the 7 in?”",
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 376}]),
    ],
    "ido": [
        N("In this problem a hundred square is QR 1.", "100 small squares make QR 1, so 1 small square is 1 dh. 2 full squares and 34 small squares = QR 2 and 34 dh.",
          ["2 full squares: QR 2.", "34 small squares: 34 dh.", "Say “QR 2 and 34 dh.”", "All the small squares: 100, 200, 234."],
          "Point to 1 small square: “1 dirham”. Frame: “There is QR ___ and ___ dh.”", "Count the shaded columns in 10s, then the single squares.",
          "Writing QR 234. Response: “Full squares are riyals. Small squares are dirhams.”", say="“How many full squares? How many small squares?”",
          student="“There is QR 2 and 34 dh.”", tools=[PVD(234)]),
        N("In this problem we sort notes and coins.", "Notes make the riyals; coins make the dirhams. 50 + 25 + 10 + 1 + 1 = 87 dh.",
          ["Notes: QR 5.", "Coins: 50, 75, 85, 86, 87 dh.", "QR 5 and 87 dh."],
          "Frame: “The notes make QR ___. The coins make ___ dh.”", "Move notes to one side, coins to the other. Count coins from the biggest.",
          "Counting the coins as riyals (QR 10). Response: “Coins are dirhams.”", student="“There is QR 5 and 87 dh.”", tools=[COINS((5,), (50, 25, 10, 1, 1))]),
        N("In this problem we compare QR 1 and 10 dh with QR 1 and 1 dh.", "10 dh is 1 ten of dirhams. 1 dh is 1 one. The coins look alike, so read the value.",
          ["A: QR 1 and a 10 dh coin.", "QR 1 and 10 dh.", "B: QR 1 and a 1 dh coin.", "QR 1 and 1 dh."],
          "Frame: “10 dh is a ten. 1 dh is a one.”", "Put each amount in the riyals and dirhams chart.", "Writing QR 1 and 10 dh for B. Response: “Read the coin: 1 dh.”",
          tools=[COINS((1,), (10,)), COINS((1,), (1,))]),
    ],
    "wedo": [
        N("In this problem we use the riyals and dirhams chart.", "Each note or coin goes in its column: QR 10 in riyals Tens, QR 1 in riyals Ones, 5 dh in dirhams Ones.",
          ["Riyals Tens: 1.", "Riyals Ones: 3.", "Dirhams Tens: none.", "Dirhams Ones: 5.", "QR 13 and 5 dh."],
          "Frame: “There are ___ tens and ___ ones of riyals ...”", "Lay the notes and coin in the chart columns.", "Writing QR 13 and 50 dh. Response: “Is 5 dh a ten or a one?”",
          tools=[COINS((10, 1, 1, 1), (5,))]),
        N("In this problem we split the dirhams.", "41 dh is 4 tens and 1 one: 40 dh + 1 dh. The riyals stay QR 7.",
          ["Riyals: QR 7.", "Dirhams: 41.", "4 tens: 40 dh.", "1 one: 1 dh."],
          "Frame: “41 dh is 40 dh and 1 dh.”", "Build 41 dh with four 10 dh coins and one 1 dh coin.", "Writing 4 dh and 1 dh. Response: “4 tens is 40.”",
          reveals="Splits dirhams into tens and ones.", tools=[COINS((5, 1, 1), (10, 10, 10, 10, 1))]),
    ],
    "youdo": [
        N("In this problem 1 small square is 1 dirham.", "59 of 100 squares: 59 dh. It is less than QR 1.", ["Count columns: 10, 20, 30, 40, 50.", "Count squares: 9.", "59 dh."],
          "Frame: “There are 59 dh.”", "Count in 10s down the columns.", "Writing QR 59. Response: “Is it a whole square?”",
          tell="“Count in 10s. Then count the ones.”", tools=[COINS((), (50, 5, 1, 1, 1, 1))]),
        N("In this problem we write money.", "6 QR 1 notes = QR 6. 3 coins of 10 dh = 30 dh. QR 6 and 30 dh.", ["Riyals: 6.", "Dirhams: 10, 20, 30.", "QR 6 and 30 dh."],
          "Say “QR 6 and 30 dh.”", "Build it with notes and coins.", "Writing QR 6 and 3 dh. Response: “Each coin is 10 dh. Count in 10s.”",
          tell="“Notes first. Then coins.”", tools=[COINS((1, 1, 1, 1, 1, 1), (10, 10, 10))]),
        N("In this problem we write money.", "QR 10 + QR 1 = QR 11. 50 + 10 + 10 = 70 dh. QR 11 and 70 dh.", ["Count the notes: QR 11.", "Count the coins: 70 dh.", "QR 11 and 70 dh."],
          "Frame: “There is QR ___ and ___ dh.”", "Sort notes and coins first.", "Writing QR 81 (adds notes and coins). Response: “Notes are riyals. Coins are dirhams.”",
          tell="“Notes first. Then coins.”", tools=[COINS((10, 1), (50, 10, 10))]),
        N("In this problem we choose the same amount.", "QR 3 and 7 dh is QR 3 + 7 dh. 7 dh is 7 ones, not 70.", ["Riyals: 3.", "Dirhams: 7 ones.", "Circle QR 3 + 7 dh."],
          "Read each choice aloud.", "Build each choice with notes and coins.", "Circling QR 3 + 70 dh. Response: “Is it 7 dirhams or 70 dirhams?”",
          tell="“Find 3 riyals and 7 dirhams.”", tools=[COINS((1, 1, 1), (5, 1, 1))]),
        N("In this problem we circle all that are equal.", "QR 2 and 50 dh is QR 2 + 50 dh. QR 1 + QR 1 + 50 dh is also QR 2 and 50 dh. QR 2 and 5 dh and QR 25 are different.",
          ["Say “QR 2 and 50 dh”.", "Check each choice.", "Circle QR 2 + 50 dh.", "Circle QR 1 + QR 1 + 50 dh."],
          "Frame: “___ is equal to QR 2 and 50 dh.”", "Build QR 2 and 50 dh with notes and coins.", "Circling QR 2 and 5 dh. Response: “Is 5 dh the same as 50 dh?”",
          tell="“There can be more than 1 answer.”", tools=[COINS((1, 1), (50,))]),
        N("In this problem we check a statement.", "10 dh is 1 ten of dirhams; 1 dh is 1 one. QR 1 and 10 dh is more than QR 1 and 1 dh.", ["10 dh is a ten.", "1 dh is a one.", "Not the same.", "False."],
          "Frame: “It is false because ___.”", "Put both amounts in the chart.", "Circling true. Response: “Which column does 10 dh go in?”",
          tell="“Work it out. Then decide. Write why.”", tools=[COINS((1,), (10,)), COINS((1,), (1,))]),
        N("In this problem Huda and Ali count money.", "Two steps: write each amount, then put them together. Riyals 5 + 1 = 6. Dirhams 75 + 20 = 95. QR 6 and 95 dh.",
          ["Huda: QR 5 and 75 dh.", "Ali: QR 1 and 20 dh.", "Riyals: 6. Dirhams: 95.", "QR 6 and 95 dh."],
          "Frame: “Huda has ___. Ali has ___. Altogether ___.”", "Use play money; add the riyals, then the dirhams on the grid.",
          "Counting the number of coins (7). Response: “What is each coin worth?”", tell="“Step 1: each amount. Step 2: put them together. Use the grid.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[COINS((5, 1), (25, 25, 25, 10, 10))]),
        N("In this problem we find 4 coins.", "QR 1 and 10 dh = 110 dh. 50 + 25 + 25 + 10 = 110. Other ways work too.",
          ["Start with the biggest coin: 50 dh.", "60 dh left with 3 coins.", "25 + 25 + 10 = 60 dh.", "Check: 4 coins, 110 dh."],
          "Frame: “My coins are ___. They make QR 1 and 10 dh.”", "Try with play coins.", "Using 5 coins. Response: “Count the coins: only 4.”",
          tell="“Count your coins. Then check the total.”", reveals="Reasons with coin values. Skip if overloaded.", tools=[COINS((), (50, 25, 25, 10))]),
    ],
    "exit": [
        N("In this problem we write money.", "QR 3 and 20 dh.", ["Riyals: 3.", "Dirhams: 20."], "Read the question aloud.", "Read aloud.",
          "Writing QR 3 and 2 dh. Note it; do not correct now.", reveals="Splits riyals and dirhams; counts 10 dh coins in 10s."),
        N("In this problem we write money.", "QR 4 and 5 dh.", ["Riyals: 4.", "Dirhams: 5 ones."], "Read the question aloud.", "Read aloud.",
          "Writing QR 4 and 50 dh. Note it for tomorrow.", reveals="Reads 5 dh as 5 ones."),
    ],
})
keep_amounts(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, MON, PV, DG, FB, SH, NL, GRID  # noqa: E402

RD = ["T", "O"]


def amt(r, d):
    return f"QR {r} and {d} dh" if d else f"QR {r}"


def count(bills, coins, extra=None):
    """support card: count notes and coins as riyals and dirhams."""
    r, d = sum(bills), sum(coins)
    return S(["Lay the notes in one row and the coins in another.", f"Count the notes: QR {r}." if bills else "There are no notes: QR 0.", f"Count on the coins, biggest first: {d} dh. It is {amt(r, d)}."],
             ["Draw a chart: riyals (tens, ones) and dirhams (tens, ones).", f"Write {r} under riyals and {d} under dirhams."], "“Notes are riyals. Coins are dirhams.”", [MON(bills, coins)], extra)


done(L, warm=[
    wmul(8, 7),
    W("In this box we name the fraction: 3 of 8 equal parts.", ["Count all the equal parts: 8.", "Count the shaded parts: 3.", "3/8."],
      "The denominator is the parts in the whole. The numerator is the shaded parts.", "Frame: “3 out of 8 equal parts is ___.”", "Fold a strip into 8 parts. Shade 3.",
      "Writing 3/5 (shaded over white). Response: “Count ALL the parts for the bottom.”", [FB(8, 3)],
      S(["Fold a strip into 8 parts. Shade 3.", "3 out of 8 parts."], ["Draw the bar. Write 1 to 8 in the parts.", "Circle the shaded ones: 3."], "“3 out of 8 equal parts is 3 eighths.”", [FB(8, 3)])),
    W("In this box we find the perimeter of a square with sides of 6 cm.", ["A square has 4 equal sides.", "6 + 6 + 6 + 6.", "24 cm."],
      "Perimeter is all the way round. A square has 4 equal sides.", "Frame: “The perimeter is ___ cm.”", "Make a square with 4 straws of 6 cm.",
      "Writing 6 or 36. Response: “How many sides? Add them all.”", [SH("square"), GRID(6, 6)],
      S(["Make a square with 4 straws of 6 cm.", "Lay them end to end: 24 cm."], ["Draw the square. Write 6 on every side.", "4 × 6 = 24."], "“4 equal sides.”", [GRID(6, 6)])),
    W("In this box we round 4,362 to the nearest 100.", ["4,362 is between 4,300 and 4,400.", "The tens digit is 6: 5 or more rounds up.", "4,400."],
      "Find the 2 hundreds on each side. Which is nearer?", "Frame: “4,362 is nearer ___.”", "Use a number line from 4,300 to 4,400.",
      "Writing 4,300. Response: “Is 4,362 past the halfway, 4,350?”", [NL(4300, 4400, 10, labels=[4300, 4350, 4400], marks=[4362])],
      S(["Make a floor line from 4,300 to 4,400. Stand on 4,362.", "Walk to the nearer end: 4,400."], ["Draw the line. Mark the halfway 4,350.", "4,362 is past halfway."], "“4,362 is nearer 4,400.”", [NL(4300, 4400, 10, labels=[4300, 4350, 4400], marks=[4350, 4362])])),
], sup={
    "prereq": [
        S(["Put a QR 1 note next to 2 coins of 50 dh.", "They are worth the same."], ["Draw the note. Write = 100 dh.", "50 + 50 = 100."], "“100 dirhams make 1 riyal.”", [MON([1], [50, 50])]),
        S(["Shade 34 small squares: 3 columns and 4 more.", "Each square is 1 dh: 34 dh."], ["Count the columns in tens: 10, 20, 30. Then 31 … 34.", "Write 34 dh."], "“Count the tens, then the ones.”", [DG(34), MON([], [10, 10, 10, 1, 1, 1, 1])]),
        S(["Build 376 with base 10 blocks.", "The 7 is 7 ten rods: 70."], ["Write 376 in an H T O chart.", "The 7 is in the tens."], "“7 tens is 70.”", [PV(376, ["H", "T", "O"])]),
    ],
    "ido": [
        S(["Each hundred square is QR 1. Count the full squares: QR 2.", "Count the small squares on the last one: 34 dh."], ["Write the amount in the chart: riyals 2, dirhams 34.", "QR 2 and 34 dh is 234 dh."], "“A full hundred square is QR 1.”", [DG(100), DG(34), PV(234, ["H", "T", "O"])]),
        count([5], [50, 25, 10, 1, 1]),
        S(["Make A: QR 1 note and a 10 dh coin. Make B: QR 1 note and a 1 dh coin.", "10 dh is 1 ten of dirhams. 1 dh is 1 one."], ["Write both in the chart.", "A: dirhams 1 ten, 0 ones. B: 0 tens, 1 one."], "“10 dh and 1 dh are different.”", [MON([1], [10]), MON([1], [1])]),
    ],
    "wedo": [
        count([10, 1, 1, 1], [5], "Riyals: 1 ten, 3 ones. Dirhams: 0 tens, 5 ones."),
        S(["Make 41 dh with 4 coins of 10 dh and 1 coin of 1 dh.", "Sort them: 40 dh and 1 dh."], ["Write 41 in a T O chart.", "4 tens = 40. 1 one = 1."], "“41 is 40 and 1.”", [MON([5, 1, 1], [10, 10, 10, 10, 1]), PV(41, RD)]),
    ],
    "youdo": [
        S(["Shade 59 small squares: 5 columns and 9 more.", "Each square is 1 dh: 59 dh."], ["Count the columns in tens, then the ones.", "Write 59 dh."], "“Count the tens, then the ones.”", [DG(59)]),
        count([1] * 6, [10, 10, 10]),
        count([10, 1], [50, 10, 10]),
        S(["Make QR 3 and 7 dh: 3 notes of QR 1 and 7 dh in coins.", "Make each card's amount. Which matches?"], ["Write each card in the chart.", "7 dh is 7 ones, not 7 tens."], "“7 dh is 7 ones of dirhams.”", [MON([1, 1, 1], [5, 1, 1])]),
        S(["Make QR 2 and 50 dh with play money.", "Make each card. Put the matching piles together."], ["Write each card in the chart: riyals and dirhams.", "Circle the cards that make QR 2 and 50 dh."], "“Same riyals, same dirhams.”", [MON([1, 1], [50])]),
        S(["Make QR 1 and 10 dh and QR 1 and 1 dh.", "Compare the coins: 10 dh is more than 1 dh."], ["Write both in the chart.", "Dirhams: 1 ten and 1 one are different."], "“10 dh is 1 ten. 1 dh is 1 one.”", [MON([1], [10]), MON([1], [1])]),
        S(["Huda: QR 5 note and 3 coins of 25 dh: QR 5 and 75 dh.", "Ali: QR 1 note and 2 coins of 10 dh: QR 1 and 20 dh.", "Riyals: 5 + 1 = 6. Dirhams: 75 + 20 = 95. QR 6 and 95 dh."],
          ["Draw both purses. Write each amount.", "Add the riyals. Add the dirhams."], "“Add riyals to riyals, dirhams to dirhams.”", [MON([5], [25, 25, 25]), MON([1], [10, 10]), MON([5, 1], [25, 25, 25, 10, 10])]),
        S(["Take play coins. Pick 4 coins that make 110 dh.", "Try 50, 25, 25, 10: 50, 75, 100, 110."], ["Draw 4 circles. Write a value in each.", "Add them: 110 dh = QR 1 and 10 dh."], "“4 coins, 110 dh.”", [MON([], [50, 25, 25, 10]), MON([], [50, 50, 5, 5])]),
    ],
    "exit": [count([1, 1, 1], [10, 10]), count([1, 1, 1, 1], [5])],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [8]}, {"k": "multchart", "col": 7, "hit": [8, 7]}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8", "show": "?"}]}],
        [{"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "grid", "cols": 6, "rows": 6}],
        [{"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4362]}, {"k": "zoomline", "n": 4362, "from": 4300, "to": 4400, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4362}],
    ],
    "prereq": [
        [{"k": "coins", "bills": [1], "coins": [50, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[2, "?"]], "answers": [200]}, {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 200, "+50"]], "label": "dh"}],
        [{"k": "coins", "bills": [], "coins": [10, 10, 10, 1, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "ends", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 31, "+1"], [31, 32, "+1"], [32, 33, "+1"], [33, 34, "+1"]], "label": "dh"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 376}, {"k": "base10", "a": 376, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 376, "split": True}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 234}, {"k": "decimalgrid", "shaded": 100}, {"k": "base10", "a": 234, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "coins", "bills": [5], "coins": [50, 25, 10, 1, 1], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 87 dh", "?"]], "answers": [587]}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 550, "+50"], [550, 575, "+25"], [575, 585, "+10"], [585, 586, "+1"], [586, 587, "+1"]], "label": "dh"}],
        [{"k": "coins", "bills": [1], "coins": [10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 10 dh", "?"]], "answers": [110]}, {"k": "numberline", "from": 0, "to": 110, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 110, "+10"]], "label": "dh"}],
    ],
    "wedo": [
        [{"k": "coins", "bills": [10, 1, 1, 1], "coins": [5], "grade": 3}, {"k": "numberline", "from": 0, "to": 1400, "step": 100, "labels": "ends", "jumps": [[0, 1000, "+1000"], [1000, 1100, "+100"], [1100, 1200, "+100"], [1200, 1300, "+100"], [1300, 1305, "+5"]], "label": "dh"}],
        [{"k": "coins", "bills": [5, 1, 1], "coins": [10, 10, 10, 10, 1], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 800, "step": 100, "label": "dh"}, "pairs": [["QR 7 and 41 dh", "?"]], "answers": [741]}, {"k": "pvchart", "digits": 41, "cols": ["T", "O"]}],
    ],
    "youdo": [
        [{"k": "coins", "bills": [], "coins": [50, 5, 1, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 55, "+5"], [55, 56, "+1"], [56, 57, "+1"], [57, 58, "+1"], [58, 59, "+1"]], "label": "dh"}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [10, 10, 10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 30 dh", "?"]], "answers": [630]}],
        [{"k": "coins", "bills": [10, 1], "coins": [50, 10, 10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 1200, "step": 100, "label": "dh"}, "pairs": [["QR 11 and 70 dh", "?"]], "answers": [1170]}, {"k": "numberline", "from": 0, "to": 1200, "step": 100, "labels": "ends", "jumps": [[0, 1000, "+1000"], [1000, 1100, "+100"], [1100, 1150, "+50"], [1150, 1160, "+10"], [1160, 1170, "+10"]], "label": "dh"}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [5, 1, 1], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 7 dh", "?"]], "answers": [307]}, {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 305, "+5"], [305, 306, "+1"], [306, 307, "+1"]], "label": "dh"}],
        [{"k": "coins", "bills": [1, 1], "coins": [50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}, "pairs": [["QR 2 and 50 dh", "?"]], "answers": [250]}, {"k": "numberline", "from": 0, "to": 250, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 250, "+50"]], "label": "dh"}],
        [{"k": "coins", "bills": [1], "coins": [10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 10 dh", "?"]], "answers": [110]}, {"k": "numberline", "from": 0, "to": 110, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 110, "+10"]], "label": "dh"}],
        [{"k": "coins", "bills": [5, 1], "coins": [25, 25, 25, 10, 10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 95 dh", "?"]], "answers": [695]}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 625, "+25"], [625, 650, "+25"], [650, 675, "+25"], [675, 685, "+10"], [685, 695, "+10"]], "label": "dh"}],
        [{"k": "coins", "bills": [], "coins": [50, 25, 25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 110, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 100, "+25"], [100, 110, "+10"]], "label": "dh"}],
    ],
    "exit": [
        [{"k": "coins", "bills": [1, 1, 1], "coins": [10, 10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 20 dh", "?"]], "answers": [320]}, {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 310, "+10"], [310, 320, "+10"]], "label": "dh"}],
        [{"k": "coins", "bills": [1, 1, 1, 1], "coins": [5], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 500, "step": 100, "label": "dh"}, "pairs": [["QR 4 and 5 dh", "?"]], "answers": [405]}, {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 400, "+100"], [400, 405, "+5"]], "label": "dh"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
        ({"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4362]}, {"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4362]}),
    ],
    "prereq": [
        ({"k": "coins", "bills": [1], "coins": [50, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[2, "?"]], "answers": [200]}),
        ({"k": "coins", "bills": [], "coins": [10, 10, 10, 1, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "ends", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 31, "+1"], [31, 32, "+1"], [32, 33, "+1"], [33, 34, "+1"]], "label": "dh"}),
        ({"k": "base10", "a": 376, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 376}),
    ],
    "ido": [
        ({"k": "decimalgrid", "shaded": 100}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 234}),
        ({"k": "coins", "bills": [5], "coins": [50, 25, 10, 1, 1], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 87 dh", "?"]], "answers": [587]}),
        ({"k": "coins", "bills": [1], "coins": [10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 10 dh", "?"]], "answers": [110]}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [10, 1, 1, 1], "coins": [5], "grade": 3}, {"k": "numberline", "from": 0, "to": 1400, "step": 100, "labels": "ends", "jumps": [[0, 1000, "+1000"], [1000, 1100, "+100"], [1100, 1200, "+100"], [1200, 1300, "+100"], [1300, 1305, "+5"]], "label": "dh"}),
        ({"k": "coins", "bills": [5, 1, 1], "coins": [10, 10, 10, 10, 1], "grade": 3}, {"k": "pvchart", "digits": 41, "cols": ["T", "O"]}),
    ],
    "youdo": [
        ({"k": "coins", "bills": [], "coins": [50, 5, 1, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 55, "+5"], [55, 56, "+1"], [56, 57, "+1"], [57, 58, "+1"], [58, 59, "+1"]], "label": "dh"}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [10, 10, 10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 30 dh", "?"]], "answers": [630]}),
        ({"k": "coins", "bills": [10, 1], "coins": [50, 10, 10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 1200, "step": 100, "label": "dh"}, "pairs": [["QR 11 and 70 dh", "?"]], "answers": [1170]}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [5, 1, 1], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 7 dh", "?"]], "answers": [307]}),
        ({"k": "coins", "bills": [1, 1], "coins": [50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}, "pairs": [["QR 2 and 50 dh", "?"]], "answers": [250]}),
        ({"k": "coins", "bills": [1], "coins": [10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 10 dh", "?"]], "answers": [110]}),
        ({"k": "coins", "bills": [5, 1], "coins": [25, 25, 25, 10, 10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 95 dh", "?"]], "answers": [695]}),
        ({"k": "coins", "bills": [], "coins": [50, 25, 25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 110, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 100, "+25"], [100, 110, "+10"]], "label": "dh"}),
    ],
    "exit": [
        ({"k": "coins", "bills": [1, 1, 1], "coins": [10, 10], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 20 dh", "?"]], "answers": [320]}),
        ({"k": "coins", "bills": [1, 1, 1, 1], "coins": [5], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 500, "step": 100, "label": "dh"}, "pairs": [["QR 4 and 5 dh", "?"]], "answers": [405]}),
    ],
})
