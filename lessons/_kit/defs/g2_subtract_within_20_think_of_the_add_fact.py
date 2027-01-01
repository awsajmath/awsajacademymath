"""Grade 2 · Subtract within 20: think of the add fact (2.OA.B.2: fluently add and subtract within 20 using mental
strategies; 1.OA.B.4: subtraction as a missing part). Custom CCSS lesson Tim asked for on 25 Dec 2026. It goes right
after Add within 20: pick a fast way, so the add facts are fresh. 13 − 8: think 8 and what make 13? The whole and the
parts stay the same, so 1 add fact gives the subtract fact."""
from defs._facts20 import *  # noqa: F401,F403

WU = warm(w_bond(6), w_count(40, 10), w_tens(8, 3), w_cmp(29, 92))
PRE = [pre_part(10, 7), pre_add(8, 4),
       check(wq("Circle the whole.", bm(15, [9, 6], W=300)) + '<p class="choices">' + "".join(f'<span class="ch">{n}</span>' for n in (9, 6, 15)) + "</p>", "15", "Circle the whole in the bar model: 9, 6 or 15.",
             dict(intro="In this problem we find the whole in a bar model.", point="The whole is all of it: the long bar on top. 9 and 6 are the parts.", steps=["Look at the long bar.", "It is all of it.", "Circle 15."], say="“Which number is all of it?”", ell="Sweep your hand along the top bar for “whole”.", tier2="Make a tower of 15: 9 red and 6 yellow. Which number tells all of them?", watch="Circling 9. Response: “9 is one part. Which bar is as long as both parts?”"),
             S(["Make a tower of 9 red and 6 yellow cubes.", "Count all of them: 15."], ["Draw the bar. Shade the long bar on top."], "“15 is the whole. 9 and 6 are the parts.”", [BARPW(15, [9, 6])]), [BARPW(15, [9, 6]), PW(15, [9, 6]), TENF(9, 6)], dict(mode="hold_up", card="number", choices=[9, 6, 15], answer=15, prompt="Show the number that is the whole.", correct_when="Shows 15.", tool=BARPW(15, [9, 6])),
             dict(goal="We find: the whole in the bar model.", steps=["The long bar on top is all of it.", "9 and 6 are the parts.", "So the whole is 15."], why="9 and 6 make 15.", say=["The top bar is the whole.", "The whole is 15."], answer="The whole is 15."),
             "The *whole* is / the long bar on top. | The whole is [15]. / 9 and 6 are the parts.", "Smaller: a bar with 3 on top and parts 2 and 1 first. Then 15.")]
IDO = [sub_think(13, 8), sub_think(11, 9), sub_think(16, 7)]
IDO[0]["prob"]["notes"] = "SAY: “13 is the whole. 8 is one part.” ASK: “8 and what make 13?” (5) So 13 − 8 = 5."
IDO[1]["prob"]["notes"] = "SAY: “9 is close to 11, so this is fast.” ASK: “9 and what make 11?” (2) So 11 − 9 = 2."
IDO[2]["prob"]["notes"] = "SAY: “Which add fact do you know with 7 and 16?” 7 + 9 = 16, so 16 − 7 = 9."


