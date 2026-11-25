"""Grade 4 · Roman numerals to 1,000 (G4 W32).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 1 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Roman numerals are a symbol system: I 1, V 5, X 10, L 50, C 100, D 500, M 1,000. A smaller
symbol AFTER a larger one adds (DC = 600); a smaller symbol BEFORE a larger one subtracts (CD = 400, CM = 900,
XC = 90, XL = 40, IV = 4). To write a number, partition it (974 = 900 + 70 + 4 = CM LXX IV). No CCSS code on the site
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
    calc("7 × 12 =", "84", "Multiply", "fluency"),
    Wm(wq("Convert.", None, "2 feet = {B} inches"), "24", "2 feet = ___ inches", "Customary units", "last week"),
    Wm(f'A right angle is ? degrees. Circle.{mc(["45°", "90°", "180°"])}', "b) 90°", "A right angle is ___°.", "Angles", "last month"),
    calc("3,708 − 1,495 =", "2,213", "Subtract", "last term"),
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
        dict(q=f'What is XV? Circle.{mc(["15", "51", "105"])}', a="a) 15", slide="XV = ___: 15, 51 or 105?"),
        dict(q=wq("Partition 346.", None, "346 = {B} + {B} + {B}"), a="300 + 40 + 6", slide="346 = ___ + ___ + ___"),
        dict(q=f'What is IX? Circle.{mc(["9", "11", "4"])}', a="a) 9", slide="IX = ___: 9, 11 or 4?"),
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
        dict(prompt="Write 974 in Roman numerals. Partition first.", work=P2(*map(R, ("900 = {R}", "70 = {R}", "4 = {R}"))) + fr(R("974 = {R}")),
             a="CM; LXX; IV; CMLXXIV", notes="974 = 900 + 70 + 4. 900 = CM (1,000 − 100). 70 = LXX (50 + 10 + 10). 4 = IV. Write them in order: CMLXXIV."),
    ],
    wedo=[
        dict(prompt="Write the numbers.", work=P2("CCL = {B}", "XC = {B}"), a="250; 90"),
        dict(prompt="Write 238 in Roman numerals.", work=P2(*map(R, ("200 = {R}", "30 = {R}", "8 = {R}"))) + fr(R("238 = {R}")), a="CC; XXX; VIII; CCXXXVIII"),
        dict(prompt="Tiny says: “IC = 99.” Circle True or False.", work=TF + P2(*map(R, ("90 = {R}", "9 = {R}", "99 = {R}"))), a="False. 99 = XCIX (90 + 9)."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the numbers.", work=P2("XL = {B}", "LX = {B}"), a="40; 60"),
        dict(stars=1, prompt="Write in Roman numerals.", work=P2(*map(R, ("300 = {R}", "500 = {R}"))), a="CCC; D"),
        dict(stars=1, prompt="Write the numbers.", work=P2("DCC = {B}", "CM = {B}"), a="700; 900"),
        dict(stars=2, prompt="Which is 444? Circle.", work=mc(["CCCCXXXXIIII", "CDXLIV", "DCLXVI", "CDXIV"]), a="b) CDXLIV"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("CD = 400", "LXX = 70", "MC = 900"), a="True, True, False (MC = 1,100)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=fr("CCXL {B} CCLX"), a="&lt; (240 &lt; 260)"),
        dict(stars=3, prompt="A book has CDLXV pages. Noor reads CL pages. How many pages are left? Write the answer in numbers.",
             work=frs("CDLXV = {B}" + SP + "CL = {B}", "{B} − {B} = {B} pages"), a="465; 150; 465 − 150 = 315 pages", multistep=True),
        dict(stars=3, prompt="Explain why 40 is XL, not XXXX.", work=frs("50 − {B} = 40", "XL = {B}"), a="10; 40. We never write the same symbol 4 times: 10 before 50 subtracts.",
             multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Write 974 in Roman numerals.", work=fr(R("974 = {R}")), a="CMLXXIV"),
        dict(wide=True, prompt="Write the numbers.", work=P2("CD = {B}", "DC = {B}"), a="400; 600"),
    ],
)
L["student_intro"] = "In this lesson we will read and write Roman numerals to 1,000. We use the symbols and partition."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a conversion card for box 2, a paper right angle for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 1 · Roman numerals to 1,000"
L["guide"] = guide(
    one="Roman numerals use 7 symbols (I, V, X, L, C, D, M); a smaller symbol after a larger one adds and before it subtracts, and we partition to write a number: “974 = 900 + 70 + 4 = CM LXX IV.”",
    dnm="order matters: CD = 400 but DC = 600. Never write the same symbol 4 times (40 = XL, not XXXX). Only I, X, C go before to subtract.",
    model="A symbol key (I 1 to M 1,000) and a part-whole split of the number into hundreds, tens and ones.",
    avoid="Treating the letters as place value digits; subtracting with any symbol (IC for 99, use XCIX).",
    strands=["multiply (fluency)", "customary units (last week)", "angles (last month)", "subtract (last term)"],
    checks=["XV = 15.", "346 = 300 + 40 + 6.", "IX = 9."],
    gate="if I to XII is not secure (clock numbers), review them first with a clock face.",
    vocab=[("Roman numerals", "letters for numbers"), ("symbol", "a letter that stands for a number"), ("partition", "split into hundreds, tens and ones")],
    words=["“Is the smaller symbol before or after?”", "“Partition first: hundreds, tens, ones.”", "“Write each part, then join them.”"],
    routine="Partition, write each part with the key, join the parts in order, check by reading it back.",
    route=["The key: I, V, X, L, C, D, M.", "Add: DC = 600. Subtract: CD = 400.", "974 = CM + LXX + IV.", "238 = CC + XXX + VIII.", "99 = XCIX, not IC."],
    ido_watch=["<b>Reads CD as 600:</b> “C is before D. Before means subtract.”", "<b>Writes DCCCC for 900:</b> “Never 4 of the same. 900 is CM.”"],
    talk="Partner A writes a number in Roman numerals; partner B reads it back. Swap.",
    wedo_watch=["<b>Agrees with Tiny (IC):</b> “Partition 99: 90 and 9.”", "<b>Writes CCXXXIIX for 238:</b> “8 is VIII: 5 + 3.”"],
    stuck="Give the key and a part-whole: hundreds, tens, ones. Write each part on its own card, then join.",
    indep="Check every student's first ★ problem within 2 minutes. Keys on the tables.",
    skip="Protect: reading and writing hundreds and tens (★). Leave the word problem and Explain until the rules are secure.",
    exits=["CMLXXIV. Shows: partitions and uses both rules.", "400 and 600. Shows: order matters."],
    show="Display CD and DC side by side. “Which is 400 and which is 600? How do you know?” (C before D subtracts; C after D adds.)",
    stems="“C is before D, so I subtract: 400.” “C is after D, so I add: 600.” “974 is 900, 70 and 4.”",
    support="A symbol key card, part-whole mats, a place value chart, number cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: Roman numerals, symbol, partition.",
                      point="Each symbol has a value; the order tells us to add or subtract, so CD and DC use the same symbols but are different numbers.",
                      ell="Point to each symbol on the key; students say its value. Gesture “before” and “after” with 2 hands.",
                      student="“C is before D, so I subtract.” Rehearse: choral, partner, on your own.",
                      tier2="Use symbol cards: place C before or after D and say the number.",
                      watch="Students who always add. Response: “Is the smaller symbol before or after?”")

attach(L, {
    "prereq": [
        N("In this problem we read a Roman numeral.", "X = 10, V = 5: 10 + 5 = 15.", ["X is 10.", "V is 5.", "Add: 15."], "Frame: “XV = ___.”", "Clock face.",
          "Circling 51. Response: “X is first: 10.”", stuck="Gate: if I to XII is not secure, review with a clock face.", tools=[RT]),
        N("In this problem we partition 346.", "300 + 40 + 6.", ["Hundreds, tens, ones."], "Frame: “346 = ___ + ___ + ___.”", "Place value chart.",
          "Writing 3 + 4 + 6. Response: “3 hundreds is 300.”", tools=[PW_T(346, [300, 40, 6])]),
        N("In this problem we read IX.", "I is before X, so subtract: 10 − 1 = 9.", ["I before X.", "10 − 1 = 9."], "Frame: “I is before X, so ___.”", "Clock face.",
          "Circling 11. Response: “Before means subtract.”", tools=[RT]),
    ],
    "ido": [
        N("In this problem the order changes the number.", "DC: 500 then 100, add: 600. CD: 100 before 500, subtract: 400. Same symbols, different order.",
          ["DC: C after D: 500 + 100.", "CD: C before D: 500 − 100."], "Gesture before / after. Frame: “C is ___ D, so I ___.”", "Symbol cards D and C.",
          "Reading CD as 600. Response: “C is before D.”", say="“Is the smaller symbol before or after?”", tools=[RT]),
        N("In this problem we partition 974.", "974 = 900 + 70 + 4; each part has its own Roman numeral; we join them in order.",
          ["900 = CM.", "70 = LXX.", "4 = IV.", "974 = CMLXXIV."], "Frame: “974 is 900, 70 and 4.”", "Part-whole and the key.",
          "Writing DCCCC for 900. Response: “Never 4 of the same.”", student="“I partition first.”", tools=[PW_T(974, [900, 70, 4])]),
    ],
    "wedo": [
        N("In this problem we read 2 numerals.", "CCL = 100 + 100 + 50 = 250; XC = 100 − 10 = 90.", ["CCL: add.", "XC: X before C: subtract."],
          "Partners say “before” or “after”.", "Key card.", "Reading XC as 110. Response: “X is before C.”", tools=[RT]),
        N("In this problem we write 238.", "200 = CC, 30 = XXX, 8 = VIII: CCXXXVIII.", ["Partition.", "Write each part.", "Join."],
          "Frame: “238 is 200, 30 and 8.”", "Part-whole.", "Writing IIX for 8. Response: “8 is 5 + 3.”", tools=[PW_T(238, [200, 30, 8])]),
        N("In this problem we check Tiny.", "Partition 99 = 90 + 9 = XC + IX = XCIX. IC is not allowed: I only goes before V and X.",
          ["90 = XC.", "9 = IX.", "99 = XCIX. Circle False."], "Frame: “I disagree because ___.”", "Part-whole.", "Agreeing. Response: “Partition 99 first.”",
          tools=[PW_T(99, [90, 9])]),
    ],
    "youdo": [
        N("In this problem we read 2 numerals.", "XL = 40; LX = 60.", ["XL: subtract.", "LX: add."], "Frame: “X is ___ L.”", "Key card.",
          "Writing 60 for XL. Response: “X is before L.”", tell="“Before: subtract. After: add.”", tools=[RT]),
        N("In this problem we write hundreds.", "300 = CCC; 500 = D.", ["C is 100.", "D is 500."], "Frame: “300 is ___.”", "Key card.",
          "Writing CCCCC for 500. Response: “Use D.”", tell="“Use the key.”", tools=[RT]),
        N("In this problem we read 2 numerals.", "DCC = 700; CM = 900.", ["DCC: add.", "CM: subtract."], "Frame: “C is ___ M.”", "Key card.",
          "Writing 1,100 for CM. Response: “C is before M.”", tell="“Look at the order.”", tools=[RT]),
        N("In this problem we choose 444.", "400 = CD, 40 = XL, 4 = IV: CDXLIV.", ["Partition 444.", "Write each part.", "Circle b)."],
          "Frame: “444 is 400, 40 and 4.”", "Part-whole.", "Circling CCCCXXXXIIII. Response: “Never 4 of the same.”", tell="“Partition first.”",
          tools=[PW_T(444, [400, 40, 4])]),
        N("In this problem we check 3 facts.", "CD = 400 (True); LXX = 70 (True); MC = 1,100, not 900 (False).", ["Read each one.", "Circle."],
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
        N("In this problem we write 974.", "CM + LXX + IV = CMLXXIV.", ["Partition, write, join."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing DCCCCLXXIIII. Note it.", reveals="Partitions and uses both rules."),
        N("In this problem we read CD and DC.", "400 and 600.", ["Before: subtract. After: add."], "Read the question aloud.", "Read aloud.",
          "Swapping them. Note it.", reveals="Order matters."),
    ],
})
