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
    Wm(wq("Count the money.", C(25, 10, 1)) + big("{B} dh"), "36 dh", "Count the money: 25 dh, 10 dh, 1 dh", "Money", "last month"),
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
        dict(q=wq("Count the money.", C(10, 10, 10)) + big("{B} dh"), a="30 dh", slide="Count the money: 10 dh, 10 dh, 10 dh"),
        dict(q=wq("Circle the greater number.", None, None) + choices(["56", "65"]), a="65", slide="Circle the greater number: 56 or 65."),
        dict(q=wq("Circle the riyal note.", None, None) + choices(["QR 5", "5 dh"]), a="QR 5", slide="Circle the riyal note: QR 5 or 5 dh."),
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
        dict(prompt="Write &lt;, &gt; or =.", svg=AB((500, 100), (1000,), k=1.2), work=big("QR 6 {B} QR 10"), a="<",
             notes="A: QR 5 and QR 1 make QR 6. B: QR 10. 6 is less than 10, so QR 6 &lt; QR 10."),
        dict(prompt="Write &lt;, &gt; or =. Compare the riyals first.", wide=True, svg=None, work=big("QR 5 and 67 dh {B} QR 2 and 67 dh"), a=">",
             notes="Riyals first: 5 is more than 2. The amount with QR 5 is greater. We do not need the dirhams."),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or =.", svg=AB((25, 10, 5), (10, 10, 10, 10), k=1.3), work=big("A {B} B"), a="= (40 dh and 40 dh)"),
        dict(prompt="Write &lt;, &gt; or =.", wide=True, svg=None, work=big("QR 10 and 9 dh {B} QR 10 and 20 dh"), a="<"),
        dict(prompt="Bilal has 23 dh. Amal has QR 23. Circle who has more. Explain why.", svg=None,
             work=choices(["Bilal", "Amal"]) + fr("I know because ___."), a="Amal: a riyal is worth more than a dirham"),
        dict(prompt="Circle all the amounts that are more than 50 dh.", svg=None, work=choices(["25 dh", "60 dh", "QR 1", "45 dh"]), a="60 dh and QR 1"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the greater amount.", svg=AB((10, 10), (5, 5)), work=choices(["A", "B"]), a="A (20 dh)"),
        dict(stars=1, prompt="Circle the amount that is less.", svg=AB((500,), (1000,), k=1.2), work=choices(["A", "B"]), a="A (QR 5)"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=None, work=big("35 dh {B} 53 dh"), a="<"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", wide=True, svg=None, work=big("QR 3 and 20 dh {B} QR 3 and 27 dh"), a="< (same riyals, 20 < 27)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=AB((25, 25), (50,)), work=big("A {B} B"), a="= (50 dh and 50 dh)"),
        dict(stars=2, prompt="Circle the greatest amount.", svg=None, work=mc(["QR&nbsp;2 and 5&nbsp;dh", "QR&nbsp;5 and 2&nbsp;dh", "QR&nbsp;2 and 50&nbsp;dh", "QR&nbsp;5 and 20&nbsp;dh"]),
             a="d) QR 5 and 20 dh"),
        dict(stars=3, prompt="Ali has 25 dh, 25 dh and 10 dh. Sara has 50 dh and 5 dh. 1. Count each amount. 2. Circle who has more. 3. Find how much more.",
             multistep=True, work=True, a="Ali 60 dh, Sara 55 dh. Ali has 5 dh more."),
        dict(stars=3, prompt="Badr says: “A has more coins, so A has more money.” Circle Yes or No. Explain why.", svg=AB((5, 5, 5, 5), (25, 10), k=1.2),
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="No: A is 20 dh, B is 35 dh"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=big("QR 4 and 15 dh {B} QR 7 and 15 dh") + big("QR 8 and 30 dh {B} QR 8 and 3 dh"),
             a="<; >"),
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
    wedo_watch=["<b>Says Bilal has more (same number 23):</b> “Is a riyal or a dirham worth more?”",
                "<b>Writes the symbol the wrong way:</b> “The open side faces the greater amount. Say it, then write it.”"],
    stuck="Use real plain coins and notes. Count each set onto a hundred square, then compare.",
    indep="Check every student's first ★ problem within 2 minutes. Coins and a hundred square on every desk. Read each question aloud.",
    skip="Protect: count each amount and compare; riyals before dirhams. Leave the 2-step problem and Explain item until comparing is secure.",
    exits=["&lt; and &gt;: compares riyals first, then dirhams.", "Ali: knows QR 3 is more than 30 dh."],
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
        N("In this problem we look at the units.", "QR 23 is 23 riyal notes; 23 dh is only coins: Amal has more.", ["Read the units: dh and QR.", "A riyal is worth more.", "Circle Amal."],
          "Frame: “Amal has more because a riyal is worth more than a dirham.”", "Show QR 1 note and 1 dh coin.", "Saying they are equal. Response: “Read the units.”"),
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
        N("In this problem we check Badr’s idea.", "A is 4 coins but only 20 dh; B is 2 coins and 35 dh.", ["Count A: 20.", "Count B: 35.", "Circle No."],
          "Frame: “Badr is wrong because B is 35 dh and A is 20 dh.”", "Use real coins.", "Circling Yes. Response: “Count the value.”",
          tell="“Count the value, not the coins.”", tools=[MO([5, 5, 5, 5]), MO([25, 10])]),
    ],
    "exit": [
        N("In this problem we compare riyals and dirhams.", "Riyals first (4 &lt; 7); same riyals, then dirhams (30 &gt; 3).", ["Compare riyals.", "If the same, compare dirhams.", "Write the symbol."],
          "Read the question aloud.", "Read aloud; no prompting.", "Comparing dirhams first. Note it.", reveals="Compares riyals first, then dirhams."),
        N("In this problem we look at the units.", "QR 3 is 300 dh: more than 30 dh.", ["Read the units.", "Circle Ali."], "Read the question aloud.",
          "Read aloud.", "Circling Sara. Note it.", reveals="Knows a riyal is worth more than a dirham."),
    ],
})
finish(L)


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): tools on every problem, support card on every problem, warm-up guides ----------
import re as _re  # noqa: E402
from lessons import _gd  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


