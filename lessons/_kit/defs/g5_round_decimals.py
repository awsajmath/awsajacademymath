"""Grade 5 · Round decimals.
Sources: WRM Y6 Spring Block 3 (Decimals) Step 3 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Every decimal lies between 2 ends (the previous and next whole number, tenth or hundredth); place it
on a number line, mark the halfway point, and choose the nearer end; exactly halfway rounds up. Only after the line is
secure: say which column we looked at. Pictures are our own number lines. CCSS test item (5.NBT.A.4): round 3,086.157
to the nearest whole number, tenth and hundredth. Test formats: circle all that apply, True / False with "Explain",
a multi-step word problem with a working grid. Year build yb72."""
from defs._yb72 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, nline)

NL = lambda a, b, step, marks=None: dict({"k": "numberline", "from": a, "to": b, "step": step}, **({"marks": marks} if marks else {}))


def line(lo, hi, step, x, lab=True, mid=True, ends_box=False, every=None, w=420, fs=40):
    """a rounding number line from lo to hi, a mark every step, the 2 ends labeled, halfway dashed, a red arrow at x."""
    return nline(lo, hi, step, label_every=every or (hi - lo), arrows=[(x, f"{x:g}" if lab else "")] if x is not None else (),
                 mid=round((lo + hi) / 2, 6) if mid else None, boxes=(lo, hi) if ends_box else (), w=w, fs=fs)


WARM4 = [
    calc("7 × 9 =", "63", "Multiplication facts", "fluency"),
    Wm(wq("Write &lt;, &gt; or =.") + big("289.68 {B} 289.7"), "&lt;", "Write <, > or =. 289.68 ___ 289.7", "Compare decimals", "last week"),
    Wm(wq("Find 3/4 of 24.") + big("{B}"), "18", "Find 3 quarters of 24.", "Fractions of amounts", "last term"),
    calc("56 × 47 =", "2,632", "Multiply 2-digit by 2-digit", "last month"),
]

