"""G1 · The 5 and 10 times-tables.
Sources: WRM Y2 Spring Block 1 (Multiplication and division) Step 17 teaching slides, worksheet, TA pre-teach,
TA worksheet, answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: rows of 5
beside rows of 10, two number tracks (5s and 10s), a sorting table and plain 5 dh and 10 dh coins (Qatari money)."""
import svg
from lessons import SBOX, BOX, choices, yes_no, _gd
from defs._g1_w10 import eq, eqs
from defs._yb26 import finish, W, big, arr, coins_row, tens_bar, vtab, mc, tf_rows, RED, BLUE, YEL, GRN

H5 = {"k": "hundred", "end": 100, "multiples": 5}
H10 = {"k": "hundred", "end": 100, "multiples": 10}
MC = lambda c: {"k": "multchart", "col": c, "upTo": 12}
NL = lambda step, n: {"k": "numberline", "from": 0, "to": step * n, "step": step, "labels": "all", "jumps": [[step * i, step * i + step, f"+{step}"] for i in range(n)]}


def fives_tens(n10, r=9, gap=24):
    """n10 rows of 10 beside 2*n10 rows of 5: the same counters."""
    return svg.side_by_side(arr(2 * n10, 5, r=r, gap=gap, color=BLUE), arr(n10, 10, r=r, gap=gap, color=RED), gap=40)


