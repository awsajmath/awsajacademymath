"""Grade 4 · Round within 1,000,000 (G4 W03).
Sources: WRM Y5 Autumn Block 1 (Place value) Step 14 and its Guide D teaching guide (Curriculum Hub).
The same "closer to which multiple?" method rounds numbers to 1,000,000 to the nearest 10, 100, 1,000, 10,000 or
100,000: name the multiple before and after, find the halfway point (between 700,000 and 800,000 it is 750,000), decide
which is closer, then link to the digit rule (nearest 100,000: look at the ten thousands digit). Rounding in context
may not be "nearest" (84 tiles in boxes of 10 needs 9 boxes).
CCSS test type added (gaps_by_lesson, NBT Q5): round ONE 6-digit number to the nearest hundred, thousand, ten thousand
and hundred thousand in a table (547,639).
Test formats practised: 4-option multiple choice, True / False, a table of 4 places, "Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, nline, table, pvt, NL_T)

SP = "&nbsp;&nbsp;&nbsp;"
RL = lambda lo, hi, v, step, **k: nline(lo, hi, step, label_every=hi - lo, w=680, fs=26, arrows=[(v, f"{v:,}")], mid=(lo + hi) / 2, **k)
PV6 = lambda n: {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": n}
RT = lambda n: table(["Round to the nearest", f"{n:,}"], [["hundred", "?"], ["thousand", "?"], ["ten thousand", "?"], ["hundred thousand", "?"]],
                     cw=[290, 210], rh=54, fs=30)

WARM4 = [
    Wm("Complete." + fr("3 kg = {B} g"), "3,000", "3 kg = ___ g", "Measurement", "last term"),
    calc("245 + 368 =", "613", "Add", "last month"),
    Wm("Circle the greater number." + '<p class="frame"><span class="pick">407,980</span> <span class="pick">470,980</span></p>', "470,980", "Which is greater: 407,980 or 470,980?", "Compare", "last week"),
    calc("7 × 8 =", "56", "Multiply", "fluency"),
]

L = dict(
    id="G4_Round_within_1000000", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "compare"],
    grade="Grade 4",
    title="Round within 1,000,000",
    ican="I can round any number to 1,000,000 to the nearest 10, 100, 1,000, 10,000 or 100,000.",
    ccss="4.NBT.A.3",
    wrm="WRM Year 5 · Autumn Block 1 · Step 14",
    prereq=[
        dict(q=wq("Round 23,000 to the nearest 10,000.", RL(20000, 30000, 23000, 1000), "{B}"), a="20,000", slide="Round 23,000 to the nearest 10,000."),
        dict(q=wq("Count in 100,000s.", None, "300,000, 400,000, {B}"), a="500,000", slide="300,000, 400,000, ___"),
        dict(q=wq("What is halfway between 20,000 and 30,000?", None, "{B}"), a="25,000", slide="What is halfway between 20,000 and 30,000?"),
    ],
    intro=dict(
        vocab=[("round", "find the nearest multiple"), ("nearest", "closest to"), ("halfway", "the middle point: 750,000")],
        svg=RL(700000, 800000, 704872, 10000),
        rule="704,872 is between 700,000 and 800,000. It is before halfway (750,000). It rounds to 700,000.",
        stem="___ is closer to ___ than ___, so ___ rounded to the nearest ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 370,000 to the nearest 100,000.", svg=RL(300000, 400000, 370000, 10000),
             work=fr("370,000 rounds to {B}."), a="400,000",
             notes="Before: 300,000. After: 400,000. Halfway: 350,000. 370,000 is past halfway, so it is closer to 400,000."),
        dict(wide=True, prompt="Round 350,931 to the nearest 100,000. Look at the ten thousands digit.", svg=pvt(["350931"], hl=1),
             work=fr("350,931 rounds to {B}."), a="400,000",
             notes="Nearest 100,000: box the ten thousands digit, 5. 5 or more rounds up, so 400,000. It is past 350,000, halfway."),
    ],
    wedo=[
        dict(wide=True, prompt="Round 704,872 to the nearest 100,000.", svg=RL(700000, 800000, 704872, 10000), work=fr("704,872 rounds to {B}."), a="700,000"),
        dict(wide=True, prompt="Round 547,639.", work=frs("Nearest hundred: {B}", "Nearest thousand: {B}", "Nearest ten thousand: {B}", "Nearest hundred thousand: {B}"),
             a="547,600; 548,000; 550,000; 500,000"),
        dict(prompt="Round 82,519 to the nearest 1,000. Circle the answer.", work=mc(["82,000", "83,000", "82,500", "80,000"]), a="b) 83,000"),
        dict(prompt="A box has 10 tiles. Amir needs 84 tiles. Laith says: “Amir needs 8 boxes.” Circle True or False.", work=TF,
             a="False. 8 boxes is only 80 tiles. Amir needs 9 boxes."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Round 230,000 to the nearest 100,000.", svg=RL(200000, 300000, 230000, 10000), work=fr("230,000 rounds to {B}."), a="200,000"),
        dict(stars=1, prompt="Round to the nearest 10,000.", work=frs("64,500 → {B}", "185,000 → {B}"), a="60,000; 190,000"),
        dict(stars=1, prompt="Round to the nearest 100,000.", work=frs("612,000 → {B}", "450,000 → {B}"), a="600,000; 500,000"),
        dict(stars=2, wide=True, prompt="Round 432,442.", work=frs("Nearest hundred: {B}", "Nearest thousand: {B}", "Nearest ten thousand: {B}", "Nearest hundred thousand: {B}"),
             a="432,400; 432,000; 430,000; 400,000"),
        dict(stars=2, prompt="Circle the number that rounds to 300,000 (nearest 100,000).", work=mc(["249,999", "351,000", "275,600", "350,000"]), a="c) 275,600"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("96,000 rounds to 100,000 (nearest 10,000)", "849,999 rounds to 900,000 (nearest 100,000)"),
             a="True; False (800,000)"),
        dict(stars=3, prompt="A number rounds to 600,000 to the nearest 100,000. Write the smallest and greatest whole numbers it can be.",
             work=frs("Smallest: {B}", "Greatest: {B}"), a="550,000; 649,999", multistep=True),
        dict(stars=3, prompt="A box has 12 eggs. A cafe needs 100 eggs. How many boxes does the cafe need?", work=frs("8 × 12 = {B}", "9 × 12 = {B}", "{B} boxes"),
             a="96; 108; 9 boxes (8 boxes is only 96 eggs).", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Round 362,815 to the nearest hundred thousand and ten thousand.", work=frs("Nearest 100,000: {B}", "Nearest 10,000: {B}"), a="400,000; 360,000"),
        dict(wide=True, prompt="Round 765,210 to the nearest 1,000.", work=fr("765,210 rounds to {B}."), a="765,000"),
    ],
)
L["student_intro"] = "In this lesson we will round numbers to 1,000,000. We find the nearest multiple."

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 14 · Round within 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1Rfv-a_jRvpu3ZhNPXRsPKr-uH96Ku1CR/view"
L["guide"] = guide(
    one="The same closer-to-a-multiple method rounds numbers to 1,000,000 to any place: “___ is closer to ___ than ___, so ___ rounded to the nearest ___ is ___.”",
    dnm="name the multiple before and after and the halfway point; for the nearest 100,000 look at the ten thousands digit. Context may not round to the nearest.",
    model="A number line with the two multiples and the halfway mark; a place value table to find the deciding digit.",
    avoid="“Round up / round down” language; rounding to the nearest 1,000,000.",
    strands=["measurement (last term)", "add (last month)", "compare (last week)", "multiply (fluency)"],
    checks=["23,000 rounds to 20,000.", "500,000.", "25,000."],
    gate="round to the nearest 10,000 must be secure: rehearse 23,000 on a 20,000 to 30,000 line first.",
    vocab=[("round", "find the nearest multiple"), ("nearest", "closest to"), ("halfway", "the middle point")],
    words=["“Which 2 multiples is it between?”", "“Where is halfway?”", "“Which column decides?”", "“Does the answer make sense in the story?”"],
    routine="Say the place, name the 2 multiples, mark halfway, decide closer, say the stem, check with the digit.",
    route=["Recap round to 10,000.", "Name the place and the 2 multiples.", "Place the number; mark halfway.", "Decide which is closer; say the stem.",
           "Link to the digit rule.", "Round one number to 4 places in a table.", "Context: tiles and eggs."],
    ido_watch=["<b>Looks at the wrong column:</b> “Nearest 100,000: box the ten thousands digit.”", "<b>Writes 370,000 → 300,000:</b> “Is it past halfway?”"],
    talk="Partner A names the 2 multiples. Partner B says where halfway is and which is closer.",
    wedo_watch=["<b>Table: keeps the digits after the place (547,000 to nearest 10,000):</b> “Rounded numbers end in zeros.”", "<b>Says 8 boxes:</b> “Are 80 tiles enough?”"],
    stuck="Draw the number line with both multiples and halfway; place the number with an arrow.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and place value tables on the tables.",
    skip="Protect: round to 100,000 and the 4-place table (★, ★★). Leave the greatest/smallest and the eggs until secure.",
    exits=["400,000 and 360,000. Shows: chooses the column.", "765,000. Shows: rounds to 1,000."],
    show="Show 849,999 → 900,000. “What mistake is here? How do you know?”",
    stems="“___ is between ___ and ___.” “Halfway is ___.” “___ rounded to the nearest ___ is ___.”",
    support="Number lines, place value tables, place value counters.",
)
finish_warm(L, WARM4, "A 1 kg bag for box 1; the column method for box 2; place value table for box 3; multiplication chart for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: round, nearest and halfway.",
                      point="704,872 sits between 700,000 and 800,000; halfway is 750,000; it is far before halfway, so it is nearer 700,000.",
                      ell="Point to the 2 ends, then the middle: “halfway”. Students echo the stem.",
                      student="“704,872 is closer to 700,000 than 800,000, so it rounds to 700,000.”",
                      tier2="Draw the line yourself: 2 ends, halfway in the middle, arrow for the number.",
                      watch="Students who look at the wrong digit. Response: “Which place? Look one column to the right.”")

attach(L, {
    "prereq": [
        N("In this problem we round to 10,000.", "23,000 is before 25,000: 20,000.", ["Ends 20,000 and 30,000.", "Halfway 25,000."], "Frame: “23,000 rounds to 20,000.”",
          "Number line.", "Writing 30,000. Response: “Is it past halfway?”", stuck="Gate: if this is not secure, practice on 10,000 lines first.", tools=[NL_T(20000, 30000, 1000)]),
        N("In this problem we count in 100,000s.", "500,000.", ["Add 100,000."], "Frame: “400,000 + 100,000 = 500,000.”", "Place value chart.",
          "Writing 410,000. Response: “Which column changes?”", tools=[PV6(500000)]),
        N("In this problem we find halfway.", "25,000.", ["Middle of 20,000 and 30,000."], "Frame: “Halfway is 25,000.”", "Number line.", "Writing 50,000. Response: “Between, not double.”",
          tools=[NL_T(20000, 30000, 5000)]),
    ],
    "ido": [
        N("In this problem we round on a line.", "Halfway is 350,000; 370,000 is past it, closer to 400,000.", ["Name 300,000 and 400,000.", "Mark 350,000.", "Decide."],
          "Frame: “370,000 is closer to 400,000.”", "Draw the line.", "Writing 300,000. Response: “Past halfway?”", say="“Which 2 multiples is it between?”",
          tools=[NL_T(300000, 400000, 10000)]),
        N("In this problem we use the digit.", "Nearest 100,000: ten thousands digit 5, so 400,000.", ["Box the TTh digit.", "5 or more: next multiple."],
          "Frame: “The ten thousands digit is 5.”", "Place value table.", "Looking at the 3. Response: “Look 1 column to the right.”", tools=[PV6(350931)]),
    ],
    "wedo": [
        N("In this problem we round.", "704,872 is before 750,000: 700,000.", ["Ends.", "Halfway.", "Decide."], "Partners say the stem.", "Number line.",
          "Writing 800,000. Response: “Where is halfway?”", tools=[NL_T(700000, 800000, 10000)]),
        N("In this problem we round to 4 places.", "547,600; 548,000; 550,000; 500,000.", ["Hundred: look at tens (3).", "Thousand: hundreds (6).", "TTh: Th (7).", "HTh: TTh (4)."],
          "Frame: “To the nearest ___, look at the ___ digit.”", "Place value table, cover columns.", "Writing 547,000 for the nearest thousand. Response: “6 hundreds: past halfway.”",
          tools=[PV6(547639)]),
        N("In this problem we choose.", "82,519: hundreds 5, so 83,000.", ["Look at the hundreds."], "Frame: “82,519 rounds to 83,000.”", "Number line 82,000 to 83,000.",
          "Circling 82,500. Response: “Rounded to 1,000 ends in 000.”", tools=[NL_T(82000, 83000, 100)]),
        N("In this problem we round in context.", "8 boxes = 80 tiles, too few; 9 boxes. False.", ["8 × 10 = 80.", "Not enough.", "Circle False."],
          "Frame: “Amir needs 9 boxes because ___.”", "Bundles of 10.", "Circling True. Response: “Are 80 tiles enough?”", tools=[{"k": "bundles", "tens": 8, "ones": 4}]),
    ],
    "youdo": [
        N("In this problem we round on a line.", "230,000 is before 250,000: 200,000.", ["Ends.", "Halfway.", "Decide."], "Frame: “230,000 rounds to 200,000.”", "Number line.",
          "Writing 300,000. Response: “Past halfway?”", tell="“Find halfway.”", tools=[NL_T(200000, 300000, 10000)]),
        N("In this problem we round to 10,000.", "60,000; 190,000 (5 rounds up).", ["Look at the thousands."], "Frame: “___ rounds to ___.”", "Place value table.",
          "Writing 180,000. Response: “5 or more goes to the next.”", tell="“Look 1 column right.”", tools=[PV6(185000)]),
        N("In this problem we round to 100,000.", "600,000; 500,000 (halfway rounds up).", ["Look at the TTh."], "Frame: “___ rounds to ___.”", "Number line.",
          "Writing 400,000 for 450,000. Response: “Halfway rounds to the next.”", tell="“TTh digit.”", tools=[PV6(450000)]),
        N("In this problem we round to 4 places.", "432,400; 432,000; 430,000; 400,000.", ["One place at a time."], "Frame: “To the nearest ___, look at ___.”",
          "Place value table.", "Writing 433,000. Response: “4 hundreds: before halfway.”", tell="“Cover the columns.”", tools=[PV6(432442)]),
        N("In this problem we choose.", "275,600 is between 250,000 and 350,000.", ["Check each."], "Frame: “___ rounds to 300,000.”", "Number line.",
          "Circling 350,000. Response: “Halfway rounds up to 400,000.”", tell="“Check each one.”", tools=[NL_T(200000, 400000, 50000)]),
        N("In this problem we check statements.", "True; 849,999 rounds to 800,000 (TTh 4). False.", ["Check each."], "Frame: “It is false because ___.”",
          "Place value table.", "Circling True (the 9s). Response: “Which digit decides?”", tell="“Only the next column decides.”", tools=[PV6(849999)]),
        N("In this problem we find the range.", "Halfway 550,000 rounds up; 649,999 is the last before 650,000.", ["Halfways: 550,000 and 650,000."],
          "Frame: “The smallest is ___. The greatest is ___.”", "Number line 500,000 to 700,000.", "Writing 650,000. Response: “650,000 rounds to 700,000.”",
          tell="“Use the halfway points.”", reveals="Reasons with halfway. Skip if overloaded.", tools=[NL_T(500000, 700000, 50000)]),
        N("In this problem we round in context.", "8 × 12 = 96, too few; 9 boxes (108).", ["Multiply.", "Compare to 100."], "Frame: “The cafe needs ___ boxes because ___.”",
          "Bar model of 12s.", "Writing 8. Response: “Are 96 eggs enough?”", tell="“Enough for 100?”", reveals="Rounds in context. Skip if overloaded.",
          tools=[{"k": "equalgroups", "groups": 9, "each": 12, "total": 108}]),
    ],
    "exit": [
        N("In this problem we round to 2 places.", "362,815: ten thousands digit 6, so 400,000; thousands digit 2, so 360,000.", ["Choose the column."], "Read aloud.", "Read aloud; no prompting.", "Writing 300,000 or 370,000. Note it.",
          reveals="Chooses the column."),
        N("In this problem we round to 1,000.", "765,000.", ["Hundreds digit 2."], "Read aloud.", "Read aloud.", "Writing 766,000. Note it.", reveals="Rounds to 1,000."),
    ],
})


# ---------- QA qw5 b06 (27 Nov): tools pre-loaded with each problem's numbers, Visual / concrete support cards,
# warm-up teacher notes (Tim's requests 1, 2, 3, 9). Steps written "1. .. 2. .." become a numbered list.
import re as _re
from lessons import _gd as _g26


def _steps_ol(h):
    def fix(m):
        t = m.group(1)
        if not t.startswith("1. "): return m.group(0)
        parts, pos, i = [], 3, 1
        while True:
            j = t.find(f" {i + 1}. ", pos)
            if j < 0: parts.append(t[pos:].strip()); break
            parts.append(t[pos:j].strip()); pos = j + len(f" {i + 1}. "); i += 1
        if len(parts) < 2: return m.group(0)
        return "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"
    return _re.sub(r"<h4>How to do it</h4><p>(.*?)</p>", fix, h, flags=_re.S)


def _sup(p, tools, concrete, visual, say, ideas=None):
    """Set this problem's tools (pre-loaded with its numbers; replaces a generic Tools row) and add its Visual /
    concrete support card."""
    g = _re.sub(r'<div class="gtools" data-tools="[^"]*"></div>', "", _steps_ol(p.get("guide", "")))
    ol = lambda v: [_re.sub(r"^\d+\.\s+", "", x) for x in v] if isinstance(v, list) else v    # the card numbers its lists
    p["guide"] = g + _g26(tools=tools, support=dict(concrete=ol(concrete), visual=ol(visual), say=say, ideas=ideas, tools=tools))


def _warm(L, guides):
    """Teacher notes for the 4 warm-up boxes (the sheet view reads each box's own guide)."""
    L["warm4_guides"] = guides
    guides = [_re.sub(r"<li>\d+\.\s+", "<li>", g) for g in guides]          # the lists number themselves
    L["warm4_guides"] = guides
    for w, g in zip(L["warm4"], guides): w["guide"] = g


NAMES = {10: "ten", 100: "hundred", 1000: "thousand", 10000: "ten thousand", 100000: "hundred thousand"}
NEXT = {10: "ones", 100: "tens", 1000: "hundreds", 10000: "thousands", 100000: "ten thousands"}


def LINE(val, to):
    lo = val // to * to
    return NL_T(lo, lo + to, to // 10, labels=[lo, lo + to // 2, lo + to], marks=[val], label=f"Number line: nearest {to:,}")


def RW(p, val, to, ans):
    lo = val // to * to; hi = lo + to; mid = lo + to // 2
    _sup(p, [LINE(val, to), PV6(val)],
         [f"1. Make {val:,} with place value counters on a chart.", f"2. Cover the columns to the right of the {NAMES[to]}s. The {NEXT[to]} digit decides.",
          f"3. Lay a strip from {lo:,} to {hi:,}, halfway {mid:,}. Put a counter on {val:,}: {ans}."],
         [f"1. Draw a number line from {lo:,} to {hi:,}. Mark halfway: {mid:,}.", f"2. Mark {val:,}. Write the closer multiple: {ans}."],
         f"“{val:,} is between {lo:,} and {hi:,}. Halfway is {mid:,}. The {NEXT[to]} digit tells us which side of halfway.”")


def RW4(p, val, ans):
    _sup(p, [PV6(val)] + [LINE(val, t) for t in (100, 1000, 10000, 100000)],
         [f"1. Make {val:,} on a place value chart.", "2. For each place, cover the columns after it. Look at the next digit: 5 or more goes to the next multiple.",
          f"3. Write each answer: {ans}."],
         ["1. Draw 4 small number lines: 100s, 1,000s, 10,000s, 100,000s.", f"2. Mark {val:,} and halfway on each."],
         "“Same number, 4 places: each time we find the 2 multiples and halfway.”")


RW(L["prereq"][0], 23000, 10000, "20,000")
_sup(L["prereq"][1], [PV6(500000), NL_T(0, 1000000, 100000, labels="all", marks=[300000, 400000, 500000])],
     ["1. Put 3 hundred thousand counters on the chart.", "2. Add 1 more each time: 4, then 5 hundred thousands."],
     ["1. Draw jumps of 100,000 on a number line.", "2. Land on 500,000."], "“Counting in 100,000s changes only the hundred thousands digit.”")
_sup(L["prereq"][2], [NL_T(20000, 30000, 1000, labels=[20000, 25000, 30000], marks=[25000])], ["1. Fold a strip marked 20,000 to 30,000 in half.", "2. The fold is 25,000."],
     ["1. Draw the number line in 1,000s.", "2. Count 5 jumps from each end."], "“Halfway is 5,000 from each end.”")
RW(L["ido"][0], 370000, 100000, "400,000")
RW(L["ido"][1], 350931, 100000, "400,000")
RW(L["wedo"][0], 704872, 100000, "700,000")
RW4(L["wedo"][1], 547639, "547,600; 548,000; 550,000; 500,000")
RW(L["wedo"][2], 82519, 1000, "83,000")
_sup(L["wedo"][3], [{"k": "bundles", "tens": 8, "ones": 4}, {"k": "equalgroups", "groups": 9, "each": 10, "total": 90, "item": "tiles"}],
     ["1. Make 84 with 8 bundles of 10 and 4 ones.", "2. 8 boxes hold 80. The 4 extra tiles need 1 more box: 9."],
     ["1. Draw 8 boxes of 10 and 4 tiles left over.", "2. Draw 1 more box for them."], "“The nearest 10 is 80, but 80 tiles are not enough. Here we need the next 10.”")
RW(L["youdo"][0], 230000, 100000, "200,000")
_sup(L["youdo"][1], [LINE(64500, 10000), LINE(185000, 10000), PV6(185000)],
     ["1. Make each number on a place value chart. Look at the thousands digit.", "2. 64,500: 4 thousands, before halfway: 60,000. 185,000: 5 thousands, halfway rounds up: 190,000."],
     ["1. Draw 60,000 to 70,000 and 180,000 to 190,000.", "2. Mark each number and halfway."], "“The thousands digit decides for the nearest 10,000.”")
_sup(L["youdo"][2], [LINE(612000, 100000), LINE(450000, 100000), PV6(450000)],
     ["1. Make each number on a chart. Look at the ten thousands digit.", "2. 612,000: 1, before halfway: 600,000. 450,000: 5, halfway rounds up: 500,000."],
     ["1. Draw 600,000 to 700,000 and 400,000 to 500,000.", "2. Mark each number and halfway."], "“Halfway goes to the next multiple.”")
RW4(L["youdo"][3], 432442, "432,400; 432,000; 430,000; 400,000")
_sup(L["youdo"][4], [NL_T(200000, 400000, 10000, labels=[200000, 250000, 300000, 350000, 400000], marks=[249999, 351000, 275600, 350000])],
     ["1. Lay a strip from 200,000 to 400,000. Shade from 250,000 to just before 350,000.", "2. Put a counter on each number. Circle the one in the shade: 275,600."],
     ["1. Draw the number line and mark 250,000 and 350,000.", "2. Mark the 4 numbers."], "“From 250,000 to 349,999 rounds to 300,000.”")
_sup(L["youdo"][5], [LINE(96000, 10000), LINE(849999, 100000), PV6(849999)],
     ["1. 96,000: thousands digit 6: next multiple of 10,000 is 100,000. True.", "2. 849,999: ten thousands digit 4: before halfway: 800,000. False."],
     ["1. Draw 90,000 to 100,000 and 800,000 to 900,000.", "2. Mark each number and halfway."], "“Only the next digit decides, not the 9s after it.”")
_sup(L["youdo"][6], [NL_T(500000, 700000, 10000, labels=[500000, 550000, 600000, 650000, 700000], marks=[550000, 649999])],
     ["1. Lay a strip from 500,000 to 700,000.", "2. Put counters on 550,000 (rounds up to 600,000) and 650,000 (rounds up to 700,000).", "3. So from 550,000 to 649,999."],
     ["1. Shade 550,000 to 649,999.", "2. The ends are the smallest and greatest."], "“The 2 halfway points around 600,000 give the edges.”")
_sup(L["youdo"][7], [{"k": "equalgroups", "groups": 9, "each": 12, "total": 108, "item": "eggs"}, {"k": "barmodel", "mode": "equal", "groups": 9, "each": 12, "total": 108}],
     ["1. Make boxes of 12 counters. Count on: 12, 24 ... 96 after 8 boxes.", "2. 96 is less than 100. 1 more box: 108."],
     ["1. Draw 9 bars of 12.", "2. Mark 100 on the total: it is in the 9th box."], "“8 boxes is not enough, so we need 9.”")
RW(L["exit"][0], 362815, 100000, "400,000 (and 360,000 to the nearest 10,000)")
RW(L["exit"][1], 765210, 1000, "765,000")

_warm(L, [
    gd(intro="In this box we write 3 kg in grams.", point="1 kg is 1,000 g, so 3 kg is 3 × 1,000 = 3,000 g.", steps=["1 kg = 1,000 g.", "3 × 1,000 = 3,000."],
       ell="Frame: “3 kg is ___ g.”", tier2="A 1 kg bag on a scale.", watch="Writing 300. Response: “Kilo means 1,000.”",
       tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}],
       support=dict(concrete=["Put 3 bags of 1 kg on a scale.", "Read 3,000 g."], visual=["Draw a double number line: 1, 2, 3 kg and 1,000, 2,000, 3,000 g."],
                    say="“Each kilogram is 1,000 grams.”", tools=[{"k": "scale", "mode": "dial", "value": 3000, "max": 4000, "step": 1000, "unit": "g"}])),
    gd(intro="In this box we add 245 + 368.", point="5 + 8 = 13 ones: exchange 10 ones for 1 ten. 4 + 6 + 1 = 11 tens: exchange for 1 hundred. 613.",
       steps=["5 + 8 = 13: write 3, exchange.", "4 + 6 + 1 = 11: write 1, exchange.", "2 + 3 + 1 = 6: 613."], ell="Frame: “The total is ___.”",
       tier2="Column method mat with counters.", watch="Writing 5113. Response: “One digit in each place. Exchange.”",
       tools=[{"k": "column", "op": "+", "a": 245, "b": 368}],
       support=dict(concrete=["Make 245 and 368 with counters.", "Exchange 10 ones for 1 ten, 10 tens for 1 hundred."], visual=["Draw the column method with the exchanges."],
                    say="“10 in a place makes 1 in the next place.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 245}])),
    gd(intro="In this box we circle the greater number.", point="Compare from the left: hundred thousands 4 and 4; ten thousands 0 and 7, so 470,980 is greater.",
       steps=["Line up the digits.", "Hundred thousands: same.", "Ten thousands: 7 > 0. Circle 470,980."], ell="Frame: “___ is greater than ___.”",
       tier2="Place value chart for both.", watch="Circling 407,980. Response: “Compare the ten thousands.”",
       tools=[{"k": "compare", "a": 407980, "b": 470980}, PV6(470980)],
       support=dict(concrete=["Make both numbers with counters, one under the other.", "Compare the biggest place first."], visual=["Write the numbers one under the other.", "Ring 0 and 7."],
                    say="“The first place that is different decides.”", tools=[{"k": "compare", "a": 407980, "b": 470980}])),
    gd(intro="In this box we multiply 7 × 8.", point="7 × 8 is 7 groups of 8: 5 × 8 = 40 and 2 × 8 = 16 make 56.", steps=["5 × 8 = 40.", "2 × 8 = 16.", "40 + 16 = 56."],
       ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart: column 7, down to row 8.", watch="Writing 54. Response: “Split 7 into 5 and 2.”",
       tools=[{"k": "multchart", "col": 7, "row": 8}],
       support=dict(concrete=["Make 7 rows of 8 counters.", "Split after 5 rows: 40 and 16."], visual=["Draw a 7 by 8 array split after 5 rows."],
                    say="“7 rows of 8 is 56.”", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000]]}],
        [{"k": "column", "op": "+", "a": 245, "b": 368}, {"k": "base10", "a": 245, "b": 368, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 245}],
        [{"k": "compare", "a": 407980, "b": 470980}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 470980}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "ends", "marks": [470980]}],
        [{"k": "multchart", "col": 7, "row": 8}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": [20000, 25000, 30000], "marks": [23000], "label": "Number line: nearest 10,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 23000}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all", "marks": [300000, 400000, 500000]}, {"k": "arrowcards", "n": 500000, "split": True}],
        [{"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": [20000, 25000, 30000], "marks": [25000]}, {"k": "pvchart", "digits": 25000}, {"k": "estimateline", "from": 20000, "to": 30000, "n": "?", "at": 25000, "half": True, "ticks": "all"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [370000], "label": "Number line: nearest 100,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 370000}],
        [{"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [350931], "label": "Number line: nearest 100,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 350931}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 700000, "to": 800000, "step": 10000, "labels": [700000, 750000, 800000], "marks": [704872], "label": "Number line: nearest 100,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 704872}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 547639}, {"k": "numberline", "from": 547600, "to": 547700, "step": 10, "labels": [547600, 547650, 547700], "marks": [547639], "label": "Number line: nearest 100"}, {"k": "arrowcards", "n": 547639, "split": True}],
        [{"k": "numberline", "from": 82000, "to": 83000, "step": 100, "labels": [82000, 82500, 83000], "marks": [82519], "label": "Number line: nearest 1,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 82519}],
        [{"k": "bundles", "tens": 8, "ones": 4}, {"k": "equalgroups", "groups": 9, "each": 10, "total": 90, "item": "tiles"}, {"k": "barmodel", "mode": "equal", "groups": 9, "each": 10, "total": 90}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": [200000, 250000, 300000], "marks": [230000], "label": "Number line: nearest 100,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 230000}],
        [{"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": [60000, 65000, 70000], "marks": [64500], "label": "Number line: nearest 10,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 185000}],
        [{"k": "numberline", "from": 600000, "to": 700000, "step": 10000, "labels": [600000, 650000, 700000], "marks": [612000], "label": "Number line: nearest 100,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 450000}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 432442}, {"k": "numberline", "from": 432400, "to": 432500, "step": 10, "labels": [432400, 432450, 432500], "marks": [432442], "label": "Number line: nearest 100"}, {"k": "arrowcards", "n": 432442, "split": True}],
        [{"k": "numberline", "from": 200000, "to": 400000, "step": 10000, "labels": [200000, 250000, 300000, 350000, 400000], "marks": [249999, 351000, 275600, 350000]}, {"k": "pvchart", "digits": 249999}],
        [{"k": "numberline", "from": 90000, "to": 100000, "step": 1000, "labels": [90000, 95000, 100000], "marks": [96000], "label": "Number line: nearest 10,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 849999}],
        [{"k": "numberline", "from": 500000, "to": 700000, "step": 10000, "labels": [500000, 550000, 600000, 650000, 700000], "marks": [550000, 649999]}, {"k": "pvchart", "digits": 550000}],
        [{"k": "equalgroups", "groups": 9, "each": 12, "total": 108, "item": "eggs"}, {"k": "barmodel", "mode": "equal", "groups": 9, "each": 12, "total": 108}, {"k": "array", "rows": 9, "cols": 12, "showTotal": True}],
    ],
    "exit": [
        [{"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [362815], "label": "Number line: nearest 100,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 362815}],
        [{"k": "numberline", "from": 765000, "to": 766000, "step": 100, "labels": [765000, 765500, 766000], "marks": [765210], "label": "Number line: nearest 1,000"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 765210}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "scale", "mode": "dial", "value": 3000, "max": 4000, "step": 1000, "unit": "g"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}}, {"k": "numberline", "from": 0, "to": 4000, "step": 1000, "labels": "all", "marks": [3000]}]),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 245}, {"k": "column", "op": "+", "a": 245, "b": 368}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 470980}, {"k": "compare", "a": 407980, "b": 470980}),
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": [20000, 25000, 30000], "marks": [23000], "label": "Number line: nearest 10,000"}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": [20000, 25000, 30000], "marks": [23000], "label": "Number line: nearest 10,000"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all", "marks": [300000, 400000, 500000]}),
        ({"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": [20000, 25000, 30000], "marks": [25000]}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": [20000, 25000, 30000], "marks": [25000]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [370000], "label": "Number line: nearest 100,000"}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [370000], "label": "Number line: nearest 100,000"}),
        ({"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [350931], "label": "Number line: nearest 100,000"}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [350931], "label": "Number line: nearest 100,000"}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 700000, "to": 800000, "step": 10000, "labels": [700000, 750000, 800000], "marks": [704872], "label": "Number line: nearest 100,000"}, {"k": "numberline", "from": 700000, "to": 800000, "step": 10000, "labels": [700000, 750000, 800000], "marks": [704872], "label": "Number line: nearest 100,000"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 547639}, {"k": "numberline", "from": 547600, "to": 547700, "step": 10, "labels": [547600, 547650, 547700], "marks": [547639], "label": "Number line: nearest 100"}),
        ({"k": "numberline", "from": 82000, "to": 83000, "step": 100, "labels": [82000, 82500, 83000], "marks": [82519], "label": "Number line: nearest 1,000"}, {"k": "numberline", "from": 82000, "to": 83000, "step": 100, "labels": [82000, 82500, 83000], "marks": [82519], "label": "Number line: nearest 1,000"}),
        ({"k": "bundles", "tens": 8, "ones": 4}, {"k": "equalgroups", "groups": 9, "each": 10, "total": 90, "item": "tiles"}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": [200000, 250000, 300000], "marks": [230000], "label": "Number line: nearest 100,000"}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": [200000, 250000, 300000], "marks": [230000], "label": "Number line: nearest 100,000"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 185000}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": [60000, 65000, 70000], "marks": [64500], "label": "Number line: nearest 10,000"}),
        ({"k": "numberline", "from": 600000, "to": 700000, "step": 10000, "labels": [600000, 650000, 700000], "marks": [612000], "label": "Number line: nearest 100,000"}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": [400000, 450000, 500000], "marks": [450000], "label": "Number line: nearest 100,000"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 432442}, {"k": "numberline", "from": 432400, "to": 432500, "step": 10, "labels": [432400, 432450, 432500], "marks": [432442], "label": "Number line: nearest 100"}),
        ({"k": "numberline", "from": 200000, "to": 400000, "step": 10000, "labels": [200000, 250000, 300000, 350000, 400000], "marks": [249999, 351000, 275600, 350000]}, {"k": "numberline", "from": 200000, "to": 400000, "step": 10000, "labels": [200000, 250000, 300000, 350000, 400000], "marks": [249999, 351000, 275600, 350000]}),
        ({"k": "numberline", "from": 90000, "to": 100000, "step": 1000, "labels": [90000, 95000, 100000], "marks": [96000], "label": "Number line: nearest 10,000"}, {"k": "numberline", "from": 800000, "to": 900000, "step": 10000, "labels": [800000, 850000, 900000], "marks": [849999], "label": "Number line: nearest 100,000"}),
        ({"k": "numberline", "from": 500000, "to": 700000, "step": 10000, "labels": [500000, 550000, 600000, 650000, 700000], "marks": [550000, 649999]}, {"k": "pvchart", "digits": 550000}),
        ({"k": "equalgroups", "groups": 9, "each": 12, "total": 108, "item": "eggs"}, {"k": "barmodel", "mode": "equal", "groups": 9, "each": 12, "total": 108}),
    ],
    "exit": [
        ({"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [362815], "label": "Number line: nearest 100,000"}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": [300000, 350000, 400000], "marks": [362815], "label": "Number line: nearest 100,000"}),
        ({"k": "numberline", "from": 765000, "to": 766000, "step": 100, "labels": [765000, 765500, 766000], "marks": [765210], "label": "Number line: nearest 1,000"}, {"k": "numberline", "from": 765000, "to": 766000, "step": 100, "labels": [765000, 765500, 766000], "marks": [765210], "label": "Number line: nearest 1,000"}),
    ],
})
# ---- end best tools ----

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402,F401


def _rw_sup(val, to, ans):
    """the support card RW gives a problem, as an add_problem support dict"""
    lo = val // to * to; hi = lo + to; mid = lo + to // 2
    return dict(concrete=[f"Make {val:,} with place value counters on a chart.", f"Cover the columns to the right of the {NAMES[to]}s. The {NEXT[to]} digit decides.",
                          f"Lay a strip from {lo:,} to {hi:,}, halfway {mid:,}. Put a counter on {val:,}: {ans}."],
                visual=[f"Draw a number line from {lo:,} to {hi:,}. Mark halfway: {mid:,}.", f"Mark {val:,}. Write the closer multiple: {ans}."],
                say=f"“{val:,} is between {lo:,} and {hi:,}. Halfway is {mid:,}. The {NEXT[to]} digit tells us which side of halfway.”", tools=[LINE(val, to), PV6(val)])


# decision 7: a partly worked We Do 1 (the I Do 1 type): the 2 multiples and halfway are written; students write the rounded number
add_problem(L, "wedo", dict(wide=True, prompt="Round 620,000 to the nearest 100,000.", svg=RL(600000, 700000, 620000, 10000),
                            work=fr("Between 600,000 and 700,000. Halfway is 650,000. 620,000 rounds to {B}."), a="600,000",
                            notes="Partly worked: the 2 multiples and halfway are written. Students decide which is closer and write the rounded number."),
            dict(intro="In this problem we finish the last step.", point="The 2 multiples (600,000 and 700,000) and halfway (650,000) are done. 620,000 is before halfway, so it rounds to 600,000.",
                 steps=["Read the done part: 600,000 and 700,000, halfway 650,000.", "Find 620,000 on the line: before halfway.", "Students write 600,000."],
                 say="“The multiples and halfway are done. Is 620,000 before or after halfway?”", student="“620,000 is closer to 600,000 than 700,000, so it rounds to 600,000.”",
                 ell="Frame: “620,000 is closer to ___.”", tier2="Count the ten thousand jumps: 2 to 600,000, 8 to 700,000.",
                 watch="Writing 700,000 or 620,000. Response: “Before or after halfway? Round to a multiple of 100,000.”",
                 stuck="Reteach the prerequisite: round to the nearest 10,000 on a line: 23,000 is between 20,000 and 30,000, before 25,000.", tools=[LINE(620000, 100000)]),
            _rw_sup(620000, 100000, "600,000"),
            best=[LINE(620000, 100000), PV6(620000), {"k": "arrowcards", "n": 620000, "split": True}], tools=(PV6(620000), LINE(620000, 100000)), at=0)
# decision 7: 3 ★ problems of one type in a row (round on a number line to the nearest 100,000, the I Do 1 type): 230,000 and 2 new
for _i, (_v, _ans) in enumerate([(480000, 500000), (815000, 800000)], 1):
    _lo = _v // 100000 * 100000
    add_problem(L, "youdo", dict(stars=1, wide=True, prompt=f"Round {_v:,} to the nearest 100,000.", svg=RL(_lo, _lo + 100000, _v, 10000), work=fr(f"{_v:,} rounds to {{B}}."), a=f"{_ans:,}"),
                dict(intro="In this problem we round on a line.", point=f"★ Halfway is {_lo + 50000:,}. {_v:,} is {'past' if _ans > _lo else 'before'} it: {_ans:,}.",
                     steps=["Ends.", "Halfway.", "Decide."], tell="“Find halfway.”", ell=f"Frame: “{_v:,} rounds to {_ans:,}.”", tier2="Number line.",
                     watch=f"Writing {(_lo if _ans > _lo else _lo + 100000):,}. Response: “Past halfway?”",
                     stuck="Reteach the prerequisite: halfway. Fold the strip between the 2 multiples in half: the fold is halfway.", tools=[LINE(_v, 100000)]),
                _rw_sup(_v, 100000, f"{_ans:,}"),
                best=[LINE(_v, 100000), PV6(_v), {"k": "arrowcards", "n": _v, "split": True}], tools=(PV6(_v), LINE(_v, 100000)), at=_i)
_H = "Reteach the prerequisite: halfway. Fold the strip between the 2 multiples in half: the fold is halfway."
_C = "Reteach the prerequisite: the digit to the right. Put the number on a place value chart, cover the columns after the place and look at the next digit."
_X = "Reteach the prerequisite: multiply by 10 or 12 with equal groups, then compare with the number needed."
fill_teacher(L, {
    "prereq": [("“Which 2 ten thousands is it between? Where is halfway?”", None), ("“Count in 100,000s with me.”", "Reteach the prerequisite: count in 100,000s with hundred thousand counters."),
               ("“Fold the strip. Where is the middle?”", "Reteach the prerequisite: halfway between 2 and 3 is 2 and a half. Fold a strip in half.")],
    "ido": [(None, _H), ("“Nearest 100,000: which column decides?”", _C)],
    "wedo": [(None, None), ("“Which 2 multiples? Where is halfway?”", _H), ("“One place at a time. Which digit decides?”", _C),
             ("“Look at the hundreds digit. Rounded to 1,000 ends in 000.”", _C), ("“Are 80 tiles enough?”", _X)],
    "youdo": [(None, _H), (None, None), (None, None), (None, _C), (None, _C), (None, _C), (None, _C), (None, _H), (None, _H), (None, _X)],
    "exit": [("“Read it yourself. Which column decides each time?”", _C), ("“Read it yourself. Look at the hundreds digit.”", _C)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "round on a number line" problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
