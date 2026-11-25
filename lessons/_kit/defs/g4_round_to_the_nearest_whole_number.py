"""Grade 4 · Round to the nearest whole number.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 10 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). A decimal rounds to the whole number it is closer to on
the number line: find the 2 whole numbers on each side, mark the halfway point (.5), see which side the number is on.
The tenths digit decides (0 to 4 tenths: round down, 5 to 9 tenths: round up); halfway rounds up. "Round down" keeps
the whole number: 5.2 rounds to 5, never 4. Pictures are our own number lines with a dashed halfway mark. CCSS test
item (5.NBT.A.4): round 3,086.157 to the nearest whole number. Test formats: multiple choice, "circle all that
apply", True / False with "Explain", QR money. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, nline, pick)

NL = lambda lo, hi, mark: {"k": "numberline", "from": lo, "to": hi, "step": 0.1, "decimals": 1, "labels": [lo, round(lo + 0.5, 1), hi],
                           "marks": [mark]}
PVC = lambda d: {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": d}


def rl(lo, val, txt=None, step=0.1, dp=None):
    """a number line from lo to lo + 1 in tenths, the ends and the halfway point labeled, halfway dashed, a red arrow on val."""
    return nline(lo, lo + 1, step, label_list=[lo, lo + 0.5, lo + 1], mid=lo + 0.5, arrows=[(val, txt or f"{val:g}")], w=640, fs=32, dp=dp)


WARM4 = [
    calc("6 × 8 =", "48", "Multiplication facts", "fluency"),
    calc("4,000 × 30 =", "120,000", "Multiply by tens", "last week"),
    Wm(wq("Write <, > or =.") + big("0.45 {B} 0.5"), "<", "0.45 ___ 0.5", "Compare decimals", "last month"),
    Wm(wq("Round 6,481 to the nearest 100.") + big("{B}"), "6,500", "Round 6,481 to the nearest 100.", "Rounding", "last term"),
]

L = dict(
    id="G4_Round_to_the_nearest_whole_number", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "decimalgrid"],
    grade="Grade 4",
    title="Round to the nearest whole number",
    ican="I can round a decimal to the nearest whole number.",
    ccss="5.NBT.A.4",
    wrm="WRM Year 5 · Spring Block 3 · Step 10",
    prereq=[
        dict(q=wq("Round 36 to the nearest 10.") + big("{B}"), a="40", slide="Round 36 to the nearest 10."),
        dict(q=wq("Write the number at the arrow.", nline(4, 5, 0.1, label_list=[4, 5], arrows=[(4.3, "")], w=560, fs=30)) + big("{B}"), a="4.3",
             slide="The line goes from 4 to 5 in tenths. What number is at the arrow?"),
        dict(q=wq("Is 12.3 closer to 12 or 13? Circle it.") + f'<p class="frame">{pick("12", "13")}</p>', a="12",
             slide="Is 12.3 closer to 12 or 13?"),
    ],
    intro=dict(
        vocab=[("round", "find the closest whole number"), ("whole number", "a number with no tenths: 12, 13"),
               ("halfway", "the middle: 12.5 is halfway between 12 and 13")],
        svg=rl(12, 12.3),
        rule="12.3 is between 12 and 13. It is before halfway (12.5), so it is closer to 12. Halfway (.5) rounds up.",
        stem="___ lies between ___ and ___. It is closer to ___, so ___ rounds to ___.",
    ),
    ido=[
        dict(prompt="Round 12.3 to the nearest whole number.", svg=rl(12, 12.3), work=fr("12.3 rounds to {B}"), a="12",
             notes="12.3 is between 12 and 13. 12.5 is halfway. 12.3 is before halfway, so it is closer to 12."),
        dict(prompt="Round 7.9 to the nearest whole number.", svg=rl(7, 7.9), work=fr("7.9 rounds to {B}"), a="8",
             notes="7.9 is between 7 and 8. It is after halfway (7.5), so it is closer to 8."),
        dict(prompt="Round 8.5 to the nearest whole number.", svg=rl(8, 8.5), work=fr("8.5 rounds to {B}"), a="9",
             notes="8.5 is exactly halfway. At halfway we round up: 9."),
    ],
    wedo=[
        dict(prompt="Round 4.6 to the nearest whole number.", svg=rl(4, 4.6), work=fr("4.6 rounds to {B}"), a="5"),
        dict(prompt="Round 6.97 to the nearest whole number.", svg=rl(6, 6.97, step=0.1), work=fr("6.97 rounds to {B}"), a="7"),
        dict(prompt="Tiny says: “5.2 rounds down to 4.” Circle True or False. Explain.", work=TF + fr("5.2 rounds to {B}"),
             a="False. 5.2 is between 5 and 6, closer to 5. Rounding down keeps 5."),
        dict(prompt="Round 3.28 to the nearest whole number. Circle it.", work=mc(["3", "4", "3.3"]), a="a) 3 (3.28 is less than 3.5)"),
    ],
    youdo=[
        dict(stars=1, prompt="Round 2.4 to the nearest whole number.", svg=rl(2, 2.4), work=fr("2.4 rounds to {B}"), a="2"),
        dict(stars=1, prompt="Round 15.8 to the nearest whole number.", svg=rl(15, 15.8), work=fr("15.8 rounds to {B}"), a="16"),
        dict(stars=1, prompt="Round to the nearest whole number.", work=frs("3.6 rounds to {B}", "10.2 rounds to {B}"), a="4; 10"),
        dict(stars=2, prompt="Circle all the numbers that round to 8.", work=mc(["7.5", "8.4", "8.5", "7.49"]), a="a) 7.5 and b) 8.4"),
        dict(stars=2, prompt="Round 3,086.157 to the nearest whole number.", work=big("{B}"), a="3,086 (1 tenth is less than 5 tenths)"),
        dict(stars=2, prompt="A book costs QR 12.75. Round it to the nearest riyal.", work=fr("QR {B}"), a="QR 13"),
        dict(stars=3, prompt="A number has 1 decimal place. It rounds to 6. Find the smallest and the largest number it can be.",
             work=frs("smallest: {B}", "largest: {B}"), a="5.5 and 6.4"),
        dict(stars=3, prompt="Rosie says: “9.5 rounds to 9. It is in the middle.” Circle True or False. Explain.", work=TF + fr("9.5 rounds to {B}"),
             a="False. 9.5 is halfway, and halfway rounds up: 10."),
    ],
    exit=[
        dict(wide=True, prompt="Round to the nearest whole number.", work=frs("6.4 rounds to {B}", "6.85 rounds to {B}"), a="6; 7"),
        dict(wide=True, prompt="Round 3.28 to the nearest whole number. Explain.", work=fr("3.28 rounds to {B}. It is less than {B}."), a="3; 3.5"),
    ],
)
L["student_intro"] = "In this lesson we will round a decimal to the nearest whole number. We use a number line."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for boxes 2 and 3 and a number line in 100s for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 10 · Round to the nearest whole number"
L["guide_url"] = "https://drive.google.com/file/d/1eiiqz2i0wdwZ2Do4cXTk6UP4P-mcRApK/view"
L["guide"] = guide(
    one="A decimal rounds to the whole number it is closer to on the number line: “___ lies between ___ and ___. It is closer to ___, so ___ rounds to ___.” Halfway (.5) rounds up.",
    dnm="find the 2 whole numbers first and mark halfway. “Round down” keeps the whole number (5.2 rounds to 5, not 4).",
    model="A number line from one whole number to the next in tenths, halfway dashed, the decimal marked with an arrow.",
    avoid="Rounding to 1 decimal place (next lesson); a rule with no number line.",
    strands=["multiplication facts (fluency)", "multiply by tens (last week)", "compare decimals (last month)", "rounding (last term)"],
    checks=["36 rounds to 40.", "The arrow is at 4.3.", "12.3 is closer to 12."],
    gate="if students cannot read tenths on a number line, stop. Count in tenths from 4 to 5 together first.",
    vocab=[("round", "find the closest whole number"), ("whole number", "a number with no tenths: 12, 13"),
           ("halfway", "the middle: 12.5 is halfway between 12 and 13")],
    words=["“What whole number comes before? After?”", "“Where is halfway? Is it before or after halfway?”",
           "“Which whole number is it closer to? How do you know?”", "“At halfway we round up.”"],
    routine="Name the 2 whole numbers, mark halfway, place the number, say which it is closer to, say the stem.",
    route=["Name the 2 whole numbers: 12 and 13.", "Mark halfway: 12.5.", "Place 12.3: before halfway.", "Closer to 12: say the stem.",
           "Link to the tenths: 0 to 4 tenths round down, 5 to 9 round up.", "Then 2 decimal places: look at the tenths first (6.97 rounds to 7)."],
    ido_watch=["<b>5.2 rounds to 4:</b> “Round down keeps the whole number: 5.”", "<b>Unsure at 8.5:</b> “At halfway we round up.”"],
    talk="Partner A says the 2 whole numbers and halfway. Partner B says the stem.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Is 4 next to 5.2 on the line? Which 2 whole numbers is it between?”",
                "<b>Circles 3.3:</b> “3.3 has tenths. We want a whole number.”"],
    stuck="Give a number line strip with the 2 whole numbers and halfway already marked.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: whole numbers, halfway, closer. Leave the smallest and largest problem (★★★) until rounding is secure.",
    exits=["6.4 rounds to 6; 6.85 rounds to 7.", "3.28 rounds to 3: it is less than 3.5."],
    show="Draw an 8 to 9 line with 8.5 marked. “Round 8.5. Closer to 8 or 9?” Halfway rounds up: 9.",
    stems="“___ lies between ___ and ___.” “It is closer to ___.” “___ rounds to ___.” “At halfway we round up.”",
    support="Number line strips, a place value chart with tenths and hundredths, a decimal grid.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: round, whole number and halfway.",
                      point="12.3 sits 3 tenths after 12 and 7 tenths before 13. The gap to 12 is smaller, so 12.3 is closer to 12.",
                      ell="Point to 12, 12.5 and 13: “whole number”, “halfway”, “whole number”. Students echo.",
                      student="“12.3 lies between 12 and 13. It is closer to 12.” Choral, partner, alone.",
                      tier2="Count the tenths with a finger: 3 jumps back to 12, 7 jumps on to 13.",
                      watch="Students who look only at the last digit. Response: “Which 2 whole numbers is it between?”")

attach(L, {
    "prereq": [
        N("In this problem we round to the nearest 10.", "36 is between 30 and 40. Halfway is 35. 36 is after halfway, so 40.", ["30 and 40.", "Halfway: 35.", "36 is after: 40."],
          "Frame: “36 rounds to 40.”", "Number line 30 to 40.", "Writing 30. Response: “Is 36 before or after 35?”",
          tools=[{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "all", "marks": [36]}]),
        N("In this problem we read a number line.", "The line goes from 4 to 5 in 10 tenths. The arrow is on the 3rd mark: 4.3.", ["Count the marks: 10 tenths.", "Count to the arrow: 3.", "4.3."],
          "Frame: “The arrow is at ___.”", "Count each mark aloud: 4.1, 4.2, 4.3.", "Writing 4.03 or 3. Response: “Each mark is 1 tenth.”", tools=[NL(4, 5, 4.3)]),
        N("In this problem we find which is closer.", "12.3 is 3 tenths from 12 and 7 tenths from 13: closer to 12.", ["Count the gap to 12: 3.", "Count the gap to 13: 7.", "12."],
          "Frame: “12.3 is closer to 12.”", "Number line 12 to 13.", "Circling 13. Response: “Count the jumps to each end.”", tools=[NL(12, 13, 12.3)]),
    ],
    "ido": [
        N("In this problem we round 12.3.", "12.3 is between 12 and 13. It is before halfway (12.5), so it is closer to 12.",
          ["Name the 2 whole numbers: 12 and 13.", "Halfway: 12.5.", "12.3 is before halfway.", "Rounds to 12."], "Frame: “12.3 lies between 12 and 13. It is closer to 12.”",
          "Point to each tenth from 12.", "Writing 12.0 or 13. Response: “Which end is closer?”", say="“Is it before or after halfway?”", tools=[NL(12, 13, 12.3)]),
        N("In this problem we round 7.9.", "7.9 is after halfway (7.5). It is 1 tenth from 8, so it rounds to 8.", ["7 and 8.", "Halfway: 7.5.", "After halfway: 8."],
          "Frame: “7.9 is closer to 8.”", "Count the gap: 1 tenth to 8.", "Writing 7 (cut off the tenths). Response: “Is 7.9 closer to 7 or 8?”", tools=[NL(7, 8, 7.9)]),
        N("In this problem we round a halfway number.", "8.5 is exactly halfway. The rule: halfway rounds up, so 9.", ["8 and 9.", "8.5 is halfway.", "Halfway rounds up: 9."],
          "Frame: “At halfway we round up.”", "Point to the dashed mark.", "Writing 8. Response: “At halfway we round up.”", tools=[NL(8, 9, 8.5)]),
    ],
    "wedo": [
        N("In this problem we round 4.6.", "4.6 is after halfway (4.5), so it is closer to 5.", ["4 and 5.", "After halfway.", "5."], "Frame: “4.6 rounds to 5.”",
          "Count the tenths.", "Writing 4. Response: “Is 4.6 before or after 4.5?”", tools=[NL(4, 5, 4.6)]),
        N("In this problem we round a number with 2 decimal places.", "6.97 has 9 tenths, so it is after halfway, very close to 7.", ["6 and 7.", "Look at the tenths: 9.", "After halfway: 7."],
          "Frame: “6.97 is very close to 7.”", "Place value chart: read the tenths digit.", "Writing 6.10 or 6. Response: “What is the tenths digit?”",
          tools=[NL(6, 7, 6.97), PVC(6.97)]),
        N("In this problem we test Tiny's rounding.", "5.2 is between 5 and 6. Round down means keep 5, not take 1 away. 5.", ["5 and 6.", "Before halfway: 5.", "Circle False."],
          "Frame: “Tiny is wrong because ___.”", "Number line 5 to 6.", "Circling True. Response: “Is 4 next to 5.2?”", tools=[NL(5, 6, 5.2)]),
        N("In this problem we choose the rounded number.", "3.28 is between 3 and 4. It is before 3.5, so 3.", ["3 and 4.", "Halfway: 3.5.", "Circle a)."],
          "Frame: “3.28 rounds to 3.”", "Number line 3 to 4.", "Circling 3.3. Response: “A whole number has no tenths.”", tools=[NL(3, 4, 3.28)]),
    ],
    "youdo": [
        N("In this problem we round 2.4.", "2.4 is before halfway (2.5): 2.", ["2 and 3.", "Before halfway.", "2."], "Frame: “2.4 rounds to ___.”",
          "Count the tenths.", "Writing 3. Response: “Is 2.4 before or after 2.5?”", tell="“Find halfway first.”", tools=[NL(2, 3, 2.4)]),
        N("In this problem we round 15.8.", "15.8 is after halfway (15.5): 16.", ["15 and 16.", "After halfway.", "16."], "Frame: “15.8 rounds to ___.”",
          "Count the tenths.", "Writing 15. Response: “Which end is closer?”", tell="“Which whole number is closer?”", tools=[NL(15, 16, 15.8)]),
        N("In this problem we round 2 numbers.", "3.6: 6 tenths is after halfway: 4. 10.2: 2 tenths is before halfway: 10.", ["3.6: after halfway: 4.", "10.2: before halfway: 10."],
          "Frame: “___ rounds to ___.”", "Sketch a number line for each.", "Writing 11 for 10.2. Response: “Look at the tenths: 2.”", tell="“Look at the tenths digit.”"),
        N("In this problem we circle all that round to 8.", "7.5 is halfway: up to 8. 8.4 is before 8.5: 8. 8.5 rounds up to 9. 7.49 is before 7.5: 7.",
          ["Test each number.", "Find its 2 whole numbers and halfway.", "Circle 7.5 and 8.4."], "Frame: “___ rounds to 8.”",
          "Number line from 7 to 9.", "Circling 8.5. Response: “Halfway rounds up.”", tell="“Test every number.”", tools=[{"k": "numberline", "from": 7, "to": 9, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8, 8.5, 9]}]),
        N("In this problem we round a big decimal.", "3,086.157 is between 3,086 and 3,087. 1 tenth is before halfway, so 3,086.", ["3,086 and 3,087.", "Tenths digit: 1.", "3,086."],
          "Frame: “3,086.157 rounds to ___.”", "Place value chart: find the tenths.", "Writing 3,086.2. Response: “Round to a whole number: no decimals.”",
          tell="“Find the tenths digit.”", tools=[PVC(3086.157)]),
        N("In this problem we round money.", "QR 12.75: 7 tenths is after halfway, so QR 13.", ["12 and 13.", "Tenths: 7.", "QR 13."], "Frame: “QR 12.75 is about QR ___.”",
          "Number line 12 to 13.", "Writing 12. Response: “Is 12.75 after 12.5?”", tell="“The nearest riyal is a whole number.”", tools=[NL(12, 13, 12.75)]),
        N("In this problem we find the smallest and largest.", "Numbers from 5.5 to 6.4 round to 6. 5.5 rounds up (halfway); 6.5 would round to 7.",
          ["Halfway below 6: 5.5.", "The largest before 6.5: 6.4."], "Frame: “The smallest is ___. The largest is ___.”", "Number line 5 to 7 in tenths.",
          "Writing 6.5. Response: “6.5 rounds up to 7.”", tell="“Use both halfway points.”", tools=[{"k": "numberline", "from": 5, "to": 7, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6, 6.5, 7]}],
          reveals="Reasons with halfway points."),
        N("In this problem we test Rosie's idea.", "9.5 is halfway between 9 and 10. Halfway rounds up: 10.", ["9.5 is halfway.", "Halfway rounds up.", "Circle False."],
          "Frame: “Rosie is wrong because ___.”", "Number line 9 to 10.", "Circling True. Response: “What do we do at halfway?”", tell="“Remember the halfway rule.”",
          tools=[NL(9, 10, 9.5)]),
    ],
    "exit": [
        N("In this problem we round 2 numbers.", "6.4 is before 6.5: 6. 6.85 is after 6.5: 7.", ["6.4: 6.", "6.85: 7."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 6 for 6.85. Note it.", reveals="Uses halfway with 1 and 2 decimal places."),
        N("In this problem we explain a rounding.", "3.28 is less than 3.5, so it is closer to 3.", ["3.", "3.5."], "Read the frame aloud.",
          "Read aloud.", "Writing 4. Note it.", reveals="Justifies with halfway."),
    ],
})
