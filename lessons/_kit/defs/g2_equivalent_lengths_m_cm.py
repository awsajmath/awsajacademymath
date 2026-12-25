"""G2 · Equivalent lengths (metres and centimetres). WRM Y3 Spring Block 2 (Length and perimeter) Step 5.
Sources: the step's teaching slides (double number line m and cm, 1 m = 100 cm bar models, 150 cm = 1 m 50 cm,
break apart 316 cm = 300 cm + 16 cm) and worksheet, plus its Guide D teaching guide. Pictures (defs/_yb32.py): a
double number line (m above, cm below), 1 m bars each marked 100 cm, part-whole models. Title keeps the site's
spelling; student text uses US spelling (meter, centimeter). CCSS test formats: true or false, circle all that apply,
a 2-step word problem with a working grid."""
from lessons import BOX, choices
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._yb15 import track
from defs._yb32 import dnl, mbars, nobreak
import svg

TF = choices(["True", "False"])
CV = lambda rows: {"k": "convert", "pair": "m-cm", "rows": rows}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
MS = {"k": "ruler", "unit": "cm", "length": 30}

L = dict(
    id="G2_Equivalent_lengths_m_and_cm", warm_h=30, check_h=46,
    tools=["convert", "ruler", "numberline", "partwhole"],
    grade="Grade 2",
    title="Equivalent lengths (meters and centimeters)",
    slug="g2-equivalent-lengths-metres-and-centimetres",  # old title "Equivalent lengths (metres and centimetres)" (UK spelling): the slug keeps the live URL
    ican="I can change meters to centimeters and centimeters to meters.",
    ccss="2.MD.A.1, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 5",
    student_intro="In this lesson we will change meters to centimeters. 1 m = 100 cm.",
    warm4=[
        W(big("12 − 5 ="), "7", "12 − 5 = ___", "Subtract facts", "fluency", calc=True),
        W(f'Complete.{fr(f"1 cm = {BOX} mm")}', "10", "1 cm = ___ mm", "Length", "last week"),
        W(big("45 + 30 ="), "75", "45 + 30 = ___", "Add 10s", "last month", calc=True),
        W(f'Count in 100s.{vis(track(["300", "400", "500", ""], w=74, h=60, fs=26))}', "600", "Count in 100s: 300, 400, 500, ___",
          "Place value", "last term"),
    ],
    prereq=[
        dict(q=f'Write how many cm are in 1 m.{fr(f"{BOX} cm")}', a="100", slide="1 m = ___ cm"),
        dict(q=f'Complete.{vis(svg.part_whole(145, [100, None], r=30))}', a="45", slide="145 is 100 and ___"),
        dict(q=big("4 × 100 ="), a="400", slide="4 × 100 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("equivalent", "the same length, written in a different way"), ("meter", "a long unit (m): 1 m = 100 cm"),
               ("centimeter", "a small unit (cm)")],
        svg=mbars(3),
        rule="1 m = 100 cm. Meters to centimeters: × 100. Centimeters to meters: ÷ 100.",
        stem="1 m is equivalent to 100 cm, so ___ m = ___ cm.",
    ),
    ido=[
        dict(prompt="Each bar is 1 m. Find 3 m in cm.", svg=mbars(3), work=fr(f"3 m = {BOX} cm"), a="300 cm",
             notes="Point to each bar: “1 m is 100 cm.” Count in 100s: 100, 200, 300. SAY: “3 m is equivalent to 300 cm.”"),
        dict(prompt="Use the double number line. Find 700 cm in m.", wide=True,
             svg=dnl([str(i) for i in range(8)], [str(100 * i) for i in range(8)], "m", "cm"), work=fr(f"700 cm = {BOX} m"), a="7 m",
             notes="Meters above, centimeters below: the same length. Find 700 cm on the bottom; read the top: 7 m. ÷ 100."),
        dict(prompt="Break apart 316 cm. Write it in m and cm.", svg=svg.part_whole(316, [300, 16], r=36),
             work=fr(f"316 cm = {BOX} m {BOX} cm"), a="3 m 16 cm",
             notes="316 is 300 and 16. 300 cm = 3 m. So 316 cm = 3 m 16 cm. SAY: “Split off the hundreds, not 100 + 10 + 6.”"),
    ],
    wedo=[
        dict(prompt="Each bar is 1 m. Find 4 m in cm.", svg=mbars(4, uw=110, fs=22), work=fr(f"4 m = {BOX} cm"), a="400 cm",
             notes="Partners count the bars in 100s: 100, 200, 300, 400."),
        dict(prompt="1 m and half a meter. Find the length in cm.", svg=mbars(1, part=(0.5, "50 cm")), work=fr(f"1 m 50 cm = {BOX} cm"), a="150 cm",
             notes="ASK: “Half of 100?” (50). SAY: “Half a meter is 50 cm, not 5 cm.” 100 + 50 = 150 cm."),
        dict(prompt="Find 2 m 45 cm in cm.", svg=svg.part_whole(None, [200, 45], r=36), work=fr(f"2 m 45 cm = {BOX} cm"), a="245 cm",
             notes="2 m = 200 cm. Put the parts together: 200 + 45 = 245 cm."),
        dict(prompt="Dana says 5 m = 50 cm. Is Dana right? Circle Yes or No.", work=choices(["Yes", "No"]) + fr(f"5 m = {BOX} cm"), a="No. 5 m = 500 cm",
             notes="ASK: “How many cm in 1 m?” (100). “So 5 m?” Count in 100s: 500. Dana used 10, not 100."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the double number line.", wide=True,
             svg=dnl([str(i) for i in range(6)], [str(100 * i) for i in range(6)], "m", "cm", blanks=(2, 4)), work="", a="200 · 400"),
        dict(stars=1, prompt="Complete.", work=big(f"6 m = {BOX} cm"), a="600", calc=False),
        dict(stars=1, prompt="Complete.", work=big(f"500 cm = {BOX} m"), a="5", calc=False),
        dict(stars=2, prompt="Complete.", work=big("4 m 20 cm =") + fr(f"{BOX} cm"), a="420", calc=False),
        dict(stars=2, prompt="Complete.", work=big("380 cm =") + fr(f"{BOX} m {BOX} cm"), a="3 m 80 cm", calc=False),
        dict(stars=2, prompt="Circle True or False.", work=big("1 m 5 cm = 150 cm") + TF, a="False. 1 m 5 cm = 105 cm"),
        dict(stars=3, prompt="Circle all that equal 2 m.", work=choices(["200 cm", "20 cm", "1 m 100 cm", "2 cm"]), a="200 cm and 1 m 100 cm"),
        dict(stars=3, work=True, multistep=True, prompt="A rope is 3 m long. Ali cuts off 120 cm. Find how many cm are left.",
             a="3 m = 300 cm · 300 − 120 = 180 cm"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr(f"9 m = {BOX} cm"), a="900 cm"),
        dict(wide=True, prompt="Complete.", work=fr(f"265 cm = {BOX} m {BOX} cm"), a="2 m 65 cm"),
    ],
)

