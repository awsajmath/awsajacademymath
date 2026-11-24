"""G2 · Number line to 1,000.
Sources: WRM Y3 Autumn Block 1 Step 10 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Students read and place EXACT values (estimating is Step 11): read the
start point and end point, count the intervals, find what each interval is worth, label, then read or place.
Number lines are redrawn big and clean for SPED/ELL (defs/_g2_numberline.py): write-in boxes under marks, orange arrows."""
import svg
from svg import _svg
from lessons import BOX, yes_no, _gd, coins_svg
from defs._g2_numberline import nl, frame
from defs._g2_mult import groups
from defs._cc_b5 import guide, P, finish5, warm_note

H = dict(W=340, fs=28, abw=56)          # half-width lines: bigger text
WORTH = frame(f'Each interval is worth {BOX}')

# Arabic key words (wordbank.py; "start point" and "end point" are not in the word bank yet: flagged for Tim)
A = {"interval": "interval فترة (fatra)", "number line": "number line خط الأعداد (khatt al-a'dad)",
     "halfway": "halfway المنتصف (al-muntasaf)", "mark": "mark علامة ('alama)",
     "start point": "start point نقطة البداية (nuqtat al-bidaya)", "end point": "end point نقطة النهاية (nuqtat an-nihaya)",
     "count on": "count on العدّ التصاعدي (al-'add at-tasa'udi)", "hundreds": "hundreds مئة (mi'a)"}


def ar(*w):
    return " Arabic: " + ", ".join(A[x] for x in w) + "."


def says(name, words, w=330, fs=24):
    """a big, plain speech bubble: the name in bold, then the words."""
    h = 2 * fs + 34
    b = (f'<rect x="3" y="3" width="{w}" height="{h}" rx="16" fill="#fff8e1" stroke="#222" stroke-width="2.2"/>'
         f'<text x="18" y="{fs + 12}" font-family="Andika, sans-serif" font-weight="700" font-size="{fs}">{name} says:</text>'
         f'<text x="18" y="{2 * fs + 22}" font-family="Andika, sans-serif" font-size="{fs}">{words}</text>')
    return _svg(w + 6, h + 6, b)


def NLT(frm, to, step, labels="ends", marks=(), answer=None, jumps=None):
    """numberline tool set up with the problem's own numbers; marks = values shown as "?" boxes."""
    d = {"k": "numberline", "from": frm, "to": to, "step": step, "labels": labels}
    if marks: d["marks"] = [{"at": m, "show": "?"} for m in marks]
    if jumps: d["jumps"] = jumps
    if answer is not None: d["answer"] = answer
    return d


def hops(frm, to, step):
    """+step jumps from frm to to, for the numberline tool."""
    return [[v, v + step, f"+{step}"] for v in range(frm, to, step)]


def tagged(pic):
    """arrow labels (A, B) in yellow tags, not write-in cells: students write the answers in the frames below."""
    import re
    return re.sub(r'(y="4" width="[\d.]+" height="38" rx="5") fill="white"', r'\1 fill="#fff3c4"', pic)


def AB(*names):
    return frame("&nbsp;&nbsp;&nbsp;".join(f'{n} = {BOX}' for n in names))


STICK = lambda frm, to, step: {"k": "countingstick", "start": frm, "step": step}  # stick of 10 parts (TOOLS_CATALOGUE)

