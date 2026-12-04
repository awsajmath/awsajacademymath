"""Kindergarten · Make arrays.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 6 teaching slides, worksheet, TA pre-teach,
answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: counter arrays with
the rows or the columns looped, object arrays (apples, sweets, stars), and empty boxes to draw an array in."""
import svg
from lessons import SBOX, BOX, choices, _gd
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, fr, frs
from defs._w10_g2g3 import arr as uarr
from defs._yb26 import finish, W, arr, objarr, blankbox, RED, BLUE, YEL

A = lambda r, c: {"k": "array", "rows": r, "cols": c}
CT = lambda n, r: {"k": "counters", "n": n, "rows": r}

L = dict(
    id="K_Make_arrays", warm_h=30, check_h=46,
    tools=["array", "counters", "equalgroups", "grid"],
    grade="Kindergarten",
    title="Make arrays",
    ican="I can make an array in equal rows and columns.",
    ccss="K.CC.B.5, 2.OA.C.4",
    wrm="WRM Year 1 · Summer Block 1 · Step 6",
    warm_domains=["Number", "Shape", "Compare", "Count in 10s"],
    warm=[],
    prereq=[
        dict(q=f'2, 4, 6. What comes next? Circle it.{choices([7, 8])}', a="8",
             slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=f'5, 10, 15. What comes next? Circle it.{choices([16, 20])}', a="20", slide="Count in 5s: 5, 10, 15, ___"),
        dict(q=f'How many?<div class="vis">{arr(2, 3, r=12, gap=32)}</div><p class="big">{SBOX}</p>', a="6", slide="How many counters?"),
    ],
    intro=dict(
        vocab=[("row", "goes across ↔"), ("column", "goes down ↕"), ("array", "equal rows and equal columns")],
        svg=svg.side_by_side(arr(2, 5, r=16, gap=42, ring="rows"), arr(2, 5, r=16, gap=42, ring="cols", color=BLUE), gap=50),
        rule="An array has equal rows and equal columns. 2 rows of 5. 5 columns of 2. 10 altogether.",
        stem="There are ___ rows of ___. There are ___ altogether.",
    ),
    ido=[
        dict(wide=True, prompt="Circle the rows. Complete the sentences.", svg=objarr(3, 5, "star", s=44, gap=12),
             work=frs("There are {B} rows of {B}.", "There are {B} altogether."), a="3 rows of 5. 15 altogether.",
             notes="DO: Loop each row with your finger, left to right. SAY: 'A row goes across. 1 row, 2 rows, 3 rows. Each row has 5.' Count in 5s: 5, 10, 15. 'There are 3 rows of 5. There are 15 altogether.'"),
        dict(wide=True, prompt="Circle the columns. Complete the sentences.", svg=arr(3, 5, r=15, gap=40, color=BLUE),
             work=frs("There are {B} columns of {B}.", "There are {B} altogether."), a="5 columns of 3. 15 altogether.",
             notes="DO: Loop each column, top to bottom. SAY: 'A column goes down. Each column has 3.' Count 3, 6, 9, 12, 15 or count in 1s. 'There are 5 columns of 3. There are 15 altogether.' ASK: 'Same counters as before?'"),
    ],
    wedo=[
        dict(prompt="Circle each column of apples.", svg=objarr(3, 4, "apple", s=40, gap=12), work=fr("{B} columns"), a="4 columns (of 3)",
             notes="Partner A loops a column with a finger, B counts it. ASK: 'Does each column have the same number?' (3)."),
        dict(prompt="Is it an array?", svg=uarr(2, 5, r=13, gap=34, counts=[5, 4]), work=choices(["Yes", "No"]), a="No. The rows are not equal (5 and 4).",
             notes="ASK: 'Count the top row. Count the bottom row. Are the rows equal?' (No: 5 and 4.) 'An array has equal rows.'"),
        dict(prompt="2 birds in each tree. 5 trees. Draw the array.", svg=blankbox(300, 150), work=fr("{B} altogether"), a="5 rows of 2 (or 2 rows of 5). 10 altogether.",
             notes="SAY: 'Each tree is a row. Draw 2 birds in each row.' Draw 5 rows of 2 dots. Count in 2s: 2, 4, 6, 8, 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle each row of candies.", svg=objarr(3, 4, "sweet", s=44, gap=10), work=fr("{B} rows"), a="3 rows (of 4)"),
        dict(stars=1, prompt="How many counters?", svg=arr(2, 5, r=14, gap=38), work=fr("{B} rows of {B}") + fr("{B} altogether"), a="2 rows of 5. 10 altogether."),
        dict(stars=2, prompt="Circle the array.", svg=svg.side_by_side(uarr(3, 3, r=12, gap=32, color=BLUE, counts=[3, 2, 3]), arr(3, 3, r=12, gap=32, color=BLUE), gap=40),
             work=choices(["left", "right"]), a="right (3 equal rows of 3)"),
        dict(stars=2, prompt="Complete. Count in 10s.", svg=arr(4, 10, r=8, gap=22), work=fr("{B} rows of 10") + fr("{B} altogether"), a="4 rows of 10. 40 altogether."),
        dict(stars=2, prompt="How many columns?", svg=objarr(2, 6, "cake", s=40, gap=10), work=fr("{B} columns of {B}"), a="6 columns of 2"),
        dict(stars=3, prompt="Draw an array. 3 rows of 2.", svg=blankbox(300, 150), work=fr("{B} altogether"), a="3 rows of 2 dots. 6 altogether."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentences.", svg=arr(2, 4, r=16, gap=44, color=RED),
             work=frs("There are {B} rows of {B}.", "There are {B} altogether."), a="2 rows of 4. 8 altogether."),
    ],
)

