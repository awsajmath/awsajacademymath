"""G1 · Count on to 120 (custom CCSS lesson #6, 1.NBT.A.1).
White Rose has no step for counting past 100, so this lesson is written from the standard: count to 120 starting at
any number less than 120; read and write numerals; represent a number of objects with a numeral.
Sources: CCSS 1.NBT.A.1 and its Essential Elements (M.EE.1.NBT.1.a/b) for the access notes, and the MW4K sheet
"Counting Forward up to 120" (problems reworded and redrawn). Pictures: big number tracks across 100,
120-chart windows and bundles of 10 straws."""
import svg
from lessons import SBOX, choices, yes_no, _gd, coins_svg
from defs._g1_w10 import eq, eqs
from defs._k_w09 import trk, hwin, bundles

T = dict(cell=64, h=56, fs=26)
TENS = "{S} tens and {S} ones.\n"

from lessons import BOX

L = dict(
    id="G1_Count_on_to_120", warm_h=30, check_h=46,
    tools=["hundred", "rod", "cube", "numberline", "counters"],
    grade="Grade 1",
    title="Count on to 120",
    ican="I can count on to 120 from any number, and read and write the numbers.",
    ccss="1.NBT.A.1",
    wrm="Custom CCSS lesson · #6",
    warm_domains=["Place value", "Add", "Length", "Shapes"],
    warm=[
        dict(low=dict(q=f'Circle the coin worth more.{coins_svg([[1], [10]], sep=60, grade="Grade 1")}', a="10 dh", slide="Which coin is worth more: 1 dh or 10 dh?"),
             high=dict(q=f'Circle the group with more money.{coins_svg([[1, 1, 1, 1], [5]], sep=60, grade="Grade 1")}', a="5 dh (more than 4 dh)", slide="Which is more money: four 1 dh coins or one 5 dh coin?")),
        dict(low=dict(q=f'<p class="big">8 + 2 = {SBOX}</p>', a="10", slide="8 + 2 = ___"),
             high=dict(q=f'<p class="big">9 + 5 = {SBOX}</p>', a="14", slide="9 + 5 = ___")),
        dict(low=dict(q=f'Which is <b>taller</b>?{choices(["a door", "a chair"])}', a="a door", slide="Which is taller: a door or a chair?"),
             high=dict(q=f'Ali is taller than Omar. Sara is taller than Ali. Who is the <b>tallest</b>?{choices(["Ali", "Omar", "Sara"])}', a="Sara", slide="Ali is taller than Omar. Sara is taller than Ali. Who is the tallest?")),
        dict(low=dict(q=f'Which shape has <b>4</b> corners?{choices(["a triangle", "a square"])}', a="a square", slide="Which shape has 4 corners: a triangle or a square?"),
             high=dict(q=f'A pentagon has {SBOX} corners.', a="5", slide="A pentagon has ___ corners.")),
    ],
    prereq=[
        dict(q=f'Count on.<div class="vis">{trk([97, 98, 99, None], cell=50, h=48, fs=23)}</div>', a="100", slide="Count on: 97, 98, 99, ___"),
        dict(q=f'<p>Count on.</p><div class="vis">{trk([58, 59, None], cell=64, h=58, fs=28)}</div>', a="60", slide="Count on: 58, 59, ___"),
        dict(q=f'<p>Count the straws.</p><div class="vis">{bundles(10, loose=0, s=0.6, per=5)}</div>' + eq("{B}"), a="100", slide="10 bundles of 10 straws. Count in 10s: ___"),
    ],
    intro=dict(
        vocab=[("count on", "start at a number and say 1 more each time"), ("one hundred ___", "101 is one hundred one"), ("120 chart", "numbers 1 to 120 in rows of 10")],
        svg=hwin(91, rows=3, cols=10, cell=52, fs=21, shade=(100, 110, 120)),
        rule="After 100 the count goes on: 101, 102 ... 110 ... 120. The ones go 1 to 9 again, like 1 to 20.",
        stem="I start at ___. I count on: ___, ___, ___.",
    ),
    ido=[
        dict(prompt="Count on from 97.", svg=trk([97, 98, 99, None, None, None], **T), work=eq("After 99 comes {B}."), a="100, 101, 102",
             notes="DO: Finger on each box. SAY: '97, 98, 99, one hundred, one hundred one, one hundred two.' Point to the chart: 101 starts a new row, like 1."),
        dict(prompt="Count on from 107.", svg=trk([107, 108, 109, None, None, None], **T), work=eq("After 109 comes {B}."), a="110, 111, 112",
             notes="THINK ALOUD: '109, then a new ten: one hundred ten.' Show it on the 120 chart: 110 ends the row. Then 111, 112."),
        dict(prompt="Count the straws. Write the number.", svg=bundles(11, loose=4, s=0.75, per=11), work=eqs("{S} tens and {S} ones.", "The number is {B}."), a="11 tens and 4 ones. 114.",
             notes="DO: Count the bundles in tens: '10, 20 ... 100, 110.' Then count on the loose: '111, 112, 113, 114.' SAY: 'We write one hundred fourteen as 114.'"),
    ],
    wedo=[
        dict(prompt="Fill in the 120 chart.", svg=hwin(103, rows=2, cols=5, blanks=(104, 107, 113, 116), cell=58, fs=24), a="104, 107 · 113, 116",
             notes="Choral: read along each row. Partners: A points, B writes. ASK: 'What is under 104? 10 more: 114.'"),
        dict(prompt="Count on. Fill the missing numbers.", svg=trk([99, 100, None, None, 103, None], **T), a="101, 102, 104",
             notes="ASK: 'What comes after 100?' Say it slowly: 'one hundred one.' Then keep going."),
        dict(prompt="Circle “one hundred seven”.", work=choices([170, 107, 1007]), a="107",
             notes="SAY: 'One hundred: write 1 and 0 ... seven ones: 107.' ASK: 'What is 170?' (one hundred seventy, too big)."),
        dict(prompt="Start at 89. Count on 7. Write where you land.", svg=trk([89, None, None, None, None, None, None, None], cell=50, h=50, fs=22),
             work=eq("I land on {B}."), a="96",
             notes="Partners: count on, one finger up for each number: 90, 91 ... 96. ASK: 'Do we count 89?' (no, we start there)."),
    ],
    youdo=[
        dict(stars=1, prompt="Count on. Fill the track.", svg=trk([102, 103, None, None, None, 107], **T), a="104, 105, 106"),
        dict(stars=1, prompt="Count on to 120.", svg=trk([115, 116, None, None, None, None], **T), a="117, 118, 119, 120"),
        dict(stars=1, wide=True, prompt="Write the number.", work=eqs("one hundred twelve: {B}", "one hundred twenty: {B}", "one hundred five: {B}"), a="112 · 120 · 105"),
        dict(stars=2, prompt="Count back.", svg=trk([120, 119, None, None, None], **T), a="118, 117, 116"),
        dict(stars=2, wide=True, prompt="Count the straws. Write the number.", svg=bundles(10, loose=6, s=0.8, per=5), work=eqs("{S} tens and {S} ones.", "The number is {B}."), a="10 tens and 6 ones. 106."),
        dict(stars=2, prompt="Fill in the 120 chart.", svg=hwin(96, rows=3, cols=5, blanks=(98, 100, 107, 109, 118, 120), cell=58, fs=24),
             a="98, 100 · 107, 109 · 118, 120"),
        dict(stars=3, prompt="Tiny counts: “108, 109, 200.” Write the number after 109.", svg=trk([108, 109, 200], **T), work=eq("After 109 comes {B}."),
             a="After 109 comes 110, not 200."),
        dict(stars=3, prompt="Start at 100. Count on 10. Circle where you land.", work=choices([120, 109, 110, 111]), a="110"),
    ],
    exit=[
        dict(prompt="Count on from 96.", svg=trk([96, 97, None, None, None, None], cell=44, h=40, fs=21), a="98, 99, 100, 101"),
        dict(prompt="Count the straws. Write the number.", svg=bundles(11, loose=3, s=0.6, per=12), work=eq("The number is {B}."), a="113"),
    ],
)