def which():
    e = Eq(6, "+", 8, 14, 1); T = e.bartool(); P0 = eq_pics(e)
    return custom("Which add fact helps with 14 − 6? Circle it.", None, '<p class="choices"><span class="ch">6 + 8 = 14</span><span class="ch">14 + 6 = 20</span></p>' + fr("14 − 6 = {B}"), "6 + 8 = 14 · 14 − 6 = 8",
        dict(intro="In this problem we pick the add fact that helps.", point="14 is the whole and 6 is one part. 6 + 8 = 14 has the same whole and the same part, so it helps.", steps=["The whole is 14.", "One part is 6.", "Look for the fact with 14 as the total: 6 + 8 = 14.", "So 14 − 6 = 8."], say="“Which fact has 14 as the whole?”", student="“6 and 8 make 14, so 14 take away 6 is 8.”",
             ell="Frame: “The whole is ___.”", tier2="Make a tower of 14: 6 red and 8 yellow. Read the add fact. Take off the 6.", watch="Circling 14 + 6 = 20. Response: “Is 14 the whole or a part?”"),
        S(["Make a tower of 14 cubes: 6 red and 8 yellow.", "Say 6 + 8 = 14.", "Take off the 6 red cubes: 8 are left."], ["Draw the bar: 14 on top, 6 and ? below."], "“Same whole, same parts.”", [T]), [T, e.pwtool(), e.line()], show_card(8, T, "14 − 6"),
        dict(goal="We decide: which add fact helps with 14 − 6?", steps=["14 is the whole. 6 is one part.", "In 14 + 6 = 20 the whole is 20. It does not help.", "In 6 + 8 = 14 the whole is 14. It helps.", "So 6 + 8 = 14 and 14 − 6 = 8."], why="The helping fact has the same whole and the same part.", say=["14 is the whole.", "6 and 8 make 14.", "14 − 6 = 8."], answer="6 + 8 = 14 helps. 14 − 6 = 8.",
             pics=dict(make=P0["make"], see=[["Look at the bar. Which number is the whole?", P0["see"][0][1]], ["Look at 14 + 6 = 20. Is 14 the whole here?", {"k": "bar", "rows": [{"parts": [[14, "14", "b"], [6, "6", "y"]], "top": "20"}]}], ["Look at 6 + 8 = 14. Is 14 the whole here?", {"k": "bar", "rows": [{"parts": [[6, "6", "b"], [8, "8", "y"]], "top": "14"}]}]], keep=[0, 1, 2, [P0["keep"][3][0], {"k": "eq", "rows": ["6 + 8 = 14", "14 − 6 = 8"]}]])),
        "The helping fact / has the *same whole*. | 6 + 8 = 14, / so 14 − 6 = [8].", "Smaller: 5 − 2 first. Which helps, 2 + 3 = 5 or 5 + 2 = 7?", ("14 is the whole in this problem.", "Which fact has 14 as the whole?", None, "Circles 14 + 6 = 20: uses 14 as a part."))


def joke(w, p, wrong, who, **kw):
    n = w - p; r = sub_think(w, p); T = r["best"][0]
    r["prob"].update(prompt=f"{who} says: “{w} − {p} = {wrong}, because {p} + {wrong} = {w}.” Circle True or False.", svg=None, work=TF + fr(f"{w} − {p} = {{B}}"), a=(f"False · {w} − {p} = {n}" if wrong != n else f"True · {w} − {p} = {n}"), **kw)
    ok = wrong == n
    r["note"].update(intro=f"In this problem we check what {who} says about {w} − {p}.", point=(f"{p} + {wrong} is {p+wrong}, not {w}. {p} and {n} make {w}, so {w} − {p} = {n}." if not ok else f"{p} and {n} make {w}, so {w} − {p} = {n}. {who} used the add fact."), steps=[f"Check the add fact: {p} + {wrong} = {p+wrong}.", f"Is it {w}? {'Yes' if ok else 'No'}.", f"{p} and {n} make {w}.", f"Circle {'True' if ok else 'False'}. Write {n}."], tell="“Check the add fact first.”",
                     watch=f"Circling {'False' if ok else 'True'} with no check. Response: “What is {p} + {wrong}?”", reveals="Uses the add fact to check a subtract fact.")
    bar = eq_pics(Eq(p, "+", n, w, 1))
    r["steps"] = dict(goal=f"We decide: is {who} right?", steps=[f"The whole is {w}. One part is {p}.", f"Check the add fact: is {p} + {wrong} the same as {w}?", f"Start at {p}. Count on to {w}.", f"So circle {'True' if ok else 'False'}. {p} + {n} = {w} and {w} − {p} = {n}."], why="The add fact shows if the subtract fact is right.", say=[f"{p} and {n} make {w}.", f"{w} − {p} = {n}.", f"{who} is {'right' if ok else 'not right'}."], answer=f"{'True' if ok else 'False'}. {w} − {p} = {n}.",
                      pics=dict(make=bar["make"], see=[[f"The whole is {w}. One part is {p}.", bar["see"][0][1]], [f"What is {p} + {wrong}? Is it {w}?", [bar["see"][0][1], {"k": "eq", "rows": [f"{p} + {wrong} = ?"]}]], bar["see"][2]], keep=[0, 1, 2, [bar["keep"][3][0], {"k": "eq", "rows": [f"{p} + {n} = {w}", f"{w} − {p} = {n}"]}]]))
    r["echo"] = f"Check with / the *add fact*. | {p} + [{n}] = {w}. / {who} is [{'right' if ok else 'not right'}]."; r["tier"] = f"Fewer: find {p} + {wrong} only. Ask, is it {w}?"
    r["np"] = word_card(["true", "false"], "true" if ok else "false", T); r["g3"] = ("Check the add fact first.", f"What is {p} + {wrong}?", None, f"Does not check {p} + {wrong}.")
    return r