nobreak(L)
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 5 · Equivalent lengths (meters and centimeters)"
L["guide_url"] = "https://drive.google.com/file/d/1HbEpmUyxp9VPuz8IpUA4Vx8soM-oiaXC/view"
L["guide"] = guide(
    one="Equivalent means the same length; 1 m = 100 cm lets us change meters to centimeters (× 100) and back (÷ 100): “1 m is equivalent to 100 cm, so ___ m = ___ cm.”",
    dnm="break apart into the hundreds and the rest (316 = 300 + 16 = 3 m 16 cm), not 300 + 10 + 6. Half a meter is 50 cm, not 5 cm.",
    model="1 m bars each marked 100 cm, a double number line (m above, cm below) and a part-whole model.",
    avoid="Millimeters (next lesson). A “move the decimal point” trick. Decimals (1.5 m).",
    strands=["subtract facts", "length facts", "add 10s", "count in 100s"],
    checks=["1 m = 100 cm.", "Break apart into 100 and the rest: 145 = 100 + 45.", "4 × 100 = 400."],
    gate="if 1 m = 100 cm is not automatic, stay here: lay a meter stick beside 100 cm on a tape. Count in 100s first (instructional assistant pre-teach).",
    vocab=[("equivalent", "the same length, written another way"), ("meter", "a long unit: 1 m = 100 cm"), ("centimeter", "a small unit (cm)")],
    words=["“How many cm in 1 m?”", "“Equivalent means equal.”", "“Split off the hundreds. How many meters is that?”", "“Half of 100 cm?”"],
    routine="Say 1 m = 100 cm, show the bars or the line, count in 100s, say the stem, write it. Choral, partner, alone.",
    route=["3 m = 300 cm with 3 bars.", "700 cm = 7 m on the double number line.", "316 cm = 3 m 16 cm with a part-whole model."],
    ido_watch=["<b>Uses 10, not 100</b> (3 m = 30 cm): “Count the bars in 100s.”", "<b>316 = 300 + 10 + 6</b>: “Split off the hundreds only.”"],
    talk="Partner A says the meters, partner B says the centimeters (“2 m is 200 cm”). Swap.",
    wedo_watch=["<b>Half a meter = 5 cm</b>: “Half of 100 is 50.”", "<b>Agrees with Dana</b> (5 m = 50 cm): “How many cm in 1 m?”"],
    stuck="Give a 100 cm strip for each meter. Count the strips, then count in 100s.",
    indep="Check every student's first ★ problem within 2 minutes. Meter sticks and 100 cm strips on the tables.",
    skip="Protect: whole meters to cm and back. Leave the circle-all and rope problems until 1 m = 100 cm is secure.",
    exits=["9 m = 900 cm. Shows: × 100 for whole meters.", "265 cm = 2 m 65 cm. Shows: breaks apart into the hundreds and the rest."],
    show="“Ali says 2 m 5 cm = 250 cm. Is Ali right?” (No: 200 + 5 = 205 cm.)",
    stems="“1 m is equivalent to 100 cm, so ___ m = ___ cm.” · “___ cm is ___ m and ___ cm.”",
    support="Meter sticks, 100 cm paper strips, a double number line, part-whole mats.")
