"""Grade 1 · Make the same amount (site title "Make the same amount (US: dollars & cents)"), taught in dirhams and riyals.
Sources: WRM Y2 Spring Block 1 (Money) Step 5 teaching slides and its Guide D teaching guide (Curriculum Hub).
The same total can be made with different coins or notes: swap coins and keep the value ("One 25 dh coin is worth
the same as 5 coins of 5 dh"). The value is not the number of coins. Plain notes and coins, no real designs.
Test formats: 4-option multiple choice ("Which is NOT ...?"), choose the set, true or false with "Explain", a missing
part in a part-whole model, a 2-step problem with a working grid. Year build yb41 (24 Nov)."""
import svg
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, big, fr, choices, TF, wq, Wm, calc, labeled, lines, W, mc)  # noqa: F401
from defs._k_w09 import trk
from defs.g1_count_money_pence import C


def pw(whole, a, b, r=58):
    """part-whole model with money labels (None = empty to fill)."""
    return svg.part_whole(whole, [a, b], r=r, gap=40)


def sets(*groups, per=2):
    """lettered coin sets A, B, C side by side."""
    return labeled([C(*g, per=per, k=1.35) for g in groups], gap=40)


WARM4 = [
    calc("8 + 8 =", "16", "Doubles", "fluency"),
    Wm(wq("How much money?", C(1000, 500, per=2)) + big("QR {B}"), "QR 15", "How much money? QR 10 and QR 5", "Money", "last week"),
    Wm(wq("Count in 2s.", trk([12, 14, 16, None, None], cell=64, h=60, fs=30)), "18, 20", "Count in 2s: 12, 14, 16, ___, ___", "Count in 2s", "last month"),
    Wm(wq("Circle the greater number.", None) + choices(["45", "54"]), "54", "Which is greater: 45 or 54?", "Compare numbers", "last term"),
]

