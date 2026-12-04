"""G2 · Subtract 10s across a 100. WRM Y3 Autumn Block 2 Step 9.
Sources: the step's teaching slides (240 − 60 on a 10s track, 430 − 80 counted back in 10s and in two jumps,
247 − 70, missing digits, which calculations cross a hundred, Nijah's error) and its Guide D teaching guide.
Pictures (defs/_yb15.py, defs/_w07_g2.py): a big 10s number track, empty number lines with two jumps back (to the
hundred, then the rest). A mental method: no column method. CCSS test formats: true or false, circle all that apply,
explain, a 2-step word problem with a working grid."""
from lessons import BOX, choices, coins_svg
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._yb15 import enl, track, nl_tool, PV
import svg

TR = dict(w=70, h=54, fs=24)
TF = choices(["True", "False"])
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}


def back(a, sub, hund, boxes=True, Wd=560):
    """a − sub on an empty line: first jump back in tens to `hund` (the hundred, or just past it when there are ones),
    then the rest. boxes=True: the numbers and jumps to fill."""
    end = a - sub
    if boxes:
        return enl([end, hund, a], jumps=[(a, hund, None), (hund, end, None)], boxes=[hund, end], Wd=Wd)
    return enl([end, hund, a], jumps=[(a, hund, f"−{a - hund}"), (hund, end, f"−{hund - end}")], Wd=Wd)