L["warm_guide"] = warm_guide(["subtract facts", "length facts", "add 10s", "count in 100s"],
                             "Read the boxes aloud. Have a cm and mm ruler and base 10 on the table.")
L["learn_guide"] = gd(intro="In this lesson we will change meters to centimeters.",
    point="1 m and 100 cm are the same length: equivalent. Each meter is 100 cm, so we count the meters in 100s.",
    ell="Pre-teach 3 words: equivalent, meter, centimeter. Hold a meter stick: “1 meter.” Point to 100 on it: “100 centimeters.” Gesture: equal sign with two hands.",
    student="“1 m is equivalent to 100 cm, so ___ m = ___ cm.” Choral, partner, alone.",
    tier2="Lay 100 cm strips end to end: 3 strips = 3 m = 300 cm.",
    watch="Students who use 10. Response: “1 m is 100 cm. Look at the meter stick.”")

finish(L, {
    "prereq": [
        N("In this problem we write 1 m in cm.", "1 m = 100 cm: the meter stick has 100 cm marks.", ["Look at a meter stick.", "It ends at 100 cm.", "Write 100."],
          "Frame: “1 m is ___ cm.”", "Show a meter stick and a 1 cm cube.", "Writing 10. Response: “Look at the end of the meter stick.”", tools=[MS],
          stuck="Gate: if this is not secure, stay here with a meter stick."),
        N("In this problem we break apart 145 into 100 and the rest.", "145 is 100 and 45. This split gives meters and centimeters.",
          ["The whole is 145.", "One part is 100.", "145 − 100 = 45."], "Frame: “145 is 100 and ___.”", "Base 10: 1 flat and 4 rods 5 cubes.",
          "Writing 40 and 5. Response: “The other part is all the rest: 45.”", tools=[PW(145, [100, "?"])]),
        N("In this problem we find 4 × 100.", "4 hundreds = 400. 4 m will be 400 cm.", ["Count in 100s 4 times.", "100, 200, 300, 400.", "Write 400."],
          "Frame: “4 hundreds is ___.”", "4 base 10 flats.", "Writing 40. Response: “4 hundreds, not 4 tens.”", tools=[{"k": "pvchart", "digits": 400}]),
    ],
    "ido": [
        N("In this problem we find 3 m in cm.", "Each meter is 100 cm, so 3 m = 3 × 100 = 300 cm.", ["Point to each bar: 100 cm.", "Count: 100, 200, 300.", "Write 300 cm."],
          "Frame: “3 m is equivalent to ___ cm.”", "3 meter sticks end to end.", "Writing 30. Response: “Each bar is 100 cm.”", tools=[CV([3])],
          say="“1 m is 100 cm. Count the bars in 100s.”", student="“3 m is equivalent to 300 cm.”"),
        N("In this problem we find 700 cm in m on a double number line.", "Each mark is the same length in m (top) and cm (bottom): 700 cm = 7 m.",
          ["Find 700 cm on the bottom.", "Read the top: 7.", "Write 7 m."], "Frame: “700 cm is ___ m.”", "Point and slide a finger up from 700 to 7.",
          "Writing 70. Response: “How many 100s in 700?”", tools=[CV([7])], student="“700 cm = 7 m.”"),
        N("In this problem we break apart 316 cm into m and cm.", "316 = 300 + 16. 300 cm = 3 m, so 316 cm = 3 m 16 cm.",
          ["Split 316 into 300 and 16.", "300 cm = 3 m.", "Write 3 m 16 cm."], "Frame: “316 cm is ___ m and ___ cm.”",
          "Base 10: 3 flats are 3 m.", "Writing 31 m 6 cm. Response: “How many full hundreds?”", tools=[PW(316, [300, 16])]),
    ],
    "wedo": [
        N("In this problem we find 4 m in cm.", "4 × 100 = 400 cm.", ["Count the bars in 100s.", "Write 400 cm."], "Partners count together.", "4 strips.",
          "Writing 40. Response: “Each bar is 100 cm.”", tools=[CV([4])]),
        N("In this problem we find 1 m 50 cm in cm.", "Half a meter is half of 100 cm: 50 cm. 100 + 50 = 150 cm.", ["1 m = 100 cm.", "Half a meter = 50 cm.", "100 + 50 = 150."],
          "Fold a 100 cm strip in half. Frame: “Half a meter is ___ cm.”", "Fold a real strip.", "Writing 105. Response: “Half of 100?”", tools=[MS]),
        N("In this problem we find 2 m 45 cm in cm.", "2 m = 200 cm. Join the parts: 200 + 45 = 245 cm.", ["2 m = 200 cm.", "200 + 45 = 245."],
          "Frame: “2 m 45 cm is ___ cm.”", "2 flats and 4 rods 5 cubes.", "Writing 2,045. Response: “2 m is 200, not 2,000.”", tools=[PW("?", [200, 45])]),
        N("In this problem we check Dana: 5 m = 50 cm.", "1 m = 100 cm, so 5 m = 500 cm. Dana used 10.", ["1 m = 100 cm.", "5 × 100 = 500.", "Circle No."],
          "Frame: “Dana is not right because ___.”", "5 meter strips.", "Agreeing with Dana. Response: “Is a door 50 cm tall?”", tools=[CV([5])]),
    ],
    "youdo": [
        N("In this problem we complete a double number line.", "Each meter adds 100 cm: 2 m = 200 cm, 4 m = 400 cm.", ["1. Read the m above.", "2. Count in 100s.", "3. Write 200 and 400."],
          "Frame: “___ m is ___ cm.”", "Count meter strips.", "Writing 20, 40. Response: “Count in 100s.”", tell="“Count in 100s.”", tools=[CV([2, 4])]),
        N("In this problem we write 6 m in cm.", "6 × 100 = 600 cm.", ["1. 1 m = 100 cm.", "2. 6 hundreds = 600.", "3. Write 600."], "Frame: “6 m = ___ cm.”",
          "Use the double number line.", "Writing 60. Response: “100 in each meter.”", tell="“Each meter is 100 cm.”", tools=[CV([6])]),
        N("In this problem we write 500 cm in m.", "500 = 5 hundreds, so 5 m.", ["1. How many 100s in 500?", "2. 5.", "3. Write 5."], "Frame: “500 cm = ___ m.”",
          "Use the double number line.", "Writing 50. Response: “How many hundreds?”", tell="“Count the hundreds.”", tools=[CV([5])]),
        N("In this problem we write 4 m 20 cm in cm.", "4 m = 400 cm. 400 + 20 = 420 cm.", ["1. 4 m = 400 cm.", "2. 400 + 20 = 420."], "Frame: “4 m 20 cm = ___ cm.”",
          "Part-whole mat: 400 and 20.", "Writing 4,020 or 42. Response: “4 m is 400 cm.”", tell="“Change the meters first.”", tools=[PW("?", [400, 20])]),
        N("In this problem we write 380 cm in m and cm.", "380 = 300 + 80. 300 cm = 3 m: 3 m 80 cm.", ["1. Split 380: 300 and 80.", "2. 300 cm = 3 m.", "3. Write 3 m 80 cm."],
          "Frame: “380 cm is ___ m and ___ cm.”", "Base 10: 3 flats, 8 rods.", "Writing 38 m. Response: “How many full hundreds?”", tell="“Split off the hundreds.”",
          tools=[PW(380, [300, 80])]),
        N("In this problem we decide true or false: 1 m 5 cm = 150 cm.", "1 m 5 cm = 100 + 5 = 105 cm, not 150. False.", ["1. 1 m = 100 cm.", "2. 100 + 5 = 105.", "3. Circle False."],
          "Frame: “It is false because ___.”", "Meter stick plus 5 cm.", "Circling True (reads 5 as 50). Response: “5 cm or 50 cm?”", tell="“Work it out first.”",
          tools=[PW("?", [100, 5])]),
        N("In this problem we circle all that equal 2 m.", "2 m = 200 cm. 1 m 100 cm = 100 + 100 = 200 cm too.", ["1. 2 m = 200 cm.", "2. Check each card in cm.", "3. Circle 200 cm and 1 m 100 cm."],
          "Frame: “___ equals 2 m.”", "Two meter sticks.", "Circling 20 cm. Response: “Is 20 cm as long as 2 meter sticks?”", tell="“More than one is right.”",
          tools=[CV([2])], reveals="Recognizes equivalent forms."),
        N("In this problem we solve a 2-step rope problem.", "Change 3 m to 300 cm first, then subtract: 300 − 120 = 180 cm.", ["1. 3 m = 300 cm.", "2. 300 − 120 = 180.", "3. Write 180 cm."],
          "Pre-teach “cuts off”: act it out with a strip. Frame: “___ cm are left.”", "Draw a bar on the grid: 300 cm, cut 120 cm.",
          "Writing 3 − 120. Response: “Same unit first: change 3 m to cm.”", tell="“2 steps: change the unit, then subtract.”", tools=[CV([3])],
          reveals="Converts before subtracting."),
    ],
    "exit": [
        N("In this problem we write 9 m in cm.", "9 × 100 = 900 cm.", ["9 m = 900 cm."], "Read the prompt aloud once.", "No help: this is the check.",
          "Writing 90. Note it.", tools=[CV([9])], reveals="Whole meters to cm."),
        N("In this problem we write 265 cm in m and cm.", "265 = 200 + 65: 2 m 65 cm.", ["Split 265: 200 and 65.", "2 m 65 cm."], "Frame: “265 cm is ___ m and ___ cm.”",
          "Part-whole mat allowed.", "Writing 26 m 5 cm. Note it: reteach breaking apart.", tools=[PW(265, [200, 65])], reveals="Breaks apart into m and cm."),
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


NLM = lambda to, marks: {"k": "numberline", "from": 0, "to": to, "step": 100, "labels": "all", "marks": marks}
M2C = lambda m: _S([f"Lay {m} meter sticks (or 100 cm strips) end to end.", "Count in 100s, one stick at a time."],
                   [f"Draw {m} bars, write 100 cm on each.", f"Count in 100s: {', '.join(str(100 * i) for i in range(1, m + 1))}."],
                   "“Each meter is 100 cm.”", [CV([m]), NLM(100 * m, [100 * m])])
C2M = lambda c: _S([f"Lay 100 cm strips along a {c} cm line.", f"Count the strips: {c // 100}."], [f"Draw a double number line: m above, cm below.", f"Find {c} cm. Read the m above."],
                   "“Every 100 cm is 1 meter.”", [CV([c // 100]), NLM(c, [c])])
SPLIT = lambda w, h, r: _S([f"Build {w} with base 10: {h // 100} flats and the rest.", f"Each flat is 100 cm = 1 m.", f"The rest is {r} cm."],
                          [f"Draw a part-whole model: {w} = {h} + {r}.", f"{h} cm = {h // 100} m."], "“Split off the hundreds: they are the meters.”", [PW(w, [h, r])])
JOIN = lambda m, r: _S([f"Lay {m} meter sticks, then a {r} cm strip.", f"Count: 100s, then add {r}."], [f"Draw a part-whole model: {100 * m} and {r}.", f"Add: {100 * m + r} cm."],
                       "“Change the meters to cm. Then add the cm.”", [PW("?", [100 * m, r])])
_add_support(L, {
    "prereq": [
        _S(["Hold a meter stick.", "Point to 0, then to the end: 100 cm."], ["Draw a long bar.", "Write 0 at one end, 100 cm at the other."], "“1 meter is 100 centimeters.”", [MS, CV([1])]),
        _S(["Build 145 with 1 flat, 4 rods, 5 cubes.", "Take the flat away: 45 is left."], ["Draw a part-whole model.", "145 − 100 = 45."], "“145 is 100 and 45.”", [PW(145, [100, "?"])]),
        _S(["Put out 4 hundred flats.", "Count in 100s: 400."], ["Draw 4 squares.", "Write 100 in each. Count: 400."], "“4 hundreds is 400.”", [{"k": "pvchart", "digits": 400}]),
    ],
    "ido": [M2C(3), C2M(700), SPLIT(316, 300, 16)],
    "wedo": [M2C(4),
             _S(["Lay a meter stick and fold a 100 cm strip in half.", "Add the half: 100 + 50."], ["Draw a 1 m bar and half a bar.", "Label 100 cm and 50 cm."],
                "“Half of 100 cm is 50 cm.”", [PW("?", [100, 50]), MS]),
             JOIN(2, 45),
             M2C(5)],
    "youdo": [_S(["Lay 5 meter sticks along a line.", "Under each meter write its cm: 100, 200 ..."], ["Draw the double number line.", "Count in 100s under 2 m and 4 m."],
                 "“Each meter adds 100 cm.”", [CV([2, 4]), NLM(500, [200, 400])]),
              M2C(6), C2M(500), JOIN(4, 20), SPLIT(380, 300, 80),
              _S(["Lay a meter stick, then a 5 cm strip.", "Count: 100 + 5 = 105."], ["Draw a part-whole model: 100 and 5.", "105, not 150."], "“5 cm is 5, not 50.”", [PW("?", [100, 5])]),
              _S(["Lay 2 meter sticks: 200 cm.", "Check each card against them."], ["Write each card in cm.", "Ring the ones that make 200."], "“2 m is 200 cm.”", [CV([1, 2])]),
              _S(["Lay 3 meter sticks: 300 cm.", "Cut off 120 cm of string.", "Measure what is left: 180 cm."], ["Draw a bar of 300 cm.", "Mark 120 cm cut off.", "300 − 120 = 180."],
                 "“Same unit first. Then subtract.”", [{"k": "barmodel", "mode": "partwhole", "whole": 300, "parts": [120, "?"], "unit": "cm", "answer": 180}])],
    "exit": [M2C(9), SPLIT(265, 200, 65)],
})

L["warm4_guides"] = [
    _G26(intro="In this box we subtract 5 from 12.", steps=["Take 2 to get to 10.", "Take 3 more: 7.", "Write 7."], point="12 − 5: break 5 into 2 and 3 so we stop at 10 first.",
         ell="Frame: “12 take away 5 is 7.”", tier2="2 ten frames: 12 counters.", watch="Writing 17 (added). Response: “Minus: take away.”", tools=[{"k": "tenframe", "count": 10, "count2": 2}],
         support=dict(concrete=["Put 12 counters in 2 ten frames.", "Take 2 off the second frame, then 3 off the first.", "Count: 7."], visual=["Draw a number line.", "Jump back 2 to 10, then 3 to 7."],
                      say="“Back to 10 first.”", tools=[{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}])),
    _G26(intro="In this box we remember 1 cm.", steps=["Look at a ruler.", "1 cm has 10 small marks: 10 mm.", "Write 10."], point="Each centimeter is split into 10 millimeters.",
         ell="Frame: “1 cm is 10 mm.”", tier2="A ruler with mm; count the marks.", watch="Writing 100. Response: “Count the small marks in 1 cm.”", tools=[{"k": "convert", "pair": "cm-mm", "rows": [1]}],
         support=dict(concrete=["Look at 1 cm on a ruler.", "Count the small marks: 10."], visual=["Draw 1 cm with 10 small gaps.", "Count them: 10 mm."], say="“10 mm make 1 cm.”",
                      tools=[{"k": "ruler", "unit": "cm", "length": 5, "mm": True, "start": 0, "end": 1}])),
    _G26(intro="In this box we add 3 tens.", steps=["Start at 45.", "Count on 3 tens: 55, 65, 75.", "Write 75."], point="Adding tens changes only the tens digit: 4 tens + 3 tens = 7 tens.",
         ell="Frame: “45 and 30 is 75.”", tier2="Base 10: 45 and 3 more rods.", watch="Writing 48. Response: “30 is 3 tens.”",
         tools=[{"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}],
         support=dict(concrete=["Make 45: 4 rods, 5 cubes.", "Add 3 rods.", "Count: 75."], visual=["Draw 45 on a hundred square.", "Move down 3 rows: 75."], say="“Add the tens. The ones stay.”",
                      tools=[{"k": "hundred", "shade": [45, 55, 65, 75]}])),
    _G26(intro="In this box we count in 100s.", steps=["Say 300, 400, 500.", "Add 100: 600."], point="Each step adds 1 hundred, so the hundreds digit goes up by 1.",
         ell="Frame: “After 500 comes 600.”", tier2="Count hundred flats.", watch="Writing 510. Response: “Add 100, not 10.”", tools=[{"k": "pvchart", "digits": 600}],
         support=dict(concrete=["Lay out 3 flats, then add 1 at a time.", "Say 300, 400, 500, 600."], visual=["Draw a number line in 100s.", "Jump from 500 to 600."], say="“1 more hundred each time.”",
                      tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [600]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Converting meters and centimeters (1 m = 100 cm) is Grade 4 (4.MD.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 − 5 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'convert', 'pair': 'cm-mm', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 30 with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'numberline', 'from': 40, 'to': 80, 'step': 5, 'labels': 'all', 'jumps': [[45, 55, '+10'], [55, 65, '+10'], [65, 75, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 (number cards, arrow cards or base ten): 600', tool={'k': 'pvchart', 'digits': 600}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'ruler', 'unit': 'cm', 'length': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'partwhole', 'whole': 145, 'parts': [100, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 100 with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 (number cards, arrow cards or base ten): 400', tool={'k': 'pvchart', 'digits': 400}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 cm (number cards, arrow cards or base ten): 300 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [3]}),
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7 m', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [7]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ m ... cm.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 m ___ cm.', 'choices': [15, 16, 17], 'answer': 16, 'card': 'number'}], correct_when='Says 3 m 16 cm (or holds up 3 and 16): 3 m 16 cm', tool={'k': 'partwhole', 'whole': 316, 'parts': [300, 16]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 cm (number cards, arrow cards or base ten): 400 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [4]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[140, 150, 160], answer=150, correct_when='Shows 150 cm (number cards, arrow cards or base ten): 150 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[244, 245, 246], answer=245, correct_when='Shows 245 cm (number cards, arrow cards or base ten): 245 cm', tool={'k': 'partwhole', 'whole': '?', 'parts': [200, 45]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 5 m = 500 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [5]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}, {'prompt': '200 and ___.', 'choices': [399, 400, 401], 'answer': 400, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 200 · 400', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [2, 4]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 (number cards, arrow cards or base ten): 600', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[410, 420, 430], answer=420, correct_when='Shows 420 (number cards, arrow cards or base ten): 420', tool={'k': 'partwhole', 'whole': '?', 'parts': [400, 20]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ m ... cm.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 m ___ cm.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 3 m 80 cm (or holds up 3 and 80): 3 m 80 cm', tool={'k': 'partwhole', 'whole': 380, 'parts': [300, 80]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 m 5 cm = 105 cm', tool={'k': 'partwhole', 'whole': '?', 'parts': [100, 5]}),
        dict(mode='point', prompt='Point to all that equal 2 m.', correct_when='Points to 200 cm and 1 m 100 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [2]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[170, 180, 190], answer=180, correct_when='Shows 180 cm after the steps: 3 m = 300 cm · 300 − 120 = 180 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [3]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 cm (number cards, arrow cards or base ten): 900 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [9]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ m ... cm.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 m ___ cm.', 'choices': [64, 65, 66], 'answer': 65, 'card': 'number'}], correct_when='Says 2 m 65 cm (or holds up 2 and 65): 2 m 65 cm', tool={'k': 'partwhole', 'whole': 265, 'parts': [200, 65]}),
    ],
})
