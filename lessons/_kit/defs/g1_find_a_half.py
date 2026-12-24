"""Grade 1 · Find a half.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: counters shared onto 2 plates, a bar in 2 equal
parts, arrays split by a dashed line, shapes in 2 equal parts, big and uncluttered for SPED / ELL Grade 1 students.
Assessment formats added (CCSS Geometry test, 1.G.A.3): "How much is shaded?" word multiple choice, circle all, explain why.
Year build yb36 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, wq, Wm, calc, W, labeled, rect_parts,
                        cbar, array, loose, plates, numbar, bar_parts, pie, mc, HALF, SF)

H = HALF


def hexagon(r=60):
    import math
    pts = " ".join(f"{4+r+r*math.cos(math.radians(60*i)):.1f},{4+r*0.87+r*math.sin(math.radians(60*i)):.1f}" for i in range(6))
    return svg._svg(2 * r + 8, 2 * r * 0.87 + 8, f'<polygon points="{pts}" fill="#fdf0c8" stroke="#222" stroke-width="3" data-cell="0"/>')


WARM4 = [
    calc("6 + 6 =", "12", "Addition", "fluency"),
    Wm(wq("How many sides?", hexagon(), "{B} sides"), "6 sides", "How many sides does the shape have?", "Shape", "last term"),
    calc("34 + 20 =", "54", "Add tens", "last month"),
    Wm(wq("Are the parts equal? Circle.", rect_parts([1, 2], w=200, h=90)) + yes_no(), "no", "Are the 2 parts equal?", "Equal parts", "last week"),
]

L = dict(
    id="G1_Find_a_half", warm_h=30, check_h=46,
    tools=["counters", "equalgroups", "fractionbar", "array", "shapes2d"],
    grade="Grade 1",
    title="Find a half",
    ican="I can find half of an amount. I share it into 2 equal groups.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 4",
    prereq=[
        dict(q=wq(f"Is {H} shaded? Circle.", pie(2, 1, r=46)) + yes_no(), a="yes", slide="Is 1 half shaded?"),
        dict(q=wq("Draw 6 counters on 2 plates. Make the groups equal.", plates([0, 0], empty=True)), a="3 on each plate",
             slide="Share 6 counters onto 2 plates. Make the groups equal."),
        dict(q=wq("Are the groups equal? Circle.", plates([3, 4], r=11)) + yes_no(), a="no (3 and 4)", slide="Are the groups equal?"),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal parts or groups"), ("equal groups", "groups with the same number"), ("share", "give out one at a time")],
        svg=plates([4, 4], ring=(0,), r=15),
        rule="Share the whole amount into 2 equal groups. 1 group is half. Half of 8 is 4.",
        stem="There are ___ altogether. I share into 2 equal groups. Half of ___ is ___.",
    ),
    ido=[
        dict(prompt="Share 8 candies into 2 equal groups. Find half of 8.", svg=plates([4, 4], ring=(0,), kind="sweet", s=36),
             work=frs("{B} altogether", "{B} in each group", f"{H} of 8 = {{B}}"), a="8 altogether, 4 in each group. Half of 8 is 4.",
             notes="DO: Deal 8 candies one at a time onto 2 plates. SAY: “One for this group, one for that group.” Point to ONE plate: “Half of 8 is 4.”"),
        dict(prompt="Find half of 10. Use the bar.", svg=cbar(2, fill=[5, 5], whole=10, r=13),
             work=big(f"{H} of 10 = {{B}}"), a="5",
             notes="SAY: “The whole is 10. The bar has 2 equal parts.” Count one part: 5. “Half of 10 is 5.”"),
        dict(prompt="Find half of 18. Use the array.", svg=array(3, 6, split="v", r=15),
             work=big(f"{H} of 18 = {{B}}"), a="9",
             notes="SAY: “The line splits the array into 2 equal parts.” Count one side: 9. Check: 9 and 9 make 18."),
    ],
    wedo=[
        dict(prompt="Find half of 12.", svg=array(2, 6, split="v", r=16), work=big(f"{H} of 12 = {{B}}"), a="6",
             notes="Partners: A counts the left side, B counts the right side. Same? “Half of 12 is 6.”"),
        dict(prompt="Can 7 be shared into 2 equal groups? Circle.", svg=loose(7, per=7, r=16), work=yes_no(), a="No. 3 and 4: 1 is left over.",
             notes="Deal 7 counters onto 2 plates: 3 and 4. ASK: “Equal groups?” (No, 1 is left over.)"),
        dict(prompt="Color half of the rectangle.", svg=rect_parts([1, 1], w=260, h=120, write=True), a="Color 1 of the 2 equal parts.",
             notes="ASK: “How many equal parts?” (2.) “Half is 1 of the 2 equal parts.” Color 1 part."),
        dict(prompt="How much is shaded? Circle.", svg=pie(2, 1, r=62), work=mc("one quarter", "one third", "one half", "one whole"),
             a="C. one half", notes="Assessment format: read all 4 choices aloud. ASK: “How many equal parts? How many shaded?” (2 and 1: one half.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find half of 6.", svg=svg.stack(loose(6, per=6, r=15), plates([0, 0], empty=True), gap=16), work=big(f"{H} of 6 = {{B}}"), a="3"),
        dict(stars=1, prompt="Find half of 10.", svg=svg.stack(loose(10, per=10, r=13), W(cbar(2, r=13, bw=150)), gap=16), work=big(f"{H} of 10 = {{B}}"), a="5"),
        dict(stars=1, prompt="How much is shaded? Circle.", svg=bar_parts(2, 1, w=260, h=90), work=mc("one whole", "one half", "one quarter"),
             a="B. one half"),
        dict(stars=2, prompt="Find half of 16.", svg=W(array(2, 8, r=13, gap=8)), work=big(f"{H} of 16 = {{B}}"), a="8"),
        dict(stars=2, prompt="Find half of 20. Write the number in each part.", svg=W(numbar(2, whole=20, w=320)), work=big(f"{H} of 20 = {{B}}"),
             a="10 (10 in each part)"),
        dict(stars=2, prompt="Circle all the shapes with half shaded.", wide=True,
             svg=labeled([bar_parts(2, 1, w=120, h=70), rect_parts([1, 2], shaded=(0,), w=120, h=70), pie(2, 1, r=40), bar_parts(3, 1, w=120, h=70)]),
             a="A and C"),
        dict(stars=3, prompt="Half of a number is 5. Find the number.", svg=numbar(2, ["5", None], whole="?", w=300), work=big("{B}"), a="10"),
        dict(stars=3, prompt="Dana says: “Half of 9 is 4.” Is Dana right? Explain why.", svg=loose(9, per=9, r=14, gap=8),
             work=yes_no() + fr("4 + 4 = {B}"), a="No. 4 + 4 = 8, not 9. 9 cannot be shared into 2 equal groups."),
    ],
    exit=[
        dict(wide=True, prompt="Find half of 16. Draw or share if it helps.", svg=plates([0, 0], empty=True), work=big(f"{H} of 16 = {{B}}"), a="8"),
        dict(wide=True, prompt="Half of a number is 6. Find the number.", svg=numbar(2, ["6", None], whole="?", w=300), work=big("{B}"), a="12"),
    ],
)
L["student_intro"] = "In this lesson we will find half of an amount. We share it into 2 equal groups. 1 group is half."
finish_warm(L, WARM4, "Make the double with cubes; touch and count each side of the shape; build 34 with tens and ones; cut paper strips to compare the parts.")

# ---------- Guide D (Y2 Sum B1 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 4 · Find a half"
L["guide_url"] = "https://drive.google.com/file/d/1EPSU1p3k3FLVSHQ_zh8S9hrLsHyTJhsI/view"
L["guide"] = guide(
    one="To find half of an amount, share it into 2 equal groups and take 1 group: “There are ___ altogether. I share into 2 equal groups. Half of ___ is ___.”",
    dnm="the 2 groups must be equal, and half is ONE group, not both. An odd number (7, 9) cannot be shared into 2 equal groups.",
    model="Counters dealt one at a time onto 2 plates; a bar in 2 equal parts; an array split by a dashed line.",
    avoid="Odd numbers as “find a half” questions (only to say “1 is left over”). Quarters (next lessons). Division symbols.",
    strands=["addition (fluency)", "shape (last term)", "add tens (last month)", "equal parts (last week)"],
    checks=["A circle with 1 of 2 equal parts shaded: yes, 1 half.", "6 counters on 2 plates: 3 and 3.", "3 and 4: not equal."],
    gate="if a student cannot make 2 equal groups, they cannot find a half. Run the instructional assistant pre-teach first: share 8 bean bags into 2 hoops, then other even amounts.",
    vocab=[("half", "1 of 2 equal parts or groups"), ("equal groups", "the same number in each group"), ("share", "give out one at a time")],
    words=["“To find half, share into how many equal groups?”", "“One for this group, one for that group.”",
           "“How many in ONE group? That is half.”", "“Half of 8 is 4: 4 and 4 make 8.”"],
    routine="See it, share it, say it, write it. Counters and 2 plates on every table.",
    route=["Recap: half is 1 of 2 equal parts.", "Share 8 into 2 equal groups; point to 1 group: half of 8 is 4.",
           "A bar in 2 equal parts: half of 10 is 5.", "An array split by a line: count one side (half of 18 is 9).",
           "Odd numbers: 7 cannot be shared equally. Then halve a shape and work back from the half."],
    ido_watch=["<b>Counts both groups (half of 8 is 8):</b> “Half is ONE group. Count just this one.”",
               "<b>Makes 2 groups that are not equal:</b> “Deal one at a time. Same number in each?”"],
    talk="Partner A shares the counters onto 2 plates. Partner B points to one plate and says “Half of ___ is ___.” Swap.",
    wedo_watch=["<b>Says half of 7 is 3:</b> “Is there one left over? Then the groups are not equal.”",
                "<b>Colors both parts of the rectangle:</b> “Half is 1 of the 2 equal parts.”"],
    stuck="Use half of 4, then half of 6, with real counters; then return to the bigger number.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 2 paper plates on the tables. Read each question aloud.",
    skip="Protect: share into 2 equal groups and name 1 group as half. Leave the ★★★ problems (work back from half, half of 9) until sharing is secure.",
    exits=["Half of 16 = 8: halves a 2-digit even number.", "Half of a number is 6: the number is 12. Reasons back from half to the whole."],
    show="Show 8 counters. “Find half. How did you do it? What is half of 8?” (Share into 2 equal groups; 1 group is 4.)",
    stems="“There are ___ altogether.” “I share into 2 equal groups.” “There are ___ in each group.” “Half of ___ is ___.”",
    support="Counters, 2 paper plates or hoops, paper strips to fold.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: half, equal groups, share.",
                      point="Half of an amount is 1 of 2 equal groups, so we share the whole amount into 2 groups with the same number in each.",
                      ell="Pre-teach 3 words with real counters: share (deal one at a time), equal groups (the same number), half (1 group). Gesture: two flat hands level for “equal”.",
                      student="“There are 8 altogether. I share into 2 equal groups. Half of 8 is 4.” Rehearse: choral, partner, on your own.",
                      tier2="Deal real counters onto 2 plates before any number sentence. Keep the plates on the desk while students say the stem.",
                      watch="Students who count both plates. Response: “Half is ONE plate.”")

EG = lambda g, e, item="counters": {"k": "equalgroups", "groups": g, "each": e, "item": item}
FB = lambda d, s=1: {"k": "fractionbar", "den": d, "shaded": s}
CT = lambda n: {"k": "counters", "n": n}
AR = lambda r, c, s=None: dict({"k": "array", "rows": r, "cols": c}, **({"split": s} if s else {}))
attach(L, {
    "prereq": [
        N("In this problem we check if 1 half is shaded.", "2 equal parts and 1 is shaded, so 1 half is shaded.",
          ["Count the equal parts: 2.", "Count the shaded parts: 1.", "Circle yes."], "Frame: “2 equal parts. 1 is shaded. It is 1 half.”",
          "Fold a paper circle in 2; shade 1 part.", "Circling no. Response: “Are the 2 parts the same size? Then it is a half.”", tools=[FB(2)]),
        N("In this problem we share 6 counters onto 2 plates.", "Equal groups have the same number, so 6 shares into 3 and 3.",
          ["Draw 1 counter on each plate.", "Keep going: one here, one there.", "Stop at 6. Count each plate: 3 and 3."],
          "Frame: “3 on each plate. The groups are equal.”", "Give 6 real counters and 2 plates.",
          "Drawing 6 on each plate. Response: “6 altogether. Share them.”", tools=[EG(2, 3), CT(6)],
          stuck="Gate: if equal sharing is not secure, run the instructional assistant pre-teach (bean bags into 2 hoops)."),
        N("In this problem we check if 2 groups are equal.", "3 and 4 are not the same number, so the groups are not equal.",
          ["Count plate 1: 3.", "Count plate 2: 4.", "Same? No. Circle no."], "Frame: “The groups are not equal.”",
          "Line up the counters in 2 rows to match one to one.", "Circling yes because there are 2 groups. Response: “Count each group.”",
          tools=[CT(7)]),
    ],
    "ido": [
        N("In this problem we share 8 candies into 2 equal groups.", "Dealing one at a time makes the groups equal; 1 group of 4 is half of 8.",
          ["Count the candies: 8 altogether.", "Deal one at a time onto 2 plates.", "Count 1 plate: 4.", "Say “Half of 8 is 4.”"],
          "Point to the whole, then to 1 plate. Frame: “Half of 8 is 4.”", "Deal real candies or counters onto 2 plates.",
          "Writing 8 (both plates). Response: “Half is ONE group.”", say="“To find half, share into how many equal groups?”",
          student="“There are 8 altogether. I share into 2 equal groups. Half of 8 is 4.”", tools=[EG(2, 4, "sweets"), CT(8)]),
        N("In this problem we use a bar to find half of 10.", "The bar is the whole, 10, cut into 2 equal parts: each part is half, 5.",
          ["The whole is 10.", "The bar has 2 equal parts.", "Count 1 part: 5.", "Half of 10 is 5."],
          "Frame: “Half of 10 is 5.”", "Put 10 counters on a paper bar folded in 2.", "Writing 10. Response: “Count only 1 part of the bar.”",
          say="“How many in 1 part?”", tools=[FB(2), EG(2, 5)]),
        N("In this problem we use an array to find half of 18.", "The dashed line splits 18 into 2 equal parts, so 1 side is half: 9.",
          ["Count all: 18.", "The line makes 2 equal parts.", "Count 1 side: 9.", "Check: 9 and 9 make 18."],
          "Frame: “Half of 18 is 9.”", "Cover one side with a card; count the other side.", "Counting the whole array. Response: “Cover one side. Count what you see.”",
          say="“Is each side the same? How do you know?”", tools=[AR(3, 6, 3), CT(18)]),
    ],
    "wedo": [
        N("In this problem we find half of 12 with an array.", "The line splits 12 into 2 equal sides: 6 and 6, so half of 12 is 6.",
          ["Count the left side: 6.", "Count the right side: 6.", "Same: half of 12 is 6."], "Partner A counts left, partner B counts right.",
          "Build 2 rows of 6 cubes; split them with a pencil.", "Writing 12. Response: “Half is one side.”", tools=[AR(2, 6, 3), EG(2, 6)]),
        N("In this problem we try to share 7 into 2 equal groups.", "7 shares into 3 and 4: 1 is left over, so 7 cannot be shared into 2 equal groups.",
          ["Deal 7 counters onto 2 plates.", "Count: 3 and 4.", "Not equal: circle no."], "Frame: “1 is left over. The groups are not equal.”",
          "Use 7 real counters and 2 plates.", "Circling yes (3 and 4 is close). Response: “Equal means the same number.”", tools=[CT(7), EG(2, 3)]),
        N("In this problem we color half of a rectangle.", "The rectangle has 2 equal parts; 1 part is half.",
          ["Count the equal parts: 2.", "Half is 1 part.", "Color 1 part."], "Frame: “I colored 1 of 2 equal parts.”",
          "Fold a paper rectangle in 2; color 1 part.", "Coloring both parts. Response: “Half is 1 of the 2 parts.”", tools=[{"k": "shapes2d", "shape": "rectangle"}, FB(2)]),
        N("In this problem we choose the words for the shaded part.", "2 equal parts and 1 is shaded, so it is one half.",
          ["Count the equal parts: 2.", "Count the shaded parts: 1.", "Read the 4 choices.", "Circle C, one half."],
          "Read each choice aloud; students point to it.", "Cover choices A, B and D; ask “Is it one half?”",
          "Circling one quarter. Response: “How many equal parts? 2, so halves.”", tools=[FB(2)]),
    ],
    "youdo": [
        N("In this problem we find half of 6.", "6 is shared into 2 equal groups of 3; 1 group is half.",
          ["Look at the 2 plates.", "Count the ringed plate: 3.", "Write 3."], "Frame: “Half of 6 is 3.”", "Share 6 real counters onto 2 plates.",
          "Writing 6. Response: “Count one plate.”", tell="“Count only 1 plate.”", tools=[EG(2, 3), CT(6)]),
        N("In this problem we find half of 10 with a bar.", "The bar has 2 equal parts; each part is half of 10.",
          ["Count 1 part: 5.", "Write 5."], "Frame: “Half of 10 is 5.”", "Cover one part with your hand.",
          "Writing 10. Response: “1 part only.”", tell="“Count 1 part of the bar.”", tools=[FB(2), EG(2, 5)]),
        N("In this problem we choose the words for the shaded part.", "2 equal parts, 1 shaded: one half.",
          ["Count the equal parts: 2.", "Count the shaded parts: 1.", "Circle one half."], "Read the 3 choices aloud.",
          "Fold a paper strip in 2 and shade 1 part to match.", "Circling one whole. Response: “Is all of it shaded?”",
          tell="“Count the parts first.”", tools=[FB(2)]),
        N("In this problem we find half of 16 with an array.", "★★ The line splits 16 into 2 equal sides of 8.",
          ["Count one side: 8.", "Check the other side: 8.", "Write 8."], "Frame: “Half of 16 is 8.”",
          "Cover one side with a card.", "Writing 16. Response: “One side only.”", tell="“Count one side of the line.”", tools=[AR(2, 8, 4), CT(16)]),
        N("In this problem we find half of 20 with a bar.", "★★ 20 shared into 2 equal parts is 10 and 10.",
          ["The whole is 20.", "Share into 2 equal parts: 10 and 10.", "Write 10 in each part.", "Half of 20 is 10."],
          "Frame: “Half of 20 is 10.”", "Use 2 ten frames full of counters.", "Writing 2 (the number of parts). Response: “How many in 1 part?”",
          tell="“Both parts must be the same.”", tools=[EG(2, 10), {"k": "tenframe", "count": 10, "frames": 2, "count2": 10}]),
        N("In this problem we find all the shapes with half shaded.", "★★ Half needs 2 EQUAL parts with 1 shaded: A and C.",
          ["Look at A, B, C and D.", "Check: 2 equal parts?", "Check: 1 shaded?", "Circle all that match."],
          "Frame: “A shows half. The parts are equal.”", "Cover 3 shapes; check one at a time.",
          "Circling B (2 parts, but not equal). Response: “Are the parts the same size?”", tell="“Circle ALL the shapes that show half.”",
          tools=[{"k": "shapes2d", "shapes": ["rectangle", "circle"]}, FB(2)]),
        N("In this problem half of a number is 5.", "★★★ If 1 group is 5, both groups make the whole: 5 and 5 is 10.",
          ["1 part is 5.", "The other part is the same: 5.", "5 and 5 make 10.", "Write 10."],
          "Frame: “Half of 10 is 5.”", "Put 5 counters on 1 plate. Make the other plate the same.",
          "Writing 5 or 2. Response: “If 1 plate has 5, what is on both?”", tell="“Both parts are equal.”",
          reveals="Works back from half to the whole. Skip if overloaded.", tools=[EG(2, 5), CT(10)]),
        N("In this problem we check Dana's answer.", "★★★ 4 and 4 make 8, not 9. 9 cannot be shared into 2 equal groups.",
          ["Add: 4 + 4 = 8.", "8 is not 9.", "Circle no.", "Explain: “1 is left over.”"],
          "Frame: “Dana is wrong because 4 + 4 = 8.”", "Share 9 real counters onto 2 plates: 4 and 5.",
          "Agreeing with Dana. Response: “Do 4 and 4 make 9?”", tell="“Check: do the 2 halves make the whole?”",
          reveals="Explains why an odd number has no equal halves. Skip if overloaded.", tools=[CT(9), EG(2, 4)]),
    ],
    "exit": [
        N("In this problem we find half of 16.", "Share 16 into 2 equal groups: 8 in each.", ["Draw 16 counters, one on each plate at a time.", "Count 1 plate: 8.", "Write 8."],
          "Read the question aloud.", "Read aloud. Allow real counters.", "Writing 16. Note it; do not correct during the exit ticket.",
          reveals="Halves a 2-digit even number.", tools=[EG(2, 8)]),
        N("In this problem half of a number is 6.", "1 part is 6, so the whole is 6 and 6: 12.", ["1 part is 6.", "Both parts: 6 and 6.", "Write 12."],
          "Read the question aloud.", "Read aloud.", "Writing 3 (halving 6). Note it for tomorrow.", reveals="Reasons back from half to the whole.", tools=[EG(2, 6)]),
    ],
})
finish(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, EQG, CNT, FB, SH2, ARR  # noqa: E402


def _half(n, say=None, extra=None):
    return S([f"Count out {n} counters.", "Share them onto 2 plates: 1 for you, 1 for you.", f"Count 1 plate: {n // 2}."], ["Draw a bar in 2 equal parts.", f"Write {n} on top. Split it: {n // 2} and {n // 2}."],
             say or f"“Half of {n} is {n // 2}. 2 equal groups.”", [EQG(2, n // 2, "counters", n)] + (extra or [{"k": "barmodel", "mode": "share", "total": n, "groups": 2, "each": n // 2}]))


add_support(L, {
    "prereq": [
        S(["Fold a paper strip in half. Open it.", "Color 1 part.", "1 of 2 equal parts: 1 half."], ["Draw a bar in 2 equal parts.", "Shade 1 part."], "“2 equal parts. 1 is shaded: 1 half.”", [FB(2, 1)]),
        _half(6, "“3 on each plate. The groups are equal.”"),
        S(["Put 3 counters and 4 counters in 2 rows.", "Match them 1 to 1.", "1 is left over: not equal."], ["Draw the 2 rows.", "Join pairs with lines. 1 has no partner."],
          "“Equal means the same number.”", [CNT(7, rows=4)]),
    ],
    "ido": [
        _half(8, "“8 shared into 2 equal groups: 4 each. Half of 8 is 4.”"),
        _half(10, extra=[FB(2, 1)]),
        S(["Make 18 counters in 3 rows of 6.", "Put a pencil down the middle.", "Count 1 side: 9."], ["Draw the array.", "Draw a line down the middle. Count 1 side."],
          "“Split the array in 2 equal parts.”", [ARR(3, 6), EQG(2, 9, "counters", 18)]),
    ],
    "wedo": [
        S(["Make 12 counters in 2 rows of 6.", "Cover 1 row.", "1 row is 6: half of 12."], ["Draw 2 rows of 6 dots.", "Ring 1 row."], "“2 equal rows. 1 row is half.”", [ARR(2, 6), EQG(2, 6, "counters", 12)]),
        S(["Count out 7 counters.", "Share them onto 2 plates.", "3 and 3, and 1 left over."], ["Draw 7 dots.", "Join them in pairs. 1 has no partner."], "“7 has 1 left over. It cannot make 2 equal groups.”",
          [CNT(7), EQG(2, 3, "counters", 6)]),
        S(["Fold a paper rectangle in half.", "Check the 2 parts match.", "Color 1 part."], ["Draw a line down the middle.", "Shade 1 side."], "“Half: 1 of 2 equal parts.”", [SH2("rectangle"), FB(2, 1)]),
        S(["Fold the shape the same way.", "2 equal parts. 1 is shaded."], ["Count the equal parts: 2.", "Count the shaded parts: 1."], "“1 of 2 equal parts is 1 half.”", [FB(2, 1)]),
    ],
    "youdo": [
        _half(6),
        _half(10, extra=[FB(2, 1)]),
        S(["Fold a paper shape the same way.", "Count the equal parts: 2. Shaded: 1."], ["Count the parts on the picture.", "1 of 2: 1 half."], "“2 equal parts. 1 shaded: 1 half.”", [FB(2, 1)]),
        S(["Make 16 counters in 2 rows of 8.", "Cover 1 row.", "1 row is 8."], ["Draw 2 rows of 8 dots.", "Ring 1 row."], "“2 equal rows. Half of 16 is 8.”", [ARR(2, 8), EQG(2, 8, "counters", 16)]),
        _half(20, extra=[TF(10, 10)]),
        S(["Cut out paper copies of the shapes.", "Fold each one. Do the 2 parts match? Is 1 shaded?"], ["Count the equal parts in each.", "Circle the ones with 1 of 2 equal parts shaded."],
          "“Half: 2 equal parts, 1 shaded.”", [SH2(["rectangle", "circle"]), FB(2, 1)]),
        S(["Put 5 counters on 1 plate.", "Put the same on the other plate: 5.", "Count both: 10."], ["Draw 2 equal parts. Write 5 in each.", "The whole is 5 + 5: 10."],
          "“Half is 5. Double 5 to find the whole.”", [EQG(2, 5, "counters", 10), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 5]}]),
        S(["Count out 9 counters.", "Share onto 2 plates: 4 and 4, 1 left over.", "4 + 4 = 8, not 9."], ["Draw 9 dots.", "Join them in pairs. 1 has no partner."],
          "“Half of 9 is not 4. 4 + 4 is 8.”", [CNT(9), EQG(2, 4, "counters", 8)]),
    ],
    "exit": [
        _half(16),
        S(["Put 6 counters on 1 plate.", "Put the same on the other plate: 6.", "Count both: 12."], ["Draw 2 equal parts. Write 6 in each.", "The whole is 6 + 6: 12."],
          "“Half is 6. Double 6 to find the whole.”", [EQG(2, 6, "counters", 12), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 6]}]),
    ],
})

warm_guides(L, [
    W("In this box we add 6 and 6.", ["6 + 6 is double 6.", "Show 6 on each ten frame.", "Count: 12."], "Double 6 is 12.",
      "Frame: “6 + 6 = ___.”", "Use two ten frames.", "Writing 11 or 13. Response: “Count both frames again.”", [TF(6, 6)],
      S(["Put 6 counters on each ten frame.", "Move 4 to fill the first frame: 10 and 2."], ["Draw 2 ten frames with 6 dots each.", "Count: 12."], "“6 and 6 is 12.”", [TF(6, 6)])),
    W("In this box we count the sides.", ["Put a finger on one side.", "Count each side as you go around: 6.", "Write 6 sides."], "This shape (a hexagon) has 6 sides.",
      "Frame: “The shape has ___ sides.”", "Trace each side with a finger.", "Counting a side twice. Response: “Start at the dot. Stop when you get back.”", [SH2("hexagon", show=["sides"])],
      S(["Give a card hexagon.", "Lay a straw on each side. Count the straws: 6."], ["Mark each side on the picture.", "Count the marks."], "“6 sides.”", [SH2("hexagon", show=["sides"])])),
    W("In this box we add 2 tens to 34.", ["34 is 3 tens and 4 ones.", "Add 2 tens: 5 tens.", "The ones stay 4: 54."], "Adding tens changes only the tens digit.",
      "Frame: “3 tens and 2 tens is 5 tens.”", "Build 34 and add 2 rods.", "Writing 36 (added 2 ones). Response: “20 is 2 tens.”", [BUN(34), HUND([34, 44, 54])],
      S(["Build 34 with rods and cubes.", "Add 2 rods. Count in 10s from 34: 44, 54."], ["Find 34 on a hundred square.", "Go down 2 rows: 54."], "“Only the tens change.”", [BUN(54), HUND([34, 44, 54])])),
    W("In this box we check if 2 parts are equal.", ["Look at the 2 parts.", "One part is bigger.", "Circle no."], "Equal parts are the same size.",
      "Frame: “The parts are not equal.”", "Fold a paper strip. Do the parts match?", "Circling yes (there are 2 parts). Response: “Are they the same size?”", [FB(2, 1), FB(3, 1)],
      S(["Cut a strip into 2 unequal parts.", "Lay one on the other: they do not match."], ["Draw the bar. Trace each part.", "One part is longer."], "“Equal parts match exactly.”", [FB(2, 1)])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 6, "frames": 2, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[6, 10, "+4"], [10, 12, "+2"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 6], "answer": 12}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "hundred", "shade": [34, 44, 54]}, {"k": "base10", "a": 34, "b": 20, "op": "+", "cols": ["T", "O"], "answer": 54}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "equalgroups", "groups": 2, "each": 3, "item": "counters"}, {"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": 3}],
        [{"k": "counters", "n": 7}, {"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "scatter"}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 2, "each": 4, "item": "sweets"}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": 4}],
        [{"k": "equalgroups", "groups": 2, "each": 5, "item": "counters"}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "counters", "n": 10, "rows": 5}],
        [{"k": "array", "rows": 3, "cols": 6, "split": 3}, {"k": "sharemat", "total": 18, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 9, "item": "counters", "total": 18}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 2, "each": 6, "item": "counters"}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}],
        [{"k": "equalgroups", "groups": 2, "each": 3, "item": "counters"}, {"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "counters", "n": 7}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "shapes2d", "shape": "rectangle"}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 2, "each": 3, "item": "counters"}, {"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": 3}],
        [{"k": "equalgroups", "groups": 2, "each": 5, "item": "counters"}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "counters", "n": 10, "rows": 5}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "equalgroups", "groups": 2, "each": 8, "item": "counters", "total": 16}, {"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}, {"k": "counters", "n": 16}],
        [{"k": "equalgroups", "groups": 2, "each": 10, "item": "counters"}, {"k": "sharemat", "total": 20, "groups": 2, "mode": "share"}, {"k": "counters", "n": 20, "rows": 5}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "shapes2d", "shapes": ["rectangle", "circle"]}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}],
        [{"k": "equalgroups", "groups": 2, "each": 5, "item": "counters"}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 5]}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "item": "counters"}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "counters", "n": 9}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 2, "each": 8, "item": "counters"}, {"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": 8}],
        [{"k": "equalgroups", "groups": 2, "each": 6, "item": "counters"}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 6]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 6, "frames": 2, "count2": 6}, {"k": "tenframe", "count": 6, "count2": 6, "frames": 2}),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}),
        ({"k": "base10", "a": 34, "b": 20, "op": "+", "cols": ["T", "O"], "answer": 54}, {"k": "hundred", "shade": [34, 44, 54]}),
        ({"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": 3}),
        ({"k": "counters", "n": 7, "rows": 4}, {"k": "counters", "n": 7}),
    ],
    "ido": [
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": 4}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "counters", "n": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "counters", "n": 12, "rows": 5}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}),
        ({"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "dotcards", "n": 7, "layout": "scatter"}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "shapes2d", "shapes": ["rectangle"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": 3}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "counters", "n": 16}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}),
        ({"k": "sharemat", "total": 20, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 10, "item": "counters", "total": 20}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 5, "item": "counters", "total": 10}),
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "dotcards", "n": 9, "layout": "scatter"}),
    ],
    "exit": [
        ({"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": 8}),
        ({"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 6, "item": "counters", "total": 12}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 6, 'frames': 2, 'count2': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 20 with your number cards.', choices=[53, 54, 55], answer=54, correct_when='Shows 54 (the number cards): 54', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: no', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='build', prompt='Put 6 counters on 2 plates, then make the groups equal.', correct_when='Builds it: 3 on each plate', tool={'k': 'equalgroups', 'groups': 2, 'each': '?', 'total': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: no (3 and 4)', tool={'k': 'counters', 'n': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ altogether.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '___ in each group.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'a half of 8 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 8, 4, 8 and 4 (or holds up the cards): 8 altogether, 4 in each group. Half of 8 is 4.', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'item': 'sweets'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'array', 'rows': 3, 'cols': 6, 'split': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can 7 be shared into 2 equal groups?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 3 and 4: 1 is left over.', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'item': 'counters'}),
        dict(mode='build', prompt='Use fraction strips to show half of the rectangle.', correct_when='Builds it: Color 1 of the 2 equal parts.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 0}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '1 third', '1 half', '1 whole'], answer='1 half', correct_when='Points to or taps 1 half: C. one half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'item': 'counters'}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 whole', '1 half', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: B. one half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 2, 'each': 8, 'item': 'counters', 'total': 16}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 (10 in each part)', tool={'k': 'equalgroups', 'groups': 2, 'each': 10, 'item': 'counters'}),
        dict(mode='point', prompt='Point to all the shapes with half shaded.', correct_when='Points to A and C', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 4 + 4 = 8, not 9. 9 cannot be shared into 2 equal groups.', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'item': 'counters'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 2, 'each': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'item': 'counters'}),
    ],
})
