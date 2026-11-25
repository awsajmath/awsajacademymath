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
        dict(q=big("600, 700, {B}") + wq("Count in 100s."), a="800", slide="Count in 100s: 600, 700, ___."),
        dict(q=big("700, {B}, 800") + wq("Find halfway."), a="750", slide="Find halfway: 700, ___, 800."),
    ],
    intro=dict(
        vocab=[("round to the nearest", "find the closest multiple of 10, 100 or 1,000"), ("multiple", "a number in the count: 10, 20, 30 or 100, 200, 300"),
               ("halfway", "exactly in the middle of 2 multiples")],
        svg=rline(700, 800, 728),
        rule="Find the 2 multiples. Find the halfway point. Which multiple is closer? Halfway goes to the next multiple.",
        stem="___ is between ___ and ___. It is closer to ___, so it rounds to ___.",
    ),
    ido=[
        dict(prompt="Round 62 to the nearest 10. Then to the nearest 100.", svg=rline(60, 70, 62, step=1), a="60; 100",
             notes="62 is between 60 and 70. Halfway is 65. 62 is closer to 60. Between 0 and 100, halfway 50: 62 is closer to 100."),
        dict(prompt="Round 2,755 to the nearest 10, 100 and 1,000.", svg=rline(2000, 3000, 2755, step=100), a="2,760; 2,800; 3,000",
             notes="Nearest 10: 2,750 and 2,760, halfway 2,755: exactly halfway, so the next, 2,760. Nearest 100: 2,700 and 2,800, halfway 2,750: 2,800. Nearest 1,000: halfway 2,500: 3,000."),
        dict(prompt="Round 3,500 to the nearest 1,000. It is exactly halfway.", svg=rline(3000, 4000, 3500, step=100), a="4,000",
             notes="3,500 is exactly halfway between 3,000 and 4,000. Halfway goes to the next multiple: 4,000."),
    ],
    wedo=[
        dict(prompt="Round 6,143 to the nearest 100.", svg=rline(6100, 6200, 6143, step=10), work=big("{B}"), a="6,100"),
        dict(prompt="Circle all the numbers that round to 650 (nearest 10).", work=pick("653", "655", "645", "545", "648", "641"),
             a="653, 645, 648"),
        dict(prompt="Tiny says 4,725 rounds to 5,025 (nearest 1,000). Circle True or False. Explain.", work=TF + fr("4,725 rounds to {B}"),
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
        dict(stars=2, prompt="36,482 people come to a match. Round to the nearest 1,000.", work=fr("about {B} people"), a="about 36,000 people"),
        dict(stars=3, prompt="Dexter says 37 rounds to 0 (nearest 100). Circle True or False. Explain.", work=TF + fr("37 is closer to {B}"),
             a="True. 37 is between 0 and 100 and closer to 0 (halfway is 50)."),
        dict(stars=3, prompt="A number rounds to 370 (nearest 10). Find the smallest and the greatest whole number it can be.",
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
    wedo_watch=["<b>Agrees with Tiny:</b> “Is 5,025 a multiple of 1,000? Count in 1,000s.”",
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
        N("In this problem we test Tiny.", "A multiple of 1,000 ends in 000. 4,725 is between 4,000 and 5,000, past 4,500: 5,000.",
          ["Is 5,025 a multiple of 1,000? No.", "4,000 or 5,000.", "5,000."], "Frame: “Tiny is wrong because ___.”",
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
        N("In this problem we test Dexter.", "37 is between 0 and 100. Halfway 50. 37 is closer to 0, so Dexter is right.", ["0 and 100.", "Halfway 50.", "Circle True."],
          "Frame: “37 is closer to ___ than ___.”", "Number line 0 to 100.", "Circling False. Response: “Can a number round to 0? Look at the line.”",
          tell="“0 is a multiple of 100 too.”", tools=[NLT(0, 100, 10, 37)]),
        N("In this problem we find the smallest and greatest.", "Numbers from 365 to 374 round to 370. Smallest 365 (halfway goes up). Greatest 374.",
          ["365 is halfway: it rounds to 370.", "375 rounds to 380.", "So 365 to 374."], "Frame: “It can be ___ to ___.”",
          "Number line 360 to 380.", "Writing 375. Response: “375 is halfway to 380.”", tell="“Test the halfway numbers.”",
          tools=[NLT(360, 380, 1, 370)], reveals="Reasons about the edges of rounding."),
    ],
    "exit": [
        N("In this problem we round 1 number 3 ways.", "4,368: 4,370; 4,400; 4,000.", ["Nearest 10, 100, 1,000."], "Read the question aloud.",
          "Read aloud; no prompting.", "Same digit changed each time. Note it.", reveals="Rounds to each place."),
        N("In this problem we round from halfway.", "8,500 is exactly halfway: 9,000.", ["Circle c)."], "Read the choices aloud.", "Read aloud.",
          "Circling 8,000. Note it.", reveals="Knows the halfway rule."),
    ],
})
