"""Grade 1 · Bonds to 10.
Sources: WRM Y2 Autumn Block 2 (Addition and subtraction) Step 1 teaching slides and its Guide D teaching guide
(Curriculum Hub). Grade 1 support-block lesson. Pictures are our own: ten frames filled with red and yellow counters,
an empty ten frame to draw in, bond cards, and column (vertical) sums for the CCSS test format (OA test Q8: within-20
facts in column form). Year build yb23 (24 Nov)."""
import svg
from defs._yb23 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, calc, nc, W,
                        tf2, tf_row, cards, cols, rect_parts, F, INK)
from defs._yb01 import nl100


def tfw(a, b=0, cell=56):
    """a ten frame students draw counters into."""
    return W(tf2(a, b, cell=cell))


def five(n, cell=40):
    """a five frame with n red counters."""
    out = ""
    for i in range(5):
        x = 4 + i * cell
        out += f'<rect x="{x}" y="4" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        if i < n:
            out += f'<circle cx="{x+cell/2}" cy="{4+cell/2}" r="{cell*0.37}" fill="#d62828" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    return svg._svg(8 + 5 * cell, 8 + cell, out)


def tfl(text):
    """an equation with True / False to circle."""
    return fr(f'{text} &nbsp; ' + pick("True", "False"))


WARM4 = [
    calc("6 + 3 =", "9", "Addition", "fluency"),
    Wm(wq("Write the fraction that is shaded.", rect_parts([1, 1], shaded=(0,), w=200, h=90), "{B}"), "1 half", "Write the fraction that is shaded.", "Fractions", "last week"),
    Wm(big("4 tens and 3 ones = {B}"), "43", "4 tens and 3 ones = ___", "Place value", "last month"),
    Wm(wq("Write the number the arrow is on.", nl100(70), "{B}"), "70", "Write the number the arrow is on.", "Number line", "last term"),
]

