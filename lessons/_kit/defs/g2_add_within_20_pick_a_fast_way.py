"""Grade 2 · Add within 20: pick a fast way (2.OA.B.2: fluently add and subtract within 20 using mental strategies).
Custom CCSS lesson Tim asked for on 25 Dec 2026. It goes after Bonds to 20 and Near doubles and before Add 1s across a
10. Three fast ways: make 10 when a number is close to 10, use a double when the numbers are close to each other, count
on when 1 number is small. First each way with a picture, then the student picks. More than one way can be fast, so a
pick problem never marks a way that works as wrong."""
from defs._facts20 import *  # noqa: F401,F403
from defs._facts20 import _tf
import svg

WU = warm(w_bond(8), w_tens(7, 4), w_count(35, 5), w_cmp(63, 36))
PRE = [pre_part(7, 2),
       check('<p class="big">10 + 6 =</p>', "16", "10 + 6 = ___",
             dict(intro="In this problem we add 10 and 6.", point="10 and 6 ones is 16. We can see it on 2 ten frames.", steps=["Start at 10.", "6 more: 16."], say="“10 and 6 more?”", ell="Frame: “10 and 6 is 16.”", tier2="Fill 1 ten frame. Put 6 on the next one.", watch="Writing 106. Response: “10 and 6 more is sixteen: 16.”", stuck="Gate: practice 10 and some more on ten frames first."),
             S(["Fill 1 ten frame.", "Put 6 more on the next frame.", "Say: 10 and 6 is 16."], ["Draw 1 full frame and 6 dots."], "“10 and 6 more is 16.”", [TENF(10, 6)]), [TENF(10, 6), NL(0, 20, [10, 16, "+6"], marks=[10]), PW("?", [10, 6])], show_card(16, TENF(10, 6), "10 + 6"),
             dict(goal="We find: 10 + 6 = ?", steps=["Start at 10.", "Count on 6: 11, 12, 13, 14, 15, 16.", "So 10 + 6 = 16."], why="10 and 6 ones make 16.", say=["10 and 6 is 16."], answer="10 + 6 = 16."),
             "10 and some ones / make a *teen number*. | 10 + 6 = [16].", "Smaller: 10 + 1 first. Then 10 + 6.", calc_=True),
       check('<p class="big">7 + 7 =</p>', "14", "7 + 7 = ___",
             dict(intro="In this problem we find double 7.", point="7 + 7 is a double: 2 parts that are the same. Double 7 is 14.", steps=["7 and 7 more.", "7 + 3 is 10. 4 more is 14."], say="“What is double 7?”", ell="Frame: “Double 7 is 14.”", tier2="Make 2 towers of 7. Count them all.", watch="Writing 13 or 15. Response: “Make 10: 7 and 3. How many more?”"),
             S(["Make 2 towers of 7 cubes.", "Put them together: 14."], ["Draw 2 rows of 7 dots."], "“Double 7 is 14.”", [TENF(7, 7)]), [TENF(7, 7), CNT(14, 7), PW("?", [7, 7])], show_card(14, TENF(7, 7), "7 + 7"),
             dict(goal="We find: 7 + 7 = ?", steps=["7 + 7 is a double.", "7 and 3 make 10. 4 more.", "So 7 + 7 = 14."], why="Both parts are the same.", say=["Double 7 is 14."], answer="7 + 7 = 14."),
             "7 and the *same again*. | Double 7 is [14].", "Smaller: double 3 first. Then double 7.", calc_=True)]
IDO = [add_fast(9, 5, "ten"), add_fast(6, 7, "near"), add_fast(2, 9, "on")]
IDO[0]["prob"]["notes"] = "SAY: “9 is close to 10.” ASK: “What does 9 need?” (1) Take 1 from the 5. 10 and 4 is 14."
IDO[1]["prob"]["notes"] = "SAY: “6 and 7 are close to each other.” ASK: “Which double can help?” (double 6) 12 and 1 more is 13."
IDO[2]["prob"]["notes"] = "SAY: “2 is a small number.” ASK: “Which number do we start with?” (9, the bigger one) 10, 11."


