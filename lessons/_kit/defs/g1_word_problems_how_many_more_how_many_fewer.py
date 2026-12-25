"""Grade 1 · Word problems: how many more, how many fewer (1.OA.A.1: comparing, with the difference, the bigger amount or
the smaller amount missing). Custom CCSS lesson Tim asked for on 25 Dec 2026. Two bars that start together; the extra
piece of the long bar is the difference. Read, Circle, Draw, Write, Solve on every story. No key word rules: we ask
"Which bar is longer?" first, and one story says "more" but needs a subtraction."""
from defs._facts20 import *  # noqa: F401,F403
from defs._g2_w09 import TINT

E = Eq
TINT.update({"Red cars": TINT["red"], "Blue cars": TINT["blue"]})
WU = warm(w_double(7, "fluency"), w_cmp(64, 46), w_tens(5, 2), w_three(3, 6, 7))
_t = {"k": "cube", "towers": [6, 4]}
PRE = [
    check(f'How many more red dots?{vis(two_rows(6, 4))}{big("{B}")}', "2", "6 red dots and 4 yellow dots. How many more red dots?",
          dict(intro="In this problem we compare 2 rows of dots.", point="Match 1 red with 1 yellow. 2 red dots have no partner, so there are 2 more red dots.", steps=["Match the dots, 1 with 1.", "4 red dots have a partner.", "2 red dots are extra. Write 2."], say="“Which dots have no partner?”",
               ell="Frame: “There are 2 more red dots.”", tier2="Use red and yellow counters. Draw a line from each red to a yellow.", watch="Writing 6 (counts the red dots). Response: “How many red dots have no partner?”", stuck="Gate: match 5 and 3 counters 1 with 1 first."),
          S(["Put 6 red counters in a row. Put 4 yellow counters under them.", "Match 1 red with 1 yellow.", "Count the extra red counters: 2."], ["Draw lines from red to yellow.", "Ring the dots with no partner."], "“6 is 2 more than 4.”", [BARCMP("yellow", 4, "red", 6)]),
          [BARCMP("yellow", 4, "red", 6), _t, NL(0, 10, [4, 6, "+2"], marks=[4, 6])], show_card(2, _t, "how many more"),
          dict(goal="We find: how many more red dots there are.", steps=["Match 1 red dot with 1 yellow dot.", "The dots with no partner are the extra dots.", "So there are 2 more red dots."], why="6 is 2 more than 4.", say=["Match 1 with 1.", "2 red dots are extra."], answer="There are 2 more red dots."),
          "Match *1 with 1*. / Then look for / the extra dots. | [2] more red dots.", "Smaller: 3 red dots and 2 yellow dots first. Then 6 and 4."),
    pre_sub(11, 4), pre_add(8, 5)]
IDO = [
    story("cmp", E(9, "−", 5, 4, 2), "Sara has 9 stickers. Ali has 5 stickers. Find how many more stickers Sara has than Ali.", "how many more stickers Sara has than Ali", "more stickers", "Sara has {n} more stickers than Ali.", names=("Ali", "Sara"), small="Sara has 3 and Ali has 2"),
    story("cmp", E(8, "+", 3, 11, 2), "Lulwa has 8 shells. Omar has 3 more shells than Lulwa. Find how many shells Omar has.", "how many shells Omar has", "shells", "Omar has {n} shells.", names=("Lulwa", "Omar"), small="Lulwa has 2, Omar has 1 more"),
    story("cmp", E(12, "−", 4, 8, 2), "Fatima has 12 beads. Hamad has 4 fewer beads than Fatima. Find how many beads Hamad has.", "how many beads Hamad has", "beads", "Hamad has {n} beads.", names=("Hamad", "Fatima"), fewer_than=True, small="Fatima has 4, Hamad has 1 fewer"),
]
IDO[0]["prob"]["notes"] = "SAY: “2 bars. They start together.” ASK: “Whose bar is longer?” (Sara's) The extra piece is the difference: 9 − 5 = 4."
IDO[1]["prob"]["notes"] = "SAY: “Omar has the same as Lulwa and 3 more.” The long bar is missing. Add the extra piece: 8 + 3 = 11."
IDO[2]["prob"]["notes"] = "SAY: “Fewer means the bar is shorter.” The short bar is missing. Take away the extra piece: 12 − 4 = 8."
WEDO = [
    story("cmp", E(13, "−", 8, 5, 2), "There are 13 red cars and 8 blue cars. Find how many fewer blue cars there are than red cars.", "how many fewer blue cars there are", "fewer blue cars", "There are {n} fewer blue cars than red cars.", names=("Blue cars", "Red cars"), small="3 red and 1 blue"),
    story("cmp", E(11, "+", 5, 16, 2), "Noor has 11 books. Adam has 5 more books than Noor. Find how many books Adam has.", "how many books Adam has", "books", "Adam has {n} books.", names=("Noor", "Adam"), small="Noor has 3, Adam has 1 more"),
    story("cmp", E(15, "−", 6, 9, 2), "Dana has 15 grapes. Rashid has 6 fewer grapes than Dana. Find how many grapes Rashid has.", "how many grapes Rashid has", "grapes", "Rashid has {n} grapes.", names=("Rashid", "Dana"), fewer_than=True, small="Dana has 5, Rashid has 2 fewer"),
    story("cmp", E(14, "−", 7, 7, 2), "There are 14 girls and 7 boys at the park. Find how many more girls there are than boys.", "how many more girls there are than boys", "more girls", "There are {n} more girls than boys.", names=("Boys", "Girls"), small="4 girls and 3 boys"),
]


