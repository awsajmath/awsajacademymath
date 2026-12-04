"""Kindergarten · Write number sentences.
Sources: WRM Y1 Autumn Block 2 Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big counter rows, part-whole models
(with counters in the parts), big and uncluttered for SPED/ELL Kindergarten students.
Year build yb01 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every note."""
import svg
from lessons import yes_no, _gd
from defs._k_w11 import crow, pwc, pw, add_sent, whole_sent, two_sents, TF
from defs._yb01 import w4, wpics, wshape, wtrack, wtens, vis, big

W4, WARM = w4([
    wpics("apple", 6, "apples"),
    wshape("triangle", ("circle", "tri", "square"), "the triangle (in the middle)"),
    wtrack("Count in 10s.", [20, 30, 40, None], 50),
    wtens(6),
])

L = dict(
    id="K_Write_number_sentences", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "partwhole", "cube"],
    grade="Kindergarten",
    title="Write number sentences",
    ican="I can write a number sentence with + and =.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 3",
    warm_domains=["Counting", "Shape", "Count in 10s", "Place value"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Find the other part.{vis(svg.part_whole(5, [2, None], r=26))}', a="3", slide="The whole is 5. One part is 2. Find the other part."),
        dict(q=f'Count them all.{vis(crow(3, 2, r=14, gap=34))}{big("{B}")}', a="5", slide="3 red and 2 yellow. How many altogether?"),
        dict(q=f'Count the counters.{vis(crow(4, r=14, gap=34))}{big("4 = {B}")}', a="4", slide="4 counters. 4 = ___"),
    ],
    intro=dict(
        vocab=[("+ plus", "put the parts together"), ("= is equal to", "the same as"), ("whole", "all of it")],
        svg=pwc(3, 2, 1, r=70),
        rule="+ means plus: put the parts together. = means is equal to: the same as.",
        stem="___ plus ___ is equal to ___.",
    ),
    ido=[
        dict(prompt="Write the number sentence.", svg=pwc(3, 2, 1),
             work=add_sent(), a="2 + 1 = 3",
             notes="Point to the red part, then the yellow part, then the whole. Say it, then write it: 2 + 1 = 3."),
        dict(prompt="Write 2 number sentences.", svg=pwc(7, 5, 2),
             work=two_sents(), a="5 + 2 = 7 and 2 + 5 = 7",
             notes="Write 5 + 2 = 7. Swap the parts: 2 + 5 = 7. Same parts, same whole."),
        dict(prompt="Write the sentence. Put the whole first.", svg=svg.side_by_side(pw(9, [5, 4], r=48, fs=40), crow(5, 4, split=True), gap=50).replace('<svg ', '<svg data-write="1" ', 1),
             work=whole_sent(), a="9 = 5 + 4",
             notes="The whole is 9. Write 9 = 5 + 4. Read it: 9 is equal to 5 plus 4."),
    ],
    wedo=[
        dict(prompt="Count all. Write the sentence.", svg=pwc(None, 2, 3),
             work=add_sent(), a="The whole is 5. 2 + 3 = 5",
             notes="Count red, count yellow, count all. Write 5 in the whole. Write 2 + 3 = 5."),
        dict(prompt="Tiny writes 1 = 6 + 7. Is Tiny right? Circle yes or no.", svg=crow(1, 6, split=True),
             work=yes_no(), a="No. 7 = 1 + 6 (or 1 + 6 = 7)",
             notes="1 is a part, not the whole. The whole is 7. Say 7 = 1 + 6 and write it on the board."),
        dict(prompt="Complete the sentence.", svg=pw(8, [2, 6]),
             work=add_sent(2, 6), a="2 + 6 = 8",
             notes="Find the parts, then the whole. Read: 2 plus 6 is equal to 8."),
        dict(prompt="Find 2 ways to make 4.", svg=crow(0, 0, 4, write=True),
             work=two_sents(4), a="Any 2, e.g. 3 + 1 = 4, 2 + 2 = 4, 4 + 0 = 4",
             notes="Color some red, the rest yellow. Write the sentence. Then find another way."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the whole. Write the sentence.", svg=pwc(None, 2, 4),
             work=add_sent(), a="The whole is 6. 2 + 4 = 6"),
        dict(stars=1, prompt="Find the whole. Complete.", svg=pw(None, [4, 1]),
             work=add_sent(4, 1), a="4 + 1 = 5"),
        dict(stars=1, prompt="Write the sentence.", svg=pwc(6, 3, 3),
             work=add_sent(), a="3 + 3 = 6"),
        dict(stars=2, prompt="Find the whole. Write it first.", svg=pw(None, [6, 3]),
             work=whole_sent(None, 6, 3), a="9 = 6 + 3"),
        dict(stars=2, prompt="Write the sentence.", svg=pw(None, [9, 0]),
             work=add_sent(), a="9 + 0 = 9"),
        dict(stars=2, prompt="Write 2 sentences. Put the whole first.", svg=crow(5, 1, split=True),
             work=whole_sent() + whole_sent(), a="6 = 5 + 1 and 6 = 1 + 5"),
        dict(stars=3, prompt="Find 2 ways to make 8.", svg=crow(0, 0, 8, write=True, r=17, gap=40),
             work=two_sents(8), a="Any 2, e.g. 5 + 3 = 8, 4 + 4 = 8, 6 + 2 = 8, 8 + 0 = 8"),
        dict(stars=3, prompt="Circle True or False. 2 + 5 = 8", svg=crow(2, 5, split=True, r=17, gap=40),
             work=TF, a="False. 2 and 5 are the parts. The whole is 7, so 2 + 5 = 7."),
    ],
    exit=[
        dict(wide=True, prompt="The parts are 3 and 4. Write the number sentence.", svg=pw(None, [3, 4]),
             work=add_sent(), a="3 + 4 = 7 (or 4 + 3 = 7)"),
        dict(wide=True, prompt="Complete the sentence.", svg=pw(9, [None, 2]),
             work=whole_sent(9, None, 2), a="7. 9 = 7 + 2 (9 is the whole)"),
    ],
)
L["student_intro"] = "In this lesson we will write number sentences with + and =. We will say them first, then write them."

