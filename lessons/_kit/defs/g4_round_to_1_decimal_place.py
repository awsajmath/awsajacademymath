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
                 arrows=[(val, txt or f"{val:.2f}")], w=460, fs=34, dp=2)


WARM4 = [
    calc("7 × 6 =", "42", "Multiplication facts", "fluency"),
    Wm(wq("Round 8.3 to the nearest whole number.") + big("{B}"), "8", "Round 8.3 to the nearest whole number.", "Rounding decimals", "last week"),
    calc("34 × 6 =", "204", "Multiply 2-digit by 1-digit", "last month"),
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
        dict(q=wq("Is 12.30 the same as 12.3? Circle Yes or No.") + f'<p class="frame">{pick("Yes", "No")}</p>', a="Yes",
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
        dict(prompt="Round 3.72 to 1 decimal place.", svg=rl(3.7, 3.72), work=fr("{B}"), a="3.7",
             notes="3.72 is between 3.70 and 3.80. Halfway is 3.75. 3.72 is before halfway, so 3.7."),
        dict(prompt="Round 3.48 to 1 decimal place.", svg=rl(3.4, 3.48), work=fr("{B}"), a="3.5",
             notes="3.48 is between 3.40 and 3.50. It is after halfway (3.45), so 3.5."),
        dict(prompt="Round 6.95 to 1 decimal place.", svg=rl(6.9, 6.95), work=fr("{B}"), a="7.0",
             notes="6.95 is halfway between 6.90 and 7.00. Halfway rounds up: 7.0. We keep 1 decimal place, so we write 7.0."),
    ],
    wedo=[
        dict(prompt="Round 5.63 to 1 decimal place.", svg=rl(5.6, 5.63), work=fr("{B}"), a="5.6"),
        dict(prompt="Round 3.75 to 1 decimal place.", svg=rl(3.7, 3.75), work=fr("{B}"), a="3.8"),
        dict(prompt="Tiny says: “34.04 rounds to 34 to 1 decimal place.” Circle True or False. Explain.", work=TF + fr("34.04: {B}"),
             a="False. 1 decimal place keeps a tenths digit: 34.0."),
        dict(prompt="Round 10.65 to 1 decimal place. Circle it.", work=mc(["10.6", "10.7", "11"]), a="b) 10.7 (halfway rounds up)"),
    ],
    youdo=[
        dict(stars=1, prompt="Round 2.31 to 1 decimal place.", svg=rl(2.3, 2.31), work=fr("{B}"), a="2.3"),
        dict(stars=1, prompt="Round 8.57 to 1 decimal place.", svg=rl(8.5, 8.57), work=fr("{B}"), a="8.6"),
        dict(stars=1, prompt="Round to 1 decimal place.", work=frs("4.26: {B}", "7.92: {B}"), a="4.3; 7.9"),
        dict(stars=2, prompt="Circle all the numbers that round to 2.5.", work=mc(["2.45", "2.54", "2.56", "2.49"]), a="a) 2.45, b) 2.54 and d) 2.49"),
        dict(stars=2, prompt="Round 3,086.157 to the nearest tenth.", work=big("{B}"), a="3,086.2 (5 hundredths: halfway rounds up)"),
        dict(stars=2, prompt="A bottle holds 1.68 L. Round it to 1 decimal place.", work=fr("{B} L"), a="1.7 L"),
        dict(stars=3, prompt="A number has 2 decimal places. It rounds to 4.3. Find the smallest and the largest number it can be.",
             work=frs("smallest: {B}", "largest: {B}"), a="4.25 and 4.34"),
        dict(stars=3, prompt="Majid says: “9.96 rounds to 9.10.” Circle True or False. Explain.", work=TF + fr("9.96: {B}"),
             a="False. 9.96 is between 9.90 and 10.00, after halfway: 10.0."),
    ],
    exit=[
        dict(wide=True, prompt="Round 6.51 to the nearest tenth.", work=fr("6.51: {B}"), a="6.5"),
        dict(wide=True, prompt="Round 8.45 to 1 decimal place.", work=fr("8.45: {B}"), a="8.5"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Round 5.43 to 1 decimal place.", svg=rl(5.4, 5.43), work=fr("{B}"), a="5.4"),
    dict(stars=1, extra=True, prompt="Round 7.86 to 1 decimal place.", svg=rl(7.8, 7.86), work=fr("{B}"), a="7.9"),
    dict(stars=2, extra=True, prompt="Hamad's bag of rice weighs 2.35 kg. Round it to 1 decimal place.", work=fr("{B} kg"), a="2.4 kg (halfway rounds up)"),
    dict(stars=2, extra=True, prompt="Circle all the numbers that round to 6.2.", work=mc(["6.15", "6.24", "6.25", "6.19"]), a="a) 6.15, b) 6.24 and d) 6.19"),
    dict(stars=3, extra=True, prompt="A number has 2 decimal places. It rounds to 8.0. Find the smallest and the largest number it can be.",
         work=frs("smallest: {B}", "largest: {B}"), a="7.95 and 8.04"),
]
L["student_intro"] = "In this lesson we will round a number to 1 decimal place. We find the closest tenth."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line for box 2, the column method for box 3 and a decimal grid for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 11 · Round to 1 decimal place"
L["guide_url"] = "https://drive.google.com/file/d/14POCEbUQCeGMNWblKWy-fBJ5SXHsIw0a/view"
L["guide"] = guide(
    one="A number rounds to the tenth it is closer to on the number line: “___ lies between ___ and ___. It is closer to ___, so ___ rounds to ___.” Halfway rounds up.",
    dnm="name the 2 tenths with a placeholder 0 (3.70 and 3.80) and mark halfway (3.75). Keep 1 decimal place in the answer: 34.0, 7.0.",
    model="A number line from one tenth to the next in hundredths, halfway dashed, the number marked with an arrow.",
    avoid="Rounding to the nearest whole number by mistake; a rule with no number line.",
    strands=["multiplication facts (fluency)", "rounding decimals (last week)", "multiply 2-digit by 1-digit (last month)", "decimals (last term)"],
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
    exits=["6.51 rounds to 6.5.", "8.45 rounds to 8.5 (halfway rounds up)."],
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
        N("In this problem we test Majid's answer.", "9.96 is between 9.90 and 10.00, after halfway (9.95): 10.0. 9.10 is smaller than 9.96.",
          ["9.90 and 10.00.", "After halfway.", "10.0. Circle False."], "Frame: “Majid is wrong because ___.”", "Number line 9.90 to 10.00.",
          "Circling True. Response: “What comes after 9.9?”", tell="“What comes after 9.9?”", tools=[NL(9.9, 9.96)]),
        N("In this problem we round 5.43.", "5.43 is before halfway (5.45): 5.4.", ["5.40 and 5.50.", "Before halfway.", "5.4."], "Frame: “5.43 rounds to ___.”",
          "Count the hundredths.", "Writing 5. Response: “1 decimal place.”", tell="“Find halfway first.”", tools=[NL(5.4, 5.43)]),
        N("In this problem we round 7.86.", "7.86 is after halfway (7.85): 7.9.", ["7.80 and 7.90.", "After halfway.", "7.9."], "Frame: “7.86 rounds to ___.”",
          "Count the hundredths.", "Writing 7.8. Response: “Which end is closer?”", tell="“Which tenth is closer?”", tools=[NL(7.8, 7.86)]),
        N("In this problem we round a mass.", "★★ 2.35 kg is exactly halfway between 2.30 and 2.40. Halfway rounds up: 2.4 kg.", ["2.30 and 2.40.", "Halfway: round up.", "2.4 kg."],
          "Frame: “2.35 kg is about ___ kg.”", "Number line 2.30 to 2.40.", "Writing 2.3 kg. Response: “What do we do at halfway?”", tell="“At halfway we round up.”",
          tools=[NL(2.3, 2.35)]),
        N("In this problem we circle all that round to 6.2.", "★★ 6.15 is halfway: up to 6.2. 6.24 and 6.19 are closer to 6.2. 6.25 rounds up to 6.3.",
          ["Test each number.", "Find its 2 tenths and halfway.", "Circle 6.15, 6.24 and 6.19."], "Frame: “___ rounds to 6.2.”",
          "Number line 6.10 to 6.30.", "Circling 6.25. Response: “Halfway rounds up: 6.3.”", tell="“Test every number.”",
          tools=[{"k": "numberline", "from": 6.1, "to": 6.3, "step": 0.01, "decimals": 2, "labels": [6.1, 6.15, 6.2, 6.25, 6.3]}]),
        N("In this problem we find the smallest and largest.", "★★★ From 7.95 (halfway, rounds up) to 8.04 round to 8.0. 8.05 would round to 8.1.",
          ["Halfway below 8.0: 7.95.", "Largest before 8.05: 8.04."], "Frame: “The smallest is ___. The largest is ___.”", "Number line 7.90 to 8.10.",
          "Writing 8.05, or 8.00 as the smallest. Response: “8.05 rounds up to 8.1. Which numbers below 8 round up to 8.0?”", tell="“Use both halfway points.”",
          tools=[{"k": "numberline", "from": 7.9, "to": 8.1, "step": 0.01, "decimals": 2, "labels": [7.9, 7.95, 8.0, 8.05, 8.1]}], reveals="Reasons with halfway points across a whole number."),
    ],
    "exit": [
        N("In this problem we round 6.51.", "6.51 is before halfway (6.55): 6.5.", ["6.50 and 6.60.", "6.5."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 7. Note it.", reveals="Rounds to the nearest tenth."),
        N("In this problem we round a halfway number.", "8.45 is halfway between 8.40 and 8.50: round up to 8.5.", ["Halfway rounds up.", "8.5."], "Read the question aloud.",
          "Read aloud.", "Writing 8.4. Note it.", reveals="Applies the halfway rule."),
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


def RD(p, lo, val, ans, unit=""):
    """support for rounding val (2 decimal places) between lo and lo + 0.1."""
    hi, mid = round(lo + 0.1, 2), round(lo + 0.05, 2)
    h = round((val - lo) * 100)
    near = "halfway, so it rounds up" if h == 5 else ("before halfway" if h < 5 else "after halfway")
    _sup(p, [NL(lo, val), PVC(val), {"k": "decimalgrid", "shaded": round((val % 1) * 100)}],
         [f"1. Lay a strip from {lo:.2f} to {hi:.2f} with 10 equal marks (hundredths).", f"2. Put a counter on {val:.2f}: {h} marks from {lo:.2f}, {10 - h} marks from {hi:.2f}.",
          f"3. It is {near}: {ans}{unit}."],
         [f"1. Draw a number line from {lo:.2f} to {hi:.2f}. Mark halfway: {mid:.2f}.", f"2. Mark {val:.2f}. Which end is it closer to?",
          f"3. Write {ans}{unit} with 1 decimal place."],
         f"“{val:.2f} is between {lo:.2f} and {hi:.2f}. Halfway is {mid:.2f}. The hundredths tell us which tenth is closer.”")


_sup(L["prereq"][0], [NL(4.1, 4.15), PVC(4.15)], ["1. Lay a strip from 4.10 to 4.20 with 10 marks.", "2. Count the marks to the arrow: 4.11, 4.12 ... 4.15."],
     ["1. Each mark is 1 hundredth.", "2. 5 marks after 4.10 is 4.15."], "“10 hundredths make 1 tenth, so each small mark is 0.01.”")
_sup(L["prereq"][1], [PVC(12.3), {"k": "decimalgrid", "shaded": 30}], ["1. Make 12.3 on a place value chart.", "2. Add 0 hundredths: nothing changes. 12.30 = 12.3."],
     ["1. Shade 3 columns of a hundred grid: 0.3 = 0.30.", "2. The same amount is shaded."], "“0 hundredths adds nothing, so 12.30 and 12.3 are the same.”")
_sup(L["prereq"][2], [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.7]}],
     ["1. Lay a strip from 4 to 5 in tenths.", "2. Put a counter on 4.7: it is past 4.5."], ["1. Draw 4 to 5 with halfway 4.5.", "2. Mark 4.7: closer to 5."],
     "“4.7 is 3 tenths from 5 and 7 tenths from 4.”")
RD(L["ido"][0], 3.7, 3.72, "3.7")
RD(L["ido"][1], 3.4, 3.48, "3.5")
RD(L["ido"][2], 6.9, 6.95, "7.0")
RD(L["wedo"][0], 5.6, 5.63, "5.6")
RD(L["wedo"][1], 3.7, 3.75, "3.8")
RD(L["wedo"][2], 34.0, 34.04, "34.0")
RD(L["wedo"][3], 10.6, 10.65, "10.7")
RD(L["youdo"][0], 2.3, 2.31, "2.3")
RD(L["youdo"][1], 8.5, 8.57, "8.6")
_sup(L["youdo"][2], [NL(4.2, 4.26), NL(7.9, 7.92)],
     ["1. Strip from 4.20 to 4.30: 4.26 is 6 marks along, past halfway: 4.3.", "2. Strip from 7.90 to 8.00: 7.92 is 2 marks along, before halfway: 7.9."],
     ["1. Draw 2 number lines with halfway marked.", "2. Mark each number. Write the closer tenth."], "“The hundredths digit tells us if we are past halfway.”")
_sup(L["youdo"][3], [{"k": "numberline", "from": 2.4, "to": 2.6, "step": 0.01, "decimals": 2, "labels": [2.4, 2.45, 2.5, 2.55, 2.6], "marks": [2.45, 2.54, 2.56, 2.49]}],
     ["1. Lay a strip from 2.40 to 2.60. Mark 2.45 and 2.55: the edges of the 2.5 zone.", "2. Put a counter on each number. Is it from 2.45 up to before 2.55?"],
     ["1. Shade from 2.45 to 2.54 on a number line.", "2. Circle the numbers in the shaded part: 2.45, 2.54, 2.49."], "“Every number from 2.45 to 2.54 rounds to 2.5.”")
_sup(L["youdo"][4], [PVC("3,086.157") | {"cols": ["Th", "H", "T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 3086.1, "to": 3086.2, "step": 0.01, "decimals": 2, "labels": [3086.1, 3086.15, 3086.2], "marks": [3086.157]}],
     ["1. Make 3,086.157 on a place value chart.", "2. Look at the tenths: 1. The next tenth up is 2.", "3. Look at the hundredths: 5 (and more): round up to 3,086.2."],
     ["1. Draw a number line from 3,086.10 to 3,086.20.", "2. 3,086.157 is past halfway (3,086.15)."], "“Only the tenths and the digit after them decide.”")
RD(L["youdo"][5], 1.6, 1.68, "1.7", " L")
_sup(L["youdo"][6], [{"k": "numberline", "from": 4.2, "to": 4.4, "step": 0.01, "decimals": 2, "labels": [4.2, 4.25, 4.3, 4.35, 4.4], "marks": [4.25, 4.34]}],
     ["1. Lay a strip from 4.20 to 4.40 in hundredths.", "2. Put counters on the 2 halfway points: 4.25 and 4.35.", "3. 4.25 rounds up to 4.3; 4.35 rounds up to 4.4, so stop at 4.34."],
     ["1. Shade from 4.25 to 4.34.", "2. The ends are the smallest and largest."], "“Halfway below 4.3 rounds up to 4.3. Halfway above 4.3 rounds up past it.”")
RD(L["youdo"][7], 9.9, 9.96, "10.0")
RD(L["youdo"][8], 5.4, 5.43, "5.4")
RD(L["youdo"][9], 7.8, 7.86, "7.9")
RD(L["youdo"][10], 2.3, 2.35, "2.4", " kg")
_sup(L["youdo"][11], [{"k": "numberline", "from": 6.1, "to": 6.3, "step": 0.01, "decimals": 2, "labels": [6.1, 6.15, 6.2, 6.25, 6.3], "marks": [6.15, 6.24, 6.25, 6.19]}],
     ["1. Lay a strip from 6.10 to 6.30. Mark 6.15 and 6.25: the edges of the 6.2 zone.", "2. Put a counter on each number. Is it from 6.15 up to before 6.25?"],
     ["1. Shade from 6.15 to 6.24 on a number line.", "2. Circle the numbers in the shaded part: 6.15, 6.24, 6.19."], "“Every number from 6.15 to 6.24 rounds to 6.2.”")
_sup(L["youdo"][12], [{"k": "numberline", "from": 7.9, "to": 8.1, "step": 0.01, "decimals": 2, "labels": [7.9, 7.95, 8.0, 8.05, 8.1], "marks": [7.95, 8.04]}],
     ["1. Lay a strip from 7.90 to 8.10 in hundredths.", "2. Put counters on the 2 halfway points: 7.95 and 8.05.", "3. 7.95 rounds up to 8.0; 8.05 rounds up to 8.1, so stop at 8.04."],
     ["1. Shade from 7.95 to 8.04.", "2. The ends are the smallest and largest."], "“Halfway below 8.0 rounds up to 8.0. Halfway above 8.0 rounds up past it.”")
RD(L["exit"][0], 6.5, 6.51, "6.5")
RD(L["exit"][1], 8.4, 8.45, "8.5")

_warm(L, [
    gd(intro="In this box we multiply 7 × 6.", point="7 × 6 is 7 groups of 6: 5 × 6 = 30 and 2 × 6 = 12 make 42.", steps=["5 × 6 = 30.", "2 × 6 = 12.", "30 + 12 = 42."],
       ell="Frame: “7 times 6 is ___.”", tier2="Multiplication chart: column 7, down to row 6.", watch="Writing 36 or 48. Response: “7 groups of 6.”",
       tools=[{"k": "multchart", "col": 7, "row": 6}],
       support=dict(concrete=["Make 7 rows of 6 counters.", "Split after 5 rows: 30 and 12."], visual=["Draw a 7 by 6 array split after 5 rows."],
                    say="“7 rows of 6 is 42.”", tools=[{"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we round 8.3 to the nearest whole number.", point="8.3 is between 8 and 9. It is before 8.5, so it rounds to 8.",
       steps=["Find 8 and 9.", "Halfway is 8.5.", "8.3 is before it: 8."], ell="Frame: “8.3 rounds to ___.”", tier2="Number line 8 to 9 in tenths.",
       watch="Writing 9. Response: “Is 8.3 past 8.5?”", tools=[{"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.3]}],
       support=dict(concrete=["Put a counter on 8.3 on a strip from 8 to 9.", "Count the tenths to each end: 3 and 7."], visual=["Draw 8 to 9 with 8.5 marked.", "Mark 8.3."],
                    say="“8.3 is only 3 tenths from 8.”", tools=[{"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.3]}])),
    gd(intro="In this box we multiply 34 × 6.", point="34 × 6 is 30 × 6 and 4 × 6: 180 + 24 = 204.", steps=["30 × 6 = 180.", "4 × 6 = 24.", "180 + 24 = 204."],
       ell="Frame: “34 times 6 is ___.”", tier2="Area model with 30 and 4.", watch="Writing 184 (forgot the exchange). Response: “4 × 6 = 24: 2 tens to add.”",
       tools=[{"k": "column", "op": "x", "a": 34, "b": 6}, {"k": "array", "rows": 6, "cols": 34, "split": 30}],
       support=dict(concrete=["Make 6 rows of 34 with place value counters: 3 tens and 4 ones each.", "Count the tens: 18 tens = 180. Ones: 24."],
                    visual=["Draw an area model: 30 and 4 across, 6 down.", "180 + 24 = 204."], say="“We multiply the tens and the ones, then add.”",
                    tools=[{"k": "column", "op": "x", "a": 34, "b": 6}])),
    gd(intro="In this box we write 7 tenths as a decimal.", point="7/10 is 7 tenths. The tenths digit is the first after the point: 0.7.", steps=["7 tenths.", "0 ones.", "Write 0.7."],
       ell="Frame: “7 tenths is ___.”", tier2="Decimal grid: shade 7 columns.", watch="Writing 7.10 or 0.07. Response: “Tenths are the first place after the point.”",
       tools=[{"k": "decimalgrid", "shaded": 70}, {"k": "pvchart", "cols": ["O", "t"], "digits": 0.7}],
       support=dict(concrete=["Shade 7 of 10 strips on a tenths grid.", "Put 7 counters in the tenths column."], visual=["Draw a bar in 10 parts. Shade 7.", "Write 0.7."],
                    say="“7 out of 10 equal parts is 7 tenths: 0.7.”", tools=[{"k": "decimalgrid", "grid": 10, "shaded": 7}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "row": 6}, {"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.3]}, {"k": "zoomline", "n": "8.3", "from": 8, "to": 9, "levels": 1, "round": "1"}, {"k": "pvchart", "digits": "8.3"}],
        [{"k": "column", "op": "x", "a": 34, "b": 6}, {"k": "areamodel", "a": 34, "b": 6, "split": "place"}, {"k": "array", "rows": 6, "cols": 34, "split": 30}],
        [{"k": "decimalgrid", "shaded": 70}, {"k": "pvchart", "cols": ["O", "t"], "digits": 0.7}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.7"]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 4.1, "to": 4.2, "step": 0.01, "decimals": 2, "labels": [4.1, 4.15, 4.2], "marks": [4.15]}, {"k": "zoomline", "n": "4.15", "from": "4.1", "to": "4.2", "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.15}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 12.3}, {"k": "zoomline", "n": "12.3", "from": 12, "to": 13, "levels": 1}, {"k": "decimalgrid", "shaded": 30}],
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.7]}, {"k": "zoomline", "n": "4.7", "from": 4, "to": 5, "levels": 1, "round": "1"}, {"k": "pvchart", "digits": "4.7"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 3.7, "to": 3.8, "step": 0.01, "decimals": 2, "labels": [3.7, 3.75, 3.8], "marks": [3.72]}, {"k": "zoomline", "n": "3.72", "from": 3, "to": 4, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.72}],
        [{"k": "numberline", "from": 3.4, "to": 3.5, "step": 0.01, "decimals": 2, "labels": [3.4, 3.45, 3.5], "marks": [3.48]}, {"k": "zoomline", "n": "3.48", "from": 3, "to": 4, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.48}],
        [{"k": "numberline", "from": 6.9, "to": 7.0, "step": 0.01, "decimals": 2, "labels": [6.9, 6.95, 7.0], "marks": [6.95]}, {"k": "zoomline", "n": "6.95", "from": 6, "to": 7, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.95}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 5.6, "to": 5.7, "step": 0.01, "decimals": 2, "labels": [5.6, 5.65, 5.7], "marks": [5.63]}, {"k": "zoomline", "n": "5.63", "from": 5, "to": 6, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.63}],
        [{"k": "numberline", "from": 3.7, "to": 3.8, "step": 0.01, "decimals": 2, "labels": [3.7, 3.75, 3.8], "marks": [3.75]}, {"k": "zoomline", "n": "3.75", "from": 3, "to": 4, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.75}],
        [{"k": "numberline", "from": 34.0, "to": 34.1, "step": 0.01, "decimals": 2, "labels": [34.0, 34.05, 34.1], "marks": [34.04]}, {"k": "zoomline", "n": "34.04", "from": 34, "to": "34.1", "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 34.04}],
        [{"k": "numberline", "from": 10.6, "to": 10.7, "step": 0.01, "decimals": 2, "labels": [10.6, 10.65, 10.7], "marks": [10.65]}, {"k": "zoomline", "n": "10.65", "from": 10, "to": 11, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 10.65}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 2.3, "to": 2.4, "step": 0.01, "decimals": 2, "labels": [2.3, 2.35, 2.4], "marks": [2.31]}, {"k": "zoomline", "n": "2.31", "from": 2, "to": 3, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.31}],
        [{"k": "numberline", "from": 8.5, "to": 8.6, "step": 0.01, "decimals": 2, "labels": [8.5, 8.55, 8.6], "marks": [8.57]}, {"k": "zoomline", "n": "8.57", "from": 8, "to": 9, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 8.57}],
        [{"k": "numberline", "from": 4.2, "to": 4.3, "step": 0.01, "decimals": 2, "labels": [4.2, 4.25, 4.3], "marks": [4.26]}, {"k": "zoomline", "n": "4.26", "from": "4.2", "to": "4.3", "levels": 2}, {"k": "pvchart", "digits": "4.26"}],
        [{"k": "numberline", "from": 2.4, "to": 2.6, "step": 0.01, "decimals": 2, "labels": [2.4, 2.45, 2.5, 2.55, 2.6], "marks": [2.45, 2.54, 2.56, 2.49]}, {"k": "zoomline", "n": "2.45", "from": "2.4", "to": "2.6", "levels": 2}, {"k": "pvchart", "digits": "2.45"}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h", "th"], "digits": "3,086.157"}, {"k": "numberline", "from": 3086.1, "to": 3086.2, "step": 0.01, "decimals": 2, "labels": [3086.1, 3086.15, 3086.2], "marks": [3086.157]}],
        [{"k": "numberline", "from": 1.6, "to": 1.7, "step": 0.01, "decimals": 2, "labels": [1.6, 1.65, 1.7], "marks": [1.68]}, {"k": "zoomline", "n": "1.68", "from": "1.6", "to": "1.7", "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 1.68}],
        [{"k": "numberline", "from": 4.2, "to": 4.4, "step": 0.01, "decimals": 2, "labels": [4.2, 4.25, 4.3, 4.35, 4.4], "marks": [4.25, 4.34]}, {"k": "zoomline", "n": "4.25", "from": "4.2", "to": "4.4", "levels": 2}, {"k": "pvchart", "digits": "4.25"}],
        [{"k": "numberline", "from": 9.9, "to": 10.0, "step": 0.01, "decimals": 2, "labels": [9.9, 9.95, 10.0], "marks": [9.96]}, {"k": "zoomline", "n": "9.96", "from": "9.9", "to": 10, "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 9.96}],
        [{"k": "numberline", "from": 5.4, "to": 5.5, "step": 0.01, "decimals": 2, "labels": [5.4, 5.45, 5.5], "marks": [5.43]}, {"k": "zoomline", "n": "5.43", "from": 5, "to": 6, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.43}],
        [{"k": "numberline", "from": 7.8, "to": 7.9, "step": 0.01, "decimals": 2, "labels": [7.8, 7.85, 7.9], "marks": [7.86]}, {"k": "zoomline", "n": "7.86", "from": 7, "to": 8, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 7.86}],
        [{"k": "numberline", "from": 2.3, "to": 2.4, "step": 0.01, "decimals": 2, "labels": [2.3, 2.35, 2.4], "marks": [2.35]}, {"k": "zoomline", "n": "2.35", "from": 2, "to": 3, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.35}],
        [{"k": "numberline", "from": 6.1, "to": 6.3, "step": 0.01, "decimals": 2, "labels": [6.1, 6.15, 6.2, 6.25, 6.3], "marks": [6.15, 6.24, 6.25, 6.19]}, {"k": "zoomline", "n": "6.15", "from": "6.1", "to": "6.3", "levels": 2}, {"k": "pvchart", "digits": "6.15"}],
        [{"k": "numberline", "from": 7.9, "to": 8.1, "step": 0.01, "decimals": 2, "labels": [7.9, 7.95, 8.0, 8.05, 8.1], "marks": [7.95, 8.04]}, {"k": "zoomline", "n": "7.95", "from": "7.9", "to": "8.1", "levels": 2}, {"k": "pvchart", "digits": "7.95"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 6.5, "to": 6.6, "step": 0.01, "decimals": 2, "labels": [6.5, 6.55, 6.6], "marks": [6.51]}, {"k": "zoomline", "n": "6.51", "from": 6, "to": 7, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.51}],
        [{"k": "numberline", "from": 8.4, "to": 8.5, "step": 0.01, "decimals": 2, "labels": [8.4, 8.45, 8.5], "marks": [8.45]}, {"k": "zoomline", "n": "8.45", "from": 8, "to": 9, "levels": 2, "round": "0.1"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 8.45}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}),
        ([{"k": "zoomline", "n": "8.3", "from": 8, "to": 9, "levels": 1, "round": "1"}, {"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.3]}], {"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.3]}),
        ({"k": "array", "rows": 6, "cols": 34, "split": 30}, [{"k": "areamodel", "a": 34, "b": 6, "split": "place"}, {"k": "array", "rows": 6, "cols": 34, "split": 30}]),
        ({"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "fractionbar", "den": 10, "shaded": 7}),
    ],
    "prereq": [
        ([{"k": "zoomline", "n": "4.15", "from": "4.1", "to": "4.2", "levels": 2}, {"k": "numberline", "from": 4.1, "to": 4.2, "step": 0.01, "decimals": 2, "labels": [4.1, 4.15, 4.2], "marks": [4.15]}], {"k": "numberline", "from": 4.1, "to": 4.2, "step": 0.01, "decimals": 2, "labels": [4.1, 4.15, 4.2], "marks": [4.15]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 12.3}, {"k": "decimalgrid", "shaded": 30}),
        ([{"k": "zoomline", "n": "4.7", "from": 4, "to": 5, "levels": 1, "round": "1"}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.7]}], {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.7]}),
    ],
    "ido": [
        ([{"k": "zoomline", "n": "3.72", "from": 3, "to": 4, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 3.7, "to": 3.8, "step": 0.01, "decimals": 2, "labels": [3.7, 3.75, 3.8], "marks": [3.72]}], {"k": "numberline", "from": 3.7, "to": 3.8, "step": 0.01, "decimals": 2, "labels": [3.7, 3.75, 3.8], "marks": [3.72]}),
        ([{"k": "zoomline", "n": "3.48", "from": 3, "to": 4, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 3.4, "to": 3.5, "step": 0.01, "decimals": 2, "labels": [3.4, 3.45, 3.5], "marks": [3.48]}], {"k": "numberline", "from": 3.4, "to": 3.5, "step": 0.01, "decimals": 2, "labels": [3.4, 3.45, 3.5], "marks": [3.48]}),
        ([{"k": "zoomline", "n": "6.95", "from": 6, "to": 7, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 6.9, "to": 7.0, "step": 0.01, "decimals": 2, "labels": [6.9, 6.95, 7.0], "marks": [6.95]}], {"k": "numberline", "from": 6.9, "to": 7.0, "step": 0.01, "decimals": 2, "labels": [6.9, 6.95, 7.0], "marks": [6.95]}),
    ],
    "wedo": [
        ([{"k": "zoomline", "n": "5.63", "from": 5, "to": 6, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 5.6, "to": 5.7, "step": 0.01, "decimals": 2, "labels": [5.6, 5.65, 5.7], "marks": [5.63]}], {"k": "numberline", "from": 5.6, "to": 5.7, "step": 0.01, "decimals": 2, "labels": [5.6, 5.65, 5.7], "marks": [5.63]}),
        ([{"k": "zoomline", "n": "3.75", "from": 3, "to": 4, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 3.7, "to": 3.8, "step": 0.01, "decimals": 2, "labels": [3.7, 3.75, 3.8], "marks": [3.75]}], {"k": "numberline", "from": 3.7, "to": 3.8, "step": 0.01, "decimals": 2, "labels": [3.7, 3.75, 3.8], "marks": [3.75]}),
        ([{"k": "zoomline", "n": "34.04", "from": 34, "to": "34.1", "levels": 2}, {"k": "numberline", "from": 34.0, "to": 34.1, "step": 0.01, "decimals": 2, "labels": [34.0, 34.05, 34.1], "marks": [34.04]}], {"k": "numberline", "from": 34.0, "to": 34.1, "step": 0.01, "decimals": 2, "labels": [34.0, 34.05, 34.1], "marks": [34.04]}),
        ([{"k": "zoomline", "n": "10.65", "from": 10, "to": 11, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 10.6, "to": 10.7, "step": 0.01, "decimals": 2, "labels": [10.6, 10.65, 10.7], "marks": [10.65]}], {"k": "numberline", "from": 10.6, "to": 10.7, "step": 0.01, "decimals": 2, "labels": [10.6, 10.65, 10.7], "marks": [10.65]}),
    ],
    "youdo": [
        ([{"k": "zoomline", "n": "2.31", "from": 2, "to": 3, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 2.3, "to": 2.4, "step": 0.01, "decimals": 2, "labels": [2.3, 2.35, 2.4], "marks": [2.31]}], {"k": "numberline", "from": 2.3, "to": 2.4, "step": 0.01, "decimals": 2, "labels": [2.3, 2.35, 2.4], "marks": [2.31]}),
        ([{"k": "zoomline", "n": "8.57", "from": 8, "to": 9, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 8.5, "to": 8.6, "step": 0.01, "decimals": 2, "labels": [8.5, 8.55, 8.6], "marks": [8.57]}], {"k": "numberline", "from": 8.5, "to": 8.6, "step": 0.01, "decimals": 2, "labels": [8.5, 8.55, 8.6], "marks": [8.57]}),
        ([{"k": "zoomline", "n": "4.26", "from": "4.2", "to": "4.3", "levels": 2}, {"k": "numberline", "from": 4.2, "to": 4.3, "step": 0.01, "decimals": 2, "labels": [4.2, 4.25, 4.3], "marks": [4.26]}], {"k": "numberline", "from": 4.2, "to": 4.3, "step": 0.01, "decimals": 2, "labels": [4.2, 4.25, 4.3], "marks": [4.26]}),
        ([{"k": "zoomline", "n": "2.45", "from": "2.4", "to": "2.6", "levels": 2}, {"k": "numberline", "from": 2.4, "to": 2.6, "step": 0.01, "decimals": 2, "labels": [2.4, 2.45, 2.5, 2.55, 2.6], "marks": [2.45, 2.54, 2.56, 2.49]}], {"k": "numberline", "from": 2.4, "to": 2.6, "step": 0.01, "decimals": 2, "labels": [2.4, 2.45, 2.5, 2.55, 2.6], "marks": [2.45, 2.54, 2.56, 2.49]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h", "th"], "digits": "3,086.157"}, {"k": "numberline", "from": 3086.1, "to": 3086.2, "step": 0.01, "decimals": 2, "labels": [3086.1, 3086.15, 3086.2], "marks": [3086.157]}),
        ([{"k": "zoomline", "n": "1.68", "from": "1.6", "to": "1.7", "levels": 2}, {"k": "numberline", "from": 1.6, "to": 1.7, "step": 0.01, "decimals": 2, "labels": [1.6, 1.65, 1.7], "marks": [1.68]}], {"k": "numberline", "from": 1.6, "to": 1.7, "step": 0.01, "decimals": 2, "labels": [1.6, 1.65, 1.7], "marks": [1.68]}),
        ([{"k": "zoomline", "n": "4.25", "from": "4.2", "to": "4.4", "levels": 2}, {"k": "numberline", "from": 4.2, "to": 4.4, "step": 0.01, "decimals": 2, "labels": [4.2, 4.25, 4.3, 4.35, 4.4], "marks": [4.25, 4.34]}], {"k": "numberline", "from": 4.2, "to": 4.4, "step": 0.01, "decimals": 2, "labels": [4.2, 4.25, 4.3, 4.35, 4.4], "marks": [4.25, 4.34]}),
        ([{"k": "zoomline", "n": "9.96", "from": "9.9", "to": 10, "levels": 2}, {"k": "numberline", "from": 9.9, "to": 10.0, "step": 0.01, "decimals": 2, "labels": [9.9, 9.95, 10.0], "marks": [9.96]}], {"k": "numberline", "from": 9.9, "to": 10.0, "step": 0.01, "decimals": 2, "labels": [9.9, 9.95, 10.0], "marks": [9.96]}),
        ([{"k": "zoomline", "n": "5.43", "from": 5, "to": 6, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 5.4, "to": 5.5, "step": 0.01, "decimals": 2, "labels": [5.4, 5.45, 5.5], "marks": [5.43]}], {"k": "numberline", "from": 5.4, "to": 5.5, "step": 0.01, "decimals": 2, "labels": [5.4, 5.45, 5.5], "marks": [5.43]}),
        ([{"k": "zoomline", "n": "7.86", "from": 7, "to": 8, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 7.8, "to": 7.9, "step": 0.01, "decimals": 2, "labels": [7.8, 7.85, 7.9], "marks": [7.86]}], {"k": "numberline", "from": 7.8, "to": 7.9, "step": 0.01, "decimals": 2, "labels": [7.8, 7.85, 7.9], "marks": [7.86]}),
        ([{"k": "zoomline", "n": "2.35", "from": 2, "to": 3, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 2.3, "to": 2.4, "step": 0.01, "decimals": 2, "labels": [2.3, 2.35, 2.4], "marks": [2.35]}], {"k": "numberline", "from": 2.3, "to": 2.4, "step": 0.01, "decimals": 2, "labels": [2.3, 2.35, 2.4], "marks": [2.35]}),
        ([{"k": "zoomline", "n": "6.15", "from": "6.1", "to": "6.3", "levels": 2}, {"k": "numberline", "from": 6.1, "to": 6.3, "step": 0.01, "decimals": 2, "labels": [6.1, 6.15, 6.2, 6.25, 6.3], "marks": [6.15, 6.24, 6.25, 6.19]}], {"k": "numberline", "from": 6.1, "to": 6.3, "step": 0.01, "decimals": 2, "labels": [6.1, 6.15, 6.2, 6.25, 6.3], "marks": [6.15, 6.24, 6.25, 6.19]}),
        ([{"k": "zoomline", "n": "7.95", "from": "7.9", "to": "8.1", "levels": 2}, {"k": "numberline", "from": 7.9, "to": 8.1, "step": 0.01, "decimals": 2, "labels": [7.9, 7.95, 8.0, 8.05, 8.1], "marks": [7.95, 8.04]}], {"k": "numberline", "from": 7.9, "to": 8.1, "step": 0.01, "decimals": 2, "labels": [7.9, 7.95, 8.0, 8.05, 8.1], "marks": [7.95, 8.04]}),
    ],
    "exit": [
        ([{"k": "zoomline", "n": "6.51", "from": 6, "to": 7, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 6.5, "to": 6.6, "step": 0.01, "decimals": 2, "labels": [6.5, 6.55, 6.6], "marks": [6.51]}], {"k": "numberline", "from": 6.5, "to": 6.6, "step": 0.01, "decimals": 2, "labels": [6.5, 6.55, 6.6], "marks": [6.51]}),
        ([{"k": "zoomline", "n": "8.45", "from": 8, "to": 9, "levels": 2, "round": "0.1"}, {"k": "numberline", "from": 8.4, "to": 8.5, "step": 0.01, "decimals": 2, "labels": [8.4, 8.45, 8.5], "marks": [8.45]}], {"k": "numberline", "from": 8.4, "to": 8.5, "step": 0.01, "decimals": 2, "labels": [8.4, 8.45, 8.5], "marks": [8.45]}),
    ],
})
# ---- end best tools ----
