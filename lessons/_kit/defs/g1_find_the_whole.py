"""Grade 1 · Find the whole.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 9 teaching slides, worksheet, answers, true or false, TA pre-teach,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: bar models with counters in one part (copy the
part into every box), bar models with a number in one part, and a brace for the whole, big and uncluttered for
SPED / ELL Grade 1 students. Year build yb18 (24 Nov)."""
from defs._yb18 import (gd, N, attach, finish_warm, guide, big, fr, frs, wq, Wm, calc, cbar, towers, nl100)
from lessons import yes_no
import svg
from defs._g2_numberline import nl as NL

WARM4 = [
    calc("15 − 6 =", "9", "Subtraction", "fluency"),
    Wm(wq("Circle the <b>taller</b> tower.", towers(5, 8, cols=("#2f6fd1", "#3f9b3a"))), "the 2nd tower (8 cubes)", "Circle the taller tower.", "Height", "last term"),
    Wm(wq("Write the number.") + fr("50 + 6 = {B}"), "56", "Write the number: 50 + 6 = ___", "Place value", "last month"),
    Wm(wq("Write the number the arrow is on.", nl100(70), "{B}"), "70", "What number is the arrow on?", "Number line", "last week"),
]

L = dict(
    id="G1_Find_the_whole", warm_h=30, check_h=46,
    tools=["barmodel", "counters", "fractionbar", "equalgroups"],
    grade="Grade 1",
    title="Find the whole",
    ican="I can find the whole when I know 1 equal part.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 9",
    prereq=[
        dict(q=wq("Find 1/2 of 8.", cbar(2, fill=[4, 4]), "{B}"), a="4", slide="Find 1/2 of 8."),
        dict(q=wq("Count the equal parts.", cbar(3), "{B}"), a="3", slide="Count the equal parts in the bar."),
        dict(q=wq("Is 6 the part or the whole? Circle.", cbar(2, fill=[3, 3], whole=6)) + '<p class="frame"><span class="pick">part</span> <span class="pick">whole</span></p>',
             a="the whole", slide="Is 6 the part or the whole?"),
    ],
    intro=dict(
        vocab=[("part", "one equal piece"), ("whole", "all the parts together"), ("equal parts", "the same amount in each")],
        svg=cbar(3, fill=[4, 4, 4], whole=12),
        rule="Every equal part is the same. Copy the part into every box. Count them all: that is the whole. 1/3 of 12 = 4.",
        stem="The whole is split into ___ equal parts. One part is ___, so the whole is ___.",
    ),
    ido=[
        dict(multistep=False, prompt="The whole is 8. It has 4 equal parts. Find 1 part.", svg=svg.stack(svg.dots(8, per_row=8, r=11, gap=30), cbar(4, whole=8), gap=14),
             work=fr("1/4 of 8 = {S}"), a="Each part is 2. 1/4 of 8 = 2.",
             notes="Point to the whole: 8. Count the boxes: 4 equal parts. Each box has 2. So 1/4 of 8 is 2."),
        dict(prompt="Rashid eats 1/3 of the candies. He eats 4. Find how many candies there were.", svg=cbar(3, fill=[4, None, None], whole="?"),
             work=fr("1/3 of {S} = 4"), a="12 candies. 1/3 of 12 = 4.",
             notes="We know a PART: 4. 1/3 means 3 equal parts. Copy 4 into each box: 4, 8, 12. The whole is 12."),
        dict(prompt="Find the whole.", svg=cbar(4, num=[5, None, None, None], whole="?"),
             work=fr("1/4 of {S} = 5"), a="20. 5, 10, 15, 20.",
             notes="1/4: 4 equal parts. One part is 5. Write 5 in every box. Count in 5s: 5, 10, 15, 20. The whole is 20."),
    ],
    wedo=[
        dict(prompt="Find the whole.", svg=cbar(2, fill=[3, None], whole="?"), work=fr("1/2 of {S} = 3"), a="6",
             notes="1/2: 2 equal parts. Copy 3 counters into the other box. Count them all: 6."),
        dict(prompt="Find the whole.", svg=cbar(4, fill=[2, None, None, None], whole="?"), work=fr("1/4 of {S} = 2"), a="8",
             notes="4 equal parts, 2 in each. Draw 2 in every box. 2, 4, 6, 8. The whole is 8."),
        dict(prompt="Tariq says: “1/2 of ___ = 8, so the whole is 4.” Is Tariq right? Circle Yes or No.", svg=cbar(2, num=[8, None], whole="?"),
             work=yes_no() + fr("The whole is {S}."), a="No. 1/2 of 16 = 8. The whole is 16.",
             notes="Tariq halved 8. But 8 is a PART. 2 equal parts of 8: 8 + 8 = 16."),
        dict(prompt="1/3 of the whole is 2. Write 2 in each part. Find the whole.", work=fr("1/3 of {S} = 2"), svg=cbar(3, whole="?", write=True), a="6",
             notes="1/3: 3 equal boxes. Write 2 in each box. 2, 4, 6. The whole is 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the whole.", svg=cbar(2, fill=[4, None], whole="?"), work=fr("1/2 of {S} = 4"), a="8"),
        dict(stars=1, prompt="Find the whole.", svg=cbar(3, fill=[3, None, None], whole="?"), work=fr("1/3 of {S} = 3"), a="9"),
        dict(stars=1, prompt="Find the whole.", svg=cbar(4, fill=[1, None, None, None], whole="?"), work=fr("1/4 of {S} = 1"), a="4"),
        dict(stars=2, prompt="Find the whole.", svg=cbar(2, num=[5, None], whole="?"), work=fr("1/2 of {S} = 5"), a="10"),
        dict(stars=2, prompt="Find the whole.", svg=cbar(3, num=[6, None, None], whole="?"), work=fr("1/3 of {S} = 6"), a="18"),
        dict(stars=2, prompt="Find the whole.", svg=cbar(4, num=[3, None, None, None], whole="?"), work=fr("1/4 of {S} = 3"), a="12"),
        dict(stars=3, prompt="Majid has a ribbon. 1/3 of the ribbon is 3 cm. Find the length of the ribbon.", svg=cbar(3, num=["3 cm", None, None], whole="?", bw=96),
             work=fr("The ribbon is {S} cm."), a="9 cm"),
        dict(stars=3, multistep=True, prompt="1. Find each whole. 2. Circle the greater whole.", work=frs("1/2 of {S} = 7", "1/4 of {S} = 3"), a="14 and 12. 14 is greater (1/2 of 14 = 7)."),
    ],
    exit=[
        dict(wide=True, prompt="Find the whole.", svg=cbar(3, num=[5, None, None], whole="?"), work=fr("1/3 of {S} = 5"), a="15"),
        dict(wide=True, prompt="Khawla runs 10 m. That is 1/2 of the race. Find the length of the race.", svg=cbar(2, num=["10 m", None], whole="?", bw=96),
             work=fr("The race is {S} m."), a="20 m"),
    ],
)
L["student_intro"] = "In this lesson we will find the whole. We know 1 equal part. We copy it into every part, then count them all."
finish_warm(L, WARM4, "Count back from 15 on fingers; stand 2 real towers side by side; build 56 with rods and cubes; count in 10s along the line.")