WEDO = [sub_think(12, 5), sub_think(15, 9), which(), joke(17, 9, 8, "Hamad")]


def open_sub():
    T = CNT(15)
    return custom("Write 2 subtract facts with the answer 6. Use numbers to 20.", None, fr("{B} − {B} = 6") + fr("{B} − {B} = 6"), "More than one answer. One way: 14 − 8 = 6 and 10 − 4 = 6.",
        dict(intro="In this problem we write our own subtract facts.", point="Pick a part, add 6 to find the whole, then subtract the part: 8 + 6 = 14, so 14 − 8 = 6. Many facts are right.", steps=["Pick a part.", "Add 6. That is the whole.", "Write whole − part = 6.", "Do it again."], tell="“Start with an add fact with 6.”", student="“___ and 6 make ___, so ___ take away ___ is 6.”",
             ell="Read the task aloud. Show 1 fact that fits: 7 − 1 = 6.", tier2="Make a tower of 6 yellow cubes. Put some red cubes on it. Write the fact.", watch="Writing a fact with 6 in the wrong place, like 6 − 2. Response: “6 must be the answer.”", reveals="Uses add facts to make subtract facts."),
        S(["Make a tower of 6 yellow cubes.", "Put some red cubes on it. Count them all.", "Take off the red cubes: 6 are left."], ["Draw a bar with a part of 6. Pick the other part."], "“___ and 6 make ___.”", [BARPW("?", ["?", 6])]), [BARPW("?", ["?", 6]), NL(0, 20, [6, 14, "+8"]), PW("?", ["?", 6])], dict(mode="build", prompt="Build 2 towers that leave 6 when you take a part away.", correct_when="Builds 2 facts with 6 left and says each one.", tool=T),
        dict(goal="We find: 2 subtract facts with the answer 6.", steps=["Pick a part. We pick 8.", "8 and 6 make the whole.", "Take the 8 away from the whole. 6 is left.", "So one fact is 14 − 8 = 6. Another is 10 − 4 = 6."], why="The add fact gives the whole. Then we take away the part we picked.", say=["8 and 6 make 14.", "14 − 8 = 6."], answer="One way: 14 − 8 = 6 and 10 − 4 = 6.",
             pics=dict(make=[["Put 6 yellow counters. This is the part that is left.", {"k": "gk", "p": [["cu", [[6, "y"]], {"lab": "6"}]]}], ["Pick another part. We pick 8 blue. How many in all?", {"k": "gk", "p": [["row", ["cu", [[8, "b"]], {"lab": "8"}], ["cu", [[6, "y"]], {"lab": "6"}], {"gap": 40}]]}], ["Take the blue counters away. What is left?", {"k": "gk", "p": [["row", ["cu", [[8, "b"]], {"x": 8, "lab": "take away 8"}], ["cu", [[6, "y"]], {"lab": "?"}], {"gap": 40}]]}]],
                       see=[["One part is 6. Pick the other part. We pick 8.", {"k": "bar", "rows": [{"parts": [[8, "8", "b"], [6, "6", "y"]], "top": "?"}]}], ["8 + 6 = ? Find the whole.", {"k": "line", "lo": 7, "hi": 15, "step": 1, "lab": 1, "jumps": [[i, i + 1, str(i - 7)] for i in range(8, 14)], "ring": [8], "ask": [14]}], ["The whole is 14. Take away 8. What is left?", [{"k": "bar", "rows": [{"parts": [[8, "8", "b"], [6, "?", "y"]], "top": "14"}]}, {"k": "eq", "rows": ["14 − 8 = ?"]}]]], keep=[0, 1, 2, {"k": "eq", "rows": ["14 − 8 = 6", "10 − 4 = 6"]}])),
        "Start with / an *add fact* with 6. | 8 + 6 = 14, / so [14] − [8] = 6.", "Give the first step: 8 + 6 = 14 is written. Student writes the subtract fact. Then student picks a part.", ("There is more than one right answer here.", "What is one add fact with 6?", "Facts like 14 − 8 = 6 and 10 − 4 = 6", "Writes a fact where 6 is not the answer."), stars=3)