def omar():
    r = add_fast(8, 6, "ten")
    r["prob"].update(prompt="Omar adds 8 + 6. Omar says: “8 + 2 = 10 and 10 + 6 = 16.” Circle True or False.", svg=None, work=TF + fr("8 + 6 = {B}"), a="False · 8 + 6 = 14")
    r["note"].update(intro="In this problem we check how Omar adds 8 and 6.", point="Omar used 2 of the 6 to make 10, so only 4 are left. 10 + 4 = 14.", steps=["8 + 2 = 10. This is right.", "2 of the 6 are used. 4 are left.", "10 + 4 = 14.", "Circle False. Write 14."], watch="Circling True. Response: “Omar used 2 of the 6. How many are left?”")
    r["steps"] = dict(goal="We decide: is Omar right?", steps=["8 + 2 = 10. Omar used 2 of the 6.", "6 is 2 and 4, so 4 are left.", "Add only the 4 that are left: 10 + 4.", "So circle False. 8 + 6 = 14."], why="Omar added all of the 6 again. 2 were used already.", say=["8 and 2 make 10.", "4 are left.", "10 + 4 = 14."], answer="False. 8 + 6 = 14.", pics=r["steps"]["pics"])
    r["echo"] = "Omar used 2 / to *make 10*. / Then 4 are left. | 10 + 4 = [14]. / Omar is [not right]."; r["tier"] = "Give the split: 6 is 2 and 4 is written. Ask, how many are left after we make 10?"
    r["np"] = word_card(["true", "false"], "false", TENF(8, 6)); r["g3"] = ("Omar made 10 first, so let's check the next step.", "How many are left from the 6?", None, "Agrees with Omar: adds all 6 to 10.")
    return r


WEDO = [add_fast(8, 5, "ten"), add_fast(8, 7, "near"), add_fast(9, 7, "ten", hint=False), omar()]


def ring():
    T = TENF(9, 3)
    return custom("Which facts are fast with make 10? Circle 2.", None, '<p class="choices">' + "".join(f'<span class="ch">{t}</span>' for t in ("9 + 3", "5 + 5", "8 + 4", "2 + 3")) + "</p>", "9 + 3 and 8 + 4",
        dict(intro="In this problem we look for numbers that are close to 10.", point="9 and 8 are close to 10, so 9 + 3 and 8 + 4 are fast with make 10. 5 + 5 is a double. 2 + 3 does not reach 10.", steps=["Look for 9 or 8.", "9 + 3: 9 needs 1.", "8 + 4: 8 needs 2.", "Circle 9 + 3 and 8 + 4."], tell="“Look for a number close to 10.”", student="“9 is close to 10. 8 is close to 10.”",
             ell="Point to 10 on a number line. “Close to” means near.", tier2="Put each fact on ten frames. Which first frame is almost full?", watch="Circling 5 + 5. Response: “5 + 5 is 10 already. It is a double.”", reveals="Looks at the numbers before picking a way."),
        S(["Build each fact on ten frames.", "Look at the first frame.", "Is it almost full?"], ["Draw a dot on 9, 8, 5 and 2 on a number line.", "Ring the numbers next to 10."], "“9 and 8 are close to 10.”", [T]), [T, TENF(8, 4), NL(0, 20, marks=[8, 9, 10])], dict(mode="tap", card="word", choices=["9 + 3", "5 + 5", "8 + 4", "2 + 3"], answers=["9 + 3", "8 + 4"], prompt="Tap the 2 facts that are fast with make 10.", correct_when="Taps 9 + 3 and 8 + 4.", tool=T),
        dict(goal="We decide: which facts are fast with make 10?", steps=["Look for a number close to 10.", "9 needs 1 more. 8 needs 2 more.", "5 + 5 is a double. 2 + 3 is too small to reach 10.", "So circle 9 + 3 and 8 + 4."], why="Make 10 is fast when a number needs only 1 or 2 more.", say=["9 is close to 10.", "8 is close to 10."], answer="9 + 3 and 8 + 4.",
             pics=dict(see=[["Which numbers are close to 10?", {"k": "line", "lo": 0, "hi": 10, "step": 1, "lab": 1, "ring": [8, 9]}], ["Look at 9 + 3. Can we fill the first frame fast?", _tf(9, 3)], ["Look at 8 + 4. Can we fill the first frame fast?", _tf(8, 4)]], keep=[0, 1, 2, {"k": "gk", "p": [["opt", [["9 + 3", "now"], ["5 + 5", "dim"], ["8 + 4", "now"], ["2 + 3", "dim"]], {"per": 4}]]}])),
        "Look for a number / *close to 10*. | [9] + 3 and [8] + 4 / are fast with make 10.", "Fewer: choose between 9 + 3 and 2 + 3 first. Then look at the other 2.", ("Look for a number that is close to 10.", "Which numbers are close to 10?", None, "Circles 5 + 5, because it makes 10."), stars=2, extra=True)