CMP = lambda a, b: {"k": "compare", "a": a, "b": b}


def _sets(a, b, ta, tb, notes=False):
    u = (lambda v: f"QR {v}") if notes else (lambda v: f"{v} dh")
    rel = "more than" if ta > tb else ("less than" if ta < tb else "equal to")
    return dict(concrete=[f"Put the {'notes' if notes else 'coins'} for A and B in 2 trays.", f"Count each tray, biggest first: A {u(ta)}, B {u(tb)}.",
                          f"Stack cubes for each amount{' (1 cube for each riyal)' if notes else ' (a rod for each 10)'}. Stand them side by side."],
                visual=[f"Write the total under each box: {ta} and {tb}.", "Draw the 2 towers or bars. The taller one is more."],
                say=f"“A is {rel} B. We count the value, not the {'notes' if notes else 'coins'}.”",
                tools=[MO([] if notes else list(a), list(a) if notes else []), MO([] if notes else list(b), list(b) if notes else []), CMP(ta, tb)])


def _qr(r1, d1, r2, d2):
    same = r1 == r2
    return dict(concrete=[f"Put QR {r1} in notes and {d1} dh in coins in tray A; QR {r2} and {d2} dh in tray B.",
                          "Compare the notes first." + (" They are the same, so compare the coins." if same else ""),
                          f"{'Count the coins' if same else 'More riyals is more money'}."],
                visual=["Draw a riyal column and a dirham column for each amount.", f"Circle the {'dirhams' if same else 'riyals'}: {d1 if same else r1} and {d2 if same else r2}."],
                say=("“The riyals are the same, so I compare the dirhams.”" if same else "“Riyals first. A riyal is worth more than a dirham.”"),
                tools=[MO([], [r1]), MO([], [r2]), CMP(d1 if same else r1, d2 if same else r2)])


_sup(L["prereq"][0], **_sets((10, 10, 10), (), 30, 0) | dict(say="“3 coins of 10 dh: 10, 20, 30.”", tools=[MO([10, 10, 10]), {"k": "bundles", "tens": 3, "ones": 0}],
     visual=["Jump 10, 10, 10 on a number line: 30."], concrete=["Put a rod on each 10 dh coin.", "Count the rods in 10s: 30."]))
