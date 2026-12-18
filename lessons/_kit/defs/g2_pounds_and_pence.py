"""Grade 2 · Pounds and pence (US: dollars & cents), taught in Qatari money: riyals (QR notes) and dirhams (dh coins).
Sources: WRM Y3 Summer Block 2 (Money) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pounds become riyals and pence become dirhams (1 riyal = 100 dirhams); no
decimal point (as in the WRM step): amounts are written "2 riyals and 66 dirhams". Plain generic coins and notes
(lessons.money_svg), never real designs. Test format added (CCSS Measurement and Data test Q9, 2.MD.C.8): total a mixed
set of notes and coins; plus multiple choice, true or false and explain why. Year build yb36 (24 Nov)."""
import svg
from lessons import yes_no, money_svg, coins_svg, notes_svg
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, wq, Wm, calc, choices, TF, labeled, F, INK)

G2 = "Grade 2"
M = lambda notes=(), coins=(): money_svg(list(notes), list(coins), grade=G2)
C = lambda *c: coins_svg(list(c), grade=G2)
RD = "{S} riyals and {S} dirhams"


def stack2(top, bot, la, lb, fs=26):
    """two money rows, one under the other, each with a name on the left."""
    import re
    def dims(p):
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', p); return float(m.group(1)), float(m.group(2))
    (w1, h1), (w2, h2) = dims(top), dims(bot)
    lw = max(90, int(fs * 0.62 * max(len(la), len(lb))) + 16)
    inner = lambda p: re.sub(r'^<svg[^>]*>', '', p)[:-6]
    b = (f'<text x="{lw - 10}" y="{h1 / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{la}</text>'
         f'<g transform="translate({lw},0)">{inner(top)}</g>'
         f'<text x="{lw - 10}" y="{h1 + 20 + h2 / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{lb}</text>'
         f'<g transform="translate({lw},{h1 + 20})">{inner(bot)}</g>')
    return svg._svg(lw + max(w1, w2), h1 + h2 + 20, b)


WARM4 = [
    calc("8 × 2 =", "16", "Multiplication", "fluency"),
    calc("50 + 10 =", "60", "Add tens", "last term"),
    calc("75 + 25 =", "100", "Addition", "last month"),
    calc("100 − 30 =", "70", "Subtraction", "last week"),
]

L = dict(
    id="G2_Pounds_and_pence", warm_h=30, check_h=46,
    tools=["coins", "hundred", "numberline"],
    grade=G2,
    title="Riyals and dirhams",
    slug="g2-pounds-and-pence-us-dollars-cents",  # old title "Pounds and pence (US: dollars & cents)": the slug keeps the live URL
    ican="I can count riyals and dirhams. 1 riyal is 100 dirhams.",
    ccss="2.MD.C.8",
    wrm="WRM Year 3 · Summer Block 2 · Step 1",
    prereq=[
        dict(q=wq("Write the value of the coin.", C(25)) + fr("{S} dirhams"), a="25 dirhams", slide="What is the value of the coin?"),
        dict(q=wq("Count the money.", C(10, 10, 10, 5)) + fr("{S} dirhams"), a="35 dirhams", slide="Count the money: 10 dh, 10 dh, 10 dh, 5 dh."),
        dict(q=wq("Circle the coin with the greater value.", C(5, 50)) + choices(["5 dh", "50 dh"]), a="50 dh", slide="Which coin has the greater value: 5 dh or 50 dh?"),
    ],
    intro=dict(
        vocab=[("riyal", "QR: 1 riyal is 100 dirhams"), ("dirham", "dh: the smaller unit"), ("value", "how much it is worth")],
        svg=M([1], [50, 25, 25]),
        rule="1 riyal is worth 100 dirhams, so riyals have a greater value than dirhams. Sort the notes and the coins. Count each group, greatest first.",
        stem="There are ___ riyals and ___ dirhams.",
    ),
    ido=[
        dict(prompt="Circle the money with the greater value.", svg=M([5], [50]), work=choices(["QR 5", "50 dh"]),
             a="QR 5 (5 riyals is 500 dirhams)", notes="SAY: “1 riyal is 100 dirhams. 5 riyals is 500 dirhams.” Look at the unit, not just the number."),
        dict(prompt="Count the money. Start with the greatest coin.", svg=C(50, 25, 10, 5, 1), work=fr("{S} dirhams"), a="91 dirhams",
             notes="THINK ALOUD: “Start big: 50, 75, 85, 90, 91.” Cross off each coin as you count."),
        dict(prompt="Count the money.", svg=M([5, 1], [50, 10, 5, 1]), work=fr(RD), a="6 riyals and 66 dirhams",
             notes="Sort: notes in one group, coins in another. Notes: 5, 6 riyals. Coins: 50, 60, 65, 66 dirhams. Say the stem."),
    ],
    wedo=[
        dict(prompt="Count the money.", svg=C(25, 25, 10, 10, 5), work=fr("{S} dirhams"), a="75 dirhams",
             notes="Partners: start with the 25s: 25, 50. Then 60, 70, 75."),
        dict(prompt="Count the money.", svg=M([1, 1], [25, 25, 10, 5, 1]), work=fr(RD), a="2 riyals and 66 dirhams",
             notes="Assessment format: notes first, 2 riyals. Coins: 25, 50, 60, 65, 66 dirhams."),
        dict(prompt="Who has more money? Circle.", wide=True, svg=stack2(C(50, 50, 50), C(10, 10, 10, 5, 5, 5), "Mo", "Joud"), work=choices(["Mo", "Joud"]),
             a="Mo (150 dirhams). Joud has 45 dirhams.", notes="ASK: “Who has more coins?” (Joud.) “Who has more money?” Count both: 150 and 45. More coins is not more money."),
        dict(prompt="Circle 2 coins that make 75 dirhams.", svg=C(50, 25, 10, 5), a="50 dh and 25 dh",
             notes="ASK: “Start with the greatest coin: 50. How many more to 75?” (25.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the money.", svg=C(10, 10, 5, 1, 1), work=fr("{S} dirhams"), a="27 dirhams"),
        dict(stars=1, prompt="Circle the money with the greater value.", svg=M([1], [50]), work=choices(["QR 1", "50 dh"]), a="QR 1 (100 dirhams)"),
        dict(stars=1, prompt="Count the money.", svg=notes_svg([5, 1, 1]), work=fr("{S} riyals"), a="7 riyals"),
        dict(stars=2, prompt="How much money? QR 10, QR 5, 25 dh, 10 dh, 1 dh", work=fr(RD), a="15 riyals and 36 dirhams"),
        dict(stars=2, prompt="Circle the coins that make 60 dirhams.", svg=C(50, 25, 10, 5, 1), a="50 dh and 10 dh"),
        dict(stars=2, prompt="Which shows 2 riyals and 35 dirhams? Circle.", wide=True,
             svg=labeled([M([1, 1], [25, 10]), M([1], [25, 10]), M([1, 1], [25, 5])], gap=40), work=choices(["A", "B", "C"]), a="A"),
        dict(stars=3, prompt="Count the money. Write it 2 ways.", svg=C(50, 25, 25, 10), work=fr("{S} dirhams") + fr(RD), a="110 dirhams. 1 riyal and 10 dirhams."),
        dict(stars=3, prompt="Tiny says: “6 coins is more money than 3 coins.” Is Tiny right? Explain why.",
             svg=stack2(C(1, 1, 1, 1, 1, 1), C(25, 25, 25), "6 coins", "3 coins"), work=yes_no() + fr("{S} dirhams and {S} dirhams"),
             a="No. 6 coins is 6 dirhams. 3 coins is 75 dirhams."),
    ],
    exit=[
        dict(wide=True, prompt="Count the money.", svg=M([5, 1, 1], [50, 10, 5]), work=fr(RD), a="7 riyals and 65 dirhams"),
        dict(wide=True, prompt="True or false? You can make 1 riyal with coins.", svg=C(25, 25, 25, 25), work=TF, a="True. 25 + 25 + 25 + 25 = 100 dirhams = 1 riyal."),
    ],
)
L["student_intro"] = "In this lesson we will count riyals and dirhams. 1 riyal is 100 dirhams."
finish_warm(L, WARM4, "Count in 2s on fingers; use a hundred square for 10s; make 100 with base 10 blocks; jump back on a number line.")

