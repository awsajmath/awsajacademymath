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
    return nline(lo, lo + 1, step, label_list=[lo, lo + 0.5, lo + 1], mid=lo + 0.5, arrows=[(val, txt or f"{val:g}")], w=460, fs=34, dp=dp)


WARM4 = [
    calc("6 × 8 =", "48", "Multiplication facts", "fluency"),
    calc("40 × 3 =", "120", "Multiply by tens", "last week"),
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
        dict(q=wq("Is 9.2 closer to 9 or 10? Circle the number.") + f'<p class="frame">{pick("9", "10")}</p>', a="9",
             slide="Is 9.2 closer to 9 or 10? Circle the number."),
    ],
    intro=dict(
        vocab=[("round", "find the closest whole number"), ("whole number", "a number with no tenths: 12, 13"),
               ("halfway", "the middle: 12.5 is halfway between 12 and 13")],
        svg=rl(12, 12.3),
        rule="12.3 is between 12 and 13. It is before halfway (12.5), so it is closer to 12. Halfway (.5) rounds up.",
        stem="___ lies between ___ and ___. It is closer to ___, so ___ rounds to ___.",
    ),
    ido=[
        dict(prompt="Round 12.3 to the nearest whole number.", svg=rl(12, 12.3), work=fr("{B}"), a="12",
             notes="12.3 is between 12 and 13. 12.5 is halfway. 12.3 is before halfway, so it is closer to 12."),
        dict(prompt="Round 7.9 to the nearest whole number.", svg=rl(7, 7.9), work=fr("{B}"), a="8",
             notes="7.9 is between 7 and 8. It is after halfway (7.5), so it is closer to 8."),
        dict(prompt="Round 8.5 to the nearest whole number.", svg=rl(8, 8.5), work=fr("{B}"), a="9",
             notes="8.5 is exactly halfway. At halfway we round up: 9."),
    ],
    wedo=[
        dict(prompt="Round 4.6 to the nearest whole number.", svg=rl(4, 4.6), work=fr("{B}"), a="5"),
        dict(prompt="Round 6.97 to the nearest whole number.", svg=rl(6, 6.97, step=0.1), work=fr("{B}"), a="7"),
        dict(prompt="Tiny says: “5.2 rounds down to 4.” Circle True or False. Explain.", work=TF + fr("5.2: {B}"),
             a="False. 5.2 is between 5 and 6, closer to 5. Rounding down keeps 5."),
        dict(prompt="Round 3.28 to the nearest whole number. Circle it.", work=mc(["3", "4", "3.3"]), a="a) 3 (3.28 is less than 3.5)"),
    ],
    youdo=[
        dict(stars=1, prompt="Round 2.4 to the nearest whole number.", svg=rl(2, 2.4), work=fr("{B}"), a="2"),
        dict(stars=1, prompt="Round 15.8 to the nearest whole number.", svg=rl(15, 15.8), work=fr("{B}"), a="16"),
        dict(stars=1, prompt="Round to the nearest whole number.", work=frs("3.6: {B}", "10.2: {B}"), a="4; 10"),
        dict(stars=2, prompt="Circle all the numbers that round to 8.", work=mc(["7.5", "8.4", "8.5", "7.49"]), a="a) 7.5 and b) 8.4"),
        dict(stars=2, prompt="Round 3,086.157 to the nearest whole number.", work=big("{B}"), a="3,086 (1 tenth is less than 5 tenths)"),
        dict(stars=2, prompt="A book costs QR 12.75. Round it to the nearest riyal.", work=fr("QR {B}"), a="QR 13"),
        dict(stars=3, prompt="A number has 1 decimal place. It rounds to 6. Find the smallest and the largest number it can be.",
             work=frs("smallest: {B}", "largest: {B}"), a="5.5 and 6.4"),
        dict(stars=3, prompt="Rosie says: “9.5 rounds to 9. It is in the middle.” Circle True or False. Explain.", work=TF + fr("9.5: {B}"),
             a="False. 9.5 is halfway, and halfway rounds up: 10."),
    ],
    exit=[
        dict(wide=True, prompt="Round to the nearest whole number.", work=frs("6.4: {B}", "6.85: {B}"), a="6; 7"),
        dict(wide=True, prompt="Round 5.38 to the nearest whole number. Complete the sentence.", work=frs("5.38: {B}", "It is less than {B}."), a="5; 5.5"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Round 6.3 to the nearest whole number.", svg=rl(6, 6.3), work=fr("{B}"), a="6"),
    dict(stars=1, extra=True, prompt="Round 21.7 to the nearest whole number.", svg=rl(21, 21.7), work=fr("{B}"), a="22"),
    dict(stars=2, extra=True, prompt="Circle all the numbers that round to 5.", work=mc(["4.5", "5.5", "4.9", "5.09"]), a="a) 4.5, c) 4.9 and d) 5.09"),
    dict(stars=2, extra=True, prompt="A scarf costs QR 24.50. Round it to the nearest riyal.", work=fr("QR {B}"), a="QR 25 (halfway rounds up)"),
    dict(stars=3, extra=True, prompt="Sara says: “7.48 rounds to 8.” Circle True or False. Explain.", work=TF + fr("7.48: {B}"),
         a="False. 7.48 is less than 7.5, so it is closer to 7."),
]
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
    checks=["36 rounds to 40.", "The arrow is at 4.3.", "9.2 is closer to 9."],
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
    exits=["6.4 rounds to 6; 6.85 rounds to 7.", "5.38 rounds to 5: it is less than 5.5."],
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
        N("In this problem we find which is closer.", "9.2 is 2 tenths from 9 and 8 tenths from 10: closer to 9.", ["Count the gap to 9: 2.", "Count the gap to 10: 8.", "9."],
          "Frame: “9.2 is closer to 9.”", "Number line 9 to 10.", "Circling 10. Response: “Count the jumps to each end.”", tools=[NL(9, 10, 9.2)]),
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
        N("In this problem we round 6.3.", "6.3 is before halfway (6.5): 6.", ["6 and 7.", "Before halfway.", "6."], "Frame: “6.3 rounds to ___.”",
          "Count the tenths.", "Writing 7. Response: “Is 6.3 before or after 6.5?”", tell="“Find halfway first.”", tools=[NL(6, 7, 6.3)]),
        N("In this problem we round 21.7.", "21.7 is after halfway (21.5): 22.", ["21 and 22.", "After halfway.", "22."], "Frame: “21.7 rounds to ___.”",
          "Count the tenths.", "Writing 21. Response: “Which end is closer?”", tell="“Which whole number is closer?”", tools=[NL(21, 22, 21.7)]),
        N("In this problem we circle all that round to 5.", "★★ 4.5 is halfway: up to 5. 4.9 is after 4.5: 5. 5.09 is before 5.5: 5. 5.5 rounds up to 6.",
          ["Test each number.", "Find its 2 whole numbers and halfway.", "Circle 4.5, 4.9 and 5.09."], "Frame: “___ rounds to 5.”",
          "Number line from 4 to 6.", "Circling 5.5. Response: “Halfway rounds up: 6.”", tell="“Test every number.”",
          tools=[{"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6]}]),
        N("In this problem we round money.", "★★ QR 24.50 is exactly halfway between 24 and 25. Halfway rounds up: QR 25.", ["24 and 25.", "Halfway: round up.", "QR 25."],
          "Frame: “QR 24.50 is about QR ___.”", "Number line 24 to 25.", "Writing 24. Response: “What do we do at halfway?”", tell="“At halfway we round up.”",
          tools=[NL(24, 25, 24.5)]),
        N("In this problem we test Sara's answer.", "★★★ 7.48 is between 7 and 8. It is before halfway (7.5), so it rounds to 7. Do not round twice (7.48 to 7.5 to 8).",
          ["7 and 8.", "7.48 is less than 7.5.", "7. Circle False."], "Frame: “Sara is wrong because ___.”", "Number line 7 to 8; mark 7.48 and 7.5.",
          "Circling True. Response: “Is 7.48 more or less than 7.5? Look at the tenths: 4.”", tell="“Look only at the tenths digit.”",
          tools=[NL(7, 8, 7.48)], reveals="Avoids rounding twice."),
    ],
    "exit": [
        N("In this problem we round 2 numbers.", "6.4 is before 6.5: 6. 6.85 is after 6.5: 7.", ["6.4: 6.", "6.85: 7."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 6 for 6.85. Note it.", reveals="Uses halfway with 1 and 2 decimal places."),
        N("In this problem we explain a rounding.", "5.38 is less than 5.5, so it is closer to 5.", ["5.", "5.5."], "Read the frame aloud.",
          "Read aloud.", "Writing 4. Note it.", reveals="Justifies with halfway."),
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


def RW(p, val, ans, unit=""):
    """support for rounding the decimal val to the nearest whole number."""
    lo = int(val); hi = lo + 1; mid = lo + 0.5
    t = round((val - lo) * 10, 2)
    _sup(p, [NL(lo, hi, val), PVC(val), {"k": "decimalgrid", "shaded": round((val - lo) * 100)}],
         [f"1. Lay a strip from {lo} to {hi} cut into 10 tenths. Fold it in half: {mid:g} is halfway.",
          f"2. Put a counter on {val:g}: about {t:g} tenths from {lo}.", f"3. Which end is closer? {unit}{ans}."],
         [f"1. Draw a number line from {lo} to {hi}. Mark halfway: {mid:g}.", f"2. Mark {val:g}.", f"3. Write the closer whole number: {unit}{ans}."],
         f"“{val:g} is between {lo} and {hi}. The tenths tell us if it is past halfway. Halfway rounds up.”")


_sup(L["prereq"][0], [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [36]}],
     ["1. Strip from 30 to 40. Put a counter on 36.", "2. It is past 35: closer to 40."], ["1. Draw 30 to 40 with 35 marked.", "2. Mark 36."], "“36 is 4 from 40 and 6 from 30.”")
_sup(L["prereq"][1], [NL(4, 5, 4.3), {"k": "decimalgrid", "grid": 10, "shaded": 3}], ["1. Strip from 4 to 5 in 10 tenths.", "2. Count the tenths to the arrow: 3. It is 4.3."],
     ["1. Each mark is 1 tenth.", "2. 3 marks after 4: 4.3."], "“10 tenths make 1 whole, so each mark is 0.1.”")
RW(L["prereq"][2], 9.2, "9")
RW(L["ido"][0], 12.3, "12")
RW(L["ido"][1], 7.9, "8")
RW(L["ido"][2], 8.5, "9")
RW(L["wedo"][0], 4.6, "5")
RW(L["wedo"][1], 6.97, "7")
RW(L["wedo"][2], 5.2, "5")
RW(L["wedo"][3], 3.28, "3")
RW(L["youdo"][0], 2.4, "2")
RW(L["youdo"][1], 15.8, "16")
_sup(L["youdo"][2], [NL(3, 4, 3.6), NL(10, 11, 10.2)], ["1. Strip 3 to 4: 3.6 is past halfway: 4.", "2. Strip 10 to 11: 10.2 is before halfway: 10."],
     ["1. Draw 2 number lines with halfway.", "2. Mark each number."], "“The tenths digit tells us which side of halfway.”")
_sup(L["youdo"][3], [{"k": "numberline", "from": 7, "to": 9, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8, 8.5, 9], "marks": [7.5, 8.4, 8.5, 7.49]}],
     ["1. Strip from 7 to 9. Shade from 7.5 up to just before 8.5.", "2. Put a counter on each number. Circle those in the shade: 7.5, 8.4."],
     ["1. Draw 7 to 9. Mark 7.5 and 8.5.", "2. 7.5 rounds up to 8; 8.5 rounds up to 9; 7.49 is before 7.5."], "“From 7.5 to just below 8.5 rounds to 8.”")
_sup(L["youdo"][4], [PVC("3,086.157") | {"cols": ["Th", "H", "T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 3086, "to": 3087, "step": 0.1, "decimals": 1, "labels": [3086, 3086.5, 3087], "marks": [3086.157]}],
     ["1. Make 3,086.157 on a place value chart.", "2. Look at the tenths: 1. It is before 5 tenths: 3,086."],
     ["1. Draw 3,086 to 3,087 with halfway 3,086.5.", "2. 3,086.157 is before halfway."], "“Only the tenths digit decides for a whole number.”")
RW(L["youdo"][5], 12.75, "13", "QR ")
_sup(L["youdo"][6], [{"k": "numberline", "from": 5, "to": 7, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6, 6.5, 7], "marks": [5.5, 6.4]}],
     ["1. Strip from 5 to 7 in tenths.", "2. Put counters on 5.5 and 6.5: 5.5 rounds up to 6; 6.5 rounds up to 7.", "3. So from 5.5 to 6.4."],
     ["1. Shade 5.5 to 6.4.", "2. The ends are the smallest and largest."], "“Halfway below 6 rounds up to 6. Halfway above 6 rounds up past it.”")
RW(L["youdo"][7], 9.5, "10")
RW(L["youdo"][8], 6.3, "6")
RW(L["youdo"][9], 21.7, "22")
_sup(L["youdo"][10], [{"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6], "marks": [4.5, 5.5, 4.9, 5.09]}],
     ["1. Strip from 4 to 6. Shade from 4.5 up to just before 5.5.", "2. Put a counter on each number. Circle those in the shade: 4.5, 4.9, 5.09."],
     ["1. Draw 4 to 6. Mark 4.5 and 5.5.", "2. 4.5 rounds up to 5; 5.5 rounds up to 6; 4.9 and 5.09 are closer to 5."], "“From 4.5 to just below 5.5 rounds to 5.”")
RW(L["youdo"][11], 24.5, "25", "QR ")
RW(L["youdo"][12], 7.48, "7")
_sup(L["exit"][0], [NL(6, 7, 6.4), NL(6, 7, 6.85)], ["1. Strip 6 to 7: 6.4 is before halfway: 6.", "2. 6.85 is past halfway: 7."],
     ["1. Mark 6.4 and 6.85 on one number line from 6 to 7.", "2. Compare each with 6.5."], "“Before halfway: the whole number below. Past it: the one above.”")
RW(L["exit"][1], 5.38, "5")

_warm(L, [
    gd(intro="In this box we multiply 6 × 8.", point="6 × 8 is 6 groups of 8: 5 × 8 = 40 and 1 × 8 = 8 make 48.", steps=["5 × 8 = 40.", "1 more 8: 48."],
       ell="Frame: “6 times 8 is ___.”", tier2="Multiplication chart: column 6, down to row 8.", watch="Writing 42 or 56. Response: “5 eights, then 1 more eight.”",
       tools=[{"k": "multchart", "col": 6, "row": 8}],
       support=dict(concrete=["Make 6 rows of 8 counters.", "Split after 5 rows: 40 and 8."], visual=["Draw a 6 by 8 array split after 5 rows."],
                    say="“6 rows of 8 is 48.”", tools=[{"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}])),
    gd(intro="In this box we multiply 40 × 3.", point="40 is 4 tens. 4 tens × 3 = 12 tens = 120.", steps=["4 × 3 = 12.", "12 tens = 120."],
       ell="Frame: “40 times 3 is ___.”", tier2="Place value counters: 3 groups of 4 tens.", watch="Writing 12 or 1,200. Response: “4 tens times 3 is 12 tens.”",
       tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 120}, {"k": "equalgroups", "groups": 3, "each": 40, "total": 120}],
       support=dict(concrete=["Make 3 groups of 4 ten-counters.", "Count the tens: 12 tens. Exchange 10 tens for 1 hundred: 120."], visual=["Draw 3 groups of 4 tens.", "12 tens = 120."],
                    say="“The digits move one place to the left when we have 10 times as many.”", tools=[{"k": "equalgroups", "groups": 3, "each": 40, "total": 120}])),
    gd(intro="In this box we compare 0.45 and 0.5.", point="0.5 is 50 hundredths. 45 hundredths is less than 50 hundredths, so 0.45 < 0.5.",
       steps=["Write 0.5 as 0.50.", "Compare 45 and 50 hundredths.", "Write <."], ell="Frame: “0.45 is less than 0.5.”", tier2="Decimal grids for both.",
       watch="Writing > because 45 > 5. Response: “Write both with 2 decimal places.”", tools=[{"k": "decimalgrid", "shaded": 45}, {"k": "decimalgrid", "shaded": 50}],
       support=dict(concrete=["Shade 45 squares on one hundred grid and 50 on another.", "Compare: 50 is more."], visual=["Mark 0.45 and 0.50 on a number line from 0 to 1."],
                    say="“Same number of decimal places makes it easy to compare.”", tools=[{"k": "numberline", "from": 0, "to": 1, "step": 0.05, "decimals": 2, "labels": [0, 0.5, 1], "marks": [0.45, 0.5]}])),
    gd(intro="In this box we round 6,481 to the nearest 100.", point="6,481 is between 6,400 and 6,500. It is past 6,450, so it rounds to 6,500.",
       steps=["Find 6,400 and 6,500.", "Halfway is 6,450.", "6,481 is past it: 6,500."], ell="Frame: “6,481 is closer to ___.”", tier2="Number line 6,400 to 6,500.",
       watch="Writing 6,400 or 6,000. Response: “Nearest 100: look at the tens digit.”", tools=[{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6481]}],
       support=dict(concrete=["Put a counter at 6,481 on a strip from 6,400 to 6,500.", "Which end is closer?"], visual=["Draw the number line with 6,450 marked. Mark 6,481."],
                    say="“Past halfway rounds up.”", tools=[{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6481]}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "row": 8}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 120}, {"k": "arrowcards", "n": 120, "split": True}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": "ends", "marks": [120]}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.05, "decimals": 2, "labels": [0, 0.5, 1], "marks": [0.45, 0.5]}],
        [{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6481]}, {"k": "pvchart", "digits": 6481}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [36]}, {"k": "pvchart", "digits": "36"}],
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}, {"k": "zoomline", "n": "4.3", "from": 4, "to": 5, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 3}],
        [{"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.2]}, {"k": "zoomline", "n": "9.2", "from": 9, "to": 10, "levels": 1}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 9.2}],
    ],
    "ido": [
        [{"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": [12, 12.5, 13], "marks": [12.3]}, {"k": "zoomline", "n": "12.3", "from": 12, "to": 13, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 12.3}],
        [{"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.9]}, {"k": "zoomline", "n": "7.9", "from": 7, "to": 8, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 7.9}],
        [{"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.5]}, {"k": "zoomline", "n": "8.5", "from": 8, "to": 9, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 8.5}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.6]}, {"k": "zoomline", "n": "4.6", "from": 4, "to": 5, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 4.6}],
        [{"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.97]}, {"k": "zoomline", "n": "6.97", "from": 6, "to": 7, "levels": 2, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 6.97}],
        [{"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6], "marks": [5.2]}, {"k": "zoomline", "n": "5.2", "from": 5, "to": 6, "levels": 1}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 5.2}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.28]}, {"k": "zoomline", "n": "3.28", "from": 3, "to": 4, "levels": 2, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 3.28}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": [2, 2.5, 3], "marks": [2.4]}, {"k": "zoomline", "n": "2.4", "from": 2, "to": 3, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 2.4}],
        [{"k": "numberline", "from": 15, "to": 16, "step": 0.1, "decimals": 1, "labels": [15, 15.5, 16], "marks": [15.8]}, {"k": "zoomline", "n": "15.8", "from": 15, "to": 16, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 15.8}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.6]}, {"k": "zoomline", "n": "3.6", "from": 3, "to": 4, "levels": 1}],
        [{"k": "numberline", "from": 7, "to": 9, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8, 8.5, 9], "marks": [7.5, 8.4, 8.5, 7.49]}, {"k": "zoomline", "n": "7.5", "from": 7, "to": 9, "levels": 1}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h", "th"], "digits": "3,086.157"}, {"k": "numberline", "from": 3086, "to": 3087, "step": 0.1, "decimals": 1, "labels": [3086, 3086.5, 3087], "marks": [3086.157]}],
        [{"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": [12, 12.5, 13], "marks": [12.75]}, {"k": "zoomline", "n": "12.75", "from": 12, "to": 13, "levels": 2}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 12.75}],
        [{"k": "numberline", "from": 5, "to": 7, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6, 6.5, 7], "marks": [5.5, 6.4]}, {"k": "zoomline", "n": "5.5", "from": 5, "to": 7, "levels": 1}],
        [{"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.5]}, {"k": "zoomline", "n": "9.5", "from": 9, "to": 10, "levels": 1}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 9.5}],
        [{"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.3]}, {"k": "zoomline", "n": "6.3", "from": 6, "to": 7, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 6.3}],
        [{"k": "numberline", "from": 21, "to": 22, "step": 0.1, "decimals": 1, "labels": [21, 21.5, 22], "marks": [21.7]}, {"k": "zoomline", "n": "21.7", "from": 21, "to": 22, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 21.7}],
        [{"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6], "marks": [4.5, 5.5, 4.9, 5.09]}, {"k": "zoomline", "n": "4.5", "from": 4, "to": 6, "levels": 1}],
        [{"k": "numberline", "from": 24, "to": 25, "step": 0.1, "decimals": 1, "labels": [24, 24.5, 25], "marks": [24.5]}, {"k": "zoomline", "n": "24.5", "from": 24, "to": 25, "levels": 1, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 24.5}],
        [{"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.48]}, {"k": "zoomline", "n": "7.48", "from": 7, "to": 8, "levels": 2, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 7.48}],
    ],
    "exit": [
        [{"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.4]}, {"k": "zoomline", "n": "6.4", "from": 6, "to": 7, "levels": 1}],
        [{"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6], "marks": [5.38]}, {"k": "zoomline", "n": "5.38", "from": 5, "to": 6, "levels": 2, "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 5.38}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 40, "total": 120}, {"k": "equalgroups", "groups": 3, "each": 40, "total": 120}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.05, "decimals": 2, "labels": [0, 0.5, 1], "marks": [0.45, 0.5]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.05, "decimals": 2, "labels": [0, 0.5, 1], "marks": [0.45, 0.5]}),
        ({"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6481]}, {"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6481]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [36]}, {"k": "pvchart", "digits": "36"}),
        ([{"k": "zoomline", "n": "4.3", "from": 4, "to": 5, "levels": 1}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}], {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}),
        ([{"k": "zoomline", "n": "9.2", "from": 9, "to": 10, "levels": 1}, {"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.2]}], {"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.2]}),
    ],
    "ido": [
        ([{"k": "zoomline", "n": "12.3", "from": 12, "to": 13, "levels": 1, "round": "1"}, {"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": [12, 12.5, 13], "marks": [12.3]}], {"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": [12, 12.5, 13], "marks": [12.3]}),
        ([{"k": "zoomline", "n": "7.9", "from": 7, "to": 8, "levels": 1, "round": "1"}, {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.9]}], {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.9]}),
        ([{"k": "zoomline", "n": "8.5", "from": 8, "to": 9, "levels": 1, "round": "1"}, {"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.5]}], {"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.5]}),
    ],
    "wedo": [
        ([{"k": "zoomline", "n": "4.6", "from": 4, "to": 5, "levels": 1, "round": "1"}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.6]}], {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.6]}),
        ([{"k": "zoomline", "n": "6.97", "from": 6, "to": 7, "levels": 2, "round": "1"}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.97]}], {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.97]}),
        ([{"k": "zoomline", "n": "5.2", "from": 5, "to": 6, "levels": 1}, {"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6], "marks": [5.2]}], {"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6], "marks": [5.2]}),
        ([{"k": "zoomline", "n": "3.28", "from": 3, "to": 4, "levels": 2, "round": "1"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.28]}], {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.28]}),
    ],
    "youdo": [
        ([{"k": "zoomline", "n": "2.4", "from": 2, "to": 3, "levels": 1, "round": "1"}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": [2, 2.5, 3], "marks": [2.4]}], {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": [2, 2.5, 3], "marks": [2.4]}),
        ([{"k": "zoomline", "n": "15.8", "from": 15, "to": 16, "levels": 1, "round": "1"}, {"k": "numberline", "from": 15, "to": 16, "step": 0.1, "decimals": 1, "labels": [15, 15.5, 16], "marks": [15.8]}], {"k": "numberline", "from": 15, "to": 16, "step": 0.1, "decimals": 1, "labels": [15, 15.5, 16], "marks": [15.8]}),
        ({"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.6]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.6]}),
        ([{"k": "zoomline", "n": "7.5", "from": 7, "to": 9, "levels": 1}, {"k": "numberline", "from": 7, "to": 9, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8, 8.5, 9], "marks": [7.5, 8.4, 8.5, 7.49]}], {"k": "numberline", "from": 7, "to": 9, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8, 8.5, 9], "marks": [7.5, 8.4, 8.5, 7.49]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h", "th"], "digits": "3,086.157"}, {"k": "numberline", "from": 3086, "to": 3087, "step": 0.1, "decimals": 1, "labels": [3086, 3086.5, 3087], "marks": [3086.157]}),
        ([{"k": "zoomline", "n": "12.75", "from": 12, "to": 13, "levels": 2}, {"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": [12, 12.5, 13], "marks": [12.75]}], {"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": [12, 12.5, 13], "marks": [12.75]}),
        ([{"k": "zoomline", "n": "5.5", "from": 5, "to": 7, "levels": 1}, {"k": "numberline", "from": 5, "to": 7, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6, 6.5, 7], "marks": [5.5, 6.4]}], {"k": "numberline", "from": 5, "to": 7, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6, 6.5, 7], "marks": [5.5, 6.4]}),
        ([{"k": "zoomline", "n": "9.5", "from": 9, "to": 10, "levels": 1}, {"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.5]}], {"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.5]}),
        ([{"k": "zoomline", "n": "6.3", "from": 6, "to": 7, "levels": 1, "round": "1"}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.3]}], {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.3]}),
        ([{"k": "zoomline", "n": "21.7", "from": 21, "to": 22, "levels": 1, "round": "1"}, {"k": "numberline", "from": 21, "to": 22, "step": 0.1, "decimals": 1, "labels": [21, 21.5, 22], "marks": [21.7]}], {"k": "numberline", "from": 21, "to": 22, "step": 0.1, "decimals": 1, "labels": [21, 21.5, 22], "marks": [21.7]}),
        ([{"k": "zoomline", "n": "4.5", "from": 4, "to": 6, "levels": 1}, {"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6], "marks": [4.5, 5.5, 4.9, 5.09]}], {"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6], "marks": [4.5, 5.5, 4.9, 5.09]}),
        ([{"k": "zoomline", "n": "24.5", "from": 24, "to": 25, "levels": 1, "round": "1"}, {"k": "numberline", "from": 24, "to": 25, "step": 0.1, "decimals": 1, "labels": [24, 24.5, 25], "marks": [24.5]}], {"k": "numberline", "from": 24, "to": 25, "step": 0.1, "decimals": 1, "labels": [24, 24.5, 25], "marks": [24.5]}),
        ([{"k": "zoomline", "n": "7.48", "from": 7, "to": 8, "levels": 2, "round": "1"}, {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.48]}], {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.48]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.4]}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.4]}),
        ([{"k": "zoomline", "n": "5.38", "from": 5, "to": 6, "levels": 2, "round": "1"}, {"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6], "marks": [5.38]}], {"k": "numberline", "from": 5, "to": 6, "step": 0.1, "decimals": 1, "labels": [5, 5.5, 6], "marks": [5.38]}),
    ],
})
# ---- end best tools ----