def pairs(d, text, big_, small_, n, intro, wd, extra=False):
    """an open compare problem: only the difference is known."""
    a, b = n, n + d; first, second, x, y = (big_, small_, b, a)
    one = f"{big_} {b}, {small_} {a}"; T = BARCMP(small_, "?", big_, "?", diff=d)
    bars = lambda p, q: {"k": "bar", "rows": [{"lab": big_, "parts": [[a, str(p), "b"], [d, str(d), "y"]]}, {"lab": small_, "parts": [[a, str(p), "b"]]}]}
    cu = lambda n_, l=None: {"k": "gk", "p": [["col", ["cu", [[n_, "b"], [d, "y"]], {"lab": big_}], ["cu", [[n_, "b"]], {"lab": small_}]]]}
    return custom(text, cmp(small_, "?", big_, "?", diff=d, wa=a, wb=b, W=300, lw=24 + 11 * max(len(big_), len(small_))), fr(f"{big_}: {{B}}") + fr(f"{small_}: {{B}}"), f"More than one answer. One way: {one}.",
        dict(intro=intro, point=f"{big_} always has {d} more than {small_}. Pick any number for {small_} and add {d}: {a} and {b}, {a+1} and {b+1}, {a+2} and {b+2}.", steps=[f"{big_}'s bar is longer.", f"Pick a number for {small_}.", f"Add {d}. That is {big_}'s number.", f"Check: is {big_}'s number {d} more?"],
             tell=f"“Pick {small_}'s number first. Then add {d}.”", student=f"“{big_} has ___. {small_} has ___.”", ell="“Could” means there is more than one right answer.", tier2=f"Make 2 towers. {big_}'s tower must be {d} cubes taller.",
             watch=f"Writing the smaller number for {big_}. Response: “Whose bar is longer?”", reveals="Knows the difference stays the same when both numbers change."),
        S([f"Make a tower for {small_}. You pick how many.", f"Make the same tower for {big_}. Add {d} more cubes.", "Count both towers."], ["Draw 2 bars that start together.", f"Make {big_}'s bar {d} longer. Write the numbers."], f"“{big_} has the same as {small_} and {d} more.”", [T]),
        [T, {"k": "cube", "towers": [b, a]}, NL(0, 20, [a, b, f"+{d}"])], dict(mode="build", prompt=f"Build 2 towers so that one is {d} cubes taller.", correct_when=f"Makes 2 towers with a difference of {d} and says who has the tall tower.", tool={"k": "cube", "towers": [b, a]}),
        dict(goal=f"We find: how many {big_} and {small_} could have.", steps=[f"{big_} has {d} more than {small_}.", f"Pick a number for {small_}.", f"Add {d} to find {big_}'s number.", f"So one way is {big_} {b} and {small_} {a}. There are more ways."], why=f"The difference is always {d}.", say=[f"{big_} has {d} more.", f"{a} and {d} more is {b}.", "There is more than one way."],
             answer=f"One way: {big_} {b}, {small_} {a}. Another way: {big_} {b+1}, {small_} {a+1}.",
             pics=dict(make=[[f"Put out {a} blue counters for {small_}. You can pick any number.", {"k": "gk", "p": [["cu", [[a, "b"]], {"lab": small_}]]}], [f"Give {big_} the same. Then put {d} more.", cu(a)], ["Can you find a new way? Put 1 more in each row.", cu(a + 1)]],
                       see=[[f"{big_}'s bar is {d} longer. The numbers are missing.", bars("?", 0)], [f"Pick a number for {small_}. We pick {a}.", bars(a, 0)], [f"{a} and {d} more. Where do we stop?", {"k": "line", "lo": a - 1, "hi": b + 1, "step": 1, "lab": 1, "jumps": [[i, i + 1, str(i - a + 1)] for i in range(a, b)], "ring": [a], "ask": [b]}]],
                       keep=[0, 1, 2, [bars(a, 0), {"k": "eq", "rows": [f"{a} + {d} = {b}"]}]])),
        f"{big_} has the same / and *{d} more*. | One way: / {big_} [{b}], {small_} [{a}].", f"Smaller: {small_} has 1 first. What does {big_} have?", ("There is more than one right answer here.", "Who has more?", f"{big_} {b} and {small_} {a}, or a pair like it", f"Gives {small_} the bigger number."), stars=3, wide=True, **(dict(extra=True) if extra else {}))