L = dict(
    id="G5_Round_decimals", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "decimalgrid", "grid"],
    grade="Grade 5",
    title="Round decimals",
    ican="I can round decimals to the nearest whole number, tenth and hundredth.",
    ccss="5.NBT.A.4",
    wrm="WRM Year 6 · Spring Block 3 · Step 3",
    prereq=[
        dict(q=wq("Round 4,372 to the nearest 100.") + big("{B}"), a="4,400", slide="Round 4,372 to the nearest 100."),
        dict(q=wq("Write the number the arrow points to.", nline(2, 3, 0.1, label_every=1, arrows=[(2.7, "")], w=400, fs=40)) + big("{B}"),
             a="2.7", slide="What number does the arrow point to? (2 to 3 in tenths)"),
        dict(q=wq("How many decimal places does 5.213 have?") + big("{B}"), a="3", slide="How many decimal places does 5.213 have?"),
    ],
    intro=dict(
        vocab=[("round", "give a close, simpler number"), ("nearest", "the closest"), ("halfway", "the point exactly in the middle of 2 ends")],
        svg=line(2, 3, 0.1, 2.4),
        rule="Find the 2 ends. Mark halfway. Round to the nearer end. Halfway rounds up.",
        stem="___ is closer to ___ than ___, so it rounds to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 6.7 to the nearest whole number.", svg=line(6, 7, 0.1, 6.7, w=760, fs=34), work=fr("6.7 rounds to {B}"), a="7",
             notes="6.7 is between 6 and 7. Halfway is 6.5. 6.7 is past halfway, closer to 7. 6.7 rounds to 7."),
        dict(wide=True, prompt="Round 5.47 to the nearest tenth.", svg=line(5.4, 5.5, 0.01, 5.47, w=760, fs=34), work=fr("5.47 rounds to {B}"), a="5.5",
             notes="5.47 is between 5.4 and 5.5. Halfway is 5.45. 5.47 is closer to 5.5. 5.47 rounds to 5.5."),
        dict(wide=True, prompt="Round 3.821 to the nearest hundredth.", svg=line(3.82, 3.83, 0.001, 3.821, w=760, fs=34), work=fr("3.821 rounds to {B}"), a="3.82",
             notes="3.821 is between 3.82 and 3.83. Halfway is 3.825. 3.821 is closer to 3.82."),
    ],
    wedo=[
        dict(prompt="Round 2.8 to the nearest whole number.", svg=line(2, 3, 0.1, 2.8),
             work=fr("2.8 rounds to {B}"), a="3 (2.8 is closer to 3 than 2)"),
        dict(prompt="Tariq says 2.5 rounded to the nearest whole number is 2. Circle True or False. Explain.", svg=line(2, 3, 0.1, 2.5),
             work=TF + fr("2.5 rounds to {B}"), a="False. 2.5 is exactly halfway. Halfway rounds up, so 3."),
        dict(prompt="Round 7.349.", work=frs("nearest whole number: {B}", "nearest tenth: {B}", "nearest hundredth: {B}"), a="7; 7.3; 7.35"),
        dict(prompt="Round 3,086.157.", work=frs("nearest whole number: {B}", "nearest tenth: {B}", "nearest hundredth: {B}"),
             a="3,086; 3,086.2; 3,086.16"),
    ],
    youdo=[
        dict(stars=1, prompt="Round 3.3 to the nearest whole number.", svg=line(3, 4, 0.1, 3.3), work=fr("{B}"), a="3"),
        dict(stars=1, prompt="Round 5.63 to the nearest tenth.", svg=line(5.6, 5.7, 0.01, 5.63), work=fr("{B}"), a="5.6"),
        dict(stars=1, prompt="Which numbers round to 8? Round to the nearest whole number. Circle all that apply.",
             work=mc(["7.5", "8.49", "8.5", "7.09"]), a="a) 7.5 and b) 8.49"),
        dict(stars=2, prompt="Round 0.89 to the nearest tenth.", work=big("0.89 rounds to {B}"), a="0.9"),
        dict(stars=2, prompt="Round 2.094 to the nearest hundredth.", work=big("2.094 rounds to {B}"), a="2.09"),
        dict(stars=2, prompt="Round 12.209.", work=frs("nearest whole number: {B}", "nearest tenth: {B}", "nearest hundredth: {B}"),
             a="12; 12.2; 12.21"),
        dict(stars=3, prompt="A bag of rice is 2.46 kg. A bag of flour is 1.38 kg. Find the total mass. Round it to the nearest tenth.",
             work=fr("{B} kg"), a="3.8 kg (2.46 + 1.38 = 3.84)", multistep=True),
        dict(stars=3, prompt="Maha rounds 4.96 to the nearest tenth. Maha gets 4.10. Circle True or False. Explain.",
             work=TF + fr("4.96 rounds to {B}"), a="False. 4.96 is between 4.9 and 5.0. It rounds to 5.0."),
    ],
    exit=[
        dict(wide=True, prompt="Round 6.84.", work=frs("nearest whole number: {B}", "nearest tenth: {B}"), a="7; 6.8"),
        dict(wide=True, prompt="Round 22.745 to the nearest hundredth.", work=big("22.745 rounds to {B}"), a="22.75"),
    ],
)
L["student_intro"] = "In this lesson we will round decimals. We find the 2 ends on a number line and choose the nearer one."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, a 4-part bar for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 3 · Round decimals"
L["guide_url"] = "https://drive.google.com/file/d/1R4qK03YnMDKAhODCVuFcNQ2UjK_GUd4F/view"
L["guide"] = guide(
    one="We round a decimal by placing it on a number line between 2 ends and choosing the nearer end; exactly halfway rounds up.",
    dnm="find the 2 ends first (previous and next whole number, tenth or hundredth). Halfway rounds up. Nearest tenth has 1 decimal place.",
    model="A number line with the 2 ends labeled, halfway as a dashed blue mark, and a red arrow at the number.",
    avoid="A “just look at the next digit” shortcut before the number line is secure. Rounding twice (1.345 to 1.35 to 1.4 is wrong).",
    strands=["multiplication facts (fluency)", "compare decimals (last week)", "fractions of amounts (last term)", "multiply 2-digit by 2-digit (last month)"],
    checks=["4,372 to the nearest 100 is 4,400.", "The arrow points to 2.7.", "5.213 has 3 decimal places."],
    gate="if students cannot read an arrow on a tenths or hundredths line, stay here. Count the steps and label each mark first.",
    vocab=[("round", "give a close, simpler number"), ("nearest", "the closest"), ("halfway", "the point exactly in the middle of 2 ends")],
    words=["“What are the 2 ends?”", "“Where is halfway?”", "“Which end is it closer to?”", "“Which column did you look at to decide?”"],
    routine="Find the 2 ends, place the number, mark halfway, choose the nearer end, say the stem, write it.",
    route=["Nearest whole number: 6.7 is between 6 and 7.", "Mark halfway (6.5): 6.7 is past it, so 7.",
           "Nearest tenth: 5.47 is between 5.4 and 5.5, halfway 5.45, so 5.5.", "Nearest hundredth: 3.821 is between 3.82 and 3.83, so 3.82.",
           "Halfway rounds up: 2.5 rounds to 3.", "Then name the column: whole number uses tenths, tenth uses hundredths."],
    ido_watch=["<b>Wrong ends (5.47 between 5 and 6 for tenths):</b> “Nearest tenth: the ends are tenths, 5.4 and 5.5.”",
               "<b>Halfway rounded down:</b> “Exactly halfway rounds up.”"],
    talk="Partner A says the 2 ends and halfway. Partner B says the stem: “___ is closer to ___, so it rounds to ___.”",
    wedo_watch=["<b>2.5 rounds to 2:</b> “It is exactly halfway. Halfway rounds up.”",
                "<b>3,086.157 to the nearest tenth as 3,086.1:</b> “Look at the hundredths: 5, so round up to 3,086.2.”"],
    stuck="Draw the line: 2 ends, halfway, the number. Round to the nearest whole number first, then tenths.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The rice problem has a grid to work on.",
    skip="Protect: ends, halfway, nearer end, whole number and tenth. Leave nearest hundredth (★★) and ★★★ until the line is secure.",
    exits=["6.84: 7 and 6.8.", "22.745 to the nearest hundredth is 22.75."],
    show="Show 2.4 and 2.8 on a 2 to 3 line. “Which rounds to 2? Which rounds to 3? How do you know?”",
    stems="“The 2 ends are ___ and ___.” “___ is closer to ___ than ___.” “___ rounded to the nearest ___ is ___.”",
    support="Number lines in tenths and hundredths, a place value chart, decimal grids, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: round, nearest and halfway.",
                      point="2.4 is between 2 and 3. Halfway is 2.5. 2.4 is before halfway, so it is closer to 2: 2.4 rounds to 2.",
                      ell="Point to each end: “2” and “3”. Point to the dashed mark: “halfway”. Students echo.",
                      student="“2.4 is closer to 2 than 3, so it rounds to 2.” Choral, partner, alone.",
                      tier2="Walk a finger from 2.4 to each end and count the steps: 4 steps to 2, 6 steps to 3.",
                      watch="Students who round to 2.5. Response: “Round to a whole number: 2 or 3.”")