L = dict(
    id="G1_The_5_and_10_times_tables", warm_h=30, check_h=46,
    tools=["hundred", "multchart", "numberline", "coins", "array"],
    grade="Grade 1",
    title="The 5 and 10 times-tables",
    ican="I can use the 5 and 10 times-tables and see how they are linked.",
    ccss="2.NBT.A.2, 2.OA.C.4",
    wrm="WRM Year 2 · Spring Block 1 · Step 17",
    warm_domains=["Add", "Money", "Compare", "5 times-table"],
    warm=[],
    prereq=[
        dict(q=f'10, 20, 30. What comes next?{choices([31, 40])}', a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q=f'<p class="big">3 × 5 = {SBOX}</p>', a="15", slide="3 × 5 = ___"),
        dict(q=f'How many?<div class="vis">{svg.base10(4, 0)}</div><p class="big">4 × 10 = {SBOX}</p>', a="40", slide="4 tens rods. 4 × 10 = ___"),
    ],
    intro=dict(
        vocab=[("times-table", "count in equal groups"), ("multiple", "a number in a times-table"), ("double", "2 times as many")],
        svg=svg.stack(tens_bar([5, 10, 15, 20, 25, 30], cell=58, h=50), tens_bar([10, 20, 30, 40, 50, 60], cell=58, h=50), gap=14),
        rule="10 is double 5. So 2 × 5 = 1 × 10 and 4 × 5 = 2 × 10. Every multiple of 10 is also a multiple of 5.",
        stem="___ × 5 = ___ × 10.",
    ),
    ido=[
        dict(wide=True, prompt="Same counters. Find both.", svg=fives_tens(3), work=eqs("6 × 5 = {B}", "3 × 10 = {B}"), a="30 · 30",
             notes="DO: Point to the blue: '6 rows of 5: 5, 10, 15, 20, 25, 30.' Point to the red: '3 rows of 10: 10, 20, 30.' SAY: '2 rows of 5 make 1 row of 10. 6 × 5 = 3 × 10.'"),
        dict(wide=True, prompt="Complete the tracks. Circle the numbers in both tracks.",
             svg=svg.stack(tens_bar([5, 10, 15, None, None, None], cell=60, h=52), tens_bar([10, 20, 30, None, None, None], cell=60, h=52), gap=14),
             a="20, 25, 30 · 40, 50, 60 · both: 10, 20, 30",
             notes="Fill both tracks together. ASK: 'Which numbers are in both?' (10, 20, 30.) SAY: 'Every multiple of 10 is in the 5s too. They end in 0.' ASK: 'Is 25 in the 10s?' (No: it ends in 5.)"),
    ],
    wedo=[
        dict(prompt="Tick the right box for each number.", svg=vtab(["Number", "5s only", "10s only", "Both"], [["35", None, None, None], ["80", None, None, None], ["65", None, None, None]], cw=100, rh=48, fs=22),
             a="35: 5s only · 80: both · 65: 5s only. No number is in the 10s only.",
             notes="ASK: 'Does it end in 0 or 5?' Partner A reads the number, B ticks. ASK: 'Why is the 10s only column empty?' (Every multiple of 10 is a multiple of 5.)"),
        dict(prompt="Find both. What do you notice?", work=eqs("2 × 10 = {B}", "4 × 5 = {B}"), a="20 · 20: 4 fives make 2 tens.",
             notes="ASK: 'What do you notice?' (Same answer.) SAY: '2 fives make 1 ten, so 4 fives make 2 tens.'"),
        dict(prompt="Compare. Circle <, > or =.", work=big("6 × 5 &nbsp;?&nbsp; 6 × 10") + choices(["<", ">", "="]), a="< (6 fives is less than 6 tens)",
             notes="ASK: 'Do we need to work it out?' (No: 5 is less than 10, so 6 fives is less than 6 tens.)"),
        dict(prompt="Find the missing number.", work=eq("3 × 10 = {S} × 5"), a="6",
             notes="SAY: '3 tens. Each ten is 2 fives. So 6 fives.' Check: 3 × 10 = 30, 6 × 5 = 30."),
    ],
    youdo=[
        dict(stars=1, prompt="How much money?", svg=coins_row(4, 10, r=28), work=eqs("4 × 10 = {B}", "{B} dirhams"), a="40 · 40 dirhams"),
        dict(stars=1, prompt="Find the answers.", work=eqs("5 × 5 = {B}", "5 × 10 = {B}"), a="25 · 50"),
        dict(stars=1, prompt="Circle the multiples of 10.", work=choices([15, 20, 35, 40, 55, 60]), a="20, 40, 60"),
        dict(stars=2, prompt="Circle all the multiples of 5.", work=choices([12, 25, 30, 41, 45, 50]), a="25, 30, 45, 50"),
        dict(stars=2, prompt="Find the missing numbers.", work=eqs("{S} × 10 = 2 × 5", "5 × 10 = {S} × 5"), a="1 · 10"),
        dict(stars=2, prompt="Which number is in the 5 and the 10 times-tables? Circle it.", work=mc([25, 40, 45]), a="b) 40"),
        dict(stars=3, work=True, multistep=True, prompt="Pens cost 5 dh. Books cost 10 dh. Ali buys 3 pens and 2 books. How much does Ali spend?",
             a="35 dh. 3 × 5 = 15, 2 × 10 = 20, 15 + 20 = 35."),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("7 × 10 = 70", "10 × 5 = 5 × 10", "35 is in the 10 times-table"), a="True · True · False"),
    ],
    exit=[
        dict(wide=True, prompt="Find both.", work=eqs("7 × 5 = {B}", "7 × 10 = {B}"), a="35 · 70"),
        dict(wide=True, prompt="Find the missing number.", work=eq("4 × 10 = {S} × 5"), a="8"),
    ],
)