def tricky():
    """says "more", but the short bar is missing: subtract."""
    e = E(11, "−", 4, 7, 2)
    q = story("cmp", e, "Lina has 11 shells. Lina has 4 more shells than Zain.", "how many shells Zain has", "shells", "Zain has {n} shells.", names=("Zain", "Lina"), fewer_than=True, W=620, small="Lina has 3, 1 more than Zain")
    q["prob"].update(prompt="Lina has 11 shells. Lina has 4 more shells than Zain. Huda writes 11 + 4 = 15 for Zain. Circle True or False.", work=TF + fr("11 − 4 = {B}"), a="False · 11 − 4 = 7", stars=3, extra=True)
    q["note"].update(intro="In this problem Huda writes how many shells Zain has. We check it.", steps=["Lina has more. Lina's bar is longer.", "Zain's bar is 4 shorter.", "Take away: 11 − 4 = 7.", "Circle False. Write 7."], tell="“Whose bar is longer?”", watch="Circling True because of the word more. Response: “Who has more, Lina or Zain?”", reveals="Reads who has more before choosing + or −. Skip if overloaded.")
    q["steps"] = dict(goal="We decide: is Huda right?", steps=["Lina has more. Lina's bar is longer.", "Zain has 4 fewer than Lina.", "Take away the extra piece: 11 − 4.", "So circle False. 11 − 4 = 7. Zain has 7 shells."], why="Zain's bar is the short bar, so it is less than 11.", say=["Lina has more.", "11 − 4 = 7.", "Huda is not right."], answer="False. 11 − 4 = 7. Zain has 7 shells.",
        pics=dict(make=[["Put 11 blue counters for Lina.", {"k": "gk", "p": [["cu", [[11, "b"]], {"lab": "Lina 11"}]]}], ["Lina has 4 more than Zain. Show the 4 extra in yellow.", {"k": "gk", "p": [["cu", [[7, "b"], [4, "y"]], {"lab": "Lina 11"}]]}], ["Zain has the same as the blue counters. How many?", {"k": "gk", "p": [["col", ["cu", [[7, "b"], [4, "y"]], {"lab": "Lina 11"}], ["cu", [[7, "b"]], {"lab": "Zain ?"}]]]}]],
                  see=[["Read it two times. Teacher reads, class says it back. Whose bar is longer?", {"k": "bar", "rows": [{"lab": "Lina", "parts": [[11, "11", "b"]]}, {"lab": "Zain", "parts": [[7, "?", "y"]]}]}],
                       ["The extra piece is 4. Can Zain have 15?", {"k": "bar", "rows": [{"lab": "Lina", "parts": [[7, "", "b"], [4, "4", "g"]]}, {"lab": "Zain", "parts": [[7, "?", "y"]]}]}],
                       ["Take away the extra piece. 11 − 4 = ?", [{"k": "bar", "rows": [{"lab": "Lina", "parts": [[7, "", "b"], [4, "4", "g"]]}, {"lab": "Zain", "parts": [[7, "?", "y"]]}]}, {"k": "eq", "rows": ["11 − 4 = ?"]}]]],
                  keep=[0, 1, 2, [{"k": "bar", "rows": [{"lab": "Lina", "parts": [[7, "", "b"], [4, "4", "g"]]}, {"lab": "Zain", "parts": [[7, "7", "y"]]}]}, {"k": "eq", "rows": ["11 − 4 = 7"]}]]))
    q["echo"] = "Lina has more, / so Zain's bar / is *shorter*. | 11 − 4 = [7]. / Huda is [not right]."
    q["np"] = word_card(["true", "false"], "false", q["best"][0])
    q["g3"] = ("The word more does not always mean add.", "Who has more, Lina or Zain?", None, "Adds because the story says more.")
    return q