L = dict(
    id="G2_Number_line_to_1000", warm_h=30, check_h=48,
    tools=["numberline", "countingstick", "flat", "pv100"],
    grade="Grade 2",
    title="Number line to 1,000",
    ican="I can read and write numbers on a number line to 1,000.",
    ccss="2.MD.B.6, 2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 10",
    prereq=[
        dict(q=f'Count in 100s.<p class="big">300, 400, {BOX}</p>', a="500", slide="Count in 100s: 300, 400, ___"),
        dict(q=f'Count in 10s. Write the missing number.<div class="vis">{nl(0, 50, 5, labels=[0, 10, 20, 40, 50], boxes=[30], W=380, fs=30)}</div>',
             a="30", slide="Count in 10s on the number line from 0 to 50. Write the missing number."),
        dict(q=f'Count in 50s.<p class="big">50, 100, {BOX}</p>', a="150", slide="Count in 50s: 50, 100, ___"),
    ],
    intro=dict(
        vocab=[("start point", "the number at the start"), ("end point", "the number at the end"), ("interval", "the gap between two marks")],
        svg=nl(0, 1000, 10, labels="all", spans=[(0, 100, "100")], dots=[0, 1000]),
        rule="Read the start point and the end point. Count the intervals. Find what each interval is worth. Then count on.",
        stem="The start point is ___. The end point is ___. There are ___ intervals. Each interval is worth ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the missing numbers.", svg=nl(0, 1000, 10, labels="ends", boxes=[100, 200, 300, 400, 500, 600, 700, 800, 900], fs=28),
             work=WORTH, a="100, 200, 300, 400, 500, 600, 700, 800, 900 · each interval is worth 100"),
        dict(prompt="Write the number at the arrow.", svg=tagged(nl(0, 1000, 10, labels=[0, 600, 1000], arrows=[(650, "A")], **H)),
             work=AB("A"), a="A is 650 (halfway between 600 and 700; half of 100 is 50)"),
        dict(prompt="Write the numbers at the arrows.", svg=tagged(nl(100, 600, 10, labels="ends", arrows=[(150, "A"), (450, "B")], **H)),
             work=AB("A", "B"), a="A is 150 · B is 450 (each interval is worth 50)"),
    ],
    wedo=[
        dict(prompt="Write the numbers at the arrows.", svg=tagged(nl(400, 500, 5, labels="ends", arrows=[(440, "A"), (480, "B")], **H)),
             work=AB("A", "B"), a="A is 440 · B is 480 (each interval is worth 20)"),
        dict(prompt="Write the numbers at the arrows.", svg=tagged(nl(300, 400, 10, labels=[300, 350, 400], arrows=[(320, "A"), (370, "B")], **H)),
             work=AB("A", "B"), a="A is 320 · B is 370 (each interval is worth 10)"),
        dict(prompt="Is Tiny correct? Circle Yes or No.", svg=svg.stack(says("Tiny", "The arrow is at 50."), nl(100, 200, 10, labels="ends", arrows=[(150, "")], **H), gap=10),
             work=yes_no() + frame(f'It is at {BOX}'), a="No. The line starts at 100. Each interval is worth 10. The arrow is at 150."),
        dict(prompt="Draw an arrow to 760.", svg=nl(700, 800, 10, labels="ends", draw=True, room=36, **H),
             work=WORTH, a="Each interval is worth 10. The arrow goes on the 6th mark: 710, 720, ... 760."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the missing numbers.", svg=nl(200, 1000, 8, labels=[200, 500, 800, 1000], boxes=[300, 400, 600, 700, 900], fs=28),
             work="", a="300, 400, 600, 700, 900"),
        dict(stars=1, prompt="Write the numbers at the arrows.", svg=tagged(nl(0, 1000, 10, labels=[0, 500, 1000], arrows=[(200, "A"), (900, "B")], **H)),
             work=AB("A", "B"), a="A is 200 · B is 900"),
        dict(stars=1, prompt="Write the numbers at the arrows.", svg=tagged(nl(200, 300, 10, labels=[200, 230, 280, 300], arrows=[(210, "A"), (260, "B")], **H)),
             work=AB("A", "B"), a="A is 210 · B is 260"),
        dict(stars=2, prompt="Write the numbers at the arrows.", svg=tagged(nl(0, 1000, 5, labels=[0, 200, 1000], arrows=[(400, "A"), (800, "B")], **H)),
             work=AB("A", "B"), a="A is 400 · B is 800 (each interval is worth 200)"),
        dict(stars=2, prompt="Write the numbers at the arrows.", svg=tagged(nl(210, 220, 10, labels=[210, 215, 217, 220], arrows=[(212, "A"), (219, "B")], **H)),
             work=AB("A", "B"), a="A is 212 · B is 219 (each interval is worth 1)"),
        dict(stars=2, prompt="Draw an arrow to 480.", svg=nl(400, 600, 10, labels="ends", draw=True, room=36, **H),
             work=WORTH, a="Each interval is worth 20. The arrow goes on the 4th mark: 420, 440, 460, 480."),
        dict(stars=3, prompt="Is Tiny correct? Circle Yes or No.", svg=svg.stack(says("Tiny", "It goes up in 100s."), nl(0, 1000, 20, labels="ends", **H), gap=10),
             work=yes_no() + frame(f'It goes up in {BOX}'), a="No. There are 20 intervals. It goes up in 50s. In 100s it would end at 2,000."),
        dict(stars=3, prompt="B is 100 less than A. Write A and B.", svg=tagged(nl(600, 700, 5, labels="ends", arrows=[(620, "A")], **H)),
             work=frame(f'A is {BOX}') + frame(f'B is {BOX}'), a="A is 620 (each interval is worth 20) · B is 520"),
    ],
    exit=[
        dict(prompt="Find what each interval is worth.", svg=nl(0, 500, 5, labels="ends", **H),
             work=WORTH, a="100 (5 intervals from 0 to 500: 100, 200, 300, 400, 500)"),
        dict(prompt="Write the number at the arrow.", svg=tagged(nl(200, 400, 4, labels="ends", arrows=[(300, "A")], **H)),
             work=AB("A"), a="A is 300 (the middle mark; each interval is worth 50)"),
    ],
)

