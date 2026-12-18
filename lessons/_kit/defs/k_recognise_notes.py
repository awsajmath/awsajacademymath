"""Kindergarten · Recognise notes (site title "Recognise notes (US: dollars & cents)").
Sources: WRM Y1 Summer Block 5 (Money) Step 3 teaching slides and its Guide D teaching guide (Curriculum Hub).
Kindergarten support-block lesson. Qatari money only (Tim, 24 Nov): plain gray riyal notes "QR 1", "QR 5", "QR 10",
"QR 50" (no real designs), in place of WRM's pound notes. WRM's "change booth" (one note = many £1 coins) becomes
"one QR 10 note = two QR 5 notes = ten QR 1 notes" (Qatar has a QR 1 note, not a coin). No adding to a total, no change.
Year build yb23 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs._yb23 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, TF, wq, Wm, calc, nc, W,
                        notes, note_sets, slots, labeled, towers, nl20, group, F, INK)
from lessons import _note


def sized(pairs, h_scale=0.55, gap=40):
    """notes of different paper sizes side by side (to show value is the number, not the size): pairs (value, width)."""
    out, x = "", 4
    H = max(w for _, w in pairs) * h_scale
    for v, w in pairs:
        h = w * h_scale
        out += _note(x, 4 + (H - h) / 2, v, w, h)
        x += w + gap
    return nc(svg._svg(x - gap + 4, H + 8, out))


def lab(sets, labels, **k):
    return note_sets(sets, labels=labels, **k)


WARM4 = [
    Wm(wq("Count the cubes.", towers(6, s=46, cols=("#3f9b3a",)), "{B}"), "6", "Count the cubes.", "Counting", "fluency"),
    Wm(wq("Circle the <b>circle</b>.", None) + vis(svg.side_by_side(svg._svg(90, 90, f'<rect x="5" y="5" width="80" height="80" fill="#2f6fd1" stroke="{INK}" stroke-width="2"/>'),
                                                                   svg._svg(90, 90, f'<circle cx="45" cy="45" r="40" fill="#d62828" stroke="{INK}" stroke-width="2"/>'),
                                                                   svg._svg(96, 90, f'<polygon points="48,5 92,85 4,85" fill="#3f9b3a" stroke="{INK}" stroke-width="2"/>'), gap=40)),
       "the circle (in the middle)", "Circle the circle.", "Shape", "last term"),
    Wm(wq("What number is the arrow on?", nl20(arrow=14, lo=10, hi=20, unit=52, fs=28), "{B}"), "14", "What number is the arrow on?", "Number line", "last month"),
    Wm(wq("Circle the <b>greater</b> number.") + choices([19, 23]), "23", "Circle the greater number: 19 or 23.", "Compare", "last week"),
]

L = dict(
    id="K_Recognise_notes", warm_h=30, check_h=48,
    tools=["coins", "numberline", "counters"],
    grade="Kindergarten",
    title="Recognize notes (QR riyals)",
    slug="k-recognise-notes-us-dollars-cents",  # old title "Recognise notes (US: dollars & cents)": the slug keeps the live URL
    ican="I can name a riyal note. I can say which note is worth more.",
    ccss="2.MD.C.8 (readiness)",
    wrm="WRM Year 1 · Summer Block 5 · Step 3",
    prereq=[
        dict(q=wq("Circle the <b>greater</b> number.") + choices([5, 10]), a="10", slide="Circle the greater number: 5 or 10."),
        dict(q=wq("Count in 5s.", trk([5, 10, 15, None], cell=64, h=60, fs=30)), a="20", slide="Count in 5s: 5, 10, 15, ___"),
        dict(q=wq("Circle the <b>smaller</b> number.") + choices([50, 10]), a="10", slide="Circle the smaller number: 50 or 10."),
    ],
    intro=dict(
        vocab=[("note", "paper money"), ("value", "how much it is worth"), ("riyal", "Qatari money")],
        svg=notes([1, 5, 10, 50], w=130, h=70),
        rule="Read the number on the note. That is its value. A greater number is worth more.",
        stem="This is a QR ___ note.",
    ),
    ido=[
        dict(prompt="What is this note?", svg=notes([10], w=220, h=116),
             work=fr("This is a QR {B} note."), a="This is a QR 10 note.",
             notes="Point to the number: 10. Say “This is a QR 10 note. It is worth 10 riyals.”"),
        dict(prompt="Count the QR 5 notes.", svg=notes([5, 10, 5, 1, 5], w=120, h=64, per=2),
             work=fr("There are {B} QR 5 notes."), a="There are 3 QR 5 notes.",
             notes="Touch only the notes with 5. Count: 1, 2, 3. The other notes do not count."),
        dict(prompt="Which note is worth more?", svg=labeled([sized([(5, 200)]), sized([(50, 120)])], gap=60),
             work=choices(["A", "B"]), a="B. 50 is greater than 5.",
             notes="A is the bigger paper, but read the numbers: 50 is greater than 5. The QR 50 note is worth more."),
    ],
    wedo=[
        dict(prompt="Order the notes. Write the smallest first.", svg=notes([10, 1, 50, 5], w=110, h=60),
             work=vis(slots(4)), a="1, 5, 10, 50",
             notes="Read each number. 1 is the smallest. Then 5, 10, 50."),
        dict(prompt="Rashid has 1 note. Khadija has 2 notes. Who has more money?", svg=lab([[10], [5, 5]], ["Rashid", "Khadija"]),
             work=choices(["Rashid", "Khadija", "the same"]), a="the same. QR 10 is 5 and 5.",
             notes="Count Khadija's money in 5s: 5, 10. Rashid has 10. Both have 10 riyals: the same."),
        dict(prompt="Complete.", svg=lab([[5, 5], [10]], ["", ""]),
             work=fr("2 QR 5 notes are the same as 1 QR {B} note."), a="10",
             notes="5 and 5 make 10. Two QR 5 notes are worth the same as one QR 10 note."),
        dict(prompt="Count the QR 10 notes.", svg=notes([10, 5, 10, 1, 10, 10], w=120, h=64, per=2),
             work=fr("There are {B} QR 10 notes."), a="There are 4 QR 10 notes.",
             notes="Touch each QR 10 note once. Count: 1, 2, 3, 4."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the QR 50 note.", svg=notes([5, 50, 10], w=130, h=70, per=2), a="the QR 50 note (in the middle)"),
        dict(stars=1, prompt="What is this note?", svg=notes([5], w=200, h=106), work=fr("This is a QR {B} note."), a="5"),
        dict(stars=1, prompt="Count the QR 1 notes.", svg=notes([1, 5, 1, 1], w=120, h=64, per=2), work=fr("There are {B} QR 1 notes."), a="3"),
        dict(stars=2, prompt="Which note is worth more? Circle.", svg=labeled([sized([(10, 200)]), sized([(50, 120)])], gap=60),
             work=choices(["A", "B"]), a="B (50 is greater than 10)"),
        dict(stars=2, prompt="Which note is worth less? Circle.", svg=labeled([sized([(10, 130)]), sized([(1, 130)])], gap=60),
             work=choices(["A", "B"]), a="B (1 is less than 10)"),
        dict(stars=2, prompt="Order the notes. Write the greatest first.", svg=notes([5, 50, 1], w=120, h=64, per=2), work=vis(slots(3)), a="50, 5, 1"),
        dict(stars=3, prompt="Is there a QR 30 note? Circle yes or no.", svg=notes([1, 5, 10, 50], w=120, h=64, per=2),
             work=choices(["yes", "no"]), a="no (notes are QR 1, 5, 10, 50, 100, 200, 500)"),
        dict(stars=3, prompt="Lulwa says: “2 QR 5 notes are worth more than 1 QR 10 note.” Circle True or False.",
             svg=lab([[5, 5], [10]], ["Lulwa", "Mo"]), work=TF, a="False. 5 and 5 make 10. They are the same."),
    ],
    exit=[
        dict(wide=True, prompt="Which is worth more? Circle A or B.", svg=lab([[10], [1, 1, 1]], ["A", "B"]),
             work=choices(["A", "B"]), a="A. 10 riyals is more than 3 riyals."),
        dict(wide=True, prompt="Order the notes. Write the smallest first.", svg=notes([50, 1, 10], w=130, h=70), work=vis(slots(3)), a="1, 10, 50"),
    ],
)
L["student_intro"] = "In this lesson we will name riyal notes. The number on a note is its value. A greater number is worth more."
finish_warm(L, WARM4, "Touch each cube once as you count; trace the round shape with a finger; put a finger on 10, then count on to the arrow; find both numbers on a number track.")

# ---------- Guide D (Y1 Sum B5 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 5 · Step 3 · Recognize notes (Qatari riyal notes)"
L["guide_url"] = "https://drive.google.com/file/d/1pNaTPujWRRT4PYkDT6Nkt6n26wSh0NkA/view"
L["guide"] = guide(
    one="Notes are paper money. The number on a note is its value, so a greater number is worth more: “This is a QR ___ note.”",
    dnm="value comes from the number, not the paper size and not how many notes. 2 QR 5 notes are the same as 1 QR 10 note.",
    model="Play riyal notes (QR 1, 5, 10, 50) in students' hands; line them up from smallest to greatest value.",
    avoid="Adding notes to a total or giving change (later). Judging a note by its size.",
    strands=["counting (fluency)", "shape (last term)", "number line (last month)", "compare (last week)"],
    checks=["10 is greater than 5.", "Count in 5s: 5, 10, 15, 20.", "10 is smaller than 50."],
    gate="if students think more notes always means more money, stay with QR 5 and QR 10 notes: swap a QR 10 for two QR 5 and count in 5s.",
    vocab=[("note", "paper money"), ("value", "how much it is worth"), ("riyal", "Qatari money")],
    words=["“What is this note? How do you know?”", "“Which note is worth more? How do you know?”",
           "“Is more notes always more money? Show me.”"],
    routine="See it, touch it, say it: “This is a QR ___ note.”",
    route=["Hold up each note: read the number.", "Count the notes of one value in a mixed set.", "Compare 2 notes by the number, not the size.",
           "Order the notes by value.", "Two QR 5 notes are the same as one QR 10 note."],
    ido_watch=["<b>Says the bigger paper is worth more:</b> “Read the numbers. 50 is greater than 5.”",
               "<b>Counts every note:</b> “Touch only the QR 5 notes.”"],
    talk="Partner A holds up a note. Partner B says “This is a QR ___ note.” Swap. Then each picks 2 notes: who has more?",
    wedo_watch=["<b>Khadija has more (2 notes):</b> “Count Khadija's money in 5s: 5, 10. Rashid has 10. The same.”",
                "<b>Orders by paper size:</b> “Read the number on each note first.”"],
    stuck="Swap each note for that many cubes (QR 5 = 5 cubes) and compare the towers.",
    indep="Check every student's first ★ problem within 2 minutes. Keep play notes on the tables. Read each question aloud.",
    skip="Protect: name a note, count one kind, compare by the number. Leave the ★★★ problems until naming and comparing are secure.",
    exits=["A: 10 riyals is more than 3 riyals. Shows: compares value, not how many notes.", "1, 10, 50. Shows: orders notes by value."],
    show="Rashid has 1 QR 10 note. Khadija has 2 QR 5 notes. “Who has more? Prove it.” (The same: 5, 10.)",
    stems="“This is a QR ___ note.” “A QR ___ note is worth more than a QR ___ note because ___ is greater.”",
    support="Play riyal notes, cubes and a 0 to 50 number line on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: note, value, riyal.",
                      point="A note shows its value as a number. QR 10 means 10 riyals. A greater number is worth more, whatever the paper size.",
                      ell="Hold up a note: “note”. Point to the number: “value”. Say “riyal” and show QR. Students read QR 10 as “10 riyals”.",
                      student="“This is a QR 10 note.” Rehearse: choral, partner, on your own.",
                      tier2="Start with only QR 5 and QR 10 notes. Put 5 cubes on the QR 5 and 10 cubes on the QR 10.")

BILLS = lambda *b: {"k": "coins", "bills": list(b), "grade": "K"}
attach(L, {
    "prereq": [
        N("In this problem we find the greater number.", "10 comes after 5 when we count, so 10 is greater.",
          ["Say both numbers.", "Which comes later when we count?", "Circle 10."], "Frame: “10 is greater than 5.”",
          "Build 2 towers: 5 cubes and 10 cubes.", "Circling 5. Response: “Which tower is taller?”", tools=[{"k": "numberline", "from": 0, "to": 10}]),
        N("In this problem we count in 5s.", "Counting in 5s helps us count QR 5 notes.", ["Say 5, 10, 15 with me.", "What comes next?", "Write 20."],
          "Choral count with a clap on each number.", "Show 4 hands of 5 fingers.", "Saying 16. Response: “We jump 5 each time.”",
          stuck="Gate: if counting in 5s is weak, use the hundred square.", tools=[{"k": "hundred", "multiples": 5}]),
        N("In this problem we find the smaller number.", "10 comes before 50, so 10 is smaller.", ["Say both numbers.", "Which comes first?", "Circle 10."],
          "Frame: “10 is smaller than 50.”", "Point to both on a number line.", "Circling 50. Response: “Smaller means less.”",
          tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10}]),
    ],
    "ido": [
        N("In this problem we name a note.", "The number on the note is its value: QR 10 is worth 10 riyals.",
          ["Find the number on the note.", "Say it: 10.", "Say “This is a QR 10 note.”", "Write 10."], "Read QR 10 as “10 riyals”.",
          "Hold a real play QR 10 note.", "Saying “1” (one note). Response: “Read the number on it.”",
          say="“What is this note? How do you know?”", student="“This is a QR 10 note.”", tools=[BILLS(10)]),
        N("In this problem we count one kind of note.", "We count only the notes with 5 on them.",
          ["Find a QR 5 note.", "Touch it and count 1.", "Find the next one: 2, 3.", "Write 3."], "Frame: “There are 3 QR 5 notes.”",
          "Sort play notes into piles first.", "Counting all 5 notes. Response: “Touch only the QR 5 notes.”", tools=[BILLS(5, 10, 5, 1, 5)]),
        N("In this problem the bigger paper is worth less.", "Value is the number, not the size: 50 is greater than 5.",
          ["Look: A is bigger paper.", "Read the numbers: 5 and 50.", "50 is greater.", "Circle B."], "Frame: “QR 50 is worth more because 50 is greater.”",
          "Put 5 cubes on A and 50 on a number line for B.", "Choosing A (bigger). Response: “Read the numbers.”",
          say="“Is bigger paper worth more? Read the number.”", tools=[BILLS(5, 50)]),
    ],
    "wedo": [
        N("In this problem we order the notes.", "We order by value: the number on each note.",
          ["Read each number.", "Find the smallest: 1.", "Then 5, then 10, then 50.", "Write them."], "Partner A finds the smallest, partner B writes.",
          "Line up play notes on the table.", "Writing 10 before 5. Response: “Count: 1, 5, 10. Which comes first?”", tools=[BILLS(10, 1, 50, 5)]),
        N("In this problem Rashid and Khadija have notes.", "1 QR 10 note and 2 QR 5 notes are worth the same: 10 riyals.",
          ["Rashid: 10 riyals.", "Khadija: count in 5s, 5, 10.", "Both have 10.", "Circle the same."], "Frame: “They have the same.”",
          "Put cubes on each note: 10 cubes and 5 + 5 cubes.", "Circling Khadija (more notes). Response: “Count the money, not the notes.”",
          tools=[BILLS(10), BILLS(5, 5)]),
        N("In this problem we swap notes.", "5 and 5 make 10, so 2 QR 5 notes are worth 1 QR 10 note.",
          ["Count in 5s: 5, 10.", "Which note is 10?", "Write 10."], "Frame: “2 QR 5 notes are the same as 1 QR 10 note.”",
          "Swap 2 play QR 5 notes for 1 QR 10 note.", "Writing 5 or 2. Response: “5 and 5 make?”", tools=[BILLS(5, 5, 10)]),
        N("In this problem we count the QR 10 notes.", "We count only the notes with 10 on them.",
          ["Touch each QR 10 note.", "Count 1, 2, 3, 4.", "Write 4."], "Frame: “There are 4 QR 10 notes.”",
          "Cross out the other notes with a finger.", "Writing 6 (all notes). Response: “Only QR 10.”", tools=[BILLS(10, 5, 10, 1, 10, 10)]),
    ],
    "youdo": [
        N("In this problem we find the QR 50 note.", "Read the number to find the note.", ["Read each number.", "Find 50.", "Circle it."],
          "Say “50 riyals” as you circle.", "Cover 2 notes; look at one at a time.", "Circling QR 5. Response: “Is it 5 or 50?”",
          tell="“Read the number on each note.”", tools=[BILLS(5, 50, 10)]),
        N("In this problem we name a note.", "The number on the note is its value.", ["Find the number.", "Say “This is a QR 5 note.”", "Write 5."],
          "Frame: “This is a QR 5 note.”", "Hold a play QR 5 note.", "Writing 1. Response: “Read the number.”",
          tell="“The number tells you the note.”", tools=[BILLS(5)]),
        N("In this problem we count the QR 1 notes.", "Count only one kind of note.", ["Find each QR 1 note.", "Count 1, 2, 3.", "Write 3."],
          "Frame: “There are 3 QR 1 notes.”", "Touch each QR 1 note.", "Writing 4 (all notes). Response: “Only QR 1.”",
          tell="“Touch only the QR 1 notes.”", tools=[BILLS(1, 5, 1, 1)]),
        N("In this problem the bigger paper is worth less.", "50 is greater than 10, so the QR 50 note is worth more.",
          ["Read the numbers: 10 and 50.", "Which is greater? 50.", "Circle B."], "Frame: “50 is greater than 10.”",
          "Find both numbers on a number line.", "Circling A (bigger paper). Response: “Read the numbers.”",
          tell="“Look at the number, not the size.”", tools=[BILLS(10, 50)]),
        N("In this problem we find the note worth less.", "1 is less than 10, so QR 1 is worth less.",
          ["Read the numbers: 10 and 1.", "Which is less? 1.", "Circle B."], "Frame: “1 is less than 10.”",
          "Build towers of 10 cubes and 1 cube.", "Circling A. Response: “Less means smaller value.”",
          tell="“Less means worth less.”", tools=[BILLS(10, 1)]),
        N("In this problem we order the notes, greatest first.", "Greatest value first: 50, then 5, then 1.",
          ["Find the greatest: 50.", "Then 5.", "Then 1.", "Write 50, 5, 1."], "Frame: “50 is the greatest.”",
          "Line up play notes, then write.", "Writing 1 first. Response: “Greatest first. Which is the most?”",
          tell="“Greatest first this time.”", tools=[BILLS(5, 50, 1)]),
        N("In this problem we check which notes there are.", "Riyal notes are QR 1, 5, 10, 50, 100, 200, 500. There is no QR 30 note.",
          ["Look at the notes.", "Is there a 30?", "No: circle no."], "Frame: “There is no QR 30 note.”",
          "Show the 4 play notes.", "Circling yes. Response: “Find 30 on a note.”", tell="“Look at all the notes.”",
          reveals="Knows which notes are real. Skip if overloaded.", tools=[BILLS(1, 5, 10, 50)]),
        N("In this problem we check Lulwa's idea.", "2 QR 5 notes are 10 riyals, the same as 1 QR 10 note.",
          ["Count Lulwa's notes in 5s: 5, 10.", "Mo has 10.", "The same, so False."], "Frame: “False. They are the same.”",
          "Swap 2 play QR 5 notes for 1 QR 10.", "Circling True (more notes). Response: “Count the money.”",
          tell="“More notes is not always more money.”", reveals="Compares by value. Skip if overloaded.", tools=[BILLS(5, 5, 10)]),
    ],
    "exit": [
        N("In this problem we compare 1 note and 3 notes.", "10 riyals is more than 3 riyals.", ["A: 10.", "B: 1, 2, 3.", "Circle A."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling B (more notes). Note it for tomorrow.", reveals="A: compares by value.", tools=[BILLS(10), BILLS(1, 1, 1)]),
        N("In this problem we order the notes.", "Order by the numbers: 1, 10, 50.", ["Find the smallest.", "Write 1, 10, 50."],
          "Read the question aloud.", "Read aloud.", "Writing 10, 1, 50. Note it.", reveals="1, 10, 50.", tools=[BILLS(50, 1, 10)]),
    ],
})

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {}); kw["support"] = c; p["guide"] = gd(**kw)


def NAME(v):
    return S([f"Hold a play QR {v} note.", "Put a finger on the number.", f"Put {v} cubes on it to show its value." if v <= 10 else f"Find {v} on a number line."],
             [f"Trace the number on the note: {v}.", f"Say: “QR {v} is {v} riyals.”"], f"“This is a QR {v} note.”", [BILLS(v), {"k": "counters", "n": v} if v <= 10 else {"k": "numberline", "from": 0, "to": v, "step": 10}])


def COUNT(v, mix):
    n = mix.count(v)
    return S([f"Sort the play notes into piles by number.", f"Count the QR {v} pile: {n}."], [f"Put a tick on each QR {v} note.", f"Count the ticks: {n}."],
             f"“Only the QR {v} notes. There are {n}.”", [BILLS(*mix)])


def MORE(a, b, ask="more"):
    hi, lo = max(a, b), min(a, b)
    pick = hi if ask == "more" else lo
    return S([f"Put {lo} cubes on the QR {lo} note. Find {hi} on a number line for the QR {hi} note." if hi > 10 else f"Build towers: {a} cubes and {b} cubes.",
              f"The QR {pick} note is worth {ask}."],
             [f"Read the numbers: {a} and {b}.", f"Find both on a number line: {hi} is further along.", "Look at the number, not the paper size."],
             f"“{hi} is greater than {lo}. QR {pick} is worth {ask}.”", [BILLS(a, b), {"k": "compare", "a": a, "b": b}])


def ORDER(vals, first="smallest"):
    srt = sorted(vals, reverse=(first == "greatest"))
    return S(["Put the play notes on the table.", f"Find the {first} and put it first: {srt[0]}.", "Then the next, and the next: " + ", ".join(map(str, srt)) + "."],
             [f"Find each number on a 0 to 50 number line.", f"Write them in order, {first} first: " + ", ".join(map(str, srt)) + "."],
             "“Order by the number on each note.”", [BILLS(*vals), {"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": vals}])


SAME = S(["Put 5 cubes on each QR 5 note and 10 cubes on the QR 10 note.", "Stand the cubes in towers: 5 + 5 is as tall as 10."],
         ["Count the QR 5 notes in 5s: 5, 10.", "The QR 10 note is 10. The same."], "“2 QR 5 notes are the same as 1 QR 10 note.”", [BILLS(5, 5, 10), {"k": "fingers", "n": 10}])

_support(L, {
    "prereq": [S(["Build towers of 5 and 10 cubes.", "The taller tower is 10: greater."], ["Find 5 and 10 on a number line.", "10 is further along."], "“10 is greater than 5.”",
                 [{"k": "compare", "a": 5, "b": 10}, {"k": "numberline", "from": 0, "to": 10}]),
               S(["Show 1 hand: 5. Add a hand each time: 10, 15, 20."], ["Point to 5, 10, 15 on a hundred square.", "Jump 5 more: 20."], "“Each jump is 5.”",
                 [{"k": "hundred", "multiples": 5, "window": [1, 30]}, {"k": "fingers", "n": 10}]),
               S(["Find 10 and 50 on a floor number line.", "10 comes first: smaller."], ["Point to 10 and 50 on a number line.", "10 is nearer to 0."], "“10 is smaller than 50.”",
                 [{"k": "compare", "a": 50, "b": 10}, {"k": "numberline", "from": 0, "to": 50, "step": 10}])],
    "ido": [NAME(10), COUNT(5, [5, 10, 5, 1, 5]), MORE(5, 50)],
    "wedo": [ORDER([10, 1, 50, 5]), SAME, SAME, COUNT(10, [10, 5, 10, 1, 10, 10])],
    "youdo": [S(["Hold up each play note and read it.", "Find the one that says 50."], ["Put a finger on each number: 5, 50, 10.", "Circle the 50."], "“Read the number on each note.”", [BILLS(5, 50, 10)]),
              NAME(5), COUNT(1, [1, 5, 1, 1]), MORE(10, 50), MORE(10, 1, "less"), ORDER([5, 50, 1], "greatest"),
              S(["Lay out play notes: QR 1, 5, 10, 50.", "Look for a note with 30. There is none."], ["Read each note in the picture: 1, 5, 10, 50.", "No 30: circle no."],
                "“Riyal notes are QR 1, 5, 10, 50, 100, 200 and 500.”", [BILLS(1, 5, 10, 50)]), SAME],
    "exit": [S(["Put 10 cubes on the QR 10 note and 1 cube on each QR 1 note.", "Build 2 towers: 10 and 3. A is taller."], ["Count B: 1, 2, 3 riyals.", "10 is greater than 3."],
               "“1 note can be worth more than 3 notes.”", [BILLS(10), BILLS(1, 1, 1)]), ORDER([50, 1, 10])],
})

L["warm4_guides"] = [
    _gd(intro="Count the cubes.", steps=["Touch each cube once.", "Say one number for each cube.", "Write 6."],
        point="The last number we say tells how many.", ell="Frame: “There are 6 cubes.”", tier2="Count real cubes in a tower.",
        watch="Counting a cube twice. Response: “Touch each one once.”", tools=[{"k": "counters", "n": 6}],
        support=S(["Build a tower of 6 cubes.", "Take each cube off as you count it."], ["Put a dot on each cube as you count."], "“Touch, then say the number.”",
                  [{"k": "tenframe", "count": 6}])),
    _gd(intro="Find the circle.", steps=["Look at each shape.", "A circle is round with no corners.", "Circle it."],
        point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”",
        tier2="Hold a real round plate.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=S(["Feel a round plate, a square block and a triangle.", "Find the one with no corners."], ["Put a dot on every corner of each shape. The circle has none."],
                  "“Round, no corners: a circle.”", [{"k": "shapes2d", "shape": "circle"}])),
    _gd(intro="What number is the arrow on?", steps=["Start at 10.", "Count each mark: 11, 12, 13, 14.", "Write 14."], point="Each mark on the line is the next number.",
        ell="Frame: “The arrow is on 14.”", tier2="Put a finger on 10 and step along.", watch="Writing 15 (counts the 10). Response: “Start at 10, then step.”",
        tools=[{"k": "numberline", "from": 10, "to": 20, "marks": [{"at": 14, "show": "?"}], "answer": 14}],
        support=S(["Walk along a floor number line from 10.", "Stop at the arrow: 14."], ["Write the numbers under the marks: 10, 11, 12, 13, 14."], "“Count the steps from 10.”",
                  [{"k": "numbertrack", "from": 10, "to": 20, "marker": 14}])),
    _gd(intro="Which number is greater: 19 or 23?", steps=["Find 19 and 23 on a number line.", "23 comes later.", "Circle 23."],
        point="23 has 2 tens; 19 has 1 ten. 23 is greater.", ell="Frame: “23 is greater than 19.”", tier2="Build both with bundles of 10.",
        watch="Circling 19 (sees the 9). Response: “How many tens in each?”", tools=[{"k": "compare", "a": 19, "b": 23}, {"k": "numbertrack", "from": 15, "to": 25}],
        support=S(["Build 19 and 23 with bundles of 10 straws.", "23 has 2 bundles: greater."], ["Find 19 and 23 on a number track.", "23 is further along."],
                  "“23 comes after 19, so 23 is greater.”", [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "compare", "a": 19, "b": 23}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Money is Grade 2 (2.MD.C.8); not in the Kindergarten CCSS."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Riyal notes are named and compared by the NUMBER on them, not the paper size: the money tool with the problem's notes
# first; the values on a 0 to 50 number line (further along = worth more; the order) or as cube towers second; for "2
# QR 5 = 1 QR 10" a balance with 5 + 5 on one side and 10 on the other (planned equationbalance) and the towers.
# Counting notes: sort into piles by number (sorter) and count the pile.
from lessons import set_best, set_support_tools  # noqa: E402
QR = lambda *b: {"k": "coins", "bills": list(b), "grade": "K"}
NL = lambda *v: {"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": list(v)}
SO = lambda bs, v: {"k": "sorter", "items": [f"QR {b}" for b in bs], "groups": [f"QR {v}", "other notes"]}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": a <= 20 and b <= 20}
SAME = [{"k": "equationbalance", "left": "5 + 5", "right": "10", "show": "cubes"}, QR(5, 5, 10), {"k": "cube", "towers": [5, 5, 10]}]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "numberline", "from": 10, "to": 20, "marks": [{"at": 14, "show": "?", "answer": 14}]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 14}, {"k": "tenframe", "count": 14, "frames": 2}],
        [{"k": "compare", "a": 19, "b": 23}, {"k": "bundles", "tens": 2, "ones": 3}, {"k": "numbertrack", "from": 15, "to": 25, "marker": 23}],
    ],
    "prereq": [
        [{"k": "compare", "a": 5, "b": 10}, {"k": "cube", "towers": [5, 10]}, {"k": "numberline", "from": 0, "to": 10, "marks": [5, 10]}],
        [{"k": "hundred", "multiples": 5, "window": [1, 30]}, {"k": "fingers", "n": 10}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [NL(10, 50), {"k": "compare", "a": 50, "b": 10, "towers": False}, {"k": "rod", "n": 5}],
    ],
    "ido": [
        [QR(10), {"k": "tenframe", "count": 10}, {"k": "counters", "n": 10, "rows": 5}],
        [QR(5, 10, 5, 1, 5), SO([5, 10, 5, 1, 5], 5), {"k": "tally", "cats": ["QR 5"], "counts": [3], "hide": True}],
        [QR(5, 50), NL(5, 50), CMP(5, 50)],
    ],
    "wedo": [
        [QR(10, 1, 50, 5), NL(10, 1, 50, 5), {"k": "numcards", "from": 1, "to": 10}],
        SAME,
        SAME,
        [QR(10, 5, 10, 1, 10, 10), SO([10, 5, 10, 1, 10, 10], 10), {"k": "tally", "cats": ["QR 10"], "counts": [4], "hide": True}],
    ],
    "youdo": [
        [QR(5, 50, 10), SO([5, 50, 10], 50)],
        [QR(5), {"k": "fingers", "n": 5}, {"k": "counters", "n": 5, "rows": 5}],
        [QR(1, 5, 1, 1), SO([1, 5, 1, 1], 1), {"k": "tally", "cats": ["QR 1"], "counts": [3], "hide": True}],
        [QR(10, 50), NL(10, 50), CMP(10, 50)],
        [QR(10, 1), {"k": "cube", "towers": [10, 1]}, CMP(10, 1)],
        [QR(5, 50, 1), NL(5, 50, 1), {"k": "numcards", "from": 1, "to": 5}],
        [QR(1, 5, 10, 50), NL(1, 5, 10, 30, 50), {"k": "sorter", "items": ["QR 1", "QR 5", "QR 10", "QR 30", "QR 50"], "groups": ["a real note", "not a note"]}],
        SAME,
    ],
    "exit": [
        [QR(10, 1, 1, 1), {"k": "cube", "towers": [10, 3]}, CMP(10, 3)],
        [QR(50, 1, 10), NL(50, 1, 10), {"k": "numcards", "from": 1, "to": 10}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 6}, {"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shape": "circle"}),
        ({"k": "numbertrack", "from": 10, "to": 20, "marker": 14}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [14]}),
        ({"k": "bundles", "tens": 2, "ones": 3}, {"k": "numbertrack", "from": 15, "to": 25, "marker": 19}),
    ],
    "prereq": [({"k": "cube", "towers": [5, 10]}, {"k": "numberline", "from": 0, "to": 10, "marks": [5, 10]}), ({"k": "fingers", "n": 10}, {"k": "hundred", "multiples": 5, "window": [1, 30]}),
               ({"k": "numbertrack", "from": 0, "to": 50}, NL(10, 50))],
    "ido": [(QR(10), {"k": "cube", "n": 10}), (SO([5, 10, 5, 1, 5], 5), QR(5, 10, 5, 1, 5)), (QR(5, 50), NL(5, 50))],
    "wedo": [(QR(10, 1, 50, 5), NL(10, 1, 50, 5)), ({"k": "cube", "towers": [5, 5, 10]}, {"k": "numberline", "from": 0, "to": 10, "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}),
             ({"k": "cube", "towers": [5, 5, 10]}, {"k": "numberline", "from": 0, "to": 10, "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}),
             (SO([10, 5, 10, 1, 10, 10], 10), QR(10, 5, 10, 1, 10, 10))],
    "youdo": [(QR(5, 50, 10), QR(5, 50, 10)), (QR(5), {"k": "cube", "n": 5}), (SO([1, 5, 1, 1], 1), QR(1, 5, 1, 1)), (QR(10, 50), NL(10, 50)),
              ({"k": "cube", "towers": [10, 1]}, NL(10, 1)), (QR(5, 50, 1), NL(5, 50, 1)), (QR(1, 5, 10, 50), QR(1, 5, 10, 50)),
              ({"k": "cube", "towers": [5, 5, 10]}, {"k": "numberline", "from": 0, "to": 10, "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"]]})],
    "exit": [({"k": "cube", "towers": [10, 3]}, {"k": "numberline", "from": 0, "to": 10, "marks": [3, 10]}), (QR(50, 1, 10), NL(50, 1, 10))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the circle.', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[13, 14, 15], answer=14, correct_when='Points to or taps 14: 14', tool={'k': 'numberline', 'from': 10, 'to': 20, 'marks': [{'at': 14, 'show': '?', 'answer': 14}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[19, 23], answer=23, correct_when='Points to or taps 23: 23', tool={'k': 'compare', 'a': 19, 'b': 23}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 10], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'compare', 'a': 5, 'b': 10}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 20, 25], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'hundred', 'multiples': 5, 'window': [1, 30]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[50, 10], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'marks': [10, 50]}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me: what is this note?', frame='This is a QR ___ note.', correct_when='Says it (or points while the adult says it): This is a QR 10 note.', tool={'k': 'coins', 'bills': [10], 'grade': 'K'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): There are 3 QR 5 notes.', tool={'k': 'coins', 'bills': [5, 10, 5, 1, 5], 'grade': 'K'}),
        dict(mode='point', prompt='Point to the note that is worth more.', at=2, correct_when='Points to B. 50 is greater than 5.', tool={'k': 'coins', 'bills': [5, 50], 'grade': 'K'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 1, 5, 10, 50', tool={'k': 'coins', 'bills': [10, 1, 50, 5], 'grade': 'K'}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to the same. QR 10 is 5 and 5.', tool={'k': 'coins', 'bills': [5, 5, 10], 'grade': 'K'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'coins', 'bills': [5, 5, 10], 'grade': 'K'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): There are 4 QR 10 notes.', tool={'k': 'coins', 'bills': [10, 5, 10, 1, 10, 10], 'grade': 'K'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the QR 50 note.', at='middle', correct_when='Points to the QR 50 note (in the middle)', tool={'k': 'coins', 'bills': [5, 50, 10], 'grade': 'K'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'coins', 'bills': [5], 'grade': 'K'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'coins', 'bills': [1, 5, 1, 1], 'grade': 'K'}),
        dict(mode='point', prompt='Point to the note that is worth more.', at=2, correct_when='Points to B (50 is greater than 10)', tool={'k': 'coins', 'bills': [10, 50], 'grade': 'K'}),
        dict(mode='point', prompt='Point to the note that is worth less.', at=2, correct_when='Points to B (1 is less than 10)', tool={'k': 'coins', 'bills': [10, 1], 'grade': 'K'}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 50, 5, 1', tool={'k': 'coins', 'bills': [5, 50, 1], 'grade': 'K'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is there a QR 30 note?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): no (notes are QR 1, 5, 10, 50, 100, 200, 500)', tool={'k': 'coins', 'bills': [1, 5, 10, 50], 'grade': 'K'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Lulwa right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 5 and 5 make 10. They are the same.', tool={'k': 'coins', 'bills': [5, 5, 10], 'grade': 'K'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the one that is worth more.', at=1, correct_when='Points to A. 10 riyals is more than 3 riyals.', tool={'k': 'coins', 'bills': [10, 1, 1, 1], 'grade': 'K'}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 1, 10, 50', tool={'k': 'coins', 'bills': [50, 1, 10], 'grade': 'K'}),
    ],
})
