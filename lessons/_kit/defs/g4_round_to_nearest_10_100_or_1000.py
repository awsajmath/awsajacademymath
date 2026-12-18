"""Grade 4 · Round to the nearest 10, 100 or 1,000 (support block, WRM Year 5).
Sources: WRM Y5 Autumn Block 1 (Place value) Step 12 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Find the 2 multiples a number lies between, mark the halfway point on a number line, choose the
closer multiple; exactly halfway goes to the next multiple. Say "round to the nearest", never "round up / down".
Pictures are our own number lines. CCSS test item (4.NBT.A.3): round ONE number to several places (547,639 to the
nearest 10, 100 and 1,000). Test formats: circle all that apply, multiple choice, True / False with "Explain".
Year build yb72."""
from defs._yb72 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, nline, pick)

NLT = lambda a, b, step, mark: {"k": "numberline", "from": a, "to": b, "step": step, "marks": [mark]}


def rline(lo, hi, val, step=None, boxes=(), arrow_txt=None, fs=46, w=520):
    """a rounding number line from lo to hi (the 2 multiples), the halfway point dashed in blue, val as a red arrow."""
    step = step or (hi - lo) / 10
    return nline(lo, hi, step, label_list=[lo, (lo + hi) / 2, hi] if not boxes else [(lo + hi) / 2], mid=(lo + hi) / 2,
                 arrows=[(val, arrow_txt if arrow_txt is not None else f"{val:,}")], boxes=boxes, fs=fs, w=w)


WARM4 = [
    calc("7 × 8 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Write the value of the 6 in 46,213.") + big("{B}"), "6,000", "The value of the 6 in 46,213 is ___.", "Place value", "last week"),
    Wm(wq("Compare. Write &lt;, &gt; or =.") + big("72,160 {B} 71,980"), "&gt;", "72,160 ___ 71,980", "Compare numbers", "last month"),
    calc("346 + 278 =", "624", "Add 3-digit numbers", "last term"),
]