# ---------- Spaced warm-up: 4 boxes, easy to hard, never today's skill (no place value, no number lines).
L["warm4"] = [
    dict(q='<p class="big">8 + 7 =</p>', a="15", slide="8 + 7 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the money.<div class="vis">{coins_svg([25, 10, 5, 1], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="41 dirhams",
         slide="Count the money: 25 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    dict(q=f'Count the equal groups.<div class="vis">{groups(5, 4, r=9, per_row=5)}</div><p class="frame">5 × 4 = {BOX}</p>', a="20",
         slide="5 groups of 4. 5 × 4 = ___", strand="Multiply", when="last week", calc=False),
    dict(q=f'Sara has 52 stickers. Sara gives away 20. Find how many are left.<div class="vis">{svg.bar_model([20, (32, "?")], whole=52, unit=4)}</div>'
           f'<p class="frame">{BOX} stickers</p>', a="32 stickers (52 − 20 = 32)",
         slide="Sara has 52 stickers. Sara gives away 20. How many are left?", strand="Word problems", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will read number lines to 1,000. We will find what each interval is worth."

# ---------- Guide D (Y3 Aut B1 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 10 · Number line to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1PQG12_tKuZELQxkytFsyJsnlXwskdQ2y/view"
L["guide"] = guide(
    one="What each interval is worth depends on the start point, the end point and how many intervals there are: “The start point is ___. The end point is ___. There are ___ intervals. Each interval is worth ___.”",
    dnm="count the intervals (gaps), not the marks. A line is not always in 100s: check that counting on lands on the end point.",
    model="A number line: read both ends, count the gaps, find one interval, label every mark, then read or place.",
    avoid="Estimating a position (that is the next lesson): here every number is exact. Assuming every line counts in 100s.",
    strands=["add facts", "money", "multiply (4s)", "word problems"],
    checks=["Count on in 100s from 200.", "Count in 10s on a 0 to 100 line.", "Count on in 50s from 0."],
    gate="if a student cannot count on in 100s from 200 or fill a 0 to 100 line in 10s, run the TA pre-teach (0 to 50 in 5 intervals, each worth 10) before the Learn slide.",
    vocab=[("start point", "the number at the start"), ("end point", "the number at the end"), ("interval", "the gap between two marks")],
    words=["“What is the start point? What is the end point?”", "“How many intervals are there? What is each interval worth?”",
           "“What is the number line counting up in? How do you know?”", "“What number is halfway between ___ and ___?”"],
    routine="Read the ends, count the gaps, find one interval, label every mark, then read or place. Rehearse the stem: choral, partner, on your own.",
    route=["0 to 1,000 in 10 intervals: each is worth 100. Label every mark.", "Read an arrow halfway between 600 and 700: 650.",
           "100 to 600 in 10 intervals: try 100s, it ends at 1,100. So 50s."],
    ido_watch=["<b>Assumes 100s every time:</b> “Count on. Do you land on the end point?”",
               "<b>Counts the marks, not the gaps:</b> “Touch each gap, not each line.”"],
    talk="Partner A points to the start point, the end point and one interval. Partner B says the stem. Swap.",
    wedo_watch=["<b>Reads only the end point</b> (Tiny's 50): “Use both ends. The line starts at 100.”",
                "<b>“Interval” unclear (ELL):</b> point to one gap: “This gap is one interval.” Chorus."],
    stuck="Forced choice: “Is each interval worth 10 or 100?” Then count on from the start point and check the end.",
    indep="Check every student's first ★ problem within 2 minutes. Keep a 0 to 1,000 line in 100s on display.",
    skip="Protect: read the ends, count the intervals, find the value, label. Leave the 1s line (★★) and the ★★★ Tiny and A/B problems until 100s lines are secure.",
    exits=["0 to 500 in 5 intervals: each is worth 100. Shows: finds the interval from the ends and the count.",
           "200 to 400 in 4 intervals, arrow at the middle mark: 300. Shows: reads an exact value."],
    show="Show a 0 to 1,000 line with 4 intervals and an arrow on the 3rd mark. “Ron says the arrow is at 300. Is Ron correct?” (No. Each interval is worth 250, so the arrow is at 750.)",
    stems="“The start point is ___. The end point is ___.” “There are ___ intervals.” “Each interval is worth ___.”",
    support="A big 0 to 1,000 line in 100s on display, a counting stick, and hundred flats.",
)
L["warm_guide"] = warm_note(["add facts", "money", "multiply (4s)", "word problems"],
                            "Give play dirham coins for box 2, counters for box 3 and a bar model card for box 4.")
L["learn_guide"] = _gd(
    intro="In this part we learn 3 words: start point, end point, interval.",
    point="Each interval is worth the same. Read both ends and count the gaps to find it.",
    steps=["Say each word. Students repeat it.", "Point to the start point and the end point.", "Trace one interval with a finger.",
           "Say the stem: choral, partner, alone."],
    say="“The start point is 0. The end point is 1,000. There are 10 intervals. Each interval is worth 100.”",
    student="“There are ___ intervals. Each interval is worth ___.”",
    ell="Say each word. Students repeat. Point to the picture. Say “gap” with “interval”." + ar("start point", "end point", "interval"),
    tier2="Model before procedure: a counting stick from 0 to 1,000. Count the gaps, then count on in 100s.",
    watch="Pointing to a mark for “interval”. Response: “An interval is the gap between two marks.”")

finish5(L, {
    "prereq": [
        P("In this problem we count on in 100s from 300.", "Count on in 100s: the hundreds digit goes up by 1.",
          ["Read 300, 400.", "Add 100: 500.", "Write 500."],
          "“300, 400… keep going.”", "“After 400 comes ___.”",
          "Count aloud together, pointing to each number." + ar("count on", "hundreds"),
          "Lay out hundred flats one at a time and count them.",
          "Writing 410 (adding 10). Response: “Count in 100s. Add 1 flat.”",
          [NLT(0, 1000, 100, labels=[300, 400], marks=[500]), STICK(0, 1000, 100)],
          stuck="Gate: if counting in 100s is not secure, run the TA pre-teach first."),
        P("In this problem we count in 10s on a number line from 0 to 50.", "Each interval is worth 10.",
          ["Point to 0, then 10.", "Count on in 10s along the marks.", "Write 30."],
          "“Count in 10s. Touch each mark.”", "“The missing number is ___.”",
          "Point to each mark as the class counts." + ar("number line", "mark"),
          "Use a counting stick from 0 to 50.",
          "Writing 21 or 25. Response: “Count in 10s: 10, 20, 30.”",
          [NLT(0, 50, 10, labels=[0, 10, 20, 40, 50], marks=[30]), STICK(0, 50, 10)]),
        P("In this problem we count on in 50s from 50.", "Count in 50s: 2 jumps of 50 make 100.",
          ["Read 50, 100.", "Add 50: 150.", "Write 150."],
          "“50, 100… what comes next?”", "“100 and 50 more is ___.”",
          "Count in 50s together, clapping each number." + ar("count on"),
          "Show 2 halves of a hundred flat for each 100.",
          "Writing 200 (jumping 100). Response: “Count in 50s. Half of 100 each time.”",
          [NLT(0, 300, 50, labels=[0, 50, 100], marks=[150], jumps=hops(0, 150, 50)), STICK(0, 500, 50)]),
    ],
    "ido": [
        P("In this problem we complete the number line from 0 to 1,000.", "10 intervals from 0 to 1,000: each interval is worth 100.",
          ["Read the start point and the end point.", "Count the intervals: 10.", "Count on in 100s. Check you land on 1,000.",
           "Write each number in its box."],
          "“The start point is 0. The end point is 1,000. There are 10 intervals.”", "“Each interval is worth ___.”",
          "Point to each gap and say “1 interval, 2 intervals …”." + ar("start point", "end point", "interval"),
          "Use a counting stick: count the gaps first, then count on in 100s.",
          "Counting 11 marks, not 10 intervals. Response: “Touch each gap, not each line.”",
          [NLT(0, 1000, 100, labels="ends", marks=[100, 200, 300, 400, 500, 600, 700, 800, 900], jumps=hops(0, 1000, 100)), STICK(0, 1000, 100)]),
        P("In this problem we read an arrow between 600 and 700.", "The arrow is halfway between 600 and 700: half of 100 is 50, so 650.",
          ["Find the marks each side: 600 and 700.", "The arrow is halfway.", "Half of 100 is 50.", "600 + 50 = 650."],
          "“The arrow is halfway between 600 and 700. Half of 100 is 50.”", "“Halfway between 600 and 700 is ___.”",
          "Show “halfway” with two hands and one finger in the middle." + ar("halfway", "mark"),
          "Zoom in: draw 600 to 700 with a red middle mark.",
          "Writing 600 or 700 (snapping to a mark). Response: “Is the arrow on a mark? No. It is halfway.”",
          [NLT(0, 1000, 100, labels="all", marks=[650], answer=650), {"k": "flat"}]),
        P("In this problem we read two arrows on a line from 100 to 600.", "10 intervals from 100 to 600: each interval is worth 50, not 100.",
          ["Read the ends: 100 and 600.", "Count the intervals: 10.", "Try 100s: 100 … 1,100. Too far.", "Try 50s: it lands on 600.",
           "Count on to A and B."],
          "“Do we land on 600 if we count in 100s?”", "“The number line is counting up in ___.”",
          "Frame: “It is counting up in ___.” Choral, then partners." + ar("interval", "count on"),
          "Give the 50s pattern on a card: 100, 150, 200, 250 …",
          "Writing A is 200 (assumes 100s). Response: “Count on. Do you land on 600?”",
          [NLT(100, 600, 50, labels="ends", marks=[150, 450], jumps=hops(100, 600, 50)), STICK(100, 600, 50)]),
    ],
    "wedo": [
        P("In this problem we read two arrows on a line from 400 to 500.", "5 intervals from 400 to 500: each interval is worth 20.",
          ["Read the ends: 400 and 500.", "Count the intervals: 5.", "Count on in 20s to A and B."],
          "“How many intervals? What is each interval worth?”", "“There are 5 intervals. Each interval is worth ___.”",
          "Partners say the stem together, then one alone." + ar("interval"),
          "Forced choice: “Is it 10s or 20s? Count on and check.”",
          "Writing A is 420 (assumes 10s). Response: “Count on in 10s. Do you land on 500?”",
          [NLT(400, 500, 20, labels="ends", marks=[440, 480], jumps=hops(400, 500, 20)), STICK(400, 500, 20)]),
        P("In this problem we read two arrows on a line from 300 to 400.", "10 intervals from 300 to 400: each interval is worth 10.",
          ["Find what each interval is worth: 10.", "Count on from 300 to the first arrow.", "Count back from 400 to the second arrow."],
          "“Start at 300. Count in 10s to the arrow.”", "“A is ___. B is ___.”",
          "Point and count aloud: “310, 320.”" + ar("mark", "count on"),
          "Write 310, 320 … lightly under the marks first.",
          "Writing 302 or 400. Response: “Each interval is worth 10, not 1.”",
          [NLT(300, 400, 10, labels=[300, 350, 400], marks=[320, 370]), STICK(300, 400, 10)]),
        P("In this problem we check what Tiny says.", "Use both ends: the line starts at 100, so the arrow is at 150.",
          ["Read the start point: 100.", "Each interval is worth 10.", "Count on 5 intervals: 150.", "Circle No. Write 150."],
          "“Where does the line start? Is Tiny correct?”", "“Tiny is not correct. The arrow is at ___.”",
          "Frame: “Tiny is not correct because ___.”" + ar("start point"),
          "Cover the 200 and count on from 100 in 10s.",
          "Agreeing with 50 (counting from 0). Response: “Read the start point. It is 100, not 0.”",
          [NLT(100, 200, 10, labels="ends", marks=[150], answer=150, jumps=hops(100, 150, 10)), STICK(100, 200, 10)]),
        P("In this problem we draw an arrow to 760.", "Label the marks first, then place the number exactly.",
          ["Read the ends: 700 and 800.", "Each interval is worth 10.", "Count on 710, 720 … 760.", "Draw the arrow on that mark."],
          "“Label first. Then draw the arrow.”", "“760 is on the ___ mark.”",
          "Gesture drawing an arrow down to the line." + ar("mark", "number line"),
          "Write the tens under the marks lightly first.",
          "Arrow at the 7th or 5th mark (off by one). Response: “Count the gaps from 700: 1, 2, 3, 4, 5, 6.”",
          [NLT(700, 800, 10, labels="ends", jumps=hops(700, 760, 10)), STICK(700, 800, 10)]),
    ],
    "youdo": [
        P("In this problem we complete the number line from 200 to 1,000.", "★ Each interval is worth 100.",
          ["Read the labels: 200, 500, 800, 1,000.", "Count on in 100s.", "Write the missing numbers."],
          "“What comes after 200?”", "“Each interval is worth ___.”",
          "Frame: “After ___ comes ___.”" + ar("interval"),
          "Count hundred flats along the line.",
          "Writing 250 (halving). Response: “Count on in 100s. Check 500.”",
          [NLT(200, 1000, 100, labels=[200, 500, 800, 1000], marks=[300, 400, 600, 700, 900]), STICK(200, 1000, 100)],
          tell="“Use the labels to check: you must land on 500 and 800.”"),
        P("In this problem we read two arrows on a line from 0 to 1,000.", "★ 10 intervals: each is worth 100.",
          ["Count the intervals: 10.", "Each interval is worth 100.", "Count on to each arrow."],
          "“Count in 100s to the arrow.”", "“A is ___. B is ___.”",
          "Point and count aloud in 100s." + ar("hundreds"),
          "Write 100, 200 … lightly under the marks.",
          "Writing 2 or 9 (counting marks in 1s). Response: “Each interval is worth 100.”",
          [NLT(0, 1000, 100, labels=[0, 500, 1000], marks=[200, 900]), STICK(0, 1000, 100)],
          tell="“Look at 500 in the middle. It helps you check.”"),
        P("In this problem we read two arrows on a line from 200 to 300.", "★ 10 intervals from 200 to 300: each is worth 10.",
          ["Read the ends: 200 and 300.", "Each interval is worth 10.", "Count on in 10s to A and B."],
          "“Is it 10s or 100s? Count and check.”", "“Each interval is worth ___.”",
          "Frame: “It counts up in ___.”" + ar("interval", "count on"),
          "Use a counting stick from 200 to 300.",
          "Writing A is 300 (assumes 100s). Response: “Look at 230. The line counts in 10s.”",
          [NLT(200, 300, 10, labels=[200, 230, 280, 300], marks=[210, 260]), STICK(200, 300, 10)],
          tell="“Look at 230 and 280. They tell you the jumps.”"),
        P("In this problem we read two arrows on a line from 0 to 1,000.", "★★ 5 intervals from 0 to 1,000: each is worth 200.",
          ["Count the intervals: 5.", "Use the label 200.", "Count on in 200s to A and B."],
          "“The first mark is 200. What is the next?”", "“Each interval is worth ___.”",
          "Frame: “200 more than 200 is ___.”" + ar("interval"),
          "Lay 2 hundred flats in each interval.",
          "Writing A is 200, B is 400 (counting in 100s). Response: “Count on. You must land on 1,000.”",
          [NLT(0, 1000, 200, labels=[0, 200, 1000], marks=[400, 800], jumps=hops(0, 1000, 200))],
          tell="“Count the intervals first. Check you land on 1,000.”"),
        P("In this problem we read two arrows on a line from 210 to 220.", "★★ 10 intervals from 210 to 220: each is worth 1.",
          ["Read the ends: 210 and 220.", "Each interval is worth 1.", "Count on in 1s to A and B."],
          "“210, 211, 212… keep going.”", "“Each interval is worth ___.”",
          "Point to each mark as you count in 1s." + ar("count on", "mark"),
          "Write 211 under the first mark for them.",
          "Writing A is 230 (assumes 10s). Response: “Look at 215 and 217. The jumps are 1.”",
          [NLT(210, 220, 1, labels=[210, 215, 217, 220], marks=[212, 219])],
          tell="“Look out: this line counts in 1s.”"),
        P("In this problem we draw an arrow to 480.", "★★ 10 intervals from 400 to 600: each is worth 20.",
          ["Read the ends: 400 and 600.", "Each interval is worth 20.", "Count on 420, 440, 460, 480.", "Draw the arrow on that mark."],
          "“Find what each interval is worth first.”", "“480 is on the ___ mark.”",
          "Gesture drawing an arrow." + ar("interval", "mark"),
          "Write 420, 440 … under the marks first.",
          "Arrow at the 8th mark (assumes 10s). Response: “Count in 10s. Do you land on 600?”",
          [NLT(400, 600, 20, labels="ends", jumps=hops(400, 480, 20)), STICK(400, 600, 20)],
          tell="“Label the marks first. Then draw the arrow.”"),
        P("In this problem we check what Tiny says.", "★★★ 20 intervals to 1,000: it goes up in 50s, not 100s.",
          ["Count the intervals: 20.", "Count in 100s: 20 jumps reach 2,000.", "Count in 50s: 20 jumps reach 1,000.", "Circle No. Write 50."],
          "“If it went up in 100s, where would it end?”", "“Tiny is not correct. It goes up in ___s.”",
          "Frame: “It goes up in ___s.”" + ar("interval", "end point"),
          "Count the intervals with a pencil, marking each one.",
          "Agreeing with Tiny (the end is 1,000). Response: “Count the gaps. 20 jumps of 100 is 2,000.”",
          [NLT(0, 1000, 50, labels="ends", jumps=hops(0, 1000, 50))],
          tell="“Count the intervals before you decide.”", reveals="Reasoning about the interval. Skip if overloaded."),
        P("In this problem we find A, then B.", "★★★ A is 620. B is 100 less: 520.",
          ["Each interval is worth 20.", "Count on to A: 620.", "100 less than 620 is 520.", "Write A and B."],
          "“What is each interval worth? Then what is 100 less?”", "“A is ___. B is ___.”",
          "Pre-teach “100 less” with hundred flats." + ar("interval"),
          "Write 620 for them; they find 100 less with flats.",
          "B as 610 (10 less) or A as 610 (10s). Response: “100 less: the hundreds digit goes down by 1.”",
          [NLT(600, 700, 20, labels="ends", marks=[620], jumps=hops(600, 620, 20)), {"k": "pvchart", "digits": 620}],
          tell="“Find A first. Then take away 100.”", reveals="Reads an exact value, then uses place value. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we find what each interval is worth.", "5 intervals from 0 to 500: each is worth 100.",
          ["Count the intervals: 5.", "Count on in 100s to 500."],
          "“How many intervals? Do you land on 500?”", "“Each interval is worth ___.”",
          "Read the problem aloud once." + ar("interval"),
          "Allow a counting stick.",
          "Writing 5 (the number of intervals). Response: “5 intervals. What is each one worth?”",
          [NLT(0, 500, 100, labels="ends", jumps=hops(0, 500, 100))],
          reveals="Finds the interval from the ends and the count."),
        P("In this problem we read the arrow on a line from 200 to 400.", "4 intervals: each is worth 50, so the middle mark is 300.",
          ["Count the intervals: 4.", "Each interval is worth 50.", "Count on 250, 300."],
          "“What is each interval worth?”", "“A is ___.”",
          "Point to the middle mark: “halfway”." + ar("halfway"),
          "Forced choice: “Is it 250 or 300?”",
          "Writing 400 or 220. Response: “Start at 200. Each interval is worth 50.”",
          [NLT(200, 400, 50, labels="ends", marks=[300], answer=300)],
          reveals="Reads an exact value at the middle mark. Students who write 220 need the TA worksheet tomorrow."),
    ],
})
