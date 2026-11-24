"""G3 · Count beyond 1.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 2 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: number lines from 0 to 2 with every whole number marked and equal steps,
arrows to read, boxes to fill, and number tracks to count on and back in unit and non-unit fractions past 1 whole
(mixed numbers). No improper fractions, no comparing (W09)."""
from lessons import SBOX, BOX, choices, lines, _gd
from defs._w07_g3 import mline, track, says_t, xeq, row, col, M
from defs._g4_fractions import barsm

MX = lambda fs=30: xeq([("m", None, None, None)], fs=fs, write=True)       # a mixed number to write

L = dict(
    id="G3_Count_beyond_1", warm_h=30, check_h=48,
    tools=["numberline", "rod", "counters", "grid"],
    grade="Grade 3",
    title="Count beyond 1",
    ican="I can count on and back in fractions past 1 whole.",
    ccss="3.NF.A.1",
    wrm="WRM Year 4 · Spring Block 3 · Step 2",
    warm_domains=["Data", "Add and subtract", "Times", "Shapes"],
    warm=[
        dict(low=dict(q=f'Lunch vote: rice 16, pasta 9. How many more chose rice?<p class="big">{SBOX}</p>', a="7", slide="Lunch vote: rice 16, pasta 9. How many more chose rice?"),
             high=dict(q=f'Lunch vote: rice 16, pasta 9, salad 13. How many votes in all?<p class="big">{SBOX}</p>', a="38",
                       slide="Lunch vote: rice 16, pasta 9, salad 13. How many votes in all?")),
        dict(low=dict(q=f'<p class="big">93 − 58 = {SBOX}</p>', a="35", slide="93 − 58 = ___"),
             high=dict(q=f'<p class="big">459 + 376 = {SBOX}</p>', a="835", slide="459 + 376 = ___")),
        dict(low=dict(q=f'5 boxes with 6 pens in each. How many pens?<p class="big">{SBOX}</p>', a="30", slide="5 boxes with 6 pens in each. How many pens?"),
             high=dict(q=f'<p class="big">56 ÷ 8 = {SBOX}</p>', a="7", slide="56 ÷ 8 = ___")),
        dict(low=dict(q=f'A shape has 4 sides. What is it called?{choices(["triangle", "quadrilateral", "pentagon"])}', a="quadrilateral",
                      slide="A shape has 4 sides. What is it called: triangle, quadrilateral or pentagon?"),
             high=dict(q=f'A shape has 3 more corners than a pentagon. What shape is it?{choices(["hexagon", "octagon", "quadrilateral"])}', a="octagon",
                       slide="A shape has 3 more corners than a pentagon. What shape is it: hexagon, octagon or quadrilateral?")),
    ],
    prereq=[
        dict(q=f'Count in fifths. {track([(1, 5), (2, 5), None, None], fs=24, ch=76, minw=80)}', a="3/5, 4/5", slide="Count in fifths: 1/5, 2/5, ___, ___"),
        dict(q=f'{xeq([(4, 4), "=", "box"], fs=30, write=True)}', a="1", slide="4/4 = ___"),
        dict(q=f'What fraction is shaded? {barsm(3, 2, n=1, w=240, h=44)}{xeq([(None, None)], fs=26, write=True)}', a="2/3", slide="What fraction is shaded?"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction, like 1 1/4"), ("count on", "say the next number each time"),
               ("whole number", "0, 1, 2, 3 and so on")],
        svg=mline(2, 0, 3, w=660, fs=26, show={1, 3, 5}),
        rule="When we count past 1 whole, we keep the whole number and count the parts again: 1/2, 1, 1 1/2, 2, 2 1/2, 3.",
        stem="After 1 comes 1 and ___. After 1 ___ comes ___.",
    ),
    ido=[
        dict(prompt="What number is the arrow pointing to?", svg=mline(5, 0, 1, w=520, fs=26, arrows={3: None}), a="3/5",
             notes="SAY: 'From 0 to 1 there are 5 equal steps: fifths.' Count each jump with a finger: 1/5, 2/5, 3/5. 'The arrow points to 3/5.' Stress: count the jumps, not the lines."),
        dict(prompt="Complete the number line.", svg=mline(4, 0, 2, w=640, fs=24, show={1, 2, 3}, boxes={5, 6, 7}, bw=60), a="1 1/4, 1 2/4, 1 3/4",
             notes="Count on in quarters from 0: 1/4, 2/4, 3/4, 1. THINK ALOUD: 'After 1, I do not start again at 1/4. I have 1 whole AND 1/4: 1 1/4.' Continue: 1 2/4, 1 3/4, 2. Write each."),
        dict(prompt="Count on in 2/6. What are the next two numbers?", svg=track([(2, 6), (4, 6), "1", M(1, 2, 6), None, None], fs=24, ch=80, minw=90, jump="+ 2/6"),
             a="1 4/6, 2",
             notes="SAY: 'Each jump is 2/6.' 2/6, 4/6, then 6/6 is 1. 'Keep the 1: 1 2/6, 1 4/6.' ASK: '1 4/6 and 2/6 more?' (1 6/6: that is 2.) Write 2."),
    ],
    wedo=[
        dict(prompt="Complete the number line.", svg=mline(3, 0, 2, w=600, fs=24, show={1, 2}, boxes={4, 5}), a="1 1/3, 1 2/3",
             notes="Partners count on in thirds together, touching each tick: 1/3, 2/3, 1, 1 1/3, 1 2/3, 2. Partner A writes the first box, partner B the second."),
        dict(prompt="What number is the arrow pointing to?", svg=mline(5, 0, 2, w=620, fs=24, arrows={8: None}), a="1 3/5",
             notes="ASK: 'How many equal steps from 0 to 1?' (5: fifths.) 'Start at 1 and count on.' 1 1/5, 1 2/5, 1 3/5. SAY: 'Start counting from the nearest whole number.'"),
        dict(prompt="Tiny counts on in sixths: 1 4/6, 1 5/6, 2 1/6. Is Tiny right?", svg=track([M(1, 4, 6), M(1, 5, 6), M(2, 1, 6)], fs=24, ch=80, minw=96),
             work=choices(["Yes", "No"]) + f'<p class="frame">Tiny missed {BOX}.</p>', a="No. Tiny missed 2: 1 4/6, 1 5/6, 2, 2 1/6.",
             notes="ASK: 'What is 1 5/6 and 1/6 more?' (1 6/6: 2.) SAY: 'Tiny jumped over the whole number 2.' Chorus the right count."),
        dict(prompt="Count back in quarters. What are the next two numbers?", svg=track(["2", M(1, 3, 4), M(1, 2, 4), None, None], fs=24, ch=80, minw=90),
             a="1 1/4, 1",
             notes="SAY: 'Counting back, the fraction part gets smaller.' 1 3/4, 1 2/4, 1 1/4, then 1. Point to a 0 to 2 line in quarters while counting back."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete the number line.", svg=mline(5, 0, 2, w=720, fs=22, show={1, 2, 3, 4}, boxes={6, 7, 8, 9}, bw=58),
             a="1 1/5, 1 2/5, 1 3/5, 1 4/5"),
        dict(stars=1, prompt="Count on in tenths. What are the next two numbers?", svg=track([(8, 10), (9, 10), "1", None, None], fs=24, ch=80, minw=96),
             a="1 1/10, 1 2/10"),
        dict(stars=1, prompt="What number is the arrow pointing to?", svg=mline(6, 0, 2, w=620, fs=22, arrows={11: None}), a="1 5/6"),
        dict(stars=2, prompt="Count on in fifths. Fill in the missing numbers.", svg=track([M(1, 2, 5), M(1, 3, 5), None, "2", None, M(2, 2, 5)], fs=22, ch=76, minw=84),
             a="1 4/5 and 2 1/5"),
        dict(stars=2, prompt="Tiny counts on in quarters. What should Tiny say after 1?", svg=says_t("Tiny", "3/4, 1, 1/4", w=260),
             work=MX(), a="1 1/4 (not 1/4)"),
        dict(stars=2, prompt="Count back in eighths. What are the next two numbers?", svg=track([M(2, 1, 8), "2", None, None], fs=24, ch=80, minw=96),
             a="1 7/8, 1 6/8"),
        dict(stars=3, prompt="What is each jump? What are the next two numbers?", svg=track([M(1, 2, 8), M(1, 4, 8), M(1, 6, 8), None, None], fs=24, ch=80, minw=96),
             work=f'<p class="frame">Each jump is {BOX}.</p>', a="Each jump is 2/8. 2, 2 2/8"),
        dict(stars=3, prompt="Sam counts back in 2/5 from 2. Fill in the missing numbers.", svg=track(["2", M(1, 3, 5), M(1, 1, 5), None, None, None], fs=22, ch=76, minw=84),
             a="4/5, 2/5, 0"),
    ],
    exit=[
        dict(wide=True, prompt="Count on in eighths: 6/8, 7/8, 1, ___, ___, ___", svg=track([(6, 8), (7, 8), "1", None, None, None], fs=22, ch=76, minw=84),
             work="", a="1 1/8, 1 2/8, 1 3/8"),
        dict(wide=True, prompt="Count on in 3/7: 1 1/7, 1 4/7, ___, ___", svg=track([M(1, 1, 7), M(1, 4, 7), None, None], fs=22, ch=76, minw=84),
             work="", a="2, 2 3/7"),
    ],
)

