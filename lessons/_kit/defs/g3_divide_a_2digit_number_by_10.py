"""G3 · Divide a 2-digit number by 10. Support block lesson (G4 W10, G5 W07).
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 6 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb21.py, defs/_yb08.py): a Tens | Ones |
Tenths chart with arrows that move every digit one place to the right, and a part-whole model that divides each part
by 10 (Dhiyab's method). Never "move the decimal point": the digits move, the point stays.
CCSS test formats: true or false, circle all that apply, explain why."""
from lessons import BOX, choices, coins_svg, yes_no  # noqa: F401
import svg
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb08 import pwd
from defs._yb21 import pvd, digits, says, row, tf

C3 = ["T", "O", "Tth"]
PV = lambda n: {"k": "pvchart", "cols": ["T", "O", "t"], "digits": n}
NL = lambda a, b, *m: {"k": "numberline", "from": a, "to": b, "step": 0.1, "labels": "ends", "decimals": 1, "marks": list(m)}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}


def chart(n, show=False, cw=96, rh=64, fs=40):
    """n on a T | O | Tth chart, the row under it (n ÷ 10) blank or filled, arrows one place right."""
    ans = digits(C3, f"{n / 10:g}") if show else {"O": None, "Tth": None}
    return pvd(C3, [digits(C3, str(n)), ans], shift=(1, "right"), labels={1: "÷ 10"}, cw=cw, rh=rh, fs=fs)