# ---------- Custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 1.NBT.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The count does not stop at 100: we count on to 120 from any number, and read and write the numbers: “I start at ___. I count on: ___, ___, ___.”</p>
<div class="dnm"><b>Do not miss:</b> after 99 comes 100, after 109 comes 110 (not 200). One hundred seven is written 107, not 1007 or 170.</div>
<h4>Key model</h4><p>Number tracks, the 120 chart (rows of 10), and bundles of 10 straws for “how many”.</p>
<h4>Avoid</h4><p>Starting from 1 every time. Hundreds place value (later).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, place value, compare, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on to 100.</li><li>Cross a ten: after 59 is 60.</li><li>10 tens = 100.</li></ul>
<div class="dnm"><b>Gate:</b> if the count to 100 is not secure, stay there: count 50 to 100 on the hundred square first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count on</b> = start at a number and say 1 more each time</li><li><b>one hundred ___</b> = 101 is one hundred one</li><li><b>120 chart</b> = numbers 1 to 120 in rows of 10</li></ul>
<h4>Teacher words</h4><ul><li>“Start at ___. Count on.”</li><li>“What comes after 109? Say it slowly.”</li><li>“How do we write one hundred seven?”</li></ul>
<h4>Routine</h4><p>Finger on the box, say it, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count on across 100 on a track.</li><li>Show the 120 chart: 101 starts a new row.</li><li>Cross 110 slowly.</li><li>Count bundles in tens, then count on the ones; write the numeral.</li></ol>
<h4>Watch for</h4><ul><li><b>After 109 says 200:</b> “109, then a new ten: one hundred ten.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A chooses a start under 120, B counts on 5. Swap.</p>
<h4>Watch for</h4><ul><li><b>Writes 1007 for one hundred seven:</b> “100 has 3 digits. The 7 goes in the ones: 107.”</li><li><b>Counts the start number:</b> “We start at 89. The first count is 90.”</li></ul>
<p>We Do 1 is partly worked: 98, 99, 100, 101 are on the track. Students count on and write 102 and 103.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 120 chart and bundles on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: count on across 100 and 110 on tracks, and write the number. Leave Tiny and “count on 10” until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>96, 97, 98, 99, 100, 101. Shows: counts on across 100.</li><li>11 bundles and 3: 113. Shows: writes the number for a set of objects.</li></ul>
<h4>Show call</h4><p>Show 101, 110 and 111. “Which one is one hundred ten? How do you know?” (110: it comes after 109 on the 120 chart.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I start at ___. I count on: ___, ___, ___.” “___ tens and ___ ones. The number is ___.”</p><h4>Support</h4><p>A 120 chart, bundles of straws and number tracks. EE access: count on in 1s with a track; match a set of up to 10 objects to its numeral.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, a ten frame and a number track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count on from 97 to 100.",
        steps=["Touch 97, 98, 99.", "Say the number after 99.", "Write 100."],
        tools=[{"k": "numbertrack", "from": 97, "to": 100, "hide": [100], "marker": 97}, {"k": "hundred", "end": 100, "window": [91, 100], "hide": [100]}],
        point="Each number is 1 more than the one before, so after 99 comes 100: 9 tens and 9 ones and 1 more make 10 tens.", say="“97, 98, 99 ...”", ell="Stretch “one hun-dred”.", tier2="Point on a hundred square.",
        watch="Saying 910. Response: “After 99 comes one hundred.”", stuck="Gate: if the count to 100 is shaky, practice 50 to 100 first."),
    _gd(intro="In this problem we find the number after 59.",
        steps=["Find 59.", "Count on 1: a new ten.", "Say: “After 59 comes 60.”"],
        tools=[{"k": "numbertrack", "from": 57, "to": 60, "hide": [60], "marker": 57}, {"k": "hundred", "end": 100, "window": [51, 60], "hide": [60]}],
        point="After 9 ones the next 1 makes a new ten, so 59 is followed by 60.", say="“What comes after 59?”", ell="Frame: “After 59 comes 60.”", tier2="Count on a track: 57, 58, 59, 60.",
        watch="Saying 50. Response: “59, then a new ten: sixty.”"),
    _gd(intro="In this problem we count 10 tens.",
        steps=["Point to each bundle.", "Count the tens: 10, 20, 30 ... 100.", "Write 100."],
        tools=[{"k": "bundles", "tens": 10, "ones": 0}, {"k": "hundred", "end": 100, "multiples": 10}],
        point="10 groups of 10 make 100, so 10 tens = 100.", say="“Count the tens: 10, 20 ... 100.”", ell="Choral count in tens.", tier2="Count 10 real bundles.",
        watch="Writing 10. Response: “10 tens. Count in tens.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: count on, one hundred ___, 120 chart.", point="The 1 to 9 pattern repeats after 100 and after 110.", ell="Pre-teach 3 words: count on, one hundred ___, 120 chart. Read 101 to 105 chorally.",
                       student="“I start at ___. I count on: ___, ___, ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: count on in 1s with a finger on a track; start at 1 to 30 if needed, then 95 to 105.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count on from 97, past 100.",
        steps=["Start at 97. Touch 98, 99.", "Say: “After 99 comes 100.”", "Count on: one hundred one, one hundred two.", "Write 100, 101, 102."],
        tools=[{"k": "numbertrack", "from": 97, "to": 102, "hide": [100, 101, 102], "marker": 97}, {"k": "hundred", "end": 120, "window": [91, 120], "hide": [100, 101, 102]}],
        point="After 100 the count goes on: 101, 102, 103. Each step is still 1 more.", say="“99, one hundred, one hundred one.”", student="“After 99 comes 100.”", ell="Read each number aloud; students echo.",
        tier2="Move a counter along a printed track.", watch="Writing 910 or 200. Response: “After 99 comes one hundred: 100.”"),
    _gd(intro="In this problem we count on from 107, past 110.",
        steps=["Start at 107. Touch 108, 109.", "Say: “After 109 comes 110.”", "Count on: 111, 112.", "Write 110, 111, 112."],
        tools=[{"k": "numbertrack", "from": 107, "to": 112, "hide": [110, 111, 112], "marker": 107}, {"k": "hundred", "end": 120, "window": [101, 120], "hide": [110, 111, 112]}],
        point="After 109 comes 110: 10 tens and 9 ones and 1 more make 11 tens.", say="“109, then a new ten: one hundred ten.”", student="“After 109 comes 110.”", ell="Stretch “one hundred TEN”.",
        tier2="Show the 120 chart: 110 ends the row.", watch="Saying 200. Response: “1 more than 109 is 110.”"),
    _gd(intro="In this problem we count the straws: tens, then ones.",
        steps=["Count the bundles in tens: 10, 20 ... 110.", "Count on the ones: 111, 112, 113, 114.", "Say: “11 tens and 4 ones. The number is 114.”", "Write 114."],
        tools=[{"k": "bundles", "tens": 11, "ones": 4}, {"k": "hundred", "end": 120, "window": [101, 120], "hide": [114]}],
        point="Each bundle is 10 straws, so 11 bundles are 110 and 4 more straws make 114.", say="“10, 20 ... 110. Then 111, 112, 113, 114.”", student="“11 tens and 4 ones. The number is 114.”",
        ell="Point: “bundle, ten” and “straw, one”.",
        tier2="EE access: count 4 loose straws and match to the numeral 4 first.", watch="Writing 1104. Response: “One hundred fourteen has 3 digits: 114.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we fill the gaps in the 120 chart.",
        steps=["Read along each row: count on 1.", "Fill 104 and 107.", "Look up: 113 is under 103.", "Fill 113 and 116."],
        tools=[{"k": "hundred", "end": 120, "window": [101, 120], "hide": [104, 107, 113, 116]}],
        point="Across a row each number is 1 more; down a column each number is 10 more.", say="“What is under 104? 10 more.”", student="“The missing numbers are 104 and 107.”", ell="Read along each row together.",
        tier2="Give a full 120 chart to copy from.", watch="Writing 1013 for 113. Response: “One hundred thirteen: 113.”"),
    _gd(intro="In this problem we count on from 99, past 100.",
        steps=["Start at 99. Touch 100.", "Say: “After 100 comes 101.”", "Count on: 102. Then 103.", "Write 101, 102, 104."],
        tools=[{"k": "numbertrack", "from": 99, "to": 104, "hide": [101, 102, 104], "marker": 99}, {"k": "hundred", "end": 120, "window": [91, 110], "hide": [101, 102, 104]}],
        point="After 100 the ones count 1 to 9 again: 101, 102, 103, just like 1, 2, 3.", say="“What comes after 100?”", student="“After 100 comes 101.”", ell="Choral: “one hundred one, one hundred two.”",
        tier2="Point to each box while counting.", watch="Writing 1001. Response: “101 has 3 digits: 1 hundred, 0 tens, 1 one.”"),
    _gd(intro="In this problem we find one hundred seven: 107.",
        steps=["Say: one hundred is 1, 0.", "7 ones go in the ones place.", "Circle 107."],
        tools=[{"k": "bundles", "tens": 10, "ones": 7}, {"k": "hundred", "end": 120, "window": [101, 120]}],
        point="“One hundred seven” is 100 and 7 more, so we write 1 hundred, 0 tens, 7 ones: 107.", say="“One hundred: 1, 0. Seven ones: 107.”", student="“One hundred seven is 107.”", ell="Say each choice aloud.",
        tier2="Forced choice between 107 and 170 only.", watch="Circling 1007. Response: “107 has 3 digits.”"),
    _gd(intro="In this problem we start at 89. We count on 7.",
        steps=["Put your finger on 89.", "Count on 7: 90, 91 ... 96.", "Raise 1 finger for each number.", "Say: “I land on 96.”"],
        tools=[{"k": "numbertrack", "from": 89, "to": 96, "hide": [90, 91, 92, 93, 94, 95, 96], "marker": 89}, {"k": "numberline", "from": 89, "to": 96, "labels": [89], "marks": [89, {"at": 96, "show": "?"}], "answer": 96}],
        point="Count on 7 means 7 jumps of 1 from 89: each jump is 1 more, so we land on 96.", say="“Start at 89. Do not count 89.”", student="“I land on 96.”", ell="Teach “land on”.", tier2="Raise one finger for each count.", watch="Writing 95 (counting 89). Response: “The first jump is to 90.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count on from 103. The track ends at 107.",
        steps=["Read 102, 103.", "Count on: 104, 105, 106.", "Check: after 106 comes 107."],
        tools=[{"k": "numbertrack", "from": 102, "to": 107, "hide": [104, 105, 106], "marker": 102}, {"k": "hundred", "end": 120, "window": [101, 110], "hide": [104, 105, 106]}],
        point="Each box is 1 more than the box before, so the ones go up by 1 each time.", ell="Read each number aloud first.", tier2="Move a counter on a printed track.", tell="“Your last number must fit before 107.”", watch="Writing 1004. Response: “One hundred four: 104.”"),
    _gd(intro="In this problem we count on from 115 to 120.",
        steps=["Read 115, 116.", "Count on: 117, 118, 119.", "Say: “After 119 comes 120.”"],
        tools=[{"k": "numbertrack", "from": 115, "to": 120, "hide": [117, 118, 119, 120], "marker": 115}, {"k": "hundred", "end": 120, "window": [111, 120], "hide": [117, 118, 119, 120]}],
        point="1 more each time: 117, 118, 119, then 120 is 12 tens.", ell="Choral: “one hundred seventeen ...”", tier2="Use the 120 chart.", tell="“The last box is 120.”", watch="Writing 1110 for 120. Response: “After 119 comes one hundred twenty.”"),
    _gd(intro="In this problem we write numbers from words: one hundred ___.",
        steps=["Read the words aloud.", "One hundred: write 1 first.", "Write the tens and ones.", "Find each number on the 120 chart."],
        tools=[{"k": "hundred", "end": 120, "window": [101, 120]}, {"k": "bundles", "tens": 11, "ones": 2}],
        point="“One hundred twelve” is 100 and 12 more, so we write 112.", ell="Read the words together; point to “hundred”.", tier2="Give a 120 chart to find each number.",
        tell="“Every number here has 3 digits.”",
        watch="one hundred five: 1005 or 150. Response: “No tens: 105.”"),
    _gd(intro="In this problem we count back from 120.",
        steps=["Start at 120. Touch 119.", "Count back: 118, 117, 116.", "The numbers get smaller."],
        tools=[{"k": "numbertrack", "from": 116, "to": 120, "hide": [116, 117, 118], "marker": 120}, {"k": "hundred", "end": 120, "window": [111, 120], "hide": [116, 117, 118]}],
        point="★★ Count back is 1 less each time: 119, 118, 117.", ell="Point down: “count back.”", tier2="Move a counter back on the 120 chart.", tell="“Count back: the numbers get smaller.”", watch="Writing 121. Response: “Count back, not on.”"),
    _gd(intro="In this problem we count the straws: tens, then ones.",
        steps=["Count the bundles in tens: 10, 20 ... 100.", "Count on the ones: 101 ... 106.", "Say: “10 tens and 6 ones. The number is 106.”"],
        tools=[{"k": "bundles", "tens": 10, "ones": 6}, {"k": "hundred", "end": 120, "window": [101, 110], "hide": [106]}],
        point="★★ 10 bundles of 10 are 100; 6 more straws make 106.", ell="Frame: “10 tens and 6 ones. The number is 106.”", tier2="EE access: count the 6 loose straws first.",
        tell="“10 bundles is 100.”", watch="Writing 16. Response: “10 bundles is 100, not 10.”"),
    _gd(intro="In this problem we fill the gaps in the 120 chart.",
        steps=["Read along a row: count on 1.", "Down a column is 10 more.", "Fill each gap."],
        tools=[{"k": "hundred", "end": 120, "window": [91, 120], "hide": [98, 100, 107, 109, 118, 120]}],
        point="★★ Down a column is 10 more because each row has 10 numbers.", ell="Teach “row” (across) and “column” (down).", tier2="Give a full 120 chart.", tell="“Look above or beside each gap.”", watch="Writing 1010 for 100. Response: “After 99 comes 100.”"),
    _gd(intro="In this problem we find the number after 109.",
        steps=["Count on: 108, 109.", "Say: “After 109 comes 110.”", "Is 200 one more than 109? No.", "Write 110."],
        tools=[{"k": "numbertrack", "from": 108, "to": 110, "hide": [110], "marker": 108}, {"k": "hundred", "end": 120, "window": [101, 120], "hide": [110]}],
        point="★★★ 1 more than 109 is 110, not 200: only 1 more straw is added, so the number grows by 1.", ell="Frame: “Tiny is wrong. After 109 comes 110.”", tier2="Point on the chart: 109, 110.", tell="“Is 200 just 1 more?”", watch="Agreeing. Response: “Find 109 on the chart. What is next?”", reveals="Knows 110 follows 109. Skip if overloaded."),
    _gd(intro="In this problem we start at 100. We count on 10.",
        steps=["Put your finger on 100.", "Count on 10: 101, 102 ... 110.", "Raise 1 finger for each number.", "Circle 110."],
        tools=[{"k": "numbertrack", "from": 100, "to": 110, "hide": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110], "marker": 100}, {"k": "hundred", "end": 120, "window": [91, 120]}],
        point="★★★ Count on 10 from 100 is 10 jumps of 1, the same as 1 more ten: 110.", ell="Read the choices aloud.", tier2="Raise 10 fingers while counting.", tell="“Do not count 100. Start counting at 101.”", watch="Circling 109 or 111. Response: “Count again, one finger each.”", reveals="Counts on a set number. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count on from 96, past 100.",
        steps=["Read 96, 97.", "Count on: 98, 99, 100, 101.", "Write each number."],
        tools=[{"k": "numbertrack", "from": 96, "to": 101, "hide": [98, 99, 100, 101], "marker": 96}, {"k": "hundred", "end": 120, "window": [91, 110], "hide": [98, 99, 100, 101]}],
        point="Count on across 100: 98, 99, 100, 101. Each step is 1 more, also across 100.", reveals="98, 99, 100, 101. Students who write 910 or 1001 need tomorrow's practice.", ell="Read aloud.",
        tier2="Read aloud; allow the track only.", watch="Writing 910. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we count the straws: tens, then ones.",
        steps=["Count the bundles in tens: 10, 20 ... 110.", "Count on the ones: 111, 112, 113.", "Write 113."],
        tools=[{"k": "bundles", "tens": 11, "ones": 3}, {"k": "hundred", "end": 120, "window": [101, 120], "hide": [113]}],
        point="11 bundles of 10 are 110; 3 more straws make 113.", reveals="113. Counts tens past 100 and writes the numeral.", ell="Read aloud; point to bundles and straws.",
        tier2="EE access: count the 3 loose straws and match the numeral.", watch="Writing 1103 or 23. Note it for tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q='<p class="big">6 + 4 =</p>', a="10", slide="6 + 4 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the tens and ones.<div class="vis">{svg.base10(4, 3)}</div><p class="frame">{BOX} tens</p><p class="frame">{BOX} ones</p>', a="4 tens 3 ones (43)",
         slide="Count the tens and ones. ___ tens ___ ones", strand="Place value", when="last month", calc=False),
    dict(q=f'Circle the <b>greatest</b> number.{choices([46, 64, 40])}', a="64", slide="Circle the greatest number: 46, 64, 40.", strand="Compare", when="last week", calc=False),
    dict(q='<p class="big">13 − 5 =</p>', a="8", slide="13 − 5 = ___", strand="Subtract", when="last term", calc=True),
]
L["student_intro"] = "In this lesson we will count on to 120. We will read and write the numbers."

