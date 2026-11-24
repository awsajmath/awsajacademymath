"""Kindergarten · Write number sentences.
Sources: WRM Y1 Autumn Block 2 Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big counter rows, part-whole models
(with counters in the parts), big and uncluttered for SPED/ELL Kindergarten students."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_addition import triangle_big, square
from defs._k_w11 import crow, pwc, pw, add_sent, whole_sent, two_sents, TF

L = dict(
    id="K_Write_number_sentences", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "cube", "dots"],
    grade="Kindergarten",
    title="Write number sentences",
    ican="I can write a number sentence with + and =.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 3",
    warm_domains=["Order", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">9, 10, 11, {SBOX}</p>', a="12", slide="9, 10, 11, ___"),
             high=dict(q=f'What comes before?<p class="big">{SBOX}, 14, 15</p>', a="13", slide="___, 14, 15")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([2, 7])}', a="7", slide="Which is bigger: 2 or 7?"),
             high=dict(q=f'Circle the <b>smaller</b> number.{choices([15, 11])}', a="11", slide="Which is smaller: 15 or 11?")),
        dict(low=dict(q=f'Circle the <b>square</b>.<div class="vis">{wshapes("tri", "square", "circle")}</div>', a="the square (2nd shape)", slide="Circle the square."),
             high=dict(q=f'Circle the <b>2</b> circles.<div class="vis">{wshapes("square_s", "circle", "circle_s")}</div>', a="the 2nd and 3rd shapes", slide="Circle the 2 circles.")),
        dict(low=dict(q=f'Circle the <b>longer</b> line.<div class="vis">{wlines(90, 180)}</div>', a="the bottom line", slide="Circle the longer line."),
             high=dict(q=f'Circle the <b>shortest</b> line.<div class="vis">{wlines(110, 200, 160)}</div>', a="the top line", slide="Circle the shortest line.")),
    ],
    prereq=[
        dict(q=f'Find the part.<div class="vis">{svg.part_whole(5, [2, None], r=26)}</div>', a="3", slide="The whole is 5. One part is 2. What is the other part?"),
        dict(q=f'How many altogether?<div class="vis">{crow(3, 2, r=14, gap=34)}</div><p class="big">{SBOX}</p>', a="5", slide="3 red and 2 yellow. How many altogether?"),
        dict(q=f'How many?<div class="vis">{crow(4, r=14, gap=34)}</div><p class="big">4 = {SBOX}</p>', a="4", slide="4 counters is equal to ___"),
    ],
    intro=dict(
        vocab=[("+ plus", "put the parts together"), ("= is equal to", "the same as"), ("whole", "all of it")],
        svg=pwc(3, 2, 1, r=70),
        rule="+ means plus: put the parts together. = means is equal to: the same as.",
        stem="___ plus ___ is equal to ___.",
    ),
    ido=[
        dict(prompt="2 red. 1 yellow.", svg=pwc(3, 2, 1),
             work=add_sent(), a="2 + 1 = 3",
             notes="DO: Point to the red part: '2 is a part.' Point to the yellow part: '1 is a part.' Point to the top: 'The whole is 3.' SAY first, then write: '2 plus 1 is equal to 3.' Write 2 + 1 = 3. Touch the + : 'plus'. Touch the = : 'is equal to'. Never say 'equals' or 'makes'."),
        dict(prompt="Write 2 sentences.", svg=pwc(7, 5, 2),
             work=two_sents(), a="5 + 2 = 7 and 2 + 5 = 7",
             notes="SAY: '5 plus 2 is equal to 7.' Write 5 + 2 = 7. THINK ALOUD like Tiny: 'I think I can write a different number sentence.' Swap the 2 parts: '2 plus 5 is equal to 7.' Same parts, same whole."),
        dict(prompt="The whole can go first.", svg=svg.side_by_side(pw(9, [5, 4], r=48, fs=40), crow(5, 4, split=True), gap=50).replace('<svg ', '<svg data-write="1" ', 1),
             work=whole_sent(), a="9 = 5 + 4",
             notes="SAY: 'part plus part is equal to whole, so whole is equal to part plus part.' Point to 9: 'The whole is 9.' Write 9 = 5 + 4. Read it: '9 is equal to 5 plus 4.' Both sides are the same."),
    ],
    wedo=[
        dict(prompt="Find the whole. Write the sentence.", svg=pwc(None, 2, 3),
             work=add_sent(), a="The whole is 5. 2 + 3 = 5",
             notes="ASK: 'How many red? How many yellow? How many altogether?' Write 5 in the whole. Partners say: '2 plus 3 is equal to 5.' Then write it."),
        dict(prompt="Tiny says 1 = 6 + 7. Is Tiny right?", svg=crow(1, 6, split=True),
             work=yes_no() + whole_sent(), a="No. 7 = 1 + 6 (or 1 + 6 = 7)",
             notes="ASK: 'Point to the whole. Is 1 the whole?' No: 7 is the whole. Tiny copied the numbers without thinking. 'Whole is equal to part plus part.' Write 7 = 1 + 6."),
        dict(prompt="Complete the sentence.", svg=pw(8, [2, 6]),
             work=add_sent(2, 6), a="2 + 6 = 8",
             notes="ASK: 'Which are the parts? Which is the whole?' Read together: '2 plus 6 is equal to 8.' Write 8 in the box."),
        dict(prompt="Find 2 ways to make 4.", svg=crow(0, 0, 4, write=True),
             work=two_sents(4), a="Any 2, e.g. 3 + 1 = 4, 2 + 2 = 4, 4 + 0 = 4",
             notes="DO: Colour some counters red and the rest yellow. ASK: 'How many red? How many yellow?' Write the sentence. Then find another way. 4 + 0 = 4 works too: zero is a part."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the whole. Write the sentence.", svg=pwc(None, 2, 4),
             work=add_sent(), a="The whole is 6. 2 + 4 = 6"),
        dict(stars=1, prompt="Find the whole. Complete the sentence.", svg=pw(None, [4, 1]),
             work=add_sent(4, 1), a="4 + 1 = 5"),
        dict(stars=1, prompt="Write the sentence.", svg=pwc(6, 3, 3),
             work=add_sent(), a="3 + 3 = 6"),
        dict(stars=2, prompt="Whole first. Find the whole.", svg=pw(None, [6, 3]),
             work=whole_sent(None, 6, 3), a="9 = 6 + 3"),
        dict(stars=2, prompt="Write the sentence.", svg=pw(None, [9, 0]),
             work=add_sent(), a="9 + 0 = 9"),
        dict(stars=2, prompt="Write 2 sentences. Whole first.", svg=crow(5, 1, split=True),
             work=whole_sent() + whole_sent(), a="6 = 5 + 1 and 6 = 1 + 5"),
        dict(stars=3, prompt="Find 2 ways to make 8.", svg=crow(0, 0, 8, write=True, r=17, gap=40),
             work=two_sents(8), a="Any 2, e.g. 5 + 3 = 8, 4 + 4 = 8, 6 + 2 = 8, 8 + 0 = 8"),
        dict(stars=3, prompt="2 + 5 = 8. True or false?", svg=crow(2, 5, split=True, r=17, gap=40),
             work=TF, a="False. 2 and 5 are the parts. The whole is 7, so 2 + 5 = 7."),
    ],
    exit=[
        dict(wide=True, prompt="The parts are 3 and 4. Write the number sentence.", svg=pw(None, [3, 4]),
             work=add_sent(), a="3 + 4 = 7 (or 4 + 3 = 7)"),
        dict(wide=True, prompt="Complete: 9 = ___ + 2", svg=pw(9, [None, 2]),
             work=whole_sent(9, None, 2), a="7. 9 = 7 + 2 (9 is the whole)"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 3 · Write number sentences"
L["guide_url"] = "https://drive.google.com/file/d/1gIGYXa0ySaus8HAZF7iLNhmHQmnL9NVm/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The + symbol puts the parts together and the = symbol shows the whole is equal to the parts: “___ plus ___ is equal to ___” becomes ___ + ___ = ___.</p>
<div class="dnm"><b>Do not miss:</b> say “is equal to”, never “equals” or “makes”. Say it first, then write it. The parts can swap. The whole can go first: 9 = 5 + 4.</div>
<h4>Key model</h4><p>Part-whole model with double-sided counters, then the number sentence.</p>
<h4>Avoid</h4><p>The − symbol and “take away” (not this step). Treating = as “the answer comes next”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: order, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Part-whole: the whole is 5, one part is 2, the other part is 3.</li><li>Count 2 groups altogether: 3 and 2 is 5.</li><li>4 counters is equal to 4: = means the same as.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name the whole and the 2 parts, stay there. Run the TA pre-teach “first, then, now” animal story before any symbols.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>plus (+)</b> = put the parts together</li><li><b>is equal to (=)</b> = the same as</li><li><b>whole</b> = all of it</li></ul>
<h4>Teacher words</h4><ul><li>“What is one part? What is the other part? What is the whole?”</li><li>“Plus means we put the parts together.”</li><li>“= means is equal to: the same as.”</li><li>“Say it first, then write it.”</li></ul>
<h4>Routine</h4><p>Build it, say the stem, write it, read it back. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the 2 parts and the whole.</li><li>+ means plus: put the parts together.</li><li>= means is equal to.</li><li>Say “2 plus 1 is equal to 3”, then write 2 + 1 = 3.</li><li>Swap the parts: 5 + 2 = 7 and 2 + 5 = 7.</li><li>Only then put the whole first: 9 = 5 + 4.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “equals” or “makes”:</b> model the phrase, chorus “is equal to”.</li><li><b>Thinks 2 + 1 and 1 + 2 are different:</b> swap the counter groups. “Same whole?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a part, the other part, then the whole. Partner B says “___ plus ___ is equal to ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Whole in a part's place (1 = 6 + 7):</b> “Point to the whole. Whole is equal to part plus part.”</li><li><b>Miscounts the whole:</b> count on from the bigger part, check on a ten frame.</li></ul>
<h4>If stuck</h4><p>Give + and = cards: the student only places the numbers. Use 2 + 1 first.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a part-whole mat on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: read a part-whole model, say the stem, write part + part = whole. Leave whole-first sentences and “ways to make 8” until the basic sentence is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Parts 3 and 4: 3 + 4 = 7 (or 4 + 3 = 7). Shows: records part + part = whole.</li><li>9 = ___ + 2: 7. Shows: knows 9 is the whole and reads = as “is equal to”.</li></ul>
<h4>Show call</h4><p>Show 3 + 5 = 8 with counters: “True or false? How do you know?” (True: 3 and 5 are the parts, 8 is the whole.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ plus ___ is equal to ___.” “___ is equal to ___ plus ___.”</p><h4>Support</h4><p>Double-sided counters, a part-whole mat and + / = cards on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: point along a 0 to 20 number track for order; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Name the parts and the whole.", say="“Which is the whole? Which are the parts?”", tier2="Build 5 with counters, cover 2.",
        ell="Big circle gesture for “whole”, cupped hand for “part”. Frame: “The other part is ___.”", watch="Writing 7 (adding 5 and 2). Response: “5 is all of it. 2 is one part. What is left?”",
        stuck="Gate: if the parts and the whole are not secure, run the TA pre-teach before any symbols."),
    _gd(point="Count 2 groups altogether.", say="“How many red? How many yellow? How many altogether?”", watch="Counting only one colour. Response: “Count the red, then keep counting the yellow.”",
        ell="Sweep both hands round both colours for “altogether”. Frame: “There are ___ altogether.”", tier2="Touch each counter once; give real counters to copy the row."),
    _gd(point="= means is equal to: the same as.", say="“4 counters is equal to the number 4.”", ell="Hold up 4 counters and the card 4: “the same.”",
        tier2="Match each counter to a finger: 4 fingers, 4 counters, the number 4.", watch="Writing 5 (counting on). Response: “Count the counters. Is it the same as 4?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="+ puts the parts together. = shows the whole is equal to the parts.",
                       ell="Pre-teach 3 words only: plus, is equal to, whole. Point to the symbol, say the word, students repeat.",
                       student="“___ plus ___ is equal to ___.” Say it before writing. Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build the 2 parts with double-sided counters on a part-whole mat, then write + and =.")
for p, g in zip(L["ido"], [
    _gd(point="Read a part-whole model as part + part = whole.", say="“2 is a part. 1 is a part. The whole is 3. 2 plus 1 is equal to 3.”", student="“2 plus 1 is equal to 3.”",
        ell="Touch each symbol as you say its word: plus, is equal to.", watch="Saying “equals” or “makes”: chorus “is equal to”.",
        tier2="Students put 2 red and 1 yellow counter on their own part-whole mat and slide them up to the whole."),
    _gd(point="The parts can be written in either order.", say="“Can you write a different number sentence?”", student="“I can write it the other way: 2 + 5 = 7.”",
        tier2="Physically swap the 2 counter groups.", watch="Thinking 5 + 2 and 2 + 5 have different wholes. Response: “Count them both. Same parts, same whole: 7.”",
        ell="Teach “swap”: cross your arms. Students say both sentences chorally."),
    _gd(point="The whole can go first: whole = part + part.", say="“The whole is equal to the 2 parts.”", student="“9 is equal to 5 plus 4.”",
        watch="Reading = as “the answer comes next”: read 9 = 5 + 4 aloud, both sides the same.",
        ell="Use a balance gesture for = (two flat hands level). Students read the sentence chorally.", tier2="Put 9 cubes on one side and 5 + 4 cubes on the other: the same."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count each part, find the whole, then write the sentence.", say="“How many red? How many yellow? How many altogether?”", ell="Partners say the stem together, then one alone.",
        tier2="Put real counters on the printed circles.", watch="Writing 2 or 3 in the whole circle. Response: “The whole is all of them. Count red and yellow.”"),
    _gd(point="Check which number is the whole.", say="“Point to the whole. Is 1 the whole?”", student="“Tiny is wrong. 7 is the whole. 7 = 1 + 6.”",
        watch="Copying numbers left to right without matching parts to whole. Response: “Find the whole first. Where does it go?”", reveals="Places the whole correctly.",
        ell="Thumbs up for right, thumbs down for wrong. Frame: “Tiny is wrong. The whole is ___.”", tier2="Forced choice: “Is the whole 1 or 7?” Then write 7 first."),
    _gd(point="Read the model, complete the sentence.", say="“2 plus 6 is equal to?”", tier2="Count on from 6: 7, 8.",
        ell="Students read the sentence aloud with you: “2 plus 6 is equal to 8.”", watch="Writing 4 (the difference). Response: “Plus means put together. Point to the whole: 8.”"),
    _gd(point="One whole, many pairs of parts.", say="“How many red? How many yellow? Find another way.”", stuck="Use real counters: turn some over.", reveals="Finds more than one way to make 4.",
        ell="Teach “another way”. Frame: “Another way is ___ plus ___ is equal to 4.”", tier2="Give 4 double-sided counters to turn over before colouring.",
        watch="Writing the same sentence twice. Response: “Turn over one more counter. What is it now?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count each part, find the whole, write the sentence.", tier2="Put real counters on the printed circles.",
        steps="1. Count the red part: 2. 2. Count the yellow part: 4. 3. Count them all: 6. Write 6 in the whole. 4. Write 2 + 4 = 6.",
        tell="“Find the whole first. Write it in the top circle.”", ell="Frame: “2 plus 4 is equal to 6.” Say it to a partner before writing.",
        watch="Writing 4 + 2 = 4. Response: “The whole is all of them. Count them all.”"),
    _gd(point="Read the model: part + part = whole.", watch="Writing 4 or 1 in the box: “Which is the whole?”",
        steps="1. Find the parts: 4 and 1. 2. Count on from 4: 5. 3. Write 5 in the top circle and in the box.", tell="“The whole is in the top circle. It goes after =.”",
        ell="Touch + and say “plus”, touch = and say “is equal to”. Students read the sentence aloud.", tier2="Point to each number on the model and then to its place in the sentence."),
    _gd(point="Count the counters in each part.", watch="Counting all 6 as one part. Response: “Count the red. Then count the yellow. That is 2 parts.”", steps="1. Count the red: 3. 2. Count the yellow: 3. 3. The whole is 6. 4. Write 3 + 3 = 6.",
        tell="“Both parts are the same. Count each colour.”", ell="Frame: “3 plus 3 is equal to 6.” Choral, then partner.", tier2="Cover the yellow with a card while they count the red."),
    _gd(point="★★ Whole first: find the whole.", watch="Writing 6 or 3 first: “The whole goes first.”", ell="Read: “___ is equal to 6 plus 3.”",
        steps="1. The parts are 6 and 3. 2. Count on from 6: “7, 8, 9.” The whole is 9. 3. Write 9 first. 4. 9 = 6 + 3.", tell="“This time the whole goes first, before the =.”",
        tier2="Give 7 and 2 cubes; join them and count on from 7."),
    _gd(point="★★ Zero is a part: 9 + 0 = 9.", watch="Writing 9 + 0 = 0 or 10. Response: “0 more means none added. 9 and 0 make 9.”", tier2="Show 9 counters and an empty circle.",
        steps="1. The parts are 9 and 0. 2. 0 adds nothing. 3. The whole is 9. 4. Write 9 + 0 = 9.", tell="“Adding 0 does not change the number.”",
        ell="Show an empty hand: “zero, nothing.” Frame: “9 plus 0 is equal to 9.”"),
    _gd(point="★★ Whole first, both orders.", reveals="Can swap the parts in a whole-first sentence.",
        steps="1. Count red: 5. Count yellow: 1. The whole is 6. 2. Write 6 = 5 + 1. 3. Swap the parts. 4. Write 6 = 1 + 5.", tell="“The whole goes first both times. Only the parts swap.”",
        ell="Cross your arms for “swap”. Students read both sentences aloud.", tier2="Give 5 red cubes and 1 yellow cube; swap the groups and read again.",
        watch="Writing 5 = 6 + 1. Response: “Which is the whole? Put it first.”"),
    _gd(point="★★★ Find different ways to make 8.", tier2="Use 8 double-sided counters: shake and drop.", reveals="Knows many pairs make 8. Skip if overloaded.",
        steps="1. Colour some counters red. 2. Colour the rest yellow. 3. Write ___ + ___ = 8. 4. Do it a different way.", tell="“There are 8 counters every time. Your 2 sentences must be different.”",
        ell="Frame: “___ plus ___ is equal to 8.” Partners share their ways.", watch="Changing the whole or repeating a sentence. Response: “Count all of them. Is it still 8? Is this one new?”"),
    _gd(point="★★★ True or false: check parts and whole.", student="“False. 2 and 5 are the parts. The whole is 7.”", reveals="Checks a sentence against the parts and the whole. Skip if overloaded.",
        steps="1. Count the red: 2. 2. Count the yellow: 5. 3. Count them all: 7. 4. 2 + 5 is 7, not 8, so circle False.", tell="“Count the picture. Does it match the sentence?”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Build 2 and 5 with cubes and count the tower.",
        watch="Circling True without counting. Response: “Count it. Is 2 and 5 the same as 8?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Record part + part = whole.", reveals="Writes 3 + 4 = 7 (or 4 + 3 = 7). Students who write 7 + 3 or 3 + 4 = 34 need tomorrow's pre-teach.",
        ell="Read the question aloud and point to the parts.", tier2="Read aloud; allow counters to build 3 and 4.",
        watch="Writing 7 + 3 or 34. Note it; do not correct during the exit ticket."),
    _gd(point="Place the whole correctly; = is balance.", reveals="Finds 7: 9 is the whole. Students who write 11 added 9 and 2.",
        ell="Read aloud: “9 is equal to ___ plus 2.”", tier2="Read aloud; allow 9 counters to split.",
        watch="Writing 11 (adding 9 and 2). Note it for tomorrow."),
]): p["guide"] = g