L = dict(
    id="G3_Divide_a_2digit_number_by_10", warm_h=30, check_h=48,
    tools=["pvchart", "partwhole", "numberline", "decimalgrid"],
    grade="Grade 3",
    title="Divide a 2-digit number by 10",
    ican="I can divide a 2-digit number by 10: every digit moves one place to the right.",
    ccss="4.NF.C.6, 5.NBT.A.2",
    wrm="WRM Year 4 · Spring Block 4 · Step 6",
    student_intro="In this lesson we will divide a 2-digit number by 10. Every digit moves one place to the right.",
    warm4=[
        W(big("6 × 4 ="), "24", "6 × 4 = ___", "Multiply", "fluency", calc=True),
        W(f'Write 7 tenths as a decimal.{fr(BOX)}', "0.7", "Write 7 tenths as a decimal.", "Decimals", "last week"),
        W(f'Circle the greater number.{choices(["3,405", "3,450"])}', "3,450", "Circle the greater number: 3,405 or 3,450",
          "Place value", "last month"),
        W(f'Find the total.{vis(coins_svg([10, 10, 10, 5], grade="Grade 3"))}{fr(BOX + " dh")}', "35 dh",
          "Find the total: 10 dh, 10 dh, 10 dh and 5 dh.", "Money", "last term"),
    ],
    prereq=[
        dict(q=fr(f"40 ÷ 10 = {BOX}"), a="4", slide="40 ÷ 10 = ___", calc=False),
        dict(q=f'Complete the part-whole model.{vis(svg.part_whole(37, [30, None], r=34))}', a="7", slide="37 = 30 + ___"),
        dict(q=f'How many tenths make 1 one?{fr(BOX + " tenths")}', a="10", slide="1 one = ___ tenths"),
    ],
    intro=dict(
        vocab=[("divide by 10", "make a number 10 times smaller"), ("tenth", "1 of 10 equal parts of 1: 0.1"),
               ("decimal point", "the dot between the ones and the tenths")],
        svg=chart(32, show=True),
        rule="To divide by 10, every digit moves one place to the right. Tens become ones. Ones become tenths. The decimal point stays.",
        stem="___ ÷ 10 = ___. The ___ ones move to the tenths.",
    ),
    ido=[
        dict(prompt="Find 4 ÷ 10.", svg=pvd(C3, [{"O": "4"}, {"O": None, "Tth": None}], shift=(1, "right"), labels={1: "÷ 10"}, cw=96, rh=64),
             work=fr(f'4 ÷ 10 = {BOX}'), a="0.4",
             notes="SAY: 'Dividing by 10 makes the number 10 times smaller.' Move the 4 ones one place right: 4 tenths. 'There are no ones now: write 0 in the ones.' 4 ÷ 10 = 0.4."),
        dict(prompt="Find 32 ÷ 10.", svg=chart(32), work=fr(f'32 ÷ 10 = {BOX}'), a="3.2",
             notes="SAY: 'Every digit moves one place to the right.' 3 tens become 3 ones. 2 ones become 2 tenths. 'The decimal point does not move.' Read 3.2: 3 and 2 tenths."),
        dict(prompt="Dhiyab finds 43 ÷ 10. He splits 43 into 40 and 3. Complete.", svg=pwd(43, [40, 3], 10),
             a="40 ÷ 10 = 4 and 3 ÷ 10 = 0.3. 4 + 0.3 = 4.3",
             notes="SAY: 'Dhiyab divides each part by 10.' 40 ÷ 10 = 4. 3 ÷ 10 = 0.3. 'Put them together: 4 and 3 tenths, 4.3.' Check on the chart: the same."),
    ],
    wedo=[
        dict(prompt="Find 35 ÷ 10.", svg=chart(35), work=fr(f'35 ÷ 10 = {BOX}'), a="3.5",
             notes="Partners: A moves the 3 (tens to ones), B moves the 5 (ones to tenths). Both say: '35 divided by 10 is 3.5.'"),
        dict(prompt="Reem says, “You cannot divide 13 by 10. 13 is not a multiple of 10.” Do you agree?",
             svg=chart(13, cw=88, rh=58), work=choices(["Agree", "Disagree"]) + fr(f'13 ÷ 10 = {BOX}'), a="Disagree. 13 ÷ 10 = 1.3",
             notes="ASK: 'Can the digits move?' Yes. 1 ten becomes 1 one, 3 ones become 3 tenths. SAY: 'We can divide any number by 10. The answer can be a decimal.'"),
        dict(prompt="Find 56 ÷ 10. Divide each part by 10.", svg=pwd(56, [50, 6], 10), a="5 + 0.6 = 5.6",
             notes="ASK: 'What is 50 ÷ 10?' (5.) 'What is 6 ÷ 10?' (0.6.) Partners put them together: 5.6."),
        dict(prompt="Ebtisam says 37 ÷ 10 = 370. Is Ebtisam right?", svg=row(says("Ebtisam", "37 ÷ 10 = 370", w=260), chart(37, cw=80, rh=56), gap=24),
             work=choices(["Yes", "No"]) + fr(f'37 ÷ 10 = {BOX}'), a="No. Ebtisam moved the digits left (that is × 10). 37 ÷ 10 = 3.7",
             notes="ASK: 'Is 370 smaller than 37?' (No.) SAY: 'Dividing makes it smaller. The digits move right.' 3.7."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", work=fr(f'80 ÷ 10 = {BOX}') + fr(f'8 ÷ 10 = {BOX}'), a="8 and 0.8", calc=False),
        dict(stars=1, prompt="Find 24 ÷ 10.", svg=chart(24), work=fr(f'24 ÷ 10 = {BOX}'), a="2.4"),
        dict(stars=1, prompt="Find 71 ÷ 10. Divide each part by 10.", svg=pwd(71, [70, 1], 10), a="7 + 0.1 = 7.1"),
        dict(stars=2, prompt="Complete.", work=fr(f'37 ÷ 10 = {BOX}') + fr(f'48 ÷ 10 = {BOX}') + fr(f'99 ÷ 10 = {BOX}'), a="3.7, 4.8 and 9.9", calc=False),
        dict(stars=2, wide=True, prompt="Find the missing numbers.", work=fr(f'{BOX} ÷ 10 = 6.3') + fr(f'{BOX} = 29 ÷ 10'), a="63 and 2.9", calc=False),
        dict(stars=2, prompt="True or false?", work=big("11 ÷ 10 = 1.1") + tf(), a="True: 1 ten becomes 1 one, 1 one becomes 1 tenth"),
        dict(stars=3, prompt="Circle all that equal 4.5.", work=choices(["45 ÷ 10", "54 ÷ 10", "4 + 0.5", "4.05"]), a="45 ÷ 10 and 4 + 0.5"),
        dict(stars=3, multistep=False, prompt="A ribbon is 68 cm long. It is cut into 10 equal pieces. How long is each piece?",
             work=fr(f'68 ÷ 10 = {BOX} cm'), a="6.8 cm"),
    ],
    exit=[
        dict(wide=True, prompt="Find 52 ÷ 10.", svg=chart(52), work=fr(f'52 ÷ 10 = {BOX}'), a="5.2"),
        dict(wide=True, prompt="Complete. Then explain where the 7 goes.", work=fr(f'47 ÷ 10 = {BOX}') + '<div class="wline"></div>',
             a="4.7: the 7 ones move one place right and become 7 tenths"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 6 · Divide a 2-digit number by 10"
L["guide_url"] = "https://drive.google.com/file/d/1GqlgBs7YJAr1GbnDwjoawsH3x1dkaF6d/view"
L["guide"] = guide(
    one="Dividing a 2-digit number by 10 makes it 10 times smaller, so every digit moves one place to the right (tens to ones, ones to tenths): “When dividing by 10, the digits move one place to the right.”",
    dnm="any number can be divided by 10, not only multiples of 10: 13 ÷ 10 = 1.3. The digits move; the decimal point stays. Never “move the decimal point” or “take off a zero”.",
    model="A Tens | Ones | Tenths chart with arrows one place right; a part-whole model that divides each part by 10 (32 = 30 + 2, 3 + 0.2).",
    avoid="Dividing by 100 (later). “Move the decimal point”.",
    strands=["multiply", "decimals", "place value", "money"],
    checks=["40 ÷ 10 = 4.", "37 = 30 + 7.", "10 tenths = 1 one."],
    gate="if 10 tenths = 1 one is not secure, the ones cannot become tenths. Run the instructional assistant pre-teach: exchange 1 one counter for 10 tenth counters.",
    vocab=[("divide by 10", "make 10 times smaller"), ("tenth", "1 of 10 equal parts: 0.1"), ("decimal point", "the dot between ones and tenths")],
    words=["“Dividing by 10 makes it 10 times smaller.”", "“Every digit moves one place to the right.”",
           "“The ones become tenths.”", "“The decimal point stays.”"],
    routine="Write it on the chart, move every digit one place right, write 0 in an empty ones place, read the decimal.",
    route=["4 ÷ 10 = 0.4: ones become tenths, 0 in the ones.", "32 ÷ 10 = 3.2: every digit moves.", "Dhiyab: 43 = 40 + 3, 4 + 0.3 = 4.3."],
    ido_watch=["<b>Moves left (370):</b> “Dividing makes it smaller: right.”", "<b>Writes .4 or 4:</b> “No ones: write 0 in the ones.”"],
    talk="Partner A moves the tens digit, partner B the ones digit; both read the answer as “3 and 5 tenths”.",
    wedo_watch=["<b>Reem's idea (only multiples of 10):</b> “Can the digits move? Then we can divide.”",
                "<b>Ebtisam's 370:</b> “Is 370 smaller than 37?”"],
    stuck="Use place value counters: slide each counter one column right and exchange 1 one for 10 tenths.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts (T, O, Tth) and counters on the tables.",
    skip="Protect: every digit one place right on the chart. Leave the ★★★ problems until 3 charts are correct.",
    exits=["52 ÷ 10 = 5.2. Shows: moves every digit one place right.", "47 ÷ 10 = 4.7, and the 7 ones become 7 tenths. Shows: explains the move."],
    show="“Ali says 60 ÷ 10 = 0.6. Is Ali right?” (No: 6 tens become 6 ones, so 6.)",
    stems="“___ ÷ 10 = ___.” “The ___ moves to the ___.” “The ones become tenths.”",
    support="Place value counters (10, 1, 0.1), a T | O | Tth chart, a number line 0 to 10 in tenths.")
L["warm_guide"] = warm_guide(["multiply", "decimals", "place value", "money"],
                             "Read the boxes aloud. Have a multiplication chart, a tenths number line and play coins (0.10, 0.05).")
L["learn_guide"] = gd(intro="In this lesson we will divide a 2-digit number by 10.",
                      point="Each place is 10 times the place on its right, so dividing by 10 moves every digit one place right: 3 tens become 3 ones.",
                      ell="Pre-teach 3 words: divide by 10, tenth, decimal point. Gesture: sweep a hand to the right for ÷ 10.",
                      student="“___ ÷ 10 = ___. The ___ ones move to the tenths.” Rehearse: choral, partner, alone.",
                      tier2="Place value counters on a T | O | Tth chart: slide each counter one column right.")

finish(L, {
    "prereq": [
        N("In this problem we divide 40 by 10.", "40 is 4 tens. Dividing by 10 moves the 4 to the ones: 4.",
          ["Say 40 as 4 tens.", "4 tens ÷ 10 = 4 ones.", "Write 4."], "Frame: “40 divided by 10 is ___.”", "Use 4 ten rods: 4 groups of 10.",
          "Writing 400. Response: “Dividing makes it smaller.”", tools=[PV(40)]),
        N("In this problem we break apart 37 into tens and ones.", "37 is 3 tens and 7 ones: 30 + 7.",
          ["The whole is 37.", "One part is 30.", "The other part is 7."], "Frame: “37 is 30 and ___.”", "Build 37 with 3 rods and 7 cubes.",
          "Writing 3. Response: “30 is the tens part. What is left?”", tools=[PW(37, [30, "?"])]),
        N("In this problem we find how many tenths make 1 one.", "1 one split into 10 equal parts: each part is 1 tenth, so 10 tenths = 1.",
          ["Show 1 whole bar.", "Split it into 10 equal parts.", "Count them: 10 tenths."], "Chorus: “10 tenths make 1 one.”",
          "Shade a 10-part bar.", "Writing 1. Response: “Count the parts.”",
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach.", tools=[{"k": "decimalgrid", "grid": 10, "shaded": 10}]),
    ],
    "ido": [
        N("In this problem we find 4 ÷ 10.", "4 ones become 4 tenths. The ones place is empty, so we write 0: 0.4.",
          ["Write 4 in the ones.", "Move it one place right: tenths.", "Write 0 in the ones.", "Read 0.4."],
          "Gesture: sweep right. Frame: “4 ones become 4 ___.”", "Swap each one counter for 10 tenths and share into 10.",
          "Writing .4 or 40. Response: “No ones: write 0. Dividing makes it smaller.”", tools=[PV(4), NL(0, 1, 0.4)],
          say="“Every digit moves one place to the right.”", student="“4 ÷ 10 = 0.4.”"),
        N("In this problem we find 32 ÷ 10 on the chart.", "Every digit moves one place right: 3 tens become 3 ones, 2 ones become 2 tenths.",
          ["Point to the 3: tens.", "Move it to the ones.", "Move the 2 to the tenths.", "Read 3.2."],
          "Frame: “The ___ moves to the ___.”", "Slide counters on a real chart.", "Writing 3.02 or 32.0. Response: “Did every digit move one place?”",
          tools=[PV(32), NL(3, 4, 3.2)], student="“32 ÷ 10 = 3.2.”"),
        N("In this problem we use Dhiyab's part-whole method for 43 ÷ 10.", "Split into tens and ones; divide each part by 10; put the parts together: 4 + 0.3 = 4.3.",
          ["43 = 40 + 3.", "40 ÷ 10 = 4.", "3 ÷ 10 = 0.3.", "4 + 0.3 = 4.3."], "Frame: “40 ÷ 10 is ___. 3 ÷ 10 is ___.”",
          "Do the chart first, then the part-whole model.", "Writing 4.03. Response: “3 ÷ 10 is 3 tenths: 0.3.”", tools=[PW(43, [40, 3]), PV(43)]),
    ],
    "wedo": [
        N("In this problem we find 35 ÷ 10.", "3 tens become 3 ones; 5 ones become 5 tenths: 3.5.",
          ["Move the 3 to the ones.", "Move the 5 to the tenths.", "Read 3.5."], "Partners say the stem together.", "Counters on a chart.",
          "Writing 350. Response: “Dividing makes it smaller.”", tools=[PV(35)]),
        N("In this problem we check Reem: can we divide 13 by 10?", "Yes. Any number can be divided by 10: the digits move. 13 ÷ 10 = 1.3.",
          ["Write 13 on the chart.", "Move every digit one place right.", "Read 1.3.", "Circle Disagree."], "Frame: “I disagree because ___.”",
          "Slide real counters.", "Agreeing with Reem. Response: “Can the digits move? Try it.”", tools=[PV(13), NL(1, 2, 1.3)]),
        N("In this problem we divide 56 by 10 with a part-whole model.", "56 = 50 + 6. 50 ÷ 10 = 5 and 6 ÷ 10 = 0.6: 5.6.",
          ["50 ÷ 10 = 5.", "6 ÷ 10 = 0.6.", "5 + 0.6 = 5.6."], "Frame: “50 ÷ 10 is ___.”", "Chart first.",
          "Writing 5.06. Response: “6 ÷ 10 is 6 tenths.”", tools=[PW(56, [50, 6])]),
        N("In this problem we check Ebtisam: 37 ÷ 10 = 370.", "Ebtisam moved the digits left: that makes it 10 times greater. Dividing moves them right: 3.7.",
          ["Is 370 smaller than 37? No.", "Move the digits right.", "3.7.", "Circle No."], "Frame: “Ebtisam is not right because ___.”",
          "Compare 37 and 370 on base 10.", "Agreeing with Ebtisam. Response: “Divide: bigger or smaller?”", tools=[PV(37)]),
    ],
    "youdo": [
        N("In this problem we divide 80 and 8 by 10.", "8 tens ÷ 10 = 8 ones; 8 ones ÷ 10 = 8 tenths.",
          ["80 ÷ 10: 8 tens become 8 ones: 8.", "8 ÷ 10: 8 ones become 8 tenths: 0.8."], "Frame: “___ ÷ 10 = ___.”", "Chart and counters.",
          "Writing 0.8 for both. Response: “What place is the 8 in?”", tell="“Look at the place of the 8 first.”", tools=[PV(80), PV(8)]),
        N("In this problem we find 24 ÷ 10 on the chart.", "2 tens become 2 ones; 4 ones become 4 tenths: 2.4.",
          ["Move the 2 to the ones.", "Move the 4 to the tenths.", "Write 2.4."], "Frame: “The 4 moves to the ___.”", "Slide counters.",
          "Writing 240. Response: “Which way do the digits move?”", tell="“Follow the arrows.”", tools=[PV(24)]),
        N("In this problem we divide 71 by 10 with a part-whole model.", "71 = 70 + 1. 7 + 0.1 = 7.1.",
          ["70 ÷ 10 = 7.", "1 ÷ 10 = 0.1.", "7 + 0.1 = 7.1."], "Frame: “1 ÷ 10 is ___.”", "Chart first.",
          "Writing 7.01. Response: “1 ÷ 10 is 1 tenth.”", tell="“Divide each part. Then put them together.”", tools=[PW(71, [70, 1])]),
        N("In this problem we divide 3 numbers by 10.", "Every digit moves one place right each time.",
          ["37 ÷ 10 = 3.7.", "48 ÷ 10 = 4.8.", "99 ÷ 10 = 9.9."], "Frame: “___ ÷ 10 = ___.”", "Use the chart for each.",
          "Writing 9.09. Response: “Each digit moves one place.”", tell="“Tens become ones. Ones become tenths.”", tools=[PV(37), PV(48), PV(99)]),
        N("In this problem we find the missing numbers.", "Use the inverse: × 10 moves the digits back left. 6.3 × 10 = 63.",
          ["? ÷ 10 = 6.3: 6.3 × 10 = 63.", "29 ÷ 10 = 2.9."], "Frame: “___ ÷ 10 = 6.3.”", "Put 6.3 on the chart; move the digits left.",
          "Writing 0.63. Response: “Which number is 10 times greater than 6.3?”", tell="“Look out: the box is on the left.”", tools=[PV(6.3), PV(29)]),
        N("In this problem we decide true or false: 11 ÷ 10 = 1.1.", "1 ten becomes 1 one; 1 one becomes 1 tenth: 1.1. True.",
          ["Move each digit one place right.", "1.1.", "Circle True."], "Frame: “It is true because ___.”", "Slide counters.",
          "Circling False (not a multiple of 10). Response: “Can the digits move?”", tell="“Work it out first.”", tools=[PV(11)]),
        N("In this problem we circle all that equal 4.5.", "45 ÷ 10 = 4.5 and 4 + 0.5 = 4.5. 54 ÷ 10 = 5.4 and 4.05 is 4 and 5 hundredths.",
          ["45 ÷ 10 = 4.5: yes.", "54 ÷ 10 = 5.4: no.", "4 + 0.5 = 4.5: yes.", "4.05: no."], "Frame: “___ equals 4.5.”",
          "Check each card on the chart.", "Circling 4.05. Response: “Is the 5 in the tenths?”", tell="“More than one is right.”",
          tools=[PV(45), PV(4.5)], reveals="Connects ÷ 10 with decimal place value."),
        N("In this problem we cut a 68 cm ribbon into 10 equal pieces.", "Cut into 10 equal pieces means ÷ 10: 6.8 cm.",
          ["10 equal pieces: divide by 10.", "68 ÷ 10 = 6.8.", "Write 6.8 cm."], "Teach “equal pieces” with a paper strip.",
          "Fold a strip into 10.", "Writing 680 cm. Response: “Is a piece longer than the ribbon?”", tell="“Each piece is shorter.”",
          tools=[PV(68), NL(6, 7, 6.8)], reveals="Uses ÷ 10 in a measure context."),
    ],
    "exit": [
        N("In this problem we find 52 ÷ 10.", "5 tens become 5 ones; 2 ones become 2 tenths: 5.2.",
          ["Move every digit one place right.", "Write 5.2."], "Read the prompt aloud once.", "Chart allowed. No other help: this is the check.",
          "Writing 520 or 5.02. Note who moves left or skips a place.", tools=[PV(52)], reveals="Divides by 10 on the chart."),
        N("In this problem we divide 47 by 10 and explain.", "4.7: the 7 ones move one place right and become 7 tenths.",
          ["47 ÷ 10 = 4.7.", "Write where the 7 goes: the tenths."], "Frame: “The 7 moves to the ___.”",
          "Accept the frame and one short reason.", "Saying the point moves. Note it: reteach “the digits move, the point stays”.",
          tools=[PV(47)], reveals="Explains the place value move."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, PV, DG, NL, MON, CMP, PW  # noqa: E402

C = ["T", "O", "t"]


def d10(n, extra=None):
    """support card: a 2-digit number divided by 10."""
    t, o = divmod(n, 10)
    q = f"{t}.{o}" if t else f"0.{o}"
    tl = [f"Divide by 10: the {t} tens become {t} ones and the {o} ones become {o} tenths." if t else f"Divide by 10: the {o} ones become {o} tenths."]
    return S([f"Build {n} with counters on a T O t chart."] + tl + [f"{n} ÷ 10 = {q}."],
             [f"Draw a part-whole model: {n} = {t * 10} + {o}." if t else f"Draw a bar of 10 parts. Shade {o}.", f"Divide each part by 10: {t} and 0.{o}. Together: {q}." if t else f"Write 0.{o}."],
             "“Divide by 10: each digit moves 1 place right.”", [PV(n, C)] + ([PW(n, [t * 10, o])] if t and o else []), extra)


done(L, warm=[
    wmul(6, 4),
    W("In this box we write 7 tenths as a decimal.", ["Tenths are the first place after the decimal point.", "0 ones, 7 tenths.", "0.7."],
      "7 tenths is 0.7.", "Frame: “7 tenths is 0.___.”", "Shade 7 of 10 parts on a tenths strip.",
      "Writing 7.0 or 0.07. Response: “0 ones. 7 tenths. 1 place after the point.”", [DG(7, grid=10)],
      S(["Fold a strip into 10 equal parts. Shade 7.", "Each part is 1 tenth: 7 tenths."], ["Draw an O t chart: 0 ones, 7 tenths.", "Read: 0.7."], "“7 tenths is 0.7.”", [DG(7, grid=10), PV(0.7, ["O", "t"])])),
    W("In this box we find the greater number: 3,405 or 3,450.", ["Thousands: 3 and 3. Hundreds: 4 and 4.", "Tens: 0 and 5.", "3,450 is greater."],
      "Compare from the biggest place. The first different digit decides.", "Frame: “3,450 is greater than 3,405.”", "Write both in a Th H T O chart, one under the other.",
      "Circling 3,405 because 5 ones. Response: “Start on the left. Which column is different first?”", [CMP(3405, 3450)],
      S(["Build both numbers with place value counters.", "The tens are different: 0 tens and 5 tens."], ["Write both in a chart. Ring the first different column.", "5 tens > 0 tens."],
        "“Start with the biggest place.”", [PV(3405), PV(3450)])),
    W("In this box we find the total of 10 dh, 10 dh, 10 dh and 5 dh.", ["Count the 10s: 10, 20, 30.", "Count on 5: 35.", "35 dh."],
      "Count on from the biggest coin.", "Frame: “The total is ___ dh.”", "Give play coins: 3 of 10 dh and 1 of 5 dh.",
      "Writing 4 (counts the coins). Response: “Read the number on each coin. Count on.”", [MON([], [10, 10, 10, 5])],
      S(["Lay the coins in a row, biggest first.", "Count on: 10, 20, 30, 35."], ["Draw 4 circles: 10, 10, 10, 5.", "Write the running total under each."], "“Count on in 10s, then add 5.”", [MON([], [10, 10, 10, 5])])),
], sup={
    "prereq": [
        S(["Build 40 with 4 ten rods.", "Swap each rod for 10 ones. Share into 10 groups: 4 each."], ["Draw a T O chart. Move the 4 one place right.", "40 ÷ 10 = 4."], "“40 ÷ 10 = 4.”", [PV(40, C)]),
        S(["Build 37 with 3 ten rods and 7 cubes.", "Take away the 3 tens (30). 7 cubes are left."], ["Draw a part-whole model: 37 = 30 + ?.", "The ones are 7."], "“37 is 30 and 7.”", [PW(37, [30, "?"])]),
        S(["Fold a strip into 10 equal parts.", "10 tenths fill the whole strip: 1 one."], ["Draw a bar in 10 parts. Shade all 10.", "10 tenths = 1."], "“10 tenths make 1 one.”", [DG(10, grid=10)]),
    ],
    "ido": [d10(4), d10(32), d10(43, "40 ÷ 10 = 4 and 3 ÷ 10 = 0.3. 4 + 0.3 = 4.3.")],
    "wedo": [
        d10(35),
        d10(13, "Any number can be divided by 10. 13 ÷ 10 is between 1 and 2."),
        d10(56),
        d10(37, "37 × 10 = 370 moves the digits left. ÷ 10 moves them right."),
    ],
    "youdo": [
        S(["80 ÷ 10: 8 tens become 8 ones: 8.", "8 ÷ 10: 8 ones become 8 tenths: 0.8."], ["Draw the T O t chart twice.", "Move each digit 1 place right."], "“÷ 10: 1 place right.”", [PV(80, C), PV(8, C)]),
        d10(24), d10(71),
        S(["Build 37, 48 and 99 on the chart.", "Move every counter 1 place right: 3.7, 4.8, 9.9."], ["Draw the chart for each.", "Tens become ones. Ones become tenths."], "“Every digit moves 1 place right.”", [PV(37, C), PV(48, C), PV(99, C)]),
        S(["? ÷ 10 = 6.3: move 6.3 one place left: 63.", "29 ÷ 10: move 29 one place right: 2.9."], ["Draw the chart.", "× 10 undoes ÷ 10."], "“Undo ÷ 10 with × 10.”", [PV(6.3, C), PV(29, C)]),
        d10(11, "1 ten becomes 1 one. 1 one becomes 1 tenth."),
        S(["Build 45 and 4.5 on the chart.", "45 ÷ 10 = 4.5. 4 + 0.5 = 4.5."], ["Draw each card on the chart.", "Circle the cards that show 4 ones and 5 tenths."], "“4.5 is 4 ones and 5 tenths.”", [PV(45, C), PV(4.5, C)]),
        S(["Cut a 68 cm strip of paper into 10 equal pieces.", "68 ÷ 10: 6 tens become 6 ones, 8 ones become 8 tenths: 6.8 cm."], ["Draw a number line from 6 to 7 in tenths.", "Mark 6.8."],
          "“Cut into 10 equal pieces: ÷ 10.”", [PV(68, C), NL(6, 7, 0.1, labels="ends", decimals=1, marks=[6.8])]),
    ],
    "exit": [d10(52), d10(47, "The 7 ones move 1 place right and become 7 tenths.")],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [6]}, {"k": "multchart", "col": 4, "hit": [6, 4]}],
        [{"k": "decimalgrid", "shaded": 7, "grid": 10}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "compare", "a": 3405, "b": 3450, "towers": False}, {"k": "numberline", "from": 3400, "to": 3450, "step": 10, "labels": "ends", "marks": [3405, 3450]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3405}],
        [{"k": "coins", "bills": [], "coins": [10, 10, 10, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "ends", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 35, "+5"]], "label": "dh"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 40}, {"k": "pvslide", "n": 40, "op": "÷", "by": 10}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}],
        [{"k": "partwhole", "whole": 37, "parts": [30, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 37, "parts": [30, "?"]}, {"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 10}, {"k": "fractionbar", "den": 10, "shaded": 10, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 1.0, "show": "?", "answer": "1"}]}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 4}, {"k": "pvslide", "n": 4, "op": "÷", "by": 10}, {"k": "decimalgrid", "grid": 10, "shaded": 4}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 32}, {"k": "pvslide", "n": 32, "op": "÷", "by": 10}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "labels": "ends", "decimals": 1, "marks": [3.2]}],
        [{"k": "partwhole", "whole": 43, "parts": [40, 3]}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 43}, {"k": "barmodel", "mode": "partwhole", "whole": 43, "parts": [40, 3]}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 35}, {"k": "pvslide", "n": 35, "op": "÷", "by": 10}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 13}, {"k": "numberline", "from": 1, "to": 2, "step": 0.1, "labels": "ends", "decimals": 1, "marks": [1.3]}, {"k": "zoomline", "n": 1.3, "from": 1, "to": 2, "levels": 1}],
        [{"k": "partwhole", "whole": 56, "parts": [50, 6]}, {"k": "pvchart", "digits": 56, "cols": ["T", "O", "t"]}, {"k": "barmodel", "mode": "partwhole", "whole": 56, "parts": [50, 6]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 37}, {"k": "pvslide", "n": 37, "op": "÷", "by": 10}, {"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 80}, {"k": "arrowcards", "n": 80, "split": True}, {"k": "base10", "a": 80, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 24}, {"k": "pvslide", "n": 24, "op": "÷", "by": 10}, {"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}],
        [{"k": "partwhole", "whole": 71, "parts": [70, 1]}, {"k": "pvchart", "digits": 71, "cols": ["T", "O", "t"]}, {"k": "barmodel", "mode": "partwhole", "whole": 71, "parts": [70, 1]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 37}, {"k": "arrowcards", "n": 37, "split": True}, {"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 6.3}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.3, "show": "?", "answer": "6.3"}]}, {"k": "zoomline", "n": 6.3, "from": 6, "to": 7, "levels": 1}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 11}, {"k": "arrowcards", "n": 11, "split": True}, {"k": "base10", "a": 11, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 45}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.5, "show": "?", "answer": "4.5"}]}, {"k": "zoomline", "n": 4.5, "from": 4, "to": 5, "levels": 1}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 68}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "labels": "ends", "decimals": 1, "marks": [6.8]}, {"k": "zoomline", "n": 6.8, "from": 6, "to": 7, "levels": 1}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 52}, {"k": "pvslide", "n": 52, "op": "÷", "by": 10}, {"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 47}, {"k": "arrowcards", "n": 47, "split": True}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "pvchart", "digits": 0.7, "cols": ["O", "t"]}),
        ({"k": "pvchart", "digits": 3405}, {"k": "pvchart", "digits": 3405}),
        ({"k": "coins", "bills": [], "coins": [10, 10, 10, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "ends", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 35, "+5"]], "label": "dh"}),
    ],
    "prereq": [
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 40}),
        ({"k": "partwhole", "whole": 37, "parts": [30, "?"]}, {"k": "partwhole", "whole": 37, "parts": [30, "?"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 10}, {"k": "fractionbar", "den": 10, "shaded": 10, "labelParts": True}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 4, "cols": ["T", "O", "t"]}, {"k": "pvslide", "n": 4, "op": "÷", "by": 10}),
        ({"k": "pvchart", "digits": 32, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 32, "parts": [30, 2]}),
        ({"k": "pvchart", "digits": 43, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 43, "parts": [40, 3]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 35, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 35, "parts": [30, 5]}),
        ({"k": "pvchart", "digits": 13, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 13, "parts": [10, 3]}),
        ({"k": "pvchart", "digits": 56, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 56, "parts": [50, 6]}),
        ({"k": "pvchart", "digits": 37, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 37, "parts": [30, 7]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 80, "cols": ["T", "O", "t"]}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 80}),
        ({"k": "pvchart", "digits": 24, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 24, "parts": [20, 4]}),
        ({"k": "pvchart", "digits": 71, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 71, "parts": [70, 1]}),
        ({"k": "pvchart", "digits": 37, "cols": ["T", "O", "t"]}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 37}),
        ({"k": "pvchart", "digits": 6.3, "cols": ["T", "O", "t"]}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 6.3}),
        ({"k": "pvchart", "digits": 11, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 11, "parts": [10, 1]}),
        ({"k": "pvchart", "digits": 45, "cols": ["T", "O", "t"]}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 45}),
        ({"k": "pvchart", "digits": 68, "cols": ["T", "O", "t"]}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "labels": "ends", "decimals": 1, "marks": [6.8]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 52, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 52, "parts": [50, 2]}),
        ({"k": "pvchart", "digits": 47, "cols": ["T", "O", "t"]}, {"k": "partwhole", "whole": 47, "parts": [40, 7]}),
    ],
})