def write_two(prompt, lines, a, intro, point, steps, watch, sup, best, words, ways, echo, tier, g, pics, extra=False):
    """an open problem: write 2 facts of one kind. Any facts that fit are right."""
    return custom(prompt, None, fr(lines) + fr(lines), f"More than one answer. {a}",
        dict(intro=intro, point=point, steps=steps, tell="“Many facts are right. Pick 2 you know.”", student=words, ell="Read the task aloud. Show 1 fact that fits and 1 that does not.", tier2="Build it with cubes first. Then write it.", watch=watch, reveals="Knows when this way is fast."),
        sup, best, dict(mode="build", prompt=ways, correct_when="Builds 2 facts that fit and says each one.", tool=best[0]), pics, echo, tier, g, stars=3, wide=True, **(dict(extra=True) if extra else {}))


NEAR2 = write_two("Write 2 near doubles. Then add.", "{B} + {B} = {B}", "One way: 4 + 5 = 9 and 8 + 9 = 17.", "In this problem we write our own near doubles.", "A near double has 2 numbers that are 1 apart: 3 + 4, 4 + 5, 8 + 9. Any near double is right.",
    ["Pick a number.", "Write the next number after it.", "Use the double to add.", "Do it again."], "Writing a double, like 5 + 5. Response: “A near double has 2 numbers that are 1 apart.”",
    S(["Make 2 towers that are the same.", "Put 1 more cube on 1 tower.", "Write the fact."], ["Draw 2 rows of dots. Put 1 extra dot in 1 row."], "“My 2 numbers are 1 apart.”", [TENF(4, 5)]), [{"k": "dotcards", "n": 9, "layout": "domino", "parts": [4, 5]}, TENF(4, 5), CNT(9, 5)], "“___ and ___ are 1 apart.”", "Build 2 near doubles with cube towers.",
    "A *near double* has / 2 numbers 1 apart. | One way: / 4 + [5] = [9].", "Give the first step: 4 is written. Student writes the next number and adds.", ("There is more than one right answer here.", "Which 2 numbers are 1 apart?", "Facts like 4 + 5 = 9 and 8 + 9 = 17", "Writes a double, like 5 + 5."),
    dict(goal="We find: 2 near doubles.", steps=["Pick a number. We pick 4.", "Write the next number: 5.", "Double 4 is 8. Count on 1.", "So one near double is 4 + 5 = 9. Another is 8 + 9 = 17."], why="The 2 numbers are 1 apart, so a double helps.", say=["4 and 5 are 1 apart.", "Double 4 is 8.", "1 more is 9."], answer="One way: 4 + 5 = 9 and 8 + 9 = 17.",
         pics=dict(make=[["Make 2 rows that are the same. You pick how many.", {"k": "gk", "p": [["col", ["cu", [[4, "r"]], {}], ["cu", [[4, "y"]], {}]]]}], ["Put 1 more in 1 row. Now it is a near double.", {"k": "gk", "p": [["col", ["cu", [[4, "r"]], {}], ["cu", [[4, "y"], [1, "g"]], {}]]]}]],
                   see=[["Pick a number. We pick 4. What number comes next?", {"k": "line", "lo": 0, "hi": 10, "step": 1, "lab": 1, "ring": [4]}], ["4 and 5 are 1 apart. Which double helps?", {"k": "gk", "p": [["col", ["cu", [[4, "r"]], {}], ["cu", [[4, "y"], [1, "g"]], {}]]]}], ["Double 4 is 8. Count on 1. Where do we stop?", {"k": "line", "lo": 5, "hi": 11, "step": 1, "lab": 1, "jumps": [[8, 9, "+1"]], "ring": [8], "ask": [9]}]], keep=[0, 1, 2, {"k": "eq", "rows": ["4 + 5 = 9", "8 + 9 = 17"]}])))
