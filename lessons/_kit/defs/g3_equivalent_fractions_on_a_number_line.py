"""G3 · Equivalent fractions on a number line.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 9 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: double number lines of the SAME length with
the whole numbers lined up, red frames around the points that match, and write-in fraction rows."""
from lessons import SBOX, BOX, choices, _gd
from defs._w09_g3g4 import M, nl, dnl, xeq, row, col

E = lambda *items, fs=36: xeq(list(items), fs=fs)
P = lambda *s: col(*s, gap=12)
MB = lambda w, d: ("m", w, None, d)

L = dict(
    id="G3_Equivalent_fractions_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Equivalent fractions on a number line",
    ican="I can find equivalent fractions at the same point on two number lines.",
    ccss="3.NF.A.2, 3.NF.A.3.A",
    wrm="WRM Year 4 · Spring Block 3 · Step 9",
    warm_domains=["Shapes", "Add and subtract", "Times", "Money"],
    warm=[
        dict(low=dict(q=f'How many sides does a hexagon have?<p class="big">{SBOX}</p>', a="6", slide="How many sides does a hexagon have?"),
             high=dict(q=f'How many sides in all: 2 triangles and 1 pentagon?<p class="big">{SBOX}</p>', a="11", slide="How many sides in all: 2 triangles and 1 pentagon?")),
        dict(low=dict(q=f'<p class="big">68 + 25 = {SBOX}</p>', a="93", slide="68 + 25 = ___"),
             high=dict(q=f'<p class="big">632 − 457 = {SBOX}</p>', a="175", slide="632 − 457 = ___")),
        dict(low=dict(q=f'<p class="big">7 × 3 = {SBOX}</p>', a="21", slide="7 × 3 = ___"),
             high=dict(q=f'<p class="big">6 × 8 = {SBOX}</p>', a="48", slide="6 × 8 = ___")),
        dict(low=dict(q=f'3 dimes.<p class="big">{SBOX} ¢</p>', a="30¢", slide="3 dimes = ___ cents"),
             high=dict(q=f'4 quarters.<p class="big">$ {SBOX}</p>', a="$1", slide="4 quarters = $___")),
    ],
    prereq=[
        dict(q=f'Count in fifths. {nl(5, 0, 1, w=300, fs=22, marks={1: (1, 5), 3: (3, 5)}, boxes={2, 4})}', a="2/5 and 4/5", slide="Complete the number line in fifths."),
        dict(q=f'Equivalent means…{choices(["the same value", "the same numbers"])}', a="the same value", slide="What does equivalent mean?"),
        dict(q=f'Count in quarters. {nl(4, 1, 2, w=300, fs=22, marks={2: M(1, 2, 4)}, boxes={1, 3})}', a="1 1/4 and 1 3/4", slide="Complete the number line from 1 to 2 in quarters."),
    ],
    intro=dict(
        vocab=[("equivalent", "the same value"), ("equal divisions", "equal parts between the whole numbers"), ("line up", "the same point, straight down")],
        svg=dnl(3, 12, 0, 1, top="mixed", bot="improper", ring=[1, 2], w=560, fs=26),
        rule="Use two lines of the same length with the whole numbers lined up. Marks at the same point are equivalent.",
        stem="___ and ___ are at the same point, so ___ is equivalent to ___.",
    ),
    ido=[
        dict(prompt="Find the fractions at the same point.", svg=P(dnl(3, 12, 0, 1, bot="improper", ring=[1, 2], w=560, fs=26), row(E((2, 3), "=", (None, 12)), E((4, 12), "=", (None, 3)), gap=40)),
             a="2/3 = 8/12 and 4/12 = 1/3",
             notes="ASK: 'Are the lines the same length? Are 0 and 1 lined up?' (Yes.) Put a ruler straight down from 2/3. SAY: '2/3 and 8/12 are at the same point, so 2/3 is equivalent to 8/12.' Then go straight up from 4/12: 1/3."),
        dict(prompt="Use the double number line.", svg=P(dnl(4, 8, 1, 3, ring=[2, 7], w=500, fs=30, only_top={2, 7}, only_bot=set()), row(E(M(1, 2, 4), "=", MB(1, 8)), E(M(2, 3, 4), "=", MB(2, 8)), gap=50)),
             a="1 2/4 = 1 4/8 and 2 3/4 = 2 6/8",
             notes="SAY: 'Now the lines go from 1 to 3. Line up 1, 2 and 3 first.' Follow the red frame down from 1 2/4: 1 4/8. 'Same point, same value.'"),
        dict(wide=True, prompt="How many equal divisions? Complete.", svg=P(dnl(4, 12, 1, 3, bot="wholes", ring=[3], w=500, fs=30, only_top={3}), E(M(1, 3, 4), "=", MB(1, 12))),
             work=f'<p class="frame">There are {BOX} equal divisions between the whole numbers, so it counts in {BOX}.</p>', a="12 divisions: twelfths. 1 3/4 = 1 9/12",
             notes="THINK ALOUD: 'The bottom line has no labels. Count the jumps from 1 to 2: 12. So it counts in twelfths.' Count down the red frame: 1 9/12."),
    ],
    wedo=[
        dict(prompt="Complete the equivalent fractions.", svg=P(dnl(5, 10, 0, 1, bot="improper", top="improper", ring=[1, 3], w=540, fs=26, only_bot=set(range(0, 11, 2))), row(E((1, 5), "=", (None, 10)), E((3, 5), "=", (None, 10)), gap=40)),
             a="1/5 = 2/10 and 3/5 = 6/10",
             notes="Partner A runs a finger down from the top mark; partner B reads the bottom. Both say: '1/5 and 2/10 are at the same point.'"),
        dict(prompt="Complete the equivalent fractions.", svg=P(dnl(9, 3, 1, 2, top="mixed", bot="wholes", ring=[3, 6], w=520, fs=26, only_top={3, 6}), row(E(M(1, 3, 9), "=", MB(1, 3)), E(M(1, 6, 9), "=", MB(1, 3)), gap=40)),
             a="1 3/9 = 1 1/3 and 1 6/9 = 1 2/3",
             notes="ASK: 'This time the bottom has fewer parts. Which ninth lines up with the first third?' (3/9.) 'Bigger parts, fewer of them.'"),
        dict(prompt="Complete the equivalent improper fractions.", svg=P(dnl(4, 8, 1, 2, top="improper", bot="improper", ring=[1, 2], w=500, fs=28), row(E((5, 4), "=", (None, 8)), E((6, 4), "=", (None, 8)), gap=50)),
             a="5/4 = 10/8 and 6/4 = 12/8",
             notes="SAY: 'Improper fractions work the same way.' Follow the frame down from 5/4: 10/8. Then 6/4: 12/8."),
        dict(prompt="Tiny says, “2/3 is equivalent to 3/4 because they line up.” Is Tiny right?", svg=col(nl(3, 0, 1, w=480, fs=26, label_all=True), nl(4, 0, 1, w=320, fs=26, label_all=True), gap=0),
             work=choices(["Yes", "No"]) + f'<p class="frame">The lines are not the {BOX} length.</p>', a="No. The lines are different lengths, so 0 and 1 are not lined up. 2/3 is not equal to 3/4.",
             notes="ASK: 'Are the lines the same length? Are 0 and 1 lined up?' (No.) SAY: 'Line up 0 and 1 first. Only then do marks at the same point show equivalent fractions.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the equivalent fractions.", svg=P(dnl(3, 6, 0, 1, top="improper", bot="improper", ring=[1, 2], w=440, fs=30), row(E((1, 3), "=", (None, 6)), E((2, 3), "=", (None, 6)), gap=30)),
             a="1/3 = 2/6 and 2/3 = 4/6"),
        dict(stars=1, prompt="Complete the equivalent fractions.", svg=P(dnl(4, 8, 0, 1, top="improper", bot="improper", w=460, fs=28), row(E((1, 4), "=", (None, 8)), E((3, 4), "=", (None, 8)), gap=30)),
             a="1/4 = 2/8 and 3/4 = 6/8"),
        dict(stars=1, prompt="Complete the equivalent fractions.", svg=P(dnl(5, 10, 0, 1, top="improper", bot="improper", w=500, fs=26), row(E((4, 5), "=", (None, 10)), E((None, 5), "=", (4, 10)), gap=30)),
             a="4/5 = 8/10 and 2/5 = 4/10"),
        dict(stars=2, prompt="Complete the equivalent fractions.", svg=P(dnl(6, 3, 1, 2, w=460, fs=26, only_top={2, 4}), row(E(M(1, 4, 6), "=", MB(1, 3)), E(M(1, 2, 6), "=", MB(1, 3)), gap=30)),
             a="1 4/6 = 1 2/3 and 1 2/6 = 1 1/3"),
        dict(stars=2, prompt="Count the equal divisions. Complete.", svg=P(dnl(2, 4, 0, 3, top="mixed", bot="wholes", w=500, fs=28), row(E(M(1, 1, 2), "=", MB(1, 4)), E(M(2, 2, 4), "=", MB(2, 2)), gap=50)),
             a="1 1/2 = 1 2/4 and 2 2/4 = 2 1/2"),
        dict(stars=2, prompt="Complete the equivalent fractions.", svg=P(dnl(3, 6, 3, 6, top="mixed", bot="mixed", w=500, fs=26, only_top={4}, only_bot={16}), row(E(M(4, 1, 3), "=", MB(4, 6)), E(M(5, 4, 6), "=", MB(5, 3)), gap=50)),
             a="4 1/3 = 4 2/6 and 5 4/6 = 5 2/3"),
        dict(stars=3, prompt="Complete the equivalent improper fractions.", svg=P(dnl(3, 9, 1, 2, top="improper", bot="wholes", w=460, fs=28), row(E((4, 3), "=", (None, 9)), E((None, 3), "=", (15, 9)), gap=30)),
             a="4/3 = 12/9 and 5/3 = 15/9"),
        dict(stars=3, prompt="Split each quarter into 2 equal parts. Complete.", svg=P(nl(4, 4, 5, w=480, fs=26, write=True), E(M(4, 3, 4), "=", MB(4, 8))),
             a="Each quarter splits into 2 eighths. 4 3/4 = 4 6/8"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Complete. 1/3 = ___/12", svg=P(dnl(3, 12, 0, 1, top="improper", bot="improper", w=560, fs=26), E((1, 3), "=", (None, 12))),
             a="1/3 = 4/12"),
        dict(wide=True, work=choices(["Yes", "No"]) + f'<p class="frame">because {BOX}</p>', prompt="Is 3 1/3 equivalent to 6 2/6? How do you know?", svg=E(M(3, 1, 3), "and", M(6, 2, 6), fs=40),
             a="No. 3 1/3 is near 3 and 6 2/6 is near 6: different points. (3 1/3 = 3 2/6.)"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 9 · Equivalent fractions on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1Q3twBNUoeG9HSu75ufjw-t98l-5p6m2Q/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Equivalent fractions sit at the same point on the number line: when two lines of the same length are split into different equal parts, the marks that line up name the same value. “___ and ___ are at the same point, so ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> the lines must be the same length with the whole numbers lined up. Match by position, not by counting ticks.</div>
<h4>Key model</h4><p>A double number line (0 to 1, then 1 to 3) with a ruler straight down.</p>
<h4>Avoid</h4><p>A written “× top and bottom” rule (later). Lines of different lengths, except as Tiny's mistake to spot.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: shapes, add and subtract, times, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in unit fractions on a line.</li><li>Equivalent = the same value.</li><li>Mixed numbers on a line between 1 and 2.</li></ul>
<div class="dnm"><b>Gate:</b> if students count ticks instead of jumps, stay here. Count the jumps from 0 to 1 aloud on a printed line first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equivalent</b> = the same value</li><li><b>equal divisions</b> = equal parts between whole numbers</li><li><b>line up</b> = same point, straight down</li></ul>
<h4>Teacher words</h4><ul><li>“Are both lines the same length? Are the whole numbers lined up?”</li><li>“Which mark lines up with this one?”</li><li>“Same point, so what can you say?”</li><li>“How many equal divisions between the whole numbers?”</li></ul>
<h4>Routine</h4><p>Check the lines, find the mark, go straight down, read it, say it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0 to 1: thirds over twelfths.</li><li>1 to 3: quarters over eighths with mixed numbers.</li><li>An unlabelled line: count the divisions first.</li></ol>
<h4>Watch for</h4><ul><li><b>Matches by counting ticks:</b> “Use the ruler. Same point?”</li><li><b>Misreads the unit:</b> “How many equal divisions between 1 and 2?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A runs a finger or ruler down; partner B reads the bottom line; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Tiny (lines of different lengths):</b> “Line up 0 and 1 first.”</li><li><b>Improper unsure:</b> “Same lines, same method.”</li></ul>
<h4>If stuck</h4><p>Give printed lines of the same length and a ruler.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read equivalents straight down on 0 to 1 lines. Leave 3 to 6 and improper lines until 0 to 1 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/3 = 4/12. Shows: reads an equivalent from aligned lines.</li><li>3 1/3 and 6 2/6: No. Shows: justifies with position.</li></ul>
<h4>Show call</h4><p>Tiny's lines: “What mistake did Tiny make?” (The lines are different lengths, so 0 and 1 are not lined up.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ and ___ are at the same point, so ___ is equivalent to ___.” “There are ___ equal divisions, so it counts in ___.”</p><h4>Support</h4><p>A ruler and printed lines of the same length.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have shape cards, dimes and quarters.")
L["learn_guide"] = _gd(point="Same point on lines of the same length = equivalent.",
                       ell="Pre-teach 3 words: equivalent, equal divisions, line up. Gesture “straight down” with a flat hand.",
                       student="“___ and ___ are at the same point, so ___ is equivalent to ___.” Rehearse: choral, partner, alone.",
                       tier2="Give a ruler to lay straight down. Keep the lines visible.")
for p, g in zip(L["prereq"], [
    _gd(point="Count in unit fractions on a line.", say="“1 fifth, 2 fifths…”",
        ell="Choral count with a finger on each jump.", tier2="Count jumps, not ticks, with a finger.",
        watch="Writing 2/4. Response: “The bottom stays 5. Count on the top.”",
        stuck="Gate: if students count ticks not jumps, practise on a 0 to 1 line first."),
    _gd(point="Equivalent means the same value.", say="“3 + 3 is equivalent to 5 + 1. Same value.”",
        ell="Pre-teach “value”: how much. Gesture equal with flat hands.", tier2="Forced choice: two options read aloud.",
        watch="Choosing “same numbers”. Response: “1/2 and 2/4: different numbers, same value.”"),
    _gd(point="Mixed numbers on a line from 1 to 2.", say="“After 1, count on in quarters.”",
        ell="Frame: “1 and ___ quarters.”", tier2="Count jumps from 1 aloud.",
        watch="Writing 1/4 under 1 1/4. Response: “We are past 1. Write the whole too.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Marks that line up are equivalent.", say="“Same point, so what can you say?”",
        student="“2/3 and 8/12 are at the same point, so 2/3 is equivalent to 8/12.”",
        ell="Gesture straight down. Frame: “___ is equivalent to ___.”", tier2="Lay a ruler straight down from 2/3.",
        steps="1. Check: same length, 0 and 1 lined up. 2. Find 2/3. 3. Go straight down. 4. Read 8/12. 5. Go up from 4/12: 1/3.",
        watch="Counting 2 ticks on the bottom (2/12). Response: “Go straight down, not two ticks along.”"),
    _gd(point="Lines from 1 to 3 with mixed numbers.", say="“Line up the whole numbers first.”",
        student="“1 2/4 is equivalent to 1 4/8.”",
        ell="Point to 1, 2, 3 on both lines.", tier2="Cover the part of the line you do not need.",
        steps="1. Line up 1, 2, 3. 2. Find 1 2/4. 3. Straight down: 1 4/8.",
        watch="Writing 2/8 (missing the whole). Response: “We are past 1. Keep the whole number.”"),
    _gd(point="Count the equal divisions to know the unit.", say="“How many equal divisions between the whole numbers?”",
        student="“There are 12 equal divisions, so it counts in twelfths.”",
        ell="Frame: “There are ___ equal divisions, so it counts in ___.”", tier2="Count jumps from 1 to 2 with a finger.",
        steps="1. Count jumps from 1 to 2: 12. 2. Twelfths. 3. Count down the frame: 1 9/12.",
        watch="Counting ticks including 1 (13). Response: “Count the jumps, not the lines.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Fifths and tenths.", say="“Which tenth lines up with 1/5?”", student="“1/5 and 2/10 are at the same point.”",
        ell="Partners say the stem in turn.", tier2="Use a ruler down from each fifth.",
        watch="Writing 1/10. Response: “Go straight down from 1/5.”"),
    _gd(point="Fewer, bigger parts on the bottom.", say="“Which third lines up with 1 3/9?”", student="“1 3/9 is equivalent to 1 1/3.”",
        ell="Frame: “___ is equivalent to ___.”", tier2="Use a ruler down from 1 3/9.",
        watch="Writing 1 3/3. Response: “Thirds are bigger. Count the thirds after 1.”"),
    _gd(point="Improper fractions line up the same way.", say="“Same lines, same method.”", student="“5/4 is equivalent to 10/8.”",
        ell="Point to top then bottom while reading.", tier2="Use a ruler.",
        watch="Writing 5/8. Response: “Read the bottom label straight down.”"),
    _gd(point="Lines must be the same length with 0 and 1 lined up (Tiny).", say="“Are the lines the same length?”", student="“No. Tiny's lines are different lengths.”",
        ell="Frame: “The lines are not the same ___.”", tier2="Lay a ruler under both 0s, then both 1s.",
        watch="Agreeing because the marks look lined up. Response: “Check 0 and 1 first. Do they line up?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Thirds and sixths.",
        steps="1. Find 1/3 on top. 2. Straight down. 3. Read the sixth. 4. Write it.",
        tell="“Use the red frame. Read straight down.”", ell="Frame: “1/3 is equivalent to ___.”",
        tier2="Lay a ruler in the frame.", watch="Writing 1/6. Response: “Go straight down, not one tick along.”"),
    _gd(point="Quarters and eighths.",
        steps="1. Find 1/4. 2. Lay the ruler straight down. 3. Read the eighth. 4. Repeat for 3/4.",
        tell="“No frames this time. Use your ruler.”", ell="Frame: “3/4 is equivalent to ___.”",
        tier2="Draw your own frame first.", watch="Writing 3/8. Response: “Is 3/8 at the same point as 3/4?”"),
    _gd(point="Work both ways: fifths and tenths.",
        steps="1. 4/5: down to tenths. 2. 4/10: up to fifths. 3. Write both.",
        tell="“The second one goes UP from the bottom line.”", ell="Frame: “4/10 is equivalent to ___.”",
        tier2="Ruler from the bottom line up.", watch="Writing 4/5 = 4/10. Response: “Same point? Check with the ruler.”"),
    _gd(point="★★ Sixths and thirds from 1 to 2.",
        steps="1. Find 1 4/6. 2. Straight down. 3. Count thirds after 1. 4. Write it.",
        tell="“Keep the whole number 1.”", ell="Frame: “1 4/6 is equivalent to ___.”",
        tier2="Count thirds after 1 with a finger.", watch="Writing 1 4/3. Response: “Count the thirds on the bottom line.”"),
    _gd(point="★★ Count the divisions on an unlabelled line.",
        steps="1. Count jumps from 0 to 1 on the bottom: 4. 2. Quarters. 3. Find each point. 4. Write.",
        tell="“Count the jumps between two whole numbers first.”", ell="Frame: “There are ___ equal divisions, so it counts in ___.”",
        tier2="Number the jumps 1 to 4 lightly.", watch="Calling them halves. Response: “Count the bottom jumps from 1 to 2.”"),
    _gd(point="★★ Lines from 3 to 6.",
        steps="1. Line up 3, 4, 5, 6. 2. Find 4 1/3. 3. Down to sixths. 4. Then 5 4/6 up to thirds.",
        tell="“The whole numbers stay the same. Only the fraction changes.”", ell="Frame: “4 1/3 is equivalent to ___.”",
        tier2="Cover all but 4 to 5 with paper.", watch="Writing 4 1/6. Response: “Use the ruler straight down.”"),
    _gd(point="★★★ Improper fractions on lines from 1 to 2.", student="“4/3 is equivalent to 12/9.”",
        steps="1. 1 = 3/3 = 9/9. 2. Find 4/3. 3. Count ninths on from 9/9: 12/9. 4. Up from 15/9: 5/3.",
        tell="“1 whole is 9/9. Count on from there.”", ell="Frame: “___ is equivalent to ___.”",
        tier2="Write 9/9 under the 1 first.", watch="Writing 4/9. Response: “The bottom counts from 9/9 at 1.”",
        reveals="Applies the line method to improper fractions."),
    _gd(point="★★★ Make your own second line.", student="“4 3/4 = 4 6/8.”",
        steps="1. Split every quarter into 2. 2. Count the new parts: 8. 3. Find 4 3/4. 4. Count eighths: 6.",
        tell="“Split EVERY quarter, the same way.”", ell="Frame: “Each quarter is 2 eighths.”",
        tier2="Mark the middle of each quarter with a dot first.", watch="Splitting only some parts. Response: “Every part gets split.”",
        reveals="Builds the equal divisions themselves."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Read an equivalent from aligned lines.", ell="Read the prompt aloud. Frame: “1/3 is equivalent to ___.”",
        tier2="Allow a ruler.", watch="Writing 1/12. Response: “Straight down from 1/3.”",
        reveals="Reads equivalents by position: 4/12."),
    _gd(point="Justify with position on the line.", ell="Frame: “No, because ___ is near ___.”",
        tier2="Allow a 0 to 7 number line.", watch="Saying yes because 1/3 = 2/6. Response: “Look at the wholes: 3 and 6.”",
        reveals="Uses wholes and position, not just the fraction."),
]): p["guide"] = g
