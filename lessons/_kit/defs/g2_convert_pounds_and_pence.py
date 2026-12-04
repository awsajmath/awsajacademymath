"""Grade 2 · Convert pounds and pence (site title "Convert pounds and pence (US: dollars & cents)"), taught in Qatari
money: riyals (QR) and dirhams (dh).
Sources: WRM Y3 Summer Block 2 (Money) Step 2 teaching slides and its Guide D teaching guide (Curriculum Hub).
QR 1 = 100 dh. Group 100 dh to make each riyal; the dirhams left stay dirhams ("QR 1 and 82 dh"). Riyals and dirhams
to dirhams: the riyals are hundreds, then add the dirhams (QR 2 and 24 dh = 224 dh). Dirhams to riyals and dirhams:
pull out each 100 (645 dh = QR 6 and 45 dh). No decimal points (as in the WRM step). Plain coins labeled "25 dh" and
plain notes. CCSS test type added (gaps_by_lesson.md, MD test Q9, 2.MD.C.8): total a written list of notes and coins
with no pictures. Test formats: 3-option multiple choice, true or false with "Explain", a 2-step compare problem with
a working grid. Year build yb41 (24 Nov)."""
import svg
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, choices, TF, wq, Wm, calc, nc, lines,
                        mc, money_svg, coins_svg, notes_svg, row_of)  # noqa: F401
from defs._k_w09 import trk

G2 = "Grade 2"
C = lambda *v: coins_svg(list(v), grade=G2)
EQ = svg._svg(40, 60, '<text x="20" y="44" font-family="Andika, sans-serif" font-size="44" font-weight="700" text-anchor="middle">=</text>')
CG = lambda *g: coins_svg([list(x) for x in g], grade=G2, sep=46)
M = lambda notes=(), coins=(): money_svg(list(notes), list(coins), grade=G2)
RD = "QR {B} and {B} dh"
PW = lambda whole, parts: svg.part_whole(whole, parts, r=48, gap=30)


def lst(*items):
    """the test format: a written list of notes and coins (no pictures)."""
    return f'<p class="frame">{", ".join(i.replace(" ", "&nbsp;") for i in items)}</p>'


WARM4 = [
    calc("70 + 30 =", "100", "Bonds to 100", "fluency"),
    Wm(wq("Count in 100s.", trk([100, 200, 300, None, None], cell=72, h=60, fs=28)), "400, 500", "Count in 100s: 100, 200, 300, ___, ___", "Count in 100s", "last month"),
    Wm(big("3 hundreds, 4 tens and 5 ones = {B}"), "345", "3 hundreds, 4 tens and 5 ones = ___", "Place value", "last term"),
    Wm(big("4 × 5 = {B}"), "20", "4 × 5 = ___", "Multiplication", "last week"),
]