NINE2 = write_two("Write 2 facts with a 9. Make 10 to add.", "9 + {B} = {B}", "One way: 9 + 2 = 11 and 9 + 8 = 17.", "In this problem we write our own facts with a 9.", "9 needs 1 to make 10. So 9 + 2 is 10 + 1, and 9 + 8 is 10 + 7. Any number from 2 to 10 works.",
    ["9 needs 1 to make 10.", "Pick a number to add. Take 1 from it.", "10 and the rest is the answer.", "Do it again."], "Writing 1 too many, like 9 + 8 = 18. Response: “9 took 1. How many are left?”",
    S(["Put 9 counters on a ten frame.", "Pick a number for the next frame.", "Move 1 to fill the first frame. Read it."], ["Draw a number line. Jump 1 from 9 to 10. Jump the rest."], "“9 and 1 make 10. The rest is left.”", [TENF(9, 8)]), [TENF(9, 8), NL(0, 20, [9, 10, "+1"], [10, 17, "+7"]), PW(8, [1, 7])], "“9 and 1 make 10. 10 and ___ is ___.”", "Build 2 facts with 9 counters on a ten frame.",
    "9 needs 1 / to *make 10*. | One way: / 9 + 8 is 10 and 7. / 9 + 8 = [17].", "Give the first step: 9 + 2 is written. Student makes 10 and adds. Then student picks a number.", ("There is more than one right answer here.", "What does 9 need to make 10?", "Facts like 9 + 2 = 11 and 9 + 8 = 17", "Writes 1 too many: adds the whole number to 10."),
    dict(goal="We find: 2 facts with a 9.", steps=["9 needs 1 to make 10.", "Pick a number. We pick 8. 8 is 1 and 7.", "9 + 1 = 10. Then 7 more.", "So one fact is 9 + 8 = 17. Another is 9 + 2 = 11."], why="9 takes 1 from the other number, so the answer is 10 and the rest.", say=["9 and 1 make 10.", "8 is 1 and 7.", "10 and 7 is 17."], answer="One way: 9 + 8 = 17 and 9 + 2 = 11.",
         pics=dict(make=[["Put 9 red counters on a ten frame. How many more fill it?", {"k": "gk", "p": [["tf", 9, 0]]}], ["Pick a number for the next frame. We pick 8.", _tf(9, 8)], ["Move 1 to fill the first frame. 10 and how many?", _tf(9, 8, 1)]],
                   see=[["9 needs how many to make 10?", {"k": "gk", "p": [["tf", 9, 0]]}], ["We pick 8. Break 8 into 1 and the rest.", {"k": "gk", "p": [["pw", "8", ["1", "?"]]]}], ["Jump to 10. Then jump 7 more. Where do we stop?", {"k": "line", "lo": 8, "hi": 18, "step": 1, "lab": 1, "jumps": [[9, 10, "+1"], [10, 17, "+7"]], "ring": [9], "ask": [17]}]], keep=[0, 1, 2, {"k": "eq", "rows": ["9 + 8 = 17", "9 + 2 = 11"]}])), extra=True)
YOUDO = [
    add_fast(9, 4, "ten", stars=1), add_fast(5, 6, "near", stars=1), add_fast(3, 9, "on", hint=False, stars=2), NEAR2,
    add_fast(8, 3, "ten", stars=1, extra=True), add_fast(2, 7, "on", stars=1, extra=True), add_fast(5, 8, "ten", hint=False, stars=2, extra=True), ring(), NINE2,
]
YOUDO[2]["note"]["intro"] = "In this problem 1 number is small and 1 is close to 10."
EXIT = exits([add_fast(9, 6, "ten", wide=True), add_fast(8, 9, "near", wide=True)], "Uses a fast way, not counting all.")