# ---------- Guide D (Y2 Spr B1 Step 17), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 17 · The 5 and 10 times-tables"
L["guide_url"] = "https://drive.google.com/file/d/1SkQDbVfwEUcjrO-BL8a97Vfq9KgqKr72/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>10 is double 5, so 2 fives make 1 ten: “___ × 5 = ___ × 10.”</p>
<div class="dnm"><b>Do not miss:</b> multiples of 10 end in 0; multiples of 5 end in 0 or 5. Every multiple of 10 is also a multiple of 5, but 25 is not a multiple of 10.</div>
<h4>Key model</h4><p>Rows of 5 beside rows of 10 (same counters); two number tracks; a sorting table.</p>
<h4>Avoid</h4><p>“Add a zero” for × 10. Long lists to learn by heart with no picture.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 10s.</li><li>3 × 5 = 15.</li><li>4 × 10 = 40 with rods.</li></ul>
<div class="dnm"><b>Gate:</b> if the 5 times-table is shaky, run the TA pre-teach: 10 hands, count in 5s, pair hands to count in 10s.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>times-table</b> = count in equal groups</li><li><b>multiple</b> = a number in a times-table</li><li><b>double</b> = 2 times as many</li></ul>
<h4>Teacher words</h4><ul><li>“What do you notice?”</li><li>“Is ___ in the 5 times-table? The 10 times-table? Both?”</li><li>“Did you need to work it out?”</li></ul>
<h4>Routine</h4><p>Count in 5s and 10s side by side; say the link: “2 fives make 1 ten.”</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Rows of 5 and rows of 10: same counters, 6 × 5 = 3 × 10.</li><li>Two tracks: circle the numbers in both.</li><li>Last digit: 0 for 10s; 0 or 5 for 5s.</li></ol>
<h4>Watch for</h4><ul><li><b>Says 25 is in the 10s:</b> “Does it end in 0?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads a number, B says 5s, 10s or both and why. Swap.</p>
<h4>Watch for</h4><ul><li><b>Ticks 10s only for 80:</b> “Is 80 in the 5s too? 16 fives.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a hundred square and the multiplication chart (read down the 5 and 10 columns) on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: facts to 10 × 10 and multiples of 5 and 10. Leave the missing-number links and the pens story until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 × 5 = 35, 7 × 10 = 70. Shows: both tables.</li><li>4 × 10 = 8 × 5. Shows: the link (double).</li></ul>
<h4>Show call</h4><p>“Is 55 in the 10 times-table? How do you know?” (No: it ends in 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ × 5 = ___ × 10.” “___ is in the ___ times-table because ___.”</p><h4>Support</h4><p>Hundred square, 5 dh and 10 dh coins, the multiplication chart.</p>""",
}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 10s.", steps=["Say 10, 20, 30.", "10 more: 40."], tools=[H10],
        point="Count in 10s.", say="“10, 20, 30, ___.”", ell="Stretch “for-TY”.", tier2="Count rods.", watch="Circling 31. Response: “10 more, not 1 more.”"),
    _gd(intro="In this problem we find 3 × 5.", steps=["3 groups of 5.", "5, 10, 15."], tools=[NL(5, 3)],
        point="The 5 times-table.", say="“3 groups of 5.”", ell="Read × as “groups of”.", tier2="3 hands.", watch="Writing 8. Response: “3 groups OF 5.”",
        stuck="Gate: if the 5 times-table is shaky, run the TA pre-teach first."),
    _gd(intro="In this problem we find 4 × 10 with rods.", steps=["Each rod is 10.", "10, 20, 30, 40."], tools=[{"k": "bundles", "tens": 4, "ones": 0}],
        point="The 10 times-table: 4 tens is 40.", say="“4 groups of 10.”", ell="Frame: “4 × 10 = ___.”", tier2="Touch each rod.", watch="Writing 14. Response: “4 tens.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: times-table, multiple and double.",
                       point="10 is double 5, so every 2 fives make 1 ten: the two tables are linked.",
                       ell="Pre-teach times-table, multiple, double. Show 2 hands = 10 fingers.",
                       student="“___ × 5 = ___ × 10.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: pair up hands of 5 to make tens.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find 6 × 5 and 3 × 10. Same counters.", steps=["Blue: 6 rows of 5: 30.", "Red: 3 rows of 10: 30.", "2 rows of 5 make 1 row of 10.", "6 × 5 = 3 × 10."],
        tools=[{"k": "array", "rows": 6, "cols": 5}, {"k": "array", "rows": 3, "cols": 10}], point="2 fives make 1 ten, so 6 fives make 3 tens.",
        say="“2 rows of 5 make 1 row of 10.”", student="“6 × 5 = 30. 3 × 10 = 30.”", ell="Frame: “___ × 5 = ___ × 10.”",
        tier2="Push 2 rows of 5 counters together to make a 10.", watch="Saying 6 × 5 is more. Response: “Count both. Same counters.”"),
    _gd(intro="In this problem we fill 2 tracks and circle the numbers in both.", steps=["5s: 20, 25, 30.", "10s: 40, 50, 60.", "Circle 10, 20, 30 in both."],
        tools=[H5, H10], point="Multiples of 10 are also multiples of 5.", say="“Which numbers are in both?”", student="“10, 20 and 30 are in both. They end in 0.”",
        ell="Teach “both”: in the 5s and in the 10s.", tier2="Hundred square: shade 5s yellow, ring 10s.", watch="Circling 25. Response: “Is 25 in the 10s track?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we sort numbers: 5s only, 10s only or both.", steps=["Read the number.", "Ends in 0: both.", "Ends in 5: 5s only.", "Tick the box."], tools=[H5],
        point="Every multiple of 10 is a multiple of 5, so “10s only” stays empty.", say="“Does it end in 0 or 5?”", student="“80 is in both. It ends in 0.”",
        ell="Read the column heads aloud.", tier2="Check each number on a shaded hundred square.", watch="Ticking 10s only for 80. Response: “Is 80 in the 5s?”"),
    _gd(intro="In this problem we find 2 × 10 and 4 × 5.", steps=["2 × 10 = 20.", "4 × 5 = 20.", "Same answer: 4 fives make 2 tens."], tools=[MC(5), MC(10)],
        point="4 fives = 2 tens.", say="“What do you notice?”", student="“They are the same. 4 fives make 2 tens.”", ell="Frame: “I notice ___.”",
        tier2="Hands: 4 hands is 2 pairs.", watch="Writing 9 for 4 × 5. Response: “4 groups OF 5.”"),
    _gd(intro="In this problem we compare 6 × 5 and 6 × 10.", steps=["6 fives or 6 tens?", "5 is less than 10.", "6 × 5 < 6 × 10: circle <."], tools=[MC(5), MC(10)],
        point="Same number of groups, smaller groups, smaller total.", say="“Do we need to work it out?”", student="“6 × 5 is less than 6 × 10.”",
        ell="Teach < and >: the open side faces the bigger.", tier2="Find both if needed.", watch="Circling =. Response: “Are 5 and 10 the same?”"),
    _gd(intro="In this problem we find the missing number: 3 × 10 = ___ × 5.", steps=["3 × 10 = 30.", "How many 5s make 30? 6.", "Each ten is 2 fives."], tools=[NL(5, 6), NL(10, 3)],
        point="Each ten is 2 fives, so 3 tens are 6 fives.", say="“How many fives in 30?”", student="“3 × 10 = 6 × 5.”", ell="Read = as “is the same as”.",
        tier2="Hands: 3 pairs of hands.", watch="Writing 3. Response: “3 tens, but how many fives?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count 10 dh coins.", steps=["Each coin is 10 dh.", "10, 20, 30, 40.", "4 × 10 = 40 dirhams."], tools=[{"k": "coins", "coins": [10, 10, 10, 10]}],
        point="★ Money in 10s.", ell="Teach “dirhams”.", tier2="Paper coins.", tell="“Count in 10s.”", watch="Writing 4. Response: “Each coin is 10.”"),
    _gd(intro="In this problem we find 5 × 5 and 5 × 10.", steps=["5 × 5 = 25.", "5 × 10 = 50."], tools=[MC(5), MC(10)],
        point="★ Both tables.", ell="Read × as “groups of”.", tier2="5s and 10s number lines.", tell="“5 × 10 is double 5 × 5.”", watch="Writing 10 for 5 × 5. Response: “5 groups OF 5.”"),
    _gd(intro="In this problem we circle the multiples of 10.", steps=["Read each number.", "Ends in 0? Circle it."], tools=[H10],
        point="★ Multiples of 10 end in 0.", ell="Frame: “___ ends in 0.”", tier2="Hundred square with the 10s column shaded.", tell="“Look at the last digit.”",
        watch="Circling 15 or 55. Response: “Does it end in 0?”"),
    _gd(intro="In this problem we circle all the multiples of 5. Tests ask it this way.", steps=["Read each number.", "Ends in 0 or 5? Circle it.", "Check every number."], tools=[H5],
        point="★★ Multiples of 5 end in 0 or 5.", ell="Teach “all”: every one.", tier2="Hundred square with the 5s shaded.", tell="“There is more than one.”",
        watch="Missing 30 or 50. Response: “0 is a 5s ending too.”"),
    _gd(intro="In this problem we find missing numbers.", steps=["2 × 5 = 10 = 1 × 10.", "5 × 10 = 50 = 10 × 5."], tools=[MC(5), MC(10)],
        point="★★ Fives and tens are linked.", ell="Read = as “is the same as”.", tier2="Find the side you know first.", tell="“Find the answer you know. Then match it.”",
        watch="Writing 2 for ___ × 10 = 2 × 5. Response: “2 × 5 is 10. How many tens?”"),
    _gd(intro="In this problem we choose the number in both tables. Tests ask it this way.", steps=["25 and 45 end in 5: 5s only.", "40 ends in 0: both.", "Circle b)."], tools=[H5],
        point="★★ Only multiples of 10 are in both.", ell="Read each choice aloud.", tier2="Check each on the hundred square.", tell="“Look at the last digit.”",
        watch="Circling 25. Response: “Is 25 in the 10s?”"),
    _gd(intro="In this problem we solve a money story in steps.", steps=["Pens: 3 × 5 = 15 dh.", "Books: 2 × 10 = 20 dh.", "Total: 15 + 20 = 35 dh."],
        tools=[{"k": "coins", "coins": [5, 5, 5, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [15, 20]}], point="★★★ Multiply twice, then add.",
        ell="Teach “spend”: the money you pay.", tier2="Act it out with 5 dh and 10 dh coins.", tell="“Find the pens. Find the books. Then add. Use the grid.”",
        watch="Writing 15 or 20 only. Response: “Ali buys pens AND books.”", reveals="Multi-step money problem. Skip if overloaded."),
    _gd(intro="In this problem we decide true or false.", steps=["7 × 10 = 70: true.", "10 × 5 = 50 and 5 × 10 = 50: true.", "35 ends in 5: false."], tools=[H5],
        point="★★★ Check facts and multiples.", ell="Teach “true” and “false”: thumbs up, thumbs down.", tier2="Read aloud; find each side.",
        tell="“Find each side first.”", watch="True for 35. Response: “Does 35 end in 0?”", reveals="Reasons about the link. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find 7 × 5 and 7 × 10.", steps=["7 × 5 = 35.", "7 × 10 = 70."], tools=[MC(5), MC(10)],
        point="Both tables.", reveals="35 and 70. 70 is double 35.", ell="Read aloud.", tier2="Read aloud; allow number lines.",
        watch="Writing 12 or 17. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we find 4 × 10 = ___ × 5.", steps=["4 × 10 = 40.", "40 is 8 fives."], tools=[NL(5, 8)],
        point="Each ten is 2 fives.", reveals="8. Uses the double link.", ell="Read aloud.", tier2="Read aloud; allow hands.", watch="Writing 4. Note it for tomorrow."),
]): p["guide"] = g

finish(L, "In this lesson we will use the 5 and 10 times-tables. We see how they are linked.",
       [W(big("6 + 4 ="), "10", "6 + 4 = ___", "Add", "fluency", calc=True),
        W(f'How much money?<div class="vis">{coins_row(3, 5, r=26)}</div><p class="big">{BOX} dirhams</p>', "15 dirhams", "How much money? 3 coins of 5 dh.", "Money", "last term"),
        W(f'Circle the <b>smaller</b> number.{choices([46, 64])}', "46", "Circle the smaller number: 46 or 64.", "Compare", "last month"),
        W(big("4 × 5 ="), "20", "4 × 5 = ___", "5 times-table", "last week", calc=True)],
       "add, money, compare, the 5 times-table",
       "Read every box aloud. Let students point first. Help: a ten frame for 6 + 4; count the coins in 5s; compare the tens first; 4 hands of 5.",
       {})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd(support=s)


def EG(g, e): return {"k": "equalgroups", "groups": g, "each": e, "total": g * e}


def _link(fives, tens):
    return _s([f"Make {fives} towers of 5 cubes.", "Snap 2 towers of 5 together: 1 ten.", f"You get {tens} tens. Count: {', '.join(str(10 * i) for i in range(1, tens + 1))}."],
              [f"Draw {fives} rows of 5 dots.", "Ring each 2 rows: 1 ten.", f"{fives} × 5 = {tens} × 10 = {tens * 10}."],
              "“2 fives make 1 ten. So the totals match.”", [{"k": "array", "rows": fives, "cols": 5}, {"k": "array", "rows": tens, "cols": 10}, NL(5, fives)])


def _mult(want, nums):
    tab = "10" if want == 10 else "5"
    ok = [n for n in nums if n % want == 0]
    return _s([f"Find each number on a 100 square.", f"Put a counter on the {tab}s: they are every {tab}th square.", f"Circle the numbers with a counter: {', '.join(map(str, ok))}."],
              [f"Count in {tab}s on a number line to 60.", f"Mark each number. Is it on a jump?"],
              f"“Counting in {tab}s lands on {'0 at the end' if want == 10 else '0 or 5 at the end'}.”", [H10 if want == 10 else H5, NL(want, 60 // want)])


_add("prereq", [
    _s(["Line up ten rods: 10, 20, 30.", "Add 1 more rod: 40."], ["Draw a number line 0 to 50 in 10s.", "Jump 10 each time."], "“Each rod is 10 more, so 30 then 40.”", [H10, {"k": "bundles", "tens": 4, "ones": 0}]),
    _s(["Make 3 towers of 5 cubes.", "Count in 5s: 5, 10, 15."], ["Draw 3 hands of 5 fingers.", "Jump 3 times in 5s on a number line."], "“3 groups of 5 is 15.”", [EG(3, 5), NL(5, 3)]),
    _s(["Put out 4 ten rods.", "Count in 10s: 10, 20, 30, 40."], ["Draw 4 sticks. Write 10 on each.", "Jump 4 times in 10s."], "“4 groups of 10 is 40.”", [{"k": "bundles", "tens": 4, "ones": 0}, NL(10, 4)]),
])
_add("ido", [_link(6, 3),
             _s(["Make towers of 5 cubes and towers of 10 cubes.", "Stand them in 2 rows and count: 5, 10, 15 … and 10, 20, 30 ….", "Where do the tops match? 10, 20, 30."], ["Shade the 5s yellow on a 100 square.", "Ring the 10s. Every ring is on a yellow square."],
                "“Each 10 is 2 fives, so every 10s number is in the 5s too.”", [H5, H10])])
_add("wedo", [_s(["Find 35, 80 and 65 on a 100 square with the 5s shaded and the 10s ringed.", "Shaded and ringed: both. Shaded only: 5s only."], ["Count in 5s on a number line to 80.", "Ring the jumps that are also 10s."],
                 "“Every 10s number is a 5s number, so 10s only is empty.”", [H5, H10]),
              _link(4, 2),
              _s(["Make 6 towers of 5 and 6 towers of 10.", "Stand them side by side.", "The 10s towers are taller: 6 × 5 < 6 × 10."], ["Draw 6 short bars of 5 and 6 long bars of 10."], "“Same number of groups. Smaller groups make a smaller total.”",
                 [{"k": "compare", "a": 30, "b": 60}, EG(6, 5), EG(6, 10)]),
              _link(6, 3)])
_add("youdo", [
    _s(["Put out 4 coins of 10 dh.", "Touch each coin: 10, 20, 30, 40."], ["Draw 4 circles. Write 10 dh in each.", "Jump 4 times in 10s."], "“4 coins of 10 dh is 40 dirhams.”", [{"k": "coins", "coins": [10, 10, 10, 10]}, NL(10, 4)]),
    _s(["Make 5 towers of 5 cubes: 25.", "Make 5 towers of 10 cubes: 50."], ["Jump 5 times in 5s, then 5 times in 10s."], "“5 tens is double 5 fives.”", [EG(5, 5), EG(5, 10), NL(5, 5)]),
    _mult(10, [15, 20, 35, 40, 55, 60]), _mult(5, [12, 25, 30, 41, 45, 50]),
    _s(["Make 2 towers of 5: snap them into 1 ten.", "Make 5 ten rods. Break each into 2 fives: 10 fives."], ["Draw 2 fives under 1 ten in a bar model.", "Draw 5 tens, each split in 2."], "“1 ten is 2 fives, so 5 tens is 10 fives.”", [{"k": "array", "rows": 2, "cols": 5}, {"k": "array", "rows": 10, "cols": 5}]),
    _mult(10, [25, 40, 45]),
    _s(["Put out 3 coins of 5 dh: 15 dh for the pens.", "Put out 2 coins of 10 dh: 20 dh for the books.", "Count all the coins: 15, 25, 35."], ["Draw a bar: 15 and 20.", "Add the 2 parts: 35."], "“Find the pens, find the books, then put them together.”",
       [{"k": "coins", "coins": [5, 5, 5, 10, 10], "price": "35 dh"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [15, 20], "answer": 35}]),
    _s(["Make 7 ten rods: 70.", "Make 10 towers of 5 and 5 towers of 10: both 50.", "Find 35 on a 100 square: not in the 10s."], ["Count in 10s on a number line: 35 is not on a jump."], "“Work out each side, then decide.”", [MC(10), H10]),
])
_add("exit", [_s(["Make 7 towers of 5: 35.", "Make 7 towers of 10: 70."], ["Jump 7 times in 5s, then 7 times in 10s."], "“7 tens is double 7 fives.”", [NL(5, 7), NL(10, 7)]), _link(8, 4)])

L["warm4_guides"] = [
    _gd(intro="In this box we add 6 and 4.", steps=["Show 6 on a ten frame.", "Add 4 more.", "The frame is full: 10."], point="6 and 4 is a bond to 10: the ten frame fills up.",
        ell="Frame: “6 and 4 make ___.”", tier2="Ten frame and counters.", watch="Writing 11. Response: “Is the frame full or more?”",
        tools=[{"k": "tenframe", "count": 10}], support=_s(["Put 6 red counters on a ten frame.", "Add 4 yellow counters.", "It is full: 10."], ["Draw a ten frame: 6 dots and 4 dots."], "“6 and 4 fill the ten frame.”", [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": "?", "parts": [6, 4]}])),
    _gd(intro="In this box we count 5 dh coins.", steps=["Each coin is 5 dh.", "Count in 5s: 5, 10, 15.", "Write 15."], point="Equal coins: count in 5s.",
        ell="Frame: “There are ___ dirhams.”", tier2="Play coins.", watch="Writing 3. Response: “Each coin is 5.”",
        tools=[{"k": "coins", "coins": [5, 5, 5]}], support=_s(["Put out 3 coins of 5 dh.", "Touch each one: 5, 10, 15."], ["Jump 3 times in 5s on a number line."], "“3 coins of 5 dh is 15 dirhams.”", [{"k": "coins", "coins": [5, 5, 5]}, NL(5, 3)])),
    _gd(intro="In this box we find the smaller number.", steps=["Look at the tens.", "46 has 4 tens; 64 has 6 tens.", "Circle 46."], point="Fewer tens means a smaller number.",
        ell="Frame: “46 is smaller than 64.”", tier2="Build both with rods and cubes.", watch="Circling 64 (looks at the 4s). Response: “Look at the tens first.”",
        tools=[{"k": "compare", "a": 46, "b": 64}], support=_s(["Build 46 and 64 with ten rods and cubes.", "Compare the rods: 4 and 6.", "46 has fewer tens."], ["Mark 46 and 64 on a number line 0 to 100."], "“The tens tell us first: 4 tens is less than 6 tens.”",
                                                                                   [{"k": "compare", "a": 46, "b": 64}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [46, 64]}])),
    _gd(intro="In this box we find 4 × 5.", steps=["4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."], point="4 × 5 is 4 equal groups of 5.",
        ell="Read × as “groups of”.", tier2="4 hands of 5 fingers.", watch="Writing 9. Response: “4 groups OF 5.”",
        tools=[EG(4, 5)], support=_s(["Make 4 towers of 5 cubes.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 hands.", "Jump 4 times in 5s."], "“4 groups of 5 is 20.”", [EG(4, 5), NL(5, 4)])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Times tables are Grade 3 (3.OA.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 4 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['14 dh', '15 dh', '16 dh'], answer='15 dh', correct_when='Points to or taps 15 dh: 15 dirhams', tool={'k': 'coins', 'coins': [5, 5, 5]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[46, 64], answer=46, correct_when='Points to or taps 46: 46', tool={'k': 'compare', 'a': 46, 'b': 64}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[31, 40], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'hundred', 'end': 100, 'multiples': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'numberline', 'from': 0, 'to': 15, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 10 with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '6 × 5 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '3 × 10 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 30 and 30 (or holds up the cards): 30 · 30', tool={'k': 'array', 'rows': 6, 'cols': 5}),
        dict(mode='point', prompt='Point to the numbers in both tracks.', correct_when='Points to 20, 25, 30 · 40, 50, 60 · both: 10, 20, 30', tool={'k': 'hundred', 'end': 100, 'multiples': 5}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___: ...s only.', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}, {'prompt': '35: ___s only.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '___: both.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}, {'prompt': '___: ...s only.', 'choices': [64, 65, 66], 'answer': 65, 'card': 'number'}, {'prompt': '65: ___s only.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'No number is in the ___s only.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 35: 5s only · 80: both · 65: 5s only. No number is in the 10s only. (or holds up the cards): 35: 5s only ...', tool={'k': 'hundred', 'end': 100, 'multiples': 5}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 × 10 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '4 × 5 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 20, 20, 4 and 2 (or holds up the cards): 20 · 20: 4 fives make 2 tens.', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: < (6 fives is less than 6 tens)', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='hold_up', card='fingers', prompt='3 × 10 = ___ × 5. Show the missing number on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '4 × 10 = ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '___ dirhams.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says 40 and 40 (or holds up the cards): 40 · 40 dirhams', tool={'k': 'coins', 'coins': [10, 10, 10, 10]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '5 × 5 = ___.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': '5 × 10 = ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 25 and 50 (or holds up the cards): 25 · 50', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='tap', card='number', prompt='Point to the multiples of 10.', choices=[15, 20, 35, 40, 55, 60], answers=[20, 40, 60], correct_when='Points to 20, 40, 60', tool={'k': 'hundred', 'end': 100, 'multiples': 10}),
        dict(mode='tap', card='number', prompt='Point to all the multiples of 5.', choices=[12, 25, 30, 41, 45, 50], answers=[25, 30, 45, 50], correct_when='Points to 25, 30, 45, 50', tool={'k': 'hundred', 'end': 100, 'multiples': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ × 10 = 2 × 5.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '5 × 10 = ___ × 5.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 1 and 10 (or holds up the cards): 1 · 10', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[25, 40, 45], answer=40, correct_when='Points to or taps 40: b) 40', tool={'k': 'hundred', 'end': 100, 'multiples': 5}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['34 dh', '35 dh', '36 dh'], answer='35 dh', correct_when='Points to or taps 35 dh: 35 dh. 3 × 5 = 15, 2 × 10 = 20, 15 + 20 = 35.', tool={'k': 'coins', 'coins': [5, 5, 5, 10, 10]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True · True · False', tool={'k': 'hundred', 'end': 100, 'multiples': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '7 × 5 = ___.', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}, {'prompt': '7 × 10 = ___.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}], correct_when='Says 35 and 70 (or holds up the cards): 35 · 70', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='hold_up', card='fingers', prompt='4 × 10 = ___ × 5. Show the missing number on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5']]}),
    ],
})
