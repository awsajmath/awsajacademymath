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
        dict(q=big("Half of 10 ="), a="5", slide="Half of 10 = ___", strand="Halves", when="last week", calc=True),
    ],
    prereq=[
        dict(q=f'Write how many quarters make 1 whole.<div class="vis">{NC(barsm(4, 0, n=1, w=200, h=56))}</div>{big(BOX)}', a="4", slide="How many quarters make 1 whole?"),
        dict(q=f'Write the fraction shaded.<div class="vis">{pies(4, 3, n=1, r=46)}</div>{FR(32)}', a="3/4", slide="What fraction is shaded?"),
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
        dict(prompt="Write the fraction the arrow points to.", svg=NL(5, labels="ends", arrow=3), work=FR(), a="3/5"),
        dict(prompt="Circle where 3/8 is: left or right of halfway.", svg=NL(8, half=True), work=choices(["Left", "Right"]), a="Left"),
    ],
    wedo=[
        dict(prompt="Count on in sixths. Write the missing fractions.", svg=NL(6, labels={1, 2}, boxes={3, 4, 5}), work="", a="3/6, 4/6, 5/6"),
        dict(prompt="Count back in sevenths. Write the missing fractions.", svg=NL(7, w=420, labels={1, 5, 6}, boxes={2, 3, 4}), work="", a="4/7, 3/7, 2/7"),
        dict(prompt="Write the fraction the arrow points to.", svg=NL(10, w=420, labels="ends", arrow=7), work=FR(), a="7/10"),
        dict(prompt="The line is in quarters. Each jump is 1/4. Circle True or False.", svg=NL(4, labels="ends", hops=[(0, 1), (1, 2), (2, 3), (3, 4)]),
             work=choices(["True", "False"]), a="True"),
    ],
    youdo=[
        dict(stars=1, prompt="Count on in fifths. Write the missing fractions.", svg=NL(5, labels={1, 2}, boxes={3, 4}), work="", a="3/5, 4/5"),
        dict(stars=1, prompt="Write the fraction the arrow points to.", svg=NL(4, labels="ends", arrow=3), work=FR(), a="3/4"),
        dict(stars=1, prompt="Count back in eighths. Write the missing fractions.", svg=NL(8, w=420, labels={1, 2, 6, 7}, boxes={3, 4, 5}), work="", a="5/8, 4/8, 3/8"),
        dict(stars=2, prompt="Circle where 5/6 is: left or right of halfway.", svg=NL(6, half=True), work=choices(["Left", "Right"]), a="Right"),
        dict(stars=2, prompt="Write the fraction the arrow points to.", svg=NL(9, w=420, labels="ends", arrow=5), work=FR(), a="5/9"),
        dict(stars=2, prompt="Draw a number line that counts in thirds to 1. Label it.", svg=NL(3, blank=True, guides=3), work="",
             a="2 lines at the dots, labeled 1/3 and 2/3"),
        dict(stars=3, prompt="Khadija says the arrow points to 8/9. Tariq says 9/10. Circle who is right.", svg=NL(10, w=420, labels="ends", arrow=9),
             work=choices(["Khadija", "Tariq"]), a="Tariq. The line has 10 equal parts, so 9/10."),
        dict(stars=3, prompt="Count on in tenths. Write the next 2 fractions.", svg=track([(3, 10), (4, 10), (5, 10), None, None], fs=28, ch=96, minw=96),
             work="", a="6/10, 7/10"),
    ],
    exit=[
        dict(prompt="Count on in fifths. Write the missing fractions.", svg=NL(5, labels={1, 2}, boxes={3, 4}), work="", a="3/5, 4/5 (and 5/5 = 1)"),
        dict(prompt="Write the fraction the arrow points to.", svg=NL(6, labels="ends", arrow=4), work=FR(), a="4/6"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 8 · Count in fractions on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1RxUGaqbJxWtRaTawdND_Hr9us04Crbhd/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fraction is a number with a place on the line: split 0 to 1 into equal intervals, count the jumps from 0 to name each mark: “The line is split into ___ equal parts, so it counts in ___.”</p>
<div class="dnm"><b>Do not miss:</b> start at 0 and count the jumps, not the marks. The end has two names: 4/4 = 1.</div>
<h4>Key model</h4><p>A 0 to 1 number line with equal marks; a fraction strip laid above it.</p>
<h4>Avoid</h4><p>Starting the count at 1 on the first mark. Counting past 1.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, subtract 2-digit numbers, money in dirhams, halves.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 quarters make 1 whole.</li><li>3/4 shaded.</li><li>Count on in equal steps: 8, 10.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say “4 quarters make 1 whole”, fold a strip into quarters and count the parts first (instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count on</b> = say the next number</li><li><b>count back</b> = say the number before</li><li><b>halfway</b> = the middle</li></ul>
<h4>Teacher words</h4><ul><li>“Where does the line start? Where does it end?”</li><li>“How many equal intervals from 0 to 1?”</li><li>“What fraction comes next? What comes before?”</li><li>“Is it left or right of halfway?”</li></ul>
<h4>Routine</h4><p>Start at 0, find 1, count the jumps (the denominator), count on and back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count on in quarters: 1/4, 2/4, 3/4, 4/4 = 1.</li><li>Read an arrow: 3 jumps of 1/5 is 3/5.</li><li>Halfway: 4/8 is the middle; 3/8 is to the left.</li></ol>
<h4>Watch for</h4><ul><li><b>Starts counting at 0 = 1/4:</b> “0 is the start. Jump first, then say 1/4.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A jumps a finger along the line, B says the fraction at each mark. Swap to count back.</p>
<h4>Watch for</h4><ul><li><b>Counts the marks to name the line:</b> “Count the jumps from 0 to 1.”</li></ul>
<h4>If stuck</h4><p>Lay a fraction strip above the line and count the parts.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: start at 0, count the jumps, count on. Leave halfway and the ★★★ problems until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3/5, 4/5 (5/5 = 1). Shows: counts forward; knows the end is 1.</li><li>4/6: counts 4 jumps of 1/6 from 0. Shows: names a point from the intervals.</li></ul>
<h4>Show call</h4><p>A line in tenths with an arrow at 9/10. “Khadija says 8/9. Who is right?” (9/10: count the jumps from 0.)</p>""",
    "Sheet": sheet_guide("“The line is split into ___ equal parts, so it counts in ___.” “The next fraction is ___ because I count on one more part.”",
                         "Fraction strips, a big floor number line from 0 to 1, rulers, counters to jump."),
}
L["warm_guide"] = warm_guide(["multiply facts", "subtract 2-digit numbers", "money in dirhams", "halves"],
                             "Read the boxes aloud. Have a hundred square, plain dirham coins and a paper strip.")
L["learn_guide"] = _gd(intro="In this lesson we will count on and back in fractions on a number line. We start at 0 and count the jumps.",
    point="Each mark tells how far from 0: 3/4 means 3 jumps of 1/4. At the end, 4 jumps of 1/4 is the whole line, so 4/4 = 1.",
    ell="Pre-teach “count on” and “count back” with jumps: forward and backward. Choral count: 1/4, 2/4, 3/4, 4/4.",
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
             ell="Choral count: 2, 4, 6, 8, 10.", tier2="Use a number track and jump 2 each time.", watch="Writing 7. Response: “Jump 2 each time.”",
             tools=[{"k": "numbertrack", "from": 0, "to": 12}]),
    ],
    "ido": [
        dict(intro="In this problem we count on in quarters.", point="Each jump is 1/4. 1 jump: 1/4, 2 jumps: 2/4, 3 jumps: 3/4, 4 jumps: 4/4 = 1.",
             steps=["Start at 0.", "Jump 1 interval: 1/4.", "Keep counting: 2/4, 3/4.", "The end is 4/4 = 1."],
             say="“How many equal intervals from 0 to 1? 4. So we count in quarters.”", student="“It is split into 4 equal parts, so it counts in quarters.”",
             ell="Jump a finger and chorus each fraction.", tier2="A quarter strip above the line.",
             watch="Writing 1/4 at 0. Response: “0 is the start. Jump, then count.”", tools=TL(4, [1, 2, 3])),
        dict(intro="In this problem we read the arrow.", point="5 equal parts, so we count in fifths. The arrow is 3 jumps from 0: 3/5.",
             steps=["Count the parts: 5.", "Start at 0. Count the jumps to the arrow: 3.", "Write 3/5."],
             say="“How many jumps from 0 to the arrow?”", student="“The arrow points to 3/5.”",
             ell="Frame: “The arrow points to ___.”", tier2="Jump a counter from 0.",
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
             ell="Partners: A jumps, B writes.", tier2="Count on fingers in sixths.", watch="Writing 3/7. Response: “The line is in sixths. Keep the 6.”", tools=TL(6)),
        dict(intro="In this problem we count back in sevenths.", point="Counting back, the numerator gets 1 smaller each time: 5/7, 4/7, 3/7, 2/7.",
             steps=["Start at 5/7.", "Count back 1 seventh.", "Write 4/7, 3/7, 2/7."],
             ell="Frame: “Before 5/7 comes ___.”", tier2="Jump backward with a counter.", watch="Writing 6/7 (counts on). Response: “Back means smaller.”", tools=TL(7)),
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
             tier2="Jump with a finger.", watch="Writing 3/6. Response: “The line is in fifths.”", tools=TL(5)),
        dict(intro="Read the arrow.", point="4 parts, 3 jumps from 0: 3/4.",
             steps=["1. Count the parts.", "2. Count the jumps to the arrow.", "3. Write the fraction."],
             tell="“Start at 0, not at 1.”", ell="Frame: “The arrow points to ___.”",
             tier2="Jump a counter.", watch="Writing 3/5. Response: “Count the gaps.”", tools=TL(4, [3])),
        dict(intro="Count back in eighths.", point="Counting back from 6/8: 5/8, 4/8, 3/8.",
             steps=["1. Start at 6/8.", "2. Count back 1 eighth each time.", "3. Write 5/8, 4/8, 3/8."],
             tell="“Back means the top number gets smaller.”", ell="Frame: “Before 6/8 comes ___.”",
             tier2="Jump backward with a counter.", watch="Writing 7/8. Response: “Go back, not on.”", tools=TL(8)),
        dict(intro="Use halfway.", point="Halfway in sixths is 3/6. 5/6 is more, so it is right of halfway.",
             steps=["1. Find halfway.", "2. Find 5/6.", "3. Which side? Circle."],
             tell="“Halfway is the orange mark.”", ell="Frame: “5/6 is to the ___ of halfway.”",
             tier2="Fold the strip in half.", watch="Choosing Left. Response: “Find 5/6 first. Point to it.”", tools=TL(6, [5])),
        dict(intro="Read the arrow in ninths.", point="9 parts, 5 jumps from 0: 5/9.",
             steps=["1. Count the parts: 9.", "2. Count the jumps to the arrow: 5.", "3. Write 5/9."],
             tell="“Touch each jump as you count.”", ell="Frame: “The arrow points to ___.”",
             tier2="Jump a counter.", watch="Writing 5/10. Response: “Count the gaps: 9.”", tools=TL(9, [5])),
        dict(intro="Draw a line that counts in thirds.", point="3 equal parts need 2 lines inside. Label 1/3 and 2/3; the end is 3/3 = 1.",
             steps=["1. Draw a line at each dot: 2 lines.", "2. Label 1/3 and 2/3.", "3. Check: 3 equal jumps."],
             tell="“Draw at the dots. Use a ruler.”", ell="Frame: “It counts in thirds.”",
             tier2="Fold a strip in 3 and copy the folds.", watch="Drawing 3 lines. Response: “Count the parts you made.”", tools=TL(3)),
        dict(intro="Decide who is right.", point="The line has 10 equal parts, so it counts in tenths: the arrow is at 9/10.",
             steps=["1. Count the parts: 10.", "2. Count the jumps to the arrow: 9.", "3. Circle Tariq."],
             tell="“Count the gaps from 0 to 1 first.”", ell="Frame: “___ is right because ___.”",
             tier2="Jump a counter.", watch="Choosing Khadija. Response: “How many jumps make 1? 9 or 10?”", reveals="Finds the denominator from the intervals.", tools=TL(10, [9])),
        dict(intro="Count on in tenths.", point="Each step is 1/10: after 5/10 come 6/10 and 7/10.",
             steps=["1. Read the last fraction: 5/10.", "2. Count on 1 tenth.", "3. Write 6/10 and 7/10."],
             tell="“The bottom number stays 10.”", ell="Frame: “After 5/10 comes ___.”",
             tier2="Use a tenths number line.", watch="Writing 6/11. Response: “Keep the 10.”", reveals="Counts on without a line.", tools=TL(10)),
    ],
    "exit": [
        dict(intro="Count on in fifths.", point="3/5, 4/5, and 5/5 = 1.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 3/6, 4/7. Note it for tomorrow.", reveals="Counts forward; knows the end is 1."),
        dict(intro="Read the arrow in sixths.", point="6 equal parts, 4 jumps from 0: 4/6.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 4/7 (counts marks). Note it for tomorrow.", reveals="Names a point by counting the intervals.", tools=TL(6, [4])),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


FB = lambda d, n: {"k": "fractionbar", "den": d, "shaded": n}
ON = lambda d, frm, to: _S([f"Fold a paper strip into {d} equal parts.", "Lay it above a 0 to 1 line.", f"Jump a counter one part at a time: say {frm} ... {to}."],
                           [f"Draw a 0 to 1 line with {d} equal jumps.", "Write each fraction under its mark.", "Read the missing ones."],
                           f"“Each jump is 1 part of {d}. Count the jumps from 0.”", TL(d))
ARR = lambda d, n: _S([f"Fold a strip into {d} equal parts.", f"Jump a counter from 0: {n} jumps to the arrow."],
                      [f"Draw {d} equal jumps from 0 to 1.", f"Count the jumps to the arrow: {n}.", f"Write {n} over {d}."],
                      "“Count the gaps from 0, not the marks.”", TL(d, [n]) + [FB(d, n)])
HALF = lambda d, n: _S([f"Fold a strip into {d} parts, then fold it in half.", f"Shade {n} parts.", "Does the shading pass the fold?"],
                       [f"Draw a 0 to 1 line in {d} parts.", "Mark halfway in orange.", f"Mark {n}/{d}: which side?"], "“Halfway is the middle of 0 and 1.”", TL(d, [n, d // 2]))
_add_support(L, {
    "prereq": [
        _S(["Fold a strip in half, then in half again.", "Open it: count the parts: 4."], ["Draw a bar in 4 equal parts.", "Count the quarters: 4."], "“4 quarters make 1 whole.”", [FB(4, 4)]),
        _S(["Cut a paper circle into 4 equal parts.", "Color 3 parts."], ["Draw a bar in 4 parts.", "Shade 3.", "Write 3 over 4."], "“3 of 4 equal parts are shaded.”", [FB(4, 3)]),
        _S(["Jump a counter along a number track in 2s.", "4, 6, then 8."], ["Draw jumps of 2 on a number line.", "Write the next number: 8."], "“Each jump adds 2.”",
           [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[4, 6, "+2"], [6, 8, "+2"]]}]),
    ],
    "ido": [ON(4, "1/4", "4/4"), ARR(5, 3), HALF(8, 3)],
    "wedo": [ON(6, "3/6", "5/6"),
             _S(["Fold a strip into 7 parts.", "Start at 5/7.", "Jump back 1 part at a time: 4/7, 3/7, 2/7."], ["Draw a 0 to 1 line in 7 parts.", "Draw jumps back from 5/7."],
                "“Back means the numerator gets 1 smaller.”", TL(7, [5])),
             ARR(10, 7),
             _S(["Fold a strip into 4 parts.", "Lay one part on each jump.", "Every jump is the same: 1/4."], ["Draw a 0 to 1 line in 4 parts.", "Label every jump 1/4."],
                "“Equal parts make equal jumps.”", TL(4, [1, 2, 3]))],
    "youdo": [ON(5, "3/5", "4/5"), ARR(4, 3),
              _S(["Fold a strip into 8 parts.", "Start at 6/8.", "Jump back: 5/8, 4/8, 3/8."], ["Draw a 0 to 1 line in 8 parts.", "Draw jumps back from 6/8."],
                 "“Back means the numerator gets 1 smaller.”", TL(8, [6])),
              HALF(6, 5), ARR(9, 5),
              _S(["Fold a strip into 3 equal parts.", "Lay it on the line.", "Mark each fold: 1/3, 2/3."], ["Draw a line at each dot.", "Label 1/3 and 2/3. The end is 3/3 = 1."],
                 "“3 equal parts need 2 marks inside.”", TL(3, [1, 2]) + [FB(3, 2)]),
              ARR(10, 9),
              _S(["Fold a strip into 10 parts.", "Shade 5 parts.", "Shade 1 more, then 1 more: 6/10, 7/10."], ["Draw a 0 to 1 line in tenths.", "Jump on 1 tenth from 5/10 twice."],
                 "“Each step is 1 tenth.”", TL(10, [5, 6, 7]))],
    "exit": [ON(5, "3/5", "4/5"), ARR(6, 4)],
})

L["warm4_guides"] = [
    _G26(intro="In this box we multiply 5 by 7.", steps=["Count in 5s 7 times.", "5, 10, 15, 20, 25, 30, 35.", "Write 35."], point="5 × 7 is 7 groups of 5, so counting in 5s 7 times gives the total.",
         ell="Frame: “7 fives are 35.”", tier2="Hold up 7 hands of 5 fingers.", watch="Writing 12 (added). Response: “× means groups of.”",
         tools=[{"k": "equalgroups", "groups": 7, "each": 5}],
         support=dict(concrete=["Make 7 towers of 5 cubes.", "Count in 5s."], visual=["Draw 7 jumps of 5 on a number line.", "Read the end: 35."], say="“7 groups of 5.”",
                      tools=[{"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "all", "jumps": [[5 * i, 5 * i + 5, "5"] for i in range(7)]}])),
    _G26(intro="In this box we subtract 47 from 92.", steps=["Take away 40: 52.", "Take away 2: 50.", "Take away 5: 45."], point="We take 47 in parts so each jump is easy; stopping at 50 avoids an exchange.",
         ell="Frame: “92 take away 47 is ___.”", tier2="Base 10: exchange 1 ten for 10 ones.", watch="Writing 55 (7 − 2). Response: “Can we take 7 from 2? Exchange.”",
         tools=[{"k": "numberline", "from": 40, "to": 95, "step": 5, "labels": "all", "jumps": [[92, 52, "−40"], [52, 50, "−2"], [50, 45, "−5"]]}],
         support=dict(concrete=["Make 92 with 9 rods, 2 cubes.", "Swap 1 rod for 10 cubes.", "Take away 4 rods and 7 cubes: 45."], visual=["Draw a number line.", "Jump back 40, 2, then 5."],
                      say="“Take 47 away in small jumps.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 92}])),
    _G26(intro="In this box we count dirham coins.", steps=["Start with 50.", "Add 25: 75.", "Add 25: 100."], point="Count on from the biggest coin: 50, 75, 100.",
         ell="Frame: “There are 100 dirhams.”", tier2="Paper coins to touch.", watch="Writing 3 (counts coins). Response: “Read each coin.”",
         tools=[{"k": "coins", "coins": [50, 25, 25]}],
         support=dict(concrete=["Lay out 50 dh, 25 dh, 25 dh.", "Two 25 dh make 50 dh.", "50 + 50 = 100."], visual=["Draw a bar: 50, 25, 25.", "Count on: 50, 75, 100."],
                      say="“Count on from the biggest coin.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [50, 25, 25], "unit": "dh", "answer": 100}])),
    _G26(intro="In this box we find half of 10.", steps=["Share 10 into 2 equal groups.", "5 in each.", "Write 5."], point="Half means 2 equal parts: 10 shared into 2 equal groups is 5 and 5.",
         ell="Frame: “Half of 10 is 5.”", tier2="10 counters on 2 plates.", watch="Writing 20 (double). Response: “Half is smaller.”",
         tools=[{"k": "equalgroups", "groups": 2, "each": 5}],
         support=dict(concrete=["Deal 10 counters onto 2 plates.", "Count 1 plate: 5."], visual=["Draw a bar of 10 split in 2 equal parts.", "Each part: 5."], say="“Half is 1 of 2 equal parts.”",
                      tools=[{"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?"}])),
]

from defs._yb20 import no_slash, fwords  # noqa: E402
no_slash(L)
L["warm4_guides"] = [fwords(g) for g in L["warm4_guides"]]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Fractions on a number line are Grade 3 (3.NF.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 7 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'equalgroups', 'groups': 7, 'each': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 92 − 47 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'numberline', 'from': 40, 'to': 95, 'step': 5, 'labels': 'all', 'jumps': [[92, 52, '−40'], [52, 50, '−2'], [50, 45, '−5']]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['90 dirhams', '100 dirhams', '110 dirhams'], answer='100 dirhams', correct_when='Points to or taps 100 dirhams: 100 dirhams', tool={'k': 'coins', 'coins': [50, 25, 25]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many quarters make 1 whole on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4'),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 quarters', '3 quarters', '4 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 0, 'to': 12}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___, ___.', correct_when='Says them (or points to them on the line): 1 quarter, 2 quarters, 3 quarters', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'all', 'marks': [0.25, 0.5, 0.75]}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 fifths', '3 fifths', '4 fifths'], answer='3 fifths', correct_when='Points to or taps 3 fifths: 3 fifths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 5, 'labels': 'all', 'marks': [0.6]}),
        dict(mode='point', prompt='Point to where 3 eighths is: left or right of halfway.', at='left', correct_when='Points to Left', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 8, 'labels': 'all', 'marks': [0.375]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___, ___.', correct_when='Says them (or points to them on the line): 3 sixths, 4 sixths, 5 sixths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 6, 'labels': 'all', 'marks': []}),
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___, ___.', correct_when='Says them (or points to them on the line): 4 sevenths, 3 sevenths, 2 sevenths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 7, 'labels': 'all', 'marks': []}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['6 tenths', '7 tenths', '8 tenths'], answer='7 tenths', correct_when='Points to or taps 7 tenths: 7 tenths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 10, 'labels': 'all', 'marks': [0.7]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True'),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___.', correct_when='Says them (or points to them on the line): 3 fifths, 4 fifths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 5, 'labels': 'all', 'marks': []}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 quarters', '3 quarters', '4 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'all', 'marks': [0.75]}),
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___, ___.', correct_when='Says them (or points to them on the line): 5 eighths, 4 eighths, 3 eighths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 8, 'labels': 'all', 'marks': []}),
        dict(mode='point', prompt='Point to where 5 sixths is: left or right of halfway.', at='right', correct_when='Points to Right', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 6, 'labels': 'all', 'marks': [0.8333]}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['4 ninths', '5 ninths', '6 ninths'], answer='5 ninths', correct_when='Points to or taps 5 ninths: 5 ninths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 9, 'labels': 'all', 'marks': [0.5556]}),
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): 2 lines at the dots, labeled 1 third and 2 thirds', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 3, 'labels': 'all', 'marks': []}),
        dict(mode='point', prompt='Point to who is right.', correct_when='Points to Tariq. The line has 10 equal parts, so 9 tenths.', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 10, 'labels': 'all', 'marks': [0.9]}),
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___.', correct_when='Says them (or points to them on the line): 6 tenths, 7 tenths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 10, 'labels': 'all', 'marks': []}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ fifths.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '___ fifths.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 3 fifths, 4 fifths (or holds up the number cards): 3 fifths, 4 fifths (and 5 fifths = 1)'),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 sixths', '4 sixths', '5 sixths'], answer='4 sixths', correct_when='Points to or taps 4 sixths: 4 sixths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 6, 'labels': 'all', 'marks': [0.6667]}),
    ],
})