def family():
    return custom("9 + 5 = 14. Write 2 subtract facts with the same numbers.", bm(14, [9, 5], W=540), fr("{B} − {B} = {B}") + fr("{B} − {B} = {B}"), "14 − 9 = 5 · 14 − 5 = 9",
        dict(intro="In this problem 1 add fact gives 2 subtract facts.", point="14 is the whole. Take away one part and the other part is left: 14 − 9 = 5 and 14 − 5 = 9.", steps=["The whole is 14.", "Take away 9: 5 is left.", "Take away 5: 9 is left."], tell="“Start both facts with the whole.”", student="“14 take away 9 is 5. 14 take away 5 is 9.”", ell="Point to each number on the bar as you say it.", tier2="Make a tower of 9 red and 5 yellow. Take off the red. Put it back. Take off the yellow.",
             watch="Writing 9 − 5 = 4. Response: “Start with the whole. Which number is the whole?”", reveals="Knows both subtract facts from 1 add fact."),
        S(["Make a tower of 9 red and 5 yellow cubes.", "Take off the 9 red: 5 are left. Put them back.", "Take off the 5 yellow: 9 are left."], ["Draw the bar: 14 on top, 9 and 5 below. Cover one part."], "“Start with the whole. Take away 1 part.”", [BARPW(14, [9, 5])]), [BARPW(14, [9, 5]), PW(14, [9, 5]), TENF(9, 5)], dict(mode="say", prompt="Say 2 subtract facts with 14, 9 and 5.", frame="14 take away ___ is ___.", correct_when="Says 14 − 9 = 5 and 14 − 5 = 9.", tool=BARPW(14, [9, 5])),
        dict(goal="We find: 2 subtract facts with 14, 9 and 5.", steps=["14 is the whole. 9 and 5 are the parts.", "Take away one part. The other part is left.", "Take away the other part.", "So 14 − 9 = 5 and 14 − 5 = 9."], why="The whole and the parts stay the same.", say=["14 is the whole.", "14 − 9 = 5.", "14 − 5 = 9."], answer="14 − 9 = 5 and 14 − 5 = 9.",
             pics=dict(make=[["Put 9 blue and 5 yellow counters. The whole is 14.", {"k": "gk", "p": [["row", ["cu", [[9, "b"]], {"lab": "9"}], ["cu", [[5, "y"]], {"lab": "5"}], {"gap": 40}]]}], ["Take away the 9 blue counters. What is left?", {"k": "gk", "p": [["row", ["cu", [[9, "b"]], {"x": 9}], ["cu", [[5, "y"]], {"lab": "?"}], {"gap": 40}]]}], ["Put them back. Take away the 5 yellow counters. What is left?", {"k": "gk", "p": [["row", ["cu", [[9, "b"]], {"lab": "?"}], ["cu", [[5, "y"]], {"x": 5}], {"gap": 40}]]}]],
                       see=[["Look at the bar. Which number is the whole?", {"k": "bar", "rows": [{"parts": [[9, "9", "b"], [5, "5", "y"]], "top": "14"}]}], ["Take away 9. Which part is left?", [{"k": "bar", "rows": [{"parts": [[9, "9", "b"], [5, "?", "y"]], "top": "14"}]}, {"k": "eq", "rows": ["14 − 9 = ?"]}]], ["Take away 5. Which part is left?", [{"k": "bar", "rows": [{"parts": [[9, "?", "b"], [5, "5", "y"]], "top": "14"}]}, {"k": "eq", "rows": ["14 − 5 = ?"]}]]], keep=[0, 1, 2, {"k": "eq", "rows": ["14 − 9 = 5", "14 − 5 = 9"]}])),
        "Start with / the *whole*: 14. | 14 − 9 = [5]. / 14 − 5 = [9].", "Smaller: 3 + 2 = 5 first. Write 5 − 3 and 5 − 2. Then 14.", ("Start both facts with the whole.", "Which number is the whole?", None, "Writes 9 − 5 = 4: does not start with the whole."), stars=3, extra=True)


