"""Grade 1 · Count money - pounds (site title "Count money - pounds (notes and coins) (US: dollars & cents)"), taught
in riyals. Sources: WRM Y2 Spring Block 1 (Money) Step 2 teaching slides and its Guide D teaching guide (Curriculum
Hub). Pounds become riyals: plain gray notes marked QR 1, QR 5, QR 10, QR 50 (Qatar has riyal notes, no riyal coins),
no real designs. A note's value is written on it; count on in that value, the note worth the most first, and always
write "QR". Amounts stay under QR 100. Test formats: 4-option multiple choice, written list with no picture, true or
false with "Explain", column addition, a 2-step word problem with a working grid. Year build yb41 (24 Nov)."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, big, fr, choices, TF, wq, Wm, calc, labeled, named_rows,
                        col_sum, rect_parts, square_grid)  # noqa: F401
from defs._k_w09 import trk
from defs.g1_count_money_pence import C
import re
import svg
from defs._yb41 import F


def sets2(pics, names, gap=50, fs=30):
    """2 (or more) pictures side by side, bottoms lined up, a name under each."""
    sizes = [tuple(float(x) for x in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p).groups()) for p in pics]
    H = max(h for _, h in sizes)
    b, x = "", 4
    for p, (w, h), nm in zip(pics, sizes, names):
        b += f'<g transform="translate({x:.1f},{H-h:.1f})">{re.sub(r"^<svg[^>]*>|</svg>$", "", p.strip())}</g>'
        b += f'<text x="{x+w/2:.1f}" y="{H+fs+8}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{nm}</text>'
        x += w + gap
    return svg._svg(x - gap + 4, H + fs + 14, b)


def Q(*riyals, per=2, **k):
    """plain riyal notes in rows of `per` (values in riyals)."""
    return C(*(r * 100 for r in riyals), per=per, **k)


WARM4 = [
    calc("13 − 5 =", "8", "Subtract within 20", "fluency"),
    Wm(wq("Circle the shape with 3 quarters shaded.", labeled([square_grid(2, 2, shaded=(0, 1, 2), s=100), square_grid(2, 2, shaded=(0,), s=100)], gap=40))
       + choices(["A", "B"]), "A", "Which shape has 3 quarters shaded?", "Fractions", "last week"),
    Wm(wq("Count in 10s.", trk([40, 50, 60, None, None], cell=64, h=60, fs=30)), "70, 80", "Count in 10s: 40, 50, 60, ___, ___", "Count in 10s", "last month"),
    calc("40 + 10 =", "50", "Add tens", "last term"),
]

L = dict(
    id="G1_Count_money_pounds", warm_h=30, check_h=46,
    tools=["coins", "numbertrack", "hundred", "numberline"],
    grade="Grade 1",
    title="Count money - riyals (notes and coins)",
    slug="g1-count-money-pounds-notes-and-coins-us-dollars-cents",  # old title "Count money - pounds (notes and coins) (US: dollars & cents)": the slug keeps the live URL
    ican="I can count riyal notes to find how much money.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 2",
    prereq=[
        dict(q=wq("Count in 10s.", trk([10, 20, 30, None], cell=66, h=62, fs=30)), a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q=wq("What is this note worth?", Q(5)) + choices(["QR 5", "QR 1"]), a="QR 5", slide="What is this note worth: QR 5 or QR 1?"),
        dict(q=wq("Count in 5s.", trk([5, 10, 15, None], cell=66, h=62, fs=30)), a="20", slide="Count in 5s: 5, 10, 15, ___"),
    ],
    intro=dict(
        vocab=[("note", "paper money"), ("riyal (QR)", "QR 5 means 5 riyals"), ("total", "all the money together")],
        svg=Q(1, 5, 10, 50, per=4),
        rule="Count the value, not the notes. Start with the note worth the most. Always write QR.",
        stem="There are ___ notes of QR ___. The total is QR ___.",
    ),
    ido=[
        dict(prompt="How much money?", svg=Q(5, 5, 5, 5), work=fr("4 notes of QR 5") + big("QR {B}"), a="QR 20",
             notes="Each note is worth QR 5, so count in 5s: 5, 10, 15, 20. 4 notes, QR 20."),
        dict(prompt="How much money?", svg=Q(5, 10, 1, 10, 10), work=big("QR {B}"), a="QR 36",
             notes="Order the notes, the most first: 10, 10, 10, 5, 1. Count on: 10, 20, 30, 35, 36. QR 36."),
    ],
    wedo=[
        dict(prompt="How much money?", svg=Q(10, 10, 10), work=big("QR {B}"), a="QR 30", notes="Count in 10s: 10, 20, 30. QR 30."),
        dict(prompt="How much money?", svg=Q(10, 50, 1, 5, 10, 1), work=big("QR {B}"), a="QR 77",
             notes="Most first: 50, 60, 70, 75, 76, 77. QR 77."),
        dict(prompt="How much money? QR 50, QR 10, QR 5, QR 5, QR 1", work=big("QR {B}"), a="QR 71",
             notes="No picture: read each note. 50, 60, 65, 70, 71. QR 71."),
        dict(prompt="True or false? 4 notes of QR 5 are worth the same as 2 notes of QR 10. Explain.",
             svg=named_rows([("A", Q(5, 5, 5, 5)), ("B", Q(10, 10))], fs=30, lw=50, gap=24),
             work=TF + fr("I know because ___."), a="True. Both are QR 20.",
             notes="A: 5, 10, 15, 20. B: 10, 20. Both QR 20, so true. More notes is not more money."),
    ],
    youdo=[
        dict(stars=1, prompt="How much money?", svg=Q(10, 10, 10, 10, 10), work=big("QR {B}"), a="QR 50"),
        dict(stars=1, prompt="How much money?", svg=Q(5, 5, 5), work=big("QR {B}"), a="QR 15"),
        dict(stars=1, prompt="Circle the note worth the most.", svg=Q(5, 50, 10, 1), work=choices(["QR 5", "QR 50", "QR 10", "QR 1"]), a="QR 50"),
        dict(stars=2, prompt="How much money?", svg=Q(10, 5, 1, 10, 1), work=big("QR {B}"), a="QR 27"),
        dict(stars=2, prompt="Find the total. QR 50, QR 10, QR 10, QR 10, QR 5", work=big("QR {B}"), a="QR 85"),
        dict(stars=2, prompt="Amna has QR 45. Ali has QR 38. Add in columns. How much money in all?", svg=col_sum(45, 38), a="QR 83"),
        dict(stars=3, prompt="Who has more money? Explain.", svg=named_rows([("Sara", Q(5, 5, 5, 1)), ("Omar", Q(10, 5))], fs=30, lw=110, gap=24),
             work=choices(["Sara", "Omar"]) + fr("I know because ___."), a="Sara (QR 16). Omar has QR 15."),
        dict(stars=3, prompt="Mona has 2 notes of QR 10 and 3 notes of QR 5. Her dad gives her QR 50. How much money does she have now?",
             multistep=True, work=True, a="QR 85 (20 + 15 + 50)"),
    ],
    exit=[
        dict(wide=True, prompt="How much money?", svg=Q(10, 5, 10, 1, 5), work=big("QR {B}"), a="QR 31"),
        dict(wide=True, prompt="Who has more money? Explain.", svg=named_rows([("A", Q(5, 5, 1, 1)), ("B", Q(10, 1))], fs=30, lw=50, gap=24),
             work=choices(["A", "B"]) + fr("I know because ___."), a="A (QR 12). B has QR 11."),
    ],
)
L["student_intro"] = "In this lesson we will count riyal notes. We count the value of each note."
finish_warm(L, WARM4, "Give cubes for box 1, a paper square to fold for box 2, a hundred square for box 3 and ten rods for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 2 · Count money (pounds, taught in riyals)"
L["guide_url"] = "https://drive.google.com/file/d/1-EzOv34a_VZ8azZKojnBSsNgOwB2BIPs/view"
L["guide"] = guide(
    one="A note has a value in riyals written on it; we find the total by counting on in that value, the note worth the most first: “There are ___ notes of QR ___. The total is QR ___.”",
    dnm="count the VALUE, not the number of notes, and always write QR. Riyals are notes; dirhams are coins.",
    model="Plain riyal notes (QR 1, 5, 10, 50) on a number track; count in 1s, 5s and 10s along it.",
    avoid="Mixing riyals and dirhams in one total (next step). Totals over QR 100. Real note designs.",
    strands=["subtract within 20 (fluency)", "fractions (last week)", "count in 10s (last month)", "add tens (last term)"],
    checks=["10, 20, 30, 40.", "A QR 5 note is worth 5 riyals.", "5, 10, 15, 20."],
    gate="if students cannot name each note and its value, or count in 5s and 10s, stop: run the instructional assistant pre-teach (build number tracks, name each note).",
    vocab=[("note", "paper money"), ("riyal (QR)", "QR 5 means 5 riyals"), ("total", "all the money together")],
    words=["“What is this note worth?”", "“Start with the note worth the most.”", "“Count on in its value.”", "“Say the total with riyals.”"],
    routine="Name each note's value, put them in order, count on, say and write the total with QR.",
    route=["Name each note and its value; read “QR 5” as “5 riyals”.", "Same notes: count in that step.", "Say the stem together with “riyals”.",
           "Mixed notes: most first, then count on.", "Read a written list of notes.", "Compare 2 amounts: count the value."],
    ido_watch=["<b>Says 4 (counts the notes):</b> “What is each note worth? Count in 5s.”", "<b>Writes 20 dh:</b> “Notes are riyals. Write QR.”"],
    talk="Partner A lays out notes. Partner B counts on, the note worth the most first. Swap.",
    wedo_watch=["<b>Thinks more notes means more money:</b> “Count the value of each set.”", "<b>Drops the QR:</b> “Riyals or dirhams? Write QR.”"],
    stuck="Give a number track: jump along it for each note's value.",
    indep="Check every student's first ★ problem within 2 minutes. Keep plain notes and number tracks on the tables. Read each question aloud.",
    skip="Protect: same notes and mixed notes, the most first. Leave the column sum and the 2-step problem until counting is secure.",
    exits=["QR 31: orders by value, counts on, writes QR.", "A: QR 12 is more than QR 11; value, not the type of note."],
    show="Show QR 10, 5, 1, 1. “Eman says 17 dh. Is Eman right?” (The number is right, but notes are riyals: QR 17.)",
    stems="“There are ___ notes of QR ___.” “The total is QR ___.” “I start with the note worth the most.”",
    support="Plain riyal notes, value cards, number tracks in 5s and 10s, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: note, riyal, total.",
                      point="Notes are paper money worth riyals. QR 5 means 5 riyals. The total is all the money counted together.",
                      ell="Hold up each note: “This note is worth 5 riyals.” Students echo. Point to “QR” and say “riyals”.",
                      student="“This note is worth ___ riyals.” Rehearse: choral, partner, on your own.",
                      tier2="Match each note to a value card. Lay 5 QR 1 notes on a QR 5 note to see the same value.",
                      watch="Students who read QR 5 as 5 dh. Response: “Notes are riyals.”")

CO = lambda *v: {"k": "coins", "bills": list(v)}
TR = lambda a, b, step=1: {"k": "numberline", "from": a, "to": b, "step": step, "labels": "all"}
attach(L, {
    "prereq": [
        N("In this problem we count in 10s.", "Each jump is 10 more.", ["Say 10, 20, 30.", "Next: 40."], "Clap on each 10.", "Use a hundred square: the 10s column.",
          "Writing 31. Response: “Jump 10.”", tools=[TR(0, 50, 10)]),
        N("In this problem we read a note.", "The number on the note is its value: 5 riyals.", ["Read QR 5.", "Circle QR 5."], "Frame: “This note is worth 5 riyals.”",
          "Hold a plain note.", "Circling QR 1 (1 note). Response: “Read the number on it.”",
          stuck="Gate: if note values are not secure, run the instructional assistant pre-teach first.", tools=[CO(5)]),
        N("In this problem we count in 5s.", "Each jump is 5 more.", ["Say 5, 10, 15.", "Next: 20."], "Clap on each 5.", "Use a 5s number track.",
          "Writing 16. Response: “Jump 5.”", tools=[TR(0, 30, 5)]),
    ],
    "ido": [
        N("In this problem all the notes are QR 5.", "Each note is 5 riyals, so count in 5s, not in 1s.", ["Read: QR 5 each.", "Count 5, 10, 15, 20.", "QR 20."],
          "Point and say each value.", "Jump on a 5s track.", "Writing QR 4. Response: “What is each note worth?”",
          say="“Count the value, not the notes.”", student="“There are 4 notes of QR 5. The total is QR 20.”", tools=[CO(5, 5, 5, 5)]),
        N("In this problem the notes are mixed.", "Order them, the most first, then count on.", ["Order: 10, 10, 10, 5, 1.", "Count 10, 20, 30.", "Then 35, 36.", "QR 36."],
          "Frame: “I start with QR 10.”", "Move real notes into order.", "Writing 36 dh. Response: “Notes are riyals: QR.”",
          say="“Start with the note worth the most.”", student="“The total is QR 36.”", tools=[CO(10, 10, 10, 5, 1)]),
    ],
    "wedo": [
        N("In this problem all the notes are QR 10.", "Count in 10s: QR 30.", ["10, 20, 30.", "QR 30."], "Partner counts, touching each note.",
          "Use a 10s track.", "Writing 3. Response: “Count in 10s.”", tools=[CO(10, 10, 10)]),
        N("In this problem the notes are mixed.", "Most first: 50, 60, 70, 75, 76, 77.", ["Start at 50.", "60, 70.", "75, 76, 77.", "QR 77."],
          "Frame: “I start with QR 50.”", "Count on a hundred square.", "Starting with QR 1. Response: “Which note is worth the most?”", tools=[CO(50, 10, 10, 5, 1, 1)]),
        N("In this problem the notes are written, not drawn.", "Read each value, then count on: 50, 60, 65, 70, 71.", ["Start at 50.", "60, 65, 70, 71.", "QR 71."],
          "Read the list aloud together.", "Lay real notes for the list first.", "Missing a QR 5. Response: “Check off each note.”",
          reveals="Reads a written list (assessment format).", tools=[CO(50, 10, 5, 5, 1)]),
        N("In this problem we test an idea.", "4 notes of QR 5 and 2 notes of QR 10 are both QR 20.", ["A: 5, 10, 15, 20.", "B: 10, 20.", "True."],
          "Frame: “It is true because ___.”", "Count both sets with real notes.", "Saying false (4 notes is more). Response: “Count the value.”", tools=[CO(5, 5, 5, 5), CO(10, 10)]),
    ],
    "youdo": [
        N("In this problem all the notes are QR 10.", "Count in 10s: QR 50.", ["10, 20, 30, 40, 50.", "QR 50."], "Frame: “The total is QR 50.”",
          "Jump in 10s on a track.", "Writing QR 5. Response: “Each note is 10.”", tell="“Count the value, not the notes.”", tools=[CO(10, 10, 10, 10, 10)]),
        N("In this problem all the notes are QR 5.", "Count in 5s: QR 15.", ["5, 10, 15.", "QR 15."], "Frame: “The total is QR 15.”",
          "Use a 5s track.", "Writing QR 3. Response: “Count in 5s.”", tell="“Each note is QR 5.”", tools=[CO(5, 5, 5)]),
        N("In this problem we find the note worth the most.", "Read the values: 50 is the most.", ["Read 5, 50, 10, 1.", "Circle QR 50."],
          "Read each choice aloud.", "Put value cards in order.", "Circling QR 10. Response: “Which number is the most?”", tell="“Read the number on each note.”", tools=[CO(5, 50, 10, 1)]),
        N("In this problem the notes are mixed.", "Most first: 10, 20, 25, 26, 27.", ["Order: 10, 10, 5, 1, 1.", "10, 20, 25.", "26, 27.", "QR 27."],
          "Frame: “I start with QR 10.”", "Move notes into order first.", "Writing QR 5 (5 notes). Response: “Count the value.”", tell="“Start with the note worth the most.”", tools=[CO(10, 10, 5, 1, 1)]),
        N("In this problem the notes are written.", "50, 60, 70, 80, 85.", ["Start at 50.", "60, 70, 80.", "85."], "Read the list aloud.",
          "Check off each note as you count.", "Missing a QR 10. Response: “Check off each one.”", tell="“Check off each note as you count it.”", tools=[CO(50, 10, 10, 10, 5)]),
        N("In this problem we add in columns.", "Ones: 5 + 8 = 13 ones = 1 ten and 3 ones; write 3, exchange 10 ones for 1 ten; tens: 4 + 3 + 1 = 8.", ["Ones: 5 + 8 = 13.", "Write 3. Exchange 10 ones for 1 ten.", "Tens: 4 + 3 + 1 = 8.", "QR 83."],
          "Say “ones, tens”.", "Build with base 10.", "Writing 713. Response: “13 ones: 1 ten and 3 ones.”", tell="“Start with the ones.”", tools=[{"k": "column", "op": "+", "a": 45, "b": 38}]),
        N("In this problem we compare 2 amounts.", "Sara QR 16, Omar QR 15: Sara has more, though Omar has a QR 10 note.", ["Sara: 5, 10, 15, 16.", "Omar: 10, 15.", "Sara."],
          "Frame: “Sara has more because ___.”", "Count each row with real notes.", "Saying Omar (biggest note). Response: “Count all the notes.”",
          tell="“Count each row. Then compare.”", reveals="Compares by value. Skip if overloaded.", tools=[CO(5, 5, 5, 1), CO(10, 5)]),
        N("In this problem Mona gets more money.", "2 steps: count her notes, then add QR 50.", ["2 notes of QR 10: QR 20.", "3 notes of QR 5: QR 15. QR 35.", "Add QR 50: QR 85."],
          "Frame: “She has ___. Then ___.”", "Lay the notes, then add the new one.", "Stopping at QR 35. Response: “Her dad gives her QR 50.”",
          tell="“Step 1: count. Step 2: add QR 50.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[CO(10, 10, 5, 5, 5, 50)]),
    ],
    "exit": [
        N("In this problem we count mixed notes.", "Most first: 10, 20, 25, 30, 31. QR 31.", ["Order the notes: 10, 10, 5, 5, 1.", "Count on: 10, 20, 25, 30, 31."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 5 (notes) or dh. Note it.", reveals="Orders by value, counts on, writes QR."),
        N("In this problem we compare 2 sets.", "A is QR 12, B is QR 11: A.", ["Count A, count B.", "Circle A."], "Read the choices aloud.", "Read aloud.",
          "Circling B (has a QR 10). Note it for tomorrow.", reveals="Value, not the type of note."),
    ],
})
finish(L)

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """rebuild each remembered note (defs._yb18.G) with its support card; give tools to notes that had none."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            kw["support"] = s
            if not kw.get("tools"): kw["tools"] = s["tools"]
            p["guide"] = gd(**kw)


