"""G2 · Find 1, 10 or 100 more or less.
Sources: WRM Y3 Autumn Block 1 Step 9 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: a big hundreds / tens / ones
chart with place value counters and base-10 blocks; one counter added or taken away in one column."""
import svg
from lessons import BOX, SBOX, _gd, coins_svg, yes_no
from defs._yb07 import (w4, fr, big, choices, vis, PV, warm_guide, guide_url, hto_chart, TF)

W4, WARM = w4([
    dict(q=big("6 + 8 = {B}"), a="14", slide="6 + 8 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Circle the time.{vis(svg.clock(9, 0, r=58))}{choices(["9 o’clock", "half past 9"])}', a="9 o’clock",
         slide="Circle the time: 9 o’clock or half past 9?", strand="Time", when="last term"),
    dict(q=f'Count the money.{vis(coins_svg([25, 25, 10], grade="Grade 2"))}<p class="big">{SBOX} dirhams</p>', a="60 dirhams",
         slide="25 dh, 25 dh and 10 dh. How many dirhams?", strand="Money", when="last term"),
    dict(q=big("83 − 50 = {B}"), a="33", slide="83 − 50 = ___", strand="Subtract tens", when="last term", calc=True),
])

L = dict(
    id="G2_Find_1_10_or_100_more_or_less", warm_h=30, check_h=46,
    tools=["pvchart", "pv100", "pv10", "pv1", "flat"],
    grade="Grade 2",
    title="Find 1, 10 or 100 more or less",
    ican="I can find 1, 10 or 100 more or less than a number.",
    ccss="2.NBT.B.8",
    wrm="WRM Year 3 · Autumn Block 1 · Step 9",
    warm_domains=["Add facts", "Time", "Money", "Subtract tens"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=big("1 more than 49 is {B}"), a="50", slide="1 more than 49 is ___"),
        dict(q=big("10 less than 70 is {B}"), a="60", slide="10 less than 70 is ___"),
        dict(q=f'Circle the number.<p class="big">2 hundreds, 4 tens, 1 one</p>{choices([214, 241, 412])}', a="241", slide="2 hundreds, 4 tens and 1 one. Circle: 214, 241 or 412?"),
    ],
    intro=dict(
        vocab=[("more", "add: the number gets bigger"), ("less", "take away: the number gets smaller"), ("digit", "one symbol in a number: 0 to 9")],
        svg=svg.side_by_side(hto_chart(1, 3, 2, cw=90, ch=100, r=12), hto_chart(1, 4, 2, cw=90, ch=100, r=12), gap=40),
        rule="1 more or less: the ones digit changes. 10 more or less: the tens digit. 100 more or less: the hundreds digit.",
        stem="___ more than ___ is ___. The ___ digit changes.",
    ),
    ido=[
        dict(prompt="What is 10 more than 132? What is 100 more than 132?", svg=hto_chart(1, 3, 2),
             work=fr(f'10 more: {BOX}') + fr(f'100 more: {BOX}'), a="142 · 232",
             notes="DO: Add one 1 counter: 133. Take it off. Add one 10 counter: 142. Take it off. Add one 100 counter: 232. ASK each time: “Which digit changed?” SAY: “Always start from 132.”"),
        dict(prompt="What is 1 less than 354? What is 10 less than 354?", svg=hto_chart(3, 5, 4),
             work=fr(f'1 less: {BOX}') + fr(f'10 less: {BOX}'), a="353 · 344",
             notes="DO: Take away one counter from the right column each time, then put it back. SAY: “10 less than 354 is 344. The tens digit changes.”"),
        dict(wide=True, prompt="What is 1 more than 239?", svg=hto_chart(2, 3, 9), work=fr(f'1 more than 239 is {BOX}'), a="240",
             notes="THINK ALOUD: “Add 1 one: now there are 10 ones. 10 ones make 1 ten. Exchange: 4 tens, 0 ones.” SAY: “1 more than 239 is 240, not 2310.”"),
    ],
    wedo=[
        dict(prompt="What is 10 more than 461?", svg=hto_chart(4, 6, 1), work=fr(f'10 more: {BOX}'), a="471",
             notes="ASK: “10 more. Which column?” (tens.) Add one 10 counter. “Which digit changed?”"),
        dict(prompt="What is 100 less than 586?", svg=svg.base10_hto(5, 8, 6, s=6), work=fr(f'100 less: {BOX}'), a="486",
             notes="ASK: “100 less. Which block do we take away?” (a flat.) Cross one out. Read 486."),
        dict(prompt="What is 10 less than 208?", svg=hto_chart(2, 0, 8), work=fr(f'10 less: {BOX}'), a="198",
             notes="ASK: “Are there any tens?” (No.) “Exchange 1 hundred for 10 tens. Now take 1 ten away: 1 hundred, 9 tens, 8 ones: 198.”"),
        dict(prompt="What is 1 less than 400?", work=big("400") + fr(f'1 less: {BOX}'), a="399",
             notes="Partners: “No ones, no tens. Exchange 1 hundred for 9 tens and 10 ones, then take 1 one.” Or count back: 400, 399."),
    ],
    youdo=[
        dict(stars=1, prompt="What is 1 more than 325?", svg=hto_chart(3, 2, 5), work=fr(f'1 more: {BOX}'), a="326"),
        dict(stars=1, prompt="What is 10 less than 547?", svg=svg.base10_hto(5, 4, 7, s=6), work=fr(f'10 less: {BOX}'), a="537"),
        dict(stars=1, prompt="What is 100 more than 362?", svg=svg.base10_hto(3, 6, 2, s=6), work=fr(f'100 more: {BOX}'), a="462"),
        dict(stars=2, wide=True, prompt="Find 1 more than 299.", work=fr(f'1 more than 299 is {BOX}'), a="300"),
        dict(stars=2, wide=True, prompt="Find 10 less than 504.", work=fr(f'10 less than 504 is {BOX}'), a="494"),
        dict(stars=2, prompt="What is 100 more than 718? Circle the digit that changes.", work=fr(f'100 more: {BOX}') + choices(["ones", "tens", "hundreds"]), a="818 · hundreds"),
        dict(stars=3, wide=True, prompt="10 more than what number is 297?", work=fr(f'10 more than {BOX} is 297'), a="287"),
        dict(stars=3, wide=True, prompt="Lulwa says: “1 more than 459 is 4510.” Is Lulwa right? Circle Yes or No.", work=yes_no() + fr(f'1 more than 459 is {BOX}'), a="No · 460"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr(f'10 less than 109 is {BOX}'), a="99"),
        dict(wide=True, prompt="1. Complete. 2. Circle the digit that changes.", work=fr(f'{BOX} is 1 less than 699') + choices(["ones", "tens", "hundreds"]), a="698 · ones"),
    ],
)
L["student_intro"] = "In this lesson we will find 1, 10 or 100 more or less than a number."

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 9 · Find 1, 10 or 100 more or less"
L["guide_url"] = guide_url("G2", 1, 9)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>1, 10 or 100 more or less changes only one place: “___ more than ___ is ___. The ___ digit changes.”</p>
<div class="dnm"><b>Do not miss:</b> 1 changes the ones, 10 the tens, 100 the hundreds. At a boundary, exchange: 239 + 1 = 240; 208 − 10 = 198. Always start from the first number.</div>
<h4>Key model</h4><p>Add or take away one counter in one column of a hundreds / tens / ones chart; base-10 blocks.</p>
<h4>Avoid</h4><p>Column addition or subtraction (this is place value). Changing more than one digit (except at a boundary).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, time, money, subtract tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 more across a ten: 49 to 50.</li><li>10 less than a tens number.</li><li>Read a number on a hundreds / tens / ones chart.</li></ul>
<div class="dnm"><b>Gate:</b> if 10 ones = 1 ten is not automatic, run the instructional assistant pre-teach: make 49 with counters, add 1, exchange 10 ones for a ten.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>more</b> = add: the number gets bigger</li><li><b>less</b> = take away: the number gets smaller</li><li><b>digit</b> = one symbol in a number: 0 to 9</li></ul>
<h4>Teacher words</h4><ul><li>“Is it more or less? So do we add or take away?”</li><li>“1, 10 or 100: which column changes?”</li><li>“Which digit changed? Which stayed the same?”</li></ul>
<h4>Routine</h4><p>Build it, decide more or less, find the column, add or take one counter, read the new number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1, 10 and 100 more than 132, back to 132 each time.</li><li>1, 10 and 100 less than 354.</li><li>Boundary: 1 more than 239 = 240.</li></ol>
<h4>Watch for</h4><ul><li><b>Chains from the last answer</b> (133, then 143): “Go back to the starting number each time.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says “10 more” or “100 less”. B moves one counter and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>10 less than 208 is 108 or 2-10-8:</b> “No tens. Exchange 1 hundred for 10 tens first.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep place value counters and a chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 1, 10 and 100 more and less with no boundary, naming the digit. Leave boundary and ★★★ problems until those are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>99. Shows: the right column and a boundary.</li><li>698, ones. Shows: works backwards and names the digit.</li></ul>
<h4>Show call</h4><p>Show 264 on the chart. “Show me 10 more, then 100 less. Which digit changed each time?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ more than ___ is ___.” “The ___ digit changes.” “There are 10 ones, so I exchange for a ten.”</p><h4>Support</h4><p>Place value counters on a hundreds / tens / ones chart; base-10 blocks.</p>""",
}
L["warm_guide"] = warm_guide("Read every box aloud. Help: make 10 (6 + 4 + 4); the minute hand on 12 is o’clock; count the coins from the biggest; take away tens: 83, 73, 63, 53, 43, 33.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 1 more than 49.", steps=["Add 1 one: 10 ones.", "Exchange 10 ones for 1 ten.", "Write 50."], tools=[PV(49)],
        point="1 more across a ten.", say="“10 ones make 1 ten.”", ell="Frame: “1 more than 49 is ___.”", tier2="Use 4 rods and 9 cubes. Add 1 cube.",
        watch="Writing 410. Response: “10 ones make a ten. Exchange.”", stuck="Gate: run the instructional assistant pre-teach (49 + 1) with counters."),
    _gd(intro="In this problem we find 10 less than 70.", steps=["Count back 10.", "7 tens take away 1 ten: 6 tens.", "Write 60."], tools=[PV(70)],
        point="10 less: the tens digit changes.", say="“Take away 1 ten.”", ell="Frame: “10 less than 70 is ___.”", tier2="Take 1 rod from 7 rods.", watch="Writing 69. Response: “10 less, not 1 less.”"),
    _gd(intro="In this problem we find the number with 2 hundreds, 4 tens and 1 one.", steps=["Hundreds: 2.", "Tens: 4. Ones: 1.", "Circle 241."], tools=[PV(241)],
        point="Read a 3-digit number on a chart.", say="“Hundreds first.”", ell="Point to each column.", tier2="Put real counters on a chart.", watch="Circling 214. Response: “Hundreds, then tens, then ones.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: more, less and digit.",
                       point="1 more adds 1 one, so only the ones digit changes. 10 more adds 1 ten, so only the tens digit changes. 100 more adds 1 hundred.",
                       ell="Gesture: hand up for “more” (add), hand down for “less” (take away). Point to the column, then the digit.",
                       student="“___ more than ___ is ___. The ___ digit changes.” Rehearse: choral, partner, on your own.",
                       tier2="Build the number with counters. Add or take away ONE counter in ONE column. Then read the number.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find 10 and 100 more than 132.", steps=["10 more: add a 10. 142.", "Back to 132.", "100 more: add a 100. 232."], tools=[PV(132, "number")],
        point="The amount picks the column.", say="“Which digit changed?”", student="“10 more than 132 is 142. The tens digit changes.”", ell="Gesture: hand up for more.",
        tier2="Move real counters.", watch="Chaining (142, then 242). Response: “Start from 132 every time.”"),
    _gd(intro="In this problem we find 1 and 10 less than 354.", steps=["1 less: take a 1. 353.", "Back to 354.", "10 less: take a 10. 344."], tools=[PV(354, "number")],
        point="Less: take one counter away.", say="“Less means take away.”", student="“10 less than 354 is 344. The tens digit changes.”", ell="Gesture: hand down for less.",
        tier2="Cross out one counter in the picture.", watch="Adding instead. Response: “Less: is the number bigger or smaller?”"),
    _gd(intro="In this problem 1 more makes 10 ones.", steps=["Add 1 one: 10 ones.", "Exchange 10 ones for 1 ten.", "4 tens, 0 ones: 240."], tools=[PV(239, "number")],
        point="Exchange at a boundary.", say="“10 ones make 1 ten.”", student="“There are 10 ones, so I exchange for a ten.”", ell="Frame: “1 more than 239 is ___.”",
        tier2="Do the exchange with real counters.", watch="Writing 2310. Response: “A place holds only one digit. Exchange.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find 10 more than 461.", steps=["10 more: the tens column.", "Add one 10 counter.", "Write 471."], tools=[PV(461)],
        point="10 more: the tens digit changes.", say="“Which column?”", student="“10 more than 461 is 471.”", ell="Point to the tens column.", tier2="Add a real 10 counter.",
        watch="Writing 462. Response: “10 more, not 1 more.”"),
    _gd(intro="In this problem we find 100 less than 586.", steps=["100 less: take a flat.", "4 flats are left.", "Write 486."], tools=[PV(586)],
        point="100 less: the hundreds digit changes.", say="“Which block do we take?”", student="“100 less than 586 is 486.”", ell="Gesture: hand down.", tier2="Cross out one flat.",
        watch="Writing 576. Response: “100 less: take a flat, not a rod.”"),
    _gd(intro="In this problem there are no tens.", steps=["Exchange 1 hundred for 10 tens.", "Take away 1 ten: 9 tens.", "1 hundred, 9 tens, 8 ones: 198."], tools=[PV(208)],
        point="Exchange to take 10 away.", say="“No tens? Exchange a hundred.”", student="“10 less than 208 is 198.”", ell="Frame: “There are 0 tens, so I exchange.”",
        tier2="Count back on a number line: 208, 198.", watch="Writing 108. Response: “10 less, not 100 less.”"),
    _gd(intro="In this problem we find 1 less than 400.", steps=["No ones, no tens.", "Count back 1: 400, 399.", "Write 399."], tools=[{"k": "numberline", "from": 395, "to": 401, "step": 1, "labels": "all"}],
        point="1 less across a hundred.", say="“What comes just before 400?”", student="“1 less than 400 is 399.”", ell="Count back together.", tier2="Use a number line.",
        watch="Writing 499 or 390. Response: “1 less: count back 1.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find 1 more than 325.", steps=["1 more: the ones column.", "Add one 1 counter.", "Write 326."], tools=[PV(325)],
        point="★ 1 more.", tell="“Only the ones digit changes.”", ell="Frame: “1 more than 325 is ___.”", tier2="Add a real counter.", watch="Writing 335. Response: “1 more, not 10 more.”"),
    _gd(intro="In this problem we find 10 less than 547.", steps=["10 less: take away a rod.", "3 rods are left.", "Write 537."], tools=[PV(547)],
        point="★ 10 less.", tell="“Only the tens digit changes.”", ell="Gesture: hand down for less.", tier2="Cross out one rod.", watch="Writing 546. Response: “10 less, not 1 less.”"),
    _gd(intro="In this problem we find 100 more than 362.", steps=["100 more: add a flat.", "4 flats now.", "Write 462."], tools=[PV(362)],
        point="★ 100 more.", tell="“The hundreds digit changes.”", ell="Frame: “100 more than 362 is ___.”", tier2="Add a real flat.", watch="Writing 372. Response: “100, not 10.”"),
    _gd(intro="In this problem 1 more makes 10 ones and 10 tens.", steps=["Add 1 one: 10 ones. Exchange.", "10 tens. Exchange for a hundred.", "Write 300."], tools=[PV(299)],
        point="★★ Double exchange.", tell="“Count on 1: 299, ___.”", ell="Count on together.", tier2="Use a number line: 299, 300.", watch="Writing 2910. Response: “Count on: what comes after 299?”"),
    _gd(intro="In this problem there are no tens.", steps=["Exchange 1 hundred for 10 tens.", "Take 1 ten: 9 tens.", "Write 494."], tools=[PV(504)],
        point="★★ 10 less with 0 tens.", tell="“No tens? Exchange first.”", ell="Frame: “10 less than 504 is ___.”", tier2="Count back on a number line.", watch="Writing 404. Response: “10 less, not 100 less.”"),
    _gd(intro="In this problem we find 100 more and the digit that changes.", steps=["100 more than 718: 818.", "The hundreds digit changes.", "Circle hundreds."], tools=[PV(718)],
        point="★★ Name the digit that changes.", tell="“100: which column?”", ell="Read the choices aloud.", tier2="Use counters.", watch="Circling ones. Response: “100 is in the hundreds column.”"),
    _gd(intro="In this problem we know the answer: 297.", steps=["297 is 10 more than the number.", "So the number is 10 less than 297.", "Write 287."], tools=[PV(297)],
        point="★★★ Work backwards.", tell="“The answer is 297. What was the start?”", ell="Frame: “10 more than ___ is 297.”", tier2="Build 297. Take away 1 ten.",
        watch="Writing 307. Response: “Check: is 10 more than 307 equal to 297?”", reveals="Uses the inverse. Skip if overloaded."),
    _gd(intro="In this problem Lulwa says 1 more than 459 is 4510.", steps=["Add 1 one: 10 ones.", "Exchange: 6 tens, 0 ones.", "Circle No. Write 460."], tools=[PV(459)],
        point="★★★ Spot the exchange mistake.", tell="“A place holds only one digit.”", ell="Frame: “Lulwa is wrong. It is 460.”", tier2="Do it with counters.",
        watch="Circling Yes. Response: “Is 4510 near 459?”", reveals="Exchanges at a boundary. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find 10 less than 109.", steps=["No tens: exchange 1 hundred.", "Take away 1 ten: 99."], tools=[PV(109)],
        point="Right column, and a boundary.", reveals="99.", ell="Read the prompt aloud.", tier2="Allow counters.", watch="Writing 9 or 199. Note it for tomorrow."),
    _gd(intro="In this problem 699 is the bigger number.", steps=["1 less than 699 is 698.", "The ones digit changes.", "Circle ones."], tools=[PV(699)],
        point="Works with the missing number and names the digit.", reveals="698 · ones.", ell="Read the prompt aloud.", tier2="Allow counters.", watch="Writing 700. Note it for tomorrow."),
]): p["guide"] = g


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


_PL = {1: ("1", "ones", "cube"), 10: ("10", "tens", "rod"), 100: ("100", "hundreds", "flat")}


def _mv(n, k, more=True, extra=None):
    """support card: k (1, 10 or 100) more or less than n."""
    m = n + k if more else n - k
    lab, col, blk = _PL[k]
    h, t, o = n // 100, n // 10 % 10, n % 10
    parts = ", ".join(f"{v} {w}{'s' if v != 1 else ''}" for v, w in ((h, "flat"), (t, "rod"), (o, "cube")) if v)
    conc = [f"Build {n}: {parts}.", (f"Add 1 {blk}." if more else f"Take away 1 {blk}."), f"Read the blocks: {m}."]
    if more and ((k == 1 and o == 9) or (k == 10 and t == 9)):
        conc.insert(2, "10 in one column? Exchange them for 1 of the next block.")
    if not more and ((k == 1 and o == 0) or (k == 10 and t == 0)):
        conc.insert(1, "No blocks in that column? Exchange 1 of the next block first.")
    lo, hi = min(n, m), max(n, m)
    return _S(conc[:4], [f"Draw a number line {lo} to {hi} in {k}s." if k > 1 else f"Draw a number line {lo} to {hi}.",
                         f"{'Jump forward' if more else 'Jump back'} {k}: land on {m}."],
              f"“{lab} {'more' if more else 'less'} changes the {col}: we {'add' if more else 'take away'} 1 {blk}.”",
              [PV(n, "number"), {"k": "numberline", "from": lo - k, "to": hi + k, "step": k, "labels": "all", "jumps": [[n, m, ("+" if more else "−") + lab]]}], extra)


L["warm4_guides"] = [
    _G(intro="In this box we add 6 and 8.", steps=["8 needs 2 to make 10.", "6 is 2 and 4.", "10 + 4 = 14."],
       point="We make a 10 first because 10 and some more is easy to read.", ell="Frame: “6 + 8 = ___.”", tier2="2 ten frames.",
       watch="Writing 13. Response: “Count on from 8: 9, 10 ... 14.”", tools=[{"k": "tenframe", "count": 8, "count2": 6}],
       support=_S(["Put 8 counters in a ten frame and 6 in another.", "Move 2 to fill the first frame.", "10 and 4: 14."], ["Draw a line 8 to 14.", "Jump +2 to 10, then +4."],
                  "“Make 10 first.”", [{"k": "tenframe", "count": 8, "count2": 6}])),
    _G(intro="In this box we read the clock.", steps=["The long hand points to 12.", "The short hand points to 9.", "Circle 9 o’clock."],
       point="When the long hand is on 12 it is an o’clock time.", ell="Frame: “It is ___ o’clock.”", tier2="A real clock.",
       watch="Circling half past 9. Response: “Half past: the long hand points to 6.”", tools=[{"k": "clock", "time": "9:00"}],
       support=_S(["Set a real clock to 9 o’clock.", "Move the long hand to 6: that is half past."], ["Draw 2 clocks: 9 o’clock and half past 9.", "Compare the long hands."],
                  "“Long hand on 12: o’clock.”", [{"k": "clock", "time": "9:00", "to": "9:30"}])),
    _G(intro="In this box we count the coins.", steps=["25 and 25 is 50.", "50 and 10 is 60.", "Write 60."],
       point="2 coins of 25 dh make 50, then we count on 10.", ell="Frame: “There are ___ dirhams.”", tier2="Coin circles.",
       watch="Writing 3. Response: “Count the dirhams, not the coins.”", tools=[{"k": "coins", "coins": [25, 25, 10]}],
       support=_S(["Lay the 3 coin circles.", "Count: 25, 50, 60."], ["Draw a line 0 to 60.", "Jump +25, +25, +10."], "“Each coin shows its dirhams.”", [{"k": "coins", "coins": [25, 25, 10]}])),
    _G(intro="In this box we subtract 50 from 83.", steps=["50 is 5 tens.", "Count back 5 tens: 73, 63, 53, 43, 33.", "Write 33."],
       point="Taking away tens changes only the tens digit: the 3 ones stay.", ell="Frame: “83 − 50 = ___.”", tier2="8 rods and 3 cubes; take 5 rods.",
       watch="Writing 78 (takes 5 ones). Response: “50 is 5 tens.”", tools=[{"k": "bundles", "tens": 8, "ones": 3}],
       support=_S(["Show 83: 8 rods, 3 cubes.", "Take away 5 rods.", "3 rods, 3 cubes: 33."], ["Draw a line 30 to 83.", "Jump back 10 five times."], "“50 is 5 tens. The ones stay.”",
                  [{"k": "bundles", "tens": 8, "ones": 3}, {"k": "numberline", "from": 30, "to": 85, "step": 10, "jumps": [[83, 33, "−50"]]}])),
]

_add_support(L, {
    "prereq": [_mv(49, 1), _mv(70, 10, False),
               _S(["Put 2 flats, 4 rods, 1 cube on a chart.", "Read each column: 2, 4, 1."], ["Draw H | T | O. Write 2, 4, 1.", "Find 241 in the choices."],
                  "“Hundreds first, then tens, then ones.”", [PV(241, "number")])],
    "ido": [_mv(132, 10, extra="Then go back to 132 and add 1 flat: 232."), _mv(354, 1, False, extra="Then go back to 354 and take 1 rod: 344."), _mv(239, 1)],
    "wedo": [_mv(461, 10), _mv(586, 100, False), _mv(208, 10, False), _mv(400, 1, False)],
    "youdo": [_mv(325, 1), _mv(547, 10, False), _mv(362, 100), _mv(299, 1), _mv(504, 10, False), _mv(718, 100),
              _S(["Build 297 with blocks.", "Take away 1 rod: 287.", "Check: add the rod back, 297."], ["Draw a line 280 to 300 in 1s.", "Jump back 10 from 297: 287."],
                 "“10 more than the start is 297, so the start is 10 less.”", [PV(297, "number"), {"k": "numberline", "from": 280, "to": 300, "step": 1, "labels": "ends", "jumps": [[297, 287, "−10"]]}]),
              _mv(459, 1)],
    "exit": [_mv(109, 10, False), _mv(699, 1, False)],
})

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The place value chart (one column changes) first, then base-ten blocks, then the number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 6}, {"k": "partwhole", "whole": "?", "parts": [6, 8], "answer": 14}, {"k": "rekenrek", "beads": 20, "show": 14}],
        [{"k": "clock", "time": "9:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [9]}, {"k": "timeline", "start": "9:00", "end": "9:30", "ticks": 5}],
        [{"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}],
        [{"k": "bundles", "tens": 8, "ones": 3}, {"k": "numberline", "from": 30, "to": 85, "step": 10, "jumps": [[83, 33, "−50"]]}, {"k": "base10", "a": 83, "b": 50, "op": "-"}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 49, "show": "hidden"}, {"k": "base10", "a": 49, "op": "show"}, {"k": "numberline", "from": 48, "to": 51, "step": 1, "labels": "all", "jumps": [[49, 50, "+1"]]}],
        [{"k": "pvchart", "digits": 70, "show": "hidden"}, {"k": "base10", "a": 70, "op": "show"}, {"k": "numberline", "from": 50, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"]]}],
        [{"k": "pvchart", "digits": 241, "show": "hidden"}, {"k": "base10", "a": 241, "op": "show"}, {"k": "arrowcards", "n": 241, "split": True}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 132, "show": "number"}, {"k": "base10", "a": 132, "op": "show"}, {"k": "numberline", "from": 122, "to": 152, "step": 10, "labels": "all", "jumps": [[132, 142, "+10"]]}],
        [{"k": "pvchart", "digits": 354, "show": "number"}, {"k": "base10", "a": 354, "op": "show"}, {"k": "numberline", "from": 352, "to": 355, "step": 1, "labels": "all", "jumps": [[354, 353, "−1"]]}],
        [{"k": "pvchart", "digits": 239, "show": "number"}, {"k": "base10", "a": 239, "op": "show"}, {"k": "numberline", "from": 238, "to": 241, "step": 1, "labels": "all", "jumps": [[239, 240, "+1"]]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 461, "show": "hidden"}, {"k": "base10", "a": 461, "op": "show"}, {"k": "numberline", "from": 451, "to": 481, "step": 10, "labels": "all", "jumps": [[461, 471, "+10"]]}],
        [{"k": "pvchart", "digits": 586, "show": "hidden"}, {"k": "base10", "a": 586, "op": "show"}, {"k": "numberline", "from": 386, "to": 686, "step": 100, "labels": "all", "jumps": [[586, 486, "−100"]]}],
        [{"k": "pvchart", "digits": 208, "show": "hidden"}, {"k": "base10", "a": 208, "op": "show"}, {"k": "numberline", "from": 188, "to": 218, "step": 10, "labels": "all", "jumps": [[208, 198, "−10"]]}],
        [{"k": "pvchart", "digits": 400, "show": "number"}, {"k": "base10", "a": 400, "op": "show"}, {"k": "numberline", "from": 395, "to": 401, "step": 1, "labels": "all"}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 325, "show": "hidden"}, {"k": "base10", "a": 325, "op": "show"}, {"k": "numberline", "from": 324, "to": 327, "step": 1, "labels": "all", "jumps": [[325, 326, "+1"]]}],
        [{"k": "pvchart", "digits": 547, "show": "hidden"}, {"k": "base10", "a": 547, "op": "show"}, {"k": "numberline", "from": 527, "to": 557, "step": 10, "labels": "all", "jumps": [[547, 537, "−10"]]}],
        [{"k": "pvchart", "digits": 362, "show": "hidden"}, {"k": "base10", "a": 362, "op": "show"}, {"k": "numberline", "from": 262, "to": 562, "step": 100, "labels": "all", "jumps": [[362, 462, "+100"]]}],
        [{"k": "pvchart", "digits": 299, "show": "hidden"}, {"k": "base10", "a": 299, "op": "show"}, {"k": "numberline", "from": 298, "to": 301, "step": 1, "labels": "all", "jumps": [[299, 300, "+1"]]}],
        [{"k": "pvchart", "digits": 504, "show": "hidden"}, {"k": "base10", "a": 504, "op": "show"}, {"k": "numberline", "from": 484, "to": 514, "step": 10, "labels": "all", "jumps": [[504, 494, "−10"]]}],
        [{"k": "pvchart", "digits": 718, "show": "hidden"}, {"k": "base10", "a": 718, "op": "show"}, {"k": "numberline", "from": 618, "to": 918, "step": 100, "labels": "all", "jumps": [[718, 818, "+100"]]}],
        [{"k": "pvchart", "digits": 297, "show": "hidden"}, {"k": "base10", "a": 297, "op": "show"}, {"k": "numberline", "from": 280, "to": 300, "step": 1, "labels": "ends", "jumps": [[297, 287, "−10"]]}],
        [{"k": "pvchart", "digits": 459, "show": "hidden"}, {"k": "base10", "a": 459, "op": "show"}, {"k": "numberline", "from": 458, "to": 461, "step": 1, "labels": "all", "jumps": [[459, 460, "+1"]]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 109, "show": "hidden"}, {"k": "base10", "a": 109, "op": "show"}, {"k": "numberline", "from": 89, "to": 119, "step": 10, "labels": "all", "jumps": [[109, 99, "−10"]]}],
        [{"k": "pvchart", "digits": 699, "show": "hidden"}, {"k": "base10", "a": 699, "op": "show"}, {"k": "numberline", "from": 697, "to": 700, "step": 1, "labels": "all", "jumps": [[699, 698, "−1"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 6}, {"k": "partwhole", "whole": "?", "parts": [6, 8], "answer": 14}),
        ({"k": "clock", "time": "9:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [9]}),
        ({"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}),
        ([{"k": "base10", "a": 83, "b": 50, "op": "-"}, {"k": "bundles", "tens": 8, "ones": 3}], {"k": "numberline", "from": 30, "to": 85, "step": 10, "jumps": [[83, 33, "−50"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 49, "op": "show"}, {"k": "bundles", "tens": 4, "ones": 9}], {"k": "numberline", "from": 48, "to": 51, "step": 1, "labels": "all", "jumps": [[49, 50, "+1"]]}),
        ([{"k": "base10", "a": 70, "op": "show"}, {"k": "bundles", "tens": 7, "ones": 0}], {"k": "numberline", "from": 50, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"]]}),
        ([{"k": "base10", "a": 241, "op": "show"}, {"k": "pvchart", "digits": 241}], {"k": "pvchart", "digits": 241, "show": "hidden"}),
    ],
    "ido": [
        ([{"k": "base10", "a": 132, "op": "show"}, {"k": "pvchart", "digits": 132}], {"k": "numberline", "from": 122, "to": 152, "step": 10, "labels": "all", "jumps": [[132, 142, "+10"]]}),
        ([{"k": "base10", "a": 354, "op": "show"}, {"k": "pvchart", "digits": 354}], {"k": "numberline", "from": 352, "to": 355, "step": 1, "labels": "all", "jumps": [[354, 353, "−1"]]}),
        ([{"k": "base10", "a": 239, "op": "show"}, {"k": "pvchart", "digits": 239}], {"k": "numberline", "from": 238, "to": 241, "step": 1, "labels": "all", "jumps": [[239, 240, "+1"]]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 461, "op": "show"}, {"k": "pvchart", "digits": 461}], {"k": "numberline", "from": 451, "to": 481, "step": 10, "labels": "all", "jumps": [[461, 471, "+10"]]}),
        ([{"k": "base10", "a": 586, "op": "show"}, {"k": "pvchart", "digits": 586}], {"k": "numberline", "from": 386, "to": 686, "step": 100, "labels": "all", "jumps": [[586, 486, "−100"]]}),
        ([{"k": "base10", "a": 208, "op": "show"}, {"k": "pvchart", "digits": 208}], {"k": "numberline", "from": 188, "to": 218, "step": 10, "labels": "all", "jumps": [[208, 198, "−10"]]}),
        ([{"k": "base10", "a": 400, "op": "show"}, {"k": "pvchart", "digits": 400}], {"k": "numberline", "from": 395, "to": 401, "step": 1, "labels": "all"}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 325, "op": "show"}, {"k": "pvchart", "digits": 325}], {"k": "numberline", "from": 324, "to": 327, "step": 1, "labels": "all", "jumps": [[325, 326, "+1"]]}),
        ([{"k": "base10", "a": 547, "op": "show"}, {"k": "pvchart", "digits": 547}], {"k": "numberline", "from": 527, "to": 557, "step": 10, "labels": "all", "jumps": [[547, 537, "−10"]]}),
        ([{"k": "base10", "a": 362, "op": "show"}, {"k": "pvchart", "digits": 362}], {"k": "numberline", "from": 262, "to": 562, "step": 100, "labels": "all", "jumps": [[362, 462, "+100"]]}),
        ([{"k": "base10", "a": 299, "op": "show"}, {"k": "pvchart", "digits": 299}], {"k": "numberline", "from": 298, "to": 301, "step": 1, "labels": "all", "jumps": [[299, 300, "+1"]]}),
        ([{"k": "base10", "a": 504, "op": "show"}, {"k": "pvchart", "digits": 504}], {"k": "numberline", "from": 484, "to": 514, "step": 10, "labels": "all", "jumps": [[504, 494, "−10"]]}),
        ([{"k": "base10", "a": 718, "op": "show"}, {"k": "pvchart", "digits": 718}], {"k": "numberline", "from": 618, "to": 918, "step": 100, "labels": "all", "jumps": [[718, 818, "+100"]]}),
        ([{"k": "base10", "a": 297, "op": "show"}, {"k": "pvchart", "digits": 297}], {"k": "numberline", "from": 280, "to": 300, "step": 1, "labels": "ends", "jumps": [[297, 287, "−10"]]}),
        ([{"k": "base10", "a": 459, "op": "show"}, {"k": "pvchart", "digits": 459}], {"k": "numberline", "from": 458, "to": 461, "step": 1, "labels": "all", "jumps": [[459, 460, "+1"]]}),
    ],
    "exit": [
        ([{"k": "base10", "a": 109, "op": "show"}, {"k": "pvchart", "digits": 109}], {"k": "numberline", "from": 89, "to": 119, "step": 10, "labels": "all", "jumps": [[109, 99, "−10"]]}),
        ([{"k": "base10", "a": 699, "op": "show"}, {"k": "pvchart", "digits": 699}], {"k": "numberline", "from": 697, "to": 700, "step": 1, "labels": "all", "jumps": [[699, 698, "−1"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 8 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 8, 'count2': 6}),
        dict(mode='hold_up', card='word', prompt="Show the card: 9 o'clock or half past 9?", choices=["9 o'clock", 'half past 9'], answer="9 o'clock", correct_when="Shows 9 o'clock: 9 o'clock", tool={'k': 'clock', 'time': '9:00'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['50 dirhams', '60 dirhams', '70 dirhams'], answer='60 dirhams', correct_when='Points to or taps 60 dirhams: 60 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 83 − 50 with your number cards.', choices=[32, 33, 34], answer=33, correct_when='Shows 33 (the number cards): 33', tool={'k': 'bundles', 'tens': 8, 'ones': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'pvchart', 'digits': 49, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'pvchart', 'digits': 70, 'show': 'hidden'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[214, 241, 412], answer=241, correct_when='Points to or taps 241: 241', tool={'k': 'pvchart', 'digits': 241, 'show': 'hidden'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [141, 142, 143], 'answer': 142, 'card': 'number'}, {'prompt': '142 and ___.', 'choices': [231, 232, 233], 'answer': 232, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 142 · 232', tool={'k': 'pvchart', 'digits': 132, 'show': 'number'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [352, 353, 354], 'answer': 353, 'card': 'number'}, {'prompt': '353 and ___.', 'choices': [343, 344, 345], 'answer': 344, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 353 · 344', tool={'k': 'pvchart', 'digits': 354, 'show': 'number'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[230, 240, 250], answer=240, correct_when='Shows 240 (number cards, arrow cards or base ten): 240', tool={'k': 'pvchart', 'digits': 239, 'show': 'number'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[470, 471, 472], answer=471, correct_when='Shows 471 (number cards, arrow cards or base ten): 471', tool={'k': 'pvchart', 'digits': 461, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[485, 486, 487], answer=486, correct_when='Shows 486 (number cards, arrow cards or base ten): 486', tool={'k': 'pvchart', 'digits': 586, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[197, 198, 199], answer=198, correct_when='Shows 198 (number cards, arrow cards or base ten): 198', tool={'k': 'pvchart', 'digits': 208, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[398, 399, 400], answer=399, correct_when='Shows 399 (number cards, arrow cards or base ten): 399', tool={'k': 'pvchart', 'digits': 400, 'show': 'number'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[325, 326, 327], answer=326, correct_when='Shows 326 (number cards, arrow cards or base ten): 326', tool={'k': 'pvchart', 'digits': 325, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[536, 537, 538], answer=537, correct_when='Shows 537 (number cards, arrow cards or base ten): 537', tool={'k': 'pvchart', 'digits': 547, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[461, 462, 463], answer=462, correct_when='Shows 462 (number cards, arrow cards or base ten): 462', tool={'k': 'pvchart', 'digits': 362, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 300', tool={'k': 'pvchart', 'digits': 299, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[493, 494, 495], answer=494, correct_when='Shows 494 (number cards, arrow cards or base ten): 494', tool={'k': 'pvchart', 'digits': 504, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[817, 818, 819], answer=818, correct_when='Shows 818 (number cards, arrow cards or base ten): 818 · hundreds', tool={'k': 'pvchart', 'digits': 718, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[286, 287, 288], answer=287, correct_when='Shows 287 (number cards, arrow cards or base ten): 287', tool={'k': 'pvchart', 'digits': 297, 'show': 'hidden'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Lulwa right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No · 460', tool={'k': 'pvchart', 'digits': 459, 'show': 'hidden'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[98, 99, 100], answer=99, correct_when='Shows 99 (the number cards): 99', tool={'k': 'pvchart', 'digits': 109, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[697, 698, 699], answer=698, correct_when='Shows 698 (number cards, arrow cards or base ten): 698 · ones', tool={'k': 'pvchart', 'digits': 699, 'show': 'hidden'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the changing digit is named; students write the new number
add_problem(L, "wedo", dict(prompt="What is 10 more than 245?", svg=hto_chart(2, 4, 5),
                            work=fr("Add 1 ten: 4 tens become 5 tens.") + fr(f'10 more: {BOX}'), a="255",
                            notes="Partly worked: the first step (which digit changes) is done. Students write the new number."),
            dict(intro="In this problem we finish the last step.", point="10 more adds 1 ten. The first line is done: 4 tens become 5 tens. The hundreds and ones stay: 255.",
                 steps=["Read the first line together: add 1 ten.", "4 tens become 5 tens.", "The hundreds and ones stay the same. Students write 255."],
                 say="“The first step is done. 4 tens become 5 tens. What is the new number?”", student="“10 more than 245 is 255.”",
                 ell="Frame: “10 more than 245 is ___.”", tier2="Add one 10 counter to 245 on a chart.", watch="Writing 345 or 246. Response: “10 more. Which column?”",
                 stuck="Reteach the prerequisite: 10 more on a hundred square: go down 1 row. Then do it on the chart.", tools=[PV(245)]),
            dict(concrete=["Make 245 with counters on a chart.", "Add one 10 counter: 255."], visual=["Draw the chart. Change only the tens digit."],
                 say="“Only the tens digit changes.”", tools=[PV(255)]),
            best=[{"k": "pvchart", "digits": 245}, {"k": "base10", "a": 245, "b": 10, "op": "+"}],
            tools=({"k": "base10", "a": 245, "b": 10, "op": "+"}, {"k": "pvchart", "digits": 255}),
            nopencil=dict(mode='tap', card='number', prompt='Point to the right number.', choices=[246, 255, 345], answer=255, correct_when='Points to or taps 255: 255', tool={'k': 'pvchart', 'digits': 245}),
            at=0)
_M = "Reteach the prerequisite: which column changes. 1 is ones, 10 is tens, 100 is hundreds. Add or take one counter in that column."
_X = "Reteach the prerequisite: 10 ones make 1 ten (and 10 tens make 1 hundred). Make 49 with counters, add 1, exchange."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: count back in 10s on a hundred square."), (None, "Reteach the prerequisite: the order of the places. Put digit cards on an H T O chart.")],
    "ido": [(None, _M), (None, _M), (None, _X)],
    "wedo": [(None, None), (None, _M), (None, _M), (None, _X), (None, _X)],
    "youdo": [(None, _M), (None, _M), (None, _M), (None, _X), (None, _X), (None, _M), (None, "Reteach the prerequisite: 10 less is the opposite of 10 more. Count back 10 on a hundred square."), (None, _X)],
    "exit": [("“Read it yourself. Which column changes?”", _X), ("“Read it yourself. Which column changes?”", _X)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "What is ... more / less than ...?" problems
