"""G1 · 10s on the number line to 100.
Sources: WRM Year 2 Autumn Block 1 Step 9 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: one big clean number line in 10s (some start after 0 or
end before 100), write-in boxes under the marks and orange arrows that land on a 10."""
import svg
from lessons import BOX, choices, _gd
from defs._w07_g1 import nl, eq, eqs, trk, TF

W = dict(W=700, fs=24)
SENT = ("The start is {S}. The end is {S}.", "There are {S} intervals.", "Each interval is worth {S}.")


def NL(lo, hi, **k):
    """a number line in 10s from lo to hi."""
    return nl(lo, hi, (hi - lo) // 10, **W, **k)


def tl(lo, hi, labels=None, marks=None, hide=None, answer=None):
    """the player's number-line tool, loaded with this line."""
    t = {"k": "numberline", "from": lo, "to": hi, "step": 10, "labels": labels if labels is not None else [lo, hi]}
    if marks: t["marks"] = marks
    if hide: t["hide"] = hide
    if answer is not None: t["answer"] = answer
    return t


L = dict(
    id="G1_10s_on_the_number_line_to_100", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "rod", "pv10"],
    grade="Grade 1",
    title="10s on the number line to 100",
    ican="I can label and read the 10s on a number line to 100.",
    ccss="1.NBT.A.1, 2.MD.B.6",
    wrm="WRM Year 2 · Autumn Block 1 · Step 9",
    warm_domains=["Add", "Place value", "Shapes", "Subtract"],
    prereq=[
        dict(q=f'Count in 10s.<div class="vis">{trk([10, 20, 30, None], cell=60, h=50, fs=24)}</div>', a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q=f'10 more.<div class="vis">{trk([60, None], cell=80, h=56, fs=28)}</div>', a="70", slide="10 more than 60 is ___"),
        dict(q=f'How many intervals?<div class="vis">{nl(0, 50, 5, labels="ends", W=220, fs=30)}</div><p class="big">{BOX}</p>', a="5",
             slide="0 to 50. How many intervals (gaps)?"),
    ],
    intro=dict(
        vocab=[("interval", "the gap between two marks"), ("start and end", "the first and last numbers"), ("multiple of 10", "10, 20, 30 ...")],
        svg=NL(0, 100, labels="all"),
        rule="Read the start and the end. Count the intervals. From 0 to 100 with 10 intervals, each interval is worth 10.",
        stem="The start is ___. The end is ___. Each interval is worth ___.",
    ),
    ido=[
        dict(prompt="Complete the sentences.", svg=NL(0, 100), work=eqs(*SENT), a="0, 100 · 10 intervals · 10",
             notes="SAY: 'The start is 0. The end is 100.' DO: Touch and count the gaps: 10 intervals. THINK ALOUD: '10 equal jumps from 0 to 100. 10 tens make 100, so each interval is worth 10.'"),
        dict(prompt="Fill in the number line.", svg=NL(0, 100, labels=[0, 10, 20, 50, 100], boxes=[30, 40, 60, 70, 80, 90]), a="30, 40 · 60, 70, 80, 90",
             notes="SAY: 'It is counting up in 10s.' DO: Finger on 20, count on: 30, 40, check 50. Then 60, 70, 80, 90, check 100."),
        dict(prompt="Write the number the arrow points to.", svg=NL(0, 100, arrows=[(60, None)]), work=eq("The arrow is pointing to {B}."), a="60",
             notes="THINK ALOUD: 'Start at 0. Count in 10s, one mark each: 10, 20, 30, 40, 50, 60. The arrow is on 60.' Touch every mark."),
    ],
    wedo=[
        dict(prompt="Fill in the number line.", svg=NL(20, 100, labels=[20, 30, 60, 100], boxes=[40, 50, 70, 80, 90]), a="40, 50 · 70, 80, 90",
             notes="ASK: 'What is the start?' (20, not 0). 'What is each interval worth?' Partners: A counts on in 10s from 30, B writes. Swap at 60."),
        dict(prompt="Write the numbers the arrows point to.", svg=NL(0, 100, labels=[0, 50, 100], arrows=[(30, None), (80, None)]),
             work=eq("The arrows show {B} and {B}."), a="30 and 80",
             notes="ASK: 'Which label helps?' For 30: count on from 0. For 80: count on from 50: 60, 70, 80. Choral after each."),
        dict(prompt="Tiny says: “The arrow is on 50.” Circle True or False.", svg=NL(40, 100, labels="ends", arrows=[(70, "")]), work=TF + eq("The arrow is on {B}."),
             a="False. The line starts at 40. The arrow is on 70.",
             notes="ASK: 'Does this line start at 0?' (No, 40.) Count on in 10s from 40: 50, 60, 70. SAY: 'Tiny thought the middle is always 50. Read the start and the end first.'"),
        dict(prompt="Draw arrows to show 40 and 70.", svg=NL(0, 100, room=58, draw=True), a="40: the 4th mark after 0. 70: the 7th mark after 0.",
             notes="ASK: 'How many jumps of 10 make 40?' (4.) Count the marks together, draw the arrow on the mark, not in a gap. Partners do 70."),
    ],
    youdo=[
        dict(stars=1, prompt="Fill in the number line.", svg=NL(0, 100, labels=[0, 20, 40, 100], boxes=[10, 30, 50, 60, 70, 80, 90]), a="10, 30 · 50, 60, 70, 80, 90"),
        dict(stars=1, prompt="Write the number the arrow points to.", svg=NL(0, 100, arrows=[(40, None)]), work=eq("The arrow is pointing to {B}."), a="40"),
        dict(stars=1, prompt="Write the number the arrow points to.", svg=NL(0, 100, arrows=[(90, None)]), work=eq("The arrow is pointing to {B}."), a="90"),
        dict(stars=2, prompt="Fill in the number line.", svg=NL(30, 90, labels=[30, 90], boxes=[40, 50, 60, 70, 80]), a="40, 50, 60, 70, 80"),
        dict(stars=2, prompt="Write the number the arrow points to.", svg=NL(10, 70, arrows=[(50, None)]), work=eq("The arrow is pointing to {B}."), a="50"),
        dict(stars=2, wide=True, prompt="Draw arrows to show 20, 50 and 90.", svg=NL(0, 100, room=58, draw=True), a="20: the 2nd mark. 50: the middle mark. 90: the 9th mark."),
        dict(stars=3, prompt="Tiny says: “This number line ends at 100.” Circle True or False.", svg=NL(30, 80, labels=[30, 40, 50]), work=TF + eq("It ends at {B}."),
             a="False. Count on in 10s: 60, 70, 80. It ends at 80."),
        dict(stars=3, wide=True, prompt="Tiny says: “The arrow is on 50.” Circle True or False.", svg=NL(0, 60, labels="ends", arrows=[(30, "")]), work=TF + eq("The arrow is on {B}."),
             a="False. The line ends at 60. The arrow is on 30."),
    ],
    exit=[
        dict(wide=True, prompt="Write the number the arrow points to.", svg=NL(0, 100, arrows=[(70, None)]), work=eq("The arrow is pointing to {B}."), a="70"),
        dict(wide=True, prompt="The line starts at 20. Circle the number the arrow is on.", svg=NL(20, 100, labels="ends", arrows=[(60, "")]),
             work=choices([50, 60]), a="60"),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 9 · 10s on the number line to 100"
L["guide_url"] = "https://drive.google.com/file/d/1qeA0VPhW2CtqLEJUiCRI0vi0aKp97kYu/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number line is split into equal intervals; on these lines each interval is worth 10, so we can label and read the 10s: “The start is ___. The end is ___. Each interval is worth ___.”</p>
<div class="dnm"><b>Do not miss:</b> read the start and the end first. Not every line starts at 0 or ends at 100, so the middle is not always 50.</div>
<h4>Key model</h4><p>A 0 to 10 line above a 0 to 100 line: the same 10 intervals, each worth 1 or each worth 10. Base 10 rods under the 10s.</p>
<h4>Avoid</h4><p>Reading 1s between the 10s: that is the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, place value, shape, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 10s: 10, 20, 30, 40.</li><li>10 more than 60 is 70.</li><li>Count the intervals on a 0 to 50 line: 5.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 10s from 40 or 60 is shaky, stay here: run the TA pre-teach with base 10 rods (count forwards and back) before any partly labeled line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the gap between two marks</li><li><b>start and end</b> = the first and last numbers</li><li><b>multiple of 10</b> = 10, 20, 30 ...</li></ul>
<h4>Teacher words</h4><ul><li>“What is the start? What is the end?”</li><li>“How many intervals? What is each one worth?”</li><li>“Count in 10s. Point to each mark.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the start and the end.</li><li>Count the intervals (the gaps).</li><li>Each interval is worth 10: “It is counting up in 10s.”</li><li>Label the missing 10s by counting on.</li><li>Read an arrow: count on in 10s to it.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the marks, not the gaps:</b> “Touch each gap.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the start and end, B says what each interval is worth. Then both count on to the arrow.</p>
<h4>Watch for</h4><ul><li><b>“The middle is 50”:</b> “Read the start and end first.”</li><li><b>Counts in 1s:</b> “Each jump is 10: 10, 20, 30.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 100 line and base 10 rods on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: label the 10s on a 0 to 100 line and read an arrow on a 10. Leave the lines that do not start at 0 (★★) and Tiny (★★★) until 0 to 100 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>70 on a 0 to 100 line. Shows: reads the 10s.</li><li>60 on a 20 to 100 line. Shows: reads the start, does not assume 50.</li></ul>
<h4>Show call</h4><p>Show a 0 to 100 line and a 20 to 100 line, both with an arrow in the middle. “Is each arrow on 50? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The start is ___. The end is ___.” “There are ___ intervals. Each one is worth 10.” “The arrow is pointing to ___.”</p><h4>Support</h4><p>A big 0 to 100 line and base 10 rods on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, a ten frame and a number track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 10s.", steps=["Read 10, 20, 30.", "Say the next 10.", "Write 40."],
        tools=[{"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "end": 100, "multiples": 10}],
        point="Count in 10s: each step is 1 more ten.", say="“10, 20, 30 ...”", ell="Choral count in 10s with fingers.", tier2="Lay base 10 rods: 1 rod for each 10.",
        watch="Writing 31. Response: “Each step is 10, not 1.”", stuck="Gate: if counting in 10s is shaky, run the TA pre-teach first."),
    _gd(intro="In this problem we find 10 more than 60.", steps=["Show 6 tens.", "Add 1 more ten.", "Say: “10 more than 60 is 70.”"],
        tools=[{"k": "bundles", "tens": 7, "ones": 0}],
        point="10 more is 1 more ten.", say="“6 tens and 1 more ten?”", ell="Frame: “10 more than 60 is ___.”", tier2="Add a rod to 6 rods.",
        watch="Writing 61. Response: “10 more, not 1 more.”"),
    _gd(intro="In this problem we count the intervals from 0 to 50.", steps=["Find the gaps between the marks.", "Touch and count each gap.", "Write 5."],
        tools=[tl(0, 50)],
        point="An interval is the gap between two marks.", say="“Count the gaps, not the marks.”", ell="Point and say “gap” for each one.", tier2="Color each gap as you count.",
        watch="Writing 6 (counting marks). Response: “Count the gaps.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: interval, start and end, multiple of 10.",
    point="The line from 0 to 100 has 10 equal intervals. 10 tens make 100, so each interval is worth 10.",
    ell="Pre-teach 3 words: interval, start and end, multiple of 10. Point to each part of the line.",
    student="“The start is ___. The end is ___. Each interval is worth ___.” Rehearse: choral, partner, on your own.",
    tier2="Model before procedure: put a base 10 rod under each interval so each jump of 10 is real.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read the start, the end and the intervals.",
        steps=["Point to the start: 0.", "Point to the end: 100.", "Count the gaps: 10 intervals.", "10 tens make 100. Each interval is worth 10."],
        tools=[tl(0, 100), {"k": "bundles", "tens": 10, "ones": 0}],
        point="Equal intervals share the whole line: 100 in 10 equal parts is 10 each.", say="“How many intervals? What is each one worth?”",
        student="“There are 10 intervals. Each one is worth 10.”", ell="Point to each word: start, end, interval.", tier2="Put 10 rods under the 10 intervals.",
        watch="Saying each interval is worth 1. Response: “10 jumps reach 100. Is a jump 1 or 10?”"),
    _gd(intro="In this problem we fill in the 10s.",
        steps=["Read the labels: 0, 10, 20.", "Count on in 10s: 30, 40.", "Check: the next label is 50.", "Count on: 60, 70, 80, 90."],
        tools=[tl(0, 100, labels=[0, 10, 20, 50, 100])],
        point="Each mark is 10 more than the one before.", say="“It is counting up in 10s.”", student="“After 20 comes 30.”", ell="Choral count in 10s, finger on each mark.",
        tier2="Give a fully labeled line to copy from.", watch="Writing 21, 22. Response: “Each interval is worth 10.”"),
    _gd(intro="In this problem we read the arrow.",
        steps=["Start at 0.", "Count in 10s, one mark each: 10, 20 ... 60.", "Stop at the arrow.", "Say: “The arrow is pointing to 60.”"],
        tools=[tl(0, 100, marks=[{"at": 60, "show": "?"}], answer=60)],
        point="Count on in 10s from a label to the arrow.", say="“Touch every mark.”", student="“The arrow is pointing to 60.”", ell="Frame: “The arrow is pointing to ___.”",
        tier2="Forced choice: “60 or 70?” then count to check.", watch="Writing 6. Response: “Each mark is a 10: 60.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem the line starts at 20.",
        steps=["Read the start: 20.", "Count on in 10s: 30, 40, 50.", "Check: 60 is labeled.", "Count on: 70, 80, 90."],
        tools=[tl(20, 100, labels=[20, 30, 60, 100])],
        point="Lines can start after 0. Read the start first.", say="“What is the start?”", student="“The start is 20.”", ell="Point to the start and say it together.",
        tier2="Put rods under each interval from 20.", watch="Writing 10 after 20 (thinking it starts at 0). Response: “Read the labels.”"),
    _gd(intro="In this problem we read 2 arrows.",
        steps=["Find the label before each arrow: 0 or 50.", "Count on in 10s to the arrow.", "Say: “The arrows show 30 and 80.”"],
        tools=[tl(0, 100, labels=[0, 50, 100], marks=[30, 80])],
        point="Use the nearest label, then count on in 10s.", say="“Which label helps?”", student="“The arrows show 30 and 80.”", ell="Frame: “The arrow is pointing to ___.”",
        tier2="Label 10 to 40 lightly in pencil first.", watch="Writing 3 and 8. Response: “Each mark is a 10.”"),
    _gd(intro="In this problem we check Tiny. Read the start and the end.",
        steps=["Read the start: 40. Read the end: 100.", "Count on in 10s: 50, 60, 70.", "The arrow is on 70.", "Circle False."],
        tools=[tl(40, 100, marks=[{"at": 70, "show": "?"}], answer=70)],
        point="The middle depends on the start and the end; 50 is only the middle of 0 to 100.", say="“Does this line start at 0?”", student="“False. The arrow is on 70.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Label every mark first.",
        watch="Agreeing with Tiny. Response: “Read the start. Count on from 40.”"),
    _gd(intro="In this problem we draw arrows on 40 and 70.",
        steps=["Start at 0.", "Count 4 jumps of 10: 40. Draw an arrow.", "Count on to 70. Draw an arrow."],
        tools=[tl(0, 100, marks=[40, 70])],
        point="40 is 4 tens, so it is 4 intervals from 0.", say="“How many jumps of 10 make 40?”", student="“40 is 4 jumps of 10.”", ell="Count jumps on fingers.",
        tier2="Label the 10s first, then draw.", watch="Drawing in a gap. Response: “The arrow goes on a mark.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we fill in the 10s from 0 to 100.",
        steps=["Read the labels.", "Count on in 10s.", "Write each 10 in its box.", "Check against the next label."],
        tools=[tl(0, 100, labels=[0, 20, 40, 100])],
        point="Each interval is worth 10, so each mark is 10 more than the one before.", ell="Choral count in 10s first.", tier2="Put rods under the line.",
        tell="“Check your 10s fit the labels.”", watch="Writing 21 for 30. Response: “Count in 10s.”"),
    _gd(intro="In this problem we read an arrow on a 0 to 100 line.",
        steps=["Start at 0.", "Count in 10s to the arrow.", "Write 40."],
        tools=[tl(0, 100, marks=[{"at": 40, "show": "?"}], answer=40)],
        point="Each interval is worth 10, so 4 jumps from 0 reach 40.", ell="Frame: “The arrow is pointing to ___.”", tier2="Label the marks first.",
        tell="“Touch every mark as you count.”", watch="Writing 4. Response: “Each mark is a 10.”"),
    _gd(intro="In this problem we read an arrow near 100.",
        steps=["The end is 100.", "Count back 1 ten: 90.", "Write 90."],
        tools=[tl(0, 100, marks=[{"at": 90, "show": "?"}], answer=90)],
        point="The arrow is 1 interval before 100 and each interval is worth 10, so it is 90.", ell="Frame: “The arrow is pointing to ___.”", tier2="Count on from 50 if counting back is hard.",
        tell="“Is it nearer 0 or 100?”", watch="Writing 99. Response: “Each jump is 10.”"),
    _gd(intro="In this problem the line starts at 30 and ends at 90.",
        steps=["Read the start: 30.", "Count on in 10s: 40, 50, 60, 70, 80.", "Check: the end is 90."],
        tools=[tl(30, 90)],
        point="★★ Read the start, then count on in 10s.", ell="Point to the start and the end first.", tier2="Write 30 on a rod and count on.",
        tell="“This line does not start at 0.”", watch="Writing 10, 20, 30. Response: “What is the start?”"),
    _gd(intro="In this problem the line starts at 10.",
        steps=["Read the start: 10.", "Count on in 10s: 20, 30, 40, 50.", "Stop at the arrow. Write 50."],
        tools=[tl(10, 70, marks=[{"at": 50, "show": "?"}], answer=50)],
        point="★★ Count on from the start, not from 0.", ell="Frame: “The start is ___.”", tier2="Label every mark first.",
        tell="“Read the start first.”", watch="Writing 40 (counting from 0). Response: “The start is 10.”"),
    _gd(intro="In this problem we draw arrows on 20, 50 and 90.",
        steps=["Start at 0.", "Count jumps of 10 to each number.", "Draw each arrow on a mark."],
        tools=[tl(0, 100, marks=[20, 50, 90])],
        point="★★ Each interval is 10, so 20 is 2 jumps, 50 is 5 jumps and 90 is 9 jumps from 0.", ell="Say each number in tens: 20 is 2 tens.", tier2="Label the 10s first.",
        tell="“Arrows go on marks, not in gaps.”", watch="Arrow for 50 not in the middle. Response: “50 is 5 jumps.”"),
    _gd(intro="In this problem we check Tiny. Find the end.",
        steps=["Read 30, 40, 50.", "Count on in 10s: 60, 70, 80.", "The end is 80.", "Circle False."],
        tools=[tl(30, 80, labels=[30, 40, 50])],
        point="★★★ Each interval is still 10: 50, 60, 70, 80, so this line ends at 80, not 100.", ell="Frame: “False. It ends at ___.”", tier2="Label every mark.",
        tell="“Count the marks to the end.”", watch="Circling True. Response: “Count on to the last mark.”", reveals="Does not assume 0 to 100. Skip if overloaded."),
    _gd(intro="In this problem we check Tiny. The line ends at 60.",
        steps=["Read the start: 0. Read the end: 60.", "Count in 10s: 10, 20, 30.", "The arrow is on 30.", "Circle False."],
        tools=[tl(0, 60, marks=[{"at": 30, "show": "?"}], answer=30)],
        point="★★★ The middle of 0 to 60 is 30, not 50.", ell="Frame: “False. The arrow is on ___.”", tier2="Label every mark.",
        tell="“Read the end first.”", watch="Circling True. Response: “What is the end?”", reveals="Reads the end before the middle. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we read an arrow on a 0 to 100 line.", steps=["Start at 0.", "Count in 10s to the arrow.", "Write 70."],
        tools=[tl(0, 100, marks=[{"at": 70, "show": "?"}], answer=70)],
        point="Each interval is worth 10, so 7 jumps from 0 reach 70.", reveals="70. Reads a 10 on a 0 to 100 line.", ell="Read the question aloud.", tier2="Read aloud; no prompting.",
        watch="Writing 7 or 60. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem the line starts at 20.", steps=["Read the start: 20.", "Count on in 10s: 30, 40, 50, 60.", "Circle 60."],
        tools=[tl(20, 100, marks=[{"at": 60, "show": "?"}], answer=60)],
        point="The line starts at 20, so count on in 10s from 20 to the arrow: 60, not 50.", reveals="60. Reads the start first.", ell="Read the question aloud.", tier2="Read aloud; no prompting.",
        watch="Circling 50. Note it for tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">7 + 3 =</p>', a="10", slide="7 + 3 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the tens and ones.<div class="vis">{svg.base10(5, 2)}</div><p class="frame">{BOX} tens</p><p class="frame">{BOX} ones</p>', a="5 tens 2 ones (52)",
         slide="Count the tens and ones. ___ tens ___ ones", strand="Place value", when="last week", calc=False),
    dict(q=f'Which shape has <b>6</b> sides?{choices(["triangle", "hexagon"])}', a="hexagon", slide="Which shape has 6 sides: triangle or hexagon?",
         strand="Shape", when="last term", calc=False),
    dict(q='<p class="big">15 − 7 =</p>', a="8", slide="15 − 7 = ___", strand="Subtract", when="last month", calc=True),
]
L["warm"] = [dict(low=dict(q=w["q"], a=w["a"], slide=w["slide"]), high=dict(q=w["q"], a=w["a"], slide=w["slide"])) for w in L["warm4"]]
L["student_intro"] = "In this lesson we will label the 10s on a number line. We will read where an arrow points."