_settools(L["prereq"][1], [CMP(56, 65), {"k": "bundles", "tens": 6, "ones": 5}])
_sup(L["prereq"][1], concrete=["Build 56 and 65 with rods and cubes.", "Count the rods: 5 and 6."], visual=["Mark 56 and 65 on a number line.", "65 is further along."],
     say="“65 has more tens, so it is greater.”", tools=[CMP(56, 65), {"k": "bundles", "tens": 5, "ones": 6}, {"k": "bundles", "tens": 6, "ones": 5}])
_settools(L["prereq"][2], [MO([5], [5])])
_sup(L["prereq"][2], concrete=["Hold a plain QR 5 note and a 5 dh coin.", "Note is paper: riyals. Coin is metal: dirhams."], visual=["Draw a rectangle (note) and a circle (coin).", "Write QR on the rectangle, dh on the circle."],
     say="“QR is a note. dh is a coin.”", tools=[MO([5], [5])])
_sup(L["ido"][0], **_sets((10, 10, 5), (25, 25), 25, 50))
_sup(L["ido"][1], **_sets((5, 1), (10,), 6, 10, notes=True))
_settools(L["ido"][2], [MO([], [5]), MO([], [2]), CMP(5, 2)])
_sup(L["ido"][2], **_qr(5, 67, 2, 67))
_sup(L["wedo"][0], **_sets((25, 10, 5), (10, 10, 10, 10), 40, 40))
_settools(L["wedo"][1], [MO([], [10]), CMP(9, 20)])
_sup(L["wedo"][1], **_qr(10, 9, 10, 20))
_settools(L["wedo"][2], [MO([1], [1]), CMP(23, 2300)])
_sup(L["wedo"][2], concrete=["Hold a QR 1 note and a 1 dh coin.", "A QR 1 note is worth 100 dh.", "So QR 23 is much more than 23 dh."], visual=["Draw 1 riyal as a hundred square, 1 dirham as 1 square.", "23 of each: the riyals are far more."],
     say="“Same number, different units. A riyal is worth more than a dirham.”", tools=[MO([1], [1]), {"k": "hundred", "shade": [1]}])