attach(L, {
    "prereq": [
        N("In this problem we round a whole number.", "4,372 is between 4,300 and 4,400. Halfway is 4,350. 4,372 is past halfway: 4,400.",
          ["Ends: 4,300 and 4,400.", "Halfway: 4,350.", "Nearer: 4,400."], "Frame: “4,372 is closer to ___.”",
          "Number line from 4,300 to 4,400.", "Writing 4,370. Response: “Nearest 100: the answer ends in 00.”", tools=[NL(4300, 4400, 10, [4372])]),
        N("In this problem we read a number line.", "2 to 3 has 10 equal steps, so each step is 0.1. The arrow is 7 steps on: 2.7.",
          ["Count the steps: 10.", "Each step is 0.1.", "7 steps: 2.7."], "Frame: “Each step is ___.”", "Point and count each step.",
          "Writing 2.07. Response: “Each step is 1 tenth.”", tools=[NL(2, 3, 0.1, [2.7])]),
        N("In this problem we count decimal places.", "5.213 has 3 digits after the decimal point: tenths, hundredths, thousandths.",
          ["Find the decimal point.", "Count the digits after it."], "Frame: “5.213 has ___ decimal places.”", "Place value chart with headings.",
          "Writing 4. Response: “Count only after the point.”"),
    ],
    "ido": [
        N("In this problem we round to the nearest whole number.", "6.7 is between 6 and 7. 6.7 is past halfway (6.5), so it is closer to 7.",
          ["Ends: 6 and 7.", "Halfway: 6.5.", "Closer to 7."], "Frame: “6.7 is closer to ___ than ___.”",
          "Count steps: 3 to 7, 7 to 6.", "Writing 6.7 → 6. Response: “Is it past halfway?”", say="“What are the 2 ends?”",
          tools=[NL(6, 7, 0.1, [6.7])]),
        N("In this problem we round to the nearest tenth.", "5.47 is between 5.4 and 5.5. Halfway is 5.45. 5.47 is past halfway: 5.5.",
          ["Ends: 5.4 and 5.5.", "Halfway: 5.45.", "Closer to 5.5."], "Frame: “5.47 rounded to the nearest tenth is ___.”",
          "Number line in hundredths.", "Ends 5 and 6. Response: “Nearest tenth: the ends are tenths.”", tools=[NL(5.4, 5.5, 0.01, [5.47])]),
        N("In this problem we round to the nearest hundredth.", "3.821 is between 3.82 and 3.83. Halfway is 3.825. 3.821 is before halfway: 3.82.",
          ["Ends: 3.82 and 3.83.", "Halfway: 3.825.", "Closer to 3.82."], "Frame: “3.821 is closer to ___.”",
          "Zoom in: a line in thousandths.", "Writing 3.8. Response: “Nearest hundredth has 2 decimal places.”", tools=[NL(3.82, 3.83, 0.001, [3.821])]),
    ],
    "wedo": [
        N("In this problem we round 2.8.", "2.8 is between 2 and 3, past halfway, so it is closer to 3. 2.8 rounds to 3.",
          ["Ends: 2 and 3.", "Closer to 3.", "Write 3."], "Frame: “2.8 is closer to ___ than ___.”", "Count steps to each end.",
          "Writing 2. Response: “How many steps to 2? To 3?”", tools=[NL(2, 3, 0.1, [2.8])]),
        N("In this problem we test Tariq.", "2.5 is exactly halfway between 2 and 3. Halfway rounds up, so 2.5 rounds to 3.",
          ["Ends: 2 and 3.", "2.5 is halfway.", "Halfway rounds up: False."], "Frame: “Tariq is wrong because halfway rounds ___.”",
          "Point to the dashed halfway mark.", "Circling True. Response: “Halfway rounds up.”"),
        N("In this problem we round 1 number 3 ways.", "7.349: whole number, look at tenths (3): 7. Tenth, look at hundredths (4): 7.3. Hundredth, look at thousandths (9): 7.35.",
          ["Whole number: 7.", "Tenth: 7.3.", "Hundredth: 7.35."], "Frame: “I looked at the ___ column.”",
          "Place value chart: cover the digits after the place.", "Rounding 7.349 to 7.4 (rounding twice). Response: “Use the number, not your last answer.”"),
        N("In this problem we round a big decimal.", "3,086.157: whole number 3,086 (tenths 1). Tenth 3,086.2 (hundredths 5, halfway, up). Hundredth 3,086.16 (thousandths 7).",
          ["Whole number.", "Tenth.", "Hundredth."], "Frame: “3,086.157 rounded to the nearest ___ is ___.”",
          "Place value chart with headings.", "Tenth as 3,086.1. Response: “The hundredths digit is 5: round up.”"),
    ],
    "youdo": [
        N("In this problem we round to the nearest whole number.", "3.3 is between 3 and 4, before halfway, so it rounds to 3.",
          ["Ends: 3 and 4.", "Before halfway.", "3."], "Frame: “3.3 is closer to ___.”", "Count steps to each end.",
          "Writing 3.3. Response: “Round to a whole number.”", tell="“Find the 2 ends first.”", tools=[NL(3, 4, 0.1, [3.3])]),
        N("In this problem we round to the nearest tenth.", "5.63 is between 5.6 and 5.7, before halfway (5.65): 5.6.",
          ["Ends: 5.6 and 5.7.", "Halfway: 5.65.", "5.6."], "Frame: “5.63 is closer to ___.”", "Number line in hundredths.",
          "Writing 6. Response: “Nearest tenth has 1 decimal place.”", tell="“Nearest tenth: 1 decimal place.”", tools=[NL(5.6, 5.7, 0.01, [5.63])]),
        N("In this problem we circle all that apply.", "Numbers from 7.5 up to (not including) 8.5 round to 8: 7.5 and 8.49. 8.5 rounds to 9. 7.09 rounds to 7.",
          ["Round each number.", "Circle the ones that make 8."], "Frame: “___ rounds to 8.”", "Number line from 7 to 9.",
          "Circling 8.5. Response: “8.5 is halfway: it rounds up to 9.”", tell="“Check every number.”"),
        N("In this problem we round 0.89.", "0.89 is between 0.8 and 0.9, past halfway (0.85): 0.9.", ["Ends: 0.8 and 0.9.", "0.9."],
          "Frame: “0.89 rounds to ___.”", "Number line in hundredths.", "Writing 1. Response: “Nearest tenth, not whole number.”",
          tell="“The ends are tenths.”"),
        N("In this problem we round to the nearest hundredth.", "2.094 is between 2.09 and 2.10, before halfway (2.095): 2.09.",
          ["Ends: 2.09 and 2.10.", "Halfway: 2.095.", "2.09."], "Frame: “2.094 rounds to ___.”", "Place value chart: look at the thousandths.",
          "Writing 2.1. Response: “Nearest hundredth has 2 decimal places.”", tell="“Look at the thousandths digit.”"),
        N("In this problem we round 1 number 3 ways.", "12.209: whole number 12, tenth 12.2, hundredth 12.21 (the 9 thousandths round up).",
          ["Whole number.", "Tenth.", "Hundredth."], "Frame: “12.209 rounded to the nearest ___ is ___.”", "Cover the digits after the place.",
          "Hundredth as 12.20. Response: “9 thousandths: past halfway, round up.”", tell="“Round the first number each time.”"),
        N("In this problem we add, then round.", "2.46 + 1.38 = 3.84 kg. 3.84 is between 3.8 and 3.9, before halfway: 3.8 kg.",
          ["Add: 3.84.", "Round to the nearest tenth: 3.8."], "Frame: “The total is ___ kg. It rounds to ___ kg.”",
          "Column addition on the grid, points lined up.", "Rounding each mass first. Response: “Add first, then round.”",
          tell="“2 steps: add, then round.”", reveals="Plans a multi-step problem."),
        N("In this problem we test Maha.", "4.96 is between 4.9 and 5.0 (the next tenth after 4.9 is 5.0, not 4.10). It rounds to 5.0.",
          ["Ends: 4.9 and 5.0.", "Past halfway (4.95).", "5.0: False."], "Frame: “The next tenth after 4.9 is ___.”",
          "Count on in tenths: 4.8, 4.9, 5.0.", "Agreeing with 4.10. Response: “10 tenths make 1 whole.”", tell="“What comes after 4.9?”"),
    ],
    "exit": [
        N("In this problem we round 6.84 two ways.", "6.84: whole number 7 (tenths 8). Tenth 6.8 (hundredths 4).", ["Whole number.", "Tenth."],
          "Read the question aloud.", "Read aloud; no prompting.", "6.9 for the tenth. Note it.", reveals="Ends and which column."),
        N("In this problem we round at halfway.", "22.745 is exactly halfway between 22.74 and 22.75. Halfway rounds up: 22.75.",
          ["Ends: 22.74 and 22.75.", "Halfway rounds up."], "Read the question aloud.", "Read aloud.", "Writing 22.74. Note it.",
          reveals="Halfway rounds up."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _r(x, lo, hi, step, ans, place):
    half = round((lo + hi) / 2, 4)
    return SC([f"Put a strip of masking tape on the floor from {lo} to {hi}, with {round((hi - lo) / step)} equal steps.", f"Stand on {x}. Put a cone on halfway, {half}.",
               f"Which end is closer? Walk to it: {ans}."],
              [f"Number line {lo} to {hi}, marks every {step}. Dashed line at {half}.", f"{x} is {'past' if x >= half else 'before'} halfway, so it rounds to {ans}."],
              f"“Rounding to the nearest {place}: find the 2 ends, then the closer one. Halfway rounds up.”",
              [NL(lo, hi, step, [x, half]), {"k": "pvchart", "cols": ["Th", "H", "T", "O"] if x >= 100 else ["T", "O", "t", "h", "th"], "digits": str(x)}])
def _multi(x, ends, answers):
    return SC([f"Build {x} with place value counters.", "Cover all the counters right of the place you round to. Look at the next counter: 5 or more rounds up."],
              [f"Three number lines: {ends}.", f"Answers: {answers}."], "“The next digit tells us which end is closer.”",
              [{"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h", "th"] if x > 999 else ["T", "O", "t", "h", "th"], "digits": str(x)}])
_support(L, {
    "prereq": [_r(4372, 4300, 4400, 10, "4,400", "hundred"),
               SC(["Tape line from 2 to 3 split into 10 tenths. Count the steps from 2: 7 steps."], ["Number line 2 to 3 in tenths: the arrow is at 2.7."], "“Each step is 1 tenth.”", [NL(2, 3, 0.1, [2.7])]),
               SC(["Build 5.213 with counters.", "Count the columns after the point: tenths, hundredths, thousandths: 3."], ["Place value chart: 3 digits after the point."], "“Decimal places are the columns after the point.”",
                  [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "5.213"}])],
    "ido": [_r(6.7, 6, 7, 0.1, "7", "whole number"), _r(5.47, 5.4, 5.5, 0.01, "5.5", "tenth"), _r(3.821, 3.82, 3.83, 0.001, "3.82", "hundredth")],
    "wedo": [_r(2.8, 2, 3, 0.1, "3", "whole number"), _r(2.5, 2, 3, 0.1, "3", "whole number"),
             _multi(7.349, "7 to 8, 7.3 to 7.4, 7.34 to 7.35", "7; 7.3; 7.35"), _multi(3086.157, "3,086 to 3,087, 3,086.1 to 3,086.2, 3,086.15 to 3,086.16", "3,086; 3,086.2; 3,086.16")],
    "youdo": [_r(3.3, 3, 4, 0.1, "3", "whole number"), _r(5.63, 5.6, 5.7, 0.01, "5.6", "tenth"),
              SC(["Tape line from 7 to 9 in tenths. Put a cone at 7.5 and at 8.5.", "Stand on each number: is it between the cones?"], ["Number line 7 to 9: everything from 7.5 up to (not including) 8.5 rounds to 8."],
                 "“The numbers that round to 8 are within half of 8.”", [NL(7, 9, 0.1, [7.5, 8.49, 8.5, 7.09])]),
              _r(0.89, 0.8, 0.9, 0.01, "0.9", "tenth"), _r(2.094, 2.09, 2.1, 0.001, "2.09", "hundredth"), _multi(12.209, "12 to 13, 12.2 to 12.3, 12.20 to 12.21", "12; 12.2; 12.21"),
              SC(["Add with counters: 2.46 + 1.38 = 3.84.", "Then round 3.84: between 3.8 and 3.9, before halfway 3.85: 3.8."], ["Column method, then a number line 3.8 to 3.9."], "“Step 1: the total. Step 2: round.”",
                 [{"k": "column", "op": "+", "a": "2.46", "b": "1.38"}, NL(3.8, 3.9, 0.01, [3.84, 3.85])]),
              _r(4.96, 4.9, 5.0, 0.01, "5.0", "tenth")],
    "exit": [_multi(6.84, "6 to 7, 6.8 to 6.9", "7; 6.8"), _r(22.745, 22.74, 22.75, 0.001, "22.75", "hundredth")],
}, [
    dict(intro="In this box we multiply 7 by 9.", point="7 × 9 is 7 × 10 take away 7: 63.", steps=["7 × 10 = 70.", "70 − 7 = 63."], ell="Frame: “7 times 9 is ___.”",
         tier2="Multiplication chart: the 9 column.", watch="Saying 56. Response: “7 tens take away 7.”", tools=[{"k": "array", "rows": 7, "cols": 9, "showTotal": True}],
         support=SC(["Make 7 rows of 10 cubes. Take 1 off each row: 63."], ["Array 7 by 10, cross out the last column."], "“9 is 1 less than 10.”", [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    dict(intro="In this box we compare 2 decimals.", point="289.68 and 289.7: same ones; tenths 6 and 7. 7 tenths is more, so 289.68 < 289.7.", steps=["Line up the points.", "Compare place by place.", "Tenths: 6 < 7."],
         ell="Frame: “___ is less than ___.”", tier2="Place value chart for both.", watch="Writing > (more digits). Response: “Compare the tenths.”",
         tools=[{"k": "pvchart", "cols": ["H", "T", "O", "t", "h"], "digits": "289.68"}, {"k": "pvchart", "cols": ["H", "T", "O", "t", "h"], "digits": "289.7"}],
         support=SC(["Build both on place value charts.", "Same hundreds, tens, ones. Tenths: 6 counters and 7 counters."], ["Number line 289.6 to 289.8: 289.68 comes before 289.7."], "“More digits does not mean bigger.”",
                    [NL(289.6, 289.8, 0.01, [289.68, 289.7])])),
    dict(intro="In this box we find 3 quarters of 24.", point="1 quarter of 24 is 6, so 3 quarters is 18.", steps=["24 ÷ 4 = 6.", "6 × 3 = 18."], ell="Frame: “3 quarters of 24 is ___.”",
         tier2="24 counters in 4 cups.", watch="Writing 6. Response: “How many quarters?”", tools=[{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}],
         support=SC(["Share 24 counters into 4 cups: 6 each. Take 3 cups: 18."], ["Bar of 24 in 4 parts; shade 3."], "“Quarters: 4 equal parts. We take 3.”",
                    [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}, {"k": "fractionbar", "den": 4, "shaded": 3}])),
    dict(intro="In this box we multiply 56 by 47.", point="56 × 47 = 56 × 40 + 56 × 7 = 2,240 + 392 = 2,632.", steps=["56 × 7 = 392.", "56 × 40 = 2,240.", "Add: 2,632."],
         ell="Frame: “56 times 47 is ___.”", tier2="Area model with 4 parts.", watch="Forgetting the 40 is 4 tens. Response: “4 tens times 56 is 2,240.”",
         tools=[{"k": "column", "op": "x", "a": 56, "b": 47}],
         support=SC(["Area model with base-10: 50 + 6 by 40 + 7.", "Parts: 2,000, 240, 350, 42."], ["Draw the area model; add the 4 parts: 2,632."], "“Split both numbers, multiply every part.”",
                    [{"k": "column", "op": "x", "a": 56, "b": 47}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# numberline zoomline pvchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "pvchart", "cols": ["H", "T", "O", "t", "h"], "digits": "289.68"}, {"k": "numberline", "from": 289.6, "to": 289.8, "step": 0.01, "marks": [289.68, 289.7]}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "barbuilder", "target": {"mode": "share", "total": 24, "groups": 4, "each": 6, "k": "barmodel"}}],
        [{"k": "column", "op": "x", "a": 56, "b": 47}, {"k": "pvchart", "digits": "56", "cols": ["T", "O"]}, {"k": "areamodel", "a": 56, "b": 47, "split": "place"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 4300, "to": 4400, "step": 10, "marks": [4372]}, {"k": "zoomline", "n": "4,372", "round": "100"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4372"}],
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1, "marks": [2.7]}, {"k": "zoomline", "n": "2.7"}],
        [{"k": "numberline", "from": 5.21, "to": 5.22, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [5.213]}, {"k": "zoomline", "n": "5.213"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "5.213"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 6, "to": 7, "step": 0.1, "marks": [6.7]}, {"k": "zoomline", "n": "6.7", "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "6.7"}],
        [{"k": "numberline", "from": 5.4, "to": 5.5, "step": 0.01, "marks": [5.47]}, {"k": "zoomline", "n": "5.47", "round": "0.1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "5.47"}],
        [{"k": "numberline", "from": 3.82, "to": 3.83, "step": 0.001, "marks": [3.821]}, {"k": "zoomline", "n": "3.821", "round": "0.01"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "3.821"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1, "marks": [2.8]}, {"k": "zoomline", "n": "2.8", "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "2.8"}],
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1, "marks": [2.5, 2.5]}, {"k": "zoomline", "n": "2.5", "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "2.5"}],
        [{"k": "numberline", "from": 7.34, "to": 7.35, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [7.349]}, {"k": "zoomline", "n": "7.349", "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "7.349"}],
        [{"k": "numberline", "from": 3086.15, "to": 3086.16, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [3086.157]}, {"k": "zoomline", "n": "3086.157", "round": "1"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h", "th"], "digits": "3086.157"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "marks": [3.3]}, {"k": "zoomline", "n": "3.3", "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "3.3"}],
        [{"k": "numberline", "from": 5.6, "to": 5.7, "step": 0.01, "marks": [5.63]}, {"k": "zoomline", "n": "5.63", "round": "0.1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "5.63"}],
        [{"k": "numberline", "from": 7, "to": 9, "step": 0.1, "marks": [7.5, 8.49, 8.5, 7.09]}, {"k": "zoomline", "n": "7.5", "round": "1"}],
        [{"k": "numberline", "from": 0.8, "to": 0.9, "step": 0.01, "marks": [0.89, 0.85]}, {"k": "zoomline", "n": "0.89", "round": "0.1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "0.89"}],
        [{"k": "numberline", "from": 2.09, "to": 2.1, "step": 0.001, "marks": [2.094, 2.095]}, {"k": "zoomline", "n": "2.094", "round": "0.01"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "2.094"}],
        [{"k": "numberline", "from": 12.2, "to": 12.21, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [12.209]}, {"k": "zoomline", "n": "12.209", "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "12.209"}],
        [{"k": "numberline", "from": 3.8, "to": 3.9, "step": 0.01, "marks": [3.84, 3.85]}, {"k": "zoomline", "n": "3.84", "round": "0.1"}, {"k": "pvchart", "digits": "2.46", "cols": ["O", "t", "h"]}],
        [{"k": "numberline", "from": 4.9, "to": 5.0, "step": 0.01, "marks": [4.96, 4.95]}, {"k": "zoomline", "n": "4.96", "round": "0.1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "4.96"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 6.8, "to": 6.9, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [6.84]}, {"k": "zoomline", "n": "6.84", "round": "1"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "6.84"}],
        [{"k": "numberline", "from": 22.74, "to": 22.75, "step": 0.001, "marks": [22.745, 22.745]}, {"k": "zoomline", "n": "22.745", "round": "0.01"}, {"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "22.745"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 9}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O", "t", "h"], "digits": "289.68"}, {"k": "numberline", "from": 289.6, "to": 289.8, "step": 0.01, "marks": [289.68, 289.7]}),
        ({"k": "sharemat", "total": 24, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}),
        ({"k": "pvchart", "digits": "56", "cols": ["T", "O"]}, {"k": "areamodel", "a": 56, "b": 47, "split": "place"}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4372"}, {"k": "numberline", "from": 4300, "to": 4400, "step": 10, "marks": [4372, 4350.0]}),
        ({"k": "numberline", "from": 2, "to": 3, "step": 0.1, "marks": [2.7]}, {"k": "zoomline", "n": "2.7"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "5.213"}, {"k": "numberline", "from": 5.21, "to": 5.22, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [5.213]}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "6.7"}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "marks": [6.7, 6.5]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "5.47"}, {"k": "numberline", "from": 5.4, "to": 5.5, "step": 0.01, "marks": [5.47, 5.45]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "3.821"}, {"k": "numberline", "from": 3.82, "to": 3.83, "step": 0.001, "marks": [3.821, 3.825]}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "2.8"}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "marks": [2.8, 2.5]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "2.5"}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "marks": [2.5, 2.5]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "7.349"}, {"k": "numberline", "from": 7.34, "to": 7.35, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [7.349]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h", "th"], "digits": "3086.157"}, {"k": "numberline", "from": 3086.15, "to": 3086.16, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [3086.157]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "3.3"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "marks": [3.3, 3.5]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "5.63"}, {"k": "numberline", "from": 5.6, "to": 5.7, "step": 0.01, "marks": [5.63, 5.65]}),
        ({"k": "numberline", "from": 7, "to": 9, "step": 0.1, "marks": [7.5, 8.49, 8.5, 7.09]}, {"k": "zoomline", "n": "7.5", "round": "1"}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "0.89"}, {"k": "numberline", "from": 0.8, "to": 0.9, "step": 0.01, "marks": [0.89, 0.85]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "2.094"}, {"k": "numberline", "from": 2.09, "to": 2.1, "step": 0.001, "marks": [2.094, 2.095]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "12.209"}, {"k": "numberline", "from": 12.2, "to": 12.21, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [12.209]}),
        ({"k": "pvchart", "digits": "2.46", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 3.8, "to": 3.9, "step": 0.01, "marks": [3.84, 3.85]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "4.96"}, {"k": "numberline", "from": 4.9, "to": 5.0, "step": 0.01, "marks": [4.96, 4.95]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "6.84"}, {"k": "numberline", "from": 6.8, "to": 6.9, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [6.84]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h", "th"], "digits": "22.745"}, {"k": "numberline", "from": 22.74, "to": 22.75, "step": 0.001, "marks": [22.745, 22.745]}),
    ],
})