YOUDO = [
    sub_think(11, 6, stars=1), sub_think(12, 9, stars=1), sub_think(13, 4, hint=False, stars=2), open_sub(),
    sub_think(14, 7, stars=1, extra=True), sub_think(17, 8, hint=False, stars=2, extra=True), sub_think(15, 8, hint=False, stars=2, extra=True), joke(12, 7, 6, "Lina", stars=3, extra=True), family(),
]
EXIT = exits([sub_think(13, 9, wide=True), sub_think(16, 8, wide=True)], "Uses an add fact to subtract.")

L = dict(
    id="G2_Subtract_within_20_think_of_the_add_fact", warm_h=30, check_h=46,
    tools=["barmodel", "numberline", "partwhole", "counters"],
    grade="Grade 2", title="Subtract within 20: think of the add fact",
    ican="I can use an add fact to subtract.",
    ccss="2.OA.B.2", wrm="Custom CCSS lesson · use add facts to subtract within 20",
    intro=dict(vocab=[("whole", "all of it"), ("part", "one piece of the whole"), ("add fact", "2 parts and the total")],
               svg=Eq(9, "+", 3, 12, 1).bar(W=420, h=54),
               rule="12 − 9: think 9 and what make 12? 9 + 3 = 12, so 12 − 9 = 3.",
               stem="___ and ___ make ___, so ___ take away ___ is ___."),
)
L["guide"] = guide(
    one="To subtract, think of the add fact with the same whole: “8 and 5 make 13, so 13 − 8 = 5.”",
    dnm="the first number in a subtract fact is the whole. The helping add fact has that number as its total.",
    model="The bar model: the whole on top, the 2 parts below. A number line to count on when the fact is not known yet.",
    avoid="Counting back 1 by 1 for big jumps. Numbers over 20.",
    strands=["bonds to 10 (fluency)", "count in 10s (last month)", "tens and ones (last week)", "compare numbers (last month)"],
    checks=["7 and 3 make 10.", "8 + 4 = 12.", "The whole is 15."],
    gate="if a student cannot name the whole in a bar model, practice whole and parts with cubes first.",
    vocab=[("whole", "all of it"), ("part", "one piece of the whole"), ("add fact", "2 parts and the total")],
    words=["“Which number is the whole?”", "“8 and what make 13?”", "“Which add fact helps?”"],
    routine="Find the whole. Say “___ and what make ___?” Say the add fact. Then say the subtract fact.",
    route=["13 − 8: 8 and 5 make 13.", "11 − 9: 9 is close to 11, so only 2 more.", "16 − 7: 7 and 9 make 16."],
    ido_watch=["<b>Adds the 2 numbers:</b> “Is 13 the whole or a part?”", "<b>Counts back and loses count:</b> “Count on from 8 to 13.”"],
    talk="Partner A says the subtract fact as a question: “8 and what make 13?” Partner B says the add fact. Swap.",
    wedo_watch=["<b>Circles 14 + 6 = 20:</b> “Which fact has 14 as the total?”", "<b>Does not check Hamad:</b> “What is 9 + 8?”"],
    stuck="Build the whole with cubes in 2 colors. Cover the part you do not know.",
    indep="Check every student's first ★ problem within 2 minutes. Keep cubes and a number line to 20 on the tables. Read each task aloud.",
    skip="Protect: the ★ problems with a bar. Leave the ★★★ problems until 1 add fact gives 1 subtract fact.",
    exits=["13 − 9 = 4: thinks 9 and 4 make 13.", "16 − 8 = 8: uses the double."],
    show="Show 13 − 9 = 5. “Is it right? How do you know?” (No: 9 + 5 = 14. 9 and 4 make 13.)",
    stems="“___ and ___ make ___.” “So ___ take away ___ is ___.”",
    support="Cubes in 2 colors, a blank bar model, a number line to 20.",
)
L["guide_src"] = "Our custom guide (Guide D format) · 2.OA.B.2"; L["guide_url"] = ""
L["student_intro"] = "In this lesson we will use add facts we know to subtract."
L["learn_guide"] = gdn(intro="In this part we learn that 1 add fact helps us subtract.", point="12 is the whole. 9 and 3 are the parts. 9 + 3 = 12, so 12 − 9 = 3.",
                       ell="Point to the whole, then to each part, as you say the add fact and the subtract fact.", student="“9 and 3 make 12, so 12 take away 9 is 3.” Rehearse: choral, partner, on your own.",
                       tier2="Use a tower of 12 cubes: 9 red, 3 yellow. Say the add fact. Take off the red cubes.", watch="Students who count back 9 times. Response: “9 and what make 12?”")