L = dict(
    id="G2_Subtract_10s_across_a_100", warm_h=30, check_h=46,
    tools=["numberline", "numbertrack", "pvchart", "partwhole", "rod", "flat"],
    grade="Grade 2",
    title="Subtract 10s across a 100",
    ican="I can subtract 10s across a 100. I jump back to the hundred, or just past it, first.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 9",
    student_intro="In this lesson we will subtract 10s across a 100. We will jump back to the hundred, or just past it, first.",
    warm4=[
        W(big("15 − 8 ="), "7", "15 − 8 = ___", "Subtract facts", "fluency", calc=True),
        W(big("38 + 50 ="), "88", "38 + 50 = ___", "Add 10s", "last week", calc=True),
        W(f'Count the money.{vis(coins_svg([50, 25, 10, 5], grade="Grade 2"))}{fr(BOX + " dirhams")}', "90 dirhams",
          "Count the money: 50, 25, 10 and 5 dirhams.", "Money", "last month"),
        W(f'Count in 10s back.{vis(track(["90", "80", "70", ""], w=74, h=60, fs=26))}', "60", "Count back in 10s: 90, 80, 70, ___",
          "Place value", "last term"),
    ],
    prereq=[
        dict(q=f'Count back in 10s.{vis(track(["320", "310", "", ""], w=74, h=62, fs=26))}', a="300, 290", slide="Count back in 10s: 320, 310, ___, ___"),
        dict(q=big("100 − 40 ="), a="60", slide="100 − 40 = ___", calc=True),
        dict(q=f'Complete.{vis(svg.part_whole(80, [30, None], r=30))}', a="50", slide="80 is 30 and ___"),
    ],
    intro=dict(
        vocab=[("multiple of 100", "100, 200, 300, 400 ..."), ("partition", "split a number: 80 = 30 + 50"),
               ("count back", "go down: 430, 420, 410")],
        svg=back(430, 80, 400, boxes=False, Wd=520),
        rule="Jump back in tens to the hundred, or just past it. Then subtract the rest of the tens. The ones digit stays the same.",
        stem="The hundred before ___ is ___. ___ is ___ and ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count back 6 tens from 330.", svg=track(["270", "280", "290", "300", "310", "320", "330"], **TR),
             work=fr(f"330 − 60 = {BOX}"), a="270",
             notes="Finger on 330. Count back 6 tens: 320, 310, 300, 290, 280, 270. SAY: “We went past 300. The hundreds digit changed from 3 to 2.”"),
        dict(wide=True, prompt="Jump back to the hundred. Work out 430 − 80.", svg=back(430, 80, 400, boxes=False),
             work=fr(f"430 − 80 = {BOX}"), a="80 = 30 + 50 · 430 − 30 = 400 · 400 − 50 = 350",
             notes="THINK ALOUD: “The hundred before 430 is 400. 430 to 400 is 30. 80 is 30 and 50. 400 − 50 = 350.” ASK: “Why split 80 into 30 and 50?”"),
    ],
    wedo=[
        dict(wide=True, prompt="Work out 247 − 70. Fill in the jumps and the numbers.", svg=back(247, 70, 207), work=fr(f"247 − 70 = {BOX}"),
             a="−40 to 207 · −30 to 177 · 177",
             notes="ASK: “Jump back in tens only. 247 to 207 is 40.” 70 is 40 and 30. 207 − 30 = 177. SAY: “The ones digit 7 stays the same.”"),
        dict(prompt="Circle all that cross a hundred.", work=choices(["450 − 30", "420 − 50", "610 − 20", "380 − 70"]),
             a="420 − 50 and 610 − 20",
             notes="ASK for each: “How many tens to the hundred? Is that less than what we take away?” 420: 2 tens, take 5: crosses. 610: 1 ten, take 2: crosses."),
        dict(prompt="Find the missing number. 530 − ___ = 470.", svg=enl([470, 500, 530], jumps=[(530, 500, "−30"), (500, 470, "−30")], Wd=420),
             work=fr(f"530 − {BOX} = 470"), a="60",
             notes="SAY: “From 530 back to 500 is 3 tens. From 500 back to 470 is 3 tens. 6 tens altogether: 60.”"),
        dict(prompt="Nijah says 728 − 50 = 723. Is Nijah right?", work=choices(["Yes", "No"]) + fr(f"728 − 50 = {BOX}"),
             a="No. Nijah took away 5 ones. 728 − 50 = 678",
             notes="ASK: “50 is 5 what?” (tens). SAY: “Take away tens. The ones digit stays 8.” 728 − 20 = 700, 700 − 30 = 670 + 8: 678."),
    ],
    youdo=[
        dict(stars=1, prompt="Count back in 10s. Circle the next number.", svg=track(["520", "510", "500", "?"], w=62, h=50, fs=22),
             work=choices(["499", "490", "400"]), a="490"),
        dict(stars=1, prompt="Use the number line. Work out 340 − 60.", svg=back(340, 60, 300), work="", a="−40 to 300 · −20 to 280 · 280"),
        dict(stars=1, prompt="Work out 210 − 30.", work=big("210 − 30 ="), calc=True, a="180"),
        dict(stars=2, prompt="Use the number line. Work out 615 − 50.", svg=back(615, 50, 605), work="", a="−10 to 605 · −40 to 565 · 565"),
        dict(stars=2, prompt="True or false?", work=big("403 − 20 = 383") + TF, a="True: 403 − 20 = 383"),
        dict(stars=2, prompt="Circle the missing digit.", work=big("5?2 − 60 = 462") + choices(["0", "1", "2"]), a="2 (522 − 60 = 462)"),
        dict(stars=3, prompt="Explain why 520 − 70 crosses a hundred.", work='<div class="wline"></div><div class="wline"></div>',
             a="520 has only 2 tens. We take away 7 tens, so we go past 500 (520 − 70 = 450)."),
        dict(stars=3, work=True, multistep=True, prompt="A shop has 325 pens. It sells 40 pens on Sunday. It sells 50 pens on Monday. How many pens are left?",
             a="325 − 40 = 285 · 285 − 50 = 235 pens"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 436 − 70. Fill in the jumps and the numbers.", work=vis(back(436, 70, 406, Wd=600)),
             a="−30 to 406 · −40 to 366 · 366"),
        dict(wide=True, prompt="1. Complete. 2. Circle the digits that changed.", work=fr(f"260 − 90 = {BOX}") + choices(["only the tens", "the tens and the hundreds"]),
             a="170 · the tens and the hundreds"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 9 · Subtract 10s across a 100"
L["guide_url"] = "https://drive.google.com/file/d/19TagL7qWG5CjR_WgqwLCGUTK3tBDFQmw/view"
L["guide"] = guide(
    one="Taking away tens can cross a hundred, so the hundreds digit changes too; jump back to the hundred (or just past it) first, then take away the rest: “The hundred before 430 is 400. 80 is 30 and 50.”",
    dnm="partition the tens so the first jump lands on the hundred (80 = 30 + 50). We take away tens only, so the ones digit never changes (728 − 50 = 678, not 723).",
    model="An empty number line with two jumps back, backed by a 10s track and base 10 (1 flat swaps for 10 rods).",
    avoid="The column method. Counting back one ten at a time once the two-jump method is shown.",
    strands=["subtract facts", "add 10s", "money", "count back in 10s"],
    checks=["Count back in 10s across a hundred: 320, 310, 300, 290.", "Bonds to 100 in tens: 100 − 40.", "Partition a multiple of 10: 80 = 30 + 50."],
    gate="if counting back in 10s past a hundred is not secure (310, 300, 290), run the instructional assistant pre-teach on a 10s track first.",
    vocab=[("multiple of 100", "100, 200, 300 ..."), ("partition", "split a number: 80 = 30 + 50"), ("count back", "go down: 430, 420, 410")],
    words=["“What is the hundred before 430?”", "“How many tens get us there? How many are left?”",
           "“Did the ones digit change? Why not?”", "“What changed: the tens only, or the hundreds too?”"],
    routine="Read it, find the hundred, partition the tens, make two jumps, say what changed. Choral, partner, alone.",
    route=["330 − 60 on a 10s track: count back past 300.", "430 − 80: back to 400 (− 30), then − 50.", "Compare with counting back in 10s: two jumps are faster."],
    ido_watch=["<b>Stops at the hundred</b> (430 − 80 = 400): “How many tens are still to take away?”",
               "<b>Hundreds digit not changed</b> (430 − 80 = 450): “We went past 400. What is the hundred now?”"],
    talk="Partner A says the first jump (“− 40 to 207”), partner B says the rest (“− 30 to 177”). Swap.",
    wedo_watch=["<b>Takes ones, not tens</b> (Nijah: 728 − 50 = 723): “50 is 5 tens. Which digit is the tens?”",
                "<b>Jumps to 200 from 247</b>: “Jump in tens only: 247 − 40 = 207.”"],
    stuck="Give the first jump (430 − 30 = 400), then ask “How many tens are left?”",
    indep="Check every student's first ★ problem within 2 minutes. Base 10, a 10s track and blank number lines on the tables.",
    skip="Protect: jump back to the hundred, then the rest, on a number line. Leave the explain and pens problems until the jumps are secure.",
    exits=["436 − 70: − 30 to 406, − 40 to 366. Shows: two jumps in tens, ones digit kept.", "260 − 90 = 170; the tens and the hundreds changed."],
    show="“Ali says 512 − 30 = 482. Is Ali right?” (Yes: − 10 to 502, then − 20 to 482.)",
    stems="“The hundred before ___ is ___.” · “___ is ___ and ___.” · “The ones digit stays the same.”",
    support="Base 10 (flats and rods), a 10s number track, blank number lines, part-whole mats.")
L["warm_guide"] = warm_guide(["subtract facts", "add 10s", "money", "count back in 10s"],
                             "Read the boxes aloud. Have base 10 and play dirham coins (5, 10, 25, 50 dh) on the table.")
L["learn_guide"] = gd(intro="In this lesson we will subtract 10s across a 100.",
    point="Taking away tens can go past a hundred. 1 hundred is 10 tens, so when we cross it the hundreds digit changes too.",
    ell="Pre-teach 3 words: multiple of 100, partition, count back. Point to 100, 200, 300 on a line. Gesture: a hand jumping left for “back”.",
    student="“The hundred before ___ is ___. ___ is ___ and ___.” Choral, partner, alone.",
    tier2="Model first: swap 1 flat for 10 rods and take rods away. Keep a 10s track on the board all lesson.",
    watch="Students who take away ones. Response: “50 is 5 tens. Take away rods, not cubes.”")

NL = lambda a, b, js: nl_tool(min(a, b, *[y for _, y in js]), max(a, b), js)
finish(L, {
    "prereq": [
        N("In this problem we count back in 10s past 300.", "Counting back in 10s crosses a hundred: 30 tens, then 29 tens.",
          ["Read 320, 310.", "10 less: 300.", "10 less: 290."], "Frame: “10 less than 300 is ___.”", "Count rods back: 32 tens, 31 tens, 30 tens, 29 tens.",
          "Writing 200 after 300. Response: “300 is 30 tens. 1 ten less is 29 tens: 290.”", tools=[{"k": "numbertrack", "from": 280, "to": 330}],
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first."),
        N("In this problem we find 100 − 40.", "4 + 6 = 10, so 40 + 60 = 100. 100 − 40 = 60.",
          ["4 and 6 make 10.", "So 40 and 60 make 100.", "Write 60."], "Frame: “40 and ___ make 100.”", "10 rods: take 4 away, count the rest.",
          "Writing 6. Response: “6 tens: 60.”", tools=[NL(0, 100, [(100, 60)])]),
        N("In this problem we partition 80.", "80 is 30 and 50. This split lets us jump back to a hundred first.",
          ["The whole is 80.", "One part is 30.", "80 − 30 = 50."], "Frame: “80 is 30 and ___.”", "8 rods: move 3 away, count the rest.",
          "Writing 110 (adds). Response: “The parts are smaller than the whole.”", tools=[PW(80, [30, "?"])]),
    ],
    "ido": [
        N("In this problem we count back 6 tens from 330.", "Taking tens away can cross a hundred, so the hundreds digit changes too.",
          ["Finger on 330.", "Count back 6 tens: 320, 310, 300, 290, 280, 270.", "Write 270."], "Hold up a finger for each ten. Frame: “Before 300 comes ___.”",
          "Count rods back. At 300, swap 1 flat for 10 rods.", "Stopping at 300. Response: “That is 3 tens. We take 6 tens.”",
          tools=[{"k": "numbertrack", "from": 270, "to": 330}], say="“We passed 300. Which digits changed?”", student="“330 − 60 = 270.”"),
        N("In this problem we jump back to the hundred to work out 430 − 80.", "Partition 80 so the first jump lands on 400: 30 and 50. Two jumps are faster than 8.",
          ["The hundred before 430 is 400.", "430 − 30 = 400.", "80 is 30 and 50.", "400 − 50 = 350."], "Frame: “The hundred before 430 is ___.”",
          "Part-whole mat for 80 = 30 + 50 beside the line.", "Writing 450 (adds). Response: “Subtract: the jumps go back.”",
          tools=[NL(430, 350, [(430, 400), (400, 350)]), PW(80, [30, 50])], say="“Why split 80 into 30 and 50?”", student="“430 − 80 = 350.”"),
    ],
    "wedo": [
        N("In this problem we work out 247 − 70.", "Jump back in tens: 247 − 40 = 207 (the ones stay 7). 70 is 40 and 30. 207 − 30 = 177.",
          ["247 − 40 = 207.", "70 is 40 and 30.", "207 − 30 = 177."], "Frame: “First I take ___. Then I take ___.”",
          "Base 10: 2 flats, 4 rods, 7 cubes. Take 4 rods, swap a flat, take 3 rods.", "Jumping to 200 (takes the ones too). Response: “Take tens only.”",
          tools=[NL(247, 177, [(247, 207), (207, 177)])]),
        N("In this problem we circle all that cross a hundred.", "A subtraction crosses a hundred when we take more tens than the number has: 420 has 2 tens, take 5.",
          ["Read the tens digit.", "Compare with the tens we take.", "More? It crosses. Circle it."], "Frame: “___ has ___ tens. We take ___ tens.”",
          "Build each with rods.", "Circling 450 − 30. Response: “450 has 5 tens. Take 3. Do we pass 400?”", tools=[PV(420)]),
        N("In this problem we find the missing number: 530 − ___ = 470.", "Count the jumps back: 30 to 500, then 30 to 470. 60 in all.",
          ["530 back to 500: 30.", "500 back to 470: 30.", "30 + 30 = 60."], "Frame: “I took ___ and ___. That is ___.”",
          "Count rods back on a 10s track.", "Writing 470 or 6. Response: “How many tens did we jump?”", tools=[NL(530, 470, [(530, 500), (500, 470)])]),
        N("In this problem we check Nijah: 728 − 50 = 723.", "Nijah took 5 ones. 50 is 5 tens: 728 − 20 = 708, 708 − 30 = 678.",
          ["50 is 5 tens.", "728 − 20 = 708.", "708 − 30 = 678.", "Circle No."], "Frame: “Nijah is not right because ___.”",
          "Build 728: take 5 rods, not 5 cubes.", "Agreeing with Nijah. Response: “Which digit is the tens?”", tools=[PV(728), NL(728, 678, [(728, 708), (708, 678)])]),
    ],
    "youdo": [
        N("In this problem we count back in 10s past 500.", "10 less than 500 is 490: the hundreds digit changes.",
          ["1. Read 520, 510, 500.", "2. 10 less than 500.", "3. Circle 490."], "Frame: “10 less than 500 is ___.”", "Count rods back.",
          "Circling 499 (1 less). Response: “10 less, not 1 less.”", tell="“Count back in 10s, not 1s.”", tools=[{"k": "numbertrack", "from": 480, "to": 520}]),
        N("In this problem we work out 340 − 60 on a number line.", "340 back to 300 is 40. 60 is 40 and 20. 300 − 20 = 280.",
          ["1. Jump back to 300: − 40.", "2. 60 is 40 and 20.", "3. Jump − 20: 280."], "Frame: “The hundred before 340 is ___.”", "Part-whole mat for 60.",
          "Writing 320. Response: “Did we take all 60?”", tell="“Jump to the hundred first.”", tools=[NL(340, 280, [(340, 300), (300, 280)])]),
        N("In this problem we work out 210 − 30 on grid paper.", "210 back to 200 is 10. 30 is 10 and 20. 200 − 20 = 180.",
          ["1. 210 − 10 = 200.", "2. 200 − 20 = 180.", "3. Write 180."], "Frame: “First ___. Then ___.”", "10s track from 170 to 210.",
          "Writing 280 (hundreds not changed). Response: “We went past 200.”", tell="“Did you cross a hundred?”", tools=[NL(210, 180, [(210, 200), (200, 180)])]),
        N("In this problem we work out 615 − 50.", "Jump in tens: 615 − 10 = 605. 50 is 10 and 40. 605 − 40 = 565. The ones stay 5.",
          ["1. 615 − 10 = 605.", "2. 50 is 10 and 40.", "3. 605 − 40 = 565."], "Frame: “The ones digit stays ___.”", "Base 10 for 615.",
          "Writing 610 (takes 5 ones). Response: “50 is 5 tens.”", tell="“Keep the ones digit.”", tools=[NL(615, 565, [(615, 605), (605, 565)])]),
        N("In this problem we decide true or false: 403 − 20 = 383.", "403 has 0 tens, so taking 2 tens crosses 400: 393, 383. True.",
          ["1. Count back 2 tens: 393, 383.", "2. Compare with 383.", "3. Circle True."], "Frame: “It is true because ___.”", "10s track from 383 to 403.",
          "Circling False (thinks 403 − 20 = 401). Response: “20 is 2 tens.”", tell="“Work it out first. Then decide.”", tools=[NL(403, 383, [(403, 393), (393, 383)])]),
        N("In this problem we find the missing digit: 5?2 − 60 = 462.", "Work back: 462 + 60 = 522, so the missing digit is 2.",
          ["1. Add back: 462 + 40 = 502.", "2. 502 + 20 = 522.", "3. Circle 2."], "Frame: “462 + 60 = ___.”", "Try each digit with a 10s track.",
          "Circling 0. Response: “Check: 502 − 60. Is it 462?”", tell="“Use the inverse: add 60 to 462.”", tools=[NL(522, 462, [(522, 500), (500, 462)])],
          reveals="Uses the inverse to reason about place value."),
        N("In this problem we explain why 520 − 70 crosses a hundred.", "520 has only 2 tens. Taking 7 tens means we go past 500 into the 400s.",
          ["1. 520 has 2 tens.", "2. We take 7 tens.", "3. 7 is more than 2, so we pass 500."], "Frame: “It crosses because ___ has ___ tens.”",
          "Build 520 with base 10: 2 rods are not enough.", "Writing the answer only. Response: “Tell me why, with the tens.”",
          tell="“Use the word tens.”", tools=[PV(520), NL(520, 450, [(520, 500), (500, 450)])], reveals="Explains crossing a hundred."),
        N("In this problem we solve a 2-step word problem about pens.", "Two subtractions: 325 − 40 = 285, then 285 − 50 = 235.",
          ["1. Sells 40: 325 − 40 = 285.", "2. Sells 50: 285 − 50 = 235.", "3. Write 235 pens."], "Pre-teach “sells” and “left”. Frame: “After Sunday there are ___.”",
          "Draw two jumps on the grid.", "Doing only one step. Response: “What happens on Monday?”",
          tell="“2 steps. Use the grid for both.”", tools=[NL(325, 235, [(325, 285), (285, 235)])], reveals="Solves a 2-step problem."),
    ],
    "exit": [
        N("In this problem we work out 436 − 70.", "Jump in tens: 436 − 30 = 406, 406 − 40 = 366. The ones stay 6.",
          ["− 30 to 406.", "− 40 to 366."], "Read the prompt aloud once.", "Number line only. This is the check.",
          "Writing 400 as the first jump. Note who takes the ones.", tools=[NL(436, 366, [(436, 406), (406, 366)])], reveals="Two jumps in tens."),
        N("In this problem we find 260 − 90 and say which digits changed.", "260 − 60 = 200, 200 − 30 = 170. The tens and the hundreds changed.",
          ["260 − 90 = 170.", "Circle the tens and the hundreds."], "Frame: “The ___ changed.”", "Accept a number line drawing.",
          "Circling only the tens. Note it: reteach crossing a hundred.", tools=[NL(260, 170, [(260, 200), (200, 170)])], reveals="Knows the hundreds digit changes."),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _bk(a, sub, extra=None):
    """support card: a − sub (tens) jumping back to the hundred (or the multiple of 10 above it when there are ones)."""
    o = a % 10
    h = (a // 100) * 100 + o            # the stop just after crossing: e.g. 247 -> 207, 430 -> 400
    first, rest = a - h, sub - (a - h)
    end = a - sub
    t = a // 10 % 10
    return _S([f"Build {a}: {a // 100} flats, {t} rods, {o} cubes." if o else f"Build {a}: {a // 100} flats, {t} rods.",
               f"Take away {first // 10} rods: {h}.", f"Swap 1 flat for 10 rods. Take away {rest // 10} more rods: {end}."],
              [f"Draw an empty line with {end}, {h} and {a}.", f"Jump back −{first} to {h}, then −{rest} to {end}."],
              f"“{sub} is {first} and {rest}. The first jump stops at {h}.”" + (f" “The ones stay {o}.”" if o else ""),
              [NL(a, end, [(a, h), (h, end)]), PV(a), PW(sub, [first, rest])], extra)


L["warm4_guides"] = [
    _G(intro="In this box we take 8 from 15.", steps=["Take 5 to get to 10.", "Take 3 more: 7.", "Write 7."],
       point="8 is 5 and 3: taking 5 first stops at 10, then 3 more is easy.", ell="Frame: “15 − 8 = ___.”", tier2="2 ten frames with 15 counters.",
       watch="Writing 13 or 23. Response: “Take away 8: count back.”", tools=[{"k": "tenframe", "count": 10, "count2": 5}],
       support=_S(["Put 15 counters on 2 ten frames.", "Take the 5 from the second frame.", "Take 3 from the first: 7 left."], ["Draw a line 7 to 15.", "Jump −5 to 10, then −3 to 7."],
                  "“Back to 10 first.”", [{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "step": 1, "jumps": [[15, 10, "−5"], [10, 7, "−3"]]}])),
    _G(intro="In this box we add 5 tens to 38.", steps=["50 is 5 tens.", "38, 48, 58, 68, 78, 88.", "Write 88."],
       point="Adding tens changes the tens digit only; the 8 ones stay.", ell="Frame: “38 + 50 = ___.”", tier2="3 rods and 8 cubes; add 5 rods.",
       watch="Writing 43 (adds 5 ones). Response: “50 is 5 tens.”", tools=[{"k": "bundles", "tens": 3, "ones": 8}],
       support=_S(["Show 38: 3 rods, 8 cubes.", "Add 5 rods: 8 rods, 8 cubes.", "Read 88."], ["Draw a line 38 to 88.", "Jump +50 (or 5 jumps of 10)."], "“The ones stay 8.”",
                  [{"k": "bundles", "tens": 3, "ones": 8}, {"k": "numberline", "from": 30, "to": 90, "step": 10, "jumps": [[38, 88, "+50"]]}])),
    _G(intro="In this box we count the money.", steps=["50 and 25 is 75.", "75 and 10 is 85.", "85 and 5 is 90."],
       point="Start with the biggest coin and count on.", ell="Frame: “There are ___ dirhams.”", tier2="Coin circles.",
       watch="Writing 4. Response: “Count the dirhams.”", tools=[{"k": "coins", "coins": [50, 25, 10, 5]}],
       support=_S(["Lay the 4 coins, biggest first.", "Count on: 50, 75, 85, 90."], ["Draw a line 50 to 90.", "Jump +25, +10, +5."], "“Count the dirhams on each coin.”",
                  [{"k": "coins", "coins": [50, 25, 10, 5]}])),
    _G(intro="In this box we count back in 10s.", steps=["Read 90, 80, 70.", "Take 1 ten.", "Write 60."],
       point="Counting back in 10s takes 1 ten each time, so the tens digit goes down by 1.", ell="Frame: “10 less than 70 is ___.”", tier2="Rods to take one at a time.",
       watch="Writing 69. Response: “10 less, not 1 less.”", tools=[{"k": "numbertrack", "from": 90, "to": 60}],
       support=_S(["Lay 9 rods.", "Take 1 rod at a time: 80, 70, 60."], ["Draw a line 60 to 90.", "Jump back 10 each time."], "“1 less rod is 10 less.”",
                  [{"k": "bundles", "tens": 9, "ones": 0}, {"k": "numbertrack", "from": 90, "to": 60}])),
]

_add_support(L, {
    "prereq": [_S(["Build 320 with 3 flats and 2 rods.", "Take 1 rod: 310. Take 1 rod: 300.", "Swap a flat for 10 rods. Take 1: 290."], ["Draw a line 280 to 330.", "Jump back 10 each time."],
                  "“10 less than 300 is 290.”", [{"k": "numbertrack", "from": 330, "to": 280}, PV(320)]),
               _S(["Lay 10 rods: 100.", "Take 4 rods away.", "Count the rest: 6 rods, 60."], ["Draw a bar of 100 split into 40 and ?.", "4 and 6 make 10, so 40 and 60 make 100."],
                  "“4 tens and 6 tens make 10 tens.”", [NL(0, 100, [(100, 60)]), PW(100, [40, "?"])]),
               _S(["Lay 8 rods: 80.", "Move 3 rods away: 30.", "Count the rest: 50."], ["Draw a part-whole: 80, 30 and ?."], "“80 is 30 and 50.”", [PW(80, [30, "?"])])],
    "ido": [_S(["Build 330: 3 flats, 3 rods.", "Take 3 rods: 300.", "Swap a flat for 10 rods. Take 3 more: 270."], ["Point to each box on the track as you count back 6 tens."],
               "“We passed 300, so the hundreds digit changed.”", [{"k": "numbertrack", "from": 330, "to": 270}, PV(330)]),
            _bk(430, 80)],
    "wedo": [_bk(247, 70),
             _S(["Build each first number with rods.", "Are there enough rods to take away? If not, it crosses."], ["Write the tens digit and the tens to take.", "Ring the ones where we take more tens."],
                "“420 has 2 tens. We take 5 tens: we pass 400.”", [PV(420), PV(610)]),
             _S(["Build 530.", "Take rods away until 470 is left: 3 rods to 500, swap, 3 more.", "Count the rods taken: 6 tens, 60."], ["Count the jumps back: −30 and −30."],
                "“3 tens and 3 tens is 6 tens.”", [NL(530, 470, [(530, 500), (500, 470)])]),
             _bk(728, 50, "Nijah took 5 cubes. Take 5 rods instead.")],
    "youdo": [_S(["Build 520. Take a rod: 510. Take a rod: 500.", "Swap a flat for 10 rods. Take a rod: 490."], ["Draw a line 480 to 520. Jump back 10."], "“10 less than 500 is 490.”",
                 [{"k": "numbertrack", "from": 520, "to": 480}]),
              _bk(340, 60), _bk(210, 30), _bk(615, 50), _S(["Build 403: 4 flats, 0 rods, 3 cubes.", "No rods: swap 1 flat for 10 rods.", "Take 2 rods: 3 flats, 8 rods, 3 cubes, 383."],
                 ["Draw a line 383 to 403.", "Jump back 10 twice: 393, 383."], "“403 has 0 tens, so we cross 400 at once. The ones stay 3.”",
                 [NL(403, 383, [(403, 393), (393, 383)]), PV(403)]), _bk(522, 60, "Work back: 462 + 60 = 522, so the digit is 2."),
              _bk(520, 70, "520 has only 2 rods: we must swap a flat, so we cross 500."),
              _S(["Build 325 with base 10.", "Take 4 rods: 285 (swap a flat).", "Take 5 rods: 235."], ["Draw 2 jumps back on the grid: −40, then −50."],
                 "“Sunday, then Monday: 2 take aways.”", [NL(325, 235, [(325, 285), (285, 235)])])],
    "exit": [_bk(436, 70), _bk(260, 90)],
})

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks first (break a flat into 10 rods), then the place value chart, then jumps back to the hundred.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "step": 1, "jumps": [[15, 10, "−5"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 15, "parts": [8, "?"], "answer": 7}],
        [{"k": "bundles", "tens": 3, "ones": 8}, {"k": "numberline", "from": 30, "to": 90, "step": 10, "jumps": [[38, 88, "+50"]]}, {"k": "base10", "a": 38, "b": 50, "op": "+"}],
        [{"k": "coins", "coins": [50, 25, 10, 5]}, {"k": "numberline", "from": 50, "to": 90, "step": 5, "labels": [50, 75, 85, 90], "jumps": [[50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"]]}],
        [{"k": "numbertrack", "from": 90, "to": 60}, {"k": "bundles", "tens": 9, "ones": 0}, {"k": "numberline", "from": 60, "to": 90, "step": 1, "labels": "all"}],
    ],
    "prereq": [
        [{"k": "base10", "a": 320, "op": "show"}, {"k": "pvchart", "digits": 320, "show": "hidden"}, {"k": "numberline", "from": 280, "to": 330, "step": 1, "labels": "all"}],
        [{"k": "base10", "a": 100, "b": 40, "op": "-"}, {"k": "pvchart", "digits": 100}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 60, 100], "jumps": [[100, 60, "−40"]]}],
        [{"k": "partwhole", "whole": 80, "parts": [30, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 80, "parts": [30, "?"]}],
    ],
    "ido": [
        [{"k": "base10", "a": 330, "op": "show"}, {"k": "pvchart", "digits": 330, "show": "hidden"}, {"k": "numberline", "from": 270, "to": 330, "step": 1, "labels": "all"}],
        [{"k": "numberline", "from": 350, "to": 430, "step": 10, "labels": [350, 400, 430], "jumps": [[430, 400, "−30"], [400, 350, "−50"]]}, {"k": "base10", "a": 430, "b": 80, "op": "-"}, {"k": "pvchart", "digits": 430, "show": "hidden"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 177, "to": 247, "step": 10, "labels": [177, 207, 247], "jumps": [[247, 207, "−40"], [207, 177, "−30"]]}, {"k": "base10", "a": 247, "b": 70, "op": "-"}, {"k": "pvchart", "digits": 247, "show": "hidden"}],
        [{"k": "base10", "a": 420, "op": "show"}, {"k": "pvchart", "digits": 420, "show": "hidden"}],
        [{"k": "base10", "a": 530, "b": 60, "op": "-"}, {"k": "pvchart", "digits": 530}, {"k": "numberline", "from": 470, "to": 530, "step": 10, "labels": [470, 500, 530], "jumps": [[530, 500, "−30"], [500, 470, "−30"]]}],
        [{"k": "base10", "a": 728, "b": 50, "op": "-"}, {"k": "pvchart", "digits": 728, "show": "hidden"}, {"k": "numberline", "from": 678, "to": 728, "step": 10, "labels": [678, 708, 728], "jumps": [[728, 708, "−20"], [708, 678, "−30"]]}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 480, "to": 520, "step": 1, "labels": "all"}, {"k": "numbertrack", "from": 480, "to": 520}],
        [{"k": "numberline", "from": 280, "to": 340, "step": 10, "labels": [280, 300, 340], "jumps": [[340, 300, "−40"], [300, 280, "−20"]]}, {"k": "base10", "a": 340, "b": 60, "op": "-"}, {"k": "pvchart", "digits": 340, "show": "hidden"}],
        [{"k": "base10", "a": 210, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 210, "show": "hidden"}, {"k": "numberline", "from": 180, "to": 210, "step": 10, "labels": [180, 200, 210], "jumps": [[210, 200, "−10"], [200, 180, "−20"]]}],
        [{"k": "numberline", "from": 565, "to": 615, "step": 10, "labels": [565, 605, 615], "jumps": [[615, 605, "−10"], [605, 565, "−40"]]}, {"k": "base10", "a": 615, "b": 50, "op": "-"}, {"k": "pvchart", "digits": 615, "show": "hidden"}],
        [{"k": "base10", "a": 403, "b": 20, "op": "-"}, {"k": "pvchart", "digits": 403, "show": "hidden"}, {"k": "numberline", "from": 383, "to": 403, "step": 10, "labels": [383, 393, 403], "jumps": [[403, 393, "−10"], [393, 383, "−10"]]}],
        [{"k": "base10", "a": 522, "b": 60, "op": "-"}, {"k": "pvchart", "digits": 522, "show": "hidden"}, {"k": "numberline", "from": 462, "to": 522, "step": 10, "labels": [462, 500, 522], "jumps": [[522, 500, "−22"], [500, 462, "−38"]]}],
        [{"k": "base10", "a": 520, "b": 70, "op": "-"}, {"k": "pvchart", "digits": 520, "show": "hidden"}, {"k": "numberline", "from": 450, "to": 520, "step": 10, "labels": [450, 500, 520], "jumps": [[520, 500, "−20"], [500, 450, "−50"]]}],
        [{"k": "base10", "a": 325, "b": 90, "op": "-"}, {"k": "pvchart", "digits": 325}, {"k": "numberline", "from": 235, "to": 325, "step": 10, "labels": [235, 285, 325], "jumps": [[325, 285, "−40"], [285, 235, "−50"]]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 366, "to": 436, "step": 10, "labels": [366, 406, 436], "jumps": [[436, 406, "−30"], [406, 366, "−40"]]}, {"k": "base10", "a": 436, "b": 70, "op": "-"}, {"k": "pvchart", "digits": 436, "show": "hidden"}],
        [{"k": "base10", "a": 260, "b": 90, "op": "-"}, {"k": "pvchart", "digits": 260, "show": "hidden"}, {"k": "numberline", "from": 170, "to": 260, "step": 10, "labels": [170, 200, 260], "jumps": [[260, 200, "−60"], [200, 170, "−30"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "step": 1, "jumps": [[15, 10, "−5"], [10, 7, "−3"]]}),
        ([{"k": "base10", "a": 38, "b": 50, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 8}], {"k": "numberline", "from": 30, "to": 90, "step": 10, "jumps": [[38, 88, "+50"]]}),
        ({"k": "coins", "coins": [50, 25, 10, 5]}, {"k": "numberline", "from": 50, "to": 90, "step": 5, "labels": [50, 75, 85, 90], "jumps": [[50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"]]}),
        ([{"k": "base10", "a": 90, "op": "show"}, {"k": "bundles", "tens": 9, "ones": 0}], {"k": "numberline", "from": 60, "to": 90, "step": 1, "labels": "all"}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 320, "op": "show"}, {"k": "pvchart", "digits": 320}], {"k": "numberline", "from": 280, "to": 330, "step": 1, "labels": "all"}),
        ([{"k": "base10", "a": 100, "b": 40, "op": "-"}, {"k": "pvchart", "digits": 100}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 60, 100], "jumps": [[100, 60, "−40"]]}),
        ({"k": "partwhole", "whole": 80, "parts": [30, "?"]}, {"k": "partwhole", "whole": 80, "parts": [30, "?"]}),
    ],
    "ido": [
        ([{"k": "base10", "a": 330, "op": "show"}, {"k": "pvchart", "digits": 330}], {"k": "numbertrack", "from": 270, "to": 330}),
        ([{"k": "base10", "a": 430, "b": 80, "op": "-"}, {"k": "pvchart", "digits": 430}], {"k": "numberline", "from": 350, "to": 430, "step": 10, "labels": [350, 400, 430], "jumps": [[430, 400, "−30"], [400, 350, "−50"]]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 247, "b": 70, "op": "-"}, {"k": "pvchart", "digits": 247}], {"k": "numberline", "from": 177, "to": 247, "step": 10, "labels": [177, 207, 247], "jumps": [[247, 207, "−40"], [207, 177, "−30"]]}),
        ([{"k": "base10", "a": 420, "op": "show"}, {"k": "pvchart", "digits": 420}], {"k": "pvchart", "digits": 420, "show": "hidden"}),
        ([{"k": "base10", "a": 530, "b": 60, "op": "-"}, {"k": "pvchart", "digits": 530}], {"k": "numberline", "from": 470, "to": 530, "step": 10, "labels": [470, 500, 530], "jumps": [[530, 500, "−30"], [500, 470, "−30"]]}),
        ([{"k": "base10", "a": 728, "b": 50, "op": "-"}, {"k": "pvchart", "digits": 728}], {"k": "numberline", "from": 678, "to": 728, "step": 10, "labels": [678, 708, 728], "jumps": [[728, 708, "−20"], [708, 678, "−30"]]}),
    ],
    "youdo": [
        ({"k": "numbertrack", "from": 520, "to": 480}, {"k": "numberline", "from": 480, "to": 520, "step": 1, "labels": "all"}),
        ([{"k": "base10", "a": 340, "b": 60, "op": "-"}, {"k": "pvchart", "digits": 340}], {"k": "numberline", "from": 280, "to": 340, "step": 10, "labels": [280, 300, 340], "jumps": [[340, 300, "−40"], [300, 280, "−20"]]}),
        ([{"k": "base10", "a": 210, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 210}], {"k": "numberline", "from": 180, "to": 210, "step": 10, "labels": [180, 200, 210], "jumps": [[210, 200, "−10"], [200, 180, "−20"]]}),
        ([{"k": "base10", "a": 615, "b": 50, "op": "-"}, {"k": "pvchart", "digits": 615}], {"k": "numberline", "from": 565, "to": 615, "step": 10, "labels": [565, 605, 615], "jumps": [[615, 605, "−10"], [605, 565, "−40"]]}),
        ([{"k": "base10", "a": 403, "b": 20, "op": "-"}, {"k": "pvchart", "digits": 403}], {"k": "numberline", "from": 383, "to": 403, "step": 10, "labels": [383, 393, 403], "jumps": [[403, 393, "−10"], [393, 383, "−10"]]}),
        ([{"k": "base10", "a": 522, "b": 60, "op": "-"}, {"k": "pvchart", "digits": 522}], {"k": "numberline", "from": 462, "to": 522, "step": 10, "labels": [462, 500, 522], "jumps": [[522, 500, "−22"], [500, 462, "−38"]]}),
        ([{"k": "base10", "a": 520, "b": 70, "op": "-"}, {"k": "pvchart", "digits": 520}], {"k": "numberline", "from": 450, "to": 520, "step": 10, "labels": [450, 500, 520], "jumps": [[520, 500, "−20"], [500, 450, "−50"]]}),
        ([{"k": "base10", "a": 325, "b": 90, "op": "-"}, {"k": "pvchart", "digits": 325}], {"k": "numberline", "from": 235, "to": 325, "step": 10, "labels": [235, 285, 325], "jumps": [[325, 285, "−40"], [285, 235, "−50"]]}),
    ],
    "exit": [
        ([{"k": "base10", "a": 436, "b": 70, "op": "-"}, {"k": "pvchart", "digits": 436}], {"k": "numberline", "from": 366, "to": 436, "step": 10, "labels": [366, 406, 436], "jumps": [[436, 406, "−30"], [406, 366, "−40"]]}),
        ([{"k": "base10", "a": 260, "b": 90, "op": "-"}, {"k": "pvchart", "digits": 260}], {"k": "numberline", "from": 170, "to": 260, "step": 10, "labels": [170, 200, 260], "jumps": [[260, 200, "−60"], [200, 170, "−30"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 8 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 38 + 50 with your number cards.', choices=[87, 88, 89], answer=88, correct_when='Shows 88 (the number cards): 88', tool={'k': 'bundles', 'tens': 3, 'ones': 8}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['80 dirhams', '90 dirhams', '100 dirhams'], answer='90 dirhams', correct_when='Points to or taps 90 dirhams: 90 dirhams', tool={'k': 'coins', 'coins': [50, 25, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'numbertrack', 'from': 90, 'to': 60}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [299, 300, 301], 'answer': 300, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [289, 290, 291], 'answer': 290, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 300, 290', tool={'k': 'base10', 'a': 320, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 40 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'base10', 'a': 100, 'b': 40, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'partwhole', 'whole': 80, 'parts': [30, '?']}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 330 − 60 with your number cards.', choices=[260, 270, 280], answer=270, correct_when='Shows 270 (number cards, arrow cards or base ten): 270', tool={'k': 'base10', 'a': 330, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 430 − 80 with your number cards.', choices=[340, 350, 360], answer=350, correct_when='Shows 350 (number cards, arrow cards or base ten): 80 = 30 + 50 · 430 − 30 = 400 · 400 − 50 = 350', tool={'k': 'numberline', 'from': 350, 'to': 430, 'step': 10, 'labels': [350, 400, 430], 'jumps': [[430, 400, '−30'], [400, 350, '−50']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 247 − 70 with your number cards.', choices=[176, 177, 178], answer=177, correct_when='Shows 177 (number cards, arrow cards or base ten): −40 to 207 · −30 to 177 · 177', tool={'k': 'numberline', 'from': 177, 'to': 247, 'step': 10, 'labels': [177, 207, 247], 'jumps': [[247, 207, '−40'], [207, 177, '−30']]}),
        dict(mode='point', prompt='Point to all that cross a hundred.', correct_when='Points to 420 − 50 and 610 − 20', tool={'k': 'base10', 'a': 420, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'base10', 'a': 530, 'b': 60, 'op': '-'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Nijah right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Nijah took away 5 ones. 728 − 50 = 678', tool={'k': 'base10', 'a': 728, 'b': 50, 'op': '-'}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[489, 490, 491], answer=490, correct_when='Points to or taps 490: 490', tool={'k': 'numberline', 'from': 480, 'to': 520, 'step': 1, 'labels': 'all'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[270, 280, 290], answer=280, correct_when='Points to or taps 280: −40 to 300 · −20 to 280 · 280', tool={'k': 'numberline', 'from': 280, 'to': 340, 'step': 10, 'labels': [280, 300, 340], 'jumps': [[340, 300, '−40'], [300, 280, '−20']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 210 − 30 with your number cards.', choices=[170, 180, 190], answer=180, correct_when='Shows 180 (number cards, arrow cards or base ten): 180', tool={'k': 'base10', 'a': 210, 'b': 30, 'op': '-'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[564, 565, 566], answer=565, correct_when='Points to or taps 565: −10 to 605 · −40 to 565 · 565', tool={'k': 'numberline', 'from': 565, 'to': 615, 'step': 10, 'labels': [565, 605, 615], 'jumps': [[615, 605, '−10'], [605, 565, '−40']]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: 403 − 20 = 383', tool={'k': 'base10', 'a': 403, 'b': 20, 'op': '-'}),
        dict(mode='say', prompt='Tell me the missing digit.', frame='The missing digit is ___.', correct_when='Says them (or holds up the digit cards): 2 (522 − 60 = 462)', tool={'k': 'base10', 'a': 522, 'b': 60, 'op': '-'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 520 has only 2 tens. We take away 7 tens, so we go past 500 (520 − 70 = 450).', tool={'k': 'base10', 'a': 520, 'b': 70, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show how many pens with your number cards.', choices=[234, 235, 236], answer=235, correct_when='Shows 235 pens after the steps: 325 − 40 = 285 · 285 − 50 = 235 pens', tool={'k': 'base10', 'a': 325, 'b': 90, 'op': '-'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 436 − 70 with your number cards.', choices=[365, 366, 367], answer=366, correct_when='Shows 366 (number cards, arrow cards or base ten): −30 to 406 · −40 to 366 · 366', tool={'k': 'numberline', 'from': 366, 'to': 436, 'step': 10, 'labels': [366, 406, 436], 'jumps': [[436, 406, '−30'], [406, 366, '−40']]}),
        dict(mode='point', prompt='Point to the digits that changed.', correct_when='Points to 170 · the tens and the hundreds', tool={'k': 'base10', 'a': 260, 'b': 90, 'op': '-'}),
    ],
})