# ---------- Visual / concrete support cards (Tim, 26 Nov): one per problem, pre-loaded tools ----------
def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)
def _trk(a, b, hide, m=None): return {"k": "numbertrack", "from": a, "to": b, "hide": hide, "marker": a if m is None else m}
def _hw(a, b, hide=()): return {"k": "hundred", "end": 120, "window": [a, b], "hide": list(hide)}
_SUP = {
 "prereq": [
  _sup(["Put 99 on a bead string: 9 tens and 9 ones.", "Push 1 more bead across.", "Now there are 10 full tens: 100."],
       ["Draw a track 97, 98, 99, box.", "Draw a jump of 1 to the box. Write 100."],
       "“99 and 1 more makes 10 tens. That is 100.”", [_trk(97, 100, [100]), {"k": "bundles", "tens": 9, "ones": 9}]),
  _sup(["Show 5 bundles and 9 straws: 59.", "Add 1 straw: now 10 loose straws.", "Bundle them: 6 tens, 60."],
       ["Draw 5 tens sticks and 9 dots.", "Draw 1 more dot. Circle 10 dots as a new ten."],
       "“10 ones make a new ten. 59, 60.”", [{"k": "bundles", "tens": 5, "ones": 9}, _trk(57, 60, [60])]),
  _sup(["Lay out 10 bundles of 10 straws.", "Touch each bundle: 10, 20 ... 100."],
       ["Draw 10 tens sticks.", "Write 10, 20 ... 100 under them."],
       "“Each bundle is 10. 10 bundles are 100.”", [{"k": "bundles", "tens": 10, "ones": 0}, {"k": "hundred", "end": 100, "multiples": 10}]),
 ],
 "ido": [
  _sup(["Walk a counter along a floor track 97 to 102.", "Say each number as you step."],
       ["Draw a number line 97 to 102.", "Draw 5 jumps of 1. Write 100, 101, 102."],
       "“Each step is 1 more. After 99 comes 100.”", [_trk(97, 102, [100, 101, 102]), {"k": "numberline", "from": 97, "to": 102, "labels": [97, 98, 99], "jumps": [[99, 100, "+1"], [100, 101, "+1"], [101, 102, "+1"]]}]),
  _sup(["Show 10 bundles and 9 straws: 109.", "Add 1 straw. Bundle the 10 loose: 11 tens, 110.", "Add 1, then 1 more: 111, 112."],
       ["Draw a track 107 to 112.", "Shade 110: a new ten."],
       "“109 and 1 more is a new ten: 110.”", [{"k": "bundles", "tens": 10, "ones": 9}, _trk(107, 112, [110, 111, 112])]),
  _sup(["Put out 11 bundles and 4 straws.", "Count bundles: 10, 20 ... 110.", "Count on the straws: 111, 112, 113, 114."],
       ["Draw 11 tens sticks and 4 dots.", "Write 110 under the sticks, then 114."],
       "“Tens first, then ones. 110 and 4 is 114.”", [{"k": "bundles", "tens": 11, "ones": 4}, _hw(101, 120, [114])]),
 ],
 "wedo": [
  _sup(["Lay number cards 103 to 107 and 113 to 117 in 2 rows.", "Turn over 104, 107, 113, 116.", "Say the row; name each hidden card."],
       ["Draw the 2 rows of 5.", "Draw an arrow down from 103 to 113: 10 more."],
       "“Along a row is 1 more. Down is 10 more.”", [_hw(101, 120, [104, 107, 113, 116])]),
  _sup(["Show 10 bundles: 100.", "Add 1 straw at a time: 101, 102, 103, 104."],
       ["Draw a track 99 to 104.", "Jump 1 each box and write the number."],
       "“After 100 the ones go 1, 2, 3 again.”", [{"k": "bundles", "tens": 10, "ones": 0}, _trk(99, 104, [101, 102, 104])]),
  _sup(["Show 10 bundles and 7 straws.", "Say: one hundred and seven ones.", "Put digit cards 1, 0, 7 under the hundred, tens and ones."],
       ["Draw 10 tens sticks and 7 dots.", "Write 107 under them."],
       "“No loose tens, so the tens digit is 0: 107.”", [{"k": "bundles", "tens": 10, "ones": 7}, _hw(101, 110)]),
  _sup(["Put a counter on 89 on a floor track.", "Step 7 times. Raise a finger each step.", "Stop: 96."],
       ["Draw a number line 89 to 96.", "Draw 7 jumps of 1. Write 96 at the end."],
       "“We start on 89. The first jump lands on 90.”", [_trk(89, 96, [90, 91, 92, 93, 94, 95, 96]), {"k": "numberline", "from": 89, "to": 96, "labels": [89], "jumps": [[89, 90, "1"], [90, 91, "2"], [91, 92, "3"], [92, 93, "4"], [93, 94, "5"], [94, 95, "6"], [95, 96, "7"]]}]),
 ],
 "youdo": [
  _sup(["Show 10 bundles and 2 straws: 102.", "Add 1 straw at a time; say 103 ... 107."],
       ["Draw a track 102 to 107.", "Write each number 1 more."],
       "“Each box is 1 more straw.”", [{"k": "bundles", "tens": 10, "ones": 2}, _trk(102, 107, [104, 105, 106])]),
  _sup(["Show 11 bundles and 5 straws: 115.", "Add straws: 116 ... 119.", "Add 1 more and bundle the 10 loose: 12 tens, 120."],
       ["Draw a track 115 to 120.", "Shade 120: 12 tens."],
       "“119 and 1 more is a new ten: 120.”", [{"k": "bundles", "tens": 11, "ones": 5}, _trk(115, 120, [117, 118, 119, 120])]),
  _sup(["For each number word, build it: 11 bundles and 2; 12 bundles; 10 bundles and 5.", "Put digit cards under each one."],
       ["Draw tens sticks and dots for each number.", "Write 112, 120, 105."],
       "“How many tens? How many ones? Write them.”", [{"k": "bundles", "tens": 11, "ones": 2}, {"k": "bundles", "tens": 12, "ones": 0}, {"k": "bundles", "tens": 10, "ones": 5}]),
  _sup(["Show 12 bundles: 120.", "Take away 1 straw at a time (open a bundle): 119, 118, 117, 116."],
       ["Draw a number line 115 to 120.", "Draw jumps back of 1 from 120."],
       "“Count back: 1 less each time.”", [_trk(120, 116, [118, 117, 116], 120), {"k": "numberline", "from": 115, "to": 120, "labels": [120, 119], "jumps": [[120, 119, "−1"], [119, 118, "−1"], [118, 117, "−1"], [117, 116, "−1"]]}]),
  _sup(["Put out 10 bundles and 6 straws.", "Count bundles: 10 ... 100. Count on: 101 ... 106."],
       ["Draw 10 tens sticks and 6 dots.", "Write 100, then 106."],
       "“10 tens are 100. 6 more is 106.”", [{"k": "bundles", "tens": 10, "ones": 6}, _hw(101, 110, [106])]),
  _sup(["Lay number cards 96 to 120 in rows of 10.", "Turn over 98, 100, 107, 109, 118, 120.", "Name each hidden card from its neighbours."],
       ["Draw the 3 rows of 5.", "Draw arrows: across is 1 more, down is 10 more."],
       "“Look beside it: 1 more. Look above it: 10 more.”", [_hw(91, 120, [98, 100, 107, 109, 118, 120])]),
  _sup(["Show 10 bundles and 9 straws: 109.", "Add 1 straw. Bundle the loose 10: 110.", "Is that 200 straws? No."],
       ["Draw a track 108, 109, box.", "Write 110 in the box: 1 jump of 1."],
       "“1 more straw. The number grows by 1, not 91.”", [{"k": "bundles", "tens": 10, "ones": 9}, _trk(108, 110, [110])]),
  _sup(["Show 10 bundles: 100.", "Add 10 straws one at a time, a finger each.", "Bundle them: 11 tens, 110."],
       ["Draw a number line 100 to 110.", "Draw 10 jumps of 1. Then 1 jump of 10 on top."],
       "“10 ones make 1 more ten: 110.”", [{"k": "bundles", "tens": 10, "ones": 0}, {"k": "numberline", "from": 100, "to": 110, "labels": [100], "marks": [{"at": 110, "show": "?"}], "jumps": [[100, 110, "+10"]]}]),
 ],
 "exit": [
  _sup(["Walk a counter on a floor track 96 to 101.", "Say each number."],
       ["Draw a number line 96 to 101.", "Draw 4 jumps of 1 from 97."],
       "“Each step is 1 more, also past 100.”", [_trk(96, 101, [98, 99, 100, 101])]),
  _sup(["Put out 11 bundles and 3 straws.", "Count bundles: 10 ... 110. Count on: 111, 112, 113."],
       ["Draw 11 tens sticks and 3 dots.", "Write 110, then 113."],
       "“Tens first, then ones: 113.”", [{"k": "bundles", "tens": 11, "ones": 3}, _hw(101, 120, [113])]),
 ],
}
for _k, _cards in _SUP.items():
    assert len(_cards) == len(L[_k]), _k
    for _p, _c in zip(L[_k], _cards): _p["guide"] = _p.get("guide", "") + _c

