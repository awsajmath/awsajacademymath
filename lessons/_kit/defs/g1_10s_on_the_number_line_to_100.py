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
        dict(q=f'Write 10 more than 60.<div class="vis">{trk([60, None], cell=80, h=56, fs=28)}</div>', a="70", slide="10 more than 60 is ___"),
        dict(q=f'Count the intervals.<div class="vis">{nl(0, 50, 5, labels="ends", W=220, fs=30)}</div><p class="big">{BOX}</p>', a="5",
             slide="Count the intervals (gaps) from 0 to 50."),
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
        dict(prompt="Laith says: “The arrow is on 50.” Circle True or False.", svg=NL(40, 100, labels="ends", arrows=[(70, "")]), work=TF + eq("The arrow is on {B}."),
             a="False. The line starts at 40. The arrow is on 70.",
             notes="ASK: 'Does this line start at 0?' (No, 40.) Count on in 10s from 40: 50, 60, 70. SAY: 'Laith thought the middle is always 50. Read the start and the end first.'"),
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
        dict(stars=3, prompt="Lulwa says: “This number line ends at 100.” Circle True or False.", svg=NL(30, 80, labels=[30, 40, 50]), work=TF + eq("It ends at {B}."),
             a="False. Count on in 10s: 60, 70, 80. It ends at 80."),
        dict(stars=3, wide=True, prompt="Badr says: “The arrow is on 50.” Circle True or False.", svg=NL(0, 60, labels="ends", arrows=[(30, "")]), work=TF + eq("The arrow is on {B}."),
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
<div class="dnm"><b>Gate:</b> if counting in 10s from 40 or 60 is shaky, stay here: run the instructional assistant pre-teach with base 10 rods (count forwards and back) before any partly labeled line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the gap between two marks</li><li><b>start and end</b> = the first and last numbers</li><li><b>multiple of 10</b> = 10, 20, 30 ...</li></ul>
<h4>Teacher words</h4><ul><li>“What is the start? What is the end?”</li><li>“How many intervals? What is each one worth?”</li><li>“Count in 10s. Point to each mark.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the start and the end.</li><li>Count the intervals (the gaps).</li><li>Each interval is worth 10: “It is counting up in 10s.”</li><li>Label the missing 10s by counting on.</li><li>Read an arrow: count on in 10s to it.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the marks, not the gaps:</b> “Touch each gap.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the start and end, B says what each interval is worth. Then both count on to the arrow.</p>
<h4>Watch for</h4><ul><li><b>“The middle is 50”:</b> “Read the start and end first.”</li><li><b>Counts in 1s:</b> “Each jump is 10: 10, 20, 30.”</li></ul>
<p>We Do 1 is partly worked: the 10s from 0 to 60 are labeled. Students count on to the arrow and write 80.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 100 line and base 10 rods on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: label the 10s on a 0 to 100 line and read an arrow on a 10. Leave the lines that do not start at 0 (★★) and Badr (★★★) until 0 to 100 is secure.</p>""",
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
        tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "hundred", "end": 100, "multiples": 10, "hide": [40]}],
        point="Count in 10s: each step is 1 more ten.", say="“10, 20, 30 ...”", ell="Choral count in 10s with fingers.", tier2="Lay base 10 rods: 1 rod for each 10.",
        watch="Writing 31. Response: “Each step is 10, not 1.”", stuck="Gate: if counting in 10s is shaky, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we find 10 more than 60.", steps=["Show 6 tens.", "Add 1 more ten.", "Say: “10 more than 60 is 70.”"],
        tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numbertrack", "from": 60, "to": 70, "marker": 60, "hide": [70]}],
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
    _gd(intro="In this problem we check Laith. Read the start and the end.",
        steps=["Read the start: 40. Read the end: 100.", "Count on in 10s: 50, 60, 70.", "The arrow is on 70.", "Circle False."],
        tools=[tl(40, 100, marks=[{"at": 70, "show": "?"}], answer=70)],
        point="The middle depends on the start and the end; 50 is only the middle of 0 to 100.", say="“Does this line start at 0?”", student="“False. The arrow is on 70.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Label every mark first.",
        watch="Agreeing with Laith. Response: “Read the start. Count on from 40.”"),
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
    _gd(intro="In this problem we check Lulwa. Find the end.",
        steps=["Read 30, 40, 50.", "Count on in 10s: 60, 70, 80.", "The end is 80.", "Circle False."],
        tools=[tl(30, 80, labels=[30, 40, 50])],
        point="★★★ Each interval is still 10: 50, 60, 70, 80, so this line ends at 80, not 100.", ell="Frame: “False. It ends at ___.”", tier2="Label every mark.",
        tell="“Count the marks to the end.”", watch="Circling True. Response: “Count on to the last mark.”", reveals="Does not assume 0 to 100. Skip if overloaded."),
    _gd(intro="In this problem we check Badr. The line ends at 60.",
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

from defs._yb15 import poly as _poly  # noqa: E402
# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">7 + 3 =</p>', a="10", slide="7 + 3 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the tens and ones.<div class="vis">{svg.base10(5, 2)}</div><p class="frame">{BOX} tens</p><p class="frame">{BOX} ones</p>', a="5 tens 2 ones (52)",
         slide="Count the tens and ones. ___ tens ___ ones", strand="Place value", when="last week", calc=False),
    dict(q=f'Circle the shape with <b>6</b> sides.<div class="vis">{svg.side_by_side(_poly(3, r=48, fill="#f9d77e"), _poly(6, r=48, fill="#cfe3f7"), gap=60)}</div>{choices(["triangle", "hexagon"])}', a="hexagon", slide="Circle the shape with 6 sides: triangle or hexagon.",
         strand="Shape", when="last term", calc=False),
    dict(q='<p class="big">15 − 7 =</p>', a="8", slide="15 − 7 = ___", strand="Subtract", when="last month", calc=True),
]
L["warm"] = [dict(low=dict(q=w["q"], a=w["a"], slide=w["slide"]), high=dict(q=w["q"], a=w["a"], slide=w["slide"])) for w in L["warm4"]]
L["student_intro"] = "In this lesson we will label the 10s on a number line. We will read where an arrow points."


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): visual / concrete support card on every problem, warm-up guides ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _j10(lo, hi):
    """jumps of 10 from lo to hi, for the number-line tool."""
    return [[a, a + 10, "+10"] for a in range(lo, hi, 10)]


def _read10(lo, hi, n, say=None):
    k = (n - lo) // 10
    return dict(concrete=[f"Lay base 10 rods along the line: 1 rod in each interval from {lo}.", f"Touch each rod and count in 10s from {lo}.", f"Stop at the arrow: {k} rod{'s' if k != 1 else ''} after {lo} is {n}."],
                visual=[f"Write {lo} and {hi} at the ends.", "Draw a jump of 10 over each interval.", f"Write the 10s under the marks. Read the arrow: {n}."],
                say=say or f"“Each interval is worth 10. {k} jump{'s' if k != 1 else ''} of 10 from {lo} is {n}.”",
                tools=[dict(tl(lo, hi, marks=[{"at": n, "show": "?"}], answer=n), jumps=_j10(lo, n)), {"k": "hundred", "multiples": 10, "hide": [n]}])


def _fill10(lo, hi, labels, missing):
    return dict(concrete=[f"Lay base 10 rods along the line: 1 rod in each interval from {lo} to {hi}.", "Touch each rod and count on in 10s.", "Write each 10 in its box."],
                visual=["Draw a jump of 10 over each interval.", f"Write the 10s: {', '.join(map(str, missing))}.", "Check each one fits the next label."],
                say="“Each jump is 10. Each mark is 10 more than the one before.”",
                tools=[dict(tl(lo, hi, labels=labels, marks=[{"at": m, "show": "?"} for m in missing]), jumps=_j10(lo, hi)), {"k": "hundred", "multiples": 10, "hide": list(missing)}])


def _draw10(ns):
    return dict(concrete=["Lay 10 base 10 rods along a 0 to 100 line.", *[f"Count {n // 10} rods from 0 for {n}. Put a counter on that mark." for n in ns]],
                visual=["Write the 10s lightly under the marks.", f"Draw each arrow on its mark: {', '.join(map(str, ns))}."],
                say=f"“{ns[0]} is {ns[0] // 10} tens, so it is {ns[0] // 10} jumps of 10 from 0. Arrows go on marks, not in gaps.”",
                tools=[tl(0, 100, marks=list(ns)), {"k": "bundles", "tens": ns[0] // 10, "ones": 0}, {"k": "hundred", "multiples": 10, "shade": list(ns)}])


_sup(L["prereq"][0], concrete=["Lay down base 10 rods one at a time: 10, 20, 30.", "Add 1 more rod.", "Count all the rods in 10s: 40."],
     visual=["Find 10, 20, 30 on the hundred square: they go down one column.", "Read the next one down: 40."],
     say="“Each rod is 10. 1 more rod is 10 more.”", tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "hundred", "multiples": 10, "hide": [40]}])
_sup(L["prereq"][1], concrete=["Lay 6 rods: count 10, 20 ... 60.", "Add 1 more rod.", "Count again in 10s: 70."],
     visual=["Find 60 on the hundred square.", "Move down 1 row: 70."],
     say="“10 more is 1 more ten. 6 tens and 1 more ten is 7 tens.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "window": [51, 80], "shade": [60], "hide": [70]}])
_sup(L["prereq"][2], concrete=["Lay base 10 rods end to end from 0 to 50.", "Count the rods: 1, 2, 3, 4, 5.", "Each rod fills 1 interval."],
     visual=["Color each gap on the line.", "Count the colored gaps: 5."],
     say="“Count the gaps, not the marks. 6 marks make 5 gaps.”", tools=[dict(tl(0, 50), jumps=_j10(0, 50)), {"k": "bundles", "tens": 5, "ones": 0}])
_sup(L["ido"][0], concrete=["Lay 10 base 10 rods along the line from 0 to 100.", "Count the rods: 10 intervals.", "Count the rods in 10s: 10, 20 ... 100. Each rod is 10."],
     visual=["Write 0 and 100 at the ends.", "Draw a jump over each gap and count: 10 jumps.", "10 jumps reach 100, so each jump is 10."],
     say="“10 tens make 100, so each interval is worth 10.”", tools=[dict(tl(0, 100), jumps=_j10(0, 100)), {"k": "bundles", "tens": 10, "ones": 0}])
_sup(L["ido"][1], **_fill10(0, 100, [0, 10, 20, 50, 100], [30, 40, 60, 70, 80, 90]))
_sup(L["ido"][2], **_read10(0, 100, 60))
_sup(L["wedo"][0], **_fill10(20, 100, [20, 30, 60, 100], [40, 50, 70, 80, 90]))
_sup(L["wedo"][1], concrete=["Lay rods along a 0 to 100 line.", "Count 3 rods from 0: 30.", "Count on from 50: 60, 70, 80."],
     visual=["Write the 10s under the marks.", "Read each arrow: 30 and 80."],
     say="“Use the nearest label, then count on in 10s.”", tools=[dict(tl(0, 100, labels=[0, 50, 100], marks=[{"at": 30, "show": "?"}, {"at": 80, "show": "?"}]), jumps=_j10(50, 80)), {"k": "hundred", "multiples": 10, "hide": [30, 80]}])
_sup(L["wedo"][2], **_read10(40, 100, 70, say="“The start is 40, not 0. Count on in 10s from 40: 50, 60, 70.”"))
_sup(L["wedo"][3], **_draw10([40, 70]))
_sup(L["youdo"][0], **_fill10(0, 100, [0, 20, 40, 100], [10, 30, 50, 60, 70, 80, 90]))
_sup(L["youdo"][1], **_read10(0, 100, 40))
_sup(L["youdo"][2], concrete=["Lay 10 rods along a 0 to 100 line.", "Start at 100. Take away 1 rod.", "Count back 1 ten: 90."],
     visual=["Write 100 at the end.", "Draw 1 jump back of 10 to the arrow: 90."],
     say="“The arrow is 1 interval before 100. 1 ten less than 100 is 90.”",
     tools=[dict(tl(0, 100, marks=[{"at": 90, "show": "?"}], answer=90), jumps=[[100, 90, "−10"]]), {"k": "hundred", "multiples": 10, "hide": [90]}])
_sup(L["youdo"][3], **_fill10(30, 90, [30, 90], [40, 50, 60, 70, 80]))
_sup(L["youdo"][4], **_read10(10, 70, 50, say="“The start is 10. Count on in 10s: 20, 30, 40, 50.”"))
_sup(L["youdo"][5], **_draw10([20, 50, 90]))
_sup(L["youdo"][6], concrete=["Lay rods along the line from 30: 1 rod in each interval.", "Count in 10s as you touch: 40, 50, 60, 70, 80.", "There is no more line: the end is 80."],
     visual=["Write the 10s under the marks: 60, 70, 80.", "Read the last mark: 80, not 100."],
     say="“Each interval is still 10. Count to the last mark.”",
     tools=[dict(tl(30, 80, labels=[30, 40, 50], marks=[{"at": 80, "show": "?"}], answer=80), jumps=_j10(30, 80)), {"k": "hundred", "multiples": 10, "window": [21, 90], "hide": [80]}])
_sup(L["youdo"][7], **_read10(0, 60, 30, say="“The end is 60, not 100. The middle of 0 to 60 is 30.”"))
_sup(L["exit"][0], **_read10(0, 100, 70))
_sup(L["exit"][1], **_read10(20, 100, 60, say="“The start is 20. Count on in 10s: 30, 40, 50, 60.”"))

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 3.", steps=["Show 7 on a ten frame.", "Add 3 more.", "The frame is full: 10."],
        point="7 and 3 is a bond to 10: the ten frame fills up.", ell="Frame: “7 + 3 = ___.”", tier2="Use a ten frame and counters.",
        watch="Answer 9 or 11. Response: “Is the frame full? A full frame is 10.”",
        tools=[{"k": "tenframe", "count": 7}],
        support=dict(concrete=["Put 7 red counters on a ten frame.", "Add 3 yellow counters.", "Count the empty squares: 0. It is 10."],
                     visual=["Draw a number line 0 to 10.", "Start at 7. Jump 3 ones: 8, 9, 10."],
                     say="“7 and 3 make 10.”", tools=[{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"]]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20, 30, 40, 50.", "Count the cubes: 1, 2.", "Write 5 tens 2 ones."],
        point="A rod is 1 ten. A cube is 1 one. 5 tens and 2 ones is 52.", ell="Frame: “___ tens ___ ones.”", tier2="Lay real rods and cubes on the picture.",
        watch="Writing 7 (counted all the pieces). Response: “Is a rod 1 or 10?”",
        tools=[{"k": "bundles", "tens": 5, "ones": 2}],
        support=dict(concrete=["Lay 5 rods and 2 cubes.", "Touch each rod: 10, 20, 30, 40, 50.", "Touch each cube: 51, 52."],
                     visual=["Draw 5 sticks and 2 dots.", "Write 5 under the sticks and 2 under the dots."],
                     say="“Tens first, then ones.”", tools=[{"k": "bundles", "tens": 5, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 52}])),
    _gd(intro="In this box we find the shape with 6 sides.", steps=["Point to each shape.", "Count the sides.", "Circle the hexagon."],
        point="A hexagon has 6 straight sides. A triangle has 3.", ell="Frame: “It has ___ sides.”", tier2="Trace each side with a finger and count.",
        watch="Circling triangle. Response: “Count the sides: 1, 2, 3.”",
        tools=[{"k": "shapes2d", "shapes": ["triangle", "hexagon"], "show": ["sides"]}],
        support=dict(concrete=["Give a triangle and a hexagon pattern block.", "Run a finger along each side and count.", "Hold up the one with 6."],
                     visual=["Draw a tally for each side.", "Triangle 3, hexagon 6."],
                     say="“Hexa means 6. A hexagon has 6 sides.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "hexagon"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "hexagon"]}])),
    _gd(intro="In this box we subtract 7 from 15.", steps=["Start at 15.", "Take away 5 to get to 10.", "Take away 2 more: 8."],
        point="Make 10 first: 7 is 5 and 2, so 15 − 7 = 10 − 2.", ell="Frame: “15 − 7 = ___.”", tier2="Use two ten frames and counters.",
        watch="Answer 9 or 7. Response: “Take 5 to get to 10. How many more to take?”",
        tools=[{"k": "tenframe", "count": 10, "count2": 5}],
        support=dict(concrete=["Put 15 counters on two ten frames: 10 and 5.", "Take away the 5.", "Take away 2 more from the full frame: 8 left."],
                     visual=["Draw a number line 0 to 20.", "Jump back 5 from 15 to 10, then 2 to 8."],
                     say="“Back to 10 first, then 2 more.”", tools=[{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 3], "answer": 10}],
        [{"k": "bundles", "tens": 5, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 52}, {"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}],
        [{"k": "shapes2d", "shapes": ["triangle", "hexagon"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 15, "parts": [7, "?"], "answer": 8}],
    ],
    "prereq": [
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "hundred", "end": 100, "multiples": 10, "hide": [40]}],
        [{"k": "numberline", "from": 50, "to": 80, "step": 1, "labels": "ends", "marks": [60, 70]}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "window": [51, 80], "shade": [60], "hide": [70]}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": [0, 50]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 5, "ones": 0}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 10, "ones": 0}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 10, 20, 50, 100]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 3, "ones": 0}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [{"at": 60, "show": "?"}], "answer": 60}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 6, "ones": 0}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 20, "to": 100, "step": 10, "labels": [20, 30, 60, 100]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 4, "ones": 0}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [30, 80]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 3, "ones": 0}],
        [{"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": [40, 100], "marks": [{"at": 70, "show": "?"}], "answer": 70}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 7, "ones": 0}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [40, 70]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 4, "ones": 0}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 20, 40, 100]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "hundred", "multiples": 10, "hide": [10, 30, 50, 60, 70, 80, 90]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [{"at": 40, "show": "?"}], "answer": 40}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 4, "ones": 0}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [{"at": 90, "show": "?"}], "answer": 90}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 10, "ones": 0}],
        [{"k": "numberline", "from": 30, "to": 90, "step": 10, "labels": [30, 90]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 4, "ones": 0}],
        [{"k": "numberline", "from": 10, "to": 70, "step": 10, "labels": [10, 70], "marks": [{"at": 50, "show": "?"}], "answer": 50}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 5, "ones": 0}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [20, 50, 90]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 2, "ones": 0}],
        [{"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": [30, 40, 50]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 8, "ones": 0}],
        [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": [0, 60], "marks": [{"at": 30, "show": "?"}], "answer": 30}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 3, "ones": 0}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [{"at": 70, "show": "?"}], "answer": 70}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 7, "ones": 0}],
        [{"k": "numberline", "from": 20, "to": 100, "step": 10, "labels": [20, 100], "marks": [{"at": 60, "show": "?"}], "answer": 60}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": 6, "ones": 0}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"]]}),
        ({"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 2}),
        ({"k": "patternblocks", "pieces": ["triangle", "hexagon"]}, {"k": "shapes2d", "shapes": ["triangle", "hexagon"], "show": ["sides"]}),
        ({"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "multiples": 10, "hide": [40]}),
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "window": [51, 80], "shade": [60], "hide": [70]}),
        ({"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": [0, 50], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}),
    ],
    "ido": [
        ({"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}),
        ({"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 10, 20, 50, 100], "marks": [{"at": 30, "show": "?"}, {"at": 40, "show": "?"}, {"at": 60, "show": "?"}, {"at": 70, "show": "?"}, {"at": 80, "show": "?"}, {"at": 90, "show": "?"}], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}),
        ({"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [{"at": 60, "show": "?"}], "answer": 60, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"]]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 100, "step": 10, "labels": [20, 30, 60, 100], "marks": [{"at": 40, "show": "?"}, {"at": 50, "show": "?"}, {"at": 70, "show": "?"}, {"at": 80, "show": "?"}, {"at": 90, "show": "?"}], "jumps": [[20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [{"at": 30, "show": "?"}, {"at": 80, "show": "?"}], "jumps": [[50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"]]}, {"k": "hundred", "multiples": 10, "hide": [30, 80]}),
        ({"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": [40, 100], "marks": [{"at": 70, "show": "?"}], "answer": 70, "jumps": [[40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}),
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [40, 70]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 20, 40, 100], "marks": [{"at": 10, "show": "?"}, {"at": 30, "show": "?"}, {"at": 50, "show": "?"}, {"at": 60, "show": "?"}, {"at": 70, "show": "?"}, {"at": 80, "show": "?"}, {"at": 90, "show": "?"}], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]]}, {"k": "hundred", "multiples": 10, "hide": [10, 30, 50, 60, 70, 80, 90]}),
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [{"at": 40, "show": "?"}], "answer": 40, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [{"at": 90, "show": "?"}], "answer": 90, "jumps": [[100, 90, "−10"]]}, {"k": "hundred", "multiples": 10, "hide": [90]}),
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 90, "step": 10, "labels": [30, 90], "marks": [{"at": 40, "show": "?"}, {"at": 50, "show": "?"}, {"at": 60, "show": "?"}, {"at": 70, "show": "?"}, {"at": 80, "show": "?"}], "jumps": [[30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"]]}),
        ({"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 70, "step": 10, "labels": [10, 70], "marks": [{"at": 50, "show": "?"}], "answer": 50, "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}),
        ({"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [20, 50, 90]}),
        ({"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": [30, 40, 50], "marks": [{"at": 80, "show": "?"}], "answer": 80, "jumps": [[30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"]]}, {"k": "hundred", "multiples": 10, "window": [21, 90], "hide": [80]}),
        ({"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": [0, 60], "marks": [{"at": 30, "show": "?"}], "answer": 30, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}),
    ],
    "exit": [
        ({"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [{"at": 70, "show": "?"}], "answer": 70, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}),
        ({"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 100, "step": 10, "labels": [20, 100], "marks": [{"at": 60, "show": "?"}], "answer": 60, "jumps": [[20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"]]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 tens ___ ones.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 5, 2 and 52 (or holds up the cards): 5 tens 2 ones (52)', tool={'k': 'bundles', 'tens': 5, 'ones': 2}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['triangle', 'hexagon'], answer='hexagon', correct_when='Points to or taps hexagon: hexagon', tool={'k': 'shapes2d', 'shapes': ['triangle', 'hexagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 7 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'numberline', 'from': 50, 'to': 80, 'step': 1, 'labels': 'ends', 'marks': [60, 70]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': [0, 50]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The start is ___.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}, {'prompt': 'The end is ___.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': 'There are ___ intervals.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Each interval is worth ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 0, 100, 10 and 10 (or holds up the cards): 0, 100 · 10 intervals · 10', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}], correct_when='Says 30, 40 · 60, 70, 80, 90 (or holds up the cards): 30, 40 · 60, 70, 80, 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 10, 20, 50, 100]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[59, 60, 61], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100], 'marks': [{'at': 60, 'show': '?'}], 'answer': 60}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}], correct_when='Says 40, 50, 70, 80 and 90 (or holds up the cards): 40, 50 · 70, 80, 90', tool={'k': 'numberline', 'from': 20, 'to': 100, 'step': 10, 'labels': [20, 30, 60, 100]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The arrows show ___ and ....', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'The arrows show 30 and ___.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 30 and 80 (or holds up the cards): 30 and 80', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [30, 80]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. The line starts at 40. The arrow is on 70.', tool={'k': 'numberline', 'from': 40, 'to': 100, 'step': 10, 'labels': [40, 100], 'marks': [{'at': 70, 'show': '?'}], 'answer': 70}),
        dict(mode='build', prompt='Put counters on the number line to show 40 and 70.', correct_when='Builds it: 40: the 4th mark after 0. 70: the 7th mark after 0.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}, {'prompt': 'Show the 7th missing number.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}], correct_when='Says 10, 30 · 50, 60, 70, 80, 90 (or holds up the cards): 10, 30 · 50, 60, 70, 80, 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 20, 40, 100]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[39, 40, 41], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100], 'marks': [{'at': 40, 'show': '?'}], 'answer': 40}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[89, 90, 91], answer=90, correct_when='Points to or taps 90: 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100], 'marks': [{'at': 90, 'show': '?'}], 'answer': 90}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 40, 50, 60, 70 and 80 (or holds up the cards): 40, 50, 60, 70, 80', tool={'k': 'numberline', 'from': 30, 'to': 90, 'step': 10, 'labels': [30, 90]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[49, 50, 51], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'numberline', 'from': 10, 'to': 70, 'step': 10, 'labels': [10, 70], 'marks': [{'at': 50, 'show': '?'}], 'answer': 50}),
        dict(mode='build', prompt='Put counters on the number line to show 20, 50 and 90.', correct_when='Builds it: 20: the 2nd mark. 50: the middle mark. 90: the 9th mark.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Count on in 10s: 60, 70, 80. It ends at 80.', tool={'k': 'numberline', 'from': 30, 'to': 80, 'step': 10, 'labels': [30, 40, 50]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. The line ends at 60. The arrow is on 30.', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 10, 'labels': [0, 60], 'marks': [{'at': 30, 'show': '?'}], 'answer': 30}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[69, 70, 71], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100], 'marks': [{'at': 70, 'show': '?'}], 'answer': 70}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[50, 60], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'numberline', 'from': 20, 'to': 100, 'step': 10, 'labels': [20, 100], 'marks': [{'at': 60, 'show': '?'}], 'answer': 60}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def _arrow10(n, labels=(0, 100)):
    """an arrow on a 10 on the 0 to 100 line: its best tools, support tools and No writing way."""
    t = tl(0, 100, labels=list(labels), marks=[{"at": n, "show": "?"}], answer=n)
    return dict(best=[t, {"k": "countingstick", "step": 10, "from": 0}, {"k": "bundles", "tens": n // 10, "ones": 0}],
                tools=({"k": "base10", "a": n, "op": "show", "cols": ["T", "O"]}, dict(t, jumps=_j10(0, n))),
                nopencil=dict(mode='tap', card='number', prompt='Point to the right number.', choices=[n - 10, n, n + 10], answer=n,
                              correct_when=f'Points to or taps {n}: {n}', tool=t))


# decision 7: a partly worked We Do 1 (the I Do 3 type): the 10s from 0 to 60 are labeled; students count on to the arrow
add_problem(L, "wedo", dict(prompt="Write the number the arrow points to.", svg=NL(0, 100, labels=[0, 10, 20, 30, 40, 50, 60, 100], arrows=[(80, None)]),
                            work=eq("The arrow is pointing to {B}."), a="80",
                            notes="Partly worked: the 10s from 0 to 60 are labeled. Students count on in 10s (70, 80) and write 80."),
            dict(intro="In this problem we finish the last step.", point="The 10s from 0 to 60 are done. Each interval is worth 10. Count on from 60: 70, 80.",
                 steps=["Read the labels together: 0, 10, 20 ... 60.", "Each interval is worth 10.", "Count on from 60, a finger on each mark: 70, 80.", "Students write 80."],
                 say="“The 10s to 60 are done. Count on in 10s from 60. What is the arrow pointing to?”", student="“The arrow is pointing to 80.”",
                 ell="Frame: “The arrow is pointing to ___.”", tier2="Lay a rod under each interval from 60.",
                 watch="Writing 62 (counted in 1s). Response: “Each interval is worth 10. 60, then 70.”",
                 stuck="Reteach the prerequisite: count in 10s from any 10. Lay rods: 60, 70, 80.",
                 tools=[tl(0, 100, labels=[0, 10, 20, 30, 40, 50, 60, 100], marks=[{"at": 80, "show": "?"}], answer=80)]),
            _read10(0, 100, 80, say="“The 10s to 60 are done. Count on in 10s: 70, 80.”"), at=0, **_arrow10(80, (0, 10, 20, 30, 40, 50, 60, 100)))
# decision 7: 3 ★ "Fill in the number line." in a row (the I Do 2 type: the 0 to 100 line and 2 new ones); the arrows follow
for _lab, _at in (([0, 10, 50, 100], 1), ([0, 30, 60, 100], 2)):
    _miss = [m for m in range(10, 100, 10) if m not in _lab]
    add_problem(L, "youdo", dict(stars=1, prompt="Fill in the number line.", svg=NL(0, 100, labels=_lab, boxes=_miss), a=", ".join(map(str, _miss))),
                dict(intro="In this problem we fill in the 10s from 0 to 100.", point="★ Each interval is worth 10, so each mark is 10 more than the one before.",
                     steps=["Read the labels.", "Count on in 10s.", "Write each 10 in its box.", "Check against the next label."],
                     tell="“Check your 10s fit the labels.”", ell="Choral count in 10s first.", tier2="Put rods under the line.",
                     watch="Writing 21 for 30. Response: “Count in 10s.”", stuck="Reteach the prerequisite: count in 10s to 100. Lay base 10 rods one at a time: 10, 20, 30.",
                     tools=[tl(0, 100, labels=_lab)]),
                _fill10(0, 100, _lab, _miss),
                best=[tl(0, 100, labels=_lab, marks=[{"at": m, "show": "?"} for m in _miss]), {"k": "countingstick", "step": 10, "from": 0}, {"k": "hundred", "multiples": 10, "hide": _miss}],
                tools=({"k": "bundles", "tens": 10, "ones": 0}, dict(tl(0, 100, labels=_lab, marks=[{"at": m, "show": "?"} for m in _miss]), jumps=_j10(0, 100))),
                nopencil=dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.',
                              steps=[{'prompt': f'Show missing number {k + 1}.', 'choices': [m - 10, m, m + 10], 'answer': m, 'card': 'number'} for k, m in enumerate(_miss)],
                              correct_when=f'Says {", ".join(map(str, _miss))} (or holds up the cards)', tool=tl(0, 100, labels=_lab)),
                at=_at)
_T = "Reteach the prerequisite: count in 10s to 100. Lay base 10 rods one at a time: 10, 20, 30."
_S = "Reteach the prerequisite: read the start first. Count on in 10s from 20 or 40 with rods."
_G = "Reteach the prerequisite: count the gaps, not the marks. Lay 1 rod in each gap and count the rods."
_D = "Reteach the prerequisite: a number in 10s is jumps of 10 from 0. 40 is 4 tens: lay 4 rods along the line."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: 10 more is 1 more ten. Add 1 rod to 6 rods."), (None, _G)],
    "ido": [(None, _G), (None, _T), (None, _T)],
    "wedo": [(None, None), (None, _S), (None, _T), (None, _S), (None, _D)],
    "youdo": [(None, _T), (None, None), (None, None), (None, _T), (None, "Reteach the prerequisite: 10 less is 1 ten less. Take 1 rod away from 10 rods: 90."),
              (None, _S), (None, _S), (None, _D), (None, _S), (None, _S)],
    "exit": [("“Read it yourself. Count in 10s.”", _T), ("“Read it yourself. What is the start?”", _S)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Fill in the number line." problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