def JL(vals, top=None):
    """a number line with one jump for each note value, in order."""
    js, a = [], 0
    for v in vals:
        js.append([a, a + v, f"+{v}"]); a += v
    return {"k": "numberline", "from": 0, "to": top or (a + 9) // 10 * 10, "step": 5 if a > 20 else 1, "jumps": js}


ORD = "Put the notes in a line, the note worth the most first."
BM = lambda *bars: {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": b} for a, b in bars], "diff": "?", "unit": "riyals"}
add_support(L, {
    "prereq": [
        S(["Lay 4 ten rods in a row.", "Count in 10s: 10, 20, 30, 40."], ["Draw 4 jumps of 10."], "“30 and 10 more is 40.”", [JL([10] * 4)]),
        S(["Lay 5 notes of QR 1 on a QR 5 note.", "Count them: 5."], ["Draw a QR 5 note and 5 small QR 1 notes under it."], "“QR 5 is worth 5 riyals.”", [CO(5), CO(1, 1, 1, 1, 1)]),
        S(["Put out 4 groups of 5 cubes.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 jumps of 5."], "“15 and 5 more is 20.”", [JL([5] * 4)]),
    ],
    "ido": [
        S(["Put out 4 notes of QR 5.", "Put 5 cubes on each note.", "Count in 5s: 20."], ["Draw 4 jumps of 5 on a number line."], "“4 notes, but 20 riyals.”", [CO(5, 5, 5, 5), JL([5] * 4)]),
        S([ORD, "Count on: 10, 20, 30, 35, 36."], ["Draw jumps 10, 10, 10, 5, 1."], "“Most first, then count on. QR 36.”", [CO(10, 10, 10, 5, 1), JL([10, 10, 10, 5, 1])]),
    ],
    "wedo": [
        S(["Put out 3 notes of QR 10.", "Swap each note for a ten rod.", "Count in 10s: 30."], ["Draw 3 jumps of 10."], "“3 notes of QR 10: QR 30.”", [CO(10, 10, 10), JL([10] * 3)]),
        S([ORD, "Count on: 50, 60, 70, 75, 76, 77."], ["Draw jumps 50, 10, 10, 5, 1, 1."], "“Start with 50. QR 77.”", [CO(50, 10, 10, 5, 1, 1), JL([50, 10, 10, 5, 1, 1], 80)]),
        S(["Lay out notes for the list.", "Check off each one: 50, 60, 65, 70, 71."], ["Draw a jump for each note."], "“QR 71.”", [CO(50, 10, 5, 5, 1), JL([50, 10, 5, 5, 1], 80)]),
        S(["Lay out A and B.", "Swap 2 notes of QR 5 for 1 note of QR 10.", "A becomes 2 notes of QR 10, like B."], ["Draw a bar for A (20) and a bar for B (20)."], "“2 fives make 10. Both are QR 20.”",
          [CO(5, 5, 5, 5), CO(10, 10), BM(("A", 20), ("B", 20))]),
    ],
    "youdo": [
        S(["Put out 5 notes of QR 10.", "Count in 10s: 50."], ["Draw 5 jumps of 10."], "“QR 50.”", [CO(10, 10, 10, 10, 10), JL([10] * 5)]),
        S(["Put out 3 notes of QR 5.", "Count in 5s: 15."], ["Draw 3 jumps of 5."], "“QR 15.”", [CO(5, 5, 5), JL([5] * 3)]),
        S(["Match each note to a value card.", "Put the cards in order.", "The last card is 50."], ["Draw a bar for each value.", "Circle the longest bar."], "“QR 50 is worth the most.”", [CO(5, 50, 10, 1)]),
        S([ORD, "Count on: 10, 20, 25, 26, 27."], ["Draw jumps 10, 10, 5, 1, 1."], "“QR 27.”", [CO(10, 10, 5, 1, 1), JL([10, 10, 5, 1, 1])]),
        S(["Lay out notes for the list.", "Check off each one: 50, 60, 70, 80, 85."], ["Draw a jump for each note."], "“QR 85.”", [CO(50, 10, 10, 10, 5), JL([50, 10, 10, 10, 5], 90)]),
        S(["Build 45 and 38 with ten rods and cubes.", "Put the ones together: 13.", "Exchange 10 ones for 1 ten.", "Count: 8 tens and 3 ones."], ["Draw tens as sticks and ones as dots.", "Ring 10 ones: 1 new ten."],
          "“13 ones is 1 ten and 3 ones. QR 83.”", [{"k": "column", "op": "+", "a": 45, "b": 38}, {"k": "bundles", "tens": 7, "ones": 13}]),
        S(["Count Sara's notes: 5, 10, 15, 16.", "Count Omar's notes: 10, 15.", "Compare: 16 is more."], ["Draw a bar for 16 and a bar for 15."], "“Omar has the QR 10 note, but Sara has more money.”",
          [CO(5, 5, 5, 1), CO(10, 5), BM(("Sara", 16), ("Omar", 15))]),
        S(["Lay 2 notes of QR 10 and 3 notes of QR 5: QR 35.", "Add the QR 50 note.", "Count: 50, 85."], ["Draw a bar: 35 and 50.", "Count on from 50: 60, 70, 80, 85."],
          "“Step 1: QR 35. Step 2: QR 35 + QR 50 = QR 85.”", [CO(10, 10, 5, 5, 5, 50), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35, 50], "unit": "riyals", "answer": 85}]),
    ],
    "exit": [
        S([ORD, "Count on: 10, 20, 25, 30, 31."], ["Draw jumps 10, 10, 5, 5, 1."], "“QR 31.”", [CO(10, 10, 5, 5, 1), JL([10, 10, 5, 5, 1])]),
        S(["Count A: 5, 10, 11, 12.", "Count B: 10, 11.", "Compare: 12 is more."], ["Draw a bar for 12 and a bar for 11."], "“A has QR 12. B has QR 11.”", [CO(5, 5, 1, 1), CO(10, 1), BM(("A", 12), ("B", 11))]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we take 5 from 13.", steps=["Start at 13.", "Take away 3 to get to 10.", "Take away 2 more: 8."],
        point="We split 5 into 3 and 2: 13 − 3 = 10, then 10 − 2 = 8.", ell="Frame: “13 − 5 = 8.”", tier2="Give 2 ten frames and counters.",
        watch="Writing 18. Response: “Take away makes it smaller.”", tools=[{"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[13, 10, "−3"], [10, 8, "−2"]]}],
        support=S(["Show 13: a full ten frame and 3.", "Take away the 3, then 2 from the full frame.", "Count what is left: 8."], ["Draw 13 dots in 2 ten frames.", "Cross out 5."],
                  "“13 take away 3 is 10. 10 take away 2 is 8.”", [{"k": "tenframe", "count": 10, "count2": 3}])),
    _gd(intro="In this box we find 3 quarters shaded.", steps=["Count the equal parts: 4.", "Count the shaded parts in A: 3.", "Circle A."],
        point="Each shape has 4 equal parts (quarters); A has 3 shaded, so 3 quarters.", ell="Frame: “A has 3 quarters shaded.”", tier2="Fold a paper square into 4.",
        watch="Circling B. Response: “How many parts are shaded?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
        support=S(["Fold a paper square into 4 equal parts.", "Color 3 parts."], ["Draw a square split into 4.", "Shade 3."], "“4 equal parts, 3 shaded: 3 quarters.”",
                  [{"k": "fractionbar", "den": 4, "shaded": 3}])),
    _gd(intro="In this box we count in 10s from 40.", steps=["Read 40, 50, 60.", "Add 10: 70.", "Add 10: 80."],
        point="Each step adds 1 ten, so the tens digit goes up by 1 and the ones stay 0.", ell="Choral: “seventy, eighty”.", tier2="Give ten rods.",
        watch="Writing 61. Response: “Add 10, not 1.”", tools=[{"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[60, 70, "+10"], [70, 80, "+10"]]}],
        support=S(["Lay 6 ten rods.", "Add 1 rod: 70. Add 1 more: 80."], ["Draw 8 long sticks."], "“60, then 70, then 80.”", [{"k": "bundles", "tens": 6, "ones": 0}])),
    _gd(intro="In this box we add tens: 40 + 10.", steps=["Show 4 tens.", "Add 1 ten.", "5 tens is 50."],
        point="4 tens and 1 ten make 5 tens, like 4 + 1 = 5, so 40 + 10 = 50.", ell="Frame: “4 tens and 1 ten make 5 tens.”", tier2="Give 5 ten rods.",
        watch="Writing 41. Response: “We add a whole ten.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}],
        support=S(["Put out 4 ten rods.", "Add 1 ten rod.", "Count in tens: 50."], ["Draw 4 sticks and 1 stick."], "“4 tens and 1 ten: 50.”", [{"k": "bundles", "tens": 5, "ones": 0}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 13 − 5 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 3}),
        dict(mode='point', prompt='Point to the shape with 3 quarters shaded.', at=1, correct_when='Points to A', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 70 and 80 (or holds up the cards): 70, 80', tool={'k': 'numberline', 'from': 0, 'to': 80, 'step': 10, 'jumps': [[60, 70, '+10'], [70, 80, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 10 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 4', 'QR 5', 'QR 6'], answer='QR 5', correct_when='Points to or taps QR 5: QR 5', tool={'k': 'coins', 'bills': [5]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'labels': 'all'}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 19', 'QR 20', 'QR 21'], answer='QR 20', correct_when='Points to or taps QR 20: QR 20', tool={'k': 'coins', 'bills': [5, 5, 5, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 35', 'QR 36', 'QR 37'], answer='QR 36', correct_when='Points to or taps QR 36: QR 36', tool={'k': 'coins', 'bills': [10, 10, 10, 5, 1]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 29', 'QR 30', 'QR 31'], answer='QR 30', correct_when='Points to or taps QR 30: QR 30', tool={'k': 'coins', 'bills': [10, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 76', 'QR 77', 'QR 78'], answer='QR 77', correct_when='Points to or taps QR 77: QR 77', tool={'k': 'coins', 'bills': [50, 10, 10, 5, 1, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 70', 'QR 71', 'QR 72'], answer='QR 71', correct_when='Points to or taps QR 71: QR 71', tool={'k': 'coins', 'bills': [50, 10, 5, 5, 1]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. Both are QR 20.', tool={'k': 'coins', 'bills': [5, 5, 5, 5]}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 49', 'QR 50', 'QR 51'], answer='QR 50', correct_when='Points to or taps QR 50: QR 50', tool={'k': 'coins', 'bills': [10, 10, 10, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 14', 'QR 15', 'QR 16'], answer='QR 15', correct_when='Points to or taps QR 15: QR 15', tool={'k': 'coins', 'bills': [5, 5, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 5', 'QR 50', 'QR 10', 'QR 1'], answer='QR 50', correct_when='Points to or taps QR 50: QR 50', tool={'k': 'coins', 'bills': [5, 50, 10, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 26', 'QR 27', 'QR 28'], answer='QR 27', correct_when='Points to or taps QR 27: QR 27', tool={'k': 'coins', 'bills': [10, 10, 5, 1, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 84', 'QR 85', 'QR 86'], answer='QR 85', correct_when='Points to or taps QR 85: QR 85', tool={'k': 'coins', 'bills': [50, 10, 10, 10, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 82', 'QR 83', 'QR 84'], answer='QR 83', correct_when='Points to or taps QR 83: QR 83', tool={'k': 'bundles', 'tens': 7, 'ones': 13}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Sara', 'Omar'], answer='Sara', correct_when='Points to or taps Sara: Sara (QR 16). Omar has QR 15.', tool={'k': 'coins', 'bills': [5, 5, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 84', 'QR 85', 'QR 86'], answer='QR 85', correct_when='Points to or taps QR 85: QR 85 (20 + 15 + 50)', tool={'k': 'coins', 'bills': [10, 10, 5, 5, 5, 50]}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 30', 'QR 31', 'QR 32'], answer='QR 31', correct_when='Points to or taps QR 31: QR 31', tool={'k': 'coins', 'bills': [10, 10, 5, 5, 1]}),
        dict(mode='tap', card='word', prompt='Who has more money: A (QR 5, QR 5, QR 1, QR 1) or B (QR 10, QR 1)?', choices=['A', 'B'], answer='A', correct_when='Points to or taps A: A has QR 12. B has QR 11.', tool={'k': 'coins', 'bills': [5, 5, 1, 1]}),
    ],
})