L["warm4_guides"] = [
    _gd(intro="In this box we add 6 and 4.", steps=["Show 6 on a ten frame.", "Add 4 more counters.", "The frame is full: write 10."],
        point="6 and 4 fill a ten frame, so 6 + 4 = 10: a bond to 10.", ell="Frame: “6 + 4 = ___.”", tier2="Use a ten frame and counters.",
        watch="Answer 9 or 11 (counting slip). Response: “Fill the frame. Is it full?”",
        tools=[{"k": "tenframe", "count": 6, "count2": 4}],
        support=dict(concrete=["Put 6 red counters on a ten frame.", "Add 4 yellow.", "The frame is full: 10."],
                     visual=["Draw a ten frame.", "Dot 6, then 4 more. Count: 10."],
                     say="“6 and 4 make a full ten.”", tools=[{"k": "tenframe", "count": 6, "count2": 4}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 10, "+4"]]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods: 10, 20, 30, 40.", "Count the cubes: 1, 2, 3.", "Write 4 tens and 3 ones."],
        point="Each rod is 10 cubes, so 4 rods are 40; 3 ones more make 43.", ell="Frame: “___ tens and ___ ones.”", tier2="Build 43 with real rods and cubes.",
        watch="Writing 7 (counting rods as ones). Response: “Each rod is a ten.”",
        tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 43}],
        support=dict(concrete=["Build 43 with 4 rods and 3 cubes.", "Lay 10 cubes next to a rod: the same.", "Count rods in 10s, cubes in 1s."],
                     visual=["Draw 4 sticks and 3 dots.", "Write 40 under the sticks, 3 under the dots."],
                     say="“A rod is 10. 4 rods are 4 tens.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 43}, {"k": "bundles", "tens": 4, "ones": 3}])),
    _gd(intro="In this box we find the greatest number.", steps=["Look at the tens first.", "64 has 6 tens. 46 has 4, 40 has 4.", "Circle 64."],
        point="Tens are worth more than ones, so the most tens is the greatest.", ell="Frame: “___ is the greatest.”", tier2="Build each number with bundles.",
        watch="Circling 46 (looking at the 6 ones). Response: “Compare the tens first.”",
        tools=[{"k": "bundles", "tens": 6, "ones": 4}, {"k": "numberline", "from": 40, "to": 70, "step": 1, "labels": [40, 50, 60, 70], "marks": [40, 46, 64]}],
        support=dict(concrete=["Build 46, 64 and 40 with bundles.", "Line up the bundles.", "64 has the most tens."],
                     visual=["Draw a number line 40 to 70.", "Mark 40, 46, 64. The one furthest right is greatest."],
                     say="“More tens means a bigger number.”", tools=[{"k": "bundles", "tens": 6, "ones": 4}, {"k": "bundles", "tens": 4, "ones": 6}, {"k": "numberline", "from": 40, "to": 70, "labels": [40, 50, 60, 70], "marks": [40, 46, 64]}])),
    _gd(intro="In this box we subtract 5 from 13.", steps=["Show 13: a full ten frame and 3.", "Take away the 3. Then take away 2 more.", "Write 8."],
        point="13 − 5: take 3 to get to 10, then 2 more. 5 is 3 and 2.", ell="Frame: “13 − 5 = ___.”", tier2="Use 13 counters on two ten frames.",
        watch="Answer 9 (counting 13 as the first step back). Response: “Take away 1 counter for each count.”",
        tools=[{"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 13, "jumps": [[13, 10, "−3"], [10, 8, "−2"]]}],
        support=dict(concrete=["Put 13 counters on two ten frames.", "Take 3 off the small frame.", "Take 2 off the full frame. Count: 8."],
                     visual=["Draw a number line 0 to 13.", "Jump back 3 to 10, then 2 to 8."],
                     say="“5 is 3 and 2. Back to 10, then 2 more.”", tools=[{"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 13, "jumps": [[13, 10, "−3"], [10, 8, "−2"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 10, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 4], "answer": 10}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 43}, {"k": "bundles", "tens": 4, "ones": 3}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 6, "ones": 4}, {"k": "numberline", "from": 40, "to": 70, "step": 1, "labels": [40, 50, 60, 70], "marks": [40, 46, 64]}, {"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 13, "jumps": [[13, 10, "−3"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 13, "parts": [5, "?"], "answer": 8}],
    ],
    "prereq": [
        [{"k": "hundred", "end": 100, "window": [91, 100], "hide": [100]}, {"k": "numberline", "from": 90, "to": 100, "step": 1, "labels": "ends", "marks": [100]}, {"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 100, "window": [51, 60], "hide": [60]}, {"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "ends", "marks": [60]}, {"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}],
        [{"k": "hundred", "end": 100, "multiples": 10}, {"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "bundles", "tens": 10, "ones": 0}],
    ],
    "ido": [
        [{"k": "hundred", "end": 120, "window": [91, 120], "hide": [100, 101, 102]}, {"k": "numberline", "from": 97, "to": 102, "labels": [97, 98, 99], "jumps": [[99, 100, "+1"], [100, 101, "+1"], [101, 102, "+1"]]}, {"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [101, 120], "hide": [110, 111, 112]}, {"k": "numberline", "from": 100, "to": 120, "step": 1, "labels": "ends", "marks": [110, 111, 112]}, {"k": "base10", "a": 110, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [101, 120], "hide": [114]}, {"k": "numberline", "from": 100, "to": 120, "step": 1, "labels": "ends", "marks": [114]}, {"k": "base10", "a": 114, "op": "show", "cols": ["H", "T", "O"]}],
    ],
    "wedo": [
        [{"k": "hundred", "end": 120, "window": [101, 120], "hide": [104, 107, 113, 116]}, {"k": "numberline", "from": 100, "to": 120, "step": 1, "labels": "ends", "marks": [104, 107, 113, 116]}, {"k": "base10", "a": 104, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [91, 110], "hide": [101, 102, 104]}, {"k": "numberline", "from": 90, "to": 110, "step": 1, "labels": "ends", "marks": [101, 102, 104]}, {"k": "base10", "a": 101, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [101, 120]}, {"k": "numberline", "from": 100, "to": 120, "step": 1, "labels": "ends"}, {"k": "base10", "a": 107, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 100, "shade": [89]}, {"k": "numberline", "from": 89, "to": 96, "labels": [89], "marks": [89, {"at": 96, "show": "?"}], "answer": 96}, {"k": "bundles", "tens": 8, "ones": 9}],
    ],
    "youdo": [
        [{"k": "numbertrack", "from": 102, "to": 107, "hide": [104, 105, 106], "marker": 102}, {"k": "hundred", "end": 120, "window": [101, 110], "hide": [104, 105, 106]}, {"k": "numberline", "from": 100, "to": 110, "step": 1, "labels": "ends", "marks": [104, 105, 106]}],
        [{"k": "hundred", "end": 120, "window": [111, 120], "hide": [117, 118, 119, 120]}, {"k": "numberline", "from": 110, "to": 120, "step": 1, "labels": "ends", "marks": [117, 118, 119, 120]}, {"k": "base10", "a": 117, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [101, 120]}, {"k": "numberline", "from": 100, "to": 120, "step": 1, "labels": "ends"}, {"k": "base10", "a": 112, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [111, 120], "hide": [116, 117, 118]}, {"k": "numberline", "from": 115, "to": 120, "labels": [120, 119], "jumps": [[120, 119, "−1"], [119, 118, "−1"], [118, 117, "−1"], [117, 116, "−1"]]}, {"k": "base10", "a": 116, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [101, 110], "hide": [106]}, {"k": "numberline", "from": 100, "to": 110, "step": 1, "labels": "ends", "marks": [106]}, {"k": "base10", "a": 106, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [91, 120], "hide": [98, 100, 107, 109, 118, 120]}, {"k": "numberline", "from": 90, "to": 120, "step": 1, "labels": "ends", "marks": [98, 100, 107, 109, 118, 120]}, {"k": "base10", "a": 98, "op": "show", "cols": ["T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [101, 120], "hide": [110]}, {"k": "numberline", "from": 100, "to": 120, "step": 1, "labels": "ends", "marks": [110]}, {"k": "base10", "a": 110, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [91, 120]}, {"k": "numberline", "from": 100, "to": 110, "labels": [100], "marks": [{"at": 110, "show": "?"}], "jumps": [[100, 110, "+10"]]}, {"k": "base10", "a": 100, "b": 10, "op": "+", "cols": ["T", "O"]}],
    ],
    "exit": [
        [{"k": "hundred", "end": 120, "window": [91, 110], "hide": [98, 99, 100, 101]}, {"k": "numberline", "from": 90, "to": 110, "step": 1, "labels": "ends", "marks": [98, 99, 100, 101]}, {"k": "base10", "a": 98, "op": "show", "cols": ["T", "O"]}],
        [{"k": "hundred", "end": 120, "window": [101, 120], "hide": [113]}, {"k": "numberline", "from": 100, "to": 120, "step": 1, "labels": "ends", "marks": [113]}, {"k": "base10", "a": 113, "op": "show", "cols": ["H", "T", "O"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 6, "count2": 4}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 10, "+4"]]}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}),
        ({"k": "bundles", "tens": 6, "ones": 4}, {"k": "numberline", "from": 40, "to": 70, "labels": [40, 50, 60, 70], "marks": [40, 46, 64]}),
        ({"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 13, "jumps": [[13, 10, "−3"], [10, 8, "−2"]]}),
    ],
    "prereq": [
        ({"k": "numbertrack", "from": 97, "to": 100, "hide": [100], "marker": 97}, {"k": "bundles", "tens": 9, "ones": 9}),
        ({"k": "bundles", "tens": 5, "ones": 9}, {"k": "bundles", "tens": 6, "ones": 0}),
        ({"k": "bundles", "tens": 10, "ones": 0}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}),
    ],
    "ido": [
        ({"k": "numbertrack", "from": 97, "to": 102, "hide": [100, 101, 102], "marker": 97}, {"k": "numberline", "from": 97, "to": 102, "labels": [97, 98, 99], "jumps": [[99, 100, "+1"], [100, 101, "+1"], [101, 102, "+1"]]}),
        ({"k": "bundles", "tens": 10, "ones": 9}, {"k": "numbertrack", "from": 107, "to": 112, "hide": [110, 111, 112], "marker": 107}),
        ({"k": "bundles", "tens": 11, "ones": 4}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 114}),
    ],
    "wedo": [
        ({"k": "hundred", "end": 120, "window": [101, 120], "hide": [104, 107, 113, 116]}, {"k": "numberline", "from": 100, "to": 120, "step": 1, "labels": "ends", "marks": [104, 107, 113, 116]}),
        ({"k": "bundles", "tens": 10, "ones": 0}, {"k": "numbertrack", "from": 99, "to": 104, "hide": [101, 102, 104], "marker": 99}),
        ({"k": "bundles", "tens": 10, "ones": 7}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 107}),
        ({"k": "numbertrack", "from": 89, "to": 96, "hide": [90, 91, 92, 93, 94, 95, 96], "marker": 89}, {"k": "numberline", "from": 89, "to": 96, "labels": [89], "jumps": [[89, 90, "1"], [90, 91, "2"], [91, 92, "3"], [92, 93, "4"], [93, 94, "5"], [94, 95, "6"], [95, 96, "7"]]}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 10, "ones": 2}, {"k": "numbertrack", "from": 102, "to": 107, "hide": [104, 105, 106], "marker": 102}),
        ({"k": "bundles", "tens": 11, "ones": 5}, {"k": "numbertrack", "from": 115, "to": 120, "hide": [117, 118, 119, 120], "marker": 115}),
        ({"k": "bundles", "tens": 11, "ones": 2}, {"k": "bundles", "tens": 12, "ones": 0}),
        ({"k": "bundles", "tens": 11, "ones": 6}, {"k": "numberline", "from": 115, "to": 120, "labels": [120, 119], "jumps": [[120, 119, "−1"], [119, 118, "−1"], [118, 117, "−1"], [117, 116, "−1"]]}),
        ({"k": "bundles", "tens": 10, "ones": 6}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 106}),
        ({"k": "hundred", "end": 120, "window": [91, 120], "hide": [98, 100, 107, 109, 118, 120]}, {"k": "numberline", "from": 90, "to": 120, "step": 1, "labels": "ends", "marks": [98, 100, 107, 109, 118, 120]}),
        ({"k": "bundles", "tens": 10, "ones": 9}, {"k": "numbertrack", "from": 108, "to": 110, "hide": [110], "marker": 108}),
        ({"k": "bundles", "tens": 10, "ones": 0}, {"k": "numberline", "from": 100, "to": 110, "labels": [100], "marks": [{"at": 110, "show": "?"}], "jumps": [[100, 110, "+10"]]}),
    ],
    "exit": [
        ({"k": "numbertrack", "from": 96, "to": 101, "hide": [98, 99, 100, 101], "marker": 96}, {"k": "numberline", "from": 90, "to": 110, "step": 1, "labels": "ends", "marks": [98, 99, 100, 101]}),
        ({"k": "bundles", "tens": 11, "ones": 3}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 113}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 4 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 tens ___ ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 4, 3 and 43 (or holds up the cards): 4 tens 3 ones (43)', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 43}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[46, 64, 40], answer=64, correct_when='Points to or taps 64: 64', tool={'k': 'bundles', 'tens': 6, 'ones': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 13 − 5 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[99, 100, 101], answer=100, correct_when='Shows 100 (the number cards): 100', tool={'k': 'hundred', 'end': 100, 'window': [91, 100], 'hide': [100]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'hundred', 'end': 100, 'window': [51, 60], 'hide': [60]}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[90, 100, 110], answer=100, correct_when='Shows 100 (the number cards): 100', tool={'k': 'hundred', 'end': 100, 'multiples': 10}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Count on from 97: show each missing number with number cards, one at a time.', steps=[{'prompt': '97, 98, 99, ___', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': '97, 98, 99, 100, ___', 'choices': [100, 101, 102], 'answer': 101, 'card': 'number'}, {'prompt': '97, 98, 99, 100, 101, ___', 'choices': [101, 102, 103], 'answer': 102, 'card': 'number'}], correct_when='Says 100, 101 and 102 (or holds up the cards): 100, 101, 102', tool={'k': 'hundred', 'end': 120, 'window': [91, 120], 'hide': [100, 101, 102]}),
        dict(mode='hold_up', card='number', prompt='Count on from 107: show each missing number with number cards, one at a time.', steps=[{'prompt': '107, 108, 109, ___', 'choices': [109, 110, 111], 'answer': 110, 'card': 'number'}, {'prompt': '107, 108, 109, 110, ___', 'choices': [110, 111, 112], 'answer': 111, 'card': 'number'}, {'prompt': '107, 108, 109, 110, 111, ___', 'choices': [111, 112, 113], 'answer': 112, 'card': 'number'}], correct_when='Says 110, 111 and 112 (or holds up the cards): 110, 111, 112', tool={'k': 'hundred', 'end': 120, 'window': [101, 120], 'hide': [110, 111, 112]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}, {'prompt': '11 tens and ___ ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [113, 114, 115], 'answer': 114, 'card': 'number'}], correct_when='Says 11, 4 and 114 (or holds up the cards): 11 tens and 4 ones. 114.', tool={'k': 'hundred', 'end': 120, 'window': [101, 120], 'hide': [114]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [103, 104, 105], 'answer': 104, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [106, 107, 108], 'answer': 107, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [112, 113, 114], 'answer': 113, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [115, 116, 117], 'answer': 116, 'card': 'number'}], correct_when='Says 104, 107, 113 and 116 (or holds up the cards): 104, 107 · 113, 116', tool={'k': 'hundred', 'end': 120, 'window': [101, 120], 'hide': [104, 107, 113, 116]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [100, 101, 102], 'answer': 101, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [101, 102, 103], 'answer': 102, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [103, 104, 105], 'answer': 104, 'card': 'number'}], correct_when='Says 101, 102 and 104 (or holds up the cards): 101, 102, 104', tool={'k': 'hundred', 'end': 120, 'window': [91, 110], 'hide': [101, 102, 104]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[170, 107, 1007], answer=107, correct_when='Points to or taps 107: 107', tool={'k': 'hundred', 'end': 120, 'window': [101, 120]}),
        dict(mode='hold_up', card='number', prompt='Start at 89 and count on 7: show where you land with your number cards.', choices=[95, 96, 97], answer=96, correct_when='Shows 96 (the number cards): 96', tool={'k': 'hundred', 'end': 100, 'shade': [89]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [103, 104, 105], 'answer': 104, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [104, 105, 106], 'answer': 105, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [105, 106, 107], 'answer': 106, 'card': 'number'}], correct_when='Says 104, 105 and 106 (or holds up the cards): 104, 105, 106', tool={'k': 'numbertrack', 'from': 102, 'to': 107, 'hide': [104, 105, 106], 'marker': 102}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [116, 117, 118], 'answer': 117, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [117, 118, 119], 'answer': 118, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [118, 119, 120], 'answer': 119, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [119, 120, 121], 'answer': 120, 'card': 'number'}], correct_when='Says 117, 118, 119 and 120 (or holds up the cards): 117, 118, 119, 120', tool={'k': 'hundred', 'end': 120, 'window': [111, 120], 'hide': [117, 118, 119, 120]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'one hundred twelve: ___.', 'choices': [111, 112, 113], 'answer': 112, 'card': 'number'}, {'prompt': 'one hundred twenty: ___.', 'choices': [119, 120, 121], 'answer': 120, 'card': 'number'}, {'prompt': 'one hundred five: ___.', 'choices': [104, 105, 106], 'answer': 105, 'card': 'number'}], correct_when='Says 112, 120 and 105 (or holds up the cards): 112 · 120 · 105', tool={'k': 'hundred', 'end': 120, 'window': [101, 120]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [117, 118, 119], 'answer': 118, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [116, 117, 118], 'answer': 117, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [115, 116, 117], 'answer': 116, 'card': 'number'}], correct_when='Says 118, 117 and 116 (or holds up the cards): 118, 117, 116', tool={'k': 'hundred', 'end': 120, 'window': [111, 120], 'hide': [116, 117, 118]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 tens and ___ ones.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [105, 106, 107], 'answer': 106, 'card': 'number'}], correct_when='Says 10, 6 and 106 (or holds up the cards): 10 tens and 6 ones. 106.', tool={'k': 'hundred', 'end': 120, 'window': [101, 110], 'hide': [106]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [97, 98, 99], 'answer': 98, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [106, 107, 108], 'answer': 107, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [108, 109, 110], 'answer': 109, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [117, 118, 119], 'answer': 118, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [119, 120, 121], 'answer': 120, 'card': 'number'}], correct_when='Says 98, 100 · 107, 109 · 118, 120 (or holds up the cards): 98, 100 · 107, 109 · 118, 120', tool={'k': 'hundred', 'end': 120, 'window': [91, 120], 'hide': [98, 100, 107, 109, 118, 120]}),
        dict(mode='hold_up', card='number', prompt='Tiny counts 108, 109, 200: show the number after 109 with your number cards.', choices=[109, 110, 200], answer=110, correct_when='Shows 110 (the number cards): After 109 comes 110, not 200.', tool={'k': 'hundred', 'end': 120, 'window': [101, 120], 'hide': [110]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[120, 109, 110, 111], answer=110, correct_when='Points to or taps 110: 110', tool={'k': 'hundred', 'end': 120, 'window': [91, 120]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [97, 98, 99], 'answer': 98, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [98, 99, 100], 'answer': 99, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [100, 101, 102], 'answer': 101, 'card': 'number'}], correct_when='Says 98, 99, 100 and 101 (or holds up the cards): 98, 99, 100, 101', tool={'k': 'hundred', 'end': 120, 'window': [91, 110], 'hide': [98, 99, 100, 101]}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[112, 113, 114], answer=113, correct_when='Shows 113 (the number cards): 113', tool={'k': 'hundred', 'end': 120, 'window': [101, 120], 'hide': [113]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _on(a, b, hide):
    """count on along a track from a to b with the numbers in hide missing: best tools, support tools and No writing way."""
    h = _hw(a // 10 * 10 + 1, max(a // 10 * 10 + 20, (b + 9) // 10 * 10), hide)
    return dict(best=[h, {"k": "numberline", "from": a, "to": b, "labels": [x for x in range(a, b + 1) if x not in hide]}, {"k": "bundles", "tens": a // 10, "ones": a % 10}],
                tools=(_trk(a, b, list(hide)), h),
                nopencil=dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.',
                              steps=[{'prompt': f'Show the {["1st", "2nd", "3rd"][i]} missing number.', 'choices': [x - 1, x, x + 1], 'answer': x, 'card': 'number'} for i, x in enumerate(hide)],
                              correct_when=f'Says {", ".join(map(str, hide))} (or holds up the cards): {", ".join(map(str, hide))}', tool=h))


# decision 7: a partly worked We Do 1 (the I Do 1 type): the count across 100 is done (98, 99, 100, 101); students write the last 2
add_problem(L, "wedo", dict(prompt="Count on from 98.", svg=trk([98, 99, 100, 101, None, None], **T), a="102, 103",
                            notes="Partly worked: 98, 99, 100, 101 are on the track. Students count on and write 102 and 103."),
            dict(intro="In this problem we finish the last step.", point="The count across 100 is done: 98, 99, 100, 101. Each box is still 1 more: 102, 103.",
                 steps=["Read the done boxes together, a finger on each: 98, 99, 100, 101.", "Count on 1 more: one hundred two.", "Then one hundred three.", "Students write 102 and 103."],
                 say="“98, 99, 100, 101 are done. What comes next? Say it, then write it.”", student="“After 101 comes 102, then 103.”",
                 ell="Choral: “one hundred one, one hundred two.”", tier2="Move a counter along a printed track.",
                 watch="Writing 1002 or 200. Response: “101, then 1 more: one hundred two, 102.”",
                 stuck="Reteach the prerequisite: after 100 the ones go 1, 2, 3 again. Show 10 bundles and add 1 straw at a time: 101, 102, 103.",
                 tools=[_trk(98, 103, [102, 103]), _hw(91, 110, [102, 103])]),
            dict(concrete=["Show 10 bundles and 1 straw: 101.", "Add 1 straw at a time: 102, 103."], visual=["Draw a track 98 to 103.", "Jump 1 each box and write 102, 103."],
                 say="“After 100 the ones go 1, 2, 3 again.”", tools=[{"k": "bundles", "tens": 10, "ones": 1}, _trk(98, 103, [102, 103])]),
            at=0, **_on(98, 103, [102, 103]))
# decision 7: 3 ★ "Count on." tracks in a row (102 to 107, 115 to 120 and a new 108 to 113); writing number words follows
add_problem(L, "youdo", dict(stars=1, prompt="Count on. Fill the track.", svg=trk([108, 109, None, None, None, 113], **T), a="110, 111, 112"),
            dict(intro="In this problem we count on from 109, past 110.", point="★ After 109 comes a new ten: 110. Then 111, 112.",
                 steps=["Read 108, 109.", "Say: “After 109 comes 110.”", "Count on: 111, 112.", "Check: after 112 comes 113."],
                 tell="“109, then a new ten: one hundred ten.”", ell="Stretch “one hundred TEN”.", tier2="Show the 120 chart: 110 ends the row.",
                 watch="Writing 200 or 1010. Response: “1 more than 109 is 110.”",
                 stuck="Reteach the prerequisite: 9 ones and 1 more make a new ten. Show 10 bundles and 9 straws, add 1 straw and bundle: 110.",
                 tools=[_trk(108, 113, [110, 111, 112]), _hw(101, 120, [110, 111, 112])]),
            dict(concrete=["Show 10 bundles and 8 straws: 108.", "Add 1 straw: 109. Add 1 more and bundle the 10 loose: 110.", "Add 1, then 1 more: 111, 112."],
                 visual=["Draw a track 108 to 113.", "Shade 110: a new ten."], say="“109 and 1 more is a new ten: 110.”",
                 tools=[{"k": "bundles", "tens": 10, "ones": 8}, _trk(108, 113, [110, 111, 112])]),
            at=2, **_on(108, 113, [110, 111, 112]))
_C = "Reteach the prerequisite: count on in 1s across a ten (58, 59, 60). Use a number track and a finger on each box."
_H = "Reteach the prerequisite: after 100 the ones go 1, 2, 3 again. Read 101 to 110 on the 120 chart together."
_W = "Reteach the prerequisite: read and write 3-digit numbers. Build 107 with 10 bundles and 7 straws, then put digit cards 1, 0, 7 under them."
_T = "Reteach the prerequisite: count bundles in tens past 100: 10, 20 ... 100, 110. Then count on the loose straws."
fill_teacher(L, {
    "prereq": [(None, None), (None, _C), (None, "Reteach the prerequisite: count in tens to 100 with bundles: 10, 20, 30.")],
    "ido": [(None, _C), (None, _C), (None, _T)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: down a column on the 120 chart is 10 more. Count 103, 113 with bundles."), (None, _H), (None, _W),
             (None, "Reteach the prerequisite: count on from a number, not from 1. Finger on 89; the first count is 90.")],
    "youdo": [(None, _H), (None, _C), (None, None), (None, _W), (None, "Reteach the prerequisite: count back in 1s on a track: 1 less each time."), (None, _T),
              (None, "Reteach the prerequisite: across a row is 1 more, down a column is 10 more. Use a full 120 chart."), (None, _C),
              (None, "Reteach the prerequisite: count on a set number. Raise 1 finger for each count from 101 to 110.")],
    "exit": [("“Read it yourself. Count on, past 100.”", _C), ("“Read it yourself. Tens first, then ones.”", _T)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count on." tracks
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