L = dict(
    id="G4_Round_to_nearest_10_100_or_1000", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "hundred"],
    grade="Grade 4",
    title="Round to the nearest 10, 100 or 1,000",
    ican="I can round a number to the nearest 10, 100 or 1,000.",
    ccss="4.NBT.A.3",
    wrm="WRM Year 5 · Autumn Block 1 · Step 12",
    prereq=[
        dict(q=wq("Round 728 to the nearest 10.", rline(720, 730, 728, step=1)) + big("{B}"), a="730",
             slide="Round 728 to the nearest 10."),
        dict(q=wq("Count in 100s.") + big("600, 700, {B}"), a="800", slide="Count in 100s: 600, 700, ___."),
        dict(q=wq("What is halfway?") + big("700, {B}, 800"), a="750", slide="What is halfway? 700, ___, 800."),
    ],
    intro=dict(
        vocab=[("round to the nearest", "find the closest multiple of 10, 100 or 1,000"), ("multiple", "a number in the count: 10, 20, 30 or 100, 200, 300"),
               ("halfway", "exactly in the middle of 2 multiples")],
        svg=rline(700, 800, 728),
        rule="Find the 2 multiples. Find the halfway point. Which multiple is closer? Halfway goes to the next multiple.",
        stem="___ is between ___ and ___. It is closer to ___, so it rounds to ___.",
    ),
    ido=[
        dict(prompt="Round 62 to the nearest 10. Then to the nearest 100.", svg=rline(60, 70, 62, step=1), work=frs("to the nearest 10: {B}", "to the nearest 100: {B}"), a="60; 100",
             notes="62 is between 60 and 70. Halfway is 65. 62 is closer to 60. Between 0 and 100, halfway 50: 62 is closer to 100."),
        dict(prompt="Round 2,755 to the nearest 10, 100 and 1,000.", svg=rline(2000, 3000, 2755, step=100), work=frs("to the nearest 10: {B}", "to the nearest 100: {B}", "to the nearest 1,000: {B}"), a="2,760; 2,800; 3,000",
             notes="Nearest 10: 2,750 and 2,760, halfway 2,755: exactly halfway, so the next, 2,760. Nearest 100: 2,700 and 2,800, halfway 2,750: 2,800. Nearest 1,000: halfway 2,500: 3,000."),
        dict(prompt="Round 3,500 to the nearest 1,000. It is exactly halfway.", svg=rline(3000, 4000, 3500, step=100), work=big("{B}"), a="4,000",
             notes="3,500 is exactly halfway between 3,000 and 4,000. Halfway goes to the next multiple: 4,000."),
    ],
    wedo=[
        dict(prompt="Round 6,143 to the nearest 100.", svg=rline(6100, 6200, 6143, step=10), work=big("{B}"), a="6,100"),
        dict(prompt="Circle all the numbers that round to 650 (nearest 10).", work=pick("653", "655", "645", "545", "648", "641"),
             a="653, 645, 648"),
        dict(prompt="Fatima says 4,725 rounds to 5,025 (nearest 1,000). Circle True or False. Explain.", work=TF + fr("4,725 rounds to {B}"),
             a="False. A multiple of 1,000 ends in 000: 4,725 rounds to 5,000."),
        dict(prompt="Round 547,639.", work=frs("to the nearest 10: {B}", "to the nearest 100: {B}", "to the nearest 1,000: {B}"),
             a="547,640; 547,600; 548,000"),
    ],
    youdo=[
        dict(stars=1, prompt="Round 74 to the nearest 10.", svg=rline(70, 80, 74, step=1), work=big("{B}"), a="70"),
        dict(stars=1, prompt="Round 1,552 to the nearest 100.", svg=rline(1500, 1600, 1552, step=10), work=big("{B}"), a="1,600"),
        dict(stars=1, prompt="Round 9,867.", work=frs("to the nearest 10: {B}", "to the nearest 100: {B}", "to the nearest 1,000: {B}"),
             a="9,870; 9,900; 10,000"),
        dict(stars=2, prompt="Circle all the numbers that round to 5,400 (nearest 100).", work=pick("5,430", "5,450", "5,380", "5,340", "5,425", "5,325"),
             a="5,430, 5,380, 5,425"),
        dict(stars=2, prompt="Round 21,075 to the nearest 1,000. Circle the answer.", work=mc(["20,000", "21,000", "21,100", "22,000"]), a="b) 21,000"),
        dict(stars=2, prompt="36,482 people come to a match. Round the number of people to the nearest 1,000.", work=fr("about {B} people"), a="about 36,000 people"),
        dict(stars=3, prompt="Omar says 37 rounds to 0 (nearest 100). Circle True or False. Explain.", work=TF + fr("37 is closer to {B}"),
             a="True. 37 is between 0 and 100 and closer to 0 (halfway is 50)."),
        dict(stars=3, prompt="A number rounds to 370 (nearest 10). What are the smallest and the greatest whole numbers it can be?",
             work=frs("smallest: {B}", "greatest: {B}"), a="365 and 374"),
    ],
    exit=[
        dict(wide=True, prompt="Round 4,368.", work=frs("to the nearest 10: {B}", "to the nearest 100: {B}", "to the nearest 1,000: {B}"),
             a="4,370; 4,400; 4,000"),
        dict(wide=True, prompt="Round 8,500 to the nearest 1,000. Circle the answer.", work=mc(["8,000", "8,500", "9,000"]), a="c) 9,000"),
    ],
)
L["student_intro"] = "In this lesson we will round numbers to the nearest 10, 100 or 1,000. We find the closer multiple on a number line."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for boxes 2 and 3, and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 12 · Round to the nearest 10, 100 or 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1-4qn5R_KPXUPfrwquhvIFwuofDNOGFql/view"
L["guide"] = guide(
    one="We round to the nearest 10, 100 or 1,000: find the 2 multiples the number is between, find halfway, and choose the closer one.",
    dnm="say “round to the nearest”, not “up or down”; the answer must be a multiple; exactly halfway goes to the next multiple.",
    model="A number line from the previous multiple to the next one, the halfway point dashed, the number as a red arrow.",
    avoid="“Round up / round down”; rounding to the wrong place; reading the wrong column; answers that are not multiples.",
    strands=["multiplication facts (fluency)", "place value (last week)", "compare numbers (last month)", "add 3-digit numbers (last term)"],
    checks=["728 rounds to 730.", "728 is between 700 and 800.", "Halfway between 700 and 800 is 750."],
    gate="if students cannot name the 2 multiples a number is between, stop. Count in 10s and 100s on a number line first.",
    vocab=[("round to the nearest", "find the closest multiple of 10, 100 or 1,000"), ("multiple", "a number in the count: 10, 20, 30 or 100, 200, 300"),
           ("halfway", "exactly in the middle of 2 multiples")],
    words=["“Which 2 multiples is it between?”", "“Where is halfway?”", "“Which multiple is it closer to?”",
           "“Which column do we look at to round to the nearest 100?”"],
    routine="Name the place, find the 2 multiples, mark halfway, choose the closer one, say the stem, write the answer.",
    route=["Name the place: nearest 10, 100 or 1,000.", "Find the 2 multiples: 728 is between 720 and 730.", "Mark halfway: 725.",
           "Choose the closer multiple: 730.", "Exactly halfway: 3,500 rounds to 4,000.", "Round 1 number to 10, 100 and 1,000: the answers are different."],
    ido_watch=["<b>“Round down” to a smaller place:</b> “Not up or down. Which multiple is it nearest to?”",
               "<b>Answer not a multiple:</b> “Nearest 1,000 must end in 000.”"],
    talk="Partner A finds the 2 multiples and halfway. Partner B says “___ is closer to ___” and writes the answer.",
    wedo_watch=["<b>Agrees with Fatima:</b> “Is 5,025 a multiple of 1,000? Count in 1,000s.”",
                "<b>Rounds to the wrong place:</b> “Read the question again. Nearest what?”"],
    stuck="Draw the number line with the 2 multiples and halfway. Underline the digit to the right of the rounding place.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Keep a number line in view.",
    skip="Protect: 2 multiples, halfway, the closer one. Leave the ★★★ problems until rounding is secure.",
    exits=["4,368: 4,370; 4,400; 4,000.", "8,500 rounds to 9,000."],
    show="Show “72,160 rounds to 71,000 (nearest 1,000)”. “Is it correct? Show it on a number line.”",
    stems="“___ is between ___ and ___.” “Halfway is ___.” “___ is closer to ___ than ___.” “___ rounded to the nearest ___ is ___.”",
    support="A number line with the multiples marked, a place value chart, a hundred square for the nearest 10.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: round to the nearest, multiple and halfway.",
                      point="728 is between 700 and 800. Halfway is 750. 728 is before halfway, so it is closer to 700: it rounds to 700.",
                      ell="Point to 700, 750 and 800 on the line. Say “multiple, halfway, multiple”. Students echo.",
                      student="“728 is closer to 700 than 800, so it rounds to 700.” Choral, partner, alone.",
                      tier2="Walk the line with a finger: 728 to 700 is 28, 728 to 800 is 72.",
                      watch="Students who say “round up”. Response: “Which multiple is nearest?”")