YOUDO = [
    story("cmp", E(10, "−", 7, 3, 2), "Huda has 10 pens. Saad has 7 pens. Find how many more pens Huda has than Saad.", "how many more pens Huda has than Saad", "more pens", "Huda has {n} more pens than Saad.", names=("Saad", "Huda"), stars=1, small="Huda has 3 and Saad has 1"),
    story("cmp", E(6, "+", 2, 8, 2), "Mona has 6 cars. Bilal has 2 more cars than Mona. Find how many cars Bilal has.", "how many cars Bilal has", "cars", "Bilal has {n} cars.", names=("Mona", "Bilal"), stars=1, small="Mona has 2, Bilal has 2 more"),
    story("cmp", E(14, "−", 5, 9, 2), "Asma has 14 dates. Khalid has 5 fewer dates than Asma. Find how many dates Khalid has.", "how many dates Khalid has", "dates", "Khalid has {n} dates.", names=("Khalid", "Asma"), fewer_than=True, stars=2, small="Asma has 3, Khalid has 1 fewer"),
    pairs(3, "Sara has 3 more pencils than Omar. How many pencils could each child have?", "Sara", "Omar", 4, "In this problem Sara has 3 more pencils than Omar. We choose the numbers.", "more"),
    story("cmp", E(9, "+", 8, 17, 2), "Maha has 9 stamps. Rami has 8 more stamps than Maha. Find how many stamps Rami has.", "how many stamps Rami has", "stamps", "Rami has {n} stamps.", names=("Maha", "Rami"), stars=2, extra=True, small="Maha has 2, Rami has 1 more"),
    story("cmp", E(16, "−", 9, 7, 2), "There are 16 apples and 9 oranges. Find how many fewer oranges there are than apples.", "how many fewer oranges there are than apples", "fewer oranges", "There are {n} fewer oranges than apples.", names=("Oranges", "Apples"), stars=2, extra=True, small="5 apples and 3 oranges"),
    tricky(),
    pairs(5, "Hamad has 5 fewer dates than Noor. How many dates could each child have?", "Noor", "Hamad", 6, "In this problem Hamad has 5 fewer dates than Noor. We choose the numbers.", "fewer", extra=True),
]
YOUDO[4]["note"]["watch"] = "Writing 1 (takes away). Response: “Who has more? Add the extra piece.”"
EXIT = exits([
    story("cmp", E(13, "−", 6, 7, 2), "Ali has 13 marbles. Maryam has 6 marbles. Find how many more marbles Ali has than Maryam.", "how many more marbles Ali has than Maryam", "more marbles", "Ali has {n} more marbles than Maryam.", names=("Maryam", "Ali"), wide=True),
    story("cmp", E(8, "+", 4, 12, 2), "Dana has 8 beads. Omar has 4 more beads than Dana. Find how many beads Omar has.", "how many beads Omar has", "beads", "Omar has {n} beads.", names=("Dana", "Omar"), wide=True),
], "Draws 2 bars that start together and finds the missing one.")