# ---------- Guide D (Y2 Sum B1 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 9 · Find the whole"
L["guide_url"] = "https://drive.google.com/file/d/1nR-0GvnEkO6035VOa6jIyT0yVM4lpa8d/view"
L["guide"] = guide(
    one="If we know one equal part and how many parts there are, we can build the whole: “The whole is split into ___ equal parts. One part is ___, so the whole is ___.”",
    dnm="we know a PART, not the whole. Copy the part into every box, then count them all. Do not halve the part.",
    model="A bar model: put the known part in one box, copy it into every box, count all the boxes.",
    avoid="A “times the bottom number” rule before the bar model makes sense. Finding a fraction OF the number instead of the whole.",
    strands=["subtraction (fluency)", "height (last term)", "place value (last month)", "number line (last week)"],
    checks=["1/2 of 8 = 4.", "A bar with 3 equal parts.", "6 is the whole in the bar."],
    gate="if students mix up the part and the whole, stay here: point to a part, then the whole, on a bar model before starting.",
    vocab=[("part", "one equal piece"), ("whole", "all the parts together"), ("equal parts", "the same amount in each")],
    words=["“Do you know a part or the whole?”", "“How many equal parts are in the whole?”", "“If one part is ___, what are the other parts?”",
           "“How can you build the whole from one part?”"],
    routine="Part or whole? Draw the boxes. Put the part in one box. Copy it into every box. Count them all.",
    route=["Whole known: 8 in 4 equal parts, each part 2.", "Turn it around: one part known (4), 3 parts.", "Copy the part into every box.",
           "Count all the boxes: the whole.", "Use numbers in the boxes: 5, 10, 15, 20."],
    ido_watch=["<b>Finds a fraction of the number:</b> “We know a PART. We build UP to the whole.”", "<b>Leaves the other boxes empty:</b> “Every part is the same. Copy it.”"],
    talk="Partner A points to the known part and says “One part is ___.” Partner B copies it into each box and says “The whole is ___.” Swap.",
    wedo_watch=["<b>Halves (1/2 of ___ = 8, whole 4):</b> “8 is one part. 2 parts of 8 is 16.”", "<b>Miscounts the counters:</b> count on box by box."],
    stuck="Forced choice: “Is 4 the part or the whole?” Then copy the part into each box with real counters on a bar mat.",
    indep="Check every student's first ★ problem within 2 minutes. Keep counters and bar mats on the tables. Read each question aloud.",
    skip="Protect: one part known, copy into each box, count to the whole. Leave the ★★★ ribbon and compare problems until part to whole is secure.",
    exits=["1/3 of 15 = 5: builds the whole from one part.", "The race is 20 m: uses part to whole in a length problem."],
    show="Tariq: “1/2 of ___ = 6, so the whole is 3.” “Do you agree?” (No: 6 is one part, the whole is 12.)",
    stems="“The whole is split into ___ equal parts.” “One part is ___, so the whole is ___.” “I copied the part into every box.”",
    support="Counters, bar mats with 2, 3 and 4 boxes, and cubes on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: part, whole, equal parts.",
                      point="All the equal parts are the same. If we know one part, we copy it into every part and count them all to find the whole.",
                      ell="Pre-teach 3 words. Point to one box (part), sweep the whole bar (whole), tap every box (equal parts).",
                      student="“One part is 4, so the whole is 12.” Rehearse: choral, partner, on your own.",
                      tier2="Give a bar mat and counters: put the part in ONE box, then copy it into every box before writing.")