attach(L, {
    "prereq": [
        N("In this problem we round to the nearest 10.", "728 is between 720 and 730. Halfway is 725. 728 is past halfway, so 730.",
          ["Find 720 and 730.", "Halfway is 725.", "728 is closer to 730."], "Frame: “728 is closer to ___.”", "Number line 720 to 730.",
          "Writing 720. Response: “Is 728 before or after 725?”", tools=[NLT(720, 730, 1, 728)]),
        N("In this problem we find the next multiple of 100.", "728 has 7 hundreds, so it is between 700 and the next multiple, 800.", ["Look at the hundreds: 7.", "Count on 100: 800."],
          "Frame: “728 is between 700 and ___.”", "Count in 100s on a number line.", "Writing 710. Response: “Count in 100s: 700, 800.”"),
        N("In this problem we find halfway.", "Halfway between 700 and 800 is 750: 50 each way.", ["700 to 800 is 100.", "Half of 100 is 50.", "700 + 50 = 750."],
          "Frame: “Halfway is ___.”", "Fold a paper strip 700 to 800 in half.", "Writing 705. Response: “Half of 100 is 50.”"),
    ],
    "ido": [
        N("In this problem we round 62 two ways.", "62 is between 60 and 70; closer to 60. To the nearest 100 it is between 0 and 100, past 50: 100.",
          ["Nearest 10: 60 and 70.", "Halfway 65.", "62 rounds to 60.", "Nearest 100: 0 and 100, 62 rounds to 100."], "Frame: “62 is closer to ___.”",
          "Hundred square: find 62, look at 60 and 70.", "Saying 62 rounds to 0 to the nearest 100. Response: “Is 62 before or after 50?”",
          say="“Which 2 multiples is it between?”", tools=[NLT(60, 70, 1, 62)]),
        N("In this problem we round 1 number 3 ways.", "2,755: nearest 10 is 2,760 (exactly halfway), nearest 100 is 2,800, nearest 1,000 is 3,000.",
          ["Nearest 10: 2,750 or 2,760.", "Nearest 100: 2,700 or 2,800.", "Nearest 1,000: 2,000 or 3,000."], "Frame: “2,755 rounded to the nearest ___ is ___.”",
          "Underline the digit to the right of the rounding place.", "Same answer for each place. Response: “Nearest 10 and nearest 1,000 are different.”",
          tools=[NLT(2000, 3000, 100, 2755)]),
        N("In this problem we round from halfway.", "3,500 is exactly halfway, so it rounds to the next multiple, 4,000.", ["3,000 and 4,000.", "Halfway is 3,500.", "Halfway goes to 4,000."],
          "Frame: “Exactly halfway goes to ___.”", "Number line 3,000 to 4,000.", "Saying 3,000. Response: “Halfway goes to the next multiple.”",
          tools=[NLT(3000, 4000, 100, 3500)]),
    ],
    "wedo": [
        N("In this problem we round to the nearest 100.", "6,143 is between 6,100 and 6,200. Halfway is 6,150. 6,143 is before halfway: 6,100.",
          ["6,100 and 6,200.", "Halfway 6,150.", "6,100."], "Frame: “6,143 is closer to ___.”", "Number line 6,100 to 6,200.",
          "Writing 6,140. Response: “That is the nearest 10. Nearest 100?”", tools=[NLT(6100, 6200, 10, 6143)]),
        N("In this problem we circle all that round to 650.", "Numbers from 645 to 654 round to 650: 653, 645, 648. 655 rounds to 660.",
          ["Check each number.", "Is it between 645 and 654?", "Circle all of them."], "Frame: “___ rounds to 650.”",
          "Number line 640 to 660.", "Circling 655. Response: “655 is halfway: it goes to 660.”"),
        N("In this problem we check Fatima.", "A multiple of 1,000 ends in 000. 4,725 is between 4,000 and 5,000, past 4,500: 5,000.",
          ["Is 5,025 a multiple of 1,000? No.", "4,000 or 5,000.", "5,000."], "Frame: “Fatima is wrong because ___.”",
          "Number line in 1,000s.", "Circling True. Response: “Count in 1,000s. Do we say 5,025?”", tools=[NLT(4000, 5000, 100, 4725)]),
        N("In this problem we round 1 big number 3 ways.", "547,639: tens digit 3, ones 9: 547,640. Hundreds: 547,600. Thousands: 548,000.",
          ["Nearest 10: look at the ones.", "Nearest 100: look at the tens.", "Nearest 1,000: look at the hundreds."], "Frame: “I look at the ___ digit.”",
          "Place value chart; underline the digit to the right.", "Changing the other digits. Response: “Only the rounding place changes. Then zeros.”"),
    ],
    "youdo": [
        N("In this problem we round to the nearest 10.", "74 is between 70 and 80. Halfway 75. 74 is before halfway: 70.", ["70 and 80.", "Halfway 75.", "70."],
          "Frame: “74 is closer to ___.”", "Hundred square row 70 to 80.", "Writing 80. Response: “Is 74 past 75?”",
          tell="“Find halfway first.”", tools=[NLT(70, 80, 1, 74)]),
        N("In this problem we round to the nearest 100.", "1,552 is between 1,500 and 1,600. Halfway 1,550. 1,552 is past halfway: 1,600.",
          ["1,500 and 1,600.", "Halfway 1,550.", "1,600."], "Frame: “1,552 is closer to ___.”", "Number line 1,500 to 1,600.",
          "Writing 1,500. Response: “1,552 is just past halfway.”", tell="“Look at the tens digit.”", tools=[NLT(1500, 1600, 10, 1552)]),
        N("In this problem we round 9,867 three ways.", "Nearest 10: 9,870. Nearest 100: 9,900. Nearest 1,000: between 9,000 and 10,000, past 9,500: 10,000.",
          ["Nearest 10.", "Nearest 100.", "Nearest 1,000."], "Frame: “9,867 rounded to the nearest ___ is ___.”", "Number line 9,000 to 10,000.",
          "Writing 9,000. Response: “9,867 is past 9,500.”", tell="“Nearest 1,000 can be 10,000.”"),
        N("In this problem we circle all that round to 5,400.", "5,350 to 5,449 round to 5,400: 5,430, 5,380, 5,425.", ["Check each.", "Between 5,350 and 5,449?", "Circle all."],
          "Frame: “___ rounds to 5,400.”", "Number line 5,300 to 5,500.", "Circling 5,450. Response: “Halfway goes to 5,500.”",
          tell="“Check every number.”"),
        N("In this problem we round to the nearest 1,000.", "21,075 is between 21,000 and 22,000. Halfway 21,500. 21,075 is close to 21,000.",
          ["21,000 and 22,000.", "Halfway 21,500.", "21,000."], "Frame: “21,075 is closer to ___.”", "Number line in 100s.",
          "Picking 21,100. Response: “Is 21,100 a multiple of 1,000?”", tell="“The answer ends in 000.”"),
        N("In this problem we round a crowd.", "36,482 is between 36,000 and 37,000. Halfway 36,500. 36,482 is just before halfway: 36,000.",
          ["36,000 and 37,000.", "Halfway 36,500.", "36,000."], "Point to “about”. Frame: “About ___ people.”", "Number line 36,000 to 37,000.",
          "Writing 37,000. Response: “Is 36,482 past 36,500?”", tell="“Look at the hundreds digit.”"),
        N("In this problem we check Omar.", "37 is between 0 and 100. Halfway 50. 37 is closer to 0, so Omar is right.", ["0 and 100.", "Halfway 50.", "Circle True."],
          "Frame: “37 is closer to ___ than ___.”", "Number line 0 to 100.", "Circling False. Response: “Can a number round to 0? Look at the line.”",
          tell="“0 is a multiple of 100 too.”", tools=[NLT(0, 100, 10, 37)]),
        N("In this problem we find the smallest and greatest.", "Numbers from 365 to 374 round to 370. Smallest 365 (halfway goes up). Greatest 374.",
          ["365 is halfway: it rounds to 370.", "375 rounds to 380.", "So 365 to 374."], "Frame: “It can be ___ to ___.”",
          "Number line 360 to 380.", "Writing 375. Response: “375 is halfway to 380.”", tell="“Check the halfway numbers.”",
          tools=[NLT(360, 380, 1, 370)], reveals="Reasons about the edges of rounding."),
    ],
    "exit": [
        N("In this problem we round 1 number 3 ways.", "4,368: 4,370; 4,400; 4,000.", ["Nearest 10, 100, 1,000."], "Read the question aloud.",
          "Read aloud; no prompting.", "Same digit changed each time. Note it.", reveals="Rounds to each place."),
        N("In this problem we round from halfway.", "8,500 is exactly halfway: 9,000.", ["Circle c)."], "Read the choices aloud.", "Read aloud.",
          "Circling 8,000. Note it.", reveals="Knows the halfway rule."),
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


def _cols(n): return ["TTh", "Th", "H", "T", "O"] if n >= 10000 else (["Th", "H", "T", "O"] if n >= 1000 else ["H", "T", "O"])


def RN(p, val, to, ans):
    """support for rounding val to the nearest `to` (10, 100, 1,000)."""
    lo = val // to * to; hi = lo + to; mid = lo + to // 2
    _sup(p, [NLT(lo, hi, to // 10, val) | {"labels": [lo, mid, hi]}, {"k": "pvchart", "cols": _cols(val), "digits": val}],
         [f"1. Make {val:,} with place value counters.", f"2. Lay a strip from {lo:,} to {hi:,} with halfway {mid:,} marked.",
          f"3. Put a counter on {val:,}. Which end is closer? {ans}."],
         [f"1. Draw a number line from {lo:,} to {hi:,}.", f"2. Mark halfway: {mid:,}.", f"3. Mark {val:,}. Write the closer multiple: {ans}."],
         f"“{val:,} is between {lo:,} and {hi:,}. Halfway is {mid:,}. We choose the closer multiple; halfway goes to the next one.”")


def RNMULTI(p, val, answers):
    """support for rounding one number to the nearest 10, 100 and 1,000."""
    tools = [{"k": "pvchart", "cols": _cols(val), "digits": val}]
    for to in (10, 100, 1000):
        lo = val // to * to
        tools.append(NLT(lo, lo + to, to // 10, val) | {"labels": [lo, lo + to // 2, lo + to], "label": f"Number line: nearest {to:,}"})
    _sup(p, tools,
         [f"1. Make {val:,} with place value counters.", "2. For each place, find the 2 multiples on a number line strip and halfway.",
          f"3. Put a counter on {val:,} each time. Write the closer multiple: {answers}."],
         ["1. Draw 3 number lines: 10s, 100s, 1,000s.", f"2. Mark {val:,} on each and the halfway point."],
         "“Same number, different places to round to: each time we find the 2 multiples and halfway.”")


def RNSET(p, target, to, nums, ans):
    lo, hi = target - to // 2, target + to // 2
    _sup(p, [NLT(target - to, target + to, to // 10, target) | {"labels": [target - to, lo, target, hi, target + to], "marks": nums}],
         [f"1. Lay a strip from {target - to:,} to {target + to:,}.", f"2. Shade from {lo:,} up to just before {hi:,}: these round to {target:,}.",
          "3. Put a counter on each number. Circle the ones in the shaded part."],
         [f"1. Draw the number line and mark {lo:,} and {hi:,}.", f"2. {lo:,} is halfway: it rounds up to {target:,}. {hi:,} rounds up past it.", f"3. {ans}."],
         f"“Numbers from {lo:,} to just below {hi:,} round to {target:,}.”")


RN(L["prereq"][0], 728, 10, "730")
_sup(L["prereq"][1], [NLT(0, 1000, 100, 800) | {"labels": "all"}], ["1. Hold up hundred flats: 600, 700 ...", "2. Add 1 more flat: 800."],
     ["1. Draw jumps of 100 on a number line.", "2. Land on 800."], "“Counting in 100s adds 1 hundred each time.”")
_sup(L["prereq"][2], [NLT(700, 800, 10, 750) | {"labels": [700, 750, 800]}], ["1. Lay a strip from 700 to 800. Fold it in half.", "2. The fold is at 750."],
     ["1. Draw 700 to 800 in 10s.", "2. Count 5 jumps from each end: 750."], "“Halfway is the same distance from both ends: 50 each way.”")
_sup(L["ido"][0], [NLT(60, 70, 1, 62) | {"labels": [60, 65, 70]}, NLT(0, 100, 10, 62) | {"labels": [0, 50, 100]}],
     ["1. Strip 60 to 70: 62 is closer to 60.", "2. Strip 0 to 100: 62 is past 50, so closer to 100."],
     ["1. Draw 2 number lines: 60 to 70 and 0 to 100.", "2. Mark 62 and halfway on each."], "“The place we round to changes the 2 multiples.”")
RNMULTI(L["ido"][1], 2755, "2,760; 2,800; 3,000")
RN(L["ido"][2], 3500, 1000, "4,000")
RN(L["wedo"][0], 6143, 100, "6,100")
RNSET(L["wedo"][1], 650, 10, [653, 655, 645, 545, 648, 641], "653, 645, 648")
RN(L["wedo"][2], 4725, 1000, "5,000")
RNMULTI(L["wedo"][3], 547639, "547,640; 547,600; 548,000")
RN(L["youdo"][0], 74, 10, "70")
RN(L["youdo"][1], 1552, 100, "1,600")
RNMULTI(L["youdo"][2], 9867, "9,870; 9,900; 10,000")
RNSET(L["youdo"][3], 5400, 100, [5430, 5450, 5380, 5340, 5425, 5325], "5,430, 5,380, 5,425")
RN(L["youdo"][4], 21075, 1000, "21,000")
RN(L["youdo"][5], 36482, 1000, "36,000")
RN(L["youdo"][6], 37, 100, "0")
RNSET(L["youdo"][7], 370, 10, [365, 374], "smallest 365, greatest 374")
RNMULTI(L["exit"][0], 4368, "4,370; 4,400; 4,000")
RN(L["exit"][1], 8500, 1000, "9,000")

_warm(L, [
    gd(intro="In this box we multiply 7 × 8.", point="7 × 8 is 7 groups of 8: 5 × 8 = 40 and 2 × 8 = 16 make 56.", steps=["5 × 8 = 40.", "2 × 8 = 16.", "40 + 16 = 56."],
       ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart: column 7, down to row 8.", watch="Writing 54. Response: “Split 7 into 5 and 2.”",
       tools=[{"k": "multchart", "col": 7, "row": 8}],
       support=dict(concrete=["Make 7 rows of 8 counters.", "Split after 5 rows: 40 and 16."], visual=["Draw a 7 by 8 array split after 5 rows."],
                    say="“7 rows of 8 is 56.”", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the value of the 6 in 46,213.", point="The 6 is in the thousands place, so it is worth 6 thousands: 6,000.",
       steps=["Put 46,213 in a place value chart.", "The 6 is in the thousands.", "Write 6,000."], ell="Frame: “The 6 is worth ___.”", tier2="Place value chart with headings.",
       watch="Writing 6. Response: “Which place is the 6 in?”", tools=[{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46,213"}],
       support=dict(concrete=["Make 46,213 with place value counters.", "Point to the thousands: 6 counters of 1,000."], visual=["Write 46,213 under place headings.", "Ring the 6: thousands."],
                    say="“A digit's value depends on its place.”", tools=[{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46,213"}])),
    gd(intro="In this box we compare 72,160 and 71,980.", point="Compare from the left: same ten thousands (7); thousands 2 > 1, so 72,160 > 71,980.",
       steps=["Line up the digits.", "Ten thousands: 7 and 7.", "Thousands: 2 and 1. Write >."], ell="Frame: “___ is greater than ___.”", tier2="Place value chart for both.",
       watch="Writing < because 980 > 160. Response: “Start at the left: the biggest place.”",
       tools=[{"k": "compare", "a": 72160, "b": 71980}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "72,160"}],
       support=dict(concrete=["Make both numbers with counters, one under the other.", "Compare the biggest place first."], visual=["Write the numbers one under the other.", "Ring the first digits that differ: 2 and 1."],
                    say="“The first place that is different decides.”", tools=[{"k": "compare", "a": 72160, "b": 71980}])),
    gd(intro="In this box we add 346 + 278.", point="Ones 6 + 8 = 14: exchange 10 ones for 1 ten. Tens 4 + 7 + 1 = 12: exchange 10 tens for 1 hundred. 624.",
       steps=["6 + 8 = 14: write 4, exchange 1 ten.", "4 + 7 + 1 = 12: write 2, exchange 1 hundred.", "3 + 2 + 1 = 6: 624."], ell="Frame: “The total is ___.”",
       tier2="Column method mat with counters.", watch="Writing 5114. Response: “Each place holds one digit. Exchange.”",
       tools=[{"k": "column", "op": "+", "a": 346, "b": 278}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 346}],
       support=dict(concrete=["Make 346 and 278 with counters.", "Put the ones together: 14. Exchange 10 for 1 ten.", "Tens: 12. Exchange 10 for 1 hundred."],
                    visual=["Draw the column method with the exchanged digits."], say="“10 in a place makes 1 in the next place.”",
                    tools=[{"k": "column", "op": "+", "a": 346, "b": 278}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "row": 8}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46,213"}, {"k": "arrowcards", "n": 46213, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [46213]}],
        [{"k": "compare", "a": 72160, "b": 71980}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "72,160"}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "ends", "marks": [72160]}],
        [{"k": "column", "op": "+", "a": 346, "b": 278}, {"k": "base10", "a": 346, "b": 278, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 346}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 720, "to": 730, "step": 1, "marks": [728], "labels": [720, 725, 730]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 728}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [800], "labels": "all"}, {"k": "countingstick", "step": 100, "from": 0}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 800}],
        [{"k": "numberline", "from": 700, "to": 800, "step": 10, "marks": [750], "labels": [700, 750, 800]}, {"k": "pvchart", "digits": 750}, {"k": "estimateline", "from": 700, "to": 800, "n": "?", "at": 750, "half": True, "ticks": "all"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 60, "to": 70, "step": 1, "marks": [62], "labels": [60, 65, 70]}, {"k": "pvchart", "digits": "62"}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2755}, {"k": "numberline", "from": 2750, "to": 2760, "step": 1, "marks": [2755], "labels": [2750, 2755, 2760], "label": "Number line: nearest 10"}, {"k": "arrowcards", "n": 2755, "split": True}],
        [{"k": "numberline", "from": 3000, "to": 4000, "step": 100, "marks": [3500], "labels": [3000, 3500, 4000]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3500}, {"k": "estimateline", "from": 3000, "to": 4000, "n": "?", "at": 3500, "half": True, "ticks": "all"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 6100, "to": 6200, "step": 10, "marks": [6143], "labels": [6100, 6150, 6200]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6143}],
        [{"k": "numberline", "from": 640, "to": 660, "step": 1, "marks": [653, 655, 645, 545, 648, 641], "labels": [640, 645, 650, 655, 660]}, {"k": "pvchart", "digits": 653}],
        [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "marks": [4725], "labels": [4000, 4500, 5000]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4725}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 547639}, {"k": "numberline", "from": 547630, "to": 547640, "step": 1, "marks": [547639], "labels": [547630, 547635, 547640], "label": "Number line: nearest 10"}, {"k": "arrowcards", "n": 547639, "split": True}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74], "labels": [70, 75, 80]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 74}],
        [{"k": "numberline", "from": 1500, "to": 1600, "step": 10, "marks": [1552], "labels": [1500, 1550, 1600]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1552}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 9867}, {"k": "numberline", "from": 9860, "to": 9870, "step": 1, "marks": [9867], "labels": [9860, 9865, 9870], "label": "Number line: nearest 10"}, {"k": "arrowcards", "n": 9867, "split": True}],
        [{"k": "numberline", "from": 5300, "to": 5500, "step": 10, "marks": [5430, 5450, 5380, 5340, 5425, 5325], "labels": [5300, 5350, 5400, 5450, 5500]}, {"k": "pvchart", "digits": 5430}],
        [{"k": "numberline", "from": 21000, "to": 22000, "step": 100, "marks": [21075], "labels": [21000, 21500, 22000]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 21075}],
        [{"k": "numberline", "from": 36000, "to": 37000, "step": 100, "marks": [36482], "labels": [36000, 36500, 37000]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 36482}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [37], "labels": [0, 50, 100]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 37}],
        [{"k": "numberline", "from": 360, "to": 380, "step": 1, "marks": [365, 374], "labels": [360, 365, 370, 375, 380]}, {"k": "pvchart", "digits": 365}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4368}, {"k": "numberline", "from": 4360, "to": 4370, "step": 1, "marks": [4368], "labels": [4360, 4365, 4370], "label": "Number line: nearest 10"}, {"k": "arrowcards", "n": 4368, "split": True}],
        [{"k": "numberline", "from": 8000, "to": 9000, "step": 100, "marks": [8500], "labels": [8000, 8500, 9000]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 8500}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46,213"}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [46213]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "72,160"}, {"k": "compare", "a": 72160, "b": 71980}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 346}, {"k": "column", "op": "+", "a": 346, "b": 278}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 720, "to": 730, "step": 1, "marks": [728], "labels": [720, 725, 730]}, {"k": "numberline", "from": 720, "to": 730, "step": 1, "marks": [728], "labels": [720, 725, 730]}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [800], "labels": "all"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [800], "labels": "all"}),
        ({"k": "numberline", "from": 700, "to": 800, "step": 10, "marks": [750], "labels": [700, 750, 800]}, {"k": "numberline", "from": 700, "to": 800, "step": 10, "marks": [750], "labels": [700, 750, 800]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 60, "to": 70, "step": 1, "marks": [62], "labels": [60, 65, 70]}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "marks": [62], "labels": [60, 65, 70]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2755}, {"k": "numberline", "from": 2750, "to": 2760, "step": 1, "marks": [2755], "labels": [2750, 2755, 2760], "label": "Number line: nearest 10"}),
        ({"k": "numberline", "from": 3000, "to": 4000, "step": 100, "marks": [3500], "labels": [3000, 3500, 4000]}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "marks": [3500], "labels": [3000, 3500, 4000]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 6100, "to": 6200, "step": 10, "marks": [6143], "labels": [6100, 6150, 6200]}, {"k": "numberline", "from": 6100, "to": 6200, "step": 10, "marks": [6143], "labels": [6100, 6150, 6200]}),
        ({"k": "numberline", "from": 640, "to": 660, "step": 1, "marks": [653, 655, 645, 545, 648, 641], "labels": [640, 645, 650, 655, 660]}, {"k": "numberline", "from": 640, "to": 660, "step": 1, "marks": [653, 655, 645, 545, 648, 641], "labels": [640, 645, 650, 655, 660]}),
        ({"k": "numberline", "from": 4000, "to": 5000, "step": 100, "marks": [4725], "labels": [4000, 4500, 5000]}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "marks": [4725], "labels": [4000, 4500, 5000]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 547639}, {"k": "numberline", "from": 547630, "to": 547640, "step": 1, "marks": [547639], "labels": [547630, 547635, 547640], "label": "Number line: nearest 10"}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74], "labels": [70, 75, 80]}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74], "labels": [70, 75, 80]}),
        ({"k": "numberline", "from": 1500, "to": 1600, "step": 10, "marks": [1552], "labels": [1500, 1550, 1600]}, {"k": "numberline", "from": 1500, "to": 1600, "step": 10, "marks": [1552], "labels": [1500, 1550, 1600]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 9867}, {"k": "numberline", "from": 9860, "to": 9870, "step": 1, "marks": [9867], "labels": [9860, 9865, 9870], "label": "Number line: nearest 10"}),
        ({"k": "numberline", "from": 5300, "to": 5500, "step": 10, "marks": [5430, 5450, 5380, 5340, 5425, 5325], "labels": [5300, 5350, 5400, 5450, 5500]}, {"k": "numberline", "from": 5300, "to": 5500, "step": 10, "marks": [5430, 5450, 5380, 5340, 5425, 5325], "labels": [5300, 5350, 5400, 5450, 5500]}),
        ({"k": "numberline", "from": 21000, "to": 22000, "step": 100, "marks": [21075], "labels": [21000, 21500, 22000]}, {"k": "numberline", "from": 21000, "to": 22000, "step": 100, "marks": [21075], "labels": [21000, 21500, 22000]}),
        ({"k": "numberline", "from": 36000, "to": 37000, "step": 100, "marks": [36482], "labels": [36000, 36500, 37000]}, {"k": "numberline", "from": 36000, "to": 37000, "step": 100, "marks": [36482], "labels": [36000, 36500, 37000]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [37], "labels": [0, 50, 100]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [37], "labels": [0, 50, 100]}),
        ({"k": "numberline", "from": 360, "to": 380, "step": 1, "marks": [365, 374], "labels": [360, 365, 370, 375, 380]}, {"k": "numberline", "from": 360, "to": 380, "step": 1, "marks": [365, 374], "labels": [360, 365, 370, 375, 380]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4368}, {"k": "numberline", "from": 4360, "to": 4370, "step": 1, "marks": [4368], "labels": [4360, 4365, 4370], "label": "Number line: nearest 10"}),
        ({"k": "numberline", "from": 8000, "to": 9000, "step": 100, "marks": [8500], "labels": [8000, 8500, 9000]}, {"k": "numberline", "from": 8000, "to": 9000, "step": 100, "marks": [8500], "labels": [8000, 8500, 9000]}),
    ],
})
# ---- end best tools ----

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402,F401
_NL = lambda lo, hi, v: NLT(lo, hi, (hi - lo) // 10, v) | {"labels": [lo, (lo + hi) // 2, hi]}
_PC = lambda v: {"k": "pvchart", "cols": _cols(v), "digits": v}
# decision 7: a partly worked We Do 1 (the I Do 1 type): 86 to the nearest 10 is done; students round to the nearest 100 on the 0 to 100 line
add_problem(L, "wedo", dict(prompt="Round 86 to the nearest 10. Then to the nearest 100.", svg=rline(0, 100, 86, step=10),
                            work=frs("to the nearest 10: 90", "to the nearest 100: {B}"), a="100 (86 to the nearest 10 is 90: done)",
                            notes="Partly worked: 86 to the nearest 10 is 90 (done). Students round 86 to the nearest 100 on the number line: 100."),
            dict(intro="In this problem we finish the last step.", point="Nearest 10 is done: 86 is between 80 and 90, past 85, so 90. Nearest 100: 86 is between 0 and 100, past halfway 50, so 100.",
                 steps=["Read the done step: 86 rounds to 90 (nearest 10).", "Nearest 100: the 2 multiples are 0 and 100.", "Halfway is 50. 86 is past 50.", "Students write 100."],
                 say="“The nearest 10 is done. Now the nearest 100: which 2 multiples? Where is halfway?”", student="“86 is closer to 100, so it rounds to 100.”",
                 ell="Frame: “86 is between ___ and ___. It is closer to ___.”", tier2="Walk the 0 to 100 line with a finger: 86 is near the 100 end.",
                 watch="Writing 0 or 90. Response: “Nearest 100: is 86 before or after 50?”",
                 stuck="Reteach the prerequisite: halfway. Fold a 0 to 100 strip in half: the fold is 50.", tools=[_NL(0, 100, 86), _NL(80, 90, 86)]),
            dict(concrete=["Lay a strip from 0 to 100 with halfway 50 marked.", "Put a counter on 86. Which end is closer? 100."],
                 visual=["Draw a number line 0 to 100. Mark 50.", "Mark 86. Write the closer multiple: 100."], say="“86 is past halfway, so it rounds to 100.”",
                 tools=[_NL(0, 100, 86), _NL(80, 90, 86)]),
            best=[_NL(0, 100, 86), _PC(86), _NL(80, 90, 86)], tools=(_PC(86), _NL(0, 100, 86)), at=0)
# decision 7: 3 ★ problems of one type in a row (round on a number line to the nearest 10, 100 or 1,000): 74, 1,552 and a new 4,630; "Round 9,867" follows
add_problem(L, "youdo", dict(stars=1, prompt="Round 4,630 to the nearest 1,000.", svg=rline(4000, 5000, 4630, step=100), work=big("{B}"), a="5,000"),
            dict(intro="In this problem we round to the nearest 1,000.", point="★ 4,630 is between 4,000 and 5,000. Halfway 4,500. 4,630 is past halfway: 5,000.",
                 steps=["4,000 and 5,000.", "Halfway 4,500.", "5,000."], tell="“Look at the hundreds digit.”", ell="Frame: “4,630 is closer to ___.”",
                 tier2="Number line 4,000 to 5,000.", watch="Writing 4,000 or 4,600. Response: “Is 4,630 past 4,500? Nearest 1,000 ends in 000.”",
                 stuck="Reteach the prerequisite: halfway. Halfway between 4,000 and 5,000 is 4,500: count 5 jumps of 100 from each end.", tools=[_NL(4000, 5000, 4630)]),
            dict(concrete=["Make 4,630 with place value counters.", "Lay a strip from 4,000 to 5,000 with halfway 4,500 marked.", "Put a counter on 4,630. Which end is closer? 5,000."],
                 visual=["Draw a number line from 4,000 to 5,000.", "Mark halfway: 4,500.", "Mark 4,630. Write the closer multiple: 5,000."],
                 say="“4,630 is between 4,000 and 5,000. Halfway is 4,500. We choose the closer multiple.”", tools=[_NL(4000, 5000, 4630), _PC(4630)]),
            best=[_NL(4000, 5000, 4630), _PC(4630), {"k": "arrowcards", "n": 4630, "split": True}], tools=(_PC(4630), _NL(4000, 5000, 4630)), at=2)
_H = "Reteach the prerequisite: halfway. Fold a strip between the 2 multiples in half: the fold is halfway."
_M = "Reteach the prerequisite: the 2 multiples. Count in 10s, 100s or 1,000s on a number line and say the one before and the one after."
fill_teacher(L, {
    "prereq": [("“Which 2 tens is 728 between?”", _M), ("“Count in 100s with me: 600, 700 ...”", "Reteach the prerequisite: count in 100s with hundred flats: 100, 200 ... 1,000."),
               ("“Fold the strip. Where is the middle?”", "Reteach the prerequisite: half of 100 is 50. Fold a 100 strip in half.")],
    "ido": [(None, _M), ("“Nearest 10, 100, 1,000: find the 2 multiples each time.”", _M), ("“Exactly halfway goes to the next multiple.”", _H)],
    "wedo": [(None, None), ("“Which 2 multiples of 100? Where is halfway?”", _H), ("“Which 2 multiples of 10? Where is halfway?”", _H), ("“Is 5,025 a multiple of 1,000? Count in 1,000s.”", _M),
             ("“Which digit do we look at for the nearest 10? 100? 1,000?”", "Reteach the prerequisite: a digit's value. Put 547,639 in a place value chart and say each digit's value.")],
    "youdo": [(None, _H), (None, _H), (None, None), (None, _M), (None, _H), (None, _M), (None, _H), (None, _M), (None, _H)],
    "exit": [("“Read it yourself. Find the 2 multiples each time.”", _M), ("“Read it yourself. Exactly halfway goes to the next multiple.”", _H)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "round on a number line" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