L = dict(
    id="G2_Convert_pounds_and_pence", warm_h=30, check_h=46,
    tools=["coins", "partwhole", "hundred", "pvchart"],
    grade=G2,
    title="Convert riyals and dirhams",
    slug="g2-convert-pounds-and-pence-us-dollars-cents",  # old title "Convert pounds and pence (US: dollars & cents)": the slug keeps the live URL
    ican="I can change riyals and dirhams into dirhams, and back.",
    ccss="2.MD.C.8",
    wrm="WRM Year 3 · Summer Block 2 · Step 2",
    prereq=[
        dict(q=big("50 + {B} = 100"), a="50", slide="50 + ___ = 100"),
        dict(q=wq("How much money?", C(50, 25, 10)) + fr("{B} dh"), a="85 dh", slide="How much money? 50 dh, 25 dh, 10 dh"),
        dict(q=wq("Complete the part-whole model.", PW(100, [45, None])), a="55", slide="100 is 45 and ___."),
    ],
    intro=dict(
        vocab=[("riyal", "QR 1 is 100 dirhams"), ("dirham", "dh: the smaller unit"), ("convert", "write it a new way, same value")],
        # each group of coins = QR 1 on its own row (audit: both groups beside one QR 1 note read as 200 dh = QR 1)
        svg=svg.stack(row_of([CG((50, 50)), EQ, notes_svg([1], w=110, h=60)], 24), row_of([CG((25, 25, 25, 25)), EQ, notes_svg([1], w=110, h=60)], 24), gap=18),
        rule="QR 1 = 100 dh. Each 100 dh makes 1 riyal. The dirhams left stay dirhams.",
        stem="There are ___ riyals and ___ dirhams. That is ___ dirhams.",
    ),
    ido=[
        dict(prompt="Circle coins that make QR 1. How much money is there?", svg=C(50, 25, 25, 50, 10, 10, 1, 1),
             work=fr(RD), a="QR 1 and 72 dh",
             notes="Circle 50, 25, 25: 100 dh, that is QR 1. Count what is left: 50, 60, 70, 71, 72 dh. QR 1 and 72 dh."),
        dict(prompt="Convert QR 1 and 65 dh to dirhams.", svg=PW(None, ["100 dh", "65 dh"]), work=fr("QR 1 and 65 dh = {B} dh"), a="165 dh",
             notes="QR 1 is 100 dh. 100 + 65 = 165. The riyal is the hundreds digit."),
    ],
    wedo=[
        dict(prompt="How much money? Write it 2 ways.", work=lst("QR 1", "QR 1", "25 dh", "25 dh", "10 dh", "5 dh", "1 dh") + fr(RD) + fr("That is {B} dh."),
             a="QR 2 and 66 dh = 266 dh", notes="Notes first: QR 2. Coins: 25, 50, 60, 65, 66 dh. QR 2 and 66 dh is 200 + 66 = 266 dh."),
        dict(prompt="Convert QR 3 and 7 dh to dirhams.", work=fr("QR 3 and 7 dh = {B} dh"), a="307 dh",
             notes="QR 3 is 300 dh. 300 + 7 = 307. There are no tens: write 0 in the tens."),
        dict(prompt="Which is equal to 150 dh? Circle.", work=mc(["QR 1 and 50 dh", "QR 15", "QR 1 and 5 dh"]), a="a) QR 1 and 50 dh",
             notes="150 is 1 hundred and 50: QR 1 and 50 dh."),
        dict(prompt="Tiny says: “QR 5 and 1 dh = 51 dh.” True or false? Explain.", work=TF + fr("QR 5 and 1 dh = {B} dh") + fr("I know because ___.") + lines(1),
             a="False. QR 5 is 500 dh, so it is 501 dh.", notes="QR 5 is 500 dh, not 50. 500 + 1 = 501 dh. False."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert to dirhams.", work=fr("QR 3 and 52 dh = {B} dh"), a="352 dh"),
        dict(stars=1, prompt="Convert to riyals and dirhams.", work=fr("718 dh = " + RD), a="QR 7 and 18 dh"),
        dict(stars=1, prompt="How much money? Write it 2 ways.", svg=C(50, 50, 25, 25, 10), work=fr("{B} dh") + fr(RD), a="160 dh = QR 1 and 60 dh"),
        dict(stars=2, prompt="How much money? Write it 2 ways.", work=lst("QR 5", "QR 1", "50 dh", "25 dh", "10 dh", "1 dh") + fr(RD) + fr("That is {B} dh."),
             a="QR 6 and 86 dh = 686 dh"),
        dict(stars=2, prompt="Convert to riyals and dirhams.", work=fr("409 dh = " + RD), a="QR 4 and 9 dh"),
        dict(stars=2, prompt="Which is equal to QR 5 and 50 dh? Circle.", work=mc(["505 dh", "550 dh", "5,050 dh"]), a="b) 550 dh"),
        dict(stars=3, prompt="Crayons cost QR 1 and 65 dh. A game costs 650 dh. Which costs more? How much more?",
             work=True, multistep=True, a="The game. 165 dh and 650 dh: 650 − 165 = 485 dh more (QR 4 and 85 dh)."),
        dict(stars=3, prompt="How many 50 dh coins make QR 3? Explain.", svg=C(50), work=fr("{B} coins") + fr("I know because ___.") + lines(1),
             a="6 coins. 2 coins make QR 1, so QR 3 needs 3 × 2 = 6."),
    ],
    exit=[
        dict(wide=True, prompt="Convert QR 2 and 24 dh to dirhams.", work=fr("QR 2 and 24 dh = {B} dh"), a="224 dh"),
        dict(wide=True, prompt="Convert 645 dh to riyals and dirhams.", work=fr("645 dh = " + RD), a="QR 6 and 45 dh"),
    ],
)
L["student_intro"] = "In this lesson we will convert money. QR 1 is 100 dirhams."
finish_warm(L, WARM4, "Use base 10 tens for box 1, a hundred chart for box 2, place value counters for box 3 and an array for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 2 · Step 2 · Convert pounds and pence (taught as riyals and dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1cGMndHx-Vj7zORlpLlENs5w5B13fcXzT/view"
L["guide"] = guide(
    one="QR 1 = 100 dh, so each group of 100 dirhams makes 1 riyal and the dirhams left stay dirhams: “There are ___ riyals and ___ dirhams.”",
    dnm="QR 1 is 100 dh, not 10 dh. Riyals to dirhams: the riyals are the hundreds, then add the dirhams. Dirhams to riyals: pull out each 100.",
    model="Coins circled in groups of 100 dh; a part-whole model with a riyals part and a dirhams part; a place value chart (H T O).",
    avoid="Decimal points (QR 2.24): write “QR 2 and 24 dh”. Treating riyals and dirhams as one number (QR 5 and 1 dh = 51 dh).",
    strands=["bonds to 100 (fluency)", "count in 100s (last month)", "place value (last term)", "multiplication (last week)"],
    checks=["50 + 50 = 100.", "50 + 25 + 10 = 85 dh.", "100 is 45 and 55."],
    gate="if a student cannot say QR 1 = 100 dh, stop: build 100 dh with coins (2 × 50 dh, 4 × 25 dh) until they can (instructional assistant pre-teach).",
    vocab=[("riyal", "QR 1 is 100 dirhams"), ("dirham", "dh: the smaller unit"), ("convert", "write it a new way, same value")],
    words=["“How many dirhams make QR 1?”", "“Circle 100 dh. That is 1 riyal.”", "“What is left? Those stay dirhams.”", "“The riyals are the hundreds.”"],
    routine="Circle each 100 dh, count the riyals, name the dirhams left, say it 2 ways.",
    route=["Build QR 1 = 100 dh with coins.", "Make 100 dh different ways.", "Circle 100 dh in a set: count the riyals.", "Name the dirhams left.",
           "Riyals and dirhams to dirhams: hundreds, then add.", "Dirhams to riyals and dirhams: pull out each 100."],
    ido_watch=["<b>Writes QR 1 and 5 dh as 15 dh:</b> “QR 1 is 100 dh. 100 + 5 = 105.”", "<b>Loses the dirhams left:</b> “What is left after QR 1?”"],
    talk="Partner A says an amount in riyals and dirhams. Partner B says it in dirhams. Swap.",
    wedo_watch=["<b>Writes 37 dh for QR 3 and 7 dh:</b> “QR 3 is 300 dh. Use a place value chart.”", "<b>Agrees with Tiny:</b> “How many dirhams is QR 5?”"],
    stuck="Use a place value chart: riyals go in the hundreds, dirhams in the tens and ones.",
    indep="Check every student's first ★ problem within 2 minutes. Play coins, notes and place value charts on the tables. Read each question aloud.",
    skip="Protect: QR 1 = 100 dh and converting both ways. Leave the crayons and game problem until converting is secure.",
    exits=["224 dh: riyals and dirhams to dirhams.", "QR 6 and 45 dh: dirhams to riyals and dirhams."],
    show="Show 409 dh. “Is it QR 4 and 90 dh? How do you know?” (4 hundreds, 0 tens, 9 ones: QR 4 and 9 dh.)",
    stems="“There are ___ riyals and ___ dirhams.” “QR ___ and ___ dh = ___ dh.”",
    support="Play coins and QR 1 notes, a place value chart, part-whole mats, a hundred chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, dirham, convert.",
                      point="QR 1 and 100 dh have the same value, so we can write money 2 ways. Each 100 dh is 1 riyal.",
                      ell="Hold up a QR 1 note and 2 coins of 50 dh: “same value”. Say “convert” and swap them. Students echo each word.",
                      student="“QR 1 and 65 dh is 165 dh.” Rehearse: choral, partner, on your own.",
                      tier2="Put riyals in the hundreds column and dirhams in the tens and ones of a place value chart. Read the number.",
                      watch="Students who think QR 1 is 10 dh. Response: “Count the coins that make QR 1: 100.”")

CO = lambda notes=(), coins=(), **k: {"k": "coins", "bills": list(notes), "coins": list(coins), "grade": G2, **k}
PV = lambda n: {"k": "pvchart", "digits": n, "cols": ["H", "T", "O"]}
attach(L, {
    "prereq": [
        N("In this problem we find a bond to 100.", "5 + 5 = 10, so 50 + 50 = 100.", ["5 + 5 = 10.", "50 + 50 = 100."], "Frame: “50 and 50 make 100.”",
          "Use base 10 tens.", "Writing 5. Response: “Count in tens.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 100, "+50"]]}]),
        N("In this problem we count coins.", "Start with the greatest coin: 50, 75, 85.", ["50.", "75.", "85."], "Frame: “There are 85 dirhams.”",
          "Touch each coin.", "Writing 3. Response: “What is each coin worth?”", tools=[CO((), (50, 25, 10))]),
        N("In this problem we complete a part-whole model.", "100 is the whole; 45 and 55 make 100.", ["Whole: 100.", "Part: 45.", "45 + 55 = 100."], "Frame: “100 is 45 and 55.”",
          "Use a hundred chart.", "Writing 65. Response: “Count on from 45.”",
          stuck="Gate: if QR 1 = 100 dh is not secure, build it with coins first.", tools=[{"k": "partwhole", "whole": 100, "parts": [45, "?"]}]),
    ],
    "ido": [
        N("In this problem we find QR 1 in a set.", "100 dh makes QR 1; the dirhams left stay dirhams.", ["Circle 50, 25, 25: QR 1.", "Count the rest: 72 dh.", "QR 1 and 72 dh."],
          "Frame: “There is 1 riyal and 72 dirhams.”", "Sort real coins into a 100 dh pile.", "Writing 172 riyals. Response: “Which part is riyals?”",
          say="“Circle 100 dh. That is 1 riyal.”", student="“There is QR 1 and 72 dh.”", tools=[CO((), (50, 25, 25, 50, 10, 10, 1, 1))]),
        N("In this problem we convert to dirhams.", "QR 1 is 100 dh; add the 65 dh: 165 dh.", ["QR 1 = 100 dh.", "100 + 65 = 165.", "165 dh."],
          "Frame: “QR 1 and 65 dh is 165 dh.”", "Put 1 in the hundreds of a place value chart.", "Writing 65 or 1,065. Response: “QR 1 is 100 dh.”",
          say="“The riyals are the hundreds.”", tools=[PV(165)]),
    ],
    "wedo": [
        N("In this problem we total a written list.", "Notes first, then coins greatest first, then say it 2 ways.", ["QR 1, QR 1: QR 2.", "25, 50, 60, 65, 66 dh.", "QR 2 and 66 dh = 266 dh."],
          "Point to each word: riyal or dirham?", "Cross out each item as you count it.", "Writing 68 (counting every item as the same). Response: “Notes first, then coins.”",
          reveals="Assessment format: a written list, no pictures.", tools=[CO((1, 1), (25, 25, 10, 5, 1))]),
        N("In this problem there are no tens.", "QR 3 is 300 dh; 300 + 7 = 307.", ["QR 3 = 300 dh.", "Add 7.", "307 dh."], "Frame: “QR 3 and 7 dh is 307 dh.”",
          "Use a place value chart: 0 tens.", "Writing 37. Response: “How many dirhams is QR 3?”", tools=[PV(307)]),
        N("In this problem we choose the match.", "150 is 1 hundred and 50: QR 1 and 50 dh.", ["150 = 100 + 50.", "QR 1 and 50 dh.", "Circle a."], "Read each choice aloud.",
          "Use a place value chart.", "Circling QR 15. Response: “QR 15 is 1,500 dh.”", tools=[PV(150)]),
        N("In this problem we check Tiny.", "QR 5 is 500 dh, so QR 5 and 1 dh is 501 dh: false.", ["QR 5 = 500 dh.", "500 + 1 = 501.", "False."],
          "Frame: “False. It is 501 dh because ___.”", "Build it on a place value chart.", "Saying true. Response: “How many dirhams is QR 5?”", tools=[PV(501)]),
    ],
    "youdo": [
        N("In this problem we convert to dirhams.", "QR 3 is 300 dh; 300 + 52 = 352.", ["QR 3 = 300 dh.", "Add 52.", "352 dh."], "Frame: “QR 3 and 52 dh is 352 dh.”",
          "Use a place value chart.", "Writing 55. Response: “QR 3 is 300 dh.”", tell="“The riyals are the hundreds.”", tools=[PV(352)]),
        N("In this problem we convert to riyals and dirhams.", "718 is 7 hundreds and 18.", ["7 hundreds: QR 7.", "18 left.", "QR 7 and 18 dh."], "Frame: “718 dh is QR 7 and 18 dh.”",
          "Use a place value chart.", "Writing QR 71 and 8 dh. Response: “How many hundreds?”", tell="“Pull out each 100.”", tools=[PV(718)]),
        N("In this problem we count coins.", "50, 100, 125, 150, 160: 160 dh = QR 1 and 60 dh.", ["Count greatest first.", "160 dh.", "QR 1 and 60 dh."],
          "Frame: “There is QR 1 and 60 dh.”", "Circle 100 dh first.", "Writing QR 160. Response: “Which part makes QR 1?”", tell="“Circle 100 dh first.”",
          tools=[CO((), (50, 50, 25, 25, 10))]),
        N("In this problem we total a written list.", "Notes: QR 6. Coins: 50, 75, 85, 86 dh. QR 6 and 86 dh = 686 dh.", ["Notes first: QR 6.", "Coins: 86 dh.", "686 dh."],
          "Point to each: riyal or dirham?", "Cross out each item.", "Adding all numbers to 92. Response: “Riyals and dirhams are different.”",
          tell="“Count the notes first. Then the coins.”", tools=[CO((5, 1), (50, 25, 10, 1))]),
        N("In this problem there are no tens.", "409 is 4 hundreds, 0 tens, 9 ones: QR 4 and 9 dh.", ["4 hundreds: QR 4.", "9 left.", "QR 4 and 9 dh."],
          "Frame: “409 dh is QR 4 and 9 dh.”", "Use a place value chart.", "Writing QR 4 and 90 dh. Response: “How many tens?”", tell="“Check the tens digit.”", tools=[PV(409)]),
        N("In this problem we choose the match.", "QR 5 is 500 dh; 500 + 50 = 550.", ["QR 5 = 500 dh.", "Add 50.", "Circle b."], "Read each choice aloud.",
          "Use a place value chart.", "Circling 505. Response: “Is it 50 dh or 5 dh?”", tell="“Convert first. Then circle.”", tools=[PV(550)]),
        N("In this problem we compare 2 prices.", "Two steps: convert both to dirhams, then compare and subtract.", ["QR 1 and 65 dh = 165 dh.", "650 dh is more.", "650 − 165 = 485 dh."],
          "Frame: “The ___ costs more. It is ___ more.”", "Use a place value chart for each price.", "Saying the crayons (165 looks like 1 and 65). Response: “Convert both first.”",
          tell="“Step 1: convert. Step 2: compare.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[PV(165), PV(650)]),
        N("In this problem we count 50 dh coins.", "2 coins make QR 1, so QR 3 needs 6.", ["2 coins = QR 1.", "QR 3: 2, 4, 6.", "6 coins."],
          "Frame: “6 coins, because 2 coins make QR 1.”", "Use play coins.", "Writing 3. Response: “How many 50 dh coins make QR 1?”",
          tell="“Start with QR 1.”", reveals="Reasons with QR 1 = 100 dh. Skip if overloaded.", tools=[CO((), (50,) * 6)]),
    ],
    "exit": [
        N("In this problem we convert to dirhams.", "224 dh.", ["QR 2 = 200 dh.", "Add 24."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 26. Note it.", reveals="Riyals and dirhams to dirhams."),
        N("In this problem we convert to riyals and dirhams.", "QR 6 and 45 dh.", ["6 hundreds: QR 6.", "45 left."], "Read the question aloud.", "Read aloud.",
          "Writing QR 64 and 5 dh. Note it for tomorrow.", reveals="Dirhams to riyals and dirhams."),
    ],
})
from defs._yb19 import keep_amounts
keep_amounts(L)
finish(L)


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


def _to_dh(r, d):
    t = r * 100 + d
    return S([f"Swap each QR 1 note for 100 dh (2 coins of 50 dh): {r} hundreds.", f"Put {r} hundreds counters and {d} dh on a H T O chart.", f"Read the chart: {t} dh."],
             [f"Part-whole: whole ?, parts {r * 100} dh and {d} dh.", f"Write {r * 100} + {d} = {t}."],
             f"“QR 1 is 100 dh, so QR {r} is {r * 100} dh. Then we add the {d} dh.”", [PV(t), CO((1,) * r, ())])


def _to_qr(t):
    r, d = divmod(t, 100)
    return S([f"Build {t} on a H T O chart with counters.", f"Each hundreds counter is QR 1: {r} riyals.", f"The tens and ones stay dirhams: {d} dh."],
             [f"Draw {r} squares labeled 100 dh, then the {d} dh left.", f"Write {t} dh = QR {r} and {d} dh."],
             f"“Each 100 dh makes 1 riyal. What is left stays dirhams.”", [PV(t)])


_add_support(L, {
    "prereq": [S(["Take 5 tens rods. Add rods until you have 10 rods.", "Count the rods you added: 5 tens is 50."], ["Number line 0 to 100 in tens. Jump from 50 to 100."],
                 "“5 tens and 5 tens make 10 tens: 100.”", [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 100, "+50"]]}]),
               S(["Lay out 50 dh, 25 dh and 10 dh coins.", "Count on from the greatest: 50, 75, 85."], ["Number line: start at 50, jump 25, then jump 10."],
                 "“We count the value of each coin, not how many coins.”", [CO((), (50, 25, 10))]),
               S(["Count 45 on a hundred chart.", "Count on to 100 in tens and ones: 55."], ["Bar: 100 split into 45 and ?.", "Count on from 45: 55, 95, 100... 55 more."],
                 "“45 and 55 make 100.”", [{"k": "partwhole", "whole": 100, "parts": [45, "?"]}, {"k": "hundred", "shade": list(range(1, 46))}])],
    "ido": [S(["Lay out the 8 coins.", "Push 50, 25 and 25 together: 100 dh. Swap them for a QR 1 note.", "Count the rest: 50, 60, 70, 71, 72 dh."],
              ["Draw the coins. Ring 100 dh.", "Write QR 1 and 72 dh."], "“100 dh and QR 1 are the same value.”", [CO((), (50, 25, 25, 50, 10, 10, 1, 1))]),
            _to_dh(1, 65)],
    "wedo": [S(["Lay out QR 1, QR 1, 25, 25, 10, 5 and 1 dh.", "Count the notes: QR 2. Count the coins: 66 dh.", "Swap the notes for 200 dh: 266 dh."],
               ["Write the list. Cross out each item as you count it.", "Write QR 2 and 66 dh = 266 dh."], "“Notes first, then coins. QR 2 is 200 dh.”", [CO((1, 1), (25, 25, 10, 5, 1))]),
             _to_dh(3, 7), _to_qr(150), _to_dh(5, 1)],
    "youdo": [_to_dh(3, 52), _to_qr(718),
              S(["Lay out 50, 50, 25, 25 and 10 dh.", "Push 50 and 50 together: QR 1.", "Count the rest: 25, 50, 60 dh."], ["Draw the coins. Ring 100 dh.", "Write 160 dh = QR 1 and 60 dh."],
                "“Each 100 dh makes QR 1.”", [CO((), (50, 50, 25, 25, 10))]),
              S(["Lay out QR 5, QR 1 and the coins 50, 25, 10, 1 dh.", "Notes: QR 6. Coins: 86 dh.", "QR 6 is 600 dh: 686 dh."], ["Cross out each item as you count.", "Write QR 6 and 86 dh = 686 dh."],
                "“Notes are riyals. Coins are dirhams.”", [CO((5, 1), (50, 25, 10, 1))]),
              _to_qr(409), _to_dh(5, 50),
              S(["Build 165 dh and 650 dh on 2 place value charts.", "Compare the hundreds: 6 is more than 1.", "Count on from 165 to 650: 485 dh."],
                ["Bar model: 650 on top, 165 below, ? is the difference.", "Number line from 165 to 650: jump 35, 400, 50."], "“Change both to dirhams first. Then compare.”",
                [PV(165), PV(650), {"k": "barmodel", "mode": "compare", "bars": [{"label": "game", "value": 650}, {"label": "crayons", "value": 165}], "diff": "?", "answer": 485, "unit": "dh"}]),
              S(["Put 2 coins of 50 dh together: QR 1.", "Make QR 1 three times.", "Count the coins: 6."], ["Draw 3 rings. Put 2 coins of 50 dh in each.", "Count the coins: 2, 4, 6."],
                "“2 coins make QR 1, so 3 riyals need 3 groups of 2.”", [CO((), (50,) * 6), {"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "coins"}])],
    "exit": [_to_dh(2, 24), _to_qr(645)],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we find a bond to 100.", steps=["Say 7 + 3 = 10.", "So 7 tens + 3 tens = 10 tens.", "Write 100."],
          point="7 and 3 make 10, so 7 tens and 3 tens make 10 tens, which is 100.", ell="Frame: “70 and 30 make 100.”", tier2="Use base 10 rods.",
          watch="Writing 10. Response: “10 tens is 100.”", tools=[{"k": "bundles", "tens": 10, "ones": 0}],
          support=S(["Take 7 tens rods and 3 tens rods.", "Count in tens: 100."], ["Draw 10 sticks: 7 and 3.", "Count in tens: 100."], "“10 tens is 100.”",
                    [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}])),
    _gd_s(intro="In this box we count in 100s.", steps=["Read 100, 200, 300.", "Add 1 hundred each time.", "Write 400, 500."],
          point="Each step adds 1 hundred, so the hundreds digit goes up by 1.", ell="Choral count in 100s.", tier2="Use a hundreds counter for each step.",
          watch="Writing 310. Response: “Add 1 hundred, not 1 ten.”", tools=[{"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all", "marks": [400, 500]}],
          support=S(["Lay down hundreds flats one at a time.", "Count: 100, 200, 300, 400, 500."], ["Number line 0 to 500 in 100s. Jump 5 times."],
                    "“Each flat is 1 hundred.”", [PV(500)])),
    _gd_s(intro="In this box we write a 3-digit number.", steps=["3 hundreds: write 3.", "4 tens: write 4.", "5 ones: write 5. 345."],
          point="Each digit tells how many in its column.", ell="Point and say “hundreds, tens, ones”.", tier2="Build it with place value counters.",
          watch="Writing 30045. Response: “3 columns, 3 digits.”", tools=[PV(345)],
          support=S(["Put 3 hundreds, 4 tens and 5 ones counters on the chart.", "Read it: 345."], ["Draw a H T O chart. Write 3, 4, 5."], "“Each digit fills one column.”", [PV(345)])),
    _gd_s(intro="In this box we multiply: 4 groups of 5.", steps=["Count in 5s 4 times.", "5, 10, 15, 20.", "Write 20."],
          point="4 × 5 is 4 equal groups of 5.", ell="Frame: “4 groups of 5 is ___.”", tier2="Use an array of 4 rows of 5.",
          watch="Writing 9. Response: “× means groups of.”", tools=[{"k": "array", "rows": 4, "cols": 5}],
          support=S(["Make 4 rows of 5 counters.", "Count in 5s: 20."], ["Draw 4 rows of 5 dots.", "Count each row: 5, 10, 15, 20."], "“4 rows of 5 is 20.”",
                    [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Notes and coins first (100 dh in 1 note), then the place value chart, then the number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 10, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}, {"k": "base10", "a": 70, "b": 30, "op": "+"}],
        [{"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all", "marks": [400, 500]}, {"k": "pvchart", "digits": 500, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 500, "op": "show"}],
        [{"k": "pvchart", "digits": 345, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 345, "op": "show"}, {"k": "arrowcards", "n": 345, "split": True}],
        [{"k": "array", "rows": 4, "cols": 5}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "grid", "cols": 5, "rows": 4}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 50}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 100, "+50"]]}],
        [{"k": "coins", "bills": [], "coins": [50, 25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "labels": [50, 75, 85], "jumps": [[50, 75, "+25"], [75, 85, "+10"]]}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 1, "labels": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45], "jumps": [[1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"], [15, 16, "+1"], [16, 17, "+1"], [17, 18, "+1"], [18, 19, "+1"], [19, 20, "+1"], [20, 21, "+1"], [21, 22, "+1"], [22, 23, "+1"], [23, 24, "+1"], [24, 25, "+1"], [25, 26, "+1"], [26, 27, "+1"], [27, 28, "+1"], [28, 29, "+1"], [29, 30, "+1"], [30, 31, "+1"], [31, 32, "+1"], [32, 33, "+1"], [33, 34, "+1"], [34, 35, "+1"], [35, 36, "+1"], [36, 37, "+1"], [37, 38, "+1"], [38, 39, "+1"], [39, 40, "+1"], [40, 41, "+1"], [41, 42, "+1"], [42, 43, "+1"], [43, 44, "+1"], [44, 45, "+1"]]}, {"k": "partwhole", "whole": 100, "parts": [45, "?"]}, {"k": "hundred", "shade": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45]}],
    ],
    "ido": [
        [{"k": "coins", "bills": [], "coins": [50, 25, 25, 50, 10, 10, 1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 172, "step": 1, "labels": [50, 75, 100, 150, 160, 170, 171, 172], "jumps": [[50, 75, "+25"], [75, 100, "+25"], [100, 150, "+50"], [150, 160, "+10"], [160, 170, "+10"], [170, 171, "+1"], [171, 172, "+1"]]}],
        [{"k": "coins", "bills": [1], "coins": [], "grade": "Grade 2"}, {"k": "pvchart", "digits": 165, "cols": ["H", "T", "O"]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}, "pairs": [[1, 100]]}],
    ],
    "wedo": [
        [{"k": "coins", "bills": [1, 1], "coins": [25, 25, 10, 5, 1], "grade": "Grade 2"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}, "pairs": [[2, 200]]}, {"k": "numberline", "from": 0, "to": 66, "step": 1, "labels": [0, 25, 50, 60, 65, 66], "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"], [65, 66, "+1"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [], "grade": "Grade 2"}, {"k": "pvchart", "digits": 307, "cols": ["H", "T", "O"]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [[3, 300]]}],
        [{"k": "pvchart", "digits": 150, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 150, "op": "show"}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [], "grade": "Grade 2"}, {"k": "pvchart", "digits": 501, "cols": ["H", "T", "O"]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [[5, 500]]}],
    ],
    "youdo": [
        [{"k": "coins", "bills": [1, 1, 1], "coins": [], "grade": "Grade 2"}, {"k": "pvchart", "digits": 352, "cols": ["H", "T", "O"]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [[3, 300]]}],
        [{"k": "pvchart", "digits": 718, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 718, "op": "show"}],
        [{"k": "coins", "bills": [], "coins": [50, 50, 25, 25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 160, "step": 5, "labels": [50, 100, 125, 150, 160], "jumps": [[50, 100, "+50"], [100, 125, "+25"], [125, 150, "+25"], [150, 160, "+10"]]}],
        [{"k": "coins", "bills": [5, 1], "coins": [50, 25, 10, 1], "grade": "Grade 2"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [[6, 600]]}, {"k": "numberline", "from": 0, "to": 86, "step": 1, "labels": [0, 50, 75, 85, 86], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 86, "+1"]], "label": "dirhams"}],
        [{"k": "pvchart", "digits": 409, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 409, "op": "show"}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [], "grade": "Grade 2"}, {"k": "pvchart", "digits": 550, "cols": ["H", "T", "O"]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [[5, 500]]}],
        [{"k": "pvchart", "digits": 165, "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "game", "value": 650}, {"label": "crayons", "value": 165}], "diff": "?", "answer": 485, "unit": "dh"}],
        [{"k": "coins", "bills": [], "coins": [50, 50, 50, 50, 50, 50], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 300, "step": 5, "labels": [50, 100, 150, 200, 250, 300], "jumps": [[50, 100, "+50"], [100, 150, "+50"], [150, 200, "+50"], [200, 250, "+50"], [250, 300, "+50"]]}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "coins"}],
    ],
    "exit": [
        [{"k": "coins", "bills": [1, 1], "coins": [], "grade": "Grade 2"}, {"k": "pvchart", "digits": 224, "cols": ["H", "T", "O"]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}, "pairs": [[2, 200]]}],
        [{"k": "pvchart", "digits": 645, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 645, "op": "show"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 70, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 70}], {"k": "bundles", "tens": 10, "ones": 0}),
        ([{"k": "base10", "a": 500, "op": "show"}, {"k": "pvchart", "digits": 500}], {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all", "marks": [400, 500]}),
        ({"k": "pvchart", "digits": 345, "cols": ["H", "T", "O"]}, [{"k": "base10", "a": 345, "op": "show"}, {"k": "pvchart", "digits": 345, "cols": ["H", "T", "O"]}]),
        ({"k": "array", "rows": 4, "cols": 5}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 100, "+50"]]}, {"k": "pvchart", "digits": 50}),
        ({"k": "coins", "bills": [], "coins": [50, 25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "labels": [50, 75, 85], "jumps": [[50, 75, "+25"], [75, 85, "+10"]]}),
        ({"k": "partwhole", "whole": 100, "parts": [45, "?"]}, {"k": "hundred", "shade": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45]}),
    ],
    "ido": [
        ({"k": "coins", "bills": [], "coins": [50, 25, 25, 50, 10, 10, 1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 172, "step": 1, "labels": [50, 75, 100, 150, 160, 170, 171, 172], "jumps": [[50, 75, "+25"], [75, 100, "+25"], [100, 150, "+50"], [150, 160, "+10"], [160, 170, "+10"], [170, 171, "+1"], [171, 172, "+1"]]}),
        ({"k": "pvchart", "digits": 165, "cols": ["H", "T", "O"]}, {"k": "coins", "bills": [1], "coins": [], "grade": "Grade 2"}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [1, 1], "coins": [25, 25, 10, 5, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 66, "step": 1, "labels": [0, 25, 50, 60, 65, 66], "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"], [65, 66, "+1"]], "label": "dirhams"}),
        ({"k": "pvchart", "digits": 307, "cols": ["H", "T", "O"]}, {"k": "coins", "bills": [1, 1, 1], "coins": [], "grade": "Grade 2"}),
        ({"k": "pvchart", "digits": 150, "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 150, "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": 501, "cols": ["H", "T", "O"]}, {"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [], "grade": "Grade 2"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 352, "cols": ["H", "T", "O"]}, {"k": "coins", "bills": [1, 1, 1], "coins": [], "grade": "Grade 2"}),
        ({"k": "pvchart", "digits": 718, "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 718, "cols": ["H", "T", "O"]}),
        ({"k": "coins", "bills": [], "coins": [50, 50, 25, 25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 160, "step": 5, "labels": [50, 100, 125, 150, 160], "jumps": [[50, 100, "+50"], [100, 125, "+25"], [125, 150, "+25"], [150, 160, "+10"]]}),
        ({"k": "coins", "bills": [5, 1], "coins": [50, 25, 10, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 86, "step": 1, "labels": [0, 50, 75, 85, 86], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 86, "+1"]], "label": "dirhams"}),
        ({"k": "pvchart", "digits": 409, "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 409, "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": 550, "cols": ["H", "T", "O"]}, {"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [], "grade": "Grade 2"}),
        ({"k": "pvchart", "digits": 165, "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "game", "value": 650}, {"label": "crayons", "value": 165}], "diff": "?", "answer": 485, "unit": "dh"}),
        ({"k": "coins", "bills": [], "coins": [50, 50, 50, 50, 50, 50], "grade": "Grade 2"}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "coins"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 224, "cols": ["H", "T", "O"]}, {"k": "coins", "bills": [1, 1], "coins": [], "grade": "Grade 2"}),
        ({"k": "pvchart", "digits": 645, "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 645, "cols": ["H", "T", "O"]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 + 30 with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [399, 400, 401], 'answer': 400, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 400, 500', tool={'k': 'numberline', 'from': 0, 'to': 500, 'step': 100, 'labels': 'all', 'marks': [400, 500]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[344, 345, 346], answer=345, correct_when='Shows 345 (number cards, arrow cards or base ten): 345', tool={'k': 'pvchart', 'digits': 345, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'pvchart', 'digits': 50}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['75 dh', '85 dh', '95 dh'], answer='85 dh', correct_when='Points to or taps 85 dh: 85 dh', tool={'k': 'coins', 'bills': [], 'coins': [50, 25, 10], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): 55', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 1, 'labels': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45], 'jumps': [[1, 2, '+1'], [2, 3, '+1'], [3, 4, '+1'], [4, 5, '+1'], [5, 6, '+1'], [6, 7, '+1'], [7, 8, '+1'], [8, 9, '+1'], [9, 10, '+1'], [10, 11, '+1'], [11, 12, '+1'], [12, 13, '+1'], [13, 14, '+1'], [14, 15, '+1'], [15, 16, '+1'], [16, 17, '+1'], [17, 18, '+1'], [18, 19, '+1'], [19, 20, '+1'], [20, 21, '+1'], [21, 22, '+1'], [22, 23, '+1'], [23, 24, '+1'], [24, 25, '+1'], [25, 26, '+1'], [26, 27, '+1'], [27, 28, '+1'], [28, 29, '+1'], [29, 30, '+1'], [30, 31, '+1'], [31, 32, '+1'], [32, 33, '+1'], [33, 34, '+1'], [34, 35, '+1'], [35, 36, '+1'], [36, 37, '+1'], [37, 38, '+1'], [38, 39, '+1'], [39, 40, '+1'], [40, 41, '+1'], [41, 42, '+1'], [42, 43, '+1'], [43, 44, '+1'], [44, 45, '+1']]}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 1 and 62 dh', 'QR 1 and 72 dh', 'QR 1 and 82 dh'], answer='QR 1 and 72 dh', correct_when='Points to or taps QR 1 and 72 dh: QR 1 and 72 dh', tool={'k': 'coins', 'bills': [], 'coins': [50, 25, 25, 50, 10, 10, 1, 1], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['155 dh', '165 dh', '175 dh'], answer='165 dh', correct_when='Points to or taps 165 dh: 165 dh', tool={'k': 'coins', 'bills': [1], 'coins': [], 'grade': 'Grade 2'}),
    ],
    "wedo": [
        dict(mode='say', prompt='QR 1, QR 1, 25 dh, 25 dh, 10 dh, 5 dh and 1 dh: tell me how much money in dirhams.', frame='It is ___ dh.', correct_when='Says it (or points while the adult says it): QR 2 and 66 dh = 266 dh', tool={'k': 'coins', 'bills': [1, 1], 'coins': [25, 25, 10, 5, 1], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['297 dh', '307 dh', '317 dh'], answer='307 dh', correct_when='Points to or taps 307 dh: 307 dh', tool={'k': 'coins', 'bills': [1, 1, 1], 'coins': [], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the one that is equal to 150 dh.', choices=['QR 1 and 50 dh', 'QR 15', 'QR 1 and 5 dh'], answer='QR 1 and 50 dh', correct_when='Points to a) QR 1 and 50 dh', tool={'k': 'pvchart', 'digits': 150, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. QR 5 is 500 dh, so it is 501 dh.', tool={'k': 'coins', 'bills': [1, 1, 1, 1, 1], 'coins': [], 'grade': 'Grade 2'}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['342 dh', '352 dh', '362 dh'], answer='352 dh', correct_when='Points to or taps 352 dh: 352 dh', tool={'k': 'coins', 'bills': [1, 1, 1], 'coins': [], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 7 and 8 dh', 'QR 7 and 18 dh', 'QR 7 and 28 dh'], answer='QR 7 and 18 dh', correct_when='Points to or taps QR 7 and 18 dh: QR 7 and 18 dh', tool={'k': 'pvchart', 'digits': 718, 'cols': ['H', 'T', 'O']}),
        dict(mode='tap', card='word', prompt='The coins are 50 dh, 50 dh, 25 dh, 25 dh and 10 dh: point to how much money.', choices=['150 dh', '160 dh', '170 dh'], answer='160 dh', correct_when='Points to or taps 160 dh: 160 dh = QR 1 and 60 dh', tool={'k': 'coins', 'bills': [], 'coins': [50, 50, 25, 25, 10], 'grade': 'Grade 2'}),
        dict(mode='say', prompt='QR 5, QR 1, 50 dh, 25 dh, 10 dh and 1 dh: tell me how much money, 2 ways.', frame='It is QR ___ and ___ dh, or ___ dh.', correct_when='Says it (or points while the adult says it): QR 6 and 86 dh = 686 dh', tool={'k': 'coins', 'bills': [5, 1], 'coins': [50, 25, 10, 1], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 4 and 8 dh', 'QR 4 and 9 dh', 'QR 4 and 10 dh'], answer='QR 4 and 9 dh', correct_when='Points to or taps QR 4 and 9 dh: QR 4 and 9 dh', tool={'k': 'pvchart', 'digits': 409, 'cols': ['H', 'T', 'O']}),
        dict(mode='tap', card='word', prompt='Point to the one that is equal to QR 5 and 50 dh.', choices=['505 dh', '550 dh', '5,050 dh'], answer='550 dh', correct_when='Points to b) 550 dh', tool={'k': 'coins', 'bills': [1, 1, 1, 1, 1], 'coins': [], 'grade': 'Grade 2'}),
        dict(mode='say', prompt='Crayons cost QR 1 and 65 dh and a game costs 650 dh: tell me which costs more and how much more.', frame='The ___ costs ___ dh more.', correct_when='Says it (or points while the adult says it): The game. 165 dh and 650 dh: 650 − 165 = 485 dh more (QR 4 and 85 dh).', tool={'k': 'pvchart', 'digits': 165, 'cols': ['H', 'T', 'O']}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 6 coins. 2 coins make QR 1, so QR 3 needs 3 × 2 = 6.', tool={'k': 'coins', 'bills': [], 'coins': [50, 50, 50, 50, 50, 50], 'grade': 'Grade 2'}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['214 dh', '224 dh', '234 dh'], answer='224 dh', correct_when='Points to or taps 224 dh: 224 dh', tool={'k': 'coins', 'bills': [1, 1], 'coins': [], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 6 and 35 dh', 'QR 6 and 45 dh', 'QR 6 and 55 dh'], answer='QR 6 and 45 dh', correct_when='Points to or taps QR 6 and 45 dh: QR 6 and 45 dh', tool={'k': 'pvchart', 'digits': 645, 'cols': ['H', 'T', 'O']}),
    ],
})