L = dict(
    id="G2_Add_within_20_pick_a_fast_way", warm_h=30, check_h=46,
    tools=["tenframe", "numberline", "partwhole", "dotcards"],
    grade="Grade 2", title="Add within 20: pick a fast way",
    ican="I can look at 2 numbers and pick a fast way to add.",
    ccss="2.OA.B.2", wrm="Custom CCSS lesson · fast ways to add within 20",
    intro=dict(vocab=[("make 10", "fill the ten first"), ("double", "2 parts that are the same"), ("count on", "start at the bigger number")],
               svg=two_frames(8, 4, cell=40),
               rule="Close to 10: make 10. Close to each other: use a double. 1 small number: count on.",
               stem="I see ___, so I ___. ___ + ___ = ___."),
)
L["guide"] = guide(
    one="Look at both numbers before you add. Close to 10: make 10. Close to each other: use a double. 1 small number: count on: “9 and 1 make 10. 10 and 4 is 14.”",
    dnm="more than one way can be fast. Ask “How did you do it?” and accept every way that works.",
    model="2 ten frames for make 10, 2 rows of dots for a double, a number line for count on.",
    avoid="Counting all from 1. Telling students there is only 1 right way. Numbers over 20.",
    strands=["bonds to 10 (fluency)", "tens and ones (last week)", "count in 5s (last month)", "compare numbers (last month)"],
    checks=["2 and 5 make 7.", "10 + 6 = 16.", "Double 7 is 14."],
    gate="if a student cannot say 10 + 6 fast, practice 10 and some more on ten frames first.",
    vocab=[("make 10", "fill the ten first"), ("double", "2 parts that are the same"), ("count on", "start at the bigger number")],
    words=["“What do you see first?”", "“What does 9 need to make 10?”", "“Which double can help?”"],
    routine="Look at both numbers. Pick a way. Add. Say how you did it. Ask who did it another way.",
    route=["9 + 5: close to 10, make 10.", "6 + 7: close to each other, use double 6.", "2 + 9: 1 small number, count on from 9."],
    ido_watch=["<b>Adds the whole number to 10:</b> “9 took 1 from the 5. How many are left?”", "<b>Counts all from 1:</b> “Hold 9 in your head. Count on.”"],
    talk="Partner A says what they see first. Partner B says a way. Both add and compare.",
    wedo_watch=["<b>Agrees with Omar:</b> “Omar used 2 of the 6. How many are left?”", "<b>Forgets the 1 more:</b> “Double 7 is 14. Is it 7 + 7 or 7 + 8?”"],
    stuck="Build both numbers on 2 ten frames. Fill the first frame.",
    indep="Check every student's first ★ problem within 2 minutes. Keep ten frames and a number line to 20 on the tables. Read each task aloud.",
    skip="Protect: the ★ problems, 1 for each way. Leave the ★★★ problems until make 10 is secure.",
    exits=["9 + 6 = 15: makes 10 first.", "8 + 9 = 17: uses double 8 and 1 more."],
    show="Show 9 + 6 = 16. “Is it right? How do you know?” (No: 9 takes 1 from the 6, so 5 are left. 10 + 5 = 15.)",
    stems="“___ is close to 10, so I make 10.” “Double ___ is ___.” “I start at ___ and count on.”",
    support="Ten frames, counters in 2 colors, a number line to 20, cubes.",
)
L["guide_src"] = "Our custom guide (Guide D format) · 2.OA.B.2"; L["guide_url"] = ""
L["student_intro"] = "In this lesson we will look at 2 numbers and pick a fast way to add."
L["learn_guide"] = gdn(intro="In this part we learn 3 fast ways to add.", point="Close to 10: make 10. Close to each other: use a double. 1 small number: count on. 8 + 4 is 8 + 2 + 2.",
                       ell="Give each way a hand sign: 10 fingers for make 10, 2 fists for a double, 1 finger tapping for count on.", student="“8 is close to 10, so I make 10. 8 + 4 = 12.” Rehearse: choral, partner, on your own.",
                       tier2="Teach only make 10 today. Use ten frames for every problem.", watch="Students who count all from 1. Response: “Hold 8 in your head. What does 8 need?”")
assemble(L, dict(prereq=PRE, ido=IDO, wedo=WEDO, youdo=YOUDO, exit=EXIT), *map(list, WU[:4]), "Read every box aloud. Give a ten frame for box 1, rods for boxes 2 and 4 and a hundred square for box 3.")
L["_warm"] = WU[4]
L["_learn"] = dict(echo="Look at *both numbers*. / Then pick a fast way. | 8 is close to [10]. / 8 + 4 = [12].", tier="Fewer: teach only make 10 first. Add doubles and counting on another day.")
L["_g3"] = dict(title=("Today we look at 2 numbers and pick a fast way.", "Which number is close to 10, 9 or 3?", "9 is close to 10.", "Says 3: does not know the bonds to 10."),
                warm=("Do all 4 boxes on your own, then we check.", "What is 8 + 2?", "Box 2: writes 47, putting the ones first."), warmcheck=("Let's check each box together.", "How many more each time in box 3?", "Box 3: writes 51, counting in 1s after 50."),
                pre=("Show me the facts that help today.", "What is double 7?", "5: writes 9, adding."), precheck=("Check off each answer that matches.", "What is 10 + 6?", "6: writes 106."),
                learn=("Look at both numbers before you add.", "What does 8 need to make 10?", "8 needs 2.", "Counts all from 1."),
                youcheck=("Mark your own work with a colored pen.", "Which way was fast for you?", "Adds the whole second number to 10."))
