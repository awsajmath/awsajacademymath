"""G3 · Tenths as fractions.
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
Fractions only: decimal notation (0.1) is the next step, so no decimals appear here. Pictures are our own plain
drawings (defs/_yb12.py): bars of 10 equal parts, ten frames, a 0 to 1 number line in tenths, flowers and straws."""
import svg
from lessons import BOX, choices, coins_svg, _gd
from defs._yb12 import (bar10, tframe, dgrid, pw, labeled, unequal_square, circle10, flowers, straws, frame,
                        xeq, row, col, fbars)
from defs._w09_g3g4 import nl

FR = lambda *items, fs=36: xeq(list(items), fs=fs, write=True)
BLANK = (None, None)

L = dict(
    id="G3_Tenths_as_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "numberline", "tenframe", "decimalgrid"],
    grade="Grade 3",
    title="Tenths as fractions",
    ican="I can count tenths and write them as fractions.",
    ccss="3.NF.A.1",
    wrm="WRM Year 4 · Spring Block 4 · Step 1",
    warm_domains=["Add and subtract", "Time", "Money", "Multiply"],
    warm=[
        dict(low=dict(q='<p class="big">36 + 47 =</p>', a="83", slide="36 + 47 = ___"),
             high=dict(q='<p class="big">36 + 47 =</p>', a="83", slide="36 + 47 = ___")),
        dict(low=dict(q=f'Write the time.{svg.clock(3, 45)}', a="3:45", slide="Write the time."),
             high=dict(q=f'Write the time.{svg.clock(3, 45)}', a="3:45", slide="Write the time.")),
        dict(low=dict(q=f'Find the total.{coins_svg([50, 25, 10], grade="Grade 4")}', a="QR 0.85", slide="Find the total."),
             high=dict(q=f'Find the total.{coins_svg([50, 25, 10], grade="Grade 4")}', a="QR 0.85", slide="Find the total.")),
        dict(low=dict(q=f'Write the multiplication.{svg.dot_array(4, 5)}', a="4 × 5 = 20", slide="Write the multiplication."),
             high=dict(q=f'Write the multiplication.{svg.dot_array(4, 5)}', a="4 × 5 = 20", slide="Write the multiplication.")),
    ],
    prereq=[
        dict(q=f'Write the fraction that is shaded.<div class="vis">{fbars([dict(d=8, k=4, lab=None)], unit=150, h=40, label=False)}</div><p class="frame">{BOX}</p>',
             a="4/8", slide="What fraction is shaded? (4 of 8 equal parts)"),
        dict(q=f'Write the fraction that is <b>not</b> shaded.<div class="vis">{fbars([dict(d=5, k=3, lab=None)], unit=150, h=40, label=False)}</div><p class="frame">{BOX}</p>',
             a="2/5", slide="What fraction is not shaded? (3 of 5 equal parts are shaded)"),
        dict(q=f'Complete the part-whole model.<div class="vis">{pw((8, 8), [(4, 8), "?", (3, 8)], r=32, gap=8, fs=20)}</div><p class="frame">? = {BOX}</p>',
             a="1/8", slide="Complete the part-whole model: 8/8 = 4/8 + ___ + 3/8"),
    ],
    intro=dict(
        vocab=[("tenth", "1 of 10 equal parts of 1 whole"), ("equal parts", "parts that are the same size"),
               ("whole", "all 10 tenths together")],
        svg=col(bar10(1, brace=True, w=500, h=60), FR((1, 10), fs=34), gap=6),
        rule="Split 1 whole into 10 equal parts. Each part is 1 tenth: 1/10. Count the tenths. The denominator is 10.",
        stem="The whole is split into 10 equal parts. There are ___ tenths. ___/10 is shaded.",
    ),
    ido=[
        dict(wide=True, prompt="What fraction of the flowers are blue?",
             svg=flowers(["blue"] * 3 + ["orange"] * 7),
             work=frame(f'There are {BOX} flowers. {BOX} are blue.') + frame(f'The fraction is {BOX}'),
             a="3/10. There are 10 flowers. 3 are blue.",
             notes="SAY: 'Count all the flowers: 10. That is the whole. Count the blue flowers: 3.' Write 3/10. "
                   "SAY: '3 out of 10 flowers are blue. 3 tenths.'"),
        dict(wide=True, prompt="1 whole is split into 10 equal parts. What fraction is shaded?",
             svg=bar10(1, brace=True, w=600, h=70),
             work=frame(f'Each part is {BOX}'),
             a="1/10",
             notes="SAY: 'This bar is 1 whole.' Touch and count the parts: 1 to 10. 'Are the parts equal? Yes. "
                   "So each part is 1 tenth.' Write 1/10. SAY: 'When a whole is split into 10 equal parts, 1 part is 1/10.'"),
        dict(wide=True, prompt="Count in tenths. Complete the number line.",
             svg=nl(10, 0, 1, w=640, fs=24, marks={1: (1, 10), 2: (2, 10), 4: (4, 10), 5: (5, 10), 7: (7, 10), 8: (8, 10)},
                    boxes={3, 6, 9}),
             a="3/10 · 6/10 · 9/10 · then 10/10 = 1",
             notes="SAY: 'The line goes from 0 to 1. It is split into 10 equal parts.' Count each jump: 1 tenth, "
                   "2 tenths … Write 3/10, 6/10, 9/10. Point to 1: '10 tenths is the same as 1 whole.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Which pictures show tenths? Circle them.",
             svg=labeled([unequal_square(150), circle10(1, r=74), bar10(1, w=280, h=70),
                          fbars([dict(d=5, k=1, lab=None)], unit=200, h=70, label=False)], gap=20),
             work=choices(["A", "B", "C", "D"]),
             a="B and C. A has 10 parts that are not equal. D has 5 equal parts (fifths).",
             notes="ASK for each picture: 'How many parts? Are they equal?' A: 10 parts, not equal: NOT tenths. "
                   "D: equal parts, but only 5: fifths. B and C: 10 equal parts: tenths."),
        dict(wide=True, prompt="Write the fraction for each ten frame.",
             svg=labeled([tframe(5, lab="", cell=50), tframe(5, lab="", cell=50, at=[0, 2, 4, 6, 8])], gap=50),
             work=frame(f'A: {BOX} &nbsp; B: {BOX}'),
             a="5/10 and 5/10. Both show 5 tenths. The counters are just in different places.",
             notes="ASK: 'How many squares in the ten frame?' (10.) 'How many counters?' (5.) Both are 5/10. "
                   "SAY: 'Moving the counters does not change the fraction.'"),
        dict(prompt="Write the fractions.", svg=bar10(4, w=300, h=72), work=frame(f'Shaded: {BOX} &nbsp; Not shaded: {BOX}'),
             a="Shaded 4/10. Not shaded 6/10.",
             notes="Partners count the shaded parts (4), then the white parts (6). ASK: 'What do 4/10 and 6/10 make?' (10/10, 1 whole.)"),
        dict(prompt="Jassim has 10 straws. The 10 straws are 1 whole. Jassim gives 5 straws to Mo. Jassim gives 2 straws to Majid. "
                    "What fraction does Jassim have left?",
             svg=straws(10, h=100, gap=20), work=frame(f'Jassim has {BOX} left.'),
             a="3/10 (10 − 5 − 2 = 3 straws, 3 out of 10)",
             notes="Act it out with 10 real straws. ASK: 'How many does Jassim give away?' (5 and 2, so 7.) 'How many are left?' (3.) "
                   "'10 straws are 1 whole, so each straw is 1/10. Jassim has 3/10 left.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the fraction that is shaded.", svg=bar10(8, w=300, h=72), work=frame(f'Shaded: {BOX}'), a="8/10"),
        dict(stars=1, prompt="Write the fraction for the ten frame.", svg=tframe(6, lab="", cell=52), work=frame(f'Fraction: {BOX}'), a="6/10"),
        dict(stars=1, prompt="Color 3/10 of the bar.", svg=bar10(0, w=300, h=64, write=True), a="Any 3 of the 10 parts colored"),
        dict(stars=2, wide=True, prompt="Count in tenths. Complete.",
             svg=col(xeq([(2, 10), ",", (3, 10), ",", "?", ","], fs=34, write=False), xeq([(5, 10), ",", "?", ",", "?"], fs=34, write=False), gap=6),
             work=frame(f'{BOX} &nbsp; {BOX} &nbsp; {BOX}'),
             a="4/10 · 6/10 · 7/10"),
        dict(stars=2, wide=True, prompt="Write the fraction at each arrow.",
             svg=nl(10, 0, 1, w=320, fs=20, arrows={4: None, 8: None}),
             a="4/10 and 8/10"),
        dict(stars=2, prompt="Circle the pictures that show 4/10.",
             svg=col(row(labeled([bar10(4, w=250, h=64), bar10(4, w=250, h=64, unequal=True)], gap=20)), labeled([circle10(4, r=56)]).replace(">A<", ">C<"), gap=8),
             work=choices(["A", "B", "C"]),
             a="A and C. B has 10 parts, but they are not equal."),
        dict(stars=3, prompt="Khadija has 10 pencils. The 10 pencils are 1 whole. Khadija gives 4 to Saad. Khadija gives 1 to Eman. What fraction does Khadija have left?",
             work=frame(f'Khadija has {BOX} of the pencils left.'), a="5/10 (10 − 4 − 1 = 5)"),
        dict(stars=3, prompt="Complete the part-whole model.", svg=pw((10, 10), [(2, 10), (5, 10), "?"], r=44, fs=26), work=frame(f'? = {BOX}'),
             a="3/10 (2 + 5 + 3 = 10 tenths)"),
    ],
    exit=[
        dict(wide=True, prompt="Write the fraction that is shaded. Write the fraction that is not shaded.",
             svg=bar10(7, w=520, h=80),
             work=frame(f'Shaded: {BOX} &nbsp; Not shaded: {BOX}'),
             a="Shaded 7/10. Not shaded 3/10."),
        dict(wide=True, prompt="Count in tenths. What comes next?",
             svg=xeq([(8, 10), ",", (9, 10), ",", "?"], fs=34, write=False), work=frame(f"? = {BOX}"), a="10/10"),
    ],
)

