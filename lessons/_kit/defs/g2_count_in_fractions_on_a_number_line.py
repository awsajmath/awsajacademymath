"""G2 · Count in fractions on a number line (support block lesson).
Sources: WRM Year 3 Spring Block 3 (Fractions A) Step 8 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: big 0 to 1 number lines with every
fraction stacked under its mark, stacked write-in boxes, a red arrow, an orange halfway mark, blank lines with guide
dots, and number tracks. Route (Guide D): start at 0, find the end (1), count the intervals (the denominator), count
on in unit fractions and back to 0, say 4/4 = 1, use halfway to estimate. Fractions stay within 0 to 1."""
from defs._yb20 import (BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, pies, fnl, track, NC, barsm)
from lessons import coins_svg

FR = lambda fs=40: xeq([(None, None)], fs=fs, write=True)
NL = lambda d, w=360, **k: fnl(d, w=w, **k)
TL = lambda d, marks=(): [{"k": "numberline", "from": 0, "to": 1, "den": d, "labels": "all", "marks": [round(k / d, 4) for k in marks]}]

L = dict(
    id="G2_Count_in_fractions_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "fractionbar", "fractionlines", "numbertrack"],
    grade="Grade 2",
    title="Count in fractions on a number line",
    ican="I can count on and back in fractions on a number line from 0 to 1.",
    ccss="3.NF.A.2",
    wrm="WRM Year 3 · Spring Block 3 · Step 8",
    student_intro="In this lesson we will count on and back in fractions on a number line. We start at 0 and count the jumps.",
    warm4=[
        dict(q=big("5 × 7 ="), a="35", slide="5 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("92 − 47 ="), a="45", slide="92 − 47 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 25, 25])}</div>{big(f"{BOX} dirhams")}', a="100 dirhams",
             slide="Count the money: 50 dh, 25 dh, 25 dh.", strand="Money", when="last month"),
        dict(q=f'What is each interval? Circle.<div class="vis">{fnl(5, w=300, labels="ends", grow=False)}</div>{choices(["1/4", "1/5", "1/6"])}', a="1/5",
             slide="The line from 0 to 1 has 5 equal parts. What is each interval?", strand="Fractions", when="last week"),
    ],
    prereq=[
        dict(q=f'How many quarters make 1 whole?<div class="vis">{NC(barsm(4, 0, n=1, w=200, h=56))}</div>{big(BOX)}', a="4", slide="How many quarters make 1 whole?"),
        dict(q=f'What fraction is shaded?<div class="vis">{pies(4, 3, n=1, r=46)}</div>{FR(32)}', a="3/4", slide="What fraction is shaded?"),
        dict(q=f'Count on in 2s.<div class="vis">{track(["4", "6", None], fs=30, ch=84, minw=84)}</div>', a="8", slide="Count on in 2s: 4, 6, ___", calc=False),
    ],
    intro=dict(
        vocab=[("count on", "say the next number each time"), ("count back", "say the number before each time"), ("halfway", "the middle")],
        svg=fnl(4, w=460, hops=[(0, 1), (1, 2), (2, 3), (3, 4)], fs=30),
        rule="Start at 0. Count the jumps: 1/4, 2/4, 3/4, 4/4. 4/4 is the same as 1.",
        stem="The line is split into ___ equal parts, so it counts in ___.",
    ),
    ido=[
        dict(prompt="Count on in quarters. Write the missing fractions.", svg=NL(4, labels="ends", boxes={1, 2, 3}), work="", a="1/4, 2/4, 3/4"),
        dict(prompt="What fraction is the arrow pointing to?", svg=NL(5, labels="ends", arrow=3), work=FR(), a="3/5"),
        dict(prompt="Is 3/8 left or right of halfway?", svg=NL(8, half=True), work=choices(["Left", "Right"]), a="Left"),
    ],
    wedo=[
        dict(prompt="Count on in sixths. Write the missing fractions.", svg=NL(6, labels={1, 2}, boxes={3, 4, 5}), work="", a="3/6, 4/6, 5/6"),
        dict(prompt="Count back in sevenths. Write the missing fractions.", svg=NL(7, w=420, labels={5, 6}, boxes={2, 3, 4}), work="", a="4/7, 3/7, 2/7"),
        dict(prompt="What fraction is the arrow pointing to?", svg=NL(10, w=420, labels="ends", arrow=7), work=FR(), a="7/10"),
        dict(prompt="True or false? The line is in quarters. Each jump is 1/4.", svg=NL(4, labels="ends", hops=[(0, 1), (1, 2), (2, 3), (3, 4)]),
             work=choices(["True", "False"]), a="True"),
    ],
    youdo=[
        dict(stars=1, prompt="Count on in fifths. Write the missing fractions.", svg=NL(5, labels={1, 2}, boxes={3, 4}), work="", a="3/5, 4/5"),
        dict(stars=1, prompt="What fraction is the arrow pointing to?", svg=NL(4, labels="ends", arrow=3), work=FR(), a="3/4"),
        dict(stars=1, prompt="Count back in eighths. Write the missing fractions.", svg=NL(8, w=420, labels={6, 7}, boxes={3, 4, 5}), work="", a="5/8, 4/8, 3/8"),
        dict(stars=2, prompt="Is 5/6 left or right of halfway?", svg=NL(6, half=True), work=choices(["Left", "Right"]), a="Right"),
        dict(stars=2, prompt="What fraction is the arrow pointing to?", svg=NL(9, w=420, labels="ends", arrow=5), work=FR(), a="5/9"),
        dict(stars=2, prompt="Draw a number line that counts in thirds to 1. Label it.", svg=NL(3, blank=True, guides=3), work="",
             a="2 lines at the dots, labeled 1/3 and 2/3"),
        dict(stars=3, prompt="Kim says the arrow points to 8/9. Tom says 9/10. Who is right?", svg=NL(10, w=420, labels="ends", arrow=9),
             work=choices(["Kim", "Tom"]), a="Tom. The line has 10 equal parts, so 9/10."),
        dict(stars=3, prompt="Count on in tenths. Write the next 2 fractions.", svg=track([(3, 10), (4, 10), (5, 10), None, None], fs=28, ch=96, minw=96),
             work="", a="6/10, 7/10"),
    ],
    exit=[
        dict(prompt="Count on in fifths. Write the missing fractions.", svg=NL(5, labels={1, 2}, boxes={3, 4}), work="", a="3/5, 4/5 (and 5/5 = 1)"),
        dict(prompt="True or false? The line is in quarters. Each jump is 1/4.", svg="", work=choices(["True", "False"]), a="True"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 8 · Count in fractions on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1RxUGaqbJxWtRaTawdND_Hr9us04Crbhd/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fraction is a number with a place on the line: split 0 to 1 into equal intervals, count the jumps from 0 to name each mark: “The line is split into ___ equal parts, so it counts in ___.”</p>
<div class="dnm"><b>Do not miss:</b> start at 0 and count the jumps, not the marks. The end has two names: 4/4 = 1.</div>
<h4>Key model</h4><p>A 0 to 1 number line with equal marks; a fraction strip laid above it.</p>
<h4>Avoid</h4><p>Starting the count at 1 on the first mark. Counting past 1.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, subtract 2-digit numbers, money in dirhams, number line intervals.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 quarters make 1 whole.</li><li>3/4 shaded.</li><li>Count on in equal steps: 8, 10.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say “4 quarters make 1 whole”, fold a strip into quarters and count the parts first (TA pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count on</b> = say the next number</li><li><b>count back</b> = say the number before</li><li><b>halfway</b> = the middle</li></ul>
<h4>Teacher words</h4><ul><li>“Where does the line start? Where does it end?”</li><li>“How many equal intervals from 0 to 1?”</li><li>“What fraction comes next? What comes before?”</li><li>“Is it left or right of halfway?”</li></ul>
<h4>Routine</h4><p>Start at 0, find 1, count the jumps (the denominator), count on and back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count on in quarters: 1/4, 2/4, 3/4, 4/4 = 1.</li><li>Read an arrow: 3 jumps of 1/5 is 3/5.</li><li>Halfway: 4/8 is the middle; 3/8 is to the left.</li></ol>
<h4>Watch for</h4><ul><li><b>Starts counting at 0 = 1/4:</b> “0 is the start. Jump first, then say 1/4.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A hops a finger along the line, B says the fraction at each mark. Swap to count back.</p>
<h4>Watch for</h4><ul><li><b>Counts the marks to name the line:</b> “Count the jumps from 0 to 1.”</li></ul>
<h4>If stuck</h4><p>Lay a fraction strip above the line and count the parts.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: start at 0, count the jumps, count on. Leave halfway and the ★★★ problems until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3/5, 4/5 (5/5 = 1). Shows: counts forward; knows the end is 1.</li><li>True: each jump is 1/4. Shows: an interval is the unit fraction.</li></ul>
<h4>Show call</h4><p>A line in tenths with an arrow at 9/10. “Kim says 8/9. Who is right?” (9/10: count the jumps from 0.)</p>""",
    "Sheet": sheet_guide("“The line is split into ___ equal parts, so it counts in ___.” “The next fraction is ___ because I count on one more part.”",
                         "Fraction strips, a big floor number line from 0 to 1, rulers, counters to hop."),
}
L["warm_guide"] = warm_guide(["multiply facts", "subtract 2-digit numbers", "money in dirhams", "number line intervals"],
                             "Read the boxes aloud. Have a hundred square, plain dirham coins and a paper strip.")
L["learn_guide"] = _gd(intro="In this lesson we will count on and back in fractions on a number line. We start at 0 and count the jumps.",
    point="Each mark tells how far from 0: 3/4 means 3 jumps of 1/4. At the end, 4 jumps of 1/4 is the whole line, so 4/4 = 1.",
    ell="Pre-teach “count on” and “count back” with hops: forward and backward. Choral count: 1/4, 2/4, 3/4, 4/4.",
    student="“The line is split into ___ equal parts, so it counts in ___.”",
    tier2="A fraction strip in quarters above a 0 to 1 line: touch each part and say the fraction at its end.",
    watch="Students who say 1/4 at 0. Response: “0 is no jumps yet. Jump, then say 1/4.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we count quarters in a whole.", point="4 quarters make 1 whole.",
             ell="Frame: “___ quarters make 1 whole.”", tier2="Fold a strip in 4.", watch="Writing 2. Response: “Fold again: how many parts?”",
             stuck="Gate: fold strips into quarters before the lesson."),
        dict(intro="In this problem we name a fraction.", point="4 equal parts, 3 shaded: 3/4.",
             ell="Frame: “___ parts are shaded.”", tier2="Touch and count.", watch="Writing 3/1. Response: “The bottom is ALL the parts.”",
             tools=[{"k": "fractionbar", "den": 4, "shaded": 3}]),
        dict(intro="In this problem we count on in equal steps.", point="Each step adds 2.",
             ell="Choral count: 2, 4, 6, 8, 10.", tier2="Use a number track and hop 2 each time.", watch="Writing 7. Response: “Jump 2 each time.”",
             tools=[{"k": "numbertrack", "from": 0, "to": 12}]),
    ],
    "ido": [
        dict(intro="In this problem we count on in quarters.", point="Each jump is 1/4. 1 jump: 1/4, 2 jumps: 2/4, 3 jumps: 3/4, 4 jumps: 4/4 = 1.",
             steps=["Start at 0.", "Jump 1 interval: 1/4.", "Keep counting: 2/4, 3/4.", "The end is 4/4 = 1."],
             say="“How many equal intervals from 0 to 1? 4. So we count in quarters.”", student="“It is split into 4 equal parts, so it counts in quarters.”",
             ell="Hop a finger and chorus each fraction.", tier2="A quarter strip above the line.",
             watch="Writing 1/4 at 0. Response: “0 is the start. Jump, then count.”", tools=TL(4, [1, 2, 3])),
        dict(intro="In this problem we read the arrow.", point="5 equal parts, so we count in fifths. The arrow is 3 jumps from 0: 3/5.",
             steps=["Count the parts: 5.", "Start at 0. Count the jumps to the arrow: 3.", "Write 3/5."],
             say="“How many jumps from 0 to the arrow?”", student="“The arrow points to 3/5.”",
             ell="Frame: “The arrow points to ___.”", tier2="Hop a counter from 0.",
             watch="Writing 3/6 (counts marks). Response: “Count the gaps from 0 to 1: 5.”", tools=TL(5, [3])),
        dict(intro="In this problem we use halfway.", point="Halfway in eighths is 4/8. 3/8 is less than 4/8, so it is left of halfway.",
             steps=["Find halfway: the orange mark.", "Find 3/8.", "It is before halfway: left."],
             say="“Is it left or right of halfway?”", student="“3/8 is to the left of halfway.”",
             ell="Gesture left and right.", tier2="Fold the strip in half to find the middle.",
             watch="Choosing Right (3 looks big). Response: “Find 3/8. Which side is it on?”", tools=TL(8, [3])),
    ],
    "wedo": [
        dict(intro="In this problem we count on in sixths.", point="Each jump is 1/6: after 2/6 come 3/6, 4/6, 5/6, then 6/6 = 1.",
             steps=["Read the last fraction: 2/6.", "Count on 1 sixth each time.", "Write 3/6, 4/6, 5/6."],
             ell="Partners: A hops, B writes.", tier2="Count on fingers in sixths.", watch="Writing 3/7. Response: “The line is in sixths. Keep the 6.”", tools=TL(6)),
        dict(intro="In this problem we count back in sevenths.", point="Counting back, the numerator gets 1 smaller each time: 5/7, 4/7, 3/7, 2/7.",
             steps=["Start at 5/7.", "Count back 1 seventh.", "Write 4/7, 3/7, 2/7."],
             ell="Frame: “Before 5/7 comes ___.”", tier2="Hop backward with a counter.", watch="Writing 6/7 (counts on). Response: “Back means smaller.”", tools=TL(7)),
        dict(intro="In this problem we read the arrow in tenths.", point="10 equal parts: tenths. The arrow is 7 jumps from 0: 7/10.",
             steps=["Count the parts: 10.", "Count the jumps to the arrow: 7.", "Write 7/10."],
             ell="Frame: “The arrow points to ___.”", tier2="Count back from 1: 10/10, 9/10, 8/10, 7/10.",
             watch="Writing 7/11. Response: “Count the gaps, not the marks.”", tools=TL(10, [7])),
        dict(intro="In this problem we decide true or false.", point="On a line in quarters, every jump is the same size: 1/4.",
             steps=["Count the parts: 4.", "Each jump is 1/4.", "Circle True."],
             ell="Frame: “Each jump is ___.”", tier2="Lay a quarter strip on each jump.", watch="Circling False (the numbers change). Response: “The JUMP stays 1/4.”"),
    ],
    "youdo": [
        dict(intro="Count on in fifths.", point="Each jump is 1/5: 3/5, 4/5, then 5/5 = 1.",
             steps=["1. Read the last fraction: 2/5.", "2. Count on 1 fifth.", "3. Write 3/5 and 4/5."],
             tell="“Keep the bottom number the same.”", ell="Frame: “After 2/5 comes ___.”",
             tier2="Hop with a finger.", watch="Writing 3/6. Response: “The line is in fifths.”", tools=TL(5)),
        dict(intro="Read the arrow.", point="4 parts, 3 jumps from 0: 3/4.",
             steps=["1. Count the parts.", "2. Count the jumps to the arrow.", "3. Write the fraction."],
             tell="“Start at 0, not at 1.”", ell="Frame: “The arrow points to ___.”",
             tier2="Hop a counter.", watch="Writing 3/5. Response: “Count the gaps.”", tools=TL(4, [3])),
        dict(intro="Count back in eighths.", point="Counting back from 6/8: 5/8, 4/8, 3/8.",
             steps=["1. Start at 6/8.", "2. Count back 1 eighth each time.", "3. Write 5/8, 4/8, 3/8."],
             tell="“Back means the top number gets smaller.”", ell="Frame: “Before 6/8 comes ___.”",
             tier2="Hop backward with a counter.", watch="Writing 7/8. Response: “Go back, not on.”", tools=TL(8)),
        dict(intro="Use halfway.", point="Halfway in sixths is 3/6. 5/6 is more, so it is right of halfway.",
             steps=["1. Find halfway.", "2. Find 5/6.", "3. Which side? Circle."],
             tell="“Halfway is the orange mark.”", ell="Frame: “5/6 is to the ___ of halfway.”",
             tier2="Fold the strip in half.", watch="Choosing Left. Response: “Find 5/6 first. Point to it.”", tools=TL(6, [5])),
        dict(intro="Read the arrow in ninths.", point="9 parts, 5 jumps from 0: 5/9.",
             steps=["1. Count the parts: 9.", "2. Count the jumps to the arrow: 5.", "3. Write 5/9."],
             tell="“Touch each jump as you count.”", ell="Frame: “The arrow points to ___.”",
             tier2="Hop a counter.", watch="Writing 5/10. Response: “Count the gaps: 9.”", tools=TL(9, [5])),
        dict(intro="Draw a line that counts in thirds.", point="3 equal parts need 2 lines inside. Label 1/3 and 2/3; the end is 3/3 = 1.",
             steps=["1. Draw a line at each dot: 2 lines.", "2. Label 1/3 and 2/3.", "3. Check: 3 equal jumps."],
             tell="“Draw at the dots. Use a ruler.”", ell="Frame: “It counts in thirds.”",
             tier2="Fold a strip in 3 and copy the folds.", watch="Drawing 3 lines. Response: “Count the parts you made.”", tools=TL(3)),
        dict(intro="Decide who is right.", point="The line has 10 equal parts, so it counts in tenths: the arrow is at 9/10.",
             steps=["1. Count the parts: 10.", "2. Count the jumps to the arrow: 9.", "3. Circle Tom."],
             tell="“Count the gaps from 0 to 1 first.”", ell="Frame: “___ is right because ___.”",
             tier2="Hop a counter.", watch="Choosing Kim. Response: “How many jumps make 1? 9 or 10?”", reveals="Finds the denominator from the intervals.", tools=TL(10, [9])),
        dict(intro="Count on in tenths.", point="Each step is 1/10: after 5/10 come 6/10 and 7/10.",
             steps=["1. Read the last fraction: 5/10.", "2. Count on 1 tenth.", "3. Write 6/10 and 7/10."],
             tell="“The bottom number stays 10.”", ell="Frame: “After 5/10 comes ___.”",
             tier2="Use a tenths number line.", watch="Writing 6/11. Response: “Keep the 10.”", reveals="Counts on without a line.", tools=TL(10)),
    ],
    "exit": [
        dict(intro="Count on in fifths.", point="3/5, 4/5, and 5/5 = 1.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 3/6, 4/7. Note it for tomorrow.", reveals="Counts forward; knows the end is 1."),
        dict(intro="Decide true or false.", point="Each jump on a quarters line is 1/4.", ell="Read the task aloud once.", tier2="Allow a quick sketch.",
             watch="Circling False. Note it for tomorrow.", reveals="Knows an interval is the unit fraction."),
    ],
})

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)
