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
    calc("47 + 10 =", "57", "Add 10", "last term"),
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
        dict(wide=True, prompt="How much money?", svg=Q(10, 1, 10, 5, 10), work=big("QR {B}"), a="QR 36"),
        dict(wide=True, prompt="Who has more money? Explain.", svg=named_rows([("A", Q(5, 5, 5, 1)), ("B", Q(10, 1))], fs=30, lw=50, gap=24),
             work=choices(["A", "B"]) + fr("I know because ___."), a="A (QR 16). B has QR 11."),
    ],
)
L["student_intro"] = "In this lesson we will count riyal notes. We count the value of each note."
finish_warm(L, WARM4, "Give cubes for box 1, a paper square to fold for box 2, a hundred square for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 2 · Count money (pounds, taught in riyals)"
L["guide_url"] = "https://drive.google.com/file/d/1-EzOv34a_VZ8azZKojnBSsNgOwB2BIPs/view"
L["guide"] = guide(
    one="A note has a value in riyals written on it; we find the total by counting on in that value, the note worth the most first: “There are ___ notes of QR ___. The total is QR ___.”",
    dnm="count the VALUE, not the number of notes, and always write QR. Riyals are notes; dirhams are coins.",
    model="Plain riyal notes (QR 1, 5, 10, 50) on a number track; count in 1s, 5s and 10s along it.",
    avoid="Mixing riyals and dirhams in one total (next step). Totals over QR 100. Real note designs.",
    strands=["subtract within 20 (fluency)", "fractions (last week)", "count in 10s (last month)", "add 10 (last term)"],
    checks=["10, 20, 30, 40.", "A QR 5 note is worth 5 riyals.", "5, 10, 15, 20."],
    gate="if students cannot name each note and its value, or count in 5s and 10s, stop: run the TA pre-teach (build number tracks, name each note).",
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
    exits=["QR 36: orders by value, counts on, writes QR.", "A: QR 16 is more than QR 11; value, not the type of note."],
    show="Show QR 10, 1, 10, 5, 10. “Tiny says 36 dh. Is Tiny right?” (The number is right, but notes are riyals: QR 36.)",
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
          stuck="Gate: if note values are not secure, run the TA pre-teach first.", tools=[CO(5)]),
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
          "Read the list aloud together.", "Lay real notes for the list first.", "Missing a QR 5. Response: “Tick each note.”",
          reveals="Reads a written list (test format).", tools=[CO(50, 10, 5, 5, 1)]),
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
          "Tick each note as you count.", "Missing a QR 10. Response: “Tick each one.”", tell="“Tick each note as you count it.”", tools=[CO(50, 10, 10, 10, 5)]),
        N("In this problem we add in columns.", "Ones: 5 + 8 = 13, write 3, carry 1 ten; tens: 4 + 3 + 1 = 8.", ["Ones: 5 + 8 = 13.", "Write 3, carry 1.", "Tens: 4 + 3 + 1 = 8.", "QR 83."],
          "Say “ones, tens”.", "Build with base 10.", "Writing 713. Response: “13 ones: 1 ten and 3 ones.”", tell="“Start with the ones.”", tools=[{"k": "column", "op": "+", "a": 45, "b": 38}]),
        N("In this problem we compare 2 amounts.", "Sara QR 16, Omar QR 15: Sara has more, though Omar has a QR 10 note.", ["Sara: 5, 10, 15, 16.", "Omar: 10, 15.", "Sara."],
          "Frame: “Sara has more because ___.”", "Count each row with real notes.", "Saying Omar (biggest note). Response: “Count all the notes.”",
          tell="“Count each row. Then compare.”", reveals="Compares by value. Skip if overloaded.", tools=[CO(5, 5, 5, 1), CO(10, 5)]),
        N("In this problem Mona gets more money.", "2 steps: count her notes, then add QR 50.", ["2 notes of QR 10: QR 20.", "3 notes of QR 5: QR 15. QR 35.", "Add QR 50: QR 85."],
          "Frame: “She has ___. Then ___.”", "Lay the notes, then add the new one.", "Stopping at QR 35. Response: “Her dad gives her QR 50.”",
          tell="“Step 1: count. Step 2: add QR 50.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[CO(10, 10, 5, 5, 5, 50)]),
    ],
    "exit": [
        N("In this problem we count mixed notes.", "QR 36.", ["Order the notes.", "Count on: 10, 20, 30, 35, 36."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 5 (notes) or dh. Note it.", reveals="Orders by value, counts on, writes QR."),
        N("In this problem we compare 2 sets.", "A is QR 16, B is QR 11: A.", ["Count A, count B.", "Circle A."], "Read the choices aloud.", "Read aloud.",
          "Circling B (has a QR 10). Note it for tomorrow.", reveals="Value, not the type of note."),
    ],
})
finish(L)