# ---------- Guide D (Y3 Sum B2 Step 1), keyed to problem types; pounds and pence taught as riyals and dirhams ----------
L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 2 · Step 1 · Pounds and pence (taught as riyals and dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/18rkcL9rvO8FClye4TT5FQypNB9QdiPbp/view"
L["guide"] = guide(
    one="1 riyal is worth 100 dirhams, so riyals always beat dirhams; to total a mixed set, sort the riyals, then the dirhams: “There are ___ riyals and ___ dirhams.”",
    dnm="look at the UNIT, not just the number: QR 5 is more than 50 dh. More coins is not more money. Count from the greatest coin.",
    model="Play notes and coins sorted into 2 piles: riyals and dirhams. Count each pile, greatest first.",
    avoid="Decimal points (QR 2.66): write “2 riyals and 66 dirhams”. Real note designs. US money words.",
    strands=["multiplication (fluency)", "counting (last term)", "addition (last month)", "subtraction (last week)"],
    checks=["The value of a 25 dh coin.", "10, 20, 30, 35 dirhams.", "50 dh has a greater value than 5 dh."],
    gate="if a student thinks 50 dh is more than QR 10, stop: compare QR 1 and 1 dh, QR 5 and 5 dh with play money (instructional assistant pre-teach).",
    vocab=[("riyal", "QR: 1 riyal is 100 dirhams"), ("dirham", "dh: the smaller unit"), ("value", "how much it is worth")],
    words=["“Is this riyals or dirhams? Point to QR or dh.”", "“Which has the greater value?”", "“Sort the riyals. Now sort the dirhams.”",
           "“Start with the greatest coin and count on.”"],
    routine="Sort it, count each pile greatest first, say it (“___ riyals and ___ dirhams”), write it.",
    route=["Name each note and coin and its unit.", "Riyals beat dirhams: 1 riyal is 100 dirhams.", "Count a coin set from the greatest.",
           "Sort a mixed set: riyals, then dirhams.", "Make an amount; more coins is not more money."],
    ido_watch=["<b>Says 50 dh is more than QR 5:</b> “1 riyal is 100 dirhams. Is 5 riyals or 50 dirhams more?”",
               "<b>Counts from the smallest coin and loses track:</b> “Start big. Cross off each coin.”"],
    talk="Partner A sorts notes and coins into 2 piles. Partner B counts each pile and says the stem. Swap.",
    wedo_watch=["<b>Mixes riyals and dirhams in one count (68):</b> “Two piles: riyals here, dirhams here.”",
                "<b>Picks Joud (more coins):</b> “Count the value, not the coins.”"],
    stuck="Compare 1 note and 1 coin first (QR 5 and 50 dh); then return to the set.",
    indep="Check every student's first ★ problem within 2 minutes. Play notes and dirham coins on the tables. Read each question aloud.",
    skip="Protect: name the unit, riyals beat dirhams, total a set by sorting. Leave the ★★★ problems until sorting is secure.",
    exits=["QR 5, QR 1, QR 1, 50 dh, 10 dh, 5 dh: 7 riyals and 65 dirhams. Sorts and totals.", "1 riyal from coins: true (4 × 25 dh). Knows 1 riyal is 100 dirhams."],
    show="Hold up a QR 5 note and a 50 dh coin. “Which has the greater value? How do you know?” (QR 5: 1 riyal is 100 dirhams.)",
    stems="“The value of the coin is ___ dirhams.” “The value of the note is ___ riyals.” “___ has a greater value than ___.” “There are ___ riyals and ___ dirhams.”",
    support="Play QR notes and dirham coins (plain, no real designs), a hundred square, a sorting mat with 2 parts.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, dirham, value.",
                      point="A riyal and a dirham are different units: 1 riyal is 100 dirhams, so the unit tells the value more than the number does.",
                      ell="Pre-teach 3 words with play money in hand: riyal (hold a note, “QR”), dirham (hold a coin, “dh”), value (how much it is worth).",
                      student="“There are 1 riyal and 100 dirhams. 1 riyal is 100 dirhams.” Rehearse: choral, partner, on your own.",
                      tier2="Sort real play money into 2 piles before writing. Count dirhams first with coins only, then a mixed set.",
                      watch="Students who read the number and not the unit. Response: “Point to QR or dh first.”")

CO = lambda coins=(), bills=(): {"k": "coins", "coins": list(coins), "bills": list(bills), "grade": G2}
attach(L, {
    "prereq": [
        N("In this problem we read the value of a coin.", "The label shows the value: 25 dh is 25 dirhams.", ["Read the coin: 25 dh.", "Write 25."],
          "Frame: “The value of the coin is 25 dirhams.”", "Hold a play 25 dh coin.", "Writing 1 (one coin). Response: “What is it worth?”", tools=[CO([25])],
          stuck="Gate: if coin values are not secure, name each coin with play money first (instructional assistant pre-teach)."),
        N("In this problem we count coins.", "Count on from the greatest: 10, 20, 30, 35.", ["Count the 10s: 10, 20, 30.", "Add the 5: 35."],
          "Frame: “There are 35 dirhams.”", "Use play coins.", "Writing 4 (number of coins). Response: “Count the value.”", tools=[CO([10, 10, 10, 5])]),
        N("In this problem we compare 2 coins.", "50 dh is worth more than 5 dh.", ["Read each coin.", "50 is more than 5.", "Circle 50 dh."],
          "Frame: “50 dh has a greater value than 5 dh.”", "Use play coins.", "Circling 5 dh (bigger coin picture). Response: “Read the value.”", tools=[CO([5, 50])]),
    ],
    "ido": [
        N("In this problem we compare a note and a coin.", "1 riyal is 100 dirhams, so QR 5 is 500 dirhams: much more than 50 dh.",
          ["Read the units: QR and dh.", "QR 5 is 500 dirhams.", "500 is more than 50: circle QR 5."], "Point to QR, then dh. Frame: “QR 5 has a greater value than 50 dh.”",
          "Hold a play QR 5 note and a 50 dh coin.", "Circling 50 dh (50 is bigger than 5). Response: “Look at the unit.”",
          say="“Which has the greater value: riyals or dirhams?”", student="“QR 5 has a greater value than 50 dh.”", tools=[CO([50], [5])]),
        N("In this problem we count coins from the greatest.", "Starting with the greatest coin makes counting on easy: 50, 75, 85, 90, 91.",
          ["Start with 50.", "Add 25: 75.", "Add 10: 85. Add 5: 90.", "Add 1: 91."], "Frame: “There are 91 dirhams.”",
          "Cross off each coin as you count.", "Counting from 1 and losing track. Response: “Start with the greatest coin.”",
          say="“Start with the greatest coin and count on.”", tools=[CO([50, 25, 10, 5, 1])]),
        N("In this problem we count notes and coins.", "Riyals and dirhams are different units, so we count them in 2 groups: 6 riyals and 66 dirhams.",
          ["Notes: 5, 6 riyals.", "Coins: 50, 60, 65, 66 dirhams.", "Say: 6 riyals and 66 dirhams."], "Frame: “There are 6 riyals and 66 dirhams.”",
          "Sort play money into 2 piles on a mat.", "Adding all the numbers (72). Response: “Two piles: riyals and dirhams.”",
          say="“Sort the riyals. Now sort the dirhams.”", tools=[CO([50, 10, 5, 1], [5, 1])]),
    ],
    "wedo": [
        N("In this problem we count coins.", "Start with the 25s: 25, 50; then 60, 70, 75.", ["25, 50.", "60, 70.", "75."], "Partners count aloud together.",
          "Play coins; cross off each one.", "Counting 5 coins as 5. Response: “Count the value.”", tools=[CO([25, 25, 10, 10, 5])]),
        N("In this problem we count notes and coins.", "2 notes are 2 riyals; the coins are 66 dirhams.", ["Notes: 1, 2 riyals.", "Coins: 25, 50, 60, 65, 66.", "2 riyals and 66 dirhams."],
          "Frame: “There are 2 riyals and 66 dirhams.”", "Sort play money first.", "Writing 68. Response: “Riyals and dirhams are different.”", tools=[CO([25, 25, 10, 5, 1], [1, 1])]),
        N("In this problem we compare 2 children's money.", "More coins does not mean more money: Mo has 150 dirhams, Joud has 45.",
          ["Count Mo: 50, 100, 150.", "Count Joud: 10, 20, 30, 35, 40, 45.", "150 is more: circle Mo."], "Frame: “Mo has more money. Joud has more coins.”",
          "Count each set with play coins.", "Circling Joud (more coins). Response: “Count the value.”", tools=[CO([50, 50, 50]), CO([10, 10, 10, 5, 5, 5])]),
        N("In this problem we make 75 dirhams.", "Start with the greatest coin, 50; 25 more makes 75.", ["Take 50.", "75 − 50 = 25.", "Circle 50 dh and 25 dh."],
          "Frame: “50 and 25 make 75.”", "Use play coins.", "Circling 3 coins (50, 10, 5 = 65). Response: “Add them: is it 75?”", tools=[CO([50, 25, 10, 5])]),
    ],
    "youdo": [
        N("In this problem we count coins.", "10, 20, 25, 26, 27.", ["Count the 10s: 10, 20.", "Add 5: 25.", "Add 1 and 1: 27."], "Frame: “There are 27 dirhams.”",
          "Play coins.", "Writing 5 (coins). Response: “Count the value.”", tell="“Start with the greatest coin.”", tools=[CO([10, 10, 5, 1, 1])]),
        N("In this problem we compare a note and a coin.", "QR 1 is 100 dirhams, more than 50 dirhams.", ["Read the units.", "QR 1 = 100 dirhams.", "Circle QR 1."],
          "Frame: “QR 1 has a greater value.”", "Hold a play note and coin.", "Circling 50 dh. Response: “1 riyal is 100 dirhams.”", tell="“Look at QR or dh.”", tools=[CO([50], [1])]),
        N("In this problem we count notes.", "QR 5, QR 1, QR 1: 5, 6, 7 riyals.", ["Start with QR 5.", "6, 7.", "Write 7."], "Frame: “There are 7 riyals.”",
          "Play notes.", "Writing 3 (notes). Response: “Count the value.”", tell="“Count the value, not the notes.”", tools=[CO([], [5, 1, 1])]),
        N("In this problem we count a written list of notes and coins (assessment format).", "★★ Riyals: 10, 15. Dirhams: 25, 35, 36.", ["Notes: 10, 15 riyals.", "Coins: 25, 35, 36 dirhams.", "Write 15 and 36."],
          "Frame: “There are 15 riyals and 36 dirhams.”", "Sort play money first.", "Adding it all (51). Response: “Two piles.”",
          tell="“Sort the notes and the coins first.”", tools=[CO([25, 10, 1], [10, 5])]),
        N("In this problem we make 60 dirhams.", "★★ 50 and 10 make 60.", ["Take 50.", "60 − 50 = 10.", "Circle 50 dh and 10 dh."],
          "Frame: “50 and 10 make 60.”", "Play coins.", "Circling 25 and 25 and 10 (not shown twice). Response: “Use the coins in the picture.”",
          tell="“Start with the greatest coin.”", tools=[CO([50, 25, 10, 5, 1])]),
        N("In this problem we choose the right set of money.", "★★ 2 riyals and 35 dirhams needs 2 notes and coins making 35: A.",
          ["Check A: 2 riyals, 25 + 10 = 35.", "Check B: only 1 riyal.", "Check C: 25 + 5 = 30.", "Circle A."], "Frame: “A shows 2 riyals and 35 dirhams.”",
          "Count each set with play money.", "Circling C. Response: “Count the coins: is it 35?”", tell="“Check the riyals and the dirhams.”", tools=[CO([25, 10], [1, 1])]),
        N("In this problem we write an amount 2 ways.", "★★★ 110 dirhams is 100 dirhams (1 riyal) and 10 dirhams.",
          ["Count: 50, 75, 100, 110.", "Write 110 dirhams.", "100 dirhams is 1 riyal.", "Write 1 riyal and 10 dirhams."], "Frame: “110 dirhams is 1 riyal and 10 dirhams.”",
          "Swap 100 dirhams of play coins for a QR 1 note.", "Writing 11 riyals. Response: “How many dirhams make 1 riyal?”",
          tell="“100 dirhams make 1 riyal.”", reveals="Exchanges 100 dirhams for 1 riyal. Skip if overloaded.", tools=[CO([50, 25, 25, 10])]),
        N("In this problem we check Tiny's idea.", "★★★ 6 coins of 1 dh are 6 dirhams; 3 coins of 25 dh are 75 dirhams: more coins is not more money.",
          ["Count 6 coins: 6 dirhams.", "Count 3 coins: 75 dirhams.", "Circle no."], "Frame: “Tiny is wrong. 3 coins are 75 dirhams.”",
          "Count both sets with play coins.", "Agreeing with Tiny. Response: “Count the value.”", tell="“Count the value, not the coins.”",
          reveals="Explains value is not the number of coins. Skip if overloaded.", tools=[CO([1, 1, 1, 1, 1, 1]), CO([25, 25, 25])]),
    ],
    "exit": [
        N("In this problem we count notes and coins.", "Riyals 5, 6, 7; dirhams 50, 60, 65.", ["Notes: 7 riyals.", "Coins: 65 dirhams."],
          "Read the question aloud.", "Read aloud. Allow play money.", "Writing 72. Note it; do not correct during the exit ticket.",
          reveals="Sorts and totals a mixed set.", tools=[CO([50, 10, 5], [5, 1, 1])]),
        N("In this problem we check if coins can make 1 riyal.", "4 coins of 25 dh make 100 dirhams, which is 1 riyal.", ["25, 50, 75, 100.", "100 dirhams is 1 riyal.", "Circle true."],
          "Read the question aloud.", "Read aloud.", "Circling false (a riyal is a note). Note it for tomorrow.", reveals="Knows 1 riyal is 100 dirhams.", tools=[CO([25, 25, 25, 25])]),
    ],
})
finish(L)

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _run(xs):
    return ", ".join(str(sum(xs[:i + 1])) for i in range(len(xs)))


def _cc(coins, notes=()):
    """support card: count a set of notes and coins, greatest first"""
    coins, notes = sorted(coins, reverse=True), sorted(notes, reverse=True)
    c = (["Sort: notes on one side of the mat, coins on the other.", f"Count the notes in riyals: {_run(notes)}."] if notes else ["Line up the coins, greatest first."])
    c.append(f"Count the coins in dirhams: {_run(coins)}." if coins else "There are no coins.")
    return _S(c, ["Draw a 2-part mat: riyals | dirhams." if notes else "Draw a number line from 0.", "Write the running total under each coin." if not notes else "Write the total in each part."],
              "“We count the value, not how many. Riyals and dirhams are counted apart.”" if notes else "“Each coin has a value. Start with the greatest and count on.”",
              {"k": "coins", "coins": list(coins), "bills": list(notes), "grade": G2},
              *([{"k": "numberline", "from": 0, "to": sum(coins), "step": 5 if sum(coins) % 5 == 0 else 1, "labels": "ends",
                  "jumps": [[sum(coins[:i]), sum(coins[:i + 1]), f"+{x}"] for i, x in enumerate(coins)]}] if coins and not notes and sum(coins) <= 150 else []))


def _vs(a_lab, a_dh, b_lab, b_dh, tools):
    return _S([f"Change both to dirhams: {a_lab} is {a_dh} dirhams, {b_lab} is {b_dh} dirhams.", "Build each with play money (1 riyal = 100 one-dirham coins, or 1 hundred flat)."],
              ["Draw 2 bars to scale: one for each amount.", "The longer bar has the greater value."], "“Look at the unit first. 1 riyal is 100 dirhams.”", *tools,
              {"k": "barmodel", "mode": "compare", "bars": [{"label": a_lab, "value": a_dh}, {"label": b_lab, "value": b_dh}], "diff": "?", "unit": "dh"})


_sup(L, {
    "prereq": [_cc([25]), _cc([10, 10, 10, 5]), _vs("5 dh", 5, "50 dh", 50, [{"k": "coins", "coins": [5, 50], "grade": G2}])],
    "ido": [_vs("QR 5", 500, "50 dh", 50, [{"k": "coins", "coins": [50], "bills": [5], "grade": G2}]), _cc([50, 25, 10, 5, 1]), _cc([50, 10, 5, 1], [5, 1])],
    "wedo": [_cc([25, 25, 10, 10, 5]), _cc([25, 25, 10, 5, 1], [1, 1]),
             _S(["Count Mo's coins: 50, 100, 150.", "Count Joud's coins: 10, 20, 30, 35, 40, 45.", "Build both with base 10: 150 and 45. Which pile is bigger?"],
                ["Draw 2 bars: Mo 150, Joud 45.", "Mo's bar is longer."], "“More coins is not more money. Count the value.”",
                {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mo", "value": 150}, {"label": "Joud", "value": 45}], "diff": "?", "answer": 105, "unit": "dh"}),
             _S(["Take the 50 dh coin.", "Count on to 75: you need 25 more. Find the 25 dh coin."], ["Draw a number line 0 to 75. Jump +50, then +25."], "“Start with the greatest coin, then find the rest.”",
                {"k": "numberline", "from": 0, "to": 75, "step": 25, "labels": "all", "jumps": [[0, 50, "+50"], [50, 75, "+25"]]}, {"k": "coins", "coins": [50, 25, 10, 5], "grade": G2})],
    "youdo": [_cc([10, 10, 5, 1, 1]), _vs("QR 1", 100, "50 dh", 50, [{"k": "coins", "coins": [50], "bills": [1], "grade": G2}]), _cc([], [5, 1, 1]), _cc([25, 10, 1], [10, 5]),
              _S(["Take the 50 dh coin.", "Count on to 60: 10 more. Find the 10 dh coin."], ["Draw a number line. Jump +50, then +10."], "“Greatest coin first, then the rest.”",
                 {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[0, 50, "+50"], [50, 60, "+10"]]}, {"k": "coins", "coins": [50, 25, 10, 5, 1], "grade": G2}),
              _S(["Build A, B and C with play money.", "For each: count the notes (2?), then the coins (35?)."], ["Write riyals | dirhams under each set.", "Find the one with 2 and 35."],
                 "“Both parts must match: 2 riyals and 35 dirhams.”", {"k": "coins", "coins": [25, 10], "bills": [1, 1], "grade": G2}),
              _S(["Count the coins: 50, 75, 100, 110.", "Swap 100 dirhams of coins for a QR 1 note.", "Now: 1 riyal and 10 dirhams."], ["Draw a bar of 110: 100 and 10.", "Label 100 as 1 riyal."],
                 "“100 dirhams is 1 riyal, so 110 dirhams is 1 riyal and 10 dirhams.”", {"k": "coins", "coins": [50, 25, 25, 10], "grade": G2}, {"k": "barmodel", "mode": "partwhole", "whole": 110, "parts": [100, 10]}),
              _S(["Count 6 coins of 1 dh: 6 dirhams.", "Count 3 coins of 25 dh: 75 dirhams.", "Build 6 and 75 with cubes and rods. Which is more?"], ["Draw 2 bars: 6 and 75."],
                 "“The value counts, not the number of coins.”", {"k": "barmodel", "mode": "compare", "bars": [{"label": "6 coins", "value": 6}, {"label": "3 coins", "value": 75}], "diff": "?", "answer": 69, "unit": "dh"})],
    "exit": [_cc([50, 10, 5], [5, 1, 1]),
             _S(["Count 4 coins of 25 dh: 25, 50, 75, 100.", "Swap them for a QR 1 note."], ["Draw a bar of 100 in 4 parts of 25."], "“100 dirhams make 1 riyal.”",
                {"k": "coins", "coins": [25, 25, 25, 25], "grade": G2}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [25, 25, 25, 25]})],
})

L["warm4_guides"] = [
    gd(intro="We multiply by 2.", steps=["8 × 2 is 8 groups of 2.", "Count in 2s 8 times: 2, 4 ... 16.", "Write 16."],
       point="× 2 is double: 8 and 8 more is 16.", ell="Frame: “Double 8 is ___.”", tier2="Count pairs of cubes in 2s.",
       watch="Writing 10 (added). Response: “× means groups.”", tools=[{"k": "array", "rows": 2, "cols": 8, "showTotal": True}],
       support=_S(["Make 8 pairs of cubes.", "Count in 2s."], ["Draw 8 groups of 2 dots."], "“8 groups of 2 is 16.”", {"k": "equalgroups", "groups": 8, "each": 2, "total": 16})),
    gd(intro="We add 1 ten.", steps=["50 is 5 tens.", "Add 1 ten: 6 tens.", "Write 60."],
       point="Adding a ten moves to the next ten, because 5 tens and 1 ten is 6 tens.", ell="Frame: “50 and 10 is ___.”", tier2="Go down 1 row on a 100 square.",
       watch="Writing 51. Response: “10 is 1 ten.”", tools=[{"k": "hundred", "shade": [50, 60]}],
       support=_S(["Lay 5 rods. Add 1 rod.", "Count in 10s."], ["Draw 6 sticks. Count in 10s."], "“5 tens and 1 ten is 6 tens.”", {"k": "bundles", "tens": 6, "ones": 0})),
    gd(intro="We add 75 and 25.", steps=["75 + 5 = 80.", "80 + 20 = 100.", "Write 100."],
       point="Making the next ten first makes it easy: 25 is 5 and 20.", ell="Frame: “75 and 25 make ___.”", tier2="Use a number line: jump +5, then +20.",
       watch="Writing 90 (forgot the 5 ones). Response: “25 is 2 tens and 5 ones.”", tools=[{"k": "numberline", "from": 70, "to": 100, "step": 5, "labels": "all", "jumps": [[75, 80, "+5"], [80, 100, "+20"]]}],
       support=_S(["Build 75: 7 rods, 5 cubes. Add 2 rods and 5 cubes.", "10 cubes make a rod: 10 rods = 100."], ["Draw a number line. Jump +5 to 80, then +20 to 100."],
                  "“75 and 25 make 100: 3 coins of 25 dh and 1 more.”", {"k": "bundles", "tens": 7, "ones": 5})),
    gd(intro="We subtract 3 tens from 100.", steps=["100 is 10 tens.", "Take away 3 tens: 7 tens.", "Write 70."],
       point="100 is 10 tens, so taking 3 tens leaves 7 tens.", ell="Frame: “100 take away 30 is ___.”", tier2="Count back in 10s on a number line.",
       watch="Writing 97 (took 3 ones). Response: “30 is 3 tens.”", tools=[{"k": "numberline", "from": 60, "to": 100, "step": 10, "labels": "all", "jumps": [[100, 70, "−30"]]}],
       support=_S(["Lay 10 rods (100). Take away 3 rods.", "Count the rods left in 10s."], ["Draw 10 sticks. Cross out 3."], "“10 tens take away 3 tens is 7 tens.”", {"k": "bundles", "tens": 10, "ones": 0})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Notes and coins first, then counting on along a number line, then the bar model.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 2, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 8, "each": 2, "total": 16}, {"k": "grid", "cols": 8, "rows": 2}],
        [{"k": "hundred", "shade": [50, 60]}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "base10", "a": 50, "b": 10, "op": "+"}],
        [{"k": "numberline", "from": 70, "to": 100, "step": 5, "labels": "all", "jumps": [[75, 80, "+5"], [80, 100, "+20"]]}, {"k": "bundles", "tens": 7, "ones": 5}, {"k": "base10", "a": 75, "b": 25, "op": "+"}],
        [{"k": "numberline", "from": 60, "to": 100, "step": 10, "labels": "all", "jumps": [[100, 70, "−30"]]}, {"k": "bundles", "tens": 10, "ones": 0}, {"k": "base10", "a": 100, "b": 30, "op": "-"}],
    ],
    "prereq": [
        [{"k": "coins", "coins": [25], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "ends", "jumps": [[0, 25, "+25"]]}],
        [{"k": "coins", "coins": [10, 10, 10, 5], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "ends", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 35, "+5"]]}],
        [{"k": "coins", "coins": [5, 50], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 5, "to": 55, "step": 5, "labels": [5, 55], "jumps": [[5, 55, "+50"]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "5 dh", "value": 5}, {"label": "50 dh", "value": 50}], "diff": "?", "unit": "dh"}],
    ],
    "ido": [
        [{"k": "coins", "coins": [50], "bills": [5], "grade": "Grade 2"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "QR 5", "value": 500}, {"label": "50 dh", "value": 50}], "diff": "?", "unit": "dh"}],
        [{"k": "coins", "coins": [50, 25, 10, 5, 1], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 91, "step": 1, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"], [90, 91, "+1"]]}],
        [{"k": "coins", "coins": [50, 10, 5, 1], "bills": [5, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 66, "step": 1, "labels": [0, 50, 60, 65, 66], "jumps": [[0, 50, "+50"], [50, 60, "+10"], [60, 65, "+5"], [65, 66, "+1"]], "label": "dirhams"}],
    ],
    "wedo": [
        [{"k": "coins", "coins": [25, 25, 10, 10, 5], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 75, "step": 5, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 70, "+10"], [70, 75, "+5"]]}],
        [{"k": "coins", "coins": [25, 25, 10, 5, 1], "bills": [1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 66, "step": 1, "labels": [0, 25, 50, 60, 65, 66], "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"], [65, 66, "+1"]], "label": "dirhams"}],
        [{"k": "coins", "coins": [50, 50, 50], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 150, "step": 5, "labels": [50, 100, 150], "jumps": [[50, 100, "+50"], [100, 150, "+50"]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mo", "value": 150}, {"label": "Joud", "value": 45}], "diff": "?", "answer": 105, "unit": "dh"}],
        [{"k": "coins", "coins": [50, 25, 10, 5], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 75, "step": 25, "labels": "all", "jumps": [[0, 50, "+50"], [50, 75, "+25"]]}],
    ],
    "youdo": [
        [{"k": "coins", "coins": [10, 10, 5, 1, 1], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 27, "step": 1, "labels": "ends", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"], [26, 27, "+1"]]}],
        [{"k": "coins", "coins": [50], "bills": [1], "grade": "Grade 2"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "QR 1", "value": 100}, {"label": "50 dh", "value": 50}], "diff": "?", "unit": "dh"}],
        [{"k": "coins", "coins": [], "bills": [5, 1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": [0, 5, 6, 7], "jumps": [[0, 5, "+5"], [5, 6, "+1"], [6, 7, "+1"]], "label": "riyals (QR)"}],
        [{"k": "coins", "coins": [25, 10, 1], "bills": [10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 36, "step": 1, "labels": [0, 25, 35, 36], "jumps": [[0, 25, "+25"], [25, 35, "+10"], [35, 36, "+1"]], "label": "dirhams"}],
        [{"k": "coins", "coins": [50, 25, 10, 5, 1], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[0, 50, "+50"], [50, 60, "+10"]]}],
        [{"k": "coins", "coins": [25, 10], "bills": [1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": [0, 25, 35], "jumps": [[0, 25, "+25"], [25, 35, "+10"]], "label": "dirhams"}],
        [{"k": "coins", "coins": [50, 25, 25, 10], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 110, "step": 5, "labels": [50, 75, 100, 110], "jumps": [[50, 75, "+25"], [75, 100, "+25"], [100, 110, "+10"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 110, "parts": [100, 10]}],
        [{"k": "coins", "coins": [1, 1, 1, 1, 1, 1], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 1, "to": 6, "step": 1, "labels": [1, 2, 3, 4, 5, 6], "jumps": [[1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "6 coins", "value": 6}, {"label": "3 coins", "value": 75}], "diff": "?", "answer": 69, "unit": "dh"}],
    ],
    "exit": [
        [{"k": "coins", "coins": [50, 10, 5], "bills": [5, 1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 65, "step": 5, "labels": [0, 50, 60, 65], "jumps": [[0, 50, "+50"], [50, 60, "+10"], [60, 65, "+5"]], "label": "dirhams"}],
        [{"k": "coins", "coins": [25, 25, 25, 25], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 100, "step": 5, "labels": [25, 50, 75, 100], "jumps": [[25, 50, "+25"], [50, 75, "+25"], [75, 100, "+25"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [25, 25, 25, 25]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 8, "each": 2, "total": 16}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}),
        ([{"k": "base10", "a": 50, "b": 10, "op": "+"}, {"k": "pvchart", "digits": 50}], {"k": "bundles", "tens": 6, "ones": 0}),
        ([{"k": "base10", "a": 75, "b": 25, "op": "+"}, {"k": "bundles", "tens": 7, "ones": 5}], {"k": "numberline", "from": 70, "to": 100, "step": 5, "labels": "all", "jumps": [[75, 80, "+5"], [80, 100, "+20"]]}),
        ([{"k": "base10", "a": 100, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 100}], {"k": "bundles", "tens": 10, "ones": 0}),
    ],
    "prereq": [
        ({"k": "coins", "coins": [25], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "ends", "jumps": [[0, 25, "+25"]]}),
        ({"k": "coins", "coins": [10, 10, 10, 5], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "ends", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 35, "+5"]]}),
        ({"k": "coins", "coins": [5, 50], "bills": [], "grade": "Grade 2"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "5 dh", "value": 5}, {"label": "50 dh", "value": 50}], "diff": "?", "unit": "dh"}),
    ],
    "ido": [
        ({"k": "coins", "coins": [50], "bills": [5], "grade": "Grade 2"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "QR 5", "value": 500}, {"label": "50 dh", "value": 50}], "diff": "?", "unit": "dh"}),
        ({"k": "coins", "coins": [50, 25, 10, 5, 1], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 91, "step": 1, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"], [90, 91, "+1"]]}),
        ({"k": "coins", "coins": [50, 10, 5, 1], "bills": [5, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 66, "step": 1, "labels": [0, 50, 60, 65, 66], "jumps": [[0, 50, "+50"], [50, 60, "+10"], [60, 65, "+5"], [65, 66, "+1"]], "label": "dirhams"}),
    ],
    "wedo": [
        ({"k": "coins", "coins": [25, 25, 10, 10, 5], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 75, "step": 5, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 70, "+10"], [70, 75, "+5"]]}),
        ({"k": "coins", "coins": [25, 25, 10, 5, 1], "bills": [1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 66, "step": 1, "labels": [0, 25, 50, 60, 65, 66], "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"], [65, 66, "+1"]], "label": "dirhams"}),
        ({"k": "coins", "coins": [50, 50, 50], "bills": [], "grade": "Grade 2"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mo", "value": 150}, {"label": "Joud", "value": 45}], "diff": "?", "answer": 105, "unit": "dh"}),
        ({"k": "coins", "coins": [50, 25, 10, 5], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 75, "step": 25, "labels": "all", "jumps": [[0, 50, "+50"], [50, 75, "+25"]]}),
    ],
    "youdo": [
        ({"k": "coins", "coins": [10, 10, 5, 1, 1], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 27, "step": 1, "labels": "ends", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"], [26, 27, "+1"]]}),
        ({"k": "coins", "coins": [50], "bills": [1], "grade": "Grade 2"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "QR 1", "value": 100}, {"label": "50 dh", "value": 50}], "diff": "?", "unit": "dh"}),
        ({"k": "coins", "coins": [], "bills": [5, 1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": [0, 5, 6, 7], "jumps": [[0, 5, "+5"], [5, 6, "+1"], [6, 7, "+1"]], "label": "riyals (QR)"}),
        ({"k": "coins", "coins": [25, 10, 1], "bills": [10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 36, "step": 1, "labels": [0, 25, 35, 36], "jumps": [[0, 25, "+25"], [25, 35, "+10"], [35, 36, "+1"]], "label": "dirhams"}),
        ({"k": "coins", "coins": [50, 25, 10, 5, 1], "bills": [], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[0, 50, "+50"], [50, 60, "+10"]]}),
        ({"k": "coins", "coins": [25, 10], "bills": [1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": [0, 25, 35], "jumps": [[0, 25, "+25"], [25, 35, "+10"]], "label": "dirhams"}),
        ({"k": "coins", "coins": [50, 25, 25, 10], "bills": [], "grade": "Grade 2"}, {"k": "barmodel", "mode": "partwhole", "whole": 110, "parts": [100, 10]}),
        ({"k": "coins", "coins": [1, 1, 1, 1, 1, 1], "bills": [], "grade": "Grade 2"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "6 coins", "value": 6}, {"label": "3 coins", "value": 75}], "diff": "?", "answer": 69, "unit": "dh"}),
    ],
    "exit": [
        ({"k": "coins", "coins": [50, 10, 5], "bills": [5, 1, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 65, "step": 5, "labels": [0, 50, 60, 65], "jumps": [[0, 50, "+50"], [50, 60, "+10"], [60, 65, "+5"]], "label": "dirhams"}),
        ({"k": "coins", "coins": [25, 25, 25, 25], "bills": [], "grade": "Grade 2"}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [25, 25, 25, 25]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 × 2 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'array', 'rows': 2, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 + 10 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'hundred', 'shade': [50, 60]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 75 + 25 with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'numberline', 'from': 70, 'to': 100, 'step': 5, 'labels': 'all', 'jumps': [[75, 80, '+5'], [80, 100, '+20']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 30 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'numberline', 'from': 60, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[100, 70, '−30']]}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['15 dirhams', '25 dirhams', '35 dirhams'], answer='25 dirhams', correct_when='Points to or taps 25 dirhams: 25 dirhams', tool={'k': 'coins', 'coins': [25], 'bills': [], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['25 dirhams', '35 dirhams', '45 dirhams'], answer='35 dirhams', correct_when='Points to or taps 35 dirhams: 35 dirhams', tool={'k': 'coins', 'coins': [10, 10, 10, 5], 'bills': [], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='word', prompt='Show the card: 5 dh or 50 dh?', choices=['5 dh', '50 dh'], answer='50 dh', correct_when='Shows 50 dh: 50 dh', tool={'k': 'coins', 'coins': [5, 50], 'bills': [], 'grade': 'Grade 2'}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the money with the greater value: QR 5 or 50 dh.', choices=['QR 5', '50 dh'], answer='QR 5', correct_when='Points to QR 5 (500 dirhams)', tool={'k': 'coins', 'coins': [50], 'bills': [5], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['81 dirhams', '91 dirhams', '101 dirhams'], answer='91 dirhams', correct_when='Points to or taps 91 dirhams: 91 dirhams', tool={'k': 'coins', 'coins': [50, 25, 10, 5, 1], 'bills': [], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ riyals and ... dirhams.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 riyals and ___ dirhams.', 'choices': [65, 66, 67], 'answer': 66, 'card': 'number'}], correct_when='Says 6 riyals and 66 dirhams (or holds up the number cards): 6 riyals and 66 dirhams', tool={'k': 'coins', 'coins': [50, 10, 5, 1], 'bills': [5, 1], 'grade': 'Grade 2'}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['65 dirhams', '75 dirhams', '85 dirhams'], answer='75 dirhams', correct_when='Points to or taps 75 dirhams: 75 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10, 10, 5], 'bills': [], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ riyals and ... dirhams.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 riyals and ___ dirhams.', 'choices': [65, 66, 67], 'answer': 66, 'card': 'number'}], correct_when='Says 2 riyals and 66 dirhams (or holds up the number cards): 2 riyals and 66 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10, 5, 1], 'bills': [1, 1], 'grade': 'Grade 2'}),
        dict(mode='say', prompt='Tell me your answer.', frame='Mo (___ dirhams).', correct_when='Says it (or points while the adult says it): Mo (150 dirhams). Joud has 45 dirhams.', tool={'k': 'coins', 'coins': [50, 50, 50], 'bills': [], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to 2 coins that make 75 dirhams.', choices=['50 dh', '25 dh', '10 dh', '5 dh'], answers=['50 dh', '25 dh'], correct_when='Points to 50 dh and 25 dh', tool={'k': 'coins', 'coins': [50, 25, 10, 5], 'bills': [], 'grade': 'Grade 2'}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='The coins are 10 dh, 10 dh, 5 dh, 1 dh and 1 dh: point to how much money.', choices=['17 dirhams', '27 dirhams', '37 dirhams'], answer='27 dirhams', correct_when='Points to or taps 27 dirhams: 27 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1, 1], 'bills': [], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the money with the greater value: QR 1 or 50 dh.', choices=['QR 1', '50 dh'], answer='QR 1', correct_when='Points to QR 1 (100 dirhams)', tool={'k': 'coins', 'coins': [50], 'bills': [1], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='fingers', prompt='The notes are QR 5, QR 1 and QR 1: show how many riyals.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 riyals (fingers or the 7 card): 7 riyals', tool={'k': 'coins', 'coins': [], 'bills': [5, 1, 1], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='number', prompt='QR 10, QR 5, 25 dh, 10 dh and 1 dh: show each answer, one at a time.', steps=[{'prompt': '___ riyals and ... dirhams.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '15 riyals and ___ dirhams.', 'choices': [35, 36, 37], 'answer': 36, 'card': 'number'}], correct_when='Says 15 riyals and 36 dirhams (or holds up the number cards): 15 riyals and 36 dirhams', tool={'k': 'coins', 'coins': [25, 10, 1], 'bills': [10, 5], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the coins that make 60 dirhams.', choices=['50 dh', '25 dh', '10 dh', '5 dh', '1 dh'], answers=['50 dh', '10 dh'], correct_when='Points to 50 dh and 10 dh', tool={'k': 'coins', 'coins': [50, 25, 10, 5, 1], 'bills': [], 'grade': 'Grade 2'}),
        dict(mode='point', prompt='Point to the one: which shows 2 riyals and 35 dirhams?', correct_when='Points to A', tool={'k': 'coins', 'coins': [25, 10], 'bills': [1, 1], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='The coins are 50 dh, 25 dh, 25 dh and 10 dh: point to how much money.', choices=['100 dirhams', '110 dirhams', '120 dirhams'], answer='110 dirhams', correct_when='Points to or taps 110 dirhams: 110 dirhams. 1 riyal and 10 dirhams.', tool={'k': 'coins', 'coins': [50, 25, 25, 10], 'bills': [], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 6 coins is 6 dirhams. 3 coins is 75 dirhams.', tool={'k': 'coins', 'coins': [1, 1, 1, 1, 1, 1], 'bills': [], 'grade': 'Grade 2'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ riyals and ... dirhams.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '7 riyals and ___ dirhams.', 'choices': [64, 65, 66], 'answer': 65, 'card': 'number'}], correct_when='Says 7 riyals and 65 dirhams (or holds up the number cards): 7 riyals and 65 dirhams', tool={'k': 'coins', 'coins': [50, 10, 5], 'bills': [5, 1, 1], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 25 + 25 + 25 + 25 = 100 dirhams = 1 riyal.', tool={'k': 'coins', 'coins': [25, 25, 25, 25], 'bills': [], 'grade': 'Grade 2'}),
    ],
})