# ---------- Guide D (Y1 Aut B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 3 · Write number sentences"
L["guide_url"] = "https://drive.google.com/file/d/1gIGYXa0ySaus8HAZF7iLNhmHQmnL9NVm/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The + symbol puts the parts together and the = symbol shows the whole is equal to the parts: “___ plus ___ is equal to ___” becomes ___ + ___ = ___.</p>
<div class="dnm"><b>Do not miss:</b> say “is equal to”, never “equals” or “makes”. Say it first, then write it. The parts can swap. The whole can go first: 9 = 5 + 4.</div>
<h4>Key model</h4><p>Part-whole model with double-sided counters, then the number sentence.</p>
<h4>Avoid</h4><p>The − symbol and “take away” (not this step). Treating = as “the answer comes next”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), shape (last term), count in 10s (last month), tens (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Part-whole: the whole is 5, one part is 2, the other part is 3.</li><li>Count 2 groups altogether: 3 and 2 is 5.</li><li>4 counters is equal to 4: = means the same as.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name the whole and the 2 parts, stay there. Run the instructional assistant pre-teach “first, then, now” animal story before any symbols.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>plus (+)</b> = put the parts together</li><li><b>is equal to (=)</b> = the same as</li><li><b>whole</b> = all of it</li></ul>
<h4>Teacher words</h4><ul><li>“What is one part? What is the other part? What is the whole?”</li><li>“Plus means we put the parts together.”</li><li>“= means is equal to: the same as.”</li><li>“Say it first, then write it.”</li></ul>
<h4>Routine</h4><p>Build it, say the stem, write it, read it back. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the 2 parts and the whole.</li><li>+ means plus: put the parts together.</li><li>= means is equal to.</li><li>Say “2 plus 1 is equal to 3”, then write 2 + 1 = 3.</li><li>Swap the parts out loud: 1 + 2 = 3 too.</li><li>Only then put the whole first: 9 = 5 + 4.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “equals” or “makes”:</b> model the phrase, chorus “is equal to”.</li><li><b>Thinks 2 + 1 and 1 + 2 are different:</b> swap the counter groups. “Same whole?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a part, the other part, then the whole. Partner B says “___ plus ___ is equal to ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Whole in a part's place (1 = 6 + 7):</b> “Point to the whole. Whole is equal to part plus part.”</li><li><b>Miscounts the whole:</b> count on from the bigger part, check on a ten frame.</li></ul>
<h4>If stuck</h4><p>Give + and = cards: the student only places the numbers. Use 2 + 1 first.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a part-whole mat on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: read a part-whole model, say the stem, write part + part = whole. Leave the whole-first sentence and the true or false ★★★ until the basic sentence is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Parts 3 and 4: 3 + 4 = 7 (or 4 + 3 = 7). Shows: records part + part = whole.</li><li>9 = ___ + 2: 7. Shows: knows 9 is the whole and reads = as “is equal to”.</li></ul>
<h4>Show call</h4><p>Show 3 + 5 = 8 with counters: “True or false? How do you know?” (True: 3 and 5 are the parts, 8 is the whole.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ plus ___ is equal to ___.” “___ is equal to ___ plus ___.”</p><h4>Support</h4><p>Double-sided counters, a part-whole mat and + / = cards on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “It is a ___.”",
    tier2="Touch each apple once as you count; trace each shape with a finger; count in 10s on fingers; slide a finger along each rod: “10.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we know the whole and 1 part. We find the other part.",
        steps=["Point to the whole: 5.", "Point to the part: 2.", "Say: “2 and ___ make 5.”", "Write 3."],
        tools=[{"k": "partwhole", "whole": 5, "parts": [2, "?"], "answer": 3}, {"k": "counters", "n": 5}],
        point="Name the parts and the whole. The parts fit together to make the whole.", say="“Which is the whole? Which are the parts?”", tier2="Build 5 with counters, cover 2.",
        ell="Big circle gesture for “whole”, cupped hand for “part”. Frame: “The other part is ___.”", watch="Writing 7 (adding 5 and 2). Response: “5 is all of it. 2 is one part. What is left?”",
        stuck="Gate: if the parts and the whole are not secure, run the instructional assistant pre-teach before any symbols."),
    _gd(intro="In this problem we count 2 groups. We find how many altogether.",
        steps=["Count the red: 3.", "Keep counting the yellow: 4, 5.", "Write 5."],
        tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
        point="Count 2 groups altogether: the last number we say is how many.", say="“How many red? How many yellow? How many altogether?”", watch="Counting only one color. Response: “Count the red, then keep counting the yellow.”",
        ell="Sweep both hands round both colors for “altogether”. Frame: “There are ___ altogether.”", tier2="Touch each counter once; give real counters to copy the row."),
    _gd(intro="In this problem we show that 4 counters is equal to the number 4.",
        steps=["Count the counters: 1, 2, 3, 4.", "Say: “4 counters is equal to 4.”", "Write 4."],
        tools=[{"k": "counters", "n": 4}, {"k": "fingers", "n": 4}],
        point="= means is equal to: the same as. Both sides show the same amount.", say="“4 counters is equal to the number 4.”", ell="Hold up 4 counters and the card 4: “the same.”",
        tier2="Match each counter to a finger: 4 fingers, 4 counters, the number 4.", watch="Writing 5 (counting on). Response: “Count the counters. Is it the same as 4?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: plus, is equal to, whole.",
                       point="+ puts the parts together. = shows the whole is equal to the parts: the same amount on both sides.",
                       ell="Pre-teach 3 words only: plus, is equal to, whole. Point to the symbol, say the word, students repeat.",
                       student="“___ plus ___ is equal to ___.” Say it before writing. Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build the 2 parts with double-sided counters on a part-whole mat, then write + and =.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write a number sentence for 2 red and 1 yellow.",
        steps=["Point to the red part: 2.", "Point to the yellow part: 1.", "Point to the whole: 3.", "Say: “2 plus 1 is equal to 3.”", "Write 2 + 1 = 3."],
        tools=[{"k": "partwhole", "whole": 3, "parts": [2, 1]}, {"k": "counters", "n": 3}],
        point="A part-whole model reads as part + part = whole. The sentence tells the same story as the counters.", say="“2 is a part. 1 is a part. The whole is 3. 2 plus 1 is equal to 3.”", student="“2 plus 1 is equal to 3.”",
        ell="Touch each symbol as you say its word: plus, is equal to.", watch="Saying “equals” or “makes”. Response: chorus “is equal to”.",
        tier2="Students put 2 red and 1 yellow counter on their own part-whole mat and slide them up to the whole."),
    _gd(intro="In this problem we write 2 sentences for the same parts.",
        steps=["Say: “5 plus 2 is equal to 7.”", "Write 5 + 2 = 7.", "Swap the parts.", "Write 2 + 5 = 7."],
        tools=[{"k": "partwhole", "whole": 7, "parts": [5, 2]}, {"k": "tenframe", "count": 7}],
        point="The parts can go in either order. Same parts, so the same whole.", say="“Can you write a different number sentence?”", student="“I can write it the other way: 2 + 5 = 7.”",
        tier2="Physically swap the 2 counter groups.", watch="Thinking 5 + 2 and 2 + 5 have different wholes. Response: “Count them both. Same parts, same whole: 7.”",
        ell="Teach “swap”: cross your arms. Students say both sentences chorally."),
    _gd(intro="In this problem we put the whole first: 9 = 5 + 4.",
        steps=["Point to the whole: 9.", "Write 9 first.", "Write = then the parts: 5 + 4.", "Read: “9 is equal to 5 plus 4.”"],
        tools=[{"k": "partwhole", "whole": 9, "parts": [5, 4]}, {"k": "counters", "n": 9}],
        point="The whole can go first: whole = part + part. = means both sides are the same amount, not “the answer comes next”.", say="“The whole is equal to the 2 parts.”", student="“9 is equal to 5 plus 4.”",
        watch="Reading = as “the answer comes next”. Response: read 9 = 5 + 4 aloud, both sides the same.",
        ell="Use a balance gesture for = (two flat hands level). Students read the sentence chorally.", tier2="Put 9 cubes on one side and 5 + 4 cubes on the other: the same."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the whole, then write the sentence.",
        steps=["Count the red: 2.", "Count the yellow: 3.", "Count them all: 5. Write 5 in the whole.", "Write 2 + 3 = 5."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [2, 3], "answer": 5}, {"k": "counters", "n": 5}],
        point="Count each part, then all of them. The whole is all the counters together.", say="“How many red? How many yellow? How many altogether?”", ell="Partners say the stem together, then one alone.",
        tier2="Put real counters on the printed circles.", watch="Writing 2 or 3 in the whole circle. Response: “The whole is all of them. Count red and yellow.”"),
    _gd(intro="In this problem we check Tiny's sentence: 1 = 6 + 7.",
        steps=["Count the red: 1. Count the yellow: 6.", "Count them all: 7. The whole is 7.", "Circle no.", "Say the right sentence: 7 = 1 + 6."],
        tools=[{"k": "partwhole", "whole": 7, "parts": [1, 6]}, {"k": "counters", "n": 7}],
        point="The whole is the biggest number: all of the counters. A part can never be the whole.", say="“Point to the whole. Is 1 the whole?”", student="“Tiny is wrong. 7 is the whole. 7 = 1 + 6.”",
        watch="Copying numbers left to right without matching parts to whole. Response: “Find the whole first. Where does it go?”", reveals="Places the whole correctly.",
        ell="Thumbs up for right, thumbs down for wrong. Frame: “Tiny is wrong. The whole is ___.”", tier2="Forced choice: “Is the whole 1 or 7?” Then write 7 first."),
    _gd(intro="In this problem we complete 2 + 6 = ___.",
        steps=["Point to the parts: 2 and 6.", "Point to the whole: 8.", "Say: “2 plus 6 is equal to 8.”", "Write 8."],
        tools=[{"k": "partwhole", "whole": 8, "parts": [2, 6]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}],
        point="The model shows the whole, so the sentence ends with the whole.", say="“2 plus 6 is equal to?”", tier2="Count on from 6: 7, 8.",
        ell="Students read the sentence aloud with you: “2 plus 6 is equal to 8.”", watch="Writing 4 (the difference). Response: “Plus means put together. Point to the whole: 8.”"),
    _gd(intro="In this problem we find 2 ways to make 4.",
        steps=["Color some counters red.", "Color the rest yellow.", "Write ___ + ___ = 4.", "Color a new way. Write it."],
        tools=[{"k": "counters", "n": 4}, {"k": "partwhole", "whole": 4, "parts": ["?", "?"]}],
        point="One whole can split into parts in many ways. The whole stays 4 every time.", say="“How many red? How many yellow? Find another way.”", stuck="Use real counters: turn some over.", reveals="Finds more than one way to make 4.",
        ell="Teach “another way”. Frame: “Another way is ___ plus ___ is equal to 4.”", tier2="Give 4 double-sided counters to turn over before coloring.",
        watch="Writing the same sentence twice. Response: “Turn over one more counter. What is it now?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the whole and write the sentence.",
        point="Count each part, then all of them: the whole.", tier2="Put real counters on the printed circles.",
        steps=["Count the red part: 2.", "Count the yellow part: 4.", "Count them all: 6. Write 6 in the whole.", "Write 2 + 4 = 6."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [2, 4], "answer": 6}, {"k": "counters", "n": 6}],
        tell="“Find the whole first. Write it in the top circle.”", ell="Frame: “2 plus 4 is equal to 6.” Say it to a partner before writing.",
        watch="Writing 4 + 2 = 4. Response: “The whole is all of them. Count them all.”"),
    _gd(intro="In this problem the parts are 4 and 1. We find the whole.",
        point="Read the model: part + part = whole.", watch="Writing 4 or 1 in the box. Response: “Which is the whole?”",
        steps=["Find the parts: 4 and 1.", "Count on from 4: 5.", "Write 5 in the top circle and in the box."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [4, 1], "answer": 5}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 4}],
        tell="“The whole is in the top circle. It goes after =.”",
        ell="Touch + and say “plus”, touch = and say “is equal to”. Students read the sentence aloud.", tier2="Point to each number on the model and then to its place in the sentence."),
    _gd(intro="In this problem we write the sentence for 3 red and 3 yellow.",
        point="Count the counters in each part. The 2 parts can be the same.", watch="Counting all 6 as one part. Response: “Count the red. Then count the yellow. That is 2 parts.”",
        steps=["Count the red: 3.", "Count the yellow: 3.", "The whole is 6.", "Write 3 + 3 = 6."],
        tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}, {"k": "tenframe", "count": 6}],
        tell="“Both parts are the same. Count each color.”", ell="Frame: “3 plus 3 is equal to 6.” Choral, then partner.", tier2="Cover the yellow with a card while they count the red."),
    _gd(intro="In this problem we find the whole and write it first.",
        point="★★ Whole first: the whole is equal to the 2 parts.", watch="Writing 6 or 3 first. Response: “The whole goes first.”", ell="Read: “___ is equal to 6 plus 3.”",
        steps=["The parts are 6 and 3.", "Count on from 6: 7, 8, 9. The whole is 9.", "Write 9 first.", "Write 9 = 6 + 3."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}],
        tell="“This time the whole goes first, before the =.”",
        tier2="Give 6 and 3 cubes; join them and count on from 6."),
    _gd(intro="In this problem one part is 0.",
        point="★★ Zero is a part: nothing is added, so the whole is still 9.", watch="Writing 9 + 0 = 0 or 10. Response: “0 means none. 9 and 0 make 9.”", tier2="Show 9 counters and an empty circle.",
        steps=["The parts are 9 and 0.", "0 adds nothing.", "The whole is 9.", "Write 9 + 0 = 9."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [9, 0], "answer": 9}, {"k": "tenframe", "count": 9}],
        tell="“Adding 0 does not change the number.”",
        ell="Show an empty hand: “zero, nothing.” Frame: “9 plus 0 is equal to 9.”"),
    _gd(intro="In this problem we write 2 sentences with the whole first.",
        point="★★ Whole first, both orders: only the parts swap.", reveals="Can swap the parts in a whole-first sentence.",
        steps=["Count red: 5. Count yellow: 1. The whole is 6.", "Write 6 = 5 + 1.", "Swap the parts.", "Write 6 = 1 + 5."],
        tools=[{"k": "partwhole", "whole": 6, "parts": [5, 1]}, {"k": "counters", "n": 6}],
        tell="“The whole goes first both times. Only the parts swap.”",
        ell="Cross your arms for “swap”. Students read both sentences aloud.", tier2="Give 5 red cubes and 1 yellow cube; swap the groups and read again.",
        watch="Writing 5 = 6 + 1. Response: “Which is the whole? Put it first.”"),
    _gd(intro="In this problem we find 2 ways to make 8.",
        point="★★★ One whole, many pairs of parts: there are 8 counters every time.", tier2="Use 8 double-sided counters: shake and drop.", reveals="Knows many pairs make 8. Skip if overloaded.",
        steps=["Color some counters red.", "Color the rest yellow.", "Write ___ + ___ = 8.", "Do it a different way."],
        tools=[{"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}],
        tell="“There are 8 counters every time. Your 2 sentences must be different.”",
        ell="Frame: “___ plus ___ is equal to 8.” Partners share their ways.", watch="Changing the whole or repeating a sentence. Response: “Count all of them. Is it still 8? Is this one new?”"),
    _gd(intro="In this problem we check the sentence 2 + 5 = 8.",
        point="★★★ Check a sentence against the picture: count the parts and the whole.", student="“False. 2 and 5 are the parts. The whole is 7.”", reveals="Checks a sentence against the parts and the whole. Skip if overloaded.",
        steps=["Count the red: 2.", "Count the yellow: 5.", "Count them all: 7.", "2 + 5 is 7, not 8. Circle False."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [2, 5], "answer": 7}, {"k": "counters", "n": 7}],
        tell="“Count the picture. Does it match the sentence?”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Build 2 and 5 with cubes and count the tower.",
        watch="Circling True without counting. Response: “Count it. Is 2 and 5 the same as 8?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem the parts are 3 and 4. We write the sentence.",
        steps=["Find the parts: 3 and 4.", "Find the whole: 7.", "Write 3 + 4 = 7."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7}],
        point="Record part + part = whole.", reveals="Writes 3 + 4 = 7 (or 4 + 3 = 7). Students who write 7 + 3 or 3 + 4 = 34 need tomorrow's pre-teach.",
        ell="Read the question aloud and point to the parts.", tier2="Read aloud; allow counters to build 3 and 4.",
        watch="Writing 7 + 3 or 34. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem the whole is 9. We find the missing part.",
        steps=["The whole is 9. It is first.", "One part is 2.", "2 and ___ make 9: 7.", "Write 7."],
        tools=[{"k": "partwhole", "whole": 9, "parts": ["?", 2], "answer": 7}],
        point="Place the whole correctly; = means the same amount on both sides.", reveals="Finds 7: 9 is the whole. Students who write 11 added 9 and 2.",
        ell="Read aloud: “9 is equal to ___ plus 2.”", tier2="Read aloud; allow 9 counters to split.",
        watch="Writing 11 (adding 9 and 2). Note it for tomorrow."),
]): p["guide"] = g
from defs._yb01 import beside
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