assemble(L, dict(prereq=PRE, ido=IDO, wedo=WEDO, youdo=YOUDO, exit=EXIT), *map(list, WU[:4]), "Read every box aloud. Give a ten frame for box 1, a hundred square for box 2 and rods for boxes 3 and 4.")
L["_warm"] = WU[4]
L["_learn"] = dict(echo="The *add fact* helps. / 9 and what make 12? | 9 + [3] = 12. / So 12 − 9 = [3].", tier="Smaller: 5 cubes first, 3 red and 2 yellow. Say 3 + 2 = 5, then 5 − 3 = 2.")
L["_g3"] = dict(title=("Today we use add facts to help us subtract.", "In a subtract fact, is the first number the whole?", "Yes, it is the whole.", "Says no: thinks it is a part."),
                warm=("Do all 4 boxes on your own, then we check.", "What is 6 + 4?", "Box 2: writes 61, counting in 1s after 60."), warmcheck=("Let's check each box together.", "How many tens does 83 have?", "Box 4: writes >, looking at the ones first."),
                pre=("Show me the facts that help today.", "What goes with 7 to make 10?", "5: writes 17, adding."), precheck=("Check off each answer that matches.", "What is 8 + 4?", "7: circles 9, a part."),
                learn=("Say the add fact first, then the subtract fact.", "What goes with 9 to make 12?", "3, because 9 + 3 = 12.", "Writes 21, adding 12 and 9."),
                youcheck=("Mark your own work with a colored pen.", "Which add fact helped you?", "Counts back and loses count."))