L = dict(
    id="G1_Make_the_same_amount", warm_h=30, check_h=46,
    tools=["coins", "partwhole", "numbertrack", "hundred"],
    grade="Grade 1",
    title="Make the same amount (riyals and dirhams)",
    slug="g1-make-the-same-amount-us-dollars-cents",  # old title "Make the same amount (US: dollars & cents)": the slug keeps the live URL
    ican="I can make the same amount of money in different ways.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 5",
    prereq=[
        dict(q=wq("What is this coin worth?", C(25)) + choices(["25 dh", "1 dh"]), a="25 dh", slide="What is this coin worth: 25 dh or 1 dh?"),
        dict(q=wq("How much money?", C(10, 10, 5)) + big("{B} dh"), a="25 dh", slide="How much money? 10 dh, 10 dh, 5 dh"),
        dict(q=wq("Find the missing part.", pw("20", "10", None, r=46)), a="10", slide="20 is 10 and ___"),
    ],
    intro=dict(
        vocab=[("value", "how much it is worth"), ("worth the same as", "the same value"), ("way", "how we make it")],
        svg=labeled([C(25, per=1, k=1.5), C(5, 5, 5, 5, 5, per=3, k=1.5)], gap=60),
        rule="Exchange coins, keep the value. One 25 dh coin is worth the same as 5 coins of 5 dh.",
        stem="One ___ is worth the same as ___. I know the amount is the same because ___.",
    ),
    ido=[
        dict(prompt="Count A and B. Circle: same or not the same?", svg=labeled([C(10, 10, 10, 10, 10, 10, per=3, k=1.5), C(50, 10, per=2, k=1.5)], gap=50),
             work=fr("A: {B} dh") + fr("B: {B} dh") + choices(["same", "not the same"]), a="A 60 dh, B 60 dh: the same",
             notes="A: 10, 20, 30, 40, 50, 60. B: 50, 60. 6 coins and 2 coins, but the same value: 60 dh."),
        dict(prompt="One 25 dh coin is worth the same as how many 5 dh coins?", svg=labeled([C(25, per=1, k=1.6), C(5, 5, 5, 5, 5, per=3, k=1.6)], gap=60),
             work=fr("{B} coins"), a="5",
             notes="Count in 5s to 25: 5, 10, 15, 20, 25. That is 5 coins. Swap them for one 25 dh coin."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the set worth 30 dh.", svg=sets((25, 5), (10, 10, 5), (10, 10, 1)), work=choices(["A", "B", "C"]), a="A",
             notes="A: 25, 30. B: 10, 20, 25. C: 10, 20, 21. Only A makes 30 dh."),
        dict(prompt="QR 10 is worth the same as how many QR 5 notes?", svg=labeled([C(1000, per=1), C(500, 500, per=1)], gap=60),
             work=fr("{B} notes"), a="2",
             notes="Count in 5s: 5, 10. 2 notes of QR 5 make QR 10."),
        dict(prompt="Find the missing coin.", svg=pw("75 dh", "50 dh", None), work=big("{B} dh"), a="25 dh",
             notes="75 is the whole. 50 is one part. 50 and 25 make 75, so the missing coin is 25 dh."),
        dict(prompt="Wafa says: “5 coins are always more money than 2 coins.” Circle True or False. Explain why.",
             svg=labeled([C(1, 1, 1, 1, 1, per=3, k=1.5), C(25, 25, per=2, k=1.5)], gap=60),
             work=TF + fr("I know because ___."), a="False. A is 5 dh, B is 50 dh. 2 coins can be worth more.",
             notes="A: 5 coins, 5 dh. B: 2 coins, 50 dh. Count the value, not the coins."),
    ],
    youdo=[
        dict(stars=1, prompt="One 10 dh coin is worth the same as how many 5 dh coins?", svg=labeled([C(10, per=1, k=2), C(5, per=1, k=2)], gap=60),
             work=fr("{B} coins"), a="2"),
        dict(stars=1, wide=True, prompt="Circle the set worth 20 dh.", svg=sets((10, 5, 5), (10, 5, 1), (5, 5, 5)), work=choices(["A", "B", "C"]), a="A"),
        dict(stars=1, prompt="QR 50 is worth the same as how many QR 10 notes?", svg=labeled([C(5000, per=1), C(1000, 1000, 1000, 1000, 1000, per=3)], gap=50), work=fr("{B} notes"), a="5"),
        dict(stars=2, prompt="Find the missing coin.", svg=pw("60 dh", "50 dh", None), work=big("{B} dh"), a="10 dh"),
        dict(stars=2, prompt="Which one is NOT 40 dh? Circle it.", work=mc(["25 + 10 + 5", "10 + 10 + 10 + 10", "25 + 5 + 5 + 5", "25 + 10 + 1"]), a="d) 25 + 10 + 1 (36 dh)"),
        dict(stars=2, prompt="Make QR 15 in 2 ways. Write the notes.", work=fr("Way 1: {B}") + fr("Way 2: {B}"),
             a="e.g. QR 10 + QR 5; QR 5 + QR 5 + QR 5; QR 10 + QR 1 + QR 1 + QR 1 + QR 1 + QR 1"),
        dict(stars=3, prompt="Mo has 2 coins of 25 dh and 3 coins of 10 dh. How much money is that? Show the same amount with 3 coins.",
             multistep=True, work=True, a="80 dh. 3 coins: 50 dh, 25 dh, 5 dh."),
        dict(stars=3, prompt="Ali has 5 coins. Sara has 2 coins. They have the same amount. How can that be? Explain.",
             work=fr("Ali: {B}") + fr("Sara: {B}") + fr("I know because ___."), a="e.g. Ali 10, 10, 10, 10, 10 dh = 50 dh; Sara 25, 25 dh = 50 dh."),
    ],
    exit=[
        dict(wide=True, prompt="50 dh, 10 dh and 10 dh make 70 dh. Show 70 dh a different way. Write the coins.", work=fr("Coins: {B}"),
             a="e.g. 25 dh, 25 dh, 10 dh, 10 dh (or 7 coins of 10 dh)"),
        dict(wide=True, prompt="Circle the set worth the same as 50 dh.", svg=sets((25, 25), (25, 10, 10), (10, 10, 10, 10, 5)), work=choices(["A", "B", "C"]), a="A"),
    ],
)
L["student_intro"] = "In this lesson we will make the same amount of money in different ways."
finish_warm(L, WARM4, "Give plain notes for box 2, a hundred square for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 5 · Make the same amount (taught in dirhams and riyals)"
L["guide_url"] = "https://drive.google.com/file/d/1lFGWzvRyCHks1juv0pR7jBcCcthQvgh1/view"
L["guide"] = guide(
    one="The same total can be made with different coins and notes: “One ___ is worth the same as ___.” “I know the amount is the same because …”",
    dnm="the value is not the number of coins: swap coins and keep the total, then count again to check.",
    model="Real plain coins on a part-whole mat: the total on top, the coins as parts.",
    avoid="Spending and change (later steps). Stay on equal value.",
    strands=["doubles (fluency)", "money (last week)", "count in 2s (last month)", "compare numbers (last term)"],
    checks=["A 25 dh coin is worth 25 dh.", "10, 10, 5 dh = 25 dh.", "20 is 10 and 10."],
    gate="if students cannot name coin values or split a small number, stop: run the instructional assistant pre-teach (dot patterns: how do you see them? then coins).",
    vocab=[("value", "how much it is worth"), ("worth the same as", "the same value"), ("way", "how we make it")],
    words=["“Is it still 60 dh?”", "“Swap the coins. Count again.”", "“One ___ is worth the same as ___.”", "“How do you know it is the same?”"],
    routine="Make the amount, swap coins, count again, say the stem.",
    route=["Make 60 dh in 10 dh coins.", "Swap coins for one of the same value; count again.", "Say: same value, different coins.",
           "Match 2 sets of the same value.", "Part-whole: the total on top, coins as parts.", "Find another way; explain."],
    ido_watch=["<b>Says A has more (more coins):</b> “Count the value of each.”", "<b>Says 25 coins:</b> “Count in 5s to 25. How many coins?”"],
    talk="Partner A makes an amount. Partner B makes the same amount with different coins. Check by counting.",
    wedo_watch=["<b>Agrees with Wafa:</b> “Count both. Which is worth more?”", "<b>Missing coin: writes 125:</b> “75 is the whole. Is the part more than the whole?”"],
    stuck="Lay the coins on top of each other: does this set cover the same value? Count each set aloud.",
    indep="Check every student's first ★ problem within 2 minutes. Keep coins, notes and part-whole mats on the tables. Read each question aloud.",
    skip="Protect: swap coins for the same value and match equal sets. Leave the 3-coin and explain problems until counting is secure.",
    exits=["70 dh another way: makes an amount 2 ways.", "A (25 + 25): matches the same value with fewer coins."],
    show="Show 5 coins of 10 dh and 2 coins of 25 dh. “Same or not the same? How do you know?” (Same: both 50 dh.)",
    stems="“One ___ is worth the same as ___.” “A is ___ dh. B is ___ dh.” “I know the amount is the same because ___.”",
    support="Plain coins and notes, part-whole mats, coin value cards, number tracks.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: value, worth the same as, way.",
                      point="Different coins can have the same value; we count to check that the total stays the same.",
                      ell="Show one 25 dh coin and 5 coins of 5 dh. “One 25 dh coin is worth the same as 5 coins of 5 dh.” Students echo.",
                      student="“One ___ is worth the same as ___.” Rehearse: choral, partner, on your own.",
                      tier2="Swap physically: give 5 coins of 5 dh, take one 25 dh coin. Count both in 5s.",
                      watch="Students who think more coins means more money. Response: “Count the value.”")

CO = lambda bills=(), coins=(): {"k": "coins", "bills": list(bills), "coins": list(coins)}
PW = lambda whole, a, b: {"k": "partwhole", "whole": whole, "parts": [a, b]}
attach(L, {
    "prereq": [
        N("In this problem we read a coin.", "The number is its value: 25 dh.", ["Read the coin.", "Circle 25 dh."], "Frame: “This coin is worth 25 dh.”",
          "Hold a plain coin.", "Circling 1 dh (1 coin). Response: “Read the number.”", tools=[CO((), (25,))]),
        N("In this problem we count coins.", "Most first: 10, 20, 25.", ["10, 20.", "25.", "25 dh."], "Frame: “The total is 25 dh.”",
          "Touch each coin.", "Writing 3. Response: “Count the value.”", tools=[CO((), (10, 10, 5))]),
        N("In this problem we find a part.", "20 is the whole; 10 and 10 make 20.", ["Whole: 20.", "Part: 10.", "10 + ? = 20: 10."], "Frame: “20 is 10 and 10.”",
          "Use 20 cubes in 2 groups.", "Writing 30. Response: “Is the part more than the whole?”",
          stuck="Gate: if splitting small numbers is not secure, run the instructional assistant pre-teach dot patterns first.", tools=[PW(20, 10, "?")]),
    ],
    "ido": [
        N("In this problem we compare 2 sets.", "A has 6 coins, B has 2, but both are worth 60 dh.", ["A: 10, 20, 30, 40, 50, 60.", "B: 50, 60.", "Same."],
          "Frame: “A is 60 dh. B is 60 dh. They are the same.”", "Make both with real coins.", "Saying A is more. Response: “Count the value.”",
          say="“Is it still 60 dh? Count again.”", student="“I know the amount is the same because both are 60 dh.”", tools=[CO((), (10, 10, 10, 10, 10, 10)), CO((), (50, 10))]),
        N("In this problem we swap coins.", "Count in 5s to 25: 5 coins have the same value as one 25 dh coin.", ["Count in 5s: 5, 10, 15, 20, 25.", "That is 5 coins.", "Write 5."],
          "Frame: “One 25 dh coin is worth the same as 5 coins of 5 dh.”", "Swap real coins.", "Writing 25. Response: “How many coins?”",
          student="“One 25 dh coin is worth the same as 5 coins of 5 dh.”", tools=[CO((), (25, 5, 5, 5, 5, 5))]),
    ],
    "wedo": [
        N("In this problem we find the set worth 30 dh.", "Count each set; only A makes 30.", ["A: 25, 30.", "B: 10, 20, 25.", "C: 10, 20, 21.", "Circle A."],
          "Partner counts each set.", "Use real coins for each set.", "Circling B (3 coins). Response: “Count the value.”", tools=[CO((), (25, 5))]),
        N("In this problem we swap notes.", "Count in 5s: 2 notes of QR 5 make QR 10.", ["5, 10.", "2 notes.", "Write 2."], "Frame: “QR 10 is worth the same as 2 notes of QR 5.”",
          "Lay 2 notes on a QR 10 note.", "Writing 5. Response: “How many notes?”", tools=[CO((10, 5, 5))]),
        N("In this problem we find a missing coin.", "75 is the whole, 50 is a part: 50 and 25 make 75.", ["Whole: 75 dh.", "Part: 50 dh.", "Count up 50 to 75: 25 dh."],
          "Frame: “The missing coin is 25 dh.”", "Count up on a hundred square.", "Writing 125. Response: “Is the part more than the whole?”", tools=[PW("75 dh", "50 dh", "?")]),
        N("In this problem we check Wafa.", "5 coins of 1 dh are 5 dh; 2 coins of 25 dh are 50 dh. More coins can be less money.", ["A: 5 dh.", "B: 50 dh.", "False."],
          "Frame: “It is false because ___.”", "Count both with real coins.", "Saying true. Response: “Count the value of each.”", tools=[CO((), (1, 1, 1, 1, 1)), CO((), (25, 25))]),
    ],
    "youdo": [
        N("In this problem we swap a 10 dh coin.", "Count in 5s: 5, 10. 2 coins.", ["5, 10.", "2 coins.", "Write 2."], "Frame: “One 10 dh coin is worth the same as 2 coins of 5 dh.”",
          "Swap real coins.", "Writing 10. Response: “How many coins?”", tell="“Count in 5s. Count the coins.”", tools=[CO((), (10, 5, 5))]),
        N("In this problem we find the set worth 20 dh.", "A: 10, 15, 20. B: 16. C: 15.", ["Count A, B, C.", "Circle A."], "Frame: “A is 20 dh.”",
          "Use real coins.", "Circling C (3 coins of 5). Response: “Count: 5, 10, 15.”", tell="“Count every set.”", tools=[CO((), (10, 5, 5))]),
        N("In this problem we swap a QR 50 note.", "Count in 10s to 50: 5 notes.", ["10, 20, 30, 40, 50.", "5 notes.", "Write 5."], "Frame: “QR 50 is worth the same as 5 notes of QR 10.”",
          "Use a 10s track.", "Writing 50. Response: “How many notes?”", tell="“Count in 10s. Count the notes.”", tools=[CO((50, 10, 10, 10, 10, 10))]),
        N("In this problem we find a missing coin.", "60 is the whole, 50 is a part: 10 more.", ["Whole: 60 dh.", "Part: 50 dh.", "Missing: 10 dh."], "Frame: “The missing coin is 10 dh.”",
          "Count up 50 to 60.", "Writing 110. Response: “Is the part more than the whole?”", tell="“The whole is on top.”", tools=[PW("60 dh", "50 dh", "?")]),
        N("In this problem we find the one that is NOT 40 dh.", "Add each: a 40, b 40, c 40, d 36.", ["Add a, b, c, d.", "d is 36.", "Circle d."],
          "Read each choice aloud.", "Lay real coins for each choice.", "Circling b (4 coins). Response: “Add the values.”", tell="“Add each one. Find the one that is not 40.”",
          tools=[CO((), (25, 10, 1))]),
        N("In this problem we make QR 15 in 2 ways.", "Different notes can make the same total: QR 10 + QR 5, or QR 5 + QR 5 + QR 5.", ["Way 1: QR 10 and QR 5.", "Way 2: 3 notes of QR 5.", "Check each is QR 15."],
          "Frame: “Way 1 is ___.”", "Use real notes.", "Writing the same way twice. Response: “Use different notes.”", tell="“Check each way adds to QR 15.”", tools=[CO((10, 5, 5, 5))]),
        N("In this problem Mo has coins.", "2 steps: count Mo's money, then make it with 3 coins.", ["25, 50, 60, 70, 80: 80 dh.", "Start with 50 dh.", "Add 25 dh, 5 dh: 80 dh."],
          "Frame: “Mo has ___. 3 coins: ___.”", "Swap real coins.", "Using 4 coins. Response: “Count the coins: 3?”",
          tell="“Step 1: count. Step 2: use big coins.”", reveals="Uses fewer coins of equal value. Skip if overloaded.", tools=[CO((), (25, 25, 10, 10, 10))]),
        N("In this problem we explain.", "Ali can have small coins, Sara big coins, with the same total: 5 coins of 10 dh and 2 coins of 25 dh are both 50 dh.",
          ["Pick a total: 50 dh.", "Ali: 5 coins of 10 dh.", "Sara: 2 coins of 25 dh."], "Frame: “I know because ___.”", "Try with real coins.",
          "Saying it cannot be. Response: “Can 2 big coins match 5 small coins?”", tell="“Try a total. Use small coins and big coins.”",
          reveals="Explains value, not number of coins. Skip if overloaded.", tools=[CO((), (10, 10, 10, 10, 10, 25, 25))]),
    ],
    "exit": [
        N("In this problem we make 70 dh another way.", "Any coins that make 70 dh: 25, 25, 10, 10.", ["Count: 70 dh.", "Write other coins.", "Check they make 70."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing the same coins. Note it.", reveals="Makes one amount another way."),
        N("In this problem we match 50 dh.", "A: 25 + 25 = 50.", ["Count A, B, C.", "Circle A."], "Read the choices aloud.", "Read aloud.",
          "Circling C (more coins). Note it for tomorrow.", reveals="Matches the same value with fewer coins."),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)



def RUN(vals):
    out, t = [], 0
    for v in vals:
        t += v; out.append(str(t))
    return ", ".join(out)


def SWAP(big_, small, n, unit="dh", note=False):
    thing = "note" if note else "coin"
    lab = (lambda v: f"QR {v}") if note else (lambda v: f"{v} dh")
    return SUP([f"Put one {lab(big_)} {thing} on the table.", f"Lay {lab(small)} {thing}s next to it, counting in {small}s: {RUN([small] * n)}.", f"Stop at {big_}: {n} {thing}s."],
               [f"Draw a bar of {big_}.", f"Split it into parts of {small}: {n} parts."], f"“One {lab(big_)} {thing} is worth the same as {n} {thing}s of {lab(small)}. Same value, more {thing}s.”",
               [CO((big_,) + (small,) * n) if note else CO((), (big_,) + (small,) * n), {"k": "barmodel", "mode": "equal", "groups": n, "each": small, "total": big_}])


def SETS(target, sets_, ans):
    return SUP([f"Build each set with play coins.", "Count each set on, greatest coin first: " + "; ".join(f"{l}: {RUN(st)}" for l, st in zip("ABC", sets_)) + ".", f"Only {ans} makes {target} dh."],
               ["Write the running total under each coin.", f"Ring the set that ends on {target}."], "“Count the value, not the number of coins.”",
               [CO((), sets_["ABC".index(ans)])])


def MISS(whole, part):
    return SUP([f"Put {part} dh of play coins on a part-whole mat.", f"Add coins until you have {whole} dh.", f"The coin you added is {whole - part} dh."],
               [f"Draw a number line from {part} to {whole}.", f"Jump from {part} to {whole}: {whole - part}."], f"“The whole is {whole}. {part} and {whole - part} make {whole}.”",
               [PW(f"{whole} dh", f"{part} dh", "?"), {"k": "numberline", "from": part - part % 10, "to": whole, "step": 5, "labels": "all", "jumps": [[part, whole, f"+{whole - part}"]]}])


add_support(L, {
    "prereq": [
        SUP(["Hold a 25 dh play coin.", "Read the number on it: 25."], ["Draw the coin and write 25 dh under it."], "“The number on a coin is its value.”", [CO((), (25,))]),
        SUP(["Lay the coins: 10, 10, 5.", "Count on: 10, 20, 25."], ["Write the running total under each coin: 10, 20, 25."], "“Count the value of each coin, greatest first.”", [CO((), (10, 10, 5))]),
        SUP(["Put 20 cubes in a tower.", "Snap off 10.", "The other part is 10."], ["Draw a part-whole model: whole 20, part 10.", "10 + 10 = 20."], "“The parts make the whole: 10 and 10 make 20.”",
            [PW(20, 10, "?")]),
    ],
    "ido": [SUP(["Build A with 6 coins of 10 dh and B with 50 dh and 10 dh.", "Count A in 10s: 60. Count B: 50, 60.", "Both are 60 dh."],
                ["Draw a bar of 60 for each set.", "A: 6 parts of 10. B: 50 and 10."], "“Different coins, same value: both are 60 dh.”",
                [CO((), (10, 10, 10, 10, 10, 10)), CO((), (50, 10))]),
            SWAP(25, 5, 5)],
    "wedo": [SETS(30, [(25, 5), (10, 10, 5), (10, 10, 1)], "A"), SWAP(10, 5, 2, note=True), MISS(75, 50),
             SUP(["Put 5 coins of 1 dh in one hand, 2 coins of 25 dh in the other.", "Count each: 5 dh and 50 dh.", "2 coins are worth more: false."],
                 ["Draw 2 bars: 5 and 50.", "The 50 bar is much longer."], "“More coins is not always more money. Count the value.”", [CO((), (1, 1, 1, 1, 1)), CO((), (25, 25))])],
    "youdo": [SWAP(10, 5, 2), SETS(20, [(10, 5, 5), (10, 5, 1), (5, 5, 5)], "A"), SWAP(50, 10, 5, note=True), MISS(60, 50),
              SUP(["Build each choice with play coins.", "Count each: a 40, b 40, c 40, d 36.", "d is not 40."], ["Write the total next to each choice."],
                  "“Add the values. Only d is not 40 dh: 25 + 10 + 1 = 36.”", [CO((), (25, 10, 1)), CO((), (25, 10, 5))]),
              SUP(["Use play notes: QR 10, QR 5, QR 5, QR 5.", "Way 1: QR 10 and QR 5.", "Way 2: 3 notes of QR 5."], ["Draw 2 bars of 15.", "Split one into 10 and 5, the other into 5, 5, 5."],
                  "“Different notes, the same total: QR 15.”", [CO((10, 5, 5, 5))]),
              SUP(["Count Mo's coins: 25, 50, 60, 70, 80.", "Swap: start with 50 dh, then 25 dh, then 5 dh.", "Count: 50, 75, 80."], ["Draw a bar of 80.", "Split it into 50, 25 and 5."],
                  "“Bigger coins make the same 80 dh with fewer coins.”", [CO((), (25, 25, 10, 10, 10)), CO((), (50, 25, 5))]),
              SUP(["Give Ali 5 coins of 10 dh and Sara 2 coins of 25 dh.", "Count both: 50 dh and 50 dh."], ["Draw 2 bars of 50: one in 5 parts, one in 2 parts."],
                  "“Big coins are worth more, so 2 big coins can match 5 small coins.”", [CO((), (10, 10, 10, 10, 10)), CO((), (25, 25))])],
    "exit": [SUP(["Make 70 dh with 50, 10, 10.", "Swap the 50 for 25 and 25.", "Count: 25, 50, 60, 70."], ["Draw a bar of 70 and split it a new way."],
                 "“Swap coins, keep the value: still 70 dh.”", [CO((), (50, 10, 10)), CO((), (25, 25, 10, 10))]),
             SETS(50, [(25, 25), (25, 10, 10), (10, 10, 10, 10, 5)], "A")],
})
for p, t in zip(L["exit"], [[CO((), (50, 10, 10)), CO((), (25, 25, 10, 10))], [CO((), (25, 25)), CO((), (10, 10, 10, 10, 5))]]):
    kw = dict(p["guide"].kw); kw["tools"] = t; p["guide"] = gd(**kw)
L["warm4_guides"] = [
    gd(intro="In this box we add 8 and 8.", steps=["8 + 8 is a double.", "Double 8 is 16."], point="8 needs 2 to make 10; the other 8 gives 2 and keeps 6: 10 + 6 = 16.",
       ell="Frame: “Double 8 is 16.”", tier2="8 and 8 counters on 2 ten frames.", watch="Writing 88. Response: “Add: how many altogether?”", tools=[{"k": "tenframe", "count": 8, "count2": 8}],
       support=SUP(["Put 8 counters on each of 2 ten frames.", "Move 2 to fill the first frame.", "10 and 6: 16."], ["Jump from 8: 2 to 10, then 6 to 16."], "“Make 10 first. 10 and 6 is 16.”",
                   [{"k": "numberline", "from": 5, "to": 20, "marks": [8, 16], "jumps": [[8, 10, "+2"], [10, 16, "+6"]]}])),
    gd(intro="In this box we count the notes.", steps=["QR 10.", "Add QR 5: QR 15."], point="We count the value of each note: 10, then 5 more is 15.", ell="Frame: “There is QR 15.”",
       tier2="Use play notes.", watch="Writing 2 (the notes). Response: “What is each note worth?”", tools=[CO((10, 5))],
       support=SUP(["Lay a QR 10 and a QR 5 play note.", "Count on: 10, 15."], ["Jump 10, then 5 on a number line: 15."], "“Count the value: QR 10 and QR 5 is QR 15.”",
                   [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 10, "+10"], [10, 15, "+5"]]}])),
    gd(intro="In this box we count in 2s.", steps=["Say 12, 14, 16.", "Then 18, 20."], point="Each step adds 2, so after 16 come 18 and 20.", ell="Frame: “16, 18, 20.”",
       tier2="Point along a number track in 2s.", watch="Writing 17. Response: “We jump 2.”",
       tools=[{"k": "numberline", "from": 10, "to": 20, "step": 2, "labels": "all", "jumps": [[16, 18, "+2"], [18, 20, "+2"]]}],
       support=SUP(["Make towers of 2 cubes up to 20.", "Count: 12, 14, 16, 18, 20."], ["Shade every 2nd number on a 100 square from 12 to 20."], "“Each jump is 2 more.”",
                   [{"k": "hundred", "multiples": 2, "window": [1, 20]}])),
    gd(intro="In this box we find the greater number.", steps=["Look at the tens: 4 tens and 5 tens.", "5 tens is more.", "Circle 54."],
       point="We compare the tens first because a ten is worth more than any ones: 54 has 5 tens, 45 has 4.", ell="Frame: “54 is greater than 45.”",
       tier2="Build both with rods and cubes.", watch="Circling 45 (sees 5). Response: “Look at the tens first.”", tools=[{"k": "compare", "a": 45, "b": 54}],
       support=SUP(["Build 45 (4 rods, 5 cubes) and 54 (5 rods, 4 cubes).", "Compare the rods first: 5 rods is more."], ["Mark 45 and 54 on a number line.", "54 is further along."],
                   "“Tens first: 5 tens is more than 4 tens, so 54 is greater.”", [{"k": "bundles", "tens": 5, "ones": 4}, {"k": "numberline", "from": 40, "to": 60, "marks": [45, 54]}])),
]

finish(L)

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 8 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'tenframe', 'count': 8, 'count2': 8}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 14', 'QR 15', 'QR 16'], answer='QR 15', correct_when='Points to or taps QR 15: QR 15', tool={'k': 'coins', 'bills': [10, 5], 'coins': []}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 18 and 20 (or holds up the cards): 18, 20', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 2, 'labels': 'all', 'jumps': [[16, 18, '+2'], [18, 20, '+2']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[45, 54], answer=54, correct_when='Points to or taps 54: 54', tool={'k': 'compare', 'a': 45, 'b': 54}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['25 dh', '1 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'bills': [], 'coins': [25]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'bills': [], 'coins': [10, 10, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'partwhole', 'whole': 20, 'parts': [10, '?']}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'A: ___ dh.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'B: ___ dh.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says 60 and 60 (or holds up the cards): A 60 dh, B 60 dh: the same', tool={'k': 'coins', 'bills': [], 'coins': [10, 10, 10, 10, 10, 10]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'coins', 'bills': [], 'coins': [25, 5, 5, 5, 5, 5]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the set worth 30 dh.', at=1, correct_when='Points to A', tool={'k': 'coins', 'bills': [], 'coins': [25, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'coins', 'bills': [10, 5, 5], 'coins': []}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'partwhole', 'whole': '75 dh', 'parts': ['50 dh', '?']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. A is 5 dh, B is 50 dh. 2 coins can be worth more.', tool={'k': 'coins', 'bills': [], 'coins': [1, 1, 1, 1, 1]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'coins', 'bills': [], 'coins': [10, 5, 5]}),
        dict(mode='point', prompt='Point to the set worth 20 dh.', at=1, correct_when='Points to A', tool={'k': 'coins', 'bills': [], 'coins': [10, 5, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'coins', 'bills': [50, 10, 10, 10, 10, 10], 'coins': []}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['9 dh', '10 dh', '11 dh'], answer='10 dh', correct_when='Points to or taps 10 dh: 10 dh', tool={'k': 'partwhole', 'whole': '60 dh', 'parts': ['50 dh', '?']}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['25 + 10 + 5', '10 + 10 + 10 + 10', '25 + 5 + 5 + 5', '25 + 10 + 1'], answer='25 + 10 + 1', correct_when='Points to or taps 25 + 10 + 1: d) 25 + 10 + 1 (36 dh)', tool={'k': 'coins', 'bills': [], 'coins': [25, 10, 1]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Way 1: ___, Way 2: ___', correct_when='Says e.g. QR 10 + QR 5; QR 5 + QR 5 + QR 5; QR 10 + QR 1 + QR 1 + QR 1 + QR 1 + QR 1 (or holds up the cards) ...', tool={'k': 'coins', 'bills': [10, 5, 5, 5], 'coins': []}),
        dict(mode='build', prompt='Show the same amount with 3 coins, using the coins.', correct_when='Builds it: 80 dh. 3 coins: 50 dh, 25 dh, 5 dh.', tool={'k': 'coins', 'bills': [], 'coins': [25, 25, 10, 10, 10]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Ali: ___, Sara: ___, I know because ___.', correct_when='Says e.g. Ali 10, 10, 10, 10, 10 dh = 50 dh; Sara 25, 25 dh = 50 dh. (or holds up the cards): e.g. Ali 10 ...', tool={'k': 'coins', 'bills': [], 'coins': [10, 10, 10, 10, 10, 25, 25]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): e.g. 25 dh, 25 dh, 10 dh, 10 dh (or 7 coins of 10 dh)', tool={'k': 'coins', 'bills': [], 'coins': [50, 10, 10]}),
        dict(mode='point', prompt='Point to the set worth the same as 50 dh.', at=1, correct_when='Points to A', tool={'k': 'coins', 'bills': [], 'coins': [25, 25]}),
    ],
})