# ---------- Guide D (Y1 Sum B1 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 6 · Make arrays"
L["guide_url"] = "https://drive.google.com/file/d/1VT1PJXt_sK-xVtunWd7iiFJoiY7WxlU3/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>An array puts objects in equal rows and equal columns, so they are easy to count: “There are ___ rows of ___. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> a row goes across, a column goes down. Every row has the same number. If the rows are not equal, it is not an array.</div>
<h4>Key model</h4><p>Counters in rows and columns. Loop each row (or column) with a finger, then count.</p>
<h4>Avoid</h4><p>The × sign (later). Long counting in 1s when 2s, 5s or 10s work.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 2s: 2, 4, 6, 8.</li><li>Count in 5s: 5, 10, 15, 20.</li><li>Count a small set: 6.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 2s or 5s is shaky, run the instructional assistant pre-teach: make 2 rows of 5 counters and count them in 5s.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>row</b> = goes across ↔ (sweep a hand across)</li><li><b>column</b> = goes down ↕ (sweep a hand down)</li><li><b>array</b> = equal rows and equal columns</li></ul>
<h4>Teacher words</h4><ul><li>“Which counters are easier to count?”</li><li>“How many rows? How many in each row?”</li><li>“Are all the rows the same?”</li></ul>
<h4>Routine</h4><p>See it, loop it, count it, say it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Scattered counters, then the same counters in rows: easier to count.</li><li>Loop the rows: 3 rows of 5.</li><li>Loop the columns: 5 columns of 3.</li><li>Count altogether in 5s or 1s.</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes rows and columns:</b> “Across is a row. Down is a column.” Sweep the hand.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A loops a row or a column with a finger, B counts it. Swap.</p>
<h4>Watch for</h4><ul><li><b>Says yes to unequal rows:</b> “Count each row. Are they the same?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: circle rows and columns, then count altogether. Leave the 4 rows of 10 and drawing your own until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes)</h4><ul><li>2 rows of 4. 8 altogether. Shows: reads an array in rows.</li></ul>
<h4>Show call</h4><p>Show 2 rows of 3 and 2 rows of 4 counters. “Is this an array? How do you know?” (No: the rows are not equal.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ rows of ___.” “There are ___ columns of ___.” “There are ___ altogether.”</p><h4>Support</h4><p>Counters and an empty array mat (grid) on the tables.</p>""",
}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 2s.", steps=["Say 2, 4, 6.", "Count on 2 more: 7, 8.", "Circle 8."], tools=[{"k": "numbertrack", "from": 1, "to": 10, "hide": [8]}],
        point="Count in 2s: each step is 2 more.", say="“2, 4, 6, what comes next?”", ell="Whisper the odd numbers, say the even ones loud.",
        tier2="Pairs of socks or cubes: count each pair.", watch="Circling 7. Response: “2 more than 6.”",
        stuck="Gate: if counting in 2s or 5s is shaky, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we count in 5s.", steps=["Say 5, 10, 15.", "5 more: 20.", "Circle 20."], tools=[{"k": "hundred", "end": 100, "multiples": 5}],
        point="Count in 5s: each step is 5 more.", say="“5, 10, 15, what comes next?”", ell="Show a hand of 5 for each step.", tier2="Count hands: 1 hand is 5.",
        watch="Circling 16. Response: “5 more, not 1 more.”"),
    _gd(intro="In this problem we count the counters.", steps=["Touch each counter.", "Count: 6.", "Write 6."], tools=[CT(6, 3)],
        point="Count a small set in rows.", say="“Touch each one once.”", ell="Frame: “There are ___.”", tier2="Count row by row.",
        watch="Counting one twice. Response: “Go along the row, then the next row.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: row, column and array.", point="Equal rows and equal columns make objects easy to count.",
                       ell="Pre-teach row (sweep across), column (sweep down), array. Students copy the gesture.",
                       student="“There are ___ rows of ___. There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: scatter 10 counters, then move them into 2 rows of 5 and count again.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we loop the rows of stars.", steps=["Loop each row: across.", "Count the rows: 3.", "Count 1 row: 5.", "Count in 5s: 5, 10, 15."],
        tools=[A(3, 5)], point="Rows go across; each row has the same number.", say="“A row goes across. Each row has 5.”",
        student="“There are 3 rows of 5. There are 15 altogether.”", ell="Sweep a hand across each row as you say “row”.",
        tier2="Build 3 rows of 5 counters on a mat.", watch="Saying 5 rows. Response: “Rows go across. Loop them.”"),
    _gd(intro="In this problem we loop the columns.", steps=["Loop each column: down.", "Count the columns: 5.", "Count 1 column: 3.", "Count all: 15."],
        tools=[A(3, 5)], point="Columns go down. The same array: 5 columns of 3 is also 15.", say="“A column goes down. Each column has 3.”",
        student="“There are 5 columns of 3. There are 15 altogether.”", ell="Sweep a hand down each column.",
        tier2="Lay a pencil down each column.", watch="Counting rows again. Response: “Down, not across.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we loop each column of apples.", steps=["Loop a column: top to bottom.", "Count the columns: 4.", "Each column has 3."],
        tools=[A(3, 4)], point="Columns go down.", say="“Loop a column. How many apples in it?”", student="“There are 4 columns of 3.”",
        ell="Partners: A loops, B says “column”.", tier2="Put a straw down each column.", watch="Writing 3. Response: “3 rows. How many columns?”"),
    _gd(intro="In this problem we decide if it is an array.", steps=["Count the top row: 5.", "Count the bottom row: 4.", "Not equal: No."],
        tools=[CT(9, 5)], point="An array needs equal rows.", say="“Are the rows equal?”", student="“It is not an array. The rows are not equal.”",
        ell="Teach “equal”: the same. Hands level.", tier2="Line up 2 rows of cubes side by side.", watch="Circling Yes. Response: “Count each row.”"),
    _gd(intro="In this problem we draw an array for the birds.", steps=["Each tree is a row.", "Draw 2 dots in each row.", "Draw 5 rows.", "Count in 2s: 10."],
        tools=[A(5, 2), {"k": "equalgroups", "groups": 5, "each": 2, "item": "birds"}], point="A story can make an array: 5 rows of 2.",
        say="“2 birds in each tree. 5 trees.”", student="“There are 5 rows of 2. There are 10 altogether.”", ell="Act it out: 2 fingers for each tree.",
        tier2="Give 10 counters to place first, then draw.", watch="Drawing 2 rows of 2. Response: “How many trees?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we loop each row of candies.", steps=["Loop a row: across.", "Count the rows: 3."], tools=[A(3, 4)],
        point="★ Rows go across.", ell="Frame: “There are ___ rows.”", tier2="Lay a straw across each row.",
        tell="“Rows go across, like a line of children.”", watch="Writing 4 (the columns). Response: “Across, not down.”"),
    _gd(intro="In this problem we count the rows and the counters.", steps=["Count the rows: 2.", "Count 1 row: 5.", "Count in 5s: 5, 10."], tools=[A(2, 5)],
        point="★ Rows, then altogether.", ell="Frame: “2 rows of 5.”", tier2="Count each row on fingers: a hand of 5.",
        tell="“First the rows. Then all of them.”", watch="Writing 2 altogether. Response: “How many counters in all?”"),
    _gd(intro="In this problem we find the array.", steps=["Count each row on the left.", "Count each row on the right.", "Circle the one with equal rows."],
        tools=[A(3, 3)], point="★★ Equal rows make an array.", ell="Frame: “The rows are equal.”", tier2="Count each row aloud.",
        tell="“Count every row. Are they the same?”", watch="Circling left. Response: “Count the middle row.”"),
    _gd(intro="In this problem we count 4 rows of 10.", steps=["Count the rows: 4.", "Each row is 10.", "Count in 10s: 10, 20, 30, 40."], tools=[A(4, 10)],
        point="★★ Rows of 10: count in 10s.", ell="Frame: “4 rows of 10 is 40.”", tier2="4 full ten frames.",
        tell="“Each row is 10. Count in 10s.”", watch="Writing 4 or 14. Response: “Each row is 10.”"),
    _gd(intro="In this problem we count the columns of cakes.", steps=["Loop each column: down.", "Count the columns: 6.", "Each column has 2."], tools=[A(2, 6)],
        point="★★ Columns go down.", ell="Frame: “6 columns of 2.”", tier2="Put a straw down each column.",
        tell="“Down is a column.”", watch="Writing 2 columns of 6. Response: “Loop down, then count.”"),
    _gd(intro="In this problem we draw our own array.", steps=["Draw 1 row of 2 dots.", "Draw 2 more rows of 2.", "Count: 2, 4, 6."], tools=[A(3, 2), {"k": "grid", "cols": 6, "rows": 4}],
        point="★★★ Make an array from words.", ell="Frame: “I drew 3 rows of 2.”", tier2="Place 6 counters first, then draw them.",
        tell="“Make the rows line up. Same number in each.”", watch="Uneven rows. Response: “Are your rows equal?”", reveals="Builds an array. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we read an array in rows.", steps=["Count the rows: 2.", "Count 1 row: 4.", "Count all: 8."], tools=[A(2, 4)],
        point="Read an array: rows, each row, altogether.", reveals="2 rows of 4, 8 altogether. Students who write 4 rows need tomorrow's pre-teach.",
        ell="Read aloud.", tier2="Read aloud; allow counters.", watch="Rows and columns mixed. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

finish(L, "In this lesson we will make arrays. We count rows and columns.",
       [W(f'Count the counters.<div class="vis">{tfn(7, cell=30)}</div><p class="big">{SBOX}</p>', "7", "Count the counters.", "Number", "fluency"),
        W(f'Circle the <b>square</b>.<div class="vis">{wshapes("circle", "tri", "square")}</div>', "the square (3rd shape)", "Circle the square.", "Shape", "last term"),
        W(f'Circle the <b>bigger</b> number.{choices([19, 15])}', "19", "Circle the bigger number: 19 or 15.", "Compare", "last month"),
        W(f'Count in 10s.<div class="vis">{trk([50, 60, None, 80], cell=62, h=58, fs=27)}</div>', "70", "Count in 10s: 50, 60, ___, 80", "Count in 10s", "last week")],
       "count, shape, compare, count in 10s",
       "Read every box aloud. Let students point first. Help: touch each counter; trace each shape with a finger; find both numbers on a number track; count in 10s on fingers.",
       {})


# ---------- QA qw1 (27 Nov): visual / concrete support cards, warm-up teacher notes ----------
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def ar(r, c, by="rows", what="counters"):     # read an r x c array by rows or by columns
    n = r * c
    if by == "rows":
        lead, k, each = f"{r} rows of {c}", r, c
        seq = ", ".join(str(c * i) for i in range(1, r + 1))
    else:
        lead, k, each = f"{c} columns of {r}", c, r
        seq = ", ".join(str(r * i) for i in range(1, c + 1))
    line = "across" if by == "rows" else "down"
    return _S([f"Build it with {n} {what}: {r} rows of {c}.", f"Lay a straw {line} each {by[:-1]}: {k} straws.", f"Count 1 {by[:-1]}: {each}.",
               f"Count {by[:-1]} by {by[:-1]}: {seq}. Say: “{lead}. {n} altogether.”"],
              [f"Draw {r} rows of {c} dots, lined up.", f"Loop each {by[:-1]} ({line}). Write the count under each loop: {seq}."],
              f"“Every {by[:-1]} has the same number, so we can count {by[:-1]} by {by[:-1]}: {lead} is {n}.”", [A(r, c), CT(n, c)])


for p, s in zip(L["prereq"], [
    _S(["Make towers of 2 cubes: 2, 4, 6.", "Add 1 more tower of 2. Count: 8."], ["Number track 1 to 10: hop 2 boxes at a time from 0: 2, 4, 6, 8."],
       "“Counting in 2s is 2 more each time: 6 and 2 more is 8.”", [{"k": "numbertrack", "from": 0, "to": 10, "hide": [8]}]),
    _S(["Show 1 hand: 5. 2 hands: 10. 3 hands: 15.", "One more hand: 20."], ["Hundred square: hop in 5s, 5, 10, 15, 20."],
       "“Counting in 5s is 5 more each time: 15 and 5 more is 20.”", [{"k": "hundred", "end": 100, "multiples": 5, "window": [1, 30]}, {"k": "fingers", "n": 5}]),
    ar(2, 3),
]): p["guide"] += _gd(support=s)
for p, s in zip(L["ido"], [ar(3, 5, "rows", "stars or counters"), ar(3, 5, "cols")]): p["guide"] += _gd(support=s)
notarr = _S(["Build a row of 5 counters and a row of 4 under it.", "Match them 1 to 1: 1 counter has no partner.", "The rows are not equal, so it is not an array."],
            ["Draw lines from the top dots to the bottom dots. Ring the one left over."], "“An array has equal rows. 5 and 4 are not equal.”", [CT(9, 5)])
birds = _S(["Put 5 paper trees in a column. Put 2 counters (birds) in each tree, in a row.", "Count in 2s: 2, 4, 6, 8, 10."],
           ["Draw 5 rows. Draw 2 dots in each row.", "Write 2, 4, 6, 8, 10 at the end of the rows."],
           "“Each tree is a row of 2. 5 rows of 2 is 10.”", [A(5, 2), {"k": "equalgroups", "groups": 5, "each": 2, "item": "birds"}])
for p, s in zip(L["wedo"], [ar(3, 4, "cols", "apples or counters"), notarr, birds]): p["guide"] += _gd(support=s)
pick = _S(["Build both: rows of 3, 2, 3 and rows of 3, 3, 3.", "Count each row. Only the right one has equal rows."],
          ["Write the count at the end of each row: 3, 2, 3 and 3, 3, 3."], "“An array needs every row the same. 3, 3, 3 is an array.”", [A(3, 3), CT(8, 3)])
draw6 = _S(["Put 6 counters on the table in 3 rows of 2.", "Check: every row has 2.", "Count in 2s: 2, 4, 6."], ["Draw 3 rows of 2 dots, lined up under each other."],
           "“3 rows of 2 is 6. Lining them up makes the rows easy to count.”", [A(3, 2), CT(6, 2)])
y4 = ar(4, 10, "rows", "cubes (4 ten rods)"); y4["tools"] = [A(4, 10), {"k": "bundles", "tens": 4, "ones": 0}]
for p, s in zip(L["youdo"], [ar(3, 4, "rows", "candies or counters"), ar(2, 5), pick, y4, ar(2, 6, "cols", "cakes or counters"), draw6]):
    p["guide"] += _gd(support=s)
for p, s in zip(L["exit"], [ar(2, 4)]): p["guide"] += _gd(support=s)

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["Count the top row: 5.", "Count on the bottom row: 6, 7.", "Write 7."], point="A ten frame row is 5, so we count on from 5.",
        ell="Frame: “There are ___ counters.”", tier2="Touch each counter once.", watch="Counting a counter twice. Response: “Touch each one once.”", tools=[{"k": "tenframe", "count": 7}],
        support=_S(["Put 7 counters on a ten frame: 5 on top, 2 below.", "Count on from 5: 6, 7."], ["Draw a ten frame with 7 dots."], "“5 and 2 more is 7.”", [{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find the square.", steps=["Look at each shape.", "Count the sides.", "4 equal sides: circle the square."], point="A square has 4 straight sides, all the same length.",
        ell="Frame: “This is a square.”", tier2="Trace each shape with a finger.", watch="Circling the triangle. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}],
        support=_S(["Hold a square tile. Trace its 4 sides.", "Find the shape that matches."], ["Number the sides of each shape."], "“A square has 4 sides the same length.”",
                   [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd(intro="In this box we find the bigger number.", steps=["Read 19 and 15.", "Both have 1 ten. 9 ones is more than 5.", "Circle 19."], point="Same tens, so the ones decide: 19 is bigger.",
        ell="Frame: “19 is bigger than 15.”", tier2="Find both on a number track.", watch="Circling 15. Response: “Which comes later when we count?”",
        tools=[{"k": "compare", "a": 19, "b": 15}],
        support=_S(["Build 19 and 15 on double ten frames. Compare the second frames: 9 and 5."], ["Number track 10 to 20: 19 is further right."],
                   "“19 comes after 15 when we count, so it is bigger.”", [{"k": "compare", "a": 19, "b": 15}, {"k": "numbertrack", "from": 10, "to": 20}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 50, 60.", "Say the next ten: 70.", "Check: 80 comes next."], point="Counting in 10s adds 1 ten each time.",
        ell="Frame: “After 60 comes ___.”", tier2="Count ten rods: 50, 60, 70, 80.", watch="Writing 61. Response: “We count in tens.”",
        tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [50, 60, 80]}],
        support=_S(["Lay 5 ten rods: 50. Add 1: 60. Add 1: 70."], ["Draw ten rods as long lines and count in 10s."], "“Each rod is 10 more: 60, 70, 80.”",
                   [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [50, 60, 80]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Arrays are Grade 2 (2.OA.C.4)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The array (the lesson's model: equal rows and columns) first, then the concrete twin (counters laid in the same rows),
# then the skip count it gives (jumps on a number line) or the equal-groups view of the rows. Warm-ups: their own skill.
from lessons import set_best, set_support_tools  # noqa: E402
AR = lambda r, c, **k: dict({"k": "array", "rows": r, "cols": c}, **k)
CT = lambda r, c: {"k": "counters", "n": r * c, "rows": c}
NJ = lambda step, n: {"k": "numberline", "from": 0, "to": step * n, "step": step, "jumps": [[i * step, (i + 1) * step, f"+{step}"] for i in range(n)]}
EG = lambda g, e, item=None: dict({"k": "equalgroups", "groups": g, "each": e, "total": "?", "answer": g * e}, **({"item": item} if item else {}))
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "fingers", "n": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "compare", "a": 19, "b": 15}, {"k": "tenframe", "count": 19, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 19}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [50, 60, {"at": 70, "show": "?", "answer": 70}, 80]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "end": 100, "multiples": 10}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [8], "marker": 6}, {"k": "cube", "towers": [2, 2, 2, 2]}, NJ(2, 4)],
        [{"k": "hundred", "end": 100, "multiples": 5, "window": [1, 30]}, {"k": "fingers", "n": 10}, NJ(5, 4)],
        [AR(2, 3), CT(2, 3), {"k": "dotcards", "n": 6, "layout": "dice"}],
    ],
    "ido": [
        [AR(3, 5, showTotal=True), CT(3, 5), NJ(5, 3)],
        [AR(3, 5, showTotal=True), CT(3, 5), NJ(3, 5)],
    ],
    "wedo": [
        [AR(3, 4), CT(3, 4), NJ(3, 4)],
        [{"k": "matchline", "a": 5, "b": 4, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "counters", "n": 9, "rows": 5}, AR(2, 5)],
        [AR(5, 2, showTotal=True), EG(5, 2, "birds"), NJ(2, 5)],
    ],
    "youdo": [
        [AR(3, 4), CT(3, 4), NJ(4, 3)],
        [AR(2, 5, showTotal=True), CT(2, 5), {"k": "tenframe", "count": 10}],
        [AR(3, 3), {"k": "counters", "n": 8, "rows": 3}, {"k": "matchline", "a": 3, "b": 2, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
        [AR(4, 10, showTotal=True), {"k": "rod", "n": 4}, NJ(10, 4)],
        [AR(2, 6), CT(2, 6), NJ(2, 6)],
        [AR(3, 2, showTotal=True), CT(3, 2), {"k": "grid", "cols": 6, "rows": 4}],
    ],
    "exit": [
        [AR(2, 4, showTotal=True), CT(2, 4), NJ(4, 2)],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}),
        ({"k": "patternblocks", "pieces": ["square"]}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}),
        ({"k": "tenframe", "count": 19, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 19}),
        ({"k": "rod", "n": 7}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "jumps": [[50, 60, "+10"], [60, 70, "+10"]]}),
    ],
    "prereq": [({"k": "cube", "towers": [2, 2, 2, 2]}, {"k": "numbertrack", "from": 0, "to": 10, "hide": [8]}),
               ({"k": "fingers", "n": 10}, {"k": "hundred", "end": 100, "multiples": 5, "window": [1, 30]}),
               (CT(2, 3), AR(2, 3))],
    "ido": [(CT(3, 5), AR(3, 5)), (CT(3, 5), AR(3, 5))],
    "wedo": [(CT(3, 4), AR(3, 4)),
             ({"k": "counters", "n": 9, "rows": 5}, {"k": "matchline", "a": 5, "b": 4, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
             (EG(5, 2, "birds"), AR(5, 2))],
    "youdo": [(CT(3, 4), AR(3, 4)), (CT(2, 5), AR(2, 5)), ({"k": "counters", "n": 8, "rows": 3}, AR(3, 3)),
              ({"k": "rod", "n": 4}, AR(4, 10)), (CT(2, 6), AR(2, 6)), (CT(3, 2), AR(3, 2))],
    "exit": [(CT(2, 4), AR(2, 4))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='point', prompt='Point to the square.', at=3, correct_when='Points to the square (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[19, 15], answer=19, correct_when='Points to or taps 19: 19', tool={'k': 'compare', 'a': 19, 'b': 15}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[60, 70, 80], answer=70, correct_when='Shows the 70 card: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'marks': [50, 60, {'at': 70, 'show': '?', 'answer': 70}, 80]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 8], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [8], 'marker': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 20], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'hundred', 'end': 100, 'multiples': 5, 'window': [1, 30]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'array', 'rows': 2, 'cols': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 3 rows of 5. 15 altogether.', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 5 columns of 3. 15 altogether.', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 columns (of 3)', tool={'k': 'array', 'rows': 3, 'cols': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it an array?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The rows are not equal (5 and 4).', tool={'k': 'matchline', 'a': 5, 'b': 4, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='build', prompt='Use counters in rows to show the array.', correct_when='Builds it: 5 rows of 2 (or 2 rows of 5). 10 altogether.', tool={'k': 'array', 'rows': 5, 'cols': 2, 'showTotal': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 rows (of 4)', tool={'k': 'array', 'rows': 3, 'cols': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 2 rows of 5. 10 altogether.', tool={'k': 'array', 'rows': 2, 'cols': 5, 'showTotal': True}),
        dict(mode='point', prompt='Point to the array.', at='right', correct_when='Points to right (3 equal rows of 3)', tool={'k': 'array', 'rows': 3, 'cols': 3}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 4 rows of 10. 40 altogether.', tool={'k': 'array', 'rows': 4, 'cols': 10, 'showTotal': True}),
        dict(mode='say', prompt='Tell me how many columns.', frame='6 columns of ___', correct_when='Says it (or points while the adult says it): 6 columns of 2', tool={'k': 'array', 'rows': 2, 'cols': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 3 rows of 2 dots. 6 altogether.', tool={'k': 'array', 'rows': 3, 'cols': 2, 'showTotal': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 2 rows of 4. 8 altogether.', tool={'k': 'array', 'rows': 2, 'cols': 4, 'showTotal': True}),
    ],
})