# ---------- Guide D (Y4 Spr B4 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 1 · Tenths as fractions"
L["guide_url"] = "https://drive.google.com/file/d/1agAq4eR8AJNMu0lCXUic29EK4zMTf2Kf/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When 1 whole is split into 10 equal parts, each part is 1 tenth (1/10): “The whole is split into 10 equal parts. There are ___ tenths. ___/10 is shaded.”</p>
<div class="dnm"><b>Do not miss:</b> the parts must be EQUAL to be tenths. The denominator is always 10: it is the number of equal parts in 1 whole.</div>
<h4>Key model</h4><p>A bar split into 10 equal parts, a ten frame and a 0 to 1 number line in tenths.</p>
<h4>Avoid</h4><p>Decimals (0.1) and the word “point”: that is the next step. Say “1 tenth” and write 1/10.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, time, money, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Fraction shaded: 4/8.</li><li>Fraction not shaded: 2/5.</li><li>Parts make a whole: 8/8 = 4/8 + 1/8 + 3/8.</li></ul>
<div class="dnm"><b>Gate:</b> if “equal parts” is not secure, tenths will not make sense. Run the instructional assistant pre-teach: split 1 whole into 10 equal parts; count on and back in tenths on a number line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenth</b> = 1 of 10 equal parts of 1 whole</li><li><b>equal parts</b> = parts that are the same size</li><li><b>whole</b> = all 10 tenths together</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts is the whole split into?”</li><li>“Are all the parts equal? Then each part is 1 tenth.”</li><li>“How many tenths are shaded? Write it as a fraction.”</li><li>“What comes after 9/10?”</li></ul>
<h4>Routine</h4><p>See it, touch each part, say “___ tenths”, write ___/10.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>10 flowers, 3 blue: 3/10.</li><li>A bar split into 10 equal parts: each part is 1/10.</li><li>Count in tenths on a number line to 10/10 = 1 whole.</li></ol>
<h4>Watch for</h4><ul><li><b>Unequal parts called tenths:</b> “Are the parts equal? If not, they are not tenths.”</li><li><b>Writes 3/7 (shaded over not shaded):</b> “The denominator is ALL the parts: 10.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the equal parts in the whole, partner B counts the shaded parts; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Counters moved, fraction changes:</b> “Still 5 out of 10. 5/10.”</li><li><b>Jassim's straws: answers 7/10:</b> “7 is what he gave away. How many are left?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is this 1/10 or not?” before “Why?” Shade one tenth before shading several.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Strips of 10 and a 0 to 1 number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 10 equal parts, count the tenths, write ___/10. Leave the ★★★ story and part-whole problems until the bar and the number line are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7/10 shaded, 3/10 not shaded. Shows: reads tenths from a bar.</li><li>8/10, 9/10, 10/10. Shows: counts in tenths; 10/10 is 1 whole.</li></ul>
<h4>Show call</h4><p>Show a bar of 10 equal parts and a bar of 10 unequal parts. “Which one shows tenths? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is split into 10 equal parts.” “There are ___ tenths, so ___/10 is shaded.” “10 tenths is 1 whole.”</p><h4>Support</h4><p>Strips of 10 equal parts, a ten frame and a 0 to 1 number line in tenths.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a clock, play coins (0.50, 0.25, 0.10) and counters ready.")
L["learn_guide"] = _gd(intro="In this part we learn what 1 tenth is.",
    point="1 whole split into 10 equal parts: each part is 1 tenth. The parts must be equal; the denominator is 10 because there are 10 parts in 1 whole.",
    ell="Pre-teach 3 words: tenth, equal parts, whole. Touch each part of the bar as you say “1 tenth”.",
    student="“The whole is split into 10 equal parts. 1 part is 1/10.” Rehearse: choral, partner, alone.",
    tier2="Fold a paper strip into 10 equal parts. Color 1 part. Say “1 tenth”.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we write the fraction that is shaded.",
        steps=["Count all the equal parts: 8.", "Count the shaded parts: 4.", "Write 4/8."],
        tools=[{"k": "fractionbar", "den": 8, "shaded": 4, "bars": 1}],
        point="Numerator: the shaded parts. Denominator: all the equal parts in the whole.",
        say="“How many equal parts? How many are shaded?”",
        ell="Frame: “___ out of ___ parts are shaded.”", tier2="Touch and count each part.",
        watch="Writing 4/4 (shaded over white). Response: “The denominator is ALL the parts: 8.”"),
    _gd(intro="In this problem we write the fraction that is not shaded.",
        steps=["Count all the equal parts: 5.", "Count the white parts: 2.", "Write 2/5."],
        tools=[{"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}],
        point="Not shaded: count the white parts.", say="“Which parts are NOT shaded?”",
        ell="Teach “not shaded = white”. Point to the white parts.", tier2="Cover the shaded parts with a hand.",
        watch="Writing 3/5. Response: “That is shaded. Count the white parts.”"),
    _gd(intro="In this problem we find the missing part of 8/8.",
        steps=["8/8 is 1 whole.", "Add the parts we know: 4/8 + 3/8 = 7/8.", "1 more eighth makes 8/8: write 1/8."],
        tools=[{"k": "partwhole", "whole": "8/8", "parts": ["4/8", "?", "3/8"]}, {"k": "fractionbar", "den": 8, "shaded": 7, "bars": 1}],
        point="The parts make the whole: 4 eighths + 1 eighth + 3 eighths = 8 eighths.",
        say="“How many more eighths make 8/8?”",
        ell="Frame: “4 eighths and 3 eighths make ___ eighths.”", tier2="Count 8 counters: 4 and 3, how many more?",
        watch="Writing 1/1 or 7/8. Response: “The parts are eighths. What makes 8 eighths?”",
        stuck="Gate: if equal parts are not secure, run the instructional assistant pre-teach first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the fraction of the flowers that are blue.",
        steps=["Count all the flowers: 10. That is the whole.", "Count the blue flowers: 3.", "Write 3 over 10: 3/10."],
        tools=[{"k": "objects", "kind": "flower", "items": [{"kind": "flower", "n": 3, "color": "blue"}, {"kind": "flower", "n": 7, "color": "orange"}]},
               {"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1}],
        point="10 things make the whole, so each flower is 1 tenth: 3 blue flowers are 3/10.",
        say="“There are 10 flowers altogether. 3 out of 10 flowers are blue.”",
        student="“3 out of 10 flowers are blue. That is 3/10.”",
        ell="Point to each flower and count aloud. Chorus “3 tenths”.", tier2="Use 10 real counters: 3 blue, 7 orange.",
        watch="Writing 3/7 (blue over orange). Response: “The denominator is ALL the flowers: 10.”"),
    _gd(intro="In this problem we learn what 1 tenth is.",
        steps=["The bar is 1 whole.", "Touch and count the equal parts: 10.", "1 part is shaded: 1/10."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1, "labelParts": True}, {"k": "decimalgrid", "grid": 10, "shaded": 1}],
        point="1 whole split into 10 EQUAL parts: each part is 1/10.",
        say="“When a whole is split into 10 equal parts, 1 of those parts is worth 1/10.”",
        student="“1 part is 1 tenth. 1/10.”",
        ell="Teach “tenth” with the gesture: 10 fingers up, then 1 finger.", tier2="Fold a paper strip into 10 equal parts.",
        watch="Saying “point one”. Response: “Today we say 1 tenth and write 1/10.”"),
    _gd(intro="In this problem we count in tenths on a number line.",
        steps=["The line goes from 0 to 1.", "Count the jumps: 10 equal jumps.", "Count in tenths: 1/10, 2/10, 3/10 …", "Write the missing tenths.", "10/10 is at 1: 1 whole."],
        tools=[{"k": "numberline", "from": 0, "to": 1, "den": 10}, {"k": "fractionbar", "den": 10, "shaded": 10, "bars": 1}],
        point="Counting in tenths: the numerator counts on, the denominator stays 10; 10/10 = 1.",
        say="“1 tenth, 2 tenths, 3 tenths … 10 tenths is 1 whole.”",
        student="“10 tenths is the same as 1 whole.”",
        ell="Choral count with a clap on each tenth.", tier2="Jump a finger along each jump.",
        watch="Writing 3/3 or 4/11. Response: “The denominator stays 10. Only the numerator counts on.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the pictures that show tenths.",
        steps=["Count the parts in each picture.", "Ask: are the parts equal?", "10 equal parts: tenths. Circle it.", "Circle B and C."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1}, {"k": "fractionbar", "den": 5, "shaded": 1, "bars": 1}],
        point="Tenths need 10 parts AND equal parts.", say="“How many parts? Are they equal?”",
        student="“A is not tenths. The parts are not equal.”",
        ell="Forced choice per picture: “tenths or not?”", tier2="Lay a strip of 10 equal parts on each picture.",
        watch="Circling A (10 parts, not equal). Response: “Are all the parts the same size?”"),
    _gd(intro="In this problem we write the fraction for 2 ten frames.",
        steps=["Count the squares: 10. That is the whole.", "Count the counters: 5.", "Write 5/10 for both frames."],
        tools=[{"k": "tenframe", "count": 5}, {"k": "fractionbar", "den": 10, "shaded": 5, "bars": 1}],
        point="Where the counters sit does not matter: 5 out of 10 is 5/10.", say="“Did the number of counters change?”",
        student="“Both show 5/10.”",
        ell="Frame: “There are ___ counters out of 10.”", tier2="Move the counters on a real ten frame.",
        watch="Saying the second frame is different. Response: “Count the counters. Still 5.”"),
    _gd(intro="In this problem we write the fraction shaded and not shaded.",
        steps=["Count the shaded parts: 4. Write 4/10.", "Count the white parts: 6. Write 6/10.", "Check: 4 tenths and 6 tenths make 10 tenths."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 4}],
        point="Shaded and not shaded make the whole: 4/10 and 6/10 make 10/10.", say="“What do the two fractions make?”",
        student="“4/10 is shaded. 6/10 is not shaded.”",
        ell="Partners: one says shaded, one says not shaded.", tier2="Cover the white parts, then the shaded parts.",
        watch="Writing 6/4. Response: “Out of how many parts? 10.”"),
    _gd(intro="In this problem we find the fraction of the straws Jassim has left.",
        steps=["10 straws are 1 whole. Each straw is 1/10.", "Jassim gives away 5 and 2: 7 straws.", "10 − 7 = 3 straws left.", "Write 3/10."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [5, 2, "?"], "answer": 3}],
        point="A group of 10 things can be 1 whole: each thing is 1 tenth.",
        say="“How many straws are left? What fraction of the whole?”",
        student="“Jassim has 3 straws left. That is 3/10.”",
        ell="Act it out: give 5 real straws to one student, 2 to another.", tier2="Cross out the straws given away.",
        watch="Writing 7/10 (what was given away). Response: “Which straws does Jassim still have?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the fraction that is shaded.",
        steps=["Count the equal parts: 10.", "Count the shaded parts: 8.", "Write 8/10."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 8, "bars": 1}],
        point="Read tenths from a bar: 8 shaded parts is 8/10.",
        tell="“Count every part for the denominator: 10.”", ell="Frame: “There are ___ tenths shaded.”",
        tier2="Touch and count each shaded part.", watch="Writing 8/2. Response: “Out of how many parts? 10.”"),
    _gd(intro="In this problem we write the fraction for a ten frame.",
        steps=["The ten frame is 1 whole.", "Count the counters: 6.", "Write 6/10."],
        tools=[{"k": "tenframe", "count": 6}],
        point="A ten frame is 1 whole; each square is 1 tenth.",
        tell="“Count the counters, not the empty squares.”", ell="Frame: “There are ___ counters out of 10.”",
        tier2="Use a real ten frame and counters.", watch="Writing 4/10 (the empty squares). Response: “Count the counters.”"),
    _gd(intro="In this problem we color 3/10 of the bar.",
        steps=["Read 3/10: 3 tenths.", "Color 3 parts.", "Count the colored parts: 3."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": "?", "bars": 1, "answer": 3}],
        point="Show a fraction: the numerator tells how many parts to color.",
        tell="“Color 3 parts. Not 10.”", ell="Point to the 3 in 3/10 and say “color 3”.",
        tier2="Count aloud as you color: 1, 2, 3.", watch="Coloring 7 parts. Response: “The numerator is 3. Color 3.”"),
    _gd(intro="In this problem we count in tenths.",
        steps=["Read 2/10, 3/10.", "The denominator stays 10.", "Count on the numerator: 4/10, 5/10, 6/10, 7/10."],
        tools=[{"k": "numberline", "from": 0, "to": 1, "den": 10}],
        point="★★ Count in tenths: the numerator goes up by 1 each time.",
        tell="“Only the top number changes.”", ell="Choral count: 2 tenths, 3 tenths …",
        tier2="Point along a 0 to 1 line in tenths.", watch="Writing 4/11. Response: “The denominator stays 10.”"),
    _gd(intro="In this problem we write the tenths at the arrows.",
        steps=["The line is 0 to 1 in 10 equal jumps.", "Count the jumps from 0 to each arrow.", "Write 4/10 and 8/10."],
        tools=[{"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": [{"at": 0.4, "show": "?"}, {"at": 0.8, "show": "?"}], "answers": ["4/10", "8/10"]}],
        point="★★ Each jump on a 0 to 1 line in tenths is 1/10.",
        tell="“Count jumps from 0, not marks.”", ell="Frame: “The arrow points to ___ tenths.”",
        tier2="Jump a finger from 0 and count the jumps.", watch="Writing 5/10 for 4/10 (counting the 0 mark). Response: “Start at 0. Count the jumps.”"),
    _gd(intro="In this problem we find the pictures that show 4/10.",
        steps=["Count the parts in each picture.", "Are they 10 EQUAL parts?", "Count the shaded parts: 4.", "Circle A and C."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}],
        point="★★ 4/10 needs 10 equal parts with 4 shaded.",
        tell="“Check: are the parts equal?”", ell="Forced choice per picture: “4/10 or not?”",
        tier2="Lay a strip of 10 equal parts on each picture.", watch="Circling B. Response: “Are all the parts the same size?”"),
    _gd(intro="In this problem we find the fraction of the pencils Khadija has left.",
        steps=["10 pencils are 1 whole.", "Khadija gives away 4 and 1: 5 pencils.", "10 − 5 = 5 left.", "Write 5/10."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [4, 1, "?"], "answer": 5}, {"k": "fractionbar", "den": 10, "shaded": 5, "bars": 1}],
        point="★★★ A group of 10 is 1 whole; each pencil is 1/10.",
        tell="“Draw 10 pencils. Cross out the ones Khadija gives away.”", ell="Frame: “Khadija has ___ pencils left. That is ___/10.”",
        tier2="Use 10 counters and take away 4, then 1.", watch="Writing 4/10 or 1/10. Response: “How many does Khadija still have?”",
        reveals="Links a group of 10 objects to tenths."),
    _gd(intro="In this problem we find the missing part of 10/10.",
        steps=["10/10 is 1 whole.", "Add the parts we know: 2 tenths + 5 tenths = 7 tenths.", "3 more tenths make 10 tenths: write 3."],
        tools=[{"k": "partwhole", "whole": "10/10", "parts": ["2/10", "5/10", "?"]}, {"k": "fractionbar", "den": 10, "shaded": 7, "bars": 1}],
        point="★★★ Parts of tenths make 10/10, 1 whole.",
        tell="“How many more tenths make 10 tenths?”", ell="Frame: “2 tenths and 5 tenths and ___ tenths make 10 tenths.”",
        tier2="Count on from 7 to 10 on fingers.", watch="Writing 7. Response: “7 tenths are here. How many more to make 10?”",
        reveals="Breaks apart 1 whole into tenths."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write the tenths shaded and not shaded.",
        steps=["Count the shaded parts: 7/10.", "Count the white parts: 3/10."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 7, "bars": 1}],
        point="Read tenths from a bar.", ell="Read the prompt aloud. Point to shaded, then white.",
        tier2="Allow touching and counting each part.", watch="Writing 7/3. Response: “Out of how many parts? 10.”",
        reveals="Numerator = parts counted, denominator = 10."),
    _gd(intro="In this problem we count on in tenths.",
        steps=["Read 8/10, 9/10.", "Count on 1 tenth: 10/10.", "10/10 is 1 whole."],
        tools=[{"k": "numberline", "from": 0, "to": 1, "den": 10}],
        point="Count in tenths to 10/10 = 1 whole.", ell="Frame: “After 9 tenths comes ___ tenths.”",
        tier2="Allow a 0 to 1 line in tenths.", watch="Writing 10/11. Response: “The denominator stays 10.”",
        reveals="Students who stop at 9/10 need the instructional assistant pre-teach tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">36 + 47 =</p>', a="83", slide="36 + 47 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q=f'Write the time.<div class="vis">{svg.clock(3, 45, r=70)}</div><p class="frame">{BOX} : {BOX}</p>', a="3:45 (quarter to 4)",
         slide="Write the time.", strand="Time", when="last term", calc=False),
    dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 10], grade="Grade 3")}</div><p class="frame">{BOX} dh</p>', a="85 dh",
         slide="Find the total: 50 dh, 25 dh and 10 dh. ___ dh", strand="Money", when="last month", calc=False),
    dict(q=f'Write the multiplication for the array.<div class="vis">{svg.dot_array(4, 5, r=12, gap=34)}</div><p class="frame">{BOX} × {BOX} = 20</p>',
         a="4 × 5 = 20 (or 5 × 4 = 20)", slide="Write the multiplication for the array: ___ × ___ = 20", strand="Multiply", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will split 1 whole into 10 equal parts. We will count tenths and write them as fractions."

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wadd, FB, NL, CLK, MON, ARR, PW, DG  # noqa: E402

NLT = lambda *m: NL(0, 1, den=10, labels="all", marks=list(m))


def tf(n, extra=None):
    """support card: n tenths as a fraction."""
    return S([f"Fold a strip into 10 equal parts. Shade {n}.", f"Count all the parts: 10. Count the shaded parts: {n}.", f"{n} out of 10: {n}/10."],
             ["Draw the bar. Write 1 to 10 in the parts.", f"Write {n} on top, 10 under."], "“10 equal parts: each part is 1 tenth.”", [FB(10, n)], extra)


def left(total, a, b, thing):
    k = total - a - b
    return S([f"Take 10 {thing}: 1 whole.", f"Give away {a}, then {b}.", f"Count what is left: {k} out of 10 = {k}/10."],
             [f"Draw a bar of 10 parts. Cross out {a} and {b}.", f"{k} parts are left."], "“The 10 things are the whole.”", [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [a, b, "?"], "answer": k}, FB(10, k)])