from defs._yb01 import wide3 as _wide3
_wide3(L)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only, remove as _remove, wide_sents as _wide_sents
_pics_only(L)
# K page cap: 2 I Do, 3 We Do and 5 You Do keep the sheet at 4 pages and the Extra Practice at 2 pages
_remove(L, "ido", [1])            # 5 + 2 and 2 + 5: 2 sentences; the swap is said out loud in I Do 1
_remove(L, "wedo", [2])           # complete 2 + 6 = 8: the same as We Do 1
_y = L["youdo"]
L["youdo"] = [_y[1], _y[0], _y[3], _y[4], _y[7]]   # first ★ is the short one; 3 + 3, whole first x2 and "2 ways to make 8" (We Do 3) left out
_wide_sents(L)


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _ns(a, b, whole_first=False, find=None):
    """support: part a, part b, whole a + b on a part-whole mat."""
    w = a + b
    sent = f"{w} = {a} + {b}" if whole_first else f"{a} + {b} = {w}"
    con = [f"Put {a} red counters on one part circle and {b} yellow on the other.", "Slide them all up to the whole circle.", f"Count them all: {w}."]
    if find == "part":
        con = [f"Put {w} counters in the whole circle.", f"Move {b} down to one part.", f"Count what is left for the other part: {a}."]
    vis = [f"Draw a part-whole model: {a} and {b} in the parts.", f"Write the whole: {w}.", f"Say it, then write it: {sent}."]
    say = f"“{w} is equal to {a} plus {b}.”" if whole_first else f"“{a} plus {b} is equal to {w}.”"
    return dict(concrete=con, visual=vis, say=say, ideas="Use + and = cards: the student lays number cards between them.",
                tools=[{"k": "partwhole", "whole": w, "parts": [a, b]}, {"k": "tenframe", "count": w}])


