"""G3 · Equivalent fractions on a number line.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 9 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: double number lines of the SAME length with
the whole numbers lined up, red frames around the points that match, and write-in fraction rows."""
import re
from lessons import SBOX, BOX, choices, _gd as _gd_old  # noqa: F401
from defs._yb18 import nc, gd as _gd, upgrade, Wm, wq, calc as wcalc
from defs._yb24 import finish as yfinish
from lessons import coins_svg
import svg as SV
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
        dict(q=f'Count in fifths. {nl(5, 0, 1, w=220, fs=24, marks={1: (1, 5), 3: (3, 5)}, boxes={2, 4})}', a="2/5 and 4/5", slide="Complete the number line in fifths."),
        dict(q=f'Equivalent means…{choices(["the same value", "the same numbers"])}', a="the same value", slide="What does equivalent mean?"),
        dict(q=f'Count in quarters. {nl(4, 1, 2, w=220, fs=22, marks={2: M(1, 2, 4)}, boxes={1, 3})}', a="1 1/4 and 1 3/4", slide="Complete the number line from 1 to 2 in quarters."),
    ],
    intro=dict(
        vocab=[("equivalent", "the same value"), ("equal divisions", "equal parts between the whole numbers"), ("line up", "the same point, straight down")],
        svg=dnl(3, 12, 0, 1, top="mixed", bot="improper", ring=[1, 2], w=560, fs=26),
        rule="Use two lines of the same length with the whole numbers lined up. Marks at the same point are equivalent.",
        stem="___ and ___ are at the same point, so ___ is equivalent to ___.",
    ),
    ido=[
        dict(prompt="Find the fractions at the same point.", svg=nc(dnl(3, 12, 0, 1, bot="improper", ring=[1, 2], w=480, fs=26)),
             a="2/3 = 8/12 and 4/12 = 1/3",
             notes="ASK: 'Are the lines the same length? Are 0 and 1 lined up?' (Yes.) Put a ruler straight down from 2/3. SAY: '2/3 and 8/12 are at the same point, so 2/3 is equivalent to 8/12.' Then go straight up from 4/12: 1/3."),
        dict(prompt="Use the double number line.", svg=nc(dnl(4, 8, 1, 3, ring=[2, 7], w=480, fs=30, only_top={2, 7}, only_bot=set())),
             a="1 2/4 = 1 4/8 and 2 3/4 = 2 6/8",
             notes="SAY: 'Now the lines go from 1 to 3. Line up 1, 2 and 3 first.' Follow the red frame down from 1 2/4: 1 4/8. 'Same point, same value.'"),
        dict(wide=True, prompt="How many equal divisions? Complete.", svg=nc(dnl(4, 12, 1, 3, bot="wholes", ring=[3], w=480, fs=30, only_top={3})),
             work=f'<p class="frame">There are {BOX} equal divisions between the whole numbers, so it counts in {BOX}.</p>', a="12 divisions: twelfths. 1 3/4 = 1 9/12",
             notes="THINK ALOUD: 'The bottom line has no labels. Count the jumps from 1 to 2: 12. So it counts in twelfths.' Count down the red frame: 1 9/12."),
    ],
    wedo=[
        dict(prompt="Complete the equivalent fractions.", svg=nc(dnl(5, 10, 0, 1, bot="improper", top="improper", ring=[1, 3], w=480, fs=26, only_bot=set(range(0, 11, 2)))),
             a="1/5 = 2/10 and 3/5 = 6/10",
             notes="Partner A runs a finger down from the top mark; partner B reads the bottom. Both say: '1/5 and 2/10 are at the same point.'"),
        dict(prompt="Complete the equivalent fractions.", svg=nc(dnl(9, 3, 1, 2, top="mixed", bot="wholes", ring=[3, 6], w=380, fs=26, only_top={3, 6})),
             a="1 3/9 = 1 1/3 and 1 6/9 = 1 2/3",
             notes="ASK: 'This time the bottom has fewer parts. Which ninth lines up with the first third?' (3/9.) 'Bigger parts, fewer of them.'"),
        dict(prompt="Complete the equivalent improper fractions.", svg=nc(dnl(4, 8, 1, 2, top="improper", bot="improper", ring=[1, 2], w=380, fs=28)),
             a="5/4 = 10/8 and 6/4 = 12/8",
             notes="SAY: 'Improper fractions work the same way.' Follow the frame down from 5/4: 10/8. Then 6/4: 12/8."),
        dict(prompt="Amna says, “2/3 is equivalent to 3/4 because they line up.” Is Amna right?", svg=col(nl(3, 0, 1, w=480, fs=26, label_all=True), nl(4, 0, 1, w=320, fs=26, label_all=True), gap=0),
             work=choices(["Yes", "No"]) + f'<p class="frame">The lines are not the {BOX} length.</p>', a="No. The lines are different lengths, so 0 and 1 are not lined up. 2/3 is not equal to 3/4.",
             notes="ASK: 'Are the lines the same length? Are 0 and 1 lined up?' (No.) SAY: 'Line up 0 and 1 first. Only then do marks at the same point show equivalent fractions.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the equivalent fractions.", svg=nc(dnl(3, 6, 0, 1, top="improper", bot="improper", ring=[1, 2], w=380, fs=30)),
             a="1/3 = 2/6 and 2/3 = 4/6"),
        dict(stars=1, prompt="Complete the equivalent fractions.", svg=nc(dnl(4, 8, 0, 1, top="improper", bot="improper", w=380, fs=28)),
             a="1/4 = 2/8 and 3/4 = 6/8"),
        dict(stars=1, prompt="Complete the equivalent fractions.", svg=nc(dnl(5, 10, 0, 1, top="improper", bot="improper", w=480, fs=26)),
             a="4/5 = 8/10 and 2/5 = 4/10"),
        dict(stars=2, prompt="Complete the equivalent fractions.", svg=nc(dnl(6, 3, 1, 2, w=380, fs=26, only_top={2, 4})),
             a="1 4/6 = 1 2/3 and 1 2/6 = 1 1/3"),
        dict(stars=2, prompt="Count the equal divisions. Complete.", svg=nc(dnl(2, 4, 0, 3, top="mixed", bot="wholes", box_bot=(6, 10), w=480, fs=28)),
             a="1 1/2 = 1 2/4 and 2 2/4 = 2 1/2"),
        dict(stars=2, prompt="Complete the equivalent fractions.", svg=nc(dnl(3, 6, 3, 6, top="mixed", bot="mixed", w=480, fs=26, only_top={4}, only_bot={16})),
             a="4 1/3 = 4 2/6 and 5 4/6 = 5 2/3"),
        dict(stars=3, prompt="Complete the equivalent improper fractions.", svg=nc(dnl(3, 9, 1, 2, top="improper", bot="wholes", w=380, fs=28)),
             a="4/3 = 12/9 and 5/3 = 15/9"),
        dict(stars=3, prompt="Split each quarter into 2 equal parts. Complete.", svg=P(nl(4, 4, 5, w=480, fs=26, write=True), E(M(4, 3, 4), "=", MB(4, 8))),
             a="Each quarter splits into 2 eighths. 4 3/4 = 4 6/8"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Find the fraction equal to 1/3. Complete.", svg=nc(dnl(3, 12, 0, 1, top="improper", bot="improper", w=480, fs=26)),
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
<div class="dnm"><b>Do not miss:</b> the lines must be the same length with the whole numbers lined up. Match by position, not by counting tick marks.</div>
<h4>Key model</h4><p>A double number line (0 to 1, then 1 to 3) with a ruler straight down.</p>
<h4>Avoid</h4><p>A written “× top and bottom” rule (later). Lines of different lengths, except as Amna's mistake to spot.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: shapes, add and subtract, times, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in unit fractions on a line.</li><li>Equivalent = the same value.</li><li>Mixed numbers on a line between 1 and 2.</li></ul>
<div class="dnm"><b>Gate:</b> if students count tick marks instead of jumps, stay here. Count the jumps from 0 to 1 aloud on a printed line first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equivalent</b> = the same value</li><li><b>equal divisions</b> = equal parts between whole numbers</li><li><b>line up</b> = same point, straight down</li></ul>
<h4>Teacher words</h4><ul><li>“Are both lines the same length? Are the whole numbers lined up?”</li><li>“Which mark lines up with this one?”</li><li>“Same point, so what can you say?”</li><li>“How many equal divisions between the whole numbers?”</li></ul>
<h4>Routine</h4><p>Check the lines, find the mark, go straight down, read it, say it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0 to 1: thirds over twelfths.</li><li>1 to 3: quarters over eighths with mixed numbers.</li><li>An unlabeled line: count the divisions first.</li></ol>
<h4>Watch for</h4><ul><li><b>Matches by counting tick marks:</b> “Use the ruler. Same point?”</li><li><b>Misreads the unit:</b> “How many equal divisions between 1 and 2?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A runs a finger or ruler down; partner B reads the bottom line; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Amna (lines of different lengths):</b> “Line up 0 and 1 first.”</li><li><b>Improper unsure:</b> “Same lines, same method.”</li></ul>
<h4>If stuck</h4><p>Give printed lines of the same length and a ruler.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read equivalents straight down on 0 to 1 lines. Leave 3 to 6 and improper lines until 0 to 1 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/3 = 4/12. Shows: reads an equivalent from aligned lines.</li><li>3 1/3 and 6 2/6: No. Shows: justifies with position.</li></ul>
<h4>Show call</h4><p>Amna's lines: “What mistake did Amna make?” (The lines are different lengths, so 0 and 1 are not lined up.)</p>""",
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
        ell="Choral count with a finger on each jump.", tier2="Count jumps, not tick marks, with a finger.",
        watch="Writing 2/4. Response: “The bottom stays 5. Count on the top.”",
        stuck="Gate: if students count tick marks not jumps, practice on a 0 to 1 line first."),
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
        watch="Counting 2 tick marks on the bottom (2/12). Response: “Go straight down, not two tick marks along.”"),
    _gd(point="Lines from 1 to 3 with mixed numbers.", say="“Line up the whole numbers first.”",
        student="“1 2/4 is equivalent to 1 4/8.”",
        ell="Point to 1, 2, 3 on both lines.", tier2="Cover the part of the line you do not need.",
        steps="1. Line up 1, 2, 3. 2. Find 1 2/4. 3. Straight down: 1 4/8.",
        watch="Writing 2/8 (missing the whole). Response: “We are past 1. Keep the whole number.”"),
    _gd(point="Count the equal divisions to know the unit.", say="“How many equal divisions between the whole numbers?”",
        student="“There are 12 equal divisions, so it counts in twelfths.”",
        ell="Frame: “There are ___ equal divisions, so it counts in ___.”", tier2="Count jumps from 1 to 2 with a finger.",
        steps="1. Count jumps from 1 to 2: 12. 2. Twelfths. 3. Count down the frame: 1 9/12.",
        watch="Counting tick marks including 1 (13). Response: “Count the jumps, not the lines.”"),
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
    _gd(point="Lines must be the same length with 0 and 1 lined up (Amna).", say="“Are the lines the same length?”", student="“No. Amna's lines are different lengths.”",
        ell="Frame: “The lines are not the same ___.”", tier2="Lay a ruler under both 0s, then both 1s.",
        watch="Agreeing because the marks look lined up. Response: “Check 0 and 1 first. Do they line up?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Thirds and sixths.",
        steps="1. Find 1/3 on top. 2. Straight down. 3. Read the sixth. 4. Write it.",
        tell="“Use the red frame. Read straight down.”", ell="Frame: “1/3 is equivalent to ___.”",
        tier2="Lay a ruler in the frame.", watch="Writing 1/6. Response: “Go straight down, not one tick mark along.”"),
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
    _gd(point="★★ Count the divisions on an unlabeled line.",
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


# ---------- Year build yb27 (25 Nov): spaced 4-box warm-up (Qatari money), student line, intro / steps / tools on every
# problem, the WHY (same point = same distance from 0 = same value), the CCSS test item NF Q7 in We Do (two number
# lines, quarters above eighths: "Which fraction is equal to 1/4?", 4-option choice). No slash fractions in teacher
# wording (yfinish). ----------
FL = lambda dens, marks, to=1: {"k": "fractionlines", "dens": dens, "to": to, "marks": marks}

L["wedo"][2] = dict(prompt="Use the number lines. Which fraction is equal to 1/4? Circle it.",
                    svg=dnl(4, 8, 0, 1, top="improper", bot="wholes", w=520, fs=28),
                    work=choices(["1/8", "2/8", "3/8", "4/8"]), a="2/8")
L["youdo"][1].update(svg=nc(dnl(4, 8, 0, 1, top="improper", bot="improper", w=380, fs=28)),
                     a="2/4 = 4/8 and 3/4 = 6/8")

# the equations as large frame lines under the picture (stacked fractions, box over the printed denominator), so the
# number lines fill the cell and the numbers students write are big (yb27)
def EQ(*lines):
    sf = lambda d: f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{d}</span></span>'
    return "".join(f'<p class="frame">{re.sub(r"[{]N[}]/(\d+)", lambda m: sf(m.group(1)), t)}</p>' for t in lines)


for sec, i, lines in [("ido", 0, ["2/3 = {N}/12", "4/12 = {N}/3"]), ("ido", 1, ["1 2/4 = 1 {N}/8", "2 3/4 = 2 {N}/8"]),
                      ("ido", 2, ["1 3/4 = 1 {N}/12"]), ("wedo", 0, ["1/5 = {N}/10", "3/5 = {N}/10"]),
                      ("wedo", 1, ["1 3/9 = 1 {N}/3", "1 6/9 = 1 {N}/3"]), ("youdo", 0, ["1/3 = {N}/6", "2/3 = {N}/6"]),
                      ("youdo", 1, ["2/4 = {N}/8", "3/4 = {N}/8"]), ("youdo", 2, ["4/5 = {N}/10", "{N}/5 = 4/10"]),
                      ("youdo", 3, ["1 4/6 = 1 {N}/3", "1 2/6 = 1 {N}/3"]), ("youdo", 4, ["1 1/2 = 1 {N}/4", "2 2/4 = 2 {N}/2"]),
                      ("youdo", 5, ["4 1/3 = 4 {N}/6", "5 4/6 = 5 {N}/3"]), ("youdo", 6, ["4/3 = {N}/9", "{N}/3 = 15/9"]),
                      ("youdo", 7, ["4 3/4 = 4 {N}/8"]), ("exit", 0, ["1/3 = {N}/12"])]:
    p = L[sec][i]
    if sec == "youdo" and i == 7: p["svg"] = nl(4, 4, 5, w=480, fs=26, write=True)
    p["work"] = EQ(*lines) + (p.get("work") or "")

WARM4 = [
    wcalc("9 × 3 =", "27", "Multiplication facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([100, 50, 10], grade="Grade 3"), "QR {B} and {B} dh"), "QR 1 and 60 dh",
       "Count the money: QR 1 note, 50 dh, 10 dh. QR ___ and ___ dh", "Money", "last term"),
    Wm(wq("Round 462 to the nearest 100.", None, "{B}"), "500", "Round 462 to the nearest 100.", "Rounding", "last month"),   # off-grade audit 27 Nov: was round 3,462 to the nearest 1,000 (4.NBT.A.3)
    wcalc("648 + 275 =", "923", "Addition (3-digit)", "last week"),   # off-grade audit 27 Nov: was 3,648 + 2,475 (4.NBT.B.4)
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we count in fifths on a number line.", tools=[{"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "all"}],
             steps=["Count the jumps from 0 to 1: 5.", "Say 1 fifth, 2 fifths, 3 fifths, 4 fifths.", "Write 2/5 and 4/5 in the boxes."],
             point="Each jump is 1 fifth because 5 equal jumps make 1 whole."),
        dict(intro="In this problem we say what equivalent means.", tools=[{"k": "balance"}],
             steps=["Read both choices.", "Equivalent: the same value, like 3 + 3 and 5 + 1.", "Circle “the same value”."]),
        dict(intro="In this problem we count in quarters from 1 to 2.", tools=[{"k": "numberline", "from": 1, "to": 2, "den": 4, "labels": "all"}],
             steps=["Start at 1.", "Count on in quarters: 1 1/4, 1 2/4, 1 3/4.", "Write the missing ones."]),
    ],
    "ido": [
        dict(intro="In this problem we find fractions at the same point.", tools=[FL([3, 12], ["2/3", "4/12"])],
             steps=["Check: same length, 0 and 1 lined up.", "Go straight down from 2/3: 8/12.", "Go straight up from 4/12: 1/3."],
             point="Equivalent fractions are the same distance from 0, so they sit at the same point. 1 third is cut into 4 twelfths, so 2 thirds is 8 twelfths."),
        dict(intro="In this problem the lines go from 1 to 3.", tools=[FL([4, 8], ["1 2/4", "2 3/4"], 3)],
             point="Each quarter is cut into 2 eighths, so the number of parts doubles but the point stays the same."),
        dict(intro="In this problem we count the equal divisions first.", tools=[FL([4, 12], ["1 3/4"], 3)],
             point="We must know the unit before we can name a point: 12 equal divisions between whole numbers means twelfths."),
    ],
    "wedo": [
        dict(intro="In this problem we match fifths and tenths.", tools=[FL([5, 10], ["1/5", "3/5"])],
             steps=["Put a ruler down from 1/5.", "Read the tenth: 2/10.", "Do the same for 3/5: 6/10."],
             point="Each fifth is 2 tenths, so the tenths count is double: same point, same value."),
        dict(intro="In this problem the bottom line has bigger parts.", tools=[FL([9, 3], ["1 3/9", "1 6/9"], 2)],
             steps=["Find 1 3/9 on top.", "Go straight down: 1 1/3.", "Find 1 6/9: down to 1 2/3."],
             point="3 ninths fill 1 third, so fewer, bigger parts can name the same point."),
        dict(intro="In this problem we answer an assessment question: which fraction is equal to 1/4?", tools=[FL([4, 8], [{"at": "1/4", "show": "?"}])],
             point="Equal fractions are at the same point. 1/4 lines up with 2/8 because each quarter is cut into 2 eighths.",
             steps=["Find 1/4 on the top line.", "Go straight down to the bottom line.", "Count the eighths from 0: 1, 2. It is 2/8.", "Circle 2/8."],
             say="“Where is 1 quarter? Go straight down. How many eighths from 0?”", student="“1/4 is equal to 2/8 because they are at the same point.”",
             ell="Frame: “___ is equal to ___ because they are at the same point.” Point to “equal”.",
             tier2="Lay a ruler straight down from 1/4. Count the eighth jumps with a finger.",
             watch="Circling 1/8 (same numerator). Response: “Is 1/8 at the same point as 1/4? Use the ruler.”"),
        dict(intro="In this problem we check what Amna says.", tools=[FL([3, 4], ["2/3", "3/4"])],
             steps=["Are the lines the same length? No.", "0 and 1 are not lined up.", "Circle No.", "2/3 and 3/4 are not equal."],
             point="We can only compare points when 0 and 1 line up: the whole must be the same size."),
    ],
    "youdo": [
        dict(intro="In this problem we match thirds and sixths.", tools=[FL([3, 6], ["1/3", "2/3"])]),
        dict(intro="In this problem we match quarters and eighths.", tools=[FL([4, 8], ["2/4", "3/4"])],
             steps="1. Find 2/4. 2. Lay the ruler straight down. 3. Read the eighth. 4. Repeat for 3/4.",
             ell="Frame: “2/4 is equivalent to ___.”"),
        dict(intro="In this problem we go down and up.", tools=[FL([5, 10], ["4/5", "4/10"])]),
        dict(intro="In this problem we match sixths and thirds.", tools=[FL([6, 3], ["1 4/6", "1 2/6"], 2)]),
        dict(intro="In this problem we count the divisions first.", tools=[FL([2, 4], ["1 1/2", "2 2/4"], 3)]),
        dict(intro="In this problem the lines go from 3 to 6.", tools=[{"k": "numberline", "from": 3, "to": 6, "den": 6, "labels": "all"}]),
        dict(intro="In this problem we match improper fractions.", tools=[FL([3, 9], ["4/3", "15/9"], 2)],
             point="1 whole is 3 thirds and 9 ninths at the same point; each third is 3 ninths, so 4 thirds is 12 ninths."),
        dict(intro="In this problem we split each quarter into 2.", tools=[{"k": "numberline", "from": 4, "to": 5, "den": 8, "labels": "all"}],
             point="Splitting every quarter into 2 equal parts makes eighths. The point does not move, only its name: 4 3/4 = 4 6/8."),
    ],
    "exit": [
        dict(intro="In this problem we find a fraction equal to 1/3.", tools=[FL([3, 12], ["1/3"])],
             steps=["Find 1/3 on top.", "Go straight down.", "Read the twelfth: 4/12."]),
        dict(intro="In this problem we decide and explain.", tools=[{"k": "numberline", "from": 0, "to": 7, "labels": "all", "marks": [3, 6]}],
             steps=["3 1/3 is just after 3.", "6 2/6 is just after 6.", "Different points: circle No. Write why."]),
    ],
}, WARM4, "In this lesson we will find equivalent fractions on two number lines. Fractions at the same point are equal.",
   "Multiplication chart for 9 × 3; QR coins and a note; a 400 to 500 number line for rounding; the column grid for 648 + 275.",
   learn=dict(intro="In this part we learn 3 words: equivalent, equal divisions, line up.",
              point="A point on a number line shows how far a number is from 0. Two fractions at the same point are the same distance, so they have the same value, even with different numbers of parts."))