done(L, warm=[
    wadd(36, 47),
    W("In this box we read the time 3:45.", ["The hour hand is between 3 and 4: 3.", "The minute hand is on 9: count in 5s to 45.", "3:45, quarter to 4."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 3:45.",
      "Writing 4:45 or 3:9. Response: “The hour hand has not reached 4. The 9 means 45 minutes.”", [CLK("3:45")],
      S(["Set a real clock to 3:45.", "Count the minute hand in 5s: 45."], ["Draw a clock. Shade 3 quarters from 12.", "45 minutes past 3: 3:45."], "“3 quarters past is 45 minutes.”", [CLK("3:45")])),
    W("In this box we find the total of 50 dh, 25 dh and 10 dh.", ["Start with the biggest coin: 50.", "Count on: 75, 85.", "85 dh."],
      "Count on from the biggest coin.", "Frame: “The total is ___ dh.”", "Give play coins: 50, 25 and 10 dh.",
      "Writing 3 (counts the coins). Response: “Read the number on each coin.”", [MON([], [50, 25, 10])],
      S(["Lay the coins biggest first.", "Count on: 50, 75, 85."], ["Draw 3 circles: 50, 25, 10.", "Write the running total under each."], "“Count on from the biggest coin.”", [MON([], [50, 25, 10])])),
    W("In this box we write the multiplication for a 4 by 5 array.", ["Count the rows: 4.", "Count the dots in a row: 5.", "4 × 5 = 20."],
      "Rows × dots in a row = total.", "Frame: “___ rows of ___ is 20.”", "Make 4 rows of 5 counters.",
      "Writing 4 + 5. Response: “Equal rows: multiply.”", [ARR(4, 5, showTotal=True)],
      S(["Make 4 rows of 5 counters.", "Count in 5s: 5, 10, 15, 20."], ["Draw the array. Write 5 by each row.", "4 × 5 = 20, or 5 × 4 = 20."], "“4 rows of 5 is 20.”", [ARR(4, 5, showTotal=True)])),
], sup={
    "prereq": [
        S(["Fold a strip into 8 parts. Shade 4.", "4 out of 8 parts."], ["Draw the bar. Shade 4.", "Write 4/8."], "“4 out of 8 equal parts.”", [FB(8, 4)]),
        S(["Fold a strip into 5 parts. Shade 3.", "Count the white parts: 2."], ["Draw the bar. Put a dot in each white part.", "2 out of 5: 2/5."], "“Count the parts not shaded.”", [FB(5, 3)]),
        S(["Fold a strip into 8 parts. Shade 4, then 3 in another color.", "Count the white parts: 1."], ["Draw the part-whole model with the bar.", "8/8 − 4/8 − 3/8 = 1/8."], "“The parts make the whole.”", [PW("8/8", ["4/8", "?", "3/8"]), FB(8, 7)]),
    ],
    "ido": [
        S(["Count 10 paper flowers: 3 blue, 7 orange.", "3 of the 10 are blue: 3/10."], ["Draw 10 circles. Color 3 blue.", "Write 3/10."], "“The 10 flowers are the whole.”", [FB(10, 3)]),
        tf(1, "1 part of 10 is 1 tenth."),
        S(["Make a floor line from 0 to 1 with 10 equal steps.", "Step and count: 1 tenth, 2 tenths … 10 tenths = 1."], ["Draw the line. Write the tenths under each mark.", "10/10 is at 1."], "“Count in tenths. 10 tenths is 1 whole.”", [NLT("3/10", "6/10", "9/10")]),
    ],
    "wedo": [
        S(["Fold strips into 10 equal parts, 10 unequal parts and 5 parts.", "Only 10 EQUAL parts are tenths."], ["Look at each picture. Count the parts. Are they equal?", "Circle the ones with 10 equal parts."], "“Tenths: 10 equal parts.”", [FB(10, 1), FB(5, 1)]),
        S(["Put 5 counters in a ten frame. Put 5 in another ten frame in a different place.", "Both have 5 out of 10: 5/10."], ["Draw both frames. Count the counters in each.", "Same number, different places."], "“5 of 10 is 5 tenths.”", [{"k": "tenframe", "count": 5}, FB(10, 5)]),
        S(["Fold a strip into 10 parts. Shade 4.", "4 shaded, 6 not shaded."], ["Draw the bar. Write 4/10 over the shaded part and 6/10 over the white part.", "4 + 6 = 10."], "“The shaded and white parts make 10 tenths.”", [FB(10, 4)]),
        left(10, 5, 2, "straws"),
    ],
    "youdo": [
        tf(8),
        S(["Put 6 counters in a ten frame.", "6 out of 10: 6/10."], ["Draw the frame. Count the counters.", "Write 6/10."], "“6 of 10 is 6 tenths.”", [{"k": "tenframe", "count": 6}, FB(10, 6)]),
        S(["Fold a strip into 10 parts.", "Color any 3 parts: 3/10."], ["Draw the bar. Color 3 parts.", "Count: 3 out of 10."], "“Any 3 of the 10 parts.”", [FB(10, 3)]),
        S(["Make a floor line from 0 to 1 in tenths.", "Count on in tenths to each empty box."], ["Draw the line. Write the tenths under each mark.", "Fill the boxes: 4/10, 6/10, 7/10."], "“Count in tenths.”", [NLT("4/10", "6/10", "7/10")]),
        S(["Make a floor line from 0 to 1 in tenths.", "Count the steps to each arrow: 4 and 8."], ["Draw the line. Write the tenths under each mark.", "Read the arrows."], "“Count the jumps from 0.”", [NLT("4/10", "8/10")]),
        S(["Fold strips to match each picture. Shade 4 parts.", "Keep only the ones with 10 equal parts."], ["Look at each picture. Are the 10 parts equal?", "Circle the ones that show 4/10."], "“Tenths must be equal parts.”", [FB(10, 4)]),
        left(10, 4, 1, "pencils"),
        S(["Fold a strip into 10 parts. Shade 2, then 5 in another color.", "Count the white parts: 3."], ["Draw the part-whole model with the bar.", "10/10 − 2/10 − 5/10 = 3/10."], "“The parts make 10 tenths.”", [PW("10/10", ["2/10", "5/10", "?"]), FB(10, 7)]),
    ],
    "exit": [
        S(["Fold a strip into 10 parts. Shade 7.", "7 shaded, 3 not shaded."], ["Draw the bar. Write 7/10 and 3/10.", "7 + 3 = 10."], "“Shaded and not shaded make 10 tenths.”", [FB(10, 7)]),
        S(["Make a floor line from 0 to 1 in tenths.", "Count on: … 8 tenths, 9 tenths, 10 tenths."], ["Draw the line. Write the tenths under each mark.", "10/10 is at 1."], "“After 9 tenths comes 10 tenths: 1 whole.”", [NLT("10/10")]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 36, "b": 47, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 36, "b": 47, "mode": "steps"}, {"k": "pvchart", "digits": 83}],
        [{"k": "clock", "time": "3:45"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 45, "show": "?", "answer": 45}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [9]}],
        [{"k": "coins", "bills": [], "coins": [50, 25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"]], "label": "dh"}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5, "ask": [4]}, {"k": "multchart", "col": 5, "hit": [4, 5]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 8, "shaded": 4, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "4/8", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 4}}],
        [{"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}],
        [{"k": "partwhole", "whole": "8/8", "parts": ["4/8", "?", "3/8"]}, {"k": "fractionbar", "den": 8, "shaded": 7, "bars": 1}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 7}}],
    ],
    "ido": [
        [{"k": "objects", "kind": "flower", "items": [{"kind": "flower", "n": 3, "color": "blue"}, {"kind": "flower", "n": 7, "color": "orange"}]}, {"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 3}}],
        [{"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1, "labelParts": True}, {"k": "decimalgrid", "grid": 10, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.1"}]}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 10}, {"k": "fractionbar", "den": 10, "shaded": 10, "bars": 1}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "1/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 5, 10], "shade": {"10": 1, "5": 1}}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 5}, {"k": "tenframe", "count": 5}, {"k": "fractionbar", "den": 10, "shaded": 5, "bars": 1}],
        [{"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.4"}]}],
        [{"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "3/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 3}}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 10, "shaded": 8, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "8/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 8}}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "tenframe", "count": 6}, {"k": "fractionbar", "den": 10, "shaded": 6}],
        [{"k": "fractionbar", "den": 10, "shaded": "?", "bars": 1, "answer": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends"}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 3}}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 10}, {"k": "fractionbar", "den": 10, "shaded": 0, "labelParts": True}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": [{"at": 0.4, "show": "?"}, {"at": 0.8, "show": "?"}], "answers": ["4/10", "8/10"]}, {"k": "fractionbar", "den": 10, "shaded": 0, "labelParts": True}],
        [{"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "4/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 4}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [4, 1, "?"], "answer": 5}, {"k": "fractionbar", "den": 10, "shaded": 5, "bars": 1}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 5}}],
        [{"k": "partwhole", "whole": "10/10", "parts": ["2/10", "5/10", "?"]}, {"k": "fractionbar", "den": 10, "shaded": 7, "bars": 1}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 10, "shaded": 7, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "7/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 10}, {"k": "fractionbar", "den": 10, "shaded": 0, "labelParts": True}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "base10", "a": 36, "b": 47, "op": "+", "cols": ["T", "O"]}, {"k": "pvchart", "digits": 83}),
        ({"k": "clock", "time": "3:45"}, {"k": "clock", "time": "3:45"}),
        ({"k": "coins", "bills": [], "coins": [50, 25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"]], "label": "dh"}),
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 4}, {"k": "fractionbar", "den": 8, "shaded": 4, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 7}, {"k": "partwhole", "whole": "8/8", "parts": ["4/8", "?", "3/8"]}),
    ],
    "ido": [
        ({"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "objects", "kind": "flower", "items": [{"kind": "flower", "n": 3, "color": "blue"}, {"kind": "flower", "n": 7, "color": "orange"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1, "labelParts": True}),
        ({"k": "numberline", "from": 0, "to": 1, "den": 10}, {"k": "numberline", "from": 0, "to": 1, "den": 10}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1}),
        ({"k": "tenframe", "count": 5}, {"k": "decimalgrid", "grid": 10, "shaded": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 4}, {"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [5, 2, "?"], "answer": 3}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [5, 2, "?"], "answer": 3}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 8}, {"k": "fractionbar", "den": 10, "shaded": 8, "bars": 1}),
        ({"k": "tenframe", "count": 6}, {"k": "decimalgrid", "grid": 10, "shaded": 6}),
        ({"k": "paperfold", "shape": "strip", "parts": 10}, {"k": "fractionbar", "den": 10, "shaded": "?", "bars": 1, "answer": 3}),
        ({"k": "numberline", "from": 0, "to": 1, "den": 10}, {"k": "numberline", "from": 0, "to": 1, "den": 10}),
        ({"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": [{"at": 0.4, "show": "?"}, {"at": 0.8, "show": "?"}], "answers": ["4/10", "8/10"]}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": [{"at": 0.4, "show": "?"}, {"at": 0.8, "show": "?"}], "answers": ["4/10", "8/10"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 4}, {"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [4, 1, "?"], "answer": 5}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [4, 1, "?"], "answer": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "partwhole", "whole": "10/10", "parts": ["2/10", "5/10", "?"]}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "fractionbar", "den": 10, "shaded": 7, "bars": 1}),
        ({"k": "numberline", "from": 0, "to": 1, "den": 10}, {"k": "numberline", "from": 0, "to": 1, "den": 10}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [("youdo", 5)], 45, 170)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
