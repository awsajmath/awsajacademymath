"""Grade 4 · Round to 1 decimal place.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 11 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). A number with 2 decimal places rounds to the tenth it
is closer to: name the 2 tenths on each side (with a placeholder 0: 3.70 and 3.80), mark the halfway point (3.75),
see which side the number is on. The hundredths digit decides; halfway rounds up. The answer keeps 1 decimal place
(34.04 rounds to 34.0; 6.95 rounds to 7.0). Pictures are our own number lines in hundredths with a dashed halfway
mark. CCSS test item (5.NBT.A.4): round 3,086.157 to the nearest tenth. Test formats: multiple choice, "circle all
that apply", True / False with "Explain". Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, nline, pick)

NL = lambda lo, mark: {"k": "numberline", "from": lo, "to": round(lo + 0.1, 2), "step": 0.01, "decimals": 2,
                       "labels": [lo, round(lo + 0.05, 2), round(lo + 0.1, 2)], "marks": [mark]}
PVC = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}


def rl(lo, val, txt=None):
    """a number line from lo to lo + 0.1 in hundredths; the ends and halfway labeled with 2 decimal places, halfway
    dashed, a red arrow on val."""
    return nline(lo, round(lo + 0.1, 2), 0.01, label_list=[lo, round(lo + 0.05, 2), round(lo + 0.1, 2)], mid=round(lo + 0.05, 2),
                 arrows=[(val, txt or f"{val:.2f}")], w=640, fs=32, dp=2)


WARM4 = [
    calc("7 × 6 =", "42", "Multiplication facts", "fluency"),
    Wm(wq("Round 4.7 to the nearest whole number.") + big("{B}"), "5", "Round 4.7 to the nearest whole number.", "Rounding decimals", "last week"),
    calc("2,413 × 21 =", "50,673", "Multiply 4-digit by 2-digit", "last month"),
    Wm(wq("Write the decimal.") + big("7/10 = {B}"), "0.7", "7 tenths as a decimal", "Decimals", "last term"),
]

L = dict(
    id="G4_Round_to_1_decimal_place", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "decimalgrid"],
    grade="Grade 4",
    title="Round to 1 decimal place",
    ican="I can round a number to 1 decimal place (the nearest tenth).",
    ccss="5.NBT.A.4",
    wrm="WRM Year 5 · Spring Block 3 · Step 11",
    prereq=[
        dict(q=wq("Write the number at the arrow.", nline(4.1, 4.2, 0.01, label_list=[4.1, 4.2], arrows=[(4.15, "")], w=560, fs=30, dp=2)) + big("{B}"),
             a="4.15", slide="The line goes from 4.10 to 4.20 in hundredths. What number is at the arrow?"),
        dict(q=wq("Is 12.30 the same as 12.3? Circle it.") + f'<p class="frame">{pick("Yes", "No")}</p>', a="Yes",
             slide="Is 12.30 the same as 12.3?"),
        dict(q=wq("Round 4.7 to the nearest whole number.") + big("{B}"), a="5", slide="Round 4.7 to the nearest whole number."),
    ],
    intro=dict(
        vocab=[("round", "find the closest number with 1 decimal place"), ("tenth", "1 of 10 equal parts: 0.1"),
               ("halfway", "the middle: 3.75 is halfway between 3.70 and 3.80")],
        svg=rl(3.7, 3.72),
        rule="3.72 is between 3.70 and 3.80. Halfway is 3.75. 3.72 is before halfway, so it rounds to 3.7. Halfway rounds up.",
        stem="___ lies between ___ and ___. It is closer to ___, so ___ rounds to ___.",
    ),
    ido=[
        dict(prompt="Round 3.72 to 1 decimal place.", svg=rl(3.7, 3.72), work=fr("3.72 rounds to {B}"), a="3.7",
             notes="3.72 is between 3.70 and 3.80. Halfway is 3.75. 3.72 is before halfway, so 3.7."),
        dict(prompt="Round 3.48 to 1 decimal place.", svg=rl(3.4, 3.48), work=fr("3.48 rounds to {B}"), a="3.5",
             notes="3.48 is between 3.40 and 3.50. It is after halfway (3.45), so 3.5."),
        dict(prompt="Round 6.95 to 1 decimal place.", svg=rl(6.9, 6.95), work=fr("6.95 rounds to {B}"), a="7.0",
             notes="6.95 is halfway between 6.90 and 7.00. Halfway rounds up: 7.0. We keep 1 decimal place, so we write 7.0."),
    ],
    wedo=[
        dict(prompt="Round 5.63 to 1 decimal place.", svg=rl(5.6, 5.63), work=fr("5.63 rounds to {B}"), a="5.6"),
        dict(prompt="Round 3.75 to 1 decimal place.", svg=rl(3.7, 3.75), work=fr("3.75 rounds to {B}"), a="3.8"),
        dict(prompt="Tiny says: “34.04 rounds to 34 to 1 decimal place.” Circle True or False. Explain.", work=TF + fr("34.04 rounds to {B}"),
             a="False. 1 decimal place keeps a tenths digit: 34.0."),
        dict(prompt="Round 10.65 to 1 decimal place. Circle it.", work=mc(["10.6", "10.7", "11"]), a="b) 10.7 (halfway rounds up)"),
    ],
    youdo=[
        dict(stars=1, prompt="Round 2.31 to 1 decimal place.", svg=rl(2.3, 2.31), work=fr("2.31 rounds to {B}"), a="2.3"),
        dict(stars=1, prompt="Round 8.57 to 1 decimal place.", svg=rl(8.5, 8.57), work=fr("8.57 rounds to {B}"), a="8.6"),
        dict(stars=1, prompt="Round to 1 decimal place.", work=frs("4.26 rounds to {B}", "7.92 rounds to {B}"), a="4.3; 7.9"),
        dict(stars=2, prompt="Circle all the numbers that round to 2.5.", work=mc(["2.45", "2.54", "2.56", "2.49"]), a="a) 2.45, b) 2.54 and d) 2.49"),
        dict(stars=2, prompt="Round 3,086.157 to the nearest tenth.", work=big("{B}"), a="3,086.2 (5 hundredths: halfway rounds up)"),
        dict(stars=2, prompt="A bottle holds 1.68 L. Round it to 1 decimal place.", work=fr("{B} L"), a="1.7 L"),
        dict(stars=3, prompt="A number has 2 decimal places. It rounds to 4.3. Find the smallest and the largest number it can be.",
             work=frs("smallest: {B}", "largest: {B}"), a="4.25 and 4.34"),
        dict(stars=3, prompt="Max says: “9.96 rounds to 9.10.” Circle True or False. Explain.", work=TF + fr("9.96 rounds to {B}"),
             a="False. 9.96 is between 9.90 and 10.00, after halfway: 10.0."),
    ],
    exit=[
        dict(wide=True, prompt="Round 6.51 to the nearest tenth.", work=fr("6.51 rounds to {B}"), a="6.5"),
        dict(wide=True, prompt="Round 10.65 to 1 decimal place.", work=fr("10.65 rounds to {B}"), a="10.7"),
    ],
)
L["student_intro"] = "In this lesson we will round a number to 1 decimal place. We find the closest tenth."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line for box 2, the column method for box 3 and a decimal grid for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 11 · Round to 1 decimal place"
L["guide_url"] = "https://drive.google.com/file/d/14POCEbUQCeGMNWblKWy-fBJ5SXHsIw0a/view"
L["guide"] = guide(
    one="A number rounds to the tenth it is closer to on the number line: “___ lies between ___ and ___. It is closer to ___, so ___ rounds to ___.” Halfway rounds up.",
    dnm="name the 2 tenths with a placeholder 0 (3.70 and 3.80) and mark halfway (3.75). Keep 1 decimal place in the answer: 34.0, 7.0.",
    model="A number line from one tenth to the next in hundredths, halfway dashed, the number marked with an arrow.",
    avoid="Rounding to the nearest whole number by mistake; a rule with no number line.",
    strands=["multiplication facts (fluency)", "rounding decimals (last week)", "multiply 4-digit by 2-digit (last month)", "decimals (last term)"],
    checks=["The arrow is at 4.15.", "12.30 is the same as 12.3.", "4.7 rounds to 5."],
    gate="if 12.30 = 12.3 is not secure, stop. Show both on a place value chart: the 0 hundredths adds nothing.",
    vocab=[("round", "find the closest number with 1 decimal place"), ("tenth", "1 of 10 equal parts: 0.1"),
           ("halfway", "the middle: 3.75 is halfway between 3.70 and 3.80")],
    words=["“Which 2 tenths is it between? Write them with 2 decimal places.”", "“Where is halfway? Is it before or after?”",
           "“Which tenth is it closer to? How do you know?”", "“Keep 1 decimal place in your answer.”"],
    routine="Name the 2 tenths (3.70 and 3.80), mark halfway (3.75), place the number, say which it is closer to, write 1 decimal place.",
    route=["Name the 2 tenths with placeholder 0s.", "Mark halfway: …5.", "Place the number: before or after halfway?", "Say the stem.",
           "Then the rule: hundredths 0 to 4 round down, 5 to 9 round up.", "Cross a whole: 6.95 rounds to 7.0."],
    ido_watch=["<b>Rounds to a whole number:</b> “1 decimal place: the answer has 1 digit after the point.”", "<b>Unsure at 6.95:</b> “Halfway rounds up: 7.0.”"],
    talk="Partner A says the 2 tenths and halfway. Partner B says the stem.",
    wedo_watch=["<b>Agrees with Tiny (34):</b> “How many decimal places does 34 have? We need 1.”", "<b>Circles 11:</b> “That is the nearest whole number.”"],
    stuck="Give a number line strip with the 2 tenths and halfway already marked.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: 2 tenths, halfway, closer, 1 decimal place. Leave the smallest and largest problem (★★★) until rounding is secure.",
    exits=["6.51 rounds to 6.5.", "10.65 rounds to 10.7."],
    show="Show 3.75 on a line from 3.70 to 3.80. “Which tenth is it nearer? What is the rule at halfway?” 3.8.",
    stems="“___ lies between ___ and ___.” “It is closer to ___.” “___ rounds to ___.” “At halfway we round up.”",
    support="Number line strips in hundredths, a place value chart (ones, tenths, hundredths), a decimal grid.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: round, tenth and halfway.",
                      point="3.72 is 2 hundredths after 3.70 and 8 hundredths before 3.80. It is closer to 3.70, so it rounds to 3.7.",
                      ell="Point to 3.70, 3.75 and 3.80: “tenth”, “halfway”, “tenth”. Students echo.",
                      student="“3.72 lies between 3.7 and 3.8. It is closer to 3.7.” Choral, partner, alone.",
                      tier2="Count the hundredths with a finger: 2 jumps back to 3.70, 8 jumps on to 3.80.",
                      watch="Students who write 3.72 as 4. Response: “1 decimal place: 1 digit after the point.”")

attach(L, {
    "prereq": [
        N("In this problem we read a number line.", "The line goes from 4.10 to 4.20 in 10 hundredths. The arrow is on the 5th mark: 4.15.", ["Each mark is 0.01.", "Count 5 marks.", "4.15."],
          "Frame: “The arrow is at ___.”", "Count aloud: 4.11, 4.12 ...", "Writing 4.5. Response: “Each mark is 1 hundredth.”", tools=[NL(4.1, 4.15)]),
        N("In this problem we compare 12.30 and 12.3.", "12.30 has 0 hundredths, so it is the same as 12.3.", ["Look at the hundredths: 0.", "Circle Yes."],
          "Frame: “12.30 is the same as 12.3.”", "Place value chart for both.", "Circling No. Response: “What is the 0 worth?”", tools=[PVC(12.3)]),
        N("In this problem we round to a whole number.", "4.7 is after halfway (4.5): 5.", ["4 and 5.", "After halfway: 5."], "Frame: “4.7 rounds to 5.”",
          "Number line 4 to 5.", "Writing 4. Response: “Is 4.7 before or after 4.5?”"),
    ],
    "ido": [
        N("In this problem we round 3.72.", "3.72 is between 3.70 and 3.80. It is before halfway (3.75), so it rounds to 3.7.",
          ["2 tenths: 3.70 and 3.80.", "Halfway: 3.75.", "Before halfway.", "3.7."], "Frame: “3.72 lies between 3.7 and 3.8. It is closer to 3.7.”",
          "Count the hundredths from 3.70.", "Writing 4. Response: “1 decimal place: 1 digit after the point.”", say="“Which 2 tenths is it between?”",
          tools=[NL(3.7, 3.72)]),
        N("In this problem we round 3.48.", "3.48 is after halfway (3.45), so it is closer to 3.50: 3.5.", ["3.40 and 3.50.", "Halfway: 3.45.", "After: 3.5."],
          "Frame: “3.48 is closer to 3.5.”", "Count the gap: 2 hundredths to 3.50.", "Writing 3.4 (cut off). Response: “Which end is closer?”", tools=[NL(3.4, 3.48)]),
        N("In this problem we round across a whole number.", "6.95 is halfway between 6.90 and 7.00. Halfway rounds up: 7.0. We write 7.0 to keep 1 decimal place.",
          ["6.90 and 7.00.", "Halfway rounds up.", "7.0."], "Frame: “6.95 rounds to 7.0.”", "Point to 7.00 at the end of the line.",
          "Writing 6.10. Response: “What comes after 6.9?”", tools=[NL(6.9, 6.95)]),
    ],
    "wedo": [
        N("In this problem we round 5.63.", "5.63 is before halfway (5.65): 5.6.", ["5.60 and 5.70.", "Before halfway.", "5.6."], "Frame: “5.63 rounds to 5.6.”",
          "Count the hundredths.", "Writing 6. Response: “1 decimal place.”", tools=[NL(5.6, 5.63)]),
        N("In this problem we round a halfway number.", "3.75 is exactly halfway: round up to 3.8.", ["3.70 and 3.80.", "Halfway.", "Round up: 3.8."],
          "Frame: “At halfway we round up.”", "Point to the dashed mark.", "Writing 3.7. Response: “What do we do at halfway?”", tools=[NL(3.7, 3.75)]),
        N("In this problem we test Tiny's answer.", "34.04 is between 34.00 and 34.10, closer to 34.0. To 1 decimal place we write 34.0, not 34.",
          ["34.00 and 34.10.", "Closer to 34.0.", "Circle False."], "Frame: “1 decimal place means ___.”", "Place value chart: show the tenths column.",
          "Circling True. Response: “How many digits after the point?”", tools=[PVC(34.04)]),
        N("In this problem we choose the rounded number.", "10.65 is halfway between 10.60 and 10.70: round up to 10.7.", ["10.60 and 10.70.", "Halfway.", "Circle b)."],
          "Frame: “10.65 rounds to 10.7.”", "Number line 10.60 to 10.70.", "Circling 11. Response: “That is a whole number. We want 1 decimal place.”",
          tools=[NL(10.6, 10.65)]),
    ],
    "youdo": [
        N("In this problem we round 2.31.", "2.31 is before halfway (2.35): 2.3.", ["2.30 and 2.40.", "Before halfway.", "2.3."], "Frame: “2.31 rounds to ___.”",
          "Count the hundredths.", "Writing 2. Response: “1 decimal place.”", tell="“Find halfway first.”", tools=[NL(2.3, 2.31)]),
        N("In this problem we round 8.57.", "8.57 is after halfway (8.55): 8.6.", ["8.50 and 8.60.", "After halfway.", "8.6."], "Frame: “8.57 rounds to ___.”",
          "Count the hundredths.", "Writing 8.5. Response: “Which end is closer?”", tell="“Which tenth is closer?”", tools=[NL(8.5, 8.57)]),
        N("In this problem we round 2 numbers.", "4.26: 6 hundredths, after halfway: 4.3. 7.92: 2 hundredths, before halfway: 7.9.", ["4.26 to 4.3.", "7.92 to 7.9."],
          "Frame: “___ rounds to ___.”", "Sketch a number line for each.", "Writing 4.2. Response: “Look at the hundredths: 6.”", tell="“Look at the hundredths digit.”"),
        N("In this problem we circle all that round to 2.5.", "2.45 is halfway: up to 2.5. 2.54 and 2.49 are closer to 2.5. 2.56 rounds to 2.6.",
          ["Test each number.", "Find its 2 tenths and halfway.", "Circle 2.45, 2.54 and 2.49."], "Frame: “___ rounds to 2.5.”",
          "Number line 2.40 to 2.60.", "Leaving out 2.45. Response: “Halfway rounds up.”", tell="“Test every number.”",
          tools=[{"k": "numberline", "from": 2.4, "to": 2.6, "step": 0.01, "decimals": 2, "labels": [2.4, 2.45, 2.5, 2.55, 2.6]}]),
        N("In this problem we round a big decimal.", "3,086.157 is between 3,086.1 and 3,086.2. The hundredths digit is 5: round up to 3,086.2.",
          ["3,086.10 and 3,086.20.", "Hundredths digit: 5.", "3,086.2."], "Frame: “3,086.157 rounds to ___.”", "Place value chart: find the hundredths.",
          "Writing 3,086. Response: “Nearest tenth keeps 1 decimal place.”", tell="“Look at the hundredths digit.”", tools=[PVC(3086.157)]),
        N("In this problem we round a capacity.", "1.68 L is after halfway (1.65): 1.7 L.", ["1.60 and 1.70.", "After halfway.", "1.7 L."], "Frame: “1.68 L is about ___ L.”",
          "Number line 1.60 to 1.70.", "Writing 2 L. Response: “1 decimal place.”", tell="“Keep 1 decimal place.”", tools=[NL(1.6, 1.68)]),
        N("In this problem we find the smallest and largest.", "From 4.25 (halfway, rounds up) to 4.34 round to 4.3. 4.35 would round to 4.4.",
          ["Halfway below 4.3: 4.25.", "Largest before 4.35: 4.34."], "Frame: “The smallest is ___. The largest is ___.”", "Number line 4.20 to 4.40.",
          "Writing 4.35. Response: “4.35 rounds up to 4.4.”", tell="“Use both halfway points.”",
          tools=[{"k": "numberline", "from": 4.2, "to": 4.4, "step": 0.01, "decimals": 2, "labels": [4.2, 4.25, 4.3, 4.35, 4.4]}], reveals="Reasons with halfway points."),
        N("In this problem we test Max's answer.", "9.96 is between 9.90 and 10.00, after halfway (9.95): 10.0. 9.10 is smaller than 9.96.",
          ["9.90 and 10.00.", "After halfway.", "10.0. Circle False."], "Frame: “Max is wrong because ___.”", "Number line 9.90 to 10.00.",
          "Circling True. Response: “What comes after 9.9?”", tell="“What comes after 9.9?”", tools=[NL(9.9, 9.96)]),
    ],
    "exit": [
        N("In this problem we round 6.51.", "6.51 is before halfway (6.55): 6.5.", ["6.50 and 6.60.", "6.5."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 7. Note it.", reveals="Rounds to the nearest tenth."),
        N("In this problem we round a halfway number.", "10.65 is halfway: round up to 10.7.", ["Halfway rounds up.", "10.7."], "Read the question aloud.",
          "Read aloud.", "Writing 10.6. Note it.", reveals="Applies the halfway rule."),
    ],
})