yfinish(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: I Do 2 is taught on the slides only too)
L["ido"][1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, MON, NL, FL, FB  # noqa: E402


def eq(d1, d2, to, pairs, extra=None):
    """support card: equivalent fractions on 2 number lines (d1 and d2 parts in each whole). pairs: [(f1, f2), ...]."""
    names = " and ".join(f"{a} = {b}" for a, b in pairs)
    return S([f"Fold one paper strip into {d1} equal parts and one the same length into {d2} parts.", "Line up the 0 ends. Put a finger on each fraction.", f"The folds meet at the same place: {names}."],
             [f"Draw 2 lines the same length, 0 to {to}. Split one into {d1} parts in each whole, the other into {d2}.", "Draw a dashed line down from each mark. Same point, same value."],
             "“Same point on the line, same value.”", [FL([d1, d2], to, [a for a, _ in pairs])], extra)


done(L, warm=[
    wmul(9, 3),
    W("In this box we count money: a QR 1 note, 50 dh and 10 dh.", ["The note is QR 1.", "Count the coins: 50, 60 dh.", "QR 1 and 60 dh."],
      "Count the note first, then the coins.", "Frame: “QR ___ and ___ dh.”", "Give play money: a QR 1 note, 50 dh and 10 dh.",
      "Writing 61 (counting each coin as 1). Response: “Read the number on each coin.”", [MON([1], [50, 10])],
      S(["Lay the note, then the coins.", "Count on the coins: 50, 60 dh."], ["Draw the note and 2 circles: 50 and 10.", "Write QR 1 and 60 dh."], "“The note is QR 1. The coins make 60 dh.”", [MON([1], [50, 10])])),
    W("In this box we round 462 to the nearest 100.", ["462 is between 400 and 500.", "The tens digit is 6: 5 or more, round up.", "500."],
      "Find the 2 hundreds on each side. Which is nearer?", "Frame: “462 is nearer ___.”", "Use a number line from 400 to 500.",
      "Writing 400 or 460. Response: “Is 462 past the halfway, 450?”", [NL(400, 500, 10, labels=[400, 450, 500], marks=[462])],
      S(["Make a floor line from 400 to 500. Stand on 462.", "Walk to the nearer end: 500."], ["Draw the line. Mark the halfway 450.", "462 is past halfway: round up."],
        "“462 is nearer 500.”", [NL(400, 500, 10, labels=[400, 450, 500], marks=[462, 450])])),
    wadd(648, 275),
], sup={
    "prereq": [
        S(["Fold a strip into 5 equal parts.", "Count the folds from 0: 1 fifth, 2 fifths, 3 fifths, 4 fifths."], ["Draw a 0 to 1 line in 5 jumps.", "Write each fifth under its mark."], "“Count the jumps in fifths.”", [NL(0, 1, den=5, labels="all")]),
        S(["Put 2 halves of a strip on a balance with 1 whole strip.", "They balance: the same value."], ["Draw 1 half and 2 quarters as bars the same length.", "Same length, same value."], "“Equivalent means the same value.”", [FB(2, 1), FB(4, 2)]),
        S(["Make a floor line from 1 to 2. Fold the gap into 4 equal parts.", "Label 1 1/4, 1 2/4, 1 3/4."], ["Draw the line from 1 to 2 in 4 jumps.", "Write the quarters after the 1."], "“Count in quarters from 1.”", [NL(1, 2, den=4, labels="all")]),
    ],
    "ido": [
        eq(3, 12, 1, [("2/3", "8/12"), ("1/3", "4/12")]),
        eq(4, 8, 3, [("1 2/4", "1 4/8"), ("2 3/4", "2 6/8")]),
        eq(4, 12, 3, [("1 3/4", "1 9/12")], "Count the equal divisions between 2 whole numbers: 12 means twelfths."),
    ],
    "wedo": [
        eq(5, 10, 1, [("1/5", "2/10"), ("3/5", "6/10")]),
        eq(9, 3, 2, [("1 3/9", "1 1/3"), ("1 6/9", "1 2/3")]),
        eq(4, 8, 1, [("1/4", "2/8")]),
        S(["Fold 2 strips: thirds and quarters. Use strips of the SAME length.", "Line up the 0 ends. 2 thirds and 3 quarters do not meet."], ["Draw 2 lines the same length, 0 to 1.", "Mark 2 thirds and 3 quarters. Different points."],
          "“The lines must be the same length, from 0 to 1.”", [FL([3, 4], 1, ["2/3", "3/4"])]),
    ],
    "youdo": [
        eq(3, 6, 1, [("1/3", "2/6"), ("2/3", "4/6")]),
        eq(4, 8, 1, [("2/4", "4/8"), ("3/4", "6/8")]),
        eq(5, 10, 1, [("4/5", "8/10"), ("2/5", "4/10")]),
        eq(6, 3, 2, [("1 4/6", "1 2/3"), ("1 2/6", "1 1/3")]),
        eq(2, 4, 3, [("1 1/2", "1 2/4"), ("2 1/2", "2 2/4")]),
        S(["Make a floor line from 3 to 6 in sixths.", "Every 2 sixths is 1 third. Find 4 1/3 and 5 4/6 on it."], ["Draw the line. Ring each pair of sixths: 1 third.", "4 1/3 = 4 2/6. 5 4/6 = 5 2/3."],
          "“2 sixths make 1 third.”", [NL(3, 6, den=6, labels="all", marks=["4 2/6", "5 4/6"]), FL([3, 6], 3)]),
        eq(3, 9, 2, [("4/3", "12/9"), ("5/3", "15/9")]),
        S(["Make a floor line from 4 to 5 in quarters.", "Fold each quarter in half: 8 eighths.", "4 3/4 lands on 4 6/8."], ["Draw the line in quarters. Draw a mark in the middle of each quarter.", "Count the eighths to 4 3/4: 6."],
          "“1 quarter is 2 eighths.”", [NL(4, 5, den=8, labels="all", marks=["4 6/8"])]),
    ],
    "exit": [
        eq(3, 12, 1, [("1/3", "4/12")]),
        S(["Make a floor line from 0 to 7.", "Stand on 3 1/3 (just past 3). Stand on 6 2/6 (just past 6). Different places."], ["Draw the line. Mark both.", "They are far apart, so they are not equal. 3 1/3 = 3 2/6."],
          "“Equivalent fractions are at the same point.”", [NL(0, 7, 1, labels="all", marks=["3 1/3", "6 2/6"])]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [9]}, {"k": "multchart", "col": 3, "hit": [9, 3]}],
        [{"k": "coins", "bills": [1], "coins": [50, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 160, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 160, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 60 dh", "?"]], "answers": [160]}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [462]}, {"k": "zoomline", "n": 462, "from": 400, "to": 500, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 462}],
        [{"k": "base10", "a": 648, "b": 275, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 648, "b": 275, "mode": "steps"}, {"k": "pvchart", "digits": 923}],
    ],
    "prereq": [
        [{"k": "fractionstrips", "dens": [1, 5]}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "all"}, {"k": "fractionbar", "den": 5, "shaded": 0, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 2, 4], "shade": {"2": 1, "4": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}, {"k": "fractionbar", "den": 2, "shaded": 1}],
        [{"k": "fractionstrips", "dens": [1, 4]}, {"k": "numberline", "from": 1, "to": 2, "den": 4, "labels": "all"}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
    ],
    "ido": [
        [{"k": "fractionlines", "dens": [3, 12], "to": 1, "marks": ["2/3", "4/12"]}, {"k": "fractionstrips", "dens": [1, 3, 12]}, {"k": "fractionbar", "den": 3, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [4, 8], "to": 3, "marks": ["1 2/4", "2 3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [4, 12], "to": 3, "marks": ["1 3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 12]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
    ],
    "wedo": [
        [{"k": "fractionlines", "dens": [5, 10], "to": 1, "marks": ["1/5", "3/5"]}, {"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 5, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [9, 3], "to": 2, "marks": ["1 3/9", "1 6/9"]}, {"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 9, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [4, 8], "to": 1, "marks": [{"at": "1/4", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [3, 4], "to": 1, "marks": ["2/3", "3/4"]}, {"k": "fractionstrips", "dens": [1, 3, 4]}, {"k": "fractionbar", "den": 3, "shaded": 0, "labelParts": True}],
    ],
    "youdo": [
        [{"k": "fractionlines", "dens": [3, 6], "to": 1, "marks": ["1/3", "2/3"]}, {"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 3, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [4, 8], "to": 1, "marks": ["2/4", "3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [5, 10], "to": 1, "marks": ["4/5", "4/10"]}, {"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 5, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [6, 3], "to": 2, "marks": ["1 4/6", "1 2/6"]}, {"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [2, 4], "to": 3, "marks": ["1 1/2", "2 2/4"]}, {"k": "fractionstrips", "dens": [1, 2, 4]}, {"k": "fractionbar", "den": 2, "shaded": 0, "labelParts": True}],
        [{"k": "fractionlines", "dens": [3, 6], "to": 3, "marks": []}, {"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "numberline", "from": 3, "to": 6, "den": 6, "labels": "all"}],
        [{"k": "fractionlines", "dens": [3, 9], "to": 2, "marks": ["4/3", "15/9"]}, {"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 3, "shaded": 0, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 8]}, {"k": "numberline", "from": 4, "to": 5, "den": 8, "labels": "all"}, {"k": "fractionbar", "den": 8, "shaded": 0, "labelParts": True}],
    ],
    "exit": [
        [{"k": "fractionlines", "dens": [3, 12], "to": 1, "marks": ["1/3"]}, {"k": "fractionstrips", "dens": [1, 3, 12]}, {"k": "fractionbar", "den": 3, "shaded": 0, "labelParts": True}],
        [{"k": "numberline", "from": 0, "to": 7, "labels": "all", "marks": [3, 6]}, {"k": "compare", "a": 3, "b": 6, "towers": True}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 3, "showTotal": True}, {"k": "array", "rows": 9, "cols": 3, "showTotal": True}),
        ({"k": "coins", "bills": [1], "coins": [50, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 160, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 160, "+10"]], "label": "dh"}),
        ({"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [462]}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [462]}),
        ({"k": "base10", "a": 648, "b": 275, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 923}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "all"}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "numberline", "from": 1, "to": 2, "den": 4, "labels": "all"}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends"}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 9}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionlines", "dens": [3, 4], "to": 1, "marks": ["2/3", "3/4"]}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends"}),
        ({"k": "numberline", "from": 3, "to": 6, "den": 6, "labels": "all"}, {"k": "numberline", "from": 3, "to": 6, "den": 6, "labels": "all"}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends"}),
        ({"k": "paperfold", "shape": "strip", "parts": 8}, {"k": "numberline", "from": 4, "to": 5, "den": 8, "labels": "all"}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends"}),
        ({"k": "numberline", "from": 0, "to": 7, "labels": "all", "marks": [3, 6]}, {"k": "numberline", "from": 0, "to": 7, "labels": "all", "marks": [3, 6]}),
    ],
})
