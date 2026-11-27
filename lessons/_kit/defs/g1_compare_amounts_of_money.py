"""Grade 1 · Compare amounts of money, taught in riyals and dirhams.
Sources: WRM Y2 Spring Block 1 (Money) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pounds and pence become riyals (QR notes) and dirhams (dh coins), plain notes and coins, no real
designs. Count each amount, then compare: the riyals first; if the riyals are the same, compare the dirhams. More coins
is not always more money. A riyal is worth more than a dirham (QR 23 is more than 23 dh). Write &lt;, &gt; or =. No change
and no adding of 2 amounts (later). Simplified for Grade 1 (SPED / ELL). Support block (no CCSS listed on the site;
it builds 1.NBT.B.3 compare and 2.MD.C.8 money). Test formats practised: 4-option multiple choice, "circle all that
apply", &lt; &gt; =, "Explain why", a 2-step word problem with a working grid. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, finish, labeled, W)
from defs._k_w09 import trk
from defs.g1_count_money_pence import C

MO = lambda coins=(), bills=(): {"k": "coins", "coins": list(coins), "bills": list(bills)}
GR = {"k": "grid", "cols": 8, "rows": 5}
AB = lambda a, b, k=1.5: W(labeled([C(*a, k=k), C(*b, k=k)], gap=60, fs=34))

WARM4 = [
    calc("8 + 7 =", "15", "Add within 20", "fluency"),
    Wm(wq("How much money?", C(25, 10, 1)) + big("{B} dh"), "36 dh", "How much money? 25 dh, 10 dh, 1 dh", "Money", "last month"),
    Wm(wq("Count in 10s.", trk([40, 50, 60, None, None], cell=64, h=60, fs=30)), "70, 80", "Count in 10s: 40, 50, 60, ___, ___", "Count in 10s", "last week"),
    calc("50 − 20 =", "30", "Subtract tens", "last term"),
]

L = dict(
    id="G1_Compare_amounts_of_money", warm_h=30, check_h=46,
    tools=["coins", "compare", "hundred", "numberline"],
    grade="Grade 1",
    title="Compare amounts of money",
    ican="I can compare amounts of money with &lt;, &gt; and =.",
    ccss="",
    wrm="WRM Year 2 · Spring Block 1 · Step 6",
    prereq=[
        dict(q=wq("How much money?", C(10, 10, 10)) + big("{B} dh"), a="30 dh", slide="How much money? 10 dh, 10 dh, 10 dh"),
        dict(q=wq("Circle the greater number.", None, None) + choices(["56", "65"]), a="65", slide="Which is greater: 56 or 65?"),
        dict(q=wq("Circle the riyal note.", None, None) + choices(["QR 5", "5 dh"]), a="QR 5", slide="Which is a riyal note: QR 5 or 5 dh?"),
    ],
    intro=dict(
        vocab=[("more", "the greater amount"), ("less", "the smaller amount"), ("compare", "find which is more or less")],
        svg=AB((10, 10, 5), (25, 25), k=1.3),
        rule="Count each amount. Compare the riyals first. If the riyals are the same, compare the dirhams.",
        stem="___ is more than ___. ___ is less than ___.",
    ),
    ido=[
        dict(prompt="Circle the greater amount.", svg=AB((10, 10, 5), (25, 25)), work=fr("A: {B} dh &nbsp; B: {B} dh") + choices(["A", "B"]), a="25 dh; 50 dh; B",
             notes="A: 10, 20, 25 dh. B: 25, 50 dh. 50 is more than 25, so B is greater. B has fewer coins but more money."),
        dict(prompt="Write &lt;, &gt; or =.", svg=AB((500, 100), (1000,), k=1.2), work=big("QR 6 {B} QR 10"), a="&lt;",
             notes="A: QR 5 and QR 1 make QR 6. B: QR 10. 6 is less than 10, so QR 6 &lt; QR 10."),
        dict(prompt="Write &lt;, &gt; or =. Compare the riyals first.", wide=True, svg=None, work=big("QR 5 and 67 dh {B} QR 2 and 67 dh"), a="&gt;",
             notes="Riyals first: 5 is more than 2. The amount with QR 5 is greater. We do not need the dirhams."),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or =.", svg=AB((25, 10, 5), (10, 10, 10, 10), k=1.3), work=big("A {B} B"), a="= (40 dh and 40 dh)"),
        dict(prompt="Write &lt;, &gt; or =.", wide=True, svg=None, work=big("QR 10 and 9 dh {B} QR 10 and 20 dh"), a="&lt;"),
        dict(prompt="Ben has 23 dh. Ann has QR 23. Circle who has more. Explain why.", svg=None,
             work=choices(["Ben", "Ann"]) + fr("I know because ___."), a="Ann: a riyal is worth more than a dirham"),
        dict(prompt="Circle all the amounts that are more than 50 dh.", svg=None, work=choices(["25 dh", "60 dh", "QR 1", "45 dh"]), a="60 dh and QR 1"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the greater amount.", svg=AB((10, 10), (5, 5)), work=choices(["A", "B"]), a="A (20 dh)"),
        dict(stars=1, prompt="Circle the amount that is less.", svg=AB((500,), (1000,), k=1.2), work=choices(["A", "B"]), a="A (QR 5)"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=None, work=big("35 dh {B} 53 dh"), a="&lt;"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", wide=True, svg=None, work=big("QR 3 and 20 dh {B} QR 3 and 27 dh"), a="&lt; (same riyals, 20 &lt; 27)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=AB((25, 25), (50,)), work=big("A {B} B"), a="= (50 dh and 50 dh)"),
        dict(stars=2, prompt="Circle the greatest amount.", svg=None, work=mc(["QR&nbsp;2 and 5&nbsp;dh", "QR&nbsp;5 and 2&nbsp;dh", "QR&nbsp;2 and 50&nbsp;dh", "QR&nbsp;5 and 20&nbsp;dh"]),
             a="d) QR 5 and 20 dh"),
        dict(stars=3, prompt="Ali has 25 dh, 25 dh and 10 dh. Sara has 50 dh and 5 dh. 1. Count each amount. 2. Circle who has more. 3. Find how much more.",
             multistep=True, work=True, a="Ali 60 dh, Sara 55 dh. Ali has 5 dh more."),
        dict(stars=3, prompt="Tiny says: “A has more coins, so A has more money.” Is Tiny right? Explain why.", svg=AB((5, 5, 5, 5), (25, 10), k=1.2),
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="No: A is 20 dh, B is 35 dh"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=big("QR 5 and 67 dh {B} QR 2 and 67 dh") + big("QR 10 and 9 dh {B} QR 10 and 20 dh"),
             a="&gt;; &lt;"),
        dict(wide=True, prompt="Sara has 30 dh. Ali has QR 3. Circle who has more.", svg=None, work=choices(["Sara", "Ali"]), a="Ali (a riyal is worth more than a dirham)"),
    ],
)
L["student_intro"] = "In this lesson we will compare amounts of money. We look at the riyals first, then the dirhams."
finish_warm(L, WARM4, "Give cubes for box 1, coins for box 2, a hundred square for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 6 · Compare amounts of money (pounds and pence, taught in riyals and dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1OPe27Mn2UbZkfG9BWn-sqVhNYN2bAlSe/view"
L["guide"] = guide(
    one="To compare 2 amounts of money we count each amount, then compare the riyals first and, if they are the same, the dirhams: “___ is more than ___.”",
    dnm="compare the VALUE, not the number of coins; riyals before dirhams (QR 23 is more than 23 dh). The open side of &lt; or &gt; faces the greater amount.",
    model="Plain notes and coins in 2 boxes (A and B); count each box; the compare symbols with “the open mouth faces the greater amount”.",
    avoid="Adding 2 amounts or finding change (later); real coin and note designs.",
    strands=["add within 20 (fluency)", "money (last month)", "count in 10s (last week)", "subtract tens (last term)"],
    checks=["30 dh.", "65 is greater than 56.", "QR 5 is a note."],
    gate="if counting a set of coins is not secure, stay here: count coins, the most first, before comparing.",
    vocab=[("more", "the greater amount"), ("less", "the smaller amount"), ("compare", "find which is more or less")],
    words=["“How much is in A? How much is in B?”", "“Are the riyals the same? Then look at the dirhams.”", "“Which side is greater? Open the mouth to it.”"],
    routine="Count A, count B, compare the riyals, then the dirhams, write the symbol, say the sentence.",
    route=["Recap: count a set of coins, the most first.", "Compare 2 sets of coins: count each, then compare.",
           "Compare notes: QR 6 and QR 10.", "Riyals and dirhams: riyals first; same riyals, then dirhams.",
           "Unit trap: 23 dh and QR 23.", "More coins is not always more money."],
    ido_watch=["<b>Chooses the box with more coins:</b> “Count the value, not the coins.”",
               "<b>Compares the dirhams first:</b> “Riyals first. They are worth more.”"],
    talk="Partner A counts box A, partner B counts box B; together say “___ is more than ___.” Swap boxes.",
    wedo_watch=["<b>Says Ben has more (same number 23):</b> “Is a riyal or a dirham worth more?”",
                "<b>Writes the symbol the wrong way:</b> “The open side faces the greater amount. Say it, then write it.”"],
    stuck="Use real plain coins and notes. Count each set onto a hundred square, then compare.",
    indep="Check every student's first ★ problem within 2 minutes. Coins and a hundred square on every desk. Read each question aloud.",
    skip="Protect: count each amount and compare; riyals before dirhams. Leave the 2-step problem and Explain item until comparing is secure.",
    exits=["&gt; and &lt;: compares riyals first, then dirhams.", "Ali: knows QR 3 is more than 30 dh."],
    show="Show QR 10 and 9 dh and QR 10 and 20 dh. “The riyals are the same. What do we look at next?”",
    stems="“___ is more than ___.” “___ is less than ___.” “The riyals are the same, so I compare the dirhams.”",
    support="Plain coins and notes, a hundred square, compare symbol cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: more, less, compare.",
                      point="We compare the value of the money, not the number of coins, so we count each amount first.",
                      ell="Hold 2 sets of coins: point and say “more”, “less”. Students echo with gestures (arms wide, arms close).",
                      student="“B is more than A.” Rehearse: choral, partner, on your own.",
                      tier2="Count each set with real coins on a hundred square; the set that reaches further is more.",
                      watch="Students who choose the set with more coins. Response: “Count the value.”")

attach(L, {
    "prereq": [
        N("In this problem we count coins.", "3 coins of 10 dh: 10, 20, 30.", ["Count in 10s.", "Write 30."], "Frame: “There are 30 dh.”",
          "Use real coins.", "Writing 3. Response: “Count the value, not the coins.”", tools=[MO([10, 10, 10])]),
        N("In this problem we compare numbers.", "65 has 6 tens; 56 has 5 tens, so 65 is greater.", ["Look at the tens.", "6 tens is more.", "Circle 65."],
          "Frame: “65 is greater than 56.”", "Use base 10.", "Circling 56. Response: “Compare the tens first.”"),
        N("In this problem we find the note.", "Riyals (QR) are notes; dirhams (dh) are coins.", ["Read QR.", "QR is a note.", "Circle QR 5."],
          "Frame: “QR 5 is a riyal note.”", "Show a plain note and a coin.", "Circling 5 dh. Response: “dh is a coin.”"),
    ],
    "ido": [
        N("In this problem we compare 2 sets of coins.", "A is 25 dh, B is 50 dh: B is greater, with fewer coins.", ["Count A: 25 dh.", "Count B: 50 dh.", "50 is more: circle B."],
          "Frame: “B is more than A.”", "Use real coins.", "Circling A (more coins). Response: “Count the value.”",
          say="“How much is in A? How much is in B?”", tools=[MO([10, 10, 5]), MO([25, 25])]),
        N("In this problem we compare notes.", "A is QR 6, B is QR 10; 6 is less than 10.", ["Count A: QR 6.", "Count B: QR 10.", "Write &lt;."],
          "Frame: “QR 6 is less than QR 10.”", "Use plain notes.", "Writing &gt; (A has 2 notes). Response: “Count the value.”", tools=[MO([], [5, 1])]),
        N("In this problem we compare riyals and dirhams.", "Compare the riyals first: QR 5 is more than QR 2.", ["Look at the riyals: 5 and 2.", "5 is more.", "Write &gt;."],
          "Frame: “QR 5 and 67 dh is more than QR 2 and 67 dh.”", "Cover the dirhams with a hand.", "Writing = (67 and 67). Response: “Riyals first.”"),
    ],
    "wedo": [
        N("In this problem we find equal amounts.", "A is 25 + 10 + 5 = 40 dh; B is 40 dh: equal.", ["Count A: 40.", "Count B: 40.", "Write =."],
          "Frame: “A is equal to B.”", "Use real coins.", "Writing &lt; (A has fewer coins). Response: “Count the value.”", tools=[MO([25, 10, 5]), MO([10, 10, 10, 10])]),
        N("In this problem the riyals are the same.", "QR 10 and QR 10 are equal, so compare the dirhams: 9 is less than 20.", ["Riyals: 10 and 10, the same.", "Dirhams: 9 and 20.", "Write &lt;."],
          "Frame: “The riyals are the same, so I compare the dirhams.”", "Cover the riyals.", "Writing &gt; (9 looks big). Response: “Is 9 more than 20?”"),
        N("In this problem we look at the units.", "QR 23 is 23 riyal notes; 23 dh is only coins: Ann has more.", ["Read the units: dh and QR.", "A riyal is worth more.", "Circle Ann."],
          "Frame: “Ann has more because a riyal is worth more than a dirham.”", "Show QR 1 note and 1 dh coin.", "Saying they are equal. Response: “Read the units.”"),
        N("In this problem we circle all that fit.", "60 dh and QR 1 (100 dh) are more than 50 dh.", ["Check each amount.", "Is it more than 50?", "Circle all that are."],
          "Frame: “60 dh is more than 50 dh.”", "Use a hundred square.", "Not circling QR 1. Response: “QR 1 is 100 dh.”", tell="“There can be more than 1 answer.”"),
    ],
    "youdo": [
        N("In this problem we compare coins.", "A is 20 dh, B is 10 dh.", ["Count A.", "Count B.", "Circle the greater."], "Frame: “A is more than B.”",
          "Use real coins.", "Circling B. Response: “Count the value.”", tell="“Count each box first.”", tools=[MO([10, 10]), MO([5, 5])]),
        N("In this problem we find the amount that is less.", "QR 5 is less than QR 10.", ["Read A: QR 5.", "Read B: QR 10.", "Circle A."], "Frame: “QR 5 is less than QR 10.”",
          "Use plain notes.", "Circling B. Response: “Less means smaller.”", tell="“Less means the smaller amount.”"),
        N("In this problem we compare dirhams.", "35 has 3 tens, 53 has 5 tens: 35 is less.", ["Compare the tens.", "3 tens is less.", "Write &lt;."], "Frame: “35 dh is less than 53 dh.”",
          "Use base 10.", "Writing &gt;. Response: “The open side faces the greater.”", tell="“The open side faces the greater amount.”"),
        N("In this problem the riyals are the same.", "QR 3 and QR 3: compare the dirhams, 20 &lt; 27.", ["Riyals the same.", "Dirhams: 20 and 27.", "Write &lt;."],
          "Frame: “The riyals are the same, so I compare the dirhams.”", "Cover the riyals.", "Writing =. Response: “Look at the dirhams.”", tell="“Riyals first, then dirhams.”"),
        N("In this problem we find equal amounts.", "25 + 25 = 50 and 50: equal.", ["Count A: 50.", "Count B: 50.", "Write =."], "Frame: “A is equal to B.”",
          "Use real coins.", "Writing &gt; (A has 2 coins). Response: “Count the value.”", tell="“Same value means =.”", tools=[MO([25, 25]), MO([50])]),
        N("In this problem we choose the greatest.", "QR 5 is the most riyals; then QR 5 and 20 dh beats QR 5 and 2 dh.", ["Find the most riyals: QR 5.", "2 have QR 5.", "Compare dirhams: circle d."],
          "Frame: “QR 5 and 20 dh is the greatest.”", "Cover the dirhams first.", "Circling c (50 dh). Response: “Riyals first.”", tell="“Read all 4 answers first.”"),
        N("In this problem we do 3 steps.", "Ali: 25 + 25 + 10 = 60. Sara: 50 + 5 = 55. 60 − 55 = 5.", ["Count Ali: 60 dh.", "Count Sara: 55 dh.", "Compare and find the difference: 5 dh."],
          "Frame: “Ali has 5 dh more than Sara.”", "Use coins and a hundred square on the grid.", "Counting coins (3 and 2). Response: “Count the value.”",
          tell="“Do step 1, then step 2, then step 3.”", reveals="Counts and compares amounts. Skip if overloaded.", tools=[MO([25, 25, 10]), MO([50, 5]), GR]),
        N("In this problem we check Tiny’s idea.", "A is 4 coins but only 20 dh; B is 2 coins and 35 dh.", ["Count A: 20.", "Count B: 35.", "Circle No."],
          "Frame: “Tiny is wrong because B is 35 dh and A is 20 dh.”", "Use real coins.", "Circling Yes. Response: “Count the value.”",
          tell="“Count the value, not the coins.”", tools=[MO([5, 5, 5, 5]), MO([25, 10])]),
    ],
    "exit": [
        N("In this problem we compare riyals and dirhams.", "Riyals first (5 &gt; 2); same riyals, then dirhams (9 &lt; 20).", ["Compare riyals.", "If the same, compare dirhams.", "Write the symbol."],
          "Read the question aloud.", "Read aloud; no prompting.", "Comparing dirhams first. Note it.", reveals="Compares riyals first, then dirhams."),
        N("In this problem we look at the units.", "QR 3 is 300 dh: more than 30 dh.", ["Read the units.", "Circle Ali."], "Read the question aloud.",
          "Read aloud.", "Circling Sara. Note it.", reveals="Knows a riyal is worth more than a dirham."),
    ],
})
finish(L)
