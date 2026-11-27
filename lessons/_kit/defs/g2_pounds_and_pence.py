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
    lw = 90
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
             notes="Test format: notes first, 2 riyals. Coins: 25, 50, 60, 65, 66 dirhams."),
        dict(prompt="Who has more money? Circle.", svg=stack2(C(50, 50, 50), C(10, 10, 10, 5, 5, 5), "Mo", "Jo"), work=choices(["Mo", "Jo"]),
             a="Mo (150 dirhams). Jo has 45 dirhams.", notes="ASK: “Who has more coins?” (Jo.) “Who has more money?” Count both: 150 and 45. More coins is not more money."),
        dict(prompt="Circle 2 coins that make 75 dirhams.", svg=C(50, 25, 10, 5), a="50 dh and 25 dh",
             notes="ASK: “Start with the greatest coin: 50. How many more to 75?” (25.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the money.", svg=C(10, 10, 5, 1, 1), work=fr("{S} dirhams"), a="27 dirhams"),
        dict(stars=1, prompt="Circle the money with the greater value.", svg=M([1], [50]), work=choices(["QR 1", "50 dh"]), a="QR 1 (100 dirhams)"),
        dict(stars=1, prompt="Count the money.", svg=notes_svg([5, 1, 1]), work=fr("{S} riyals"), a="7 riyals"),
        dict(stars=2, prompt="Count the money.", svg=M([10, 5], [25, 10, 1]), work=fr(RD), a="15 riyals and 36 dirhams"),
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
    gate="if a student thinks 50 dh is more than QR 10, stop: compare QR 1 and 1 dh, QR 5 and 5 dh with play money (TA pre-teach).",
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
                "<b>Picks Jo (more coins):</b> “Count the value, not the coins.”"],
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
          stuck="Gate: if coin values are not secure, name each coin with play money first (TA pre-teach)."),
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
        N("In this problem we compare 2 children's money.", "More coins does not mean more money: Mo has 150 dirhams, Jo has 45.",
          ["Count Mo: 50, 100, 150.", "Count Jo: 10, 20, 30, 35, 40, 45.", "150 is more: circle Mo."], "Frame: “Mo has more money. Jo has more coins.”",
          "Count each set with play coins.", "Circling Jo (more coins). Response: “Count the value.”", tools=[CO([50, 50, 50]), CO([10, 10, 10, 5, 5, 5])]),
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
        N("In this problem we count notes and coins.", "★★ Riyals: 10, 15. Dirhams: 25, 35, 36.", ["Notes: 10, 15 riyals.", "Coins: 25, 35, 36 dirhams.", "Write 15 and 36."],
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
