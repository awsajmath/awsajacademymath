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
        rule="Swap coins, keep the value. One 25 dh coin is worth the same as 5 coins of 5 dh.",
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
        dict(prompt="Tiny says: “5 coins are always more money than 2 coins.” True or false? Explain.",
             svg=labeled([C(1, 1, 1, 1, 1, per=3, k=1.5), C(25, 25, per=2, k=1.5)], gap=60),
             work=TF + fr("I know because ___."), a="False. A is 5 dh, B is 50 dh. 2 coins can be worth more.",
             notes="A: 5 coins, 5 dh. B: 2 coins, 50 dh. Count the value, not the coins."),
    ],
    youdo=[
        dict(stars=1, prompt="One 10 dh coin is worth the same as how many 5 dh coins?", svg=labeled([C(10, per=1, k=2), C(5, 5, per=2, k=2)], gap=60),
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
    gate="if students cannot name coin values or split a small number, stop: run the TA pre-teach (dot patterns: how do you see them? then coins).",
    vocab=[("value", "how much it is worth"), ("worth the same as", "the same value"), ("way", "how we make it")],
    words=["“Is it still 60 dh?”", "“Swap the coins. Count again.”", "“One ___ is worth the same as ___.”", "“How do you know it is the same?”"],
    routine="Make the amount, swap coins, count again, say the stem.",
    route=["Make 60 dh in 10 dh coins.", "Swap coins for one of the same value; count again.", "Say: same value, different coins.",
           "Match 2 sets of the same value.", "Part-whole: the total on top, coins as parts.", "Find another way; explain."],
    ido_watch=["<b>Says A has more (more coins):</b> “Count the value of each.”", "<b>Says 25 coins:</b> “Count in 5s to 25. How many coins?”"],
    talk="Partner A makes an amount. Partner B makes the same amount with different coins. Check by counting.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count both. Which is worth more?”", "<b>Missing coin: writes 125:</b> “75 is the whole. Is the part more than the whole?”"],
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
          stuck="Gate: if splitting small numbers is not secure, run the TA pre-teach dot patterns first.", tools=[PW(20, 10, "?")]),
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
        N("In this problem we check Tiny.", "5 coins of 1 dh are 5 dh; 2 coins of 25 dh are 50 dh. More coins can be less money.", ["A: 5 dh.", "B: 50 dh.", "False."],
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
finish(L)