L = dict(
    id="G1_Bonds_to_10", warm_h=30, check_h=46,
    tools=["tenframe", "partwhole", "counters", "column"],
    grade="Grade 1",
    title="Bonds to 10",
    ican="I can find two numbers that make 10.",
    ccss="1.OA.C.6, K.OA.A.4",
    wrm="WRM Year 2 · Autumn Block 2 · Step 1",
    prereq=[
        dict(q=wq("Find how many more make 5.", five(3, cell=56), "{B}"), a="2", slide="3 counters. Find how many more make 5."),
        dict(q=wq("Count the counters.", tf2(4, 2, cell=46), "{B}"), a="6", slide="4 red and 2 yellow. Count the counters."),
        dict(q=wq("Write the number.", tf_row(tf2(10, cell=34), tf2(2, cell=34), gap=20), "{B}"), a="12", slide="1 full ten frame and 2. Write the number."),
    ],
    intro=dict(
        vocab=[("number bond", "2 parts that make a whole"), ("make 10", "add up to 10"), ("altogether", "all of them together")],
        svg=tf2(7, 3, cell=56),
        rule="Fill a ten frame with 2 colors. Count each color. The 2 parts make 10: 7 + 3 = 10.",
        stem="I need to add ___ to ___ to make 10.",
    ),
    ido=[
        dict(prompt="Count the red. Count the yellow. Write the bond.", svg=tf2(7, 3),
             work=fr("{S} + {S} = {S}"), a="7 + 3 = 10",
             notes="7 red, 3 yellow. The frame is full: 10 altogether. 7 and 3 make 10."),
        dict(prompt="Find the bonds to 10. Start at 10 + 0.",
             work=frs("10 + 0 = 10", "9 + {S} = 10", "8 + {S} = 10", "7 + {S} = 10"), a="1, 2, 3 (then 6 + 4, 5 + 5 ...)",
             notes="Take 1 red away, add 1 yellow each time. One part goes down 1, the other goes up 1. The total stays 10."),
    ],
    wedo=[
        dict(prompt="Complete the number bonds.", work=frs("8 + {S} = 10", "{S} + 9 = 10", "10 = 5 + {S}"), a="2, 1, 5",
             notes="Think of the ten frame. 8 red, how many empty? 2. The = can be at the start: 10 = 5 + 5."),
        dict(prompt="Dalal writes 1 + 0 = 10. Find the missing number.", svg=tf2(1),
             work=fr("1 + {S} = 10"), a="9. 1 + 0 is 1, not 10.",
             notes="Dalal joined the digits 1 and 0 to read 10. Count the empty squares: 9."),
        dict(prompt="Khadija needs 8 more counters to make 10. Find how many counters Khadija has.", svg=tfw(0),
             work=fr("{S} + 8 = 10"), a="2",
             notes="Draw 8 counters. Count the empty squares: 2. Khadija has 2."),
        dict(prompt="Add or subtract. Write the answer under the line.", svg=cols((6, "+", 4), (10, "−", 3), gap=90),
             a="10, 7", notes="Line up the digits. 6 + 4: a bond to 10. 10 − 3: 3 and 7 make 10, so 7."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the number bond.", svg=tf2(6, 4), work=fr("6 + {S} = 10"), a="4"),
        dict(stars=1, prompt="Find how many more make 10.", svg=tf2(9), work=fr("9 + {S} = 10"), a="1"),
        dict(stars=1, prompt="Complete the number bonds.", work=frs("5 + {S} = 10", "3 + {S} = 10"), a="5, 7"),
        dict(stars=2, prompt="Draw counters to make 10. Complete.", svg=tfw(2), work=fr("2 + {S} = 10"), a="8"),
        dict(stars=2, prompt="Circle True or False.", work=tfl("4 + 6 = 10") + tfl("3 + 6 = 10") + tfl("10 = 2 + 8"), a="True, False, True"),
        dict(stars=2, prompt="Circle all the bonds to 10.", svg=cards(["3 + 7", "5 + 4", "8 + 2", "6 + 3", "1 + 9"], w=104, h=62, gap=14),
             a="3 + 7, 8 + 2 and 1 + 9"),
        dict(stars=3, prompt="Add or subtract. Write the answer under the line.", svg=cols((6, "+", 2), (7, "−", 4), (14, "−", 8), gap=70),
             a="8, 3, 6"),
        dict(stars=3, prompt="Ali has 10 dates. Ali eats some. 3 are left. Find how many Ali ate.", svg=tfw(3, cell=50),
             work=fr("{S} + 3 = 10"), a="7. 7 and 3 make 10."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the number bonds.", work=frs("3 + {S} = 10", "10 = {S} + 4"), a="7, 6"),
        dict(wide=True, prompt="Add or subtract. Write the answer under the line.", svg=cols((2, "+", 8), (10, "−", 6), gap=110), a="10, 4"),
    ],
)
L["student_intro"] = "In this lesson we will find number bonds to 10. A number bond is 2 parts that make 10."
finish_warm(L, WARM4, "Count on from 6 with fingers; fold a paper strip in 2; build 4 rods and 3 cubes; count in 10s along the line.")

# ---------- Guide D (Y2 Aut B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 1 · Bonds to 10"
L["guide_url"] = "https://drive.google.com/file/d/1GY6AHOOkfBcY8S0AOjjSXLIIvRYuEbiE/view"
L["guide"] = guide(
    one="Two numbers that add to make 10 are a bond to 10: “I need to add ___ to ___ to make 10.” Move from counting on a ten frame to knowing the bonds.",
    dnm="the 2 parts make the whole 10. When one part goes up by 1, the other goes down by 1. 1 + 0 is 1, not 10.",
    model="A ten frame with 2 colors of counters; the empty squares are the missing part.",
    avoid="Counting on from the smaller number every time. Leaving students counting forever: push toward recall.",
    strands=["addition (fluency)", "fractions (last week)", "place value (last month)", "number line (last term)"],
    checks=["3 and 2 make 5 (bonds to 5).", "4 and 2 make 6 on a ten frame.", "A full ten frame and 2 is 12."],
    gate="if bonds to 5 are not secure, fill a five frame with 2 colors first, then the ten frame.",
    vocab=[("number bond", "2 parts that make a whole"), ("make 10", "add up to 10"), ("altogether", "all of them together")],
    words=["“How many red? How many yellow? How many altogether?”", "“How many empty squares?”",
           "“I need to add ___ to ___ to make 10.”", "“Cover the frame. Just tell me the bond.”"],
    routine="Fill it, count the parts, say the bond, cover and recall.",
    route=["Fill a ten frame with 2 colors; count each part.", "Say the stem: “I need to add ___ to ___ to make 10.”",
           "Work in order from 10 + 0: one part down 1, the other up 1.", "Missing part: count the empty squares.",
           "Cover the frame: recall the bond. Write it in a row and in a column."],
    ido_watch=["<b>Counts on from the smaller number (3 + 7):</b> “Start at the bigger number, 7. Count on 3.”",
               "<b>Counts the start number as the first finger:</b> “Say 6, then count on: 7, 8, 9, 10.”"],
    talk="Partner A shows red counters on a ten frame. Partner B says the bond: “I need to add ___ to ___ to make 10.” Swap.",
    wedo_watch=["<b>Agrees 1 + 0 = 10:</b> “1 and 0 make 1. What makes 10 with 1?”",
                "<b>Column sums: writes 64:</b> “Add the numbers: 6 + 4. Write the total under the line.”"],
    stuck="Use a ten frame and 2 colors of counters; count the empty squares.",
    indep="Check every student's first ★ problem within 2 minutes. Keep ten frames and counters on the tables. Read each question aloud.",
    skip="Protect: fill the frame, count the parts, say the bond. Leave the ★★★ problems until bonds in a row are secure.",
    exits=["7 and 6: finds the missing part in any position.", "10 and 4: uses bonds in column form."],
    show="Show Dalal's “1 + 0 = 10”. “What mistake did Dalal make? What is the missing number?” (9.)",
    stems="“___ and ___ make 10.” “I need to add ___ to ___ to make 10.” “It is True because ___.”",
    support="Ten frames, red and yellow counters, and a 0 to 20 number line on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: number bond, make 10, altogether.",
                      point="A number bond is 2 parts that make a whole. On a full ten frame the red part and the yellow part always make 10.",
                      ell="Point to the red part, the yellow part, then sweep the whole frame: “altogether”. Students echo the stem.",
                      student="“I need to add 3 to 7 to make 10.” Rehearse: choral, partner, on your own.",
                      tier2="Fill a real ten frame with 2 colors of counters before any picture. Keep it on the desk.")

TF_ = lambda a, b=0: {"k": "tenframe", "count": a + b}
PW = lambda a, b: {"k": "partwhole", "whole": 10, "parts": [a, b]}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b, "mode": "manual"}
attach(L, {
    "prereq": [
        N("In this problem we find a bond to 5.", "3 and 2 make 5.", ["Show 3 fingers.", "How many more to 5? 2.", "Write 2."],
          "Frame: “3 and 2 make 5.”", "Use a five frame with 3 counters.", "Writing 8 (adding). Response: “What makes 5 with 3?”",
          stuck="Gate: if bonds to 5 are slow, practice with a five frame first.", tools=[{"k": "tenframe", "count": 3}]),
        N("In this problem we add 2 parts on a ten frame.", "4 red and 2 yellow make 6 altogether.", ["Count red: 4.", "Count on yellow: 5, 6.", "Write 6."],
          "Frame: “4 and 2 make 6.”", "Touch each counter.", "Counting from 1 again. Response: “Say 4, count on.”", tools=[TF_(4, 2)]),
        N("In this problem we read a full ten frame and 2.", "A full frame is 10. 10 and 2 is 12.", ["Full frame: 10.", "Count on: 11, 12.", "Write 12."],
          "Frame: “10 and 2 is 12.”", "Use 2 real ten frames.", "Writing 2 or 10. Response: “The full frame is 10. Count on.”",
          tools=[{"k": "tenframe", "count": 12, "frames": 2}]),
    ],
    "ido": [
        N("In this problem a ten frame has red and yellow counters.", "7 red and 3 yellow fill the frame: 7 and 3 make 10.",
          ["Count red: 7.", "Count yellow: 3.", "The frame is full: 10.", "Write 7 + 3 = 10."], "Frame: “7 and 3 make 10.”",
          "Build it with real counters.", "Writing 7 + 3 = 9 (miscount). Response: “Is the frame full? Then it is 10.”",
          say="“How many red? How many yellow? How many altogether?”", student="“7 and 3 make 10.”", tools=[TF_(7, 3), PW(7, 3)]),
        N("In this problem we find the bonds to 10 in order.", "One part goes down 1, the other goes up 1, so the total stays 10.",
          ["Start: 10 + 0.", "Swap 1 red for 1 yellow: 9 + 1.", "Again: 8 + 2, 7 + 3.", "Say the pattern."], "Frame: “9 and 1 make 10.”",
          "Swap counters on a real frame one at a time.", "Missing a bond. Response: “Go in order. What comes after 8 + 2?”",
          student="“One part goes down. The other goes up.”", tools=[TF_(9, 1)]),
    ],
    "wedo": [
        N("In this problem we complete 3 bonds.", "Each bond is a full ten frame. The = can be at the start or the end.",
          ["8: 2 empty squares, write 2.", "9: 1 more, write 1.", "10 = 5 + 5: write 5."], "Partner A says the bond, partner B writes.",
          "A ten frame for each bond.", "Writing 18 for 8 + __ = 10 (adding). Response: “8 and what make 10?”", tools=[TF_(8), TF_(9), TF_(5)]),
        N("In this problem Dalal writes 1 + 0 = 10.", "1 + 0 is 1. Dalal read the digits 1 and 0 as 10. 1 and 9 make 10.",
          ["1 counter on the frame.", "Count the empty squares: 9.", "Write 9."], "Frame: “Dalal is wrong because 1 + 0 = 1.”",
          "Put 1 counter on a frame; count the empty squares.", "Agreeing with Dalal. Response: “Show 1 + 0 with counters. How many?”", tools=[TF_(1)]),
        N("In this problem Khadija needs 8 more to make 10.", "8 is one part, 10 is the whole. The other part is 2.",
          ["Draw 8 counters.", "Count the empty squares: 2.", "Write 2."], "Frame: “Khadija has 2. 2 and 8 make 10.”",
          "Use real counters on the frame.", "Writing 18 (adding). Response: “Is 10 the whole or a part?”", tools=[TF_(0, 8), PW(2, 8)]),
        N("In this problem the sums are in columns.", "A column sum is the same bond, written up and down.",
          ["Read the top number, then the bottom.", "6 + 4 = 10: write 10 under the line.", "10 − 3: 3 and 7 make 10, so 7."],
          "Read aloud: “6 plus 4 equals 10.”", "Use a ten frame for each.", "Writing 64. Response: “Add them. What is 6 and 4?”",
          tools=[COL("+", 6, 4), COL("-", 10, 3)]),
    ],
    "youdo": [
        N("In this problem 6 red, 4 yellow.", "6 and 4 make 10.", ["Count red: 6.", "Count yellow: 4.", "Write 4."],
          "Frame: “6 and 4 make 10.”", "Real ten frame.", "Writing 10. Response: “The box is the missing part.”",
          tell="“The yellow counters are the missing part.”", tools=[TF_(6, 4)]),
        N("In this problem 9 squares are full.", "1 empty square: 9 and 1 make 10.", ["Count the empty squares: 1.", "Write 1."],
          "Frame: “9 and 1 make 10.”", "Point to the empty square.", "Writing 9. Response: “How many more make 10?”",
          tell="“Count the empty squares.”", tools=[TF_(9)]),
        N("In this problem we recall 2 bonds.", "5 and 5 make 10. 3 and 7 make 10.", ["Think of the ten frame.", "5: write 5.", "3: write 7."],
          "Frame: “3 and 7 make 10.”", "Ten frame and counters.", "Writing 8 for 3 + __ (counts on 5). Response: “Count on from 3 to 10.”",
          tell="“Think: how many empty squares?”", tools=[TF_(5), TF_(3)]),
        N("In this problem we draw counters to make 10.", "2 and 8 make 10.", ["Draw 8 counters in the empty squares.", "Count them: 8.", "Write 8."],
          "Frame: “2 and 8 make 10.”", "Use real counters first.", "Drawing too many. Response: “Fill only the empty squares.”",
          tell="“Fill every empty square, then count what you drew.”", tools=[TF_(2, 8)]),
        N("In this problem we check equations.", "An equation is True when both sides are the same. 3 + 6 is 9, not 10.",
          ["4 + 6 = 10: True.", "3 + 6 = 9: False.", "10 = 2 + 8: True."], "Frame: “It is False because 3 + 6 is 9.”",
          "Build each on a ten frame.", "Circling False for 10 = 2 + 8 (= first). Response: “Both sides are 10.”",
          tell="“Check both sides. The = can be first.”", tools=[TF_(4, 6), TF_(3, 6)]),
        N("In this problem we find all the bonds to 10.", "3 + 7, 8 + 2 and 1 + 9 make 10; 5 + 4 and 6 + 3 make 9.",
          ["Add each card.", "Is it 10?", "Circle 3 + 7, 8 + 2, 1 + 9."], "Frame: “___ and ___ make 10.”",
          "Check each card on a ten frame.", "Circling only one card. Response: “All means every card that makes 10.”",
          tell="“There is more than one. Check every card.”", tools=[TF_(5, 4)]),
        N("In this problem the sums are in columns.", "Column form is the same fact written up and down.",
          ["6 + 2 = 8.", "7 − 4 = 3.", "14 − 8 = 6: 8 + 6 = 14.", "Write each answer under the line."], "Read each one aloud.",
          "Use 2 ten frames for 14 − 8.", "Writing 62 for 6 + 2. Response: “Add the numbers.”",
          tell="“Look at the sign: + or −.”", reveals="Uses facts in the assessment's column format. Skip if overloaded.",
          tools=[COL("+", 6, 2), COL("-", 7, 4), COL("-", 14, 8)]),
        N("In this problem Ali eats some dates.", "10 is the whole; 3 are left; the part Ali ate is 7.",
          ["10 dates in all.", "3 are left: 3 counters on the frame.", "Count the empty squares: 7.", "Write 7."],
          "Pre-teach “dates” and “left”. Frame: “Ali ate 7.”", "Act it out with 10 counters.", "Writing 13 (adding). Response: “Is 10 the whole?”",
          tell="“10 is the whole. Find the missing part.”", reveals="Uses a bond in a story. Skip if overloaded.", tools=[PW(7, 3)]),
    ],
    "exit": [
        N("In this problem we complete 2 bonds.", "3 and 7 make 10. 6 and 4 make 10.", ["Write 7.", "Write 6."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 13 (adding). Note it for tomorrow.", reveals="7 and 6."),
        N("In this problem the sums are in columns.", "2 + 8 = 10. 10 − 6 = 4.", ["Add: 10.", "Subtract: 4."],
          "Read the question aloud.", "Read aloud.", "Writing 28. Note it.", reveals="10 and 4."),
    ],
})

from defs._yb24 import finish as _finish  # teacher wording: fractions in words, never a slash
_finish(L)


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): visual / concrete support card on every problem, exit tools, warm-up guides ----------
import re as _re  # noqa: E402
from lessons import _gd  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _b10(a):
    b = 10 - a
    return dict(concrete=[f"Put {a} red counters on a ten frame.", f"Fill the empty squares with yellow: {b}.", f"Say: “{a} and {b} make 10.”"],
                visual=[f"Draw a part-whole model: 10 on top, {a} and ? below.", f"Draw a ten frame: {a} dots, ring the {b} empty squares."],
                say=f"“{a} is one part. The empty squares are the other part: {b}.”",
                tools=[{"k": "tenframe", "count": a}, PW(a, b), {"k": "fingers", "n": a}])


_sup(L["prereq"][0], concrete=["Put 3 counters on a five frame.", "Count the empty squares: 2."], visual=["Draw 5 boxes with 3 dots.", "Ring the 2 empty boxes."],
     say="“3 and 2 make 5.”", tools=[{"k": "fingers", "n": 3}, {"k": "partwhole", "whole": 5, "parts": [3, "?"]}])
_sup(L["prereq"][1], concrete=["Put 4 red and 2 yellow counters on a ten frame.", "Say 4, count on: 5, 6."], visual=["Draw the frame: 4 dots and 2 dots.", "Count on from 4."],
     say="“4 and 2 make 6.”", tools=[TF_(4, 2), {"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 6, "+2"]]}])
_sup(L["prereq"][2], concrete=["Fill one ten frame: 10.", "Put 2 on the next frame. Count on: 11, 12."], visual=["Draw 1 ten stick and 2 dots.", "Write 1 ten and 2 ones: 12."],
     say="“A full frame is 10. 10 and 2 is 12.”", tools=[{"k": "tenframe", "count": 12, "frames": 2}, {"k": "bundles", "tens": 1, "ones": 2}])
_sup(L["ido"][0], **_b10(7))
_sup(L["ido"][1], concrete=["Fill a ten frame with 10 red counters.", "Swap 1 red for 1 yellow: 9 and 1.", "Swap again: 8 and 2, then 7 and 3."],
     visual=["Write the bonds in a list: 10 + 0, 9 + 1, 8 + 2, 7 + 3.", "Draw arrows: one side goes down 1, the other goes up 1."],
     say="“One part goes down 1. The other goes up 1. The whole stays 10.”", tools=[TF_(9, 1), TF_(8, 2), TF_(7, 3)])
_sup(L["wedo"][0], concrete=["Show 8 on a ten frame: 2 empty.", "Show 9: 1 empty.", "Show 5 and 5."], visual=["Draw a part-whole model for each.", "10 on top, the 2 parts below."],
     say="“The = can be first: 10 = 5 + 5 means 10 is the same as 5 and 5.”", tools=[TF_(8), TF_(9), PW(5, 5)])
_sup(L["wedo"][1], **_b10(1) | dict(say="“1 + 0 is 1. 1 and 9 make 10.”"))
_sup(L["wedo"][2], **_b10(8) | dict(say="“8 is one part. 10 is the whole. Khadija has 2.”"))
_sup(L["wedo"][3], concrete=["Put 6 and 4 counters on a ten frame: full, 10.", "Put 10 counters. Take away 3: 7 left."],
     visual=["Write each sum in a column: ones under ones.", "Draw the ten frame next to it."], say="“The column is the same bond, written up and down.”",
     tools=[COL("+", 6, 4), COL("-", 10, 3), TF_(6, 4)])
_sup(L["youdo"][0], **_b10(6))
_sup(L["youdo"][1], **_b10(9))
_sup(L["youdo"][2], concrete=["Show 5 on a ten frame: 5 empty.", "Show 3 on a ten frame: 7 empty."], visual=["Draw two part-whole models.", "10 and 5, ?; 10 and 3, ?."],
     say="“Count the empty squares for the other part.”", tools=[TF_(5), TF_(3), PW(3, 7)])
_sup(L["youdo"][3], **_b10(2))
_sup(L["youdo"][4], concrete=["Build 4 + 6 on a ten frame: full, True.", "Build 3 + 6: 1 empty square, 9. False.", "Build 2 + 8: full. 10 = 2 + 8 is True."],
     visual=["Work out each side.", "Same on both sides: True."], say="“True means both sides are the same.”", tools=[TF_(4, 6), TF_(3, 6), TF_(2, 8)])
_settools(L["youdo"][5], [TF_(3, 7), TF_(5, 4), TF_(8, 2), TF_(6, 3), TF_(1, 9)])
_sup(L["youdo"][5], concrete=["Build each card on a ten frame.", "Is the frame full? Circle it."], visual=["Write the total under each card.", "Circle the cards that show 10."],
     say="“A bond to 10 fills the frame.”", tools=[TF_(3, 7), TF_(5, 4), TF_(8, 2), TF_(6, 3), TF_(1, 9)])
_sup(L["youdo"][6], concrete=["6 + 2: put 6 and 2 counters: 8.", "7 − 4: put 7, take 4: 3.", "14 − 8: put 14 on 2 frames, take 8: 6."],
     visual=["Draw a number line for 14 − 8.", "Jump back 4 to 10, then 4 more to 6."], say="“Look at the sign first: + or −.”",
     tools=[COL("+", 6, 2), COL("-", 7, 4), {"k": "numberline", "from": 0, "to": 14, "jumps": [[14, 10, "−4"], [10, 6, "−4"]]}])
_sup(L["youdo"][7], **_b10(3) | dict(say="“10 is the whole. 3 are left. Ali ate 7.”"))
_settools(L["exit"][0], [TF_(3), TF_(4)])
_sup(L["exit"][0], **_b10(3))
_settools(L["exit"][1], [COL("+", 2, 8), COL("-", 10, 6)])
_sup(L["exit"][1], concrete=["Put 2 and 8 counters on a ten frame: full, 10.", "Put 10 counters. Take away 6: 4 left."], visual=["Draw a ten frame for each.", "Write the answer under the line."],
     say="“2 and 8 make 10. 10 take 6 is 4, because 6 and 4 make 10.”", tools=[COL("+", 2, 8), COL("-", 10, 6), TF_(2, 8)])

L["warm4_guides"] = [
    _gd(intro="In this box we add 6 and 3.", steps=["Start at 6.", "Count on 3: 7, 8, 9.", "Write 9."], point="Count on from the bigger number.",
        ell="Frame: “6 + 3 = ___.”", tier2="Use fingers.", watch="Writing 8 (counted 6). Response: “Say 6, then count 3 more.”",
        tools=[{"k": "tenframe", "count": 9}],
        support=dict(concrete=["Put 6 counters on a ten frame.", "Add 3 more. Count: 9."], visual=["Draw a number line 0 to 10.", "Jump 3 from 6: 9."],
                     say="“6, then 7, 8, 9.”", tools=[{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 9, "+3"]]}])),
    _gd(intro="In this box we name the fraction that is shaded.", steps=["Count the equal parts: 2.", "1 part is shaded.", "Write 1 over 2: one half."], point="2 equal parts: each part is one half.",
        ell="Frame: “1 of 2 equal parts is one half.”", tier2="Fold a paper strip in 2.", watch="Writing 1 over 1. Response: “How many equal parts in all?”",
        tools=[{"k": "fractionbar", "den": 2, "shaded": 1}],
        support=dict(concrete=["Fold a paper strip in 2 equal parts.", "Color 1 part."], visual=["Draw a bar split in 2.", "Shade 1 part. Write 1 over 2."],
                     say="“2 equal parts. 1 is shaded: one half.”", tools=[{"k": "fractionbar", "den": 2, "shaded": 1}])),
    _gd(intro="In this box we make a number from tens and ones.", steps=["4 tens is 40.", "3 ones is 3.", "Write 43."], point="Tens digit first, then ones.",
        ell="Frame: “4 tens and 3 ones is ___.”", tier2="Use rods and cubes.", watch="Writing 34. Response: “Tens first.”",
        tools=[{"k": "bundles", "tens": 4, "ones": 3}],
        support=dict(concrete=["Build 4 rods and 3 cubes.", "Count in 10s, then on: 43."], visual=["Write 4 under T and 3 under O."],
                     say="“4 tens and 3 ones is 43.”", tools=[{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}])),
    _gd(intro="In this box we read a number line in 10s.", steps=["Count the marks in 10s.", "Stop at the arrow.", "Write 70."], point="Each interval is 10.",
        ell="Frame: “The arrow is on ___.”", tier2="Touch each mark and count in 10s.", watch="Writing 7. Response: “Each jump is 10. Count in 10s.”",
        tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 70, "show": "?"}]}],
        support=dict(concrete=["Lay 7 rods end to end.", "Count in 10s: 70."], visual=["Write 10, 20, 30 ... under the marks.", "Read the mark under the arrow."],
                     say="“7 jumps of 10 is 70.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 70, "show": "?"}]}, {"k": "bundles", "tens": 7, "ones": 0}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 9, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 70, "show": "?"}]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 5, "parts": [3, "?"]}, {"k": "partmat", "whole": 5, "parts": [3, 2], "start": "whole", "hide": "part"}],
        [{"k": "tenframe", "count": 6}, {"k": "rekenrek", "beads": 20, "show": 6}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 6, "+2"]]}],
        [{"k": "tenframe", "count": 12, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 12}, {"k": "counters", "n": 12, "rows": 5}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}, {"k": "partmat", "whole": 10, "parts": [7, 3], "start": "whole"}],
        [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": "?", "parts": [10, 0], "answer": 10}, {"k": "partmat", "whole": 10, "parts": [10, 0], "start": "parts"}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}, {"k": "partmat", "whole": 10, "parts": [5, 5], "start": "whole"}],
        [{"k": "tenframe", "count": 1}, {"k": "partwhole", "whole": 10, "parts": [1, 9]}, {"k": "partmat", "whole": 1, "parts": [1, 0], "start": "parts"}],
        [{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 10, "parts": [2, 8]}, {"k": "partmat", "whole": 10, "parts": [2, 8], "start": "whole"}],
        [{"k": "tenframe", "count": 10}, {"k": "rekenrek", "beads": 20, "show": 10}, {"k": "column", "op": "+", "a": 6, "b": 4, "mode": "manual"}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}, {"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole"}],
        [{"k": "tenframe", "count": 9}, {"k": "partwhole", "whole": 10, "parts": [9, 1]}, {"k": "partmat", "whole": 10, "parts": [9, 1], "start": "whole"}],
        [{"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}, {"k": "partmat", "whole": 10, "parts": [3, 7], "start": "whole"}],
        [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [2, 8]}, {"k": "partmat", "whole": 10, "parts": [2, 8], "start": "whole"}],
        [{"k": "tenframe", "count": 10}, {"k": "rekenrek", "beads": 20, "show": 10}, {"k": "counters", "n": 10, "rows": 5}],
        [{"k": "tenframe", "count": 10}, {"k": "rekenrek", "beads": 20, "show": 10}, {"k": "counters", "n": 10, "rows": 5}],
        [{"k": "numberline", "from": 0, "to": 14, "jumps": [[14, 10, "−4"], [10, 6, "−4"]]}, {"k": "column", "op": "+", "a": 6, "b": 2, "mode": "manual"}, {"k": "numbertrack", "from": 0, "to": 14}],
        [{"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}, {"k": "partmat", "whole": 10, "parts": [7, 3], "start": "whole"}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}, {"k": "partmat", "whole": 10, "parts": [3, 7], "start": "whole"}],
        [{"k": "tenframe", "count": 10}, {"k": "rekenrek", "beads": 20, "show": 10}, {"k": "column", "op": "+", "a": 2, "b": 8, "mode": "manual"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 9, "+3"]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 3}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 70, "show": "?"}]}, {"k": "bundles", "tens": 7, "ones": 0}),
    ],
    "prereq": [
        ({"k": "counters", "n": 3, "rows": 5}, {"k": "dotcards", "n": 3, "layout": "frame"}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "frame"}),
        ({"k": "tenframe", "count": 12, "frames": 2}, {"k": "counters", "n": 12, "rows": 5}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}),
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 10, "count2": 0}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}),
        ({"k": "tenframe", "count": 1}, {"k": "partwhole", "whole": 10, "parts": [1, 9]}),
        ({"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 10, "parts": [8, 2]}),
        ({"k": "tenframe", "count": 10}, {"k": "column", "op": "+", "a": 6, "b": 4, "mode": "manual"}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}),
        ({"k": "tenframe", "count": 9}, {"k": "partwhole", "whole": 10, "parts": [9, 1]}),
        ({"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}),
        ({"k": "tenframe", "count": 2}, {"k": "partwhole", "whole": 10, "parts": [2, 8]}),
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 9}),
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 9}),
        ({"k": "column", "op": "+", "a": 6, "b": 2, "mode": "manual"}, {"k": "numberline", "from": 0, "to": 14, "jumps": [[14, 10, "−4"], [10, 6, "−4"]]}),
        ({"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}),
        ({"k": "tenframe", "count": 10}, {"k": "column", "op": "+", "a": 2, "b": 8, "mode": "manual"}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 3 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: 1 half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[69, 70, 71], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 70, 'show': '?'}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 12, 'frames': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '7 + ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '7 + 3 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 7, 3 and 10 (or holds up the cards): 7 + 3 = 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '9 + ___ = 10.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '8 + ___ = 10.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '7 + ___ = 10.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 1, 2, 3 (then 6 + 4, 5 + 5 ...) (or holds up the cards): 1, 2, 3 (then 6 + 4, 5 + 5 ...)', tool={'k': 'tenframe', 'count': 10}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '8 + ___ = 10.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ + 9 = 10.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '10 = 5 + ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 2, 1 and 5 (or holds up the cards): 2, 1, 5', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9. 1 + 0 is 1, not 10.', tool={'k': 'tenframe', 'count': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 10 and 7 (or holds up the cards): 10, 7', tool={'k': 'tenframe', 'count': 10}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '5 + ___ = 10.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '3 + ___ = 10.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 5 and 7 (or holds up the cards): 5, 7', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True, False, True', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='point', prompt='Point to all the bonds to 10.', correct_when='Points to 3 + 7, 8 + 2 and 1 + 9', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 8, 3 and 6 (or holds up the cards): 8, 3, 6', tool={'k': 'numberline', 'from': 0, 'to': 14, 'jumps': [[14, 10, '−4'], [10, 6, '−4']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 7 and 3 make 10.', tool={'k': 'tenframe', 'count': 3}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '3 + ___ = 10.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '10 = ___ + 4.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 7 and 6 (or holds up the cards): 7, 6', tool={'k': 'tenframe', 'count': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 10 and 4 (or holds up the cards): 10, 4', tool={'k': 'tenframe', 'count': 10}),
    ],
})