_settools(L["wedo"][3], [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [25, 45, 50, 60, 100]}, MO([25, 50])])
_sup(L["wedo"][3], concrete=["Make each amount with coins. QR 1 is 100 dh.", "Put a 50 dh coin as the line. Which amounts are bigger?"], visual=["Mark 25, 45, 60 and 100 on a 0 to 100 line.", "Circle the marks after 50."],
     say="“More than 50 means after 50 on the line. QR 1 is 100 dh.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [25, 45, 50, 60, 100]}])
_sup(L["youdo"][0], **_sets((10, 10), (5, 5), 20, 10))
_settools(L["youdo"][1], [MO([], [5]), MO([], [10]), CMP(5, 10)])
_sup(L["youdo"][1], **_sets((5,), (10,), 5, 10, notes=True))
_settools(L["youdo"][2], [CMP(35, 53), {"k": "bundles", "tens": 3, "ones": 5}, {"k": "bundles", "tens": 5, "ones": 3}])
_sup(L["youdo"][2], concrete=["Build 35 and 53 with rods and cubes.", "Count the rods: 3 and 5."], visual=["Mark 35 and 53 on a number line.", "35 comes first: it is less."],
     say="“3 tens is less than 5 tens, so 35 dh &lt; 53 dh.”", tools=[CMP(35, 53), {"k": "bundles", "tens": 3, "ones": 5}, {"k": "bundles", "tens": 5, "ones": 3}])
_settools(L["youdo"][3], [MO([], [1, 1, 1]), CMP(20, 27)])
_sup(L["youdo"][3], **_qr(3, 20, 3, 27))
_sup(L["youdo"][4], **_sets((25, 25), (50,), 50, 50))
_settools(L["youdo"][5], [MO([], [5]), MO([], [2]), CMP(20, 2)])
_sup(L["youdo"][5], concrete=["Make the 4 amounts with notes and coins.", "Put the ones with QR 5 to one side.", "Of those, count the coins: 2 dh and 20 dh."], visual=["Write each amount in a riyal column and a dirham column.", "Circle the most riyals, then the most dirhams."],
     say="“Riyals first: QR 5. Then the dirhams: 20 dh is more than 2 dh.”", tools=[MO([], [5]), CMP(20, 2)])
_sup(L["youdo"][6], **_sets((25, 25, 10), (50, 5), 60, 55) | dict(ideas="Find how much more: count on from 55 to 60: 5 dh."))
_sup(L["youdo"][7], **_sets((5, 5, 5, 5), (25, 10), 20, 35))
_settools(L["exit"][0], [MO([], [4]), MO([], [7]), CMP(4, 7), CMP(30, 3)])
_sup(L["exit"][0], **_qr(4, 15, 7, 15))
_settools(L["exit"][1], [MO([], [1, 1, 1]), MO([10, 10, 10]), CMP(30, 300)])
_sup(L["exit"][1], concrete=["Make 30 dh with 3 coins of 10 dh.", "Make QR 3 with 3 notes. Each note is 100 dh."], visual=["Draw 3 hundred squares and 3 rods.", "300 dh is more than 30 dh."],
     say="“A riyal is worth more than a dirham. Ali has more.”", tools=[MO([], [1, 1, 1]), MO([10, 10, 10]), CMP(30, 300)])

L["warm4_guides"] = [
    _gd(intro="In this box we add 8 and 7.", steps=["Show 8 on a ten frame.", "Move 2 from the 7 to make 10.", "10 and 5 is 15."], point="Make 10 first: 7 is 2 and 5.",
        ell="Frame: “8 + 7 = ___.”", tier2="Use two ten frames.", watch="Writing 14 or 16. Response: “Fill the frame first.”",
        tools=[{"k": "tenframe", "count": 8, "count2": 7}],
        support=dict(concrete=["Put 8 and 7 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 5 is 15."], visual=["Draw a number line 0 to 20.", "Jump 2 to 10, then 5 more."],
                     say="“Make 10. 10 and 5 is 15.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we count the money.", steps=["Start with 25 dh.", "Count on 10: 35.", "Count on 1: 36."], point="Start with the coin worth the most.",
        ell="Frame: “There are ___ dh.”", tier2="Use real coins.", watch="Writing 3 (coins). Response: “Read each value.”",
        tools=[MO([25, 10, 1])],
        support=dict(concrete=["Use coin cards 25, 10, 1.", "Count on from 25: 35, 36."], visual=["Jump 25, then 10, then 1 on a number line."],
                     say="“25, 35, 36.”", tools=[MO([25, 10, 1]), {"k": "numberline", "from": 0, "to": 40, "step": 5, "jumps": [[0, 25, "+25"], [25, 35, "+10"], [35, 36, "+1"]]}])),
    _gd(intro="In this box we count in 10s.", steps=["Say 40, 50, 60.", "1 more ten: 70.", "1 more ten: 80."], point="Each count is 1 more ten.",
        ell="Count aloud together in 10s.", tier2="Lay down rods while counting.", watch="Writing 61, 62. Response: “Count in tens.”",
        tools=[{"k": "numbertrack", "from": 40, "to": 80, "hide": [70, 80]}],
        support=dict(concrete=["Lay down 4 rods: 40. Add rods: 50, 60, 70, 80."], visual=["Shade the 10s column on a hundred square.", "Read down: 40 to 80."],
                     say="“1 more ten each time.”", tools=[{"k": "bundles", "tens": 8, "ones": 0}, {"k": "hundred", "multiples": 10, "hide": [70, 80]}])),
    _gd(intro="In this box we subtract 20 from 50.", steps=["50 is 5 tens.", "Take away 2 tens.", "3 tens: 30."], point="5 − 2 = 3, so 50 − 20 = 30.",
        ell="Frame: “5 tens take away 2 tens is ___ tens.”", tier2="Use rods.", watch="Writing 3. Response: “3 tens is 30.”",
        tools=[{"k": "bundles", "tens": 5, "ones": 0}],
        support=dict(concrete=["Lay down 5 rods.", "Take away 2 rods.", "Count in 10s: 30."], visual=["Draw a number line in 10s.", "Jump back 20 from 50: 30."],
                     say="“5 tens take away 2 tens is 3 tens.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[50, 30, "−20"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['35 dh', '36 dh', '37 dh'], answer='36 dh', correct_when='Points to or taps 36 dh: 36 dh', tool={'k': 'coins', 'coins': [25, 10, 1], 'bills': []}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 70 and 80 (or holds up the cards): 70, 80', tool={'k': 'numbertrack', 'from': 40, 'to': 80, 'hide': [70, 80]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 20 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dh', tool={'k': 'coins', 'coins': [10, 10, 10], 'bills': []}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[56, 65], answer=65, correct_when='Points to or taps 65: 65', tool={'k': 'compare', 'a': 56, 'b': 65}),
        dict(mode='tap', card='word', prompt='Point to the riyal note.', choices=['QR 5', '5 dh'], answer='QR 5', correct_when='Points to or taps QR 5: QR 5', tool={'k': 'coins', 'coins': [5], 'bills': [5]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'A: ___ dh B: ... dh.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': 'A: 25 dh B: ___ dh.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 25 and 50 (or holds up the cards): 25 dh; 50 dh; B', tool={'k': 'coins', 'coins': [10, 10, 5], 'bills': []}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: <', tool={'k': 'coins', 'coins': [], 'bills': [5, 1]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'coins', 'coins': [], 'bills': [5]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows =: = (40 dh and 40 dh)', tool={'k': 'coins', 'coins': [25, 10, 5], 'bills': []}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: <', tool={'k': 'coins', 'coins': [], 'bills': [10]}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Bilal', 'Amal'], answer='Amal', correct_when='Points to or taps Amal: Amal: a riyal is worth more than a dirham', tool={'k': 'coins', 'coins': [1], 'bills': [1]}),
        dict(mode='point', prompt='Point to all the amounts that are more than 50 dh.', correct_when='Points to 60 dh and QR 1', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [25, 45, 50, 60, 100]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the greater amount.', correct_when='Points to A (20 dh)', tool={'k': 'coins', 'coins': [10, 10], 'bills': []}),
        dict(mode='point', prompt='Point to the amount that is less.', correct_when='Points to A (QR 5)', tool={'k': 'coins', 'coins': [], 'bills': [5]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: <', tool={'k': 'compare', 'a': 35, 'b': 53}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: < (same riyals, 20 < 27)', tool={'k': 'coins', 'coins': [], 'bills': [1, 1, 1]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows =: = (50 dh and 50 dh)', tool={'k': 'coins', 'coins': [25, 25], 'bills': []}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['QR 2 and 5 dh', 'QR 5 and 2 dh', 'QR 2 and 50 dh', 'QR 5 and 20 dh'], answer='QR 5 and 20 dh', correct_when='Points to or taps QR 5 and 20 dh: d) QR 5 and 20 dh', tool={'k': 'coins', 'coins': [], 'bills': [5]}),
        dict(mode='point', prompt='Point to how much more.', correct_when='Points to Ali 60 dh, Sara 55 dh. Ali has 5 dh more.', tool={'k': 'coins', 'coins': [25, 25, 10], 'bills': []}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Badr right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: A is 20 dh, B is 35 dh', tool={'k': 'coins', 'coins': [5, 5, 5, 5], 'bills': []}),
    ],
    "exit": [
        dict(mode='say', prompt='Say greater than, less than or equal to: QR 4 and 15 dh, QR 7 and 15 dh; then QR 8 and 30 dh, QR 8 and 3 dh.', frame='QR 4 and 15 dh is ___ QR 7 and 15 dh.', correct_when='Says it (or shows the sign cards): <; >', tool={'k': 'coins', 'coins': [], 'bills': [4]}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Sara', 'Ali'], answer='Ali', correct_when='Points to or taps Ali: Ali (a riyal is worth more than a dirham)', tool={'k': 'coins', 'coins': [], 'bills': [1, 1, 1]}),
    ],
})