L = dict(
    id="G1_Word_problems_how_many_more_how_many_fewer", warm_h=30, check_h=46,
    tools=["barmodel", "cube", "numberline", "tenframe"],
    grade="Grade 1", title="Word problems: how many more, how many fewer",
    ican="I can compare 2 numbers in a story.",
    ccss="1.OA.A.1", wrm="Custom CCSS lesson · compare stories",
    intro=dict(vocab=[("more", "a bigger number"), ("fewer", "a smaller number"), ("difference", "the extra piece")],
               svg=cmp("Ali", 6, "Sara", 9, diff=3, W=330, lw=84),
               rule="Draw 2 bars that start together. Which bar is longer? The extra piece is the difference.",
               stem="___ has ___ more than ___. ___ has ___ fewer than ___."),
)
L["guide"] = guide(
    one="Draw 2 bars that start together and ask which is longer. The extra piece of the long bar is the difference: “Sara has 4 more stickers than Ali.”",
    dnm="ask who has more before you add or subtract. The word “more” does not always mean add.",
    model="2 bars, one under the other, that start together. 2 cube towers side by side.",
    avoid="Key word rules. Stories where some come or go away: that was an earlier lesson. Numbers over 20.",
    strands=["doubles (fluency)", "compare numbers (last month)", "tens and ones (last week)", "add three numbers (last week)"],
    checks=["2 more red dots.", "11 − 4 = 7.", "8 + 5 = 13."],
    gate="if a student cannot find how many more in 2 rows of dots, match counters 1 with 1 first.",
    vocab=[("more", "a bigger number"), ("fewer", "a smaller number"), ("difference", "the extra piece")],
    words=["“Who has more?”", "“Which bar is longer?”", "“How big is the extra piece?”"],
    routine="Read, Circle, Draw, Write, Solve. The class echoes the story two times and says who has more.",
    route=["The difference is missing: 9 − 5 = ?.", "The long bar is missing: 8 + 3 = ?.", "The short bar is missing: 12 − 4 = ?."],
    ido_watch=["<b>Adds 9 and 5:</b> “Do we want all the stickers, or only the extra piece?”", "<b>Gives the total for how many more:</b> “How many of Sara's stickers have no partner?”"],
    talk="Partner A says who has more. Partner B draws the 2 bars. Both point to the ?.",
    wedo_watch=["<b>Reads fewer as more:</b> “Fewer: is Rashid's bar longer or shorter?”", "<b>Bars do not start together:</b> “Line up the starts, then look at the ends.”"],
    stuck="Make 2 cube towers. Line up the bottoms. Break off the extra cubes and count them.",
    indep="Check every student's first ★ problem within 2 minutes. Keep cubes and a number line to 20 on the tables. Read each story aloud.",
    skip="Protect: the ★ and ★★ stories. Leave Huda and Zain until more and fewer are secure.",
    exits=["13 − 6 = 7: finds the difference.", "8 + 4 = 12: adds the extra piece to find the long bar."],
    show="Show 13 + 6 = 19 for Ali and Maryam. “Is it right? How do you know?” (No: we want only the extra piece, 13 − 6 = 7.)",
    stems="“___ has ___ more than ___.” “___ has ___ fewer than ___.” “The difference is ___.”",
    support="Cubes in 2 colors, 2 paper strips, a number line to 20.",
)
L["guide_src"] = "Our custom guide (Guide D format) · 1.OA.A.1"; L["guide_url"] = ""
L["student_intro"] = "In this lesson we will find how many more and how many fewer."
L["learn_guide"] = gdn(intro="In this part we learn to draw 2 bars that start together.", point="The extra piece of the long bar is the difference. Sara has 3 more than Ali. Ali has 3 fewer than Sara.",
                       ell="Hold 2 towers. Point up for “more”, down for “fewer” and to the extra cubes for “difference”.", student="“Sara has 3 more than Ali. Ali has 3 fewer than Sara.” Rehearse: choral, partner, on your own.",
                       tier2="Build 2 towers, 9 and 6. Match them. Break off the extra 3.", watch="Students who count all the cubes. Response: “Point to only the extra cubes.”")
assemble(L, dict(prereq=PRE, ido=IDO, wedo=WEDO, youdo=YOUDO, exit=EXIT), *map(list, WU[:4]), "Read every box aloud. Give 2 ten frames for boxes 1 and 4 and rods for boxes 2 and 3.")
L["_warm"] = WU[4]
L["_learn"] = dict(echo="The bars start together. / The *extra piece* / is the difference. | Sara has [3] more. / Ali has [3] fewer.", tier="Smaller: 3 cubes and 2 cubes first. Ask, which is more?")
L["_g3"] = dict(title=("Today we find how many more and how many fewer.", "Which is more, 9 or 5?", "9 is more.", "Says 5: mixes up more and fewer."),
                warm=("Do all 4 boxes on your own, then we check.", "What is 7 + 7?", "Box 2: writes <, looking at the ones first."), warmcheck=("Let's check each box together.", "How many tens does 64 have?", "Box 4: writes 10 and forgets the 6."),
                pre=("Show me what you already know about comparing.", "Which row has more dots?", "5: writes 6, counting all the red dots."), precheck=("Check off each answer that matches.", "What is 11 − 4?", "6: writes 15, adding."),
                learn=("The 2 bars must start together.", "Who has more, Sara or Ali?", "Sara has more.", "Says Ali: reads the first name only."),
                youcheck=("Mark your own work with a colored pen.", "Who had more in problem 3?", "Adds when the story asks for the difference."))
import defs._wordprob as WP  # noqa: E402
WP.learn(L, "g1", "Read, Circle, Draw, Write, Solve.<br>Which bar is longer?<br>The extra piece is the difference.")
WP.vpics(L)