def BM(parts, each, total):
    return {"k": "barmodel", "mode": "equal", "groups": parts, "each": each, "total": "?", "answer": total}

attach(L, {
    "prereq": [
        N("In this problem we find 1/2 of 8.", "1/2 means 2 equal parts. 8 shared into 2 equal parts is 4 in each.",
          ["Look at the bar: 2 equal parts.", "Count one part: 4.", "Write 4."], "Frame: “1/2 of 8 is 4.”",
          "Share 8 real counters onto 2 plates.", "Writing 8 or 2. Response: “How many in ONE part?”",
          tools=[{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "counters", "n": 8}]),
        N("In this problem we count the equal parts of a bar.", "The number of equal parts tells us the fraction: 3 parts are thirds.",
          ["Point to each box.", "Count: 1, 2, 3.", "Write 3."], "Frame: “There are 3 equal parts.”", "Put a counter on each box.",
          "Counting the lines (4). Response: “Count the boxes, not the lines.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 0}]),
        N("In this problem we find the whole.", "The number above the brace is the whole: all the parts together.",
          ["Look at the brace on top.", "It covers all the parts.", "6 is the whole. Circle whole."], "Sweep a hand over the whole bar: “whole”.",
          "Cover one box: “This is a part.” Uncover: “This is the whole.”", "Circling part. Response: “Does 6 cover one box or all of them?”",
          stuck="Gate: if part and whole are mixed up, stay here before the lesson.", tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "each": 3, "total": 6}]),
    ],
    "ido": [
        N("In this problem we know the whole is 8.", "8 split into 4 equal parts is 2 in each part, so 1/4 of 8 is 2.",
          ["Point to the whole: 8.", "Count the parts: 4.", "Count one part: 2.", "Write 2 and 2."], "Frame: “The whole is 8. Each part is 2.”",
          "Share 8 counters on a 4-box bar mat.", "Writing 4 (the number of parts). Response: “How many in each part?”",
          say="“The whole is split into 4 equal parts. Each part is 2.”", tools=[BM(4, 2, 8), {"k": "fractionbar", "den": 4, "shaded": 1}]),
        N("In this problem we know one part: 4 candies.", "4 is one part of 3 equal parts. Copy it: 4, 8, 12. The whole is 12.",
          ["Is 4 a part or the whole? A part.", "1/3: draw 3 boxes.", "Copy 4 into each box.", "Count: 4, 8, 12. Write 12."],
          "Frame: “One part is 4, so the whole is 12.”", "Put 4 counters in each box of a 3-box mat; count them all.",
          "Writing 1 or 2 (a third of 4). Response: “4 is a PART. Build up to the whole.”", student="“The whole is 12.”",
          tools=[BM(3, 4, 12), {"k": "counters", "n": 12}]),
        N("In this problem one part is the number 5.", "Every part is 5. 4 parts of 5: 5, 10, 15, 20. The whole is 20.",
          ["1/4: 4 equal boxes.", "Write 5 in every box.", "Count in 5s: 5, 10, 15, 20.", "Write 20."], "Choral count in 5s, touching each box.",
          "Use 5-counter strips, one in each box.", "Writing 9 (5 + 4). Response: “4 is how many boxes. Each box is 5.”",
          student="“1/4 of 20 is 5.”", tools=[BM(4, 5, 20)]),
    ],
    "wedo": [
        N("In this problem 1/2 of the whole is 3.", "2 equal parts of 3 make 6.",
          ["2 boxes. One has 3.", "Draw 3 in the other box.", "Count them all: 6.", "Write 6."], "Partner A copies, partner B counts.",
          "Use real counters on a 2-box mat.", "Writing 3. Response: “3 is one part. What is all of it?”", tools=[BM(2, 3, 6)]),
        N("In this problem 1/4 of the whole is 2.", "4 equal parts of 2 make 8.",
          ["4 boxes. One has 2.", "Draw 2 in every box.", "Count: 2, 4, 6, 8.", "Write 8."], "Frame: “One part is 2, so the whole is 8.”",
          "Count in 2s together.", "Drawing in only one more box. Response: “How many boxes? Fill them all.”", tools=[BM(4, 2, 8)]),
        N("In this problem we check Tariq's answer.", "8 is one part, not the whole. 2 parts of 8 is 16.",
          ["Is 8 a part or the whole? A part.", "2 equal parts: 8 and 8.", "8 + 8 = 16.", "Circle no. Write 16."],
          "Frame: “Tariq is wrong. The whole is 16.”", "Show 8 counters in each of 2 boxes.",
          "Agreeing with Tariq (halving). Response: “Is 8 the part or the whole? Then build up.”", tools=[BM(2, 8, 16)]),
        N("In this problem 1/3 of the whole is 2.", "3 equal parts of 2 make 6.",
          ["1/3: 3 boxes.", "Write 2 in each box.", "Count: 2, 4, 6.", "Write 6."], "Frame: “One part is 2, so the whole is 6.”",
          "Use 2 counters in each box of a 3-box mat.", "Writing 5 (2 + 3). Response: “3 is the number of boxes. Each box is 2.”", tools=[BM(3, 2, 6)]),
    ],
    "youdo": [
        N("In this problem 1/2 of the whole is 4.", "2 equal parts of 4 make 8.", ["Copy 4 counters into the other box.", "Count them all: 8.", "Write 8."],
          "Frame: “The whole is 8.”", "Real counters on a 2-box mat.", "Writing 2 (half of 4). Response: “4 is a part. Build up.”",
          tell="“Copy the part into every box first.”", tools=[BM(2, 4, 8)]),
        N("In this problem 1/3 of the whole is 3.", "3 equal parts of 3 make 9.", ["Copy 3 into both empty boxes.", "Count: 3, 6, 9.", "Write 9."],
          "Frame: “One part is 3, so the whole is 9.”", "Real counters on a 3-box mat.", "Writing 6 (filling one box only). Response: “Fill every box.”",
          tell="“There are 3 boxes. Fill them all.”", tools=[BM(3, 3, 9)]),
        N("In this problem 1/4 of the whole is 1.", "4 equal parts of 1 make 4.", ["Draw 1 counter in every box.", "Count: 4.", "Write 4."],
          "Frame: “The whole is 4.”", "Point to each box and say “1”.", "Writing 1. Response: “1 is one part. Count all the parts.”",
          tell="“Count all the boxes.”", tools=[BM(4, 1, 4)]),
        N("In this problem the part is the number 5.", "2 parts of 5 make 10.", ["Write 5 in the other box.", "5 + 5 = 10.", "Write 10."],
          "Frame: “One part is 5, so the whole is 10.”", "Use 2 five frames.", "Writing 5. Response: “5 is one part. What are 2 parts?”",
          tell="“Write the part in every box. Then add.”", tools=[BM(2, 5, 10)]),
        N("In this problem 1/3 of the whole is 6.", "3 parts of 6: 6, 12, 18.", ["Write 6 in each box.", "6 + 6 + 6 = 18.", "Write 18."],
          "Frame: “The whole is 18.”", "Use 6 cubes in each of 3 boxes and count on.", "Writing 2 (6 shared into 3). Response: “6 is a PART. Build up.”",
          tell="“3 boxes, 6 in each.”", tools=[BM(3, 6, 18), {"k": "numberline", "from": 0, "to": 20, "jumps": [[0, 6, "+6"], [6, 12, "+6"], [12, 18, "+6"]]}]),
        N("In this problem 1/4 of the whole is 3.", "4 parts of 3: 3, 6, 9, 12.", ["Write 3 in each box.", "Count in 3s: 3, 6, 9, 12.", "Write 12."],
          "Frame: “One part is 3, so the whole is 12.”", "Use 3 cubes in each of 4 boxes.", "Writing 7 (3 + 4). Response: “4 is how many boxes.”",
          tell="“4 boxes. Write 3 in each.”", tools=[BM(4, 3, 12)]),
        N("In this problem 1/3 of a ribbon is 3 cm.", "The ribbon is 3 equal parts of 3 cm: 9 cm.", ["Write 3 cm in each box.", "3 + 3 + 3 = 9.", "Write 9."],
          "Teach “ribbon” and “cm” with a real ribbon and ruler.", "Lay 3 strips of 3 cm end to end.", "Writing 1. Response: “3 cm is one part. Find all of it.”",
          tell="“The whole ribbon is all 3 parts.”", reveals="Uses part to whole with length. Skip if overloaded.", tools=[BM(3, 3, 9), {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 9}]),
        N("In this problem we find 2 wholes and compare them.", "1/2 of 14 is 7 and 1/4 of 12 is 3. 14 is greater than 12.",
          ["2 parts of 7: 14.", "4 parts of 3: 12.", "Compare: 14 is greater.", "Circle 14."], "Frame: “14 is greater than 12.”",
          "Draw a bar for each one.", "Choosing 1/4 because 4 is more than 2. Response: “Find each whole first.”",
          tell="“Find both wholes. Then compare.”", reveals="Finds and compares wholes. Skip if overloaded.", tools=[BM(2, 7, 14), BM(4, 3, 12)]),
    ],
    "exit": [
        N("In this problem 1/3 of the whole is 5.", "Build the whole from one part: 5, 10, 15.", ["Write 5 in each box.", "Count: 5, 10, 15.", "Write 15."],
          "Read the question aloud.", "Read aloud; allow counters.", "Writing 2 or 8. Note it; do not correct during the exit ticket.",
          reveals="15. Students who write a smaller number found a fraction OF 5."),
        N("In this problem 1/2 of the race is 10 m.", "2 parts of 10 m make 20 m.", ["Write 10 in the other box.", "10 + 10 = 20.", "Write 20."],
          "Read the question aloud; point to the bar.", "Read aloud.", "Writing 5 (halving). Note it for tomorrow.", reveals="20 m."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, EQG, CNT, FB, UM  # noqa: E402
_EQ = lambda g, e: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": "?", "answer": g * e}
_NM = {2: "half", 3: "third", 4: "quarter"}


def _whole(g, e, thing="counters", say=None):
    """1 part of g equal parts is e: build every part the same and count the whole."""
    n = _NM[g]
    return S([f"Put out {g} cups: {g} equal parts.", f"1 {n} is {e}: put {e} counters in each cup.", f"Count all the counters: {g * e}."],
             [f"Draw a bar in {g} equal parts.", f"Write {e} in every part.", f"Add the parts: {' + '.join([str(e)] * g)} = {g * e}."],
             say or f"“Every part is the same: {e}. The whole is {g * e}.”", [_EQ(g, e), EQG(g, e, total=g * e)])


add_support(L, {
    "prereq": [
        S(["Count out 8 counters.", "Share them onto 2 plates.", "Count 1 plate: 4."], ["Draw a bar in 2 equal parts.", "Split 8: 4 and 4."], "“1 half of 8 is 4.”",
          [EQG(2, 4, total=8), FB(2, 1)]),
        S(["Fold a paper strip into 3 equal parts.", "Count the parts: 3."], ["Draw the bar.", "Number each part: 1, 2, 3."], "“Count the equal parts.”", [FB(3, 0)]),
        S(["Put 3 counters in each of 2 cups.", "Pour them all together: 6.", "6 is all of them: the whole."], ["Draw a bar of 6 split into 3 and 3.", "The whole is on top."],
          "“The whole is all the parts together.”", [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 3, "total": 6}]),
    ],
    "ido": [
        S(["Count out 8 counters.", "Share them into 4 cups.", "Count 1 cup: 2."], ["Draw a bar of 8 in 4 equal parts.", "Share 8: 2 in each part."], "“1 quarter of 8 is 2.”",
          [{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}, EQG(4, 2, total=8)]),
        _whole(3, 4, say="“1 third is 4. 3 thirds: 4 + 4 + 4 = 12.”"),
        _whole(4, 5, say="“1 quarter is 5. Count in 5s: 5, 10, 15, 20.”"),
    ],
    "wedo": [
        _whole(2, 3),
        _whole(4, 2),
        _whole(2, 8, say="“1 half is 8. The whole is 8 + 8 = 16, not 4.”"),
        _whole(3, 2),
    ],
    "youdo": [
        _whole(2, 4),
        _whole(3, 3),
        _whole(4, 1),
        _whole(2, 5),
        _whole(3, 6, say="“1 third is 6. Count in 6s: 6, 12, 18.”"),
        _whole(4, 3),
        S(["Cut 3 paper strips, each 3 cm.", "Lay them end to end.", "Measure: 9 cm."], ["Draw a bar in 3 equal parts.", "Write 3 cm in each: 9 cm."], "“1 third is 3 cm. 3 thirds: 9 cm.”",
          [_EQ(3, 3), UM([("1 third", 3, "red"), ("ribbon", 9, "blue")], unit="cubes")]),
        S(["1 half is 7: make 2 cups of 7. Count: 14.", "1 quarter is 3: make 4 cups of 3. Count: 12.", "14 is greater."], ["Draw 2 bars.", "Write the parts. Add each bar."],
          "“Find each whole. Then compare.”", [_EQ(2, 7), _EQ(4, 3)]),
    ],
    "exit": [
        _whole(3, 5),
        S(["Walk 10 steps. That is half.", "Walk 10 more steps: the other half.", "10 + 10 = 20."], ["Draw a bar in 2 equal parts.", "Write 10 m in each: 20 m."], "“1 half is 10 m. The whole race is 20 m.”",
          [_EQ(2, 10), NL(0, 20, [0, 10, "10"], [10, 20, "10"], step=10, labels="all")]),
    ],
})

warm_guides(L, [
    W("In this box we take 6 from 15.", ["Show 15: a full ten frame and 5.", "Take away 5 to get to 10.", "Take away 1 more: 9."], "15 − 6: take 5 to get to 10, then 1 more.",
      "Frame: “15 − 6 = ___.”", "Use two ten frames.", "Writing 21 (added). Response: “Take away means fewer.”", [TF(10, 5), NL(0, 20, [15, 10, "−5"], [10, 9, "−1"])],
      S(["Put 15 counters on two ten frames.", "Take 5 off the small frame, then 1 off the full one.", "Count: 9."], ["Draw a number line 0 to 20.", "Jump back 5 to 10, then 1 to 9."],
        "“6 is 5 and 1. Back to 10, then 1 more.”", [TF(10, 5), NL(0, 20, [15, 10, "−5"], [10, 9, "−1"])])),
    W("In this box we find the taller tower.", ["Look at the tops of the towers.", "Count the cubes in each.", "Circle the tower with 8 cubes."], "The taller tower has more cubes.",
      "Frame: “This tower is taller.”", "Build the towers with cubes.", "Circling the wider one. Response: “Taller means higher.”", [UM([("tower 1", 5, "red"), ("tower 2", 8, "blue")], mode="height")],
      S(["Build 2 cube towers on a table.", "Put a ruler across the top of the short one."], ["Draw both towers on one line.", "Which top is higher?"], "“Taller means higher.”",
        [UM([("tower 1", 5, "red"), ("tower 2", 8, "blue")], mode="height")])),
    W("In this box we write 50 + 6.", ["50 is 5 tens.", "6 is 6 ones.", "5 tens and 6 ones is 56."], "Put the tens and the ones together.",
      "Frame: “50 and 6 is ___.”", "Build it with rods and cubes.", "Writing 506. Response: “5 tens and 6 ones. 2 digits.”", [BUN(56), PV(56)],
      S(["Build 5 rods and 6 cubes.", "Count in 10s, then on: 56."], ["Write 5 under T and 6 under O.", "Read it: 56."], "“50 and 6 make 56.”", [BUN(56), PV(56)])),
    W("In this box we read a number line.", ["The line counts in 10s: 0, 10, 20 ...", "Follow the arrow down to a mark.", "Read the number: 70."], "This number line counts in 10s.",
      "Frame: “The arrow is on ___.”", "Put a finger on the arrow. Go straight down.", "Writing 60 or 80. Response: “Go straight down from the arrow.”", [NL(0, 100, step=10, marks=[70])],
      S(["Make a floor number line: 0, 10, 20 ... 100.", "Walk in 10s. Stop at 70."], ["Draw 7 sticks of 10.", "Count in 10s: 10, 20 ... 70."], "“Count in 10s to the arrow: 70.”", [NL(0, 100, step=10, marks=[70])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}, {"k": "partwhole", "whole": 15, "parts": [6, "?"], "answer": 9}],
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "tower 1", "len": 5, "color": "red"}, {"name": "tower 2", "len": 8, "color": "blue"}]}, {"k": "numrods", "rods": [5, 8]}, {"k": "cube", "towers": [5, 8]}],
        [{"k": "bundles", "tens": 5, "ones": 6}, {"k": "pvchart", "digits": 56, "cols": ["T", "O"]}, {"k": "base10", "a": 50, "b": 6, "op": "+", "cols": ["T", "O"], "answer": 56}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [70]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "end": 100, "shade": [70]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}],
        [{"k": "fractionbar", "den": 3, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 3}, {"k": "paperfold", "shape": "strip", "parts": 3}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 3, "total": 6}, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "barbuilder", "story": "The whole is 8. It has 4 equal parts. Find 1 part.", "target": {"mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8}}, {"k": "fractionbar", "den": 4, "shaded": 1}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "barbuilder", "story": "Rashid eats 1/3 of the candies. He eats 4. Find how many candies there were.", "target": {"mode": "equal", "groups": 3, "each": 4, "total": "?", "answer": 12}}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 3, "total": "?", "answer": 6}, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "sharemat", "total": "?", "groups": 2, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8}, {"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16}, {"k": "barbuilder", "story": "Tariq says: “1/2 of ___ = 8, so the whole is 4.” Is Tariq right? Circle Yes or No.", "target": {"mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16}}, {"k": "equalgroups", "groups": 2, "each": 8, "total": 16}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 2, "total": "?", "answer": 6}, {"k": "barbuilder", "story": "1/3 of the whole is 2. Write 2 in each part. Find the whole.", "target": {"mode": "equal", "groups": 3, "each": 2, "total": "?", "answer": 6}}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 4, "total": "?", "answer": 8}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "sharemat", "total": "?", "groups": 2, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "equalgroups", "groups": 3, "each": 3, "total": 9}, {"k": "sharemat", "total": "?", "groups": 3, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 1, "total": "?", "answer": 4}, {"k": "equalgroups", "groups": 4, "each": 1, "total": 4}, {"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 5, "total": "?", "answer": 10}, {"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "sharemat", "total": "?", "groups": 2, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 6, "total": "?", "answer": 18}, {"k": "equalgroups", "groups": 3, "each": 6, "total": 18}, {"k": "sharemat", "total": "?", "groups": 3, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 3, "total": "?", "answer": 12}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "barbuilder", "story": "Majid has a ribbon. 1/3 of the ribbon is 3 cm. Find the length of the ribbon.", "target": {"mode": "equal", "groups": 3, "each": 3, "total": "?", "answer": 9}}, {"k": "equalgroups", "groups": 3, "each": 3, "total": "?"}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 7, "total": "?", "answer": 14}, {"k": "barbuilder", "story": "1. Find each whole. 2. Circle the greater whole.", "target": {"mode": "equal", "groups": 2, "each": 7, "total": "?", "answer": 14}}, {"k": "equalgroups", "groups": 2, "each": 7, "total": "?"}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "sharemat", "total": "?", "groups": 3, "mode": "share"}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 10, "total": "?", "answer": 20}, {"k": "barbuilder", "story": "Khawla runs 10 m. That is 1/2 of the race. Find the length of the race.", "target": {"mode": "equal", "groups": 2, "each": 10, "total": "?", "answer": 20}}, {"k": "equalgroups", "groups": 2, "each": 10, "total": "?"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}),
        ({"k": "cube", "towers": [5, 8]}, {"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "tower 1", "len": 5, "color": "red"}, {"name": "tower 2", "len": 8, "color": "blue"}]}),
        ({"k": "base10", "a": 50, "b": 6, "op": "+", "cols": ["T", "O"], "answer": 56}, {"k": "bundles", "tens": 5, "ones": 6}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [70]}, {"k": "bundles", "tens": 7, "ones": 0}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionbar", "den": 3, "shaded": 0}),
        ({"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 3, "total": 6}),
    ],
    "ido": [
        ({"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}),
        ({"k": "sharemat", "total": "?", "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "answer": 12}),
        ({"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?", "answer": 20}),
    ],
    "wedo": [
        ({"k": "sharemat", "total": "?", "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 3, "total": "?", "answer": 6}),
        ({"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8}),
        ({"k": "sharemat", "total": "?", "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16}),
        ({"k": "sharemat", "total": "?", "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 2, "total": "?", "answer": 6}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": "?", "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 4, "total": "?", "answer": 8}),
        ({"k": "sharemat", "total": "?", "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 3, "total": "?", "answer": 9}),
        ({"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 1, "total": "?", "answer": 4}),
        ({"k": "sharemat", "total": "?", "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 5, "total": "?", "answer": 10}),
        ({"k": "sharemat", "total": "?", "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 6, "total": "?", "answer": 18}),
        ({"k": "sharemat", "total": "?", "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 3, "total": "?", "answer": 12}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "1 third", "len": 3, "color": "red"}, {"name": "ribbon", "len": 9, "color": "blue"}]}),
        ({"k": "sharemat", "total": "?", "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 7, "total": "?", "answer": 14}),
    ],
    "exit": [
        ({"k": "sharemat", "total": "?", "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": "?", "answer": 15}),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 10, "total": "?", "answer": 20}, {"k": "numberline", "from": 0, "to": 20, "step": 10, "labels": "all", "jumps": [[0, 10, "10"], [10, 20, "10"]]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 6 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='point', prompt='Point to the taller tower.', at=2, correct_when='Points to the 2nd tower (8 cubes)', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'tower 1', 'len': 5, 'color': 'red'}, {'name': 'tower 2', 'len': 8, 'color': 'blue'}]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 + 6 with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'bundles', 'tens': 5, 'ones': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[69, 70, 71], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'marks': [70]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fractionbar', 'den': 3, 'shaded': 0}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['part', 'whole'], answer='whole', correct_when='Points to or taps whole: the whole', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 2, 'each': 3, 'total': 6}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): Each part is 2. a quarter of 8 = 2.', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 4, 'each': 2, 'total': '?', 'answer': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show how many candies on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 12 candies. a third of 12 = 4.', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 3, 'each': 4, 'total': '?', 'answer': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20. 5, 10, 15, 20.', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 4, 'each': 5, 'total': '?', 'answer': 20}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 2, 'each': 3, 'total': '?', 'answer': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 4, 'each': 2, 'total': '?', 'answer': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tariq right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. a half of 16 = 8. The whole is 16.', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 2, 'each': 8, 'total': '?', 'answer': 16}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 3, 'each': 2, 'total': '?', 'answer': 6}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 2, 'each': 4, 'total': '?', 'answer': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 3, 'each': 3, 'total': '?', 'answer': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 4, 'each': 1, 'total': '?', 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 2, 'each': 5, 'total': '?', 'answer': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 3, 'each': 6, 'total': '?', 'answer': 18}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 4, 'each': 3, 'total': '?', 'answer': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 cm', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 3, 'each': 3, 'total': '?', 'answer': 9}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='a half of ___ = 7, a quarter of ___ = 3', correct_when='Says 14 and 12. 14 is greater (a half of 14 = 7). (or holds up the cards): 14 and 12. 14 is greater (a half of 14 = ...', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 2, 'each': 7, 'total': '?', 'answer': 14}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 3, 'each': 5, 'total': '?', 'answer': 15}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 m', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 2, 'each': 10, 'total': '?', 'answer': 20}),
    ],
})