_SUP = {
    "prereq": [_ns(3, 2, find="part") | dict(say="“The whole is 5. 2 is one part. The other part is 3.”"),
               dict(concrete=["Put 3 red and 2 yellow counters in a row.", "Count the red, then keep counting the yellow.", "Altogether: 5."],
                    visual=["Cross each counter as you count: 1 to 5."], say="“3 and 2 more: 5 altogether.”", tools=[{"k": "tenframe", "count": 5}]),
               dict(concrete=["Put 4 counters next to the number card 4.", "Match each counter to a finger: 4.", "The counters and the card are the same: equal."],
                    visual=["Draw 4 dots, then = 4.", "Both sides show 4."], say="“4 counters is equal to 4.”", tools=[{"k": "counters", "n": 4}, {"k": "fingers", "n": 4}])],
    "ido": [_ns(2, 1), _ns(5, 4, whole_first=True)],
    "wedo": [_ns(2, 3),
             dict(_ns(1, 6, whole_first=True), concrete=["Put 1 red and 6 yellow counters on a mat.", "Count them all: 7. 7 is the whole.", "1 is only a part: Tiny is wrong."],
                  say="“The whole is 7. 7 is equal to 1 plus 6. Tiny is wrong.”"),
             dict(concrete=["Give 4 two-color counters. Shake and drop them.", "Count red and yellow: write ___ + ___ = 4.", "Drop again for a new way."],
                  visual=["Color some circles red and the rest yellow.", "Write the sentence. Color a new way."], say="“There are 4 every time. 3 + 1 = 4. 2 + 2 = 4.”",
                  tools=[{"k": "counters", "n": 4}, {"k": "partwhole", "whole": 4, "parts": ["?", "?"]}])],
    "youdo": [_ns(4, 1), _ns(2, 4), _ns(6, 3, whole_first=True),
              dict(_ns(9, 0), concrete=["Put 9 counters on one part circle.", "Leave the other part empty: 0.", "Slide them up: still 9."], say="“9 plus 0 is equal to 9. 0 is nothing.”"),
              dict(_ns(2, 5), visual=["Count the picture: 2 red and 5 yellow.", "Count them all: 7.", "7 is not 8: circle False."], say="“2 plus 5 is equal to 7, not 8. False.”")],
    "exit": [_ns(3, 4), _ns(7, 2, whole_first=True, find="part") | dict(say="“9 is equal to 7 plus 2.”")],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count apples.", steps=["Touch each apple once.", "Say 1 number for each.", "Write 6."], point="The last number we say is how many: 6.",
        ell="Frame: “There are 6 apples.”", tier2="Put a counter on each apple.", watch="Counting an apple twice. Response: “Touch each one once.”",
        tools=[{"k": "objects", "kind": "apple", "n": 6}],
        support=dict(concrete=["Put a counter on each apple.", "Move them to a ten frame: 6."], visual=["Cross each apple as you count."], say="“5 and 1 more is 6.”",
                     tools=[{"k": "tenframe", "count": 6}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides of the middle shape: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides.", ell="Frame: “This is a triangle.”", tier2="Trace real shapes.", watch="Circling the square. Response: “Count its sides.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
        support=dict(concrete=["Give a circle, triangle and square block.", "Count the sides: 3 is the triangle."], visual=["Dot each side: 3 dots."],
                     say="“A triangle has 3 sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 20, 30, 40.", "1 more ten.", "Write 50."], point="Counting in 10s adds a whole ten each time.",
        ell="Frame: “After 40 comes 50.”", tier2="Put out ten rods one at a time.", watch="Writing 41. Response: “1 more ten.”",
        tools=[{"k": "hundred", "window": [11, 60], "shade": [20, 30, 40]}],
        support=dict(concrete=["Put out 4 ten rods: 40.", "Add 1 more rod: 50."], visual=["Point down the 10s column: 20, 30, 40, 50."],
                     say="“20, 30, 40, 50.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}])),
    _gd(intro="In this box we count the tens.", steps=["Each rod is 10.", "Count the rods in 10s: 10, 20 ... 60.", "Write 60."], point="Each rod is 1 ten, so we count in 10s: 6 rods is 60.",
        ell="Frame: “6 tens is 60.”", tier2="Slide a finger along each rod: “10.”", watch="Writing 6. Response: “Each rod is 10. Count in 10s.”",
        tools=[{"k": "bundles", "tens": 6, "ones": 0}],
        support=dict(concrete=["Put out 6 ten rods.", "Touch each rod and say 10, 20, 30, 40, 50, 60."], visual=["Write 10 on each rod.", "Count in 10s: 60."],
                     say="“6 tens is 60.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "window": [1, 60], "multiples": 10}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A number sentence says a part-whole: the part-whole model (the lesson's model: part + part = whole, or whole = part +
# part) first; the two parts in two colours on a ten frame (count all for the whole) second; the balance (planned
# equationbalance: = means "the same as", so 9 = 5 + 4 and 5 + 4 = 9 both balance, 2 + 5 = 8 does not) third.
from lessons import set_best, set_support_tools  # noqa: E402
PW = lambda w, a, b, **k: dict({"k": "partwhole", "whole": w, "parts": [a, b]}, **k)
TF = lambda a, b: {"k": "tenframe", "count": a, "count2": b}
EB = lambda l, r: {"k": "equationbalance", "left": l, "right": r, "show": "cubes"}
PM = lambda w, a, b, **k: dict({"k": "partmat", "whole": w, "parts": [a, b], "start": "parts"}, **k)
NS = lambda a, b, whole_first=False: [PW("?", a, b, answer=a + b), TF(a, b), EB(f"{a + b}", f"{a} + {b}") if whole_first else EB(f"{a} + {b}", f"{a + b}")]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 6, "kind": "apple", "layout": "line"}, {"k": "objects", "kind": "apple", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "hundred", "window": [11, 60], "shade": [20, 30, 40], "hide": [50]}, {"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [20, 30, 40, {"at": 50, "show": "?", "answer": 50}]}],
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "window": [1, 60], "multiples": 10}, {"k": "rod", "n": 6}],
    ],
    "prereq": [
        [PW(5, 2, "?", answer=3), TF(2, 3), PM(5, 2, 3, start="whole", hide="part")],
        [{"k": "tenframe", "count": 5}, {"k": "countmat", "n": 5, "kind": "counter", "layout": "scatter"}, {"k": "counters", "n": 5}],
        [{"k": "counters", "n": 4}, {"k": "fingers", "n": 4}, EB("4", "4")],
    ],
    "ido": [[PW(3, 2, 1), TF(2, 1), EB("2 + 1", "3")], [PW(9, 5, 4), TF(5, 4), EB("9", "5 + 4")]],
    "wedo": [NS(2, 3), [PW(7, 1, 6), EB("1", "6 + 7"), TF(1, 6)], [PW(4, "?", "?", answers=[3, 1]), {"k": "counters", "n": 4, "rows": 4}, PM(4, 3, 1, start="whole")]],
    "youdo": [NS(4, 1), NS(2, 4), NS(6, 3, True), [PW("?", 9, 0, answer=9), {"k": "tenframe", "count": 9}, EB("9 + 0", "9")], [PW("?", 2, 5, answer=7), EB("2 + 5", "8"), TF(2, 5)]],
    "exit": [NS(3, 4), [PW(9, "?", 2, answer=7), TF(7, 2), EB("9", "? + 2")]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 6}, {"k": "objects", "kind": "apple", "n": 6}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "window": [11, 60], "shade": [20, 30, 40, 50]}),
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "window": [1, 60], "multiples": 10}),
    ],
    "prereq": [(PM(5, 3, 2), PW(5, 3, 2)), ({"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}), ({"k": "counters", "n": 4}, {"k": "fingers", "n": 4})],
    "ido": [(PM(3, 2, 1), PW(3, 2, 1)), (PM(9, 5, 4), PW(9, 5, 4))],
    "wedo": [(PM(5, 2, 3), PW(5, 2, 3)), (PM(7, 1, 6), PW(7, 1, 6)), ({"k": "counters", "n": 4, "rows": 4}, PW(4, "?", "?"))],
    "youdo": [(PM(5, 4, 1), PW(5, 4, 1)), (PM(6, 2, 4), PW(6, 2, 4)), (PM(9, 6, 3), PW(9, 6, 3)), (PM(9, 9, 0), PW(9, 9, 0)), (PM(7, 2, 5), PW(7, 2, 5))],
    "exit": [(PM(7, 3, 4), PW(7, 3, 4)), (PM(9, 7, 2), PW(9, 7, 2))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[40, 50, 60], answer=50, correct_when='Shows the 50 card: 50', tool={'k': 'hundred', 'window': [11, 60], 'shade': [20, 30, 40], 'hide': [50]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[59, 60, 61], answer=60, correct_when='Shows the 60 card: 60', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 5, 'parts': [2, '?'], 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'counters', 'n': 4}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the number sentence.', frame='2 + 1 = ___', correct_when='Says it (or points while the adult says it): 2 + 1 = 3', tool={'k': 'partwhole', 'whole': 3, 'parts': [2, 1]}),
        dict(mode='say', prompt='Say the number sentence.', frame='9 = 5 + ___', correct_when='Says it (or points while the adult says it): 9 = 5 + 4', tool={'k': 'partwhole', 'whole': 9, 'parts': [5, 4]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): The whole is 5. 2 + 3 = 5', tool={'k': 'partwhole', 'whole': '?', 'parts': [2, 3], 'answer': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 7 = 1 + 6 (or 1 + 6 = 7)', tool={'k': 'partwhole', 'whole': 7, 'parts': [1, 6]}),
        dict(mode='say', prompt='Tell me 2 ways to make 4.', frame='___ and ___ make 4.', correct_when='Says it (or points while the adult says it): Any 2, e.g. 3 + 1 = 4, 2 + 2 = 4, 4 + 0 = 4', tool={'k': 'partwhole', 'whole': 4, 'parts': ['?', '?'], 'answers': [3, 1]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 4 + 1 = 5', tool={'k': 'partwhole', 'whole': '?', 'parts': [4, 1], 'answer': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): The whole is 6. 2 + 4 = 6', tool={'k': 'partwhole', 'whole': '?', 'parts': [2, 4], 'answer': 6}),
        dict(mode='say', prompt='Say the answer.', frame='9 = 6 + ___', correct_when='Says it (or points while the adult says it): 9 = 6 + 3', tool={'k': 'partwhole', 'whole': '?', 'parts': [6, 3], 'answer': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 + 0 = 9', tool={'k': 'partwhole', 'whole': '?', 'parts': [9, 0], 'answer': 9}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 2 and 5 are the parts. The whole is 7, so 2 + 5 = 7.', tool={'k': 'partwhole', 'whole': '?', 'parts': [2, 5], 'answer': 7}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the number sentence.', frame='3 + 4 = ___', correct_when='Says it (or points while the adult says it): 3 + 4 = 7 (or 4 + 3 = 7)', tool={'k': 'partwhole', 'whole': '?', 'parts': [3, 4], 'answer': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 9 = 7 + 2 (9 is the whole)', tool={'k': 'partwhole', 'whole': 9, 'parts': ['?', 2], 'answer': 7}),
    ],
})