# ---------- Guide D (WRM Y4 Spring Block 3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 2 · Count beyond 1"
L["guide_url"] = "https://drive.google.com/file/d/1BKfUojooR3P6K45Jtvwx_xF6V1ZsXp6Y/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When we count in fractions past 1, we keep the whole number and count the parts again: “3/4, 1, 1 1/4, 1 2/4, 1 3/4, 2.”</p>
<div class="dnm"><b>Do not miss:</b> say every whole number as you pass it (1, 2). After 1 comes 1 1/4, not 1/4. Counting back, the fraction part gets smaller and the whole number drops after it reaches 0 parts.</div>
<h4>Key model</h4><p>A number line from 0 to 2 with every whole number marked, and a number track.</p>
<h4>Avoid</h4><p>Improper fractions (W09) and comparing. Do not write 1 4/4: it is 2.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: data, add and subtract, times, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in fifths: 3/5, 4/5.</li><li>4/4 = 1.</li><li>Name 2/3.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count 1/5, 2/5, 3/5, practise counting in fractions up to 1 on a fraction strip before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = a whole number and a fraction, like 1 1/4</li><li><b>count on</b> = say the next number each time</li><li><b>whole number</b> = 0, 1, 2, 3</li></ul>
<h4>Teacher words</h4><ul><li>“Say the whole number, then the parts.”</li><li>“After 1 comes 1 and 1/4.”</li><li>“How many parts make the next whole?”</li></ul>
<h4>Routine</h4><p>Find the step size, count on with a finger on each tick, say each whole number out loud, write the mixed number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read an arrow in fifths up to 1.</li><li>Count on in quarters past 1 on a 0 to 2 line.</li><li>Count on in 2/6 on a track past 1 and on to 2.</li></ol>
<h4>Watch for</h4><ul><li><b>Starting again at 1/4 after 1:</b> “You still have the 1 whole. Say 1 and 1/4.”</li><li><b>Counting the ticks, not the jumps:</b> “Count the jumps.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partners count aloud together, touching each tick; one writes, one checks.</p>
<h4>Watch for</h4><ul><li><b>Missing the whole number (1 5/6, 2 1/6):</b> “What is 1 5/6 and 1/6 more?”</li><li><b>Counting back: 1 2/4, 1 3/4:</b> “Back means smaller.”</li></ul>
<h4>If stuck</h4><p>Lay fraction strips end to end: one whole strip, then count parts on the second strip.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number lines from 0 to 2 on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count on past 1 in unit fractions. Leave counting in non-unit steps (★★★) until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6/8, 7/8, 1, 1 1/8, 1 2/8, 1 3/8. Shows: counts on past 1.</li><li>1 1/7, 1 4/7, 2, 2 3/7. Shows: counts in a non-unit step past a whole.</li></ul>
<h4>Show call</h4><p>Ben counts in tenths: 1 8/10, 1 9/10, 1 1/10. “Is Ben right?” (No. After 1 9/10 comes 2.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“After 1 comes 1 and ___.” “Each jump is ___.”</p><h4>Support</h4><p>Number lines from 0 to 2, fraction strips.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have shape cards for the shapes row.")
L["learn_guide"] = _gd(point="Counting past 1: keep the whole number, count the parts again.",
                       ell="Pre-teach 3 words: mixed number (point to the 1 and the 1/4), count on (step forward), whole number (point to the big ticks).",
                       student="“After 1 comes 1 and ___.” Rehearse: choral, partner, alone.",
                       tier2="Walk a floor number line from 0 to 2 in quarters, saying each number.")
for p, g in zip(L["prereq"], [
    _gd(point="Count in a unit fraction up to 1.", say="“1/5, 2/5 ...”", ell="Chorus the count.",
        tier2="Point to a 5-part strip as you count.", watch="Writing 3/6 (changes the bottom). Response: “The parts stay fifths.”"),
    _gd(point="n/n = 1.", say="“All 4 quarters.”", ell="Frame: “4/4 is ___ whole.”",
        tier2="Shade all 4 parts of a strip.", watch="Writing 4 or 0. Response: “All the parts make 1 whole.”"),
    _gd(point="Read a fraction.", say="“All the parts on the bottom.”", ell="Frame: “___/___ is shaded.”",
        tier2="Touch and count the parts.", watch="Writing 2/1. Response: “Count ALL the parts.”",
        stuck="Gate: if counting to 1 in fractions is not secure, practise it first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Read a line: count the jumps.", say="“1/5, 2/5, 3/5.”", student="“The arrow points to 3/5.”",
        ell="Count the jumps aloud together.", tier2="Hop a finger along each jump.",
        watch="Saying 3/6 (counts the ticks). Response: “Count the jumps from 0 to 1.”"),
    _gd(point="Past 1: keep the whole.", say="“1 whole and 1/4 more: 1 1/4.”", student="“After 1 comes 1 1/4.”",
        ell="Point to the 1 and the 1/4 as you say it.", tier2="Lay one whole strip, then a quarter strip.",
        watch="Writing 1/4 after 1. Response: “Where is the 1 whole you had?”"),
    _gd(point="Count in a non-unit step past 1.", say="“Each jump is 2/6.”", student="“1 4/6, then 2.”",
        ell="Frame: “___ and 2/6 more is ___.”", tier2="Use a 0 to 2 line in sixths and jump 2 ticks each time.",
        watch="Writing 1 6/6. Response: “6/6 is 1 whole: 1 and 1 is 2.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count on in thirds past 1.", say="“1, 1 1/3, 1 2/3, 2.”", student="“1 1/3 and 1 2/3.”",
        ell="Partners chorus the count.", tier2="Touch each tick while counting.",
        watch="Writing 4/3 and 5/3. Response: “Today we say 1 and 1/3.”"),
    _gd(point="Count from the nearest whole.", say="“Start at 1. Count on.”", student="“The arrow points to 1 3/5.”",
        ell="Frame: “The arrow points to ___.”", tier2="Cover the 0 to 1 part of the line.",
        watch="Saying 3/5 (forgets the 1). Response: “Is the arrow past 1?”"),
    _gd(point="Say the whole number as you pass it.", say="“1 5/6 and 1/6 more?”", student="“Tiny missed 2.”",
        ell="Frame: “Tiny missed ___.”", tier2="Count on a 0 to 3 line in sixths.",
        watch="Saying yes. Response: “What is 6 sixths?”"),
    _gd(point="Count back past a whole.", say="“Back: the parts get smaller.”", student="“1 1/4, then 1.”",
        ell="Chorus the count back.", tier2="Walk back on a floor number line.",
        watch="Writing 1 4/4 or 3/4. Response: “1 1/4, then 1/4 less: 1.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count on in fifths past 1.",
        steps="1. Find 1. 2. Count on: 1 1/5, 1 2/5, 1 3/5, 1 4/5. 3. Check the next is 2.",
        tell="“After 1 comes 1 and 1/5.”", ell="Frame: “After 1 comes ___.”",
        tier2="Touch each tick.", watch="Writing 6/5. Response: “Say 1 and 1/5.”"),
    _gd(point="Count on in tenths past 1.",
        steps="1. 8/10, 9/10, 1. 2. Keep the 1: 1 1/10, 1 2/10.",
        tell="“Keep the whole.”", ell="Chorus the count.",
        tier2="Use a 0 to 2 line in tenths.", watch="Writing 10/10 and 11/10. Response: “10/10 is 1. Then 1 1/10.”"),
    _gd(point="Read an arrow past 1 in sixths.",
        steps="1. 6 jumps from 0 to 1: sixths. 2. Start at 1. 3. Count 5 jumps: 1 5/6.",
        tell="“Count the jumps from 1.”", ell="Frame: “The arrow points to ___.”",
        tier2="Put a finger on 1, then hop.", watch="Writing 5/6 (no whole). Response: “Is it before or after 1?”"),
    _gd(point="★★ Missing numbers on a track.",
        steps="1. Each step is 1/5. 2. After 1 3/5 is 1 4/5. 3. After 2 is 2 1/5.",
        tell="“Say each number aloud.”", ell="Frame: “After ___ comes ___.”",
        tier2="Use a 0 to 3 line in fifths.", watch="Writing 1 5/5. Response: “That is 2.”"),
    _gd(point="★★ Do not drop the whole after 1.",
        steps="1. After 1, keep the 1. 2. Add 1/4: 1 1/4.",
        tell="“Tiny lost the whole.”", ell="Frame: “Tiny should say ___.”",
        tier2="Lay a whole strip and a quarter strip.", watch="Agreeing with 1/4. Response: “1/4 is less than 1. Is the count going back?”"),
    _gd(point="★★ Count back past a whole.",
        steps="1. 2 1/8, 2. 2. Back 1/8 from 2: 1 7/8. 3. Then 1 6/8.",
        tell="“2 is 1 and 8/8.”", ell="Chorus the count back.",
        tier2="Use a 1 to 3 line in eighths.", watch="Writing 2 7/8. Response: “Back from 2 is less than 2.”"),
    _gd(point="★★★ Find the step and count on.", student="“Each jump is 2/8. Next is 2, then 2 2/8.”",
        steps="1. 1 2/8 to 1 4/8: +2/8. 2. 1 6/8 + 2/8 = 2. 3. 2 + 2/8 = 2 2/8.",
        tell="“How many eighths make the next whole?”", ell="Frame: “Each jump is ___.”",
        tier2="Hop 2 ticks at a time on a line in eighths.", watch="Writing 1 8/8. Response: “That is 2.”",
        reveals="Counts in a non-unit step across a whole. Skip if overloaded."),
    _gd(point="★★★ Count back in a non-unit step to 0.", student="“4/5, 2/5, 0.”",
        steps="1. Each jump back is 2/5. 2. 1 1/5 back 1/5 is 1, back 1/5 more is 4/5. 3. Then 2/5, then 0.",
        tell="“Break the jump at the whole number.”", ell="Frame: “___ back 2/5 is ___.”",
        tier2="Use a 0 to 2 line in fifths and hop back 2 ticks.", watch="Writing 1 4/5 or 1 −1/5. Response: “Break the jump at 1: 1, then 4/5.”",
        reveals="Bridges a whole number when counting back."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count on past 1.", ell="Read the task aloud once.", tier2="Track on the sheet; no prompting.",
        watch="Writing 1/8, 2/8, 3/8. Note it for tomorrow.", reveals="Keeps the whole number after 1."),
    _gd(point="Non-unit step across a whole.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Writing 1 7/7. Note it for tomorrow.", reveals="Names 2 and goes on: 2 3/7."),
]): p["guide"] = g
