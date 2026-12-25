"""Grade 4 · Roman numerals to 1,000 (G4 W32).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 1 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Roman numerals are a symbol system: I 1, V 5, X 10, L 50, C 100, D 500, M 1,000. A smaller
symbol AFTER a larger one adds (DC = 600); a smaller symbol BEFORE a larger one subtracts (CD = 400, CM = 900,
XC = 90, XL = 40, IV = 4). To write a number, break it apart (974 = 900 + 70 + 4 = CM LXX IV). No CCSS code on the site
for this step. Simplified for Grade 4 (SPED / ELL). Test formats practised: 3-4 option multiple choice, True / False,
compare with &lt; &gt; =, a 2-step word problem with its own working grid, "Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, table, PW_T, PV_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"
P2 = lambda *x: fr(SP.join(x))
RB = '<span class="box" style="width:4.2em"></span>'   # a wide box for a Roman numeral answer
R = lambda t: t.replace("{R}", RB)
KEY = table(["I", "V", "X", "L", "C", "D", "M"], [["1", "5", "10", "50", "100", "500", "1,000"]], cw=[96] * 6 + [120], fs=36)
RT = {"k": "pvchart", "cols": ["H", "T", "O"]}

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    Wm(wq("Convert.", None, "2 feet = {B} inches"), "24", "2 feet = ___ inches", "Customary units", "last week"),
    Wm(f'Circle the size of a right angle.{mc(["45°", "90°", "180°"])}', "b) 90°", "Circle the size of a right angle: 45°, 90° or 180°.", "Angles", "last month"),
    calc("605 − 287 =", "318", "Subtract", "last term"),
]

L = dict(
    id="G4_Roman_numerals_to_1000", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole"],
    grade="Grade 4",
    title="Roman numerals to 1,000",
    ican="I can read and write Roman numerals to 1,000.",
    ccss="",
    wrm="WRM Year 5 · Autumn Block 1 · Step 1",
    prereq=[
        dict(q=f'Circle the number for XV.{mc(["15", "51", "105"])}', a="a) 15", slide="Circle the number for XV: 15, 51 or 105."),
        dict(q=wq("Break apart 346.", None, "346 = {B} + {B} + {B}"), a="300 + 40 + 6", slide="346 = ___ + ___ + ___"),
        dict(q=f'Circle the number for IX.{mc(["9", "11", "4"])}', a="a) 9", slide="Circle the number for IX: 9, 11 or 4."),
    ],
    intro=dict(
        vocab=[("Roman numerals", "letters for numbers: I, V, X, L, C, D, M"), ("symbol", "a letter that stands for a number: C = 100"),
               ("partition", "split a number into parts: 974 = 900 + 70 + 4")],
        svg=KEY,
        rule="Smaller after larger: add (DC = 600). Smaller before larger: subtract (CD = 400).",
        stem="___ is before ___, so I subtract: ___. ___ is after ___, so I add: ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the numbers. Use the key.", svg=KEY, work=P2("DC = {B}", "CD = {B}"), a="600; 400",
             notes="DC: C (100) is after D (500), so add: 600. CD: C is before D, so subtract: 500 − 100 = 400."),
        dict(prompt="Write 974 in Roman numerals. Break apart first.", work=P2(*map(R, ("900 = {R}", "70 = {R}", "4 = {R}"))) + fr(R("974 = {R}")),
             a="CM; LXX; IV; CMLXXIV", notes="974 = 900 + 70 + 4. 900 = CM (1,000 − 100). 70 = LXX (50 + 10 + 10). 4 = IV. Write them in order: CMLXXIV."),
    ],
    wedo=[
        dict(prompt="Write the numbers.", work=P2("CCL = {B}", "XC = {B}"), a="250; 90"),
        dict(prompt="Write 238 in Roman numerals.", work=P2(*map(R, ("200 = {R}", "30 = {R}", "8 = {R}"))) + fr(R("238 = {R}")), a="CC; XXX; VIII; CCXXXVIII"),
        dict(prompt="Nouf says: “IC = 99.” Circle True or False.", work=TF + P2(*map(R, ("90 = {R}", "9 = {R}", "99 = {R}"))), a="False. 99 = XCIX (90 + 9)."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the numbers.", work=P2("XL = {B}", "LX = {B}"), a="40; 60"),
        dict(stars=1, prompt="Write in Roman numerals.", work=P2(*map(R, ("300 = {R}", "500 = {R}"))), a="CCC; D"),
        dict(stars=1, prompt="Write the numbers.", work=P2("DCC = {B}", "CM = {B}"), a="700; 900"),
        dict(stars=2, prompt="Circle 444 in Roman numerals.", work=mc(["CCCCXXXXIIII", "CDXLIV", "DCLXVI", "CDXIV"]), a="b) CDXLIV"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("CDL = 450", "LXX = 70", "MC = 900"), a="True, True, False (MC = 1,100)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=fr("CCXL {B} CCLX"), a="&lt; (240 &lt; 260)"),
        dict(stars=3, prompt="A book has CDLXV pages. Noor reads CL pages. Find the pages left. Write the answer in numbers.",
             work=frs("CDLXV = {B}" + SP + "CL = {B}", "{B} − {B} = {B} pages"), a="465; 150; 465 − 150 = 315 pages", multistep=True),
        dict(stars=3, prompt="Explain why 40 is XL, not XXXX.", work=frs("50 − {B} = 40", "XL = {B}"), a="10; 40. We never write the same symbol 4 times: 10 before 50 subtracts.",
             multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Write 683 in Roman numerals.", work=fr(R("683 = {R}")), a="DCLXXXIII"),
        dict(wide=True, prompt="Write the numbers.", work=P2("DCX = {B}", "CDX = {B}"), a="610; 410"),
    ],
)
L["student_intro"] = "In this lesson we will read and write Roman numerals to 1,000. We use the symbols and break apart."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a conversion card for box 2, a paper right angle for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 1 · Roman numerals to 1,000"
L["guide"] = guide(
    one="Roman numerals use 7 symbols (I, V, X, L, C, D, M); a smaller symbol after a larger one adds and before it subtracts, and we break apart to write a number: “974 = 900 + 70 + 4 = CM LXX IV.”",
    dnm="order matters: CD = 400 but DC = 600. Never write the same symbol 4 times (40 = XL, not XXXX). Only I, X, C go before to subtract.",
    model="A symbol key (I 1 to M 1,000) and a part-whole split of the number into hundreds, tens and ones.",
    avoid="Treating the letters as place value digits; subtracting with any symbol (IC for 99, use XCIX).",
    strands=["multiply (fluency)", "customary units (last week)", "angles (last month)", "subtract (last term)"],
    checks=["XV = 15.", "346 = 300 + 40 + 6.", "IX = 9."],
    gate="if I to XII is not secure (clock numbers), review them first with a clock face.",
    vocab=[("Roman numerals", "letters for numbers"), ("symbol", "a letter that stands for a number"), ("partition", "split into hundreds, tens and ones")],
    words=["“Is the smaller symbol before or after?”", "“Break apart first: hundreds, tens, ones.”", "“Write each part, then join them.”"],
    routine="Break apart, write each part with the key, join the parts in order, check by reading it back.",
    route=["The key: I, V, X, L, C, D, M.", "Add: DC = 600. Subtract: CD = 400.", "974 = CM + LXX + IV.", "238 = CC + XXX + VIII.", "99 = XCIX, not IC."],
    ido_watch=["<b>Reads CD as 600:</b> “C is before D. Before means subtract.”", "<b>Writes DCCCC for 900:</b> “Never 4 of the same. 900 is CM.”"],
    talk="Partner A writes a number in Roman numerals; partner B reads it back. Swap.",
    wedo_watch=["<b>Agrees with Nouf (IC):</b> “Break apart 99: 90 and 9.”", "<b>Writes CCXXXIIX for 238:</b> “8 is VIII: 5 + 3.”"],
    stuck="Give the key and a part-whole: hundreds, tens, ones. Write each part on its own card, then join.",
    indep="Check every student's first ★ problem within 2 minutes. Keys on the tables.",
    skip="Protect: reading and writing hundreds and tens (★). Leave the word problem and Explain until the rules are secure.",
    exits=["DCLXXXIII (600 + 80 + 3). Shows: breaks apart and writes each part.", "610 and 410. Shows: order matters."],
    show="Display CD and DC side by side. “Which is 400 and which is 600? How do you know?” (C before D subtracts; C after D adds.)",
    stems="“C is before D, so I subtract: 400.” “C is after D, so I add: 600.” “974 is 900, 70 and 4.”",
    support="A symbol key card, part-whole mats, a place value chart, number cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: Roman numerals, symbol, break apart.",
                      point="Each symbol has a value; the order tells us to add or subtract, so CD and DC use the same symbols but are different numbers.",
                      ell="Point to each symbol on the key; students say its value. Gesture “before” and “after” with 2 hands.",
                      student="“C is before D, so I subtract.” Rehearse: choral, partner, on your own.",
                      tier2="Use symbol cards: place C before or after D and say the number.",
                      watch="Students who always add. Response: “Is the smaller symbol before or after?”")

attach(L, {
    "prereq": [
        N("In this problem we read a Roman numeral.", "X = 10, V = 5: 10 + 5 = 15.", ["X is 10.", "V is 5.", "Add: 15."], "Frame: “XV = ___.”", "Clock face.",
          "Circling 51. Response: “X is first: 10.”", stuck="Gate: if I to XII is not secure, review with a clock face.", tools=[RT]),
        N("In this problem we break apart 346.", "300 + 40 + 6.", ["Hundreds, tens, ones."], "Frame: “346 = ___ + ___ + ___.”", "Place value chart.",
          "Writing 3 + 4 + 6. Response: “3 hundreds is 300.”", tools=[PW_T(346, [300, 40, 6])]),
        N("In this problem we read IX.", "I is before X, so subtract: 10 − 1 = 9.", ["I before X.", "10 − 1 = 9."], "Frame: “I is before X, so ___.”", "Clock face.",
          "Circling 11. Response: “Before means subtract.”", tools=[RT]),
    ],
    "ido": [
        N("In this problem the order changes the number.", "DC: 500 then 100, add: 600. CD: 100 before 500, subtract: 400. Same symbols, different order.",
          ["DC: C after D: 500 + 100.", "CD: C before D: 500 − 100."], "Gesture before / after. Frame: “C is ___ D, so I ___.”", "Symbol cards D and C.",
          "Reading CD as 600. Response: “C is before D.”", say="“Is the smaller symbol before or after?”", tools=[RT]),
        N("In this problem we break apart 974.", "974 = 900 + 70 + 4; each part has its own Roman numeral; we join them in order.",
          ["900 = CM.", "70 = LXX.", "4 = IV.", "974 = CMLXXIV."], "Frame: “974 is 900, 70 and 4.”", "Part-whole and the key.",
          "Writing DCCCC for 900. Response: “Never 4 of the same.”", student="“I break apart first.”", tools=[PW_T(974, [900, 70, 4])]),
    ],
    "wedo": [
        N("In this problem we read 2 numerals.", "CCL = 100 + 100 + 50 = 250; XC = 100 − 10 = 90.", ["CCL: add.", "XC: X before C: subtract."],
          "Partners say “before” or “after”.", "Key card.", "Reading XC as 110. Response: “X is before C.”", tools=[RT]),
        N("In this problem we write 238.", "200 = CC, 30 = XXX, 8 = VIII: CCXXXVIII.", ["Break apart.", "Write each part.", "Join."],
          "Frame: “238 is 200, 30 and 8.”", "Part-whole.", "Writing IIX for 8. Response: “8 is 5 + 3.”", tools=[PW_T(238, [200, 30, 8])]),
        N("In this problem we check Nouf.", "Break apart 99 = 90 + 9 = XC + IX = XCIX. IC is not allowed: I only goes before V and X.",
          ["90 = XC.", "9 = IX.", "99 = XCIX. Circle False."], "Frame: “I disagree because ___.”", "Part-whole.", "Agreeing. Response: “Break apart 99 first.”",
          tools=[PW_T(99, [90, 9])]),
    ],
    "youdo": [
        N("In this problem we read 2 numerals.", "XL = 40; LX = 60.", ["XL: subtract.", "LX: add."], "Frame: “X is ___ L.”", "Key card.",
          "Writing 60 for XL. Response: “X is before L.”", tell="“Before: subtract. After: add.”", tools=[RT]),
        N("In this problem we write hundreds.", "300 = CCC; 500 = D.", ["C is 100.", "D is 500."], "Frame: “300 is ___.”", "Key card.",
          "Writing CCCCC for 500. Response: “Use D.”", tell="“Use the key.”", tools=[RT]),
        N("In this problem we read 2 numerals.", "DCC = 700; CM = 900.", ["DCC: add.", "CM: subtract."], "Frame: “C is ___ M.”", "Key card.",
          "Writing 1,100 for CM. Response: “C is before M.”", tell="“Look at the order.”", tools=[RT]),
        N("In this problem we choose 444.", "400 = CD, 40 = XL, 4 = IV: CDXLIV.", ["Break apart 444.", "Write each part.", "Circle b)."],
          "Frame: “444 is 400, 40 and 4.”", "Part-whole.", "Circling CCCCXXXXIIII. Response: “Never 4 of the same.”", tell="“Break apart first.”",
          tools=[PW_T(444, [400, 40, 4])]),
        N("In this problem we check 3 facts.", "CDL = 400 + 50 = 450 (True); LXX = 70 (True); MC = 1,100, not 900 (False).", ["Read each one.", "Circle."],
          "Frame: “This is false because ___.”", "Key card.", "Circling True for MC = 900. Response: “C is after M.”", tell="“Check the order.”", tools=[RT]),
        N("In this problem we compare.", "CCXL = 240; CCLX = 260; 240 &lt; 260.", ["Read each one.", "Compare."], "Frame: “___ is less than ___.”",
          "Write each in numbers first.", "Comparing the letters. Response: “Change to numbers first.”", tell="“Change to numbers.”", tools=[RT]),
        N("In this problem we find the pages left.", "CDLXV = 465; CL = 150; 465 − 150 = 315.", ["Read CDLXV: 465.", "Read CL: 150.", "Subtract: 315."],
          "Pre-teach “pages left”. Frame: “___ pages are left.”", "Key card and grid paper.", "Subtracting the letters. Response: “Change to numbers first.”",
          tell="“2 steps: read, then subtract.”", reveals="Reads numerals in a story. Skip if overloaded.", tools=[PV_T(315, ["H", "T", "O"])]),
        N("In this problem we explain XL.", "We never write a symbol 4 times; X before L subtracts: 50 − 10 = 40.", ["L = 50.", "X before L: 50 − 10.", "40."],
          "Frame: “X is before L, so ___.”", "Key card.", "Saying “it is shorter”. Response: “What is the rule?”", tell="“Use the before rule.”",
          reveals="Explains the subtract rule. Skip if overloaded.", tools=[RT]),
    ],
    "exit": [
        N("In this problem we write 683.", "683 = 600 + 80 + 3 = DC + LXXX + III = DCLXXXIII.", ["Break apart, write, join."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing DCLLXXXIII or CCCCCC for 600. Note it.", reveals="Breaks apart and writes each part."),
        N("In this problem we read DCX and CDX.", "DCX = 500 + 100 + 10 = 610. CDX = 400 + 10 = 410.", ["Before: subtract. After: add."], "Read the question aloud.", "Read aloud.",
          "Swapping them. Note it.", reveals="Order matters."),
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


KEY_T = {"k": "datatable", "title": "Roman numeral key", "cols": ["I", "V", "X", "L", "C", "D", "M"], "rows": ["value"],
         "data": [[1, 5, 10, 50, 100, 500, 1000]]}
CARDS = "Symbol cards (I, V, X, L, C, D, M on cards) and base-10 blocks on the table."


def READR(p, pairs, say):
    """support for reading numerals: pairs = [(numeral, value, 'how')]."""
    v = [f"{n} = {how} = {val:,}" for n, val, how in pairs]
    _sup(p, [KEY_T] + [PV_T(val, ["H", "T", "O"] if val < 1000 else ["Th", "H", "T", "O"]) for _, val, _ in pairs[:2]],
         ["1. " + CARDS, "2. Lay out the symbol cards in order. Under each card put its blocks (C = 1 flat, X = 1 rod).",
          "3. A smaller card before a bigger one: take its blocks away. After: add them."],
         ["1. Write the value under each symbol.", "2. Draw + or − between them."] + [f"{i + 3}. {x}" for i, x in enumerate(v)], say)


def WRITER(p, n, parts, ans):
    """support for writing n = sum of parts as a Roman numeral."""
    _sup(p, [KEY_T, PW_T(n, parts), PV_T(n, ["H", "T", "O"])],
         [f"1. Make {n} with base-10 blocks.", f"2. Split the blocks into hundreds, tens and ones: {' + '.join(str(x) for x in parts)}.",
          "3. Put the symbol cards for each part on top. Read them left to right."],
         [f"1. Draw a part-whole model: {n} in the whole, {', '.join(str(x) for x in parts)} in the parts.", "2. Write each part with the key.",
          f"3. Join them in order: {ans}."],
         "“We break apart first, then write each part. The hundreds come first, like in our numbers.”")


L["wedo"].append(dict(prompt="Write 456 in Roman numerals.", work=P2(*map(R, ("400 = {R}", "50 = {R}", "6 = {R}"))) + fr(R("456 = {R}")), a="CD; L; VI; CDLVI",
                      guide=gd(intro="In this problem we write 456 in Roman numerals.", point="456 = 400 + 50 + 6; 400 is C before D (500 − 100), 50 is L, 6 is V and I after it.",
                               steps=["Break apart: 400 + 50 + 6.", "400 = CD.", "50 = L. 6 = VI.", "Join: CDLVI."], ell="Frame: “456 is 400, 50 and 6.”",
                               tier2="Part-whole mat and the key card.", watch="Writing CCCC for 400. Response: “Never 4 of the same: 400 is CD.”",
                               say="“Break apart first, then write each part.”")))
READR(L["prereq"][0], [("XV", 15, "10 + 5")], "“V is after X, so we add: 15.”")
_sup(L["prereq"][1], [PW_T(346, [300, 40, 6]), PV_T(346, ["H", "T", "O"])],
     ["1. Make 346 with 3 flats, 4 rods and 6 cubes.", "2. Count each kind: 300, 40, 6."], ["1. Draw a part-whole model with 3 parts.", "2. Write 300, 40 and 6."],
     "“3 hundreds is 300, 4 tens is 40.”")
READR(L["prereq"][2], [("IX", 9, "10 − 1")], "“I is before X, so we subtract: 9.”")
READR(L["ido"][0], [("DC", 600, "500 + 100"), ("CD", 400, "500 − 100")], "“Same symbols, different order: before subtracts, after adds.”")
WRITER(L["ido"][1], 974, [900, 70, 4], "CMLXXIV")
READR(L["wedo"][0], [("CCL", 250, "100 + 100 + 50"), ("XC", 90, "100 − 10")], "“X is before C, so XC is 100 − 10.”")
WRITER(L["wedo"][1], 238, [200, 30, 8], "CCXXXVIII")
WRITER(L["wedo"][2], 99, [90, 9], "XCIX, not IC")
READR(L["youdo"][0], [("XL", 40, "50 − 10"), ("LX", 60, "50 + 10")], "“X before L subtracts. X after L adds.”")
_sup(L["youdo"][1], [KEY_T, PV_T(300, ["H", "T", "O"]), PV_T(500, ["H", "T", "O"])],
     ["1. Make 300 with 3 flats: 3 C cards.", "2. Make 500: 1 D card stands for 5 flats."], ["1. Write 100 + 100 + 100 = CCC.", "2. 500 has its own symbol: D."],
     "“We use the biggest symbol we can: 500 is D, not CCCCC.”")
READR(L["youdo"][2], [("DCC", 700, "500 + 100 + 100"), ("CM", 900, "1,000 − 100")], "“C before M subtracts: 900.”")
WRITER(L["youdo"][3], 444, [400, 40, 4], "CDXLIV")
READR(L["youdo"][4], [("CDL", 450, "500 − 100 + 50"), ("LXX", 70, "50 + 10 + 10"), ("MC", 1100, "1,000 + 100")], "“Check the order: MC adds, so it is 1,100.”")
READR(L["youdo"][5], [("CCXL", 240, "100 + 100 + 40"), ("CCLX", 260, "100 + 100 + 60")], "“Change both to numbers, then compare: 240 < 260.”")
_sup(L["youdo"][6], [KEY_T, {"k": "column", "op": "-", "a": 465, "b": 150}, {"k": "barmodel", "mode": "partwhole", "whole": 465, "parts": [150, "?"], "answer": 315}],
     ["1. Read CDLXV with symbol cards: 400 + 60 + 5 = 465.", "2. Read CL: 150.", "3. Make 465 with blocks. Take away 150. Count: 315."],
     ["1. Draw a bar of 465: 150 read and ? left.", "2. 465 − 150 = 315."], "“First change the numerals to numbers. Then subtract.”")
READR(L["youdo"][7], [("XL", 40, "50 − 10")], "“We never use 4 of the same symbol, so 40 is 10 before 50.”")
WRITER(L["exit"][0], 683, [600, 80, 3], "DCLXXXIII")
WRITER(L["wedo"][3], 456, [400, 50, 6], "CDLVI")
READR(L["exit"][1], [("DCX", 610, "500 + 100 + 10"), ("CDX", 410, "500 − 100 + 10")], "“Before subtracts, after adds.”")

_warm(L, [
    gd(intro="In this box we multiply 7 × 8.", point="7 × 8 is 7 groups of 8: 5 × 8 = 40 and 2 × 8 = 16 make 56.", steps=["5 × 8 = 40.", "2 × 8 = 16.", "40 + 16 = 56."],
       ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart: column 7, down to row 8.", watch="Writing 54 or 64. Response: “Split 7 into 5 and 2.”",
       tools=[{"k": "multchart", "col": 7, "row": 8}],
       support=dict(concrete=["Make 7 rows of 8 counters.", "Split after 5 rows: 40 and 16."], visual=["Draw a 7 by 8 array split after 5 rows."],
                    say="“7 rows of 8 is 56.”", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    gd(intro="In this box we convert 2 feet to inches.", point="1 foot is 12 inches, so 2 feet is 2 × 12 = 24 inches.", steps=["1 foot = 12 inches.", "2 × 12 = 24."],
       ell="Frame: “2 feet is ___ inches.”", tier2="A 12-inch ruler: lay it twice.", watch="Writing 20. Response: “1 foot is 12 inches, not 10.”",
       tools=[{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}],
       support=dict(concrete=["Lay a 12-inch ruler 2 times end to end.", "Count the inches: 24."], visual=["Draw a double number line: 1 ft, 2 ft above; 12, 24 in below."],
                    say="“Each foot is 12 inches.”", tools=[{"k": "ruler", "unit": "in", "length": 12}])),
    gd(intro="In this box we circle the size of a right angle.", point="A right angle is a quarter turn: 90°.", steps=["Think of a square corner.", "Circle 90°."],
       ell="Frame: “A right angle is ___ degrees.”", tier2="A paper square corner.", watch="Circling 180°. Response: “180° is a straight line.”",
       tools=[{"k": "angle", "deg": 90}], support=dict(concrete=["Fold a paper twice: a square corner.", "That is 90°."], visual=["Draw a right angle with the square mark."],
                                                      say="“A quarter turn is 90 degrees.”", tools=[{"k": "protractor", "deg": 90, "protractor": True}])),
    gd(intro="In this box we subtract 287 from 605.", point="0 tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.",
       steps=["5 − 7: exchange. 605 = 5 hundreds, 9 tens, 15 ones.", "15 − 7 = 8.", "9 − 8 = 1.", "5 − 2 = 3: 318."], ell="Frame: “605 − 287 = ___.”",
       tier2="Place value counters on a column method mat.", watch="Writing 422 (7 − 5). Response: “Top digit first: 5 − 7. Exchange.”",
       tools=[{"k": "column", "op": "-", "a": 605, "b": 287}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 605}],
       support=dict(concrete=["Make 605 with counters.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 287."],
                    visual=["Draw the column method with the exchanges."], say="“No tens to exchange, so we go to the hundreds first.”",
                    tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 605}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Roman numerals are not in the Common Core (K-8)."
