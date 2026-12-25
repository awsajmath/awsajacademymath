"""Grade 1 · Find the missing number within 20 (1.OA.D.8: find the missing number in an addition or subtraction
equation). Custom CCSS lesson Tim asked for on 25 Dec 2026 (mockup /mnt/project-files/last-choices/5-missing-lessons.png).
It goes before Missing number problems, which starts with 2 sides to balance. Here there is 1 number sentence: put the
numbers on a bar model, look for the ?. The whole is missing: add the parts. A part is missing: count on from the part
to the whole. Every place of the missing number, also with the answer first (5 = ? − 3)."""
from defs._facts20 import *  # noqa: F401,F403
import svg


WARM4 = [
    calc("10 + 4 =", "14", "Add 10 and some more", "fluency"),
    Wm(wq("How many counters?", two_frames(10, 6), "{B}"), "16", "Count the counters on the 2 ten frames.", "Count to 20", "last term"),
    Wm(wq("Write &lt;, &gt; or =.", None, "47 {B} 74"), "<", "47 ___ 74", "Compare numbers", "last month"),
    calc("5 + 3 + 5 =", "13", "Add three numbers", "last week"),
]
WNOTES = [
    W("In this box we add 10 and 4.", ["Start with the full ten frame: 10.", "4 more: 14."], "10 and some ones make a teen number.", "Frame: “10 and 4 make 14.”", "Fill 1 ten frame. Put 4 counters on the next one.",
      "Writing 104. Response: “10 and 4 more is fourteen: 14.”", [TENF(10, 4)], S(["Fill 1 ten frame with 10 counters.", "Put 4 more on the next frame.", "Say: 10 and 4 is 14."], ["Draw 1 full frame and 4 dots."], "“10 and 4 more is 14.”", [TENF(10, 4)])),
    W("In this box we count to 16.", ["The first frame is full: 10.", "Count on 6: 11, 12, 13, 14, 15, 16."], "A full ten frame is 10, so we count on from 10.", "Frame: “10 and 6 make 16.”", "Touch the full frame and say 10. Touch each yellow counter and count on.",
      "Counting from 1 and losing the place. Response: “The full frame is 10. Count on.”", [TENF(10, 6)], S(["Build 16 with counters on 2 ten frames.", "Say 10 for the full frame.", "Count on: 11 to 16."], ["Ring the full frame. Write 10. Count on."], "“10, then 11, 12, 13, 14, 15, 16.”", [TENF(10, 6)])),
    W("In this box we compare 47 and 74.", ["47 has 4 tens. 74 has 7 tens.", "4 tens is less than 7 tens.", "Write <."], "Look at the tens first. The number with fewer tens is less.", "Frame: “47 is less than 74.”", "Build 4 rods and 7 rods. Which has fewer?",
      "Writing >. Response: “Point to the tens: 4 tens or 7 tens?”", [{"k": "compare", "a": 47, "b": 74}], S(["Build 47 and 74 with rods and cubes.", "Line up the rods.", "Say which has fewer tens."], ["Draw 4 sticks and 7 sticks."], "“4 tens is less than 7 tens.”", [{"k": "compare", "a": 47, "b": 74}])),
    W("In this box we add 3 numbers.", ["Look for a double or a ten: 5 + 5 = 10.", "10 + 3 = 13."], "We can add in any order, so we make 10 first.", "Frame: “5 and 5 make 10. 3 more is 13.”", "Hold up 5 and 5 fingers, then 3 more.",
      "Writing 10. Response: “You added 5 and 5. Now add the 3.”", [TENF(10, 3)], S(["Put 5, 3 and 5 cubes in 3 groups.", "Put the 5 and the 5 together: 10.", "Add 3 more: 13."], ["Ring the 2 fives. Write 10. Count on 3."], "“Make 10 first. Then 3 more.”", [TENF(10, 3)])),
]
CMPT = {"k": "compare", "a": 47, "b": 74}
WBEST = [[TENF(10, 4), NL(0, 20, [10, 14, "+4"], marks=[10]), PW("?", [10, 4])], [TENF(10, 6), CNT(16), NL(0, 20, [10, 16, "+6"], marks=[10])],
         [CMPT, {"k": "pvchart", "digits": 47, "cols": ["T", "O"]}, NL(40, 80, marks=[47, 74], step=1)], [TENF(10, 3), CNT(13), NL(0, 20, [10, 13, "+3"], marks=[10])]]
WNP = [show_card(14, TENF(10, 4), "10 + 4"), show_card(16, TENF(10, 6), "how many counters"),
       dict(mode="hold_up", card="word", choices=["<", "=", ">"], answer="<", prompt="Show the sign card: greater than, less than or equal to.", correct_when="Shows <.", tool=CMPT), show_card(13, TENF(10, 3), "5 + 3 + 5")]

E = Eq
PRE = [
    check(f'Find the missing part.{vis(svg.part_whole(8, [5, None], r=30, gap=30))}', "3", "The whole is 8. One part is 5. Find the other part.",
          dict(intro="In this problem we find the missing part of 8.", point="5 and 3 make 8, so the missing part is 3.", steps=["The whole is 8.", "One part is 5.", "Count on: 6, 7, 8. That is 3."], say="“5 and what make 8?”",
               ell="Frame: “5 and ___ make 8.”", tier2="Use 8 cubes: 5 red, the rest yellow. Count the yellow cubes.", watch="Writing 13 (adds). Response: “8 is the whole. Find the part.”", stuck="Gate: practice part-whole with cubes first."),
          S(["Put 8 cubes in a row: 5 red, then yellow.", "Count the yellow cubes: 3."], ["Draw the part-whole circles: 8 on top, 5 and ? below.", "Count on from 5 to 8."], "“5 and what make 8? 5 and 3 make 8.”", [PW(8, [5, "?"])]),
          [PW(8, [5, "?"]), CNT(8), BARPW(8, [5, "?"])], show_card(3, PW(8, [5, "?"]), "the missing part"),
          dict(goal="We find: the missing part of 8.", steps=["The whole is 8. One part is 5.", "Start at 5. Count on to 8.", "So the missing part is 3. 5 + 3 = 8."], why="5 and 3 make 8.", say=["5 and 3 make 8.", "The missing part is 3."], answer="5 + 3 = 8. The missing part is 3."),
          "The whole is 8. / One part is 5. / I find the *missing part*. | 5 and [3] / make 8.", "Smaller: whole 5, one part 4 first. Then whole 8, one part 5."),
    check('<p class="big">8 + 6 =</p>', "14", "8 + 6 = ___",
          dict(intro="In this problem we add 8 and 6.", point="8 needs 2 to make 10. 6 is 2 and 4. 10 and 4 is 14.", steps=["Make 10: 8 + 2.", "4 more: 14."], say="“What does 8 need to make 10?”", ell="Frame: “8 and 6 make 14.”", tier2="Use two ten frames.",
               watch="Writing 13. Response: “Start at 8. Count on 6: 9, 10, 11, 12, 13, 14.”"),
          S(["Put 8 red counters on a ten frame and 6 yellow on the next.", "Move 2 yellow counters to fill the first frame.", "10 and 4 is 14."], ["Draw a number line. Jump 2 to 10, then 4 to 14."], "“Make 10 first. 10 and 4 is 14.”", [TENF(8, 6)]),
          [TENF(8, 6), NL(0, 20, [8, 10, "+2"], [10, 14, "+4"]), PW("?", [8, 6])], show_card(14, TENF(8, 6), "8 + 6"),
          dict(goal="We find: 8 + 6 = ?", steps=["Start at 8.", "8 and 2 make 10. 6 is 2 and 4.", "10 and 4 more is 14.", "So 8 + 6 = 14."], why="We made 10 first. 10 and 4 make 14.", say=["8 and 2 make 10.", "6 is 2 and 4.", "10 and 4 is 14."], answer="8 + 6 = 14."),
          "8 needs 2 / to *make 10*. / 6 is 2 and 4. | 8 + 2 = 10. / 10 + 4 = [14].", "Give the split: 6 is 2 and 4 is written. Student does 8 + 2, then 10 + 4.", calc_=True),
    check(wq("Is it true? Circle True or False.", None) + '<p class="big">9 = 4 + 5</p>' + TF, "True", "Is it true? 9 = 4 + 5",
          dict(intro="In this problem the total comes first.", point="= means the same as. 9 is the same as 4 + 5, so it is true.", steps=["4 + 5 is 9.", "Both sides are 9.", "Circle True."], say="“= means the same as.”", ell="Read it aloud: “9 is the same as 4 and 5.”",
               tier2="Make a tower of 9. Make a tower of 4 and 5. Are they the same height?", watch="Circling False because the total is first. Response: “Are both sides the same amount?”"),
          S(["Make a tower of 9 cubes.", "Make a tower of 4 red and 5 yellow cubes.", "Stand them side by side: the same."], ["Draw a bar: 9 on top, 4 and 5 below. They are the same length."], "“9 is the same as 4 + 5.”", [BARPW(9, [4, 5])]),
          [PW(9, [4, 5]), BARPW(9, [4, 5]), TENF(4, 5)], word_card(["true", "false"], "true", PW(9, [4, 5])),
          dict(goal="We decide: is 9 = 4 + 5 true or false?", steps=["= means the same as.", "4 + 5 is 9. Both sides are 9.", "So 9 = 4 + 5 is true. Circle True."], why="Both sides are the same amount. The total can come first.", say=["= means the same as.", "4 + 5 = 9.", "It is true."], answer="True. 4 + 5 is 9.",
               pics=dict(see=[["Look at the = sign. It means the same as.", {"k": "gk", "p": [["bal", "9", "4 + 5", 0]]}], ["Put 4 and 5 together. Is it the same as 9?", {"k": "bar", "rows": [{"parts": [[4, "4", "b"], [5, "5", "y"]], "top": "9"}]}]], w=[0, 1, 1])),
          "= means / *the same as*. | 4 + 5 = [9]. / 9 = 4 + 5 is [true].", "Smaller: 3 = 2 + 1 first. Then 9 = 4 + 5."),
]
IDO = [
    missing(E(8, "+", 3, 11, 1)),
    missing(E(12, "−", 5, 7, 1)),
    missing(E(13, "−", 4, 9, 0)),
]
IDO[0]["prob"]["notes"] = "SAY: “11 is the whole. 8 is one part.” ASK: “8 and what make 11?” Count on: 9, 10, 11. That is 3 jumps."
IDO[1]["prob"]["notes"] = "SAY: “12 is all of it. Some go away. 7 are left.” ASK: “Is the ? the whole or a part?” (a part) 7 and 5 make 12."
IDO[2]["prob"]["notes"] = "SAY: “The ? comes first. 4 go away and 9 are left.” The whole is missing, so add the parts: 9 + 4 = 13."
WEDO = [
    missing(E(9, "+", 5, 14, 1), pic="line", prompt="Count on from 9 to 14.", wide=True),
    missing(E(7, "+", 6, 13, 0)),
    missing(E(15, "−", 7, 8, 1)),
    missing(E(11, "−", 5, 6, 0)),
]
OPEN12 = custom("What could the missing numbers be?", dots(12), fr("{B} + {B} = 12"), "More than one answer. One way: 5 + 7 = 12.",
    dict(intro="In this problem 12 is the whole and the 2 parts are missing. There is more than one answer.", point="12 is the whole. Any 2 parts that make 12 are right: 10 + 2, 9 + 3, 8 + 4, 7 + 5, 6 + 6.",
         steps=["The whole is 12.", "Pick 1 part. Write it.", "Count on from that part to 12.", "Write the other part. Check: do the parts make 12?"], tell="“Pick a part you like. Then find the other part.”", student="“___ and ___ make 12.”",
         ell="“Could be” means there is more than one right answer. Frame: “___ and ___ make 12.”", tier2="Give a tower of 12 cubes. The student breaks it into 2 parts and writes them.",
         watch="Writing 12 in a box and stopping. Response: “12 is the whole. Break it into 2 parts.”", reveals="Knows that 1 whole can have many pairs of parts."),
    S(["Make a tower of 12 cubes.", "Break it into 2 parts.", "Count each part. Break it in a new place."], ["Draw a bar: 12 on top. Draw a line to make 2 parts.", "Write a number in each part."], "“12 is the whole. My parts are ___ and ___.”", [BARPW(12, ["?", "?"])]),
    [CNT(12), BARPW(12, ["?", "?"]), NL(0, 20, marks=[12])], dict(mode="build", prompt="Break a tower of 12 cubes into 2 parts.", correct_when="Makes 2 parts that make 12, and shows how many in each part.", tool=CNT(12)),
    dict(goal="We find: 2 numbers that make 12.", steps=["The whole is 12.", "Pick a number for the first part.", "Count on from that number to 12. That is the other part.", "So one way is 5 + 7 = 12. There are more ways."], why="Many pairs of parts make 12.", say=["The whole is 12.", "5 and 7 make 12.", "There is more than one way."], answer="One way: 5 + 7 = 12. Other ways: 10 + 2, 9 + 3, 8 + 4, 6 + 6.",
         pics=dict(make=[["Put out 12 counters. This is the whole.", {"k": "gk", "p": [["cu", [[12, "b"]], {"lab": "12"}]]}], ["Break them into 2 parts. You choose where.", {"k": "gk", "p": [["row", ["cu", [[5, "b"]], {"lab": "?"}], ["cu", [[7, "y"]], {"lab": "?"}], {"gap": 50}]]}], ["Count each part. Can you break them in a new place?", {"k": "gk", "p": [["row", ["cu", [[8, "b"]], {"lab": "?"}], ["cu", [[4, "y"]], {"lab": "?"}], {"gap": 50}]]}]],
                   see=[["12 is the whole. The 2 parts are missing.", {"k": "bar", "rows": [{"parts": [[6, "?", "b"], [6, "?", "y"]], "top": "12"}]}], ["Pick 1 part. We pick 5.", {"k": "bar", "rows": [{"parts": [[5, "5", "b"], [7, "?", "y"]], "top": "12"}]}],
                        ["5 and what make 12? Count the jumps.", {"k": "line", "lo": 4, "hi": 13, "step": 1, "lab": 1, "jumps": [[i, i + 1, ""] for i in range(5, 12)], "ring": [5, 12]}]], keep=[0, 1, 2, [{"k": "bar", "rows": [{"parts": [[5, "5", "b"], [7, "7", "y"]], "top": "12"}]}, {"k": "eq", "rows": ["5 + 7 = 12"]}]])),
    "12 is the *whole*. / Many parts / make 12. | One way: / [5] and [7] make 12.", "Smaller: ? + ? = 5 first, with 5 cubes. Then 12.", ("There is more than one right answer here.", "What is one part you could pick?", "Numbers that make 12, like 5 and 7", "Thinks only one answer is right."), stars=3, wide=True)
SIDE = dict(goal="We decide: is Rami right?", steps=["The whole is 14. One part is 6.", "20 is more than the whole. A part cannot be more than the whole.", "Start at 6. Count on to 14.", "So Rami is not right. 6 + 8 = 14. The missing number is 8."], why="Rami added the 2 numbers. The ? is a part, so it is less than 14.", say=["14 is the whole.", "6 and 8 make 14.", "Rami is not right."], answer="No. 6 + 8 = 14. The missing number is 8.")
_r = eq_pics(E(6, "+", 8, 14, 1)); SIDE["pics"] = dict(make=_r["make"], see=[["Rami writes 20. Look at the bar. The whole is 14.", _r["see"][0][1]], ["The ? is a part. Can a part be more than the whole?", _r["see"][1][1]], _r["see"][2]], keep=[0, 1, 2, _r["keep"][3]])
RAMI = custom("6 + ? = 14. Rami says: “The missing number is 20.” Is Rami right?", E(6, "+", 8, 14, 1).bar(), fr(pick("yes", "no")) + fr("6 + {B} = 14"), "no · 6 + 8 = 14",
    dict(intro="In this problem we check what Rami says.", point="14 is the whole. A part is never more than the whole, so 20 cannot be right. 6 and 8 make 14.", steps=["The whole is 14.", "Can a part be 20? No.", "Count on from 6 to 14: 8 jumps.", "Circle no. Write 8."], tell="“Is the ? the whole or a part?”", student="“Rami is not right. 6 and 8 make 14.”",
         ell="Frame: “Rami is not right because ___ is the whole.”", tier2="Make a tower of 14. Break off 6. Count the rest.", watch="Circling yes. Response: “14 is all of it. Can one part be 20?”", reveals="Knows a part is less than the whole. Skip if overloaded."),
    S(["Make a tower of 14 cubes.", "Break off 6 cubes.", "Count the rest: 8."], ["Draw the bar: 14 on top, 6 and ? below.", "Jump from 6 to 14: 8 jumps."], "“A part is less than the whole. 6 and 8 make 14.”", [E(6, "+", 8, 14, 1).bartool()]),
    [E(6, "+", 8, 14, 1).bartool(), E(6, "+", 8, 14, 1).line(), E(6, "+", 8, 14, 1).pwtool()], word_card(["yes", "no"], "no", E(6, "+", 8, 14, 1).bartool(), "Show yes or no: is Rami right?"),
    SIDE, "14 is the *whole*. / A part is / less than the whole. | 6 and [8] make 14. / Rami is [not right].", "Smaller: 2 + ? = 5 first. Ask, can the missing part be 7?", ("Rami added the 2 numbers, so let's check.", "Can a part be more than the whole?", "no · 6 + 8 = 14", "Agrees with Rami: adds 14 and 6."), stars=3, extra=True)
OPEN14 = custom("What could the missing numbers be?", dots(14), fr("14 − {B} = {B}"), "More than one answer. One way: 14 − 5 = 9.",
    dict(intro="In this problem 14 is the whole and the 2 parts are missing. There is more than one answer.", point="14 is the whole. The 2 missing numbers are parts that make 14: 14 − 4 = 10, 14 − 5 = 9, 14 − 6 = 8, 14 − 7 = 7.",
         steps=["The whole is 14.", "Pick how many go away.", "Find how many are left.", "Check: do the 2 parts make 14?"], tell="“Pick a number to take away. Then find what is left.”", student="“14 take away ___ is ___.”", ell="“Could be” means there is more than one right answer.",
         tier2="Give a tower of 14 cubes. The student breaks off a part and writes both parts.", watch="Writing 2 parts that do not make 14. Response: “Put the parts back together. Is it 14?”", reveals="Knows that 1 whole can have many pairs of parts."),
    S(["Make a tower of 14 cubes.", "Break off some cubes. Count them.", "Count what is left."], ["Draw a bar: 14 on top. Draw a line to make 2 parts.", "Write a number in each part."], "“14 is the whole. My parts are ___ and ___.”", [BARPW(14, ["?", "?"])]),
    [CNT(14), BARPW(14, ["?", "?"]), NL(0, 20, marks=[14])], dict(mode="build", prompt="Break some cubes off a tower of 14.", correct_when="Shows how many go away and how many are left.", tool=CNT(14)),
    dict(goal="We find: 2 numbers that fit 14 − ? = ?.", steps=["The whole is 14.", "Pick how many go away.", "The rest are left. The 2 parts make 14.", "So one way is 14 − 5 = 9. There are more ways."], why="The 2 parts always make 14.", say=["The whole is 14.", "5 and 9 make 14.", "14 − 5 = 9."], answer="One way: 14 − 5 = 9. Other ways: 14 − 4 = 10, 14 − 6 = 8, 14 − 7 = 7.",
         pics=dict(make=[["Put out 14 counters. This is the whole.", {"k": "gk", "p": [["cu", [[14, "b"]], {"lab": "14"}]]}], ["Move some away. You choose how many.", {"k": "gk", "p": [["row", ["cu", [[5, "b"]], {"lab": "go away: ?"}], ["cu", [[9, "y"]], {"lab": "left: ?"}], {"gap": 50}]]}], ["Count each part. Can you find a new way?", {"k": "gk", "p": [["row", ["cu", [[6, "b"]], {"lab": "go away: ?"}], ["cu", [[8, "y"]], {"lab": "left: ?"}], {"gap": 50}]]}]],
                   see=[["14 is the whole. The 2 parts are missing.", {"k": "bar", "rows": [{"parts": [[7, "?", "b"], [7, "?", "y"]], "top": "14"}]}], ["Pick how many go away. We pick 5.", {"k": "bar", "rows": [{"parts": [[5, "5", "b"], [9, "?", "y"]], "top": "14"}]}],
                        ["5 and what make 14? Count the jumps.", {"k": "line", "lo": 4, "hi": 15, "step": 1, "lab": 1, "jumps": [[i, i + 1, ""] for i in range(5, 14)], "ring": [5, 14]}]], keep=[0, 1, 2, [{"k": "bar", "rows": [{"parts": [[5, "5", "b"], [9, "9", "y"]], "top": "14"}]}, {"k": "eq", "rows": ["14 − 5 = 9"]}]])),
    "14 is the *whole*. / Many parts / make 14. | One way: / 14 − [5] = [9].", "Smaller: 5 − ? = ? first, with 5 cubes. Then 14.", ("There is more than one right answer here.", "How many could go away?", "Parts that make 14, like 14 − 5 = 9", "Writes 2 parts that do not make 14."), stars=3, wide=True, extra=True)
YOUDO = [
    missing(E(7, "+", 3, 10, 1), stars=1),
    missing(E(11, "−", 2, 9, 1), stars=1),
    missing(E(8, "−", 3, 5, 0), flip=True, stars=2, intro="In this problem the ? is in the middle: 5 = ? − 3."),
    OPEN12,
    missing(E(10, "+", 6, 16, 1), stars=1, extra=True),
    missing(E(8, "+", 9, 17, 0), stars=2, extra=True),
    missing(E(15, "−", 7, 8, 0), stars=2, extra=True),
    RAMI,
    OPEN14,
]
EXIT = [missing(E(9, "+", 3, 12, 1)), missing(E(16, "−", 6, 10, 0))]
for r in EXIT:
    r["tier"] = "Exit: no change to the task. Read it aloud; answer by pointing or saying."
    r["note"]["tier2"] = "Read it aloud. Allow cubes. No prompting."; r["note"]["reveals"] = "Decides if the ? is the whole or a part, then finds it."

L = dict(
    id="G1_Find_the_missing_number_within_20", warm_h=30, check_h=46,
    tools=["barmodel", "numberline", "partwhole", "tenframe"],
    grade="Grade 1", title="Find the missing number within 20",
    ican="I can find the missing number in an add or subtract sentence.",
    ccss="1.OA.D.8", wrm="Custom CCSS lesson · the missing number in one number sentence",
    intro=dict(vocab=[("whole", "all of it"), ("part", "one piece of the whole"), ("missing number", "the number we find")],
               svg=E(8, "+", 5, 13, 1).bar(W=420, h=54),
               rule="A part is missing: count on from the part to the whole. The whole is missing: add the parts.",
               stem="___ and ___ make ___. The missing number is ___."),
)
L["guide"] = guide(
    one="Put the numbers on a bar model and look for the ?. A part is missing: count on from the part to the whole. The whole is missing: add the parts: “8 and 3 make 11. The missing number is 3.”",
    dnm="find the whole first. In 12 − ? = 7 the whole is 12. In ? − 4 = 9 the whole is missing.",
    model="The bar model (whole on top, parts below), then a number line to count on. Cubes to check.",
    avoid="Two sides to balance (10 + 6 = 12 + ?): that is the next lesson. Numbers over 20.",
    strands=["add 10 and some more (fluency)", "count to 20 (last term)", "compare numbers (last month)", "add three numbers (last week)"],
    checks=["5 and 3 make 8.", "8 + 6 = 14.", "True: 9 is the same as 4 + 5."],
    gate="if a student cannot find the missing part of 8, practice part-whole with cubes first.",
    vocab=[("whole", "all of it"), ("part", "one piece of the whole"), ("missing number", "the number we find")],
    words=["“Which number is the whole?”", "“Is the ? the whole or a part?”", "“8 and what make 11?”"],
    routine="Find the whole. Draw the bar. Point to the ?. Count on, or add. Check with the number sentence.",
    route=["8 + ? = 11: a part is missing, count on.", "12 − ? = 7: a part is missing, count on from 7.", "? − 4 = 9: the whole is missing, add the parts."],
    ido_watch=["<b>Adds the 2 numbers every time:</b> “Which number is the whole? Is the ? less than the whole?”", "<b>Sees − and takes away:</b> “In ? − 4 = 9, 4 went away and 9 are left. How many at first?”"],
    talk="Partner A points to the whole. Partner B points to the ? and says “whole” or “part”. Then find the number together.",
    wedo_watch=["<b>Counts the start number as 1 jump:</b> “Start at 9. The first jump lands on 10.”", "<b>Thinks the total must come last:</b> “= means the same as.”"],
    stuck="Build the whole with cubes. Break off the part you know. Count the other part.",
    indep="Check every student's first ★ problem within 2 minutes. Keep cubes and a number line to 20 on the tables. Read each problem aloud.",
    skip="Protect: the ★ and ★★ problems with a bar. Leave Rami until whole and part are secure.",
    exits=["9 + 3 = 12: a part is missing, counts on.", "16 − 6 = 10: the whole is missing, adds the parts."],
    show="Show 7 + ? = 10 with 17 written in the box. “Is it right? How do you know?” (No: 10 is the whole. 7 and 3 make 10.)",
    stems="“The whole is ___.” “___ and ___ make ___.” “The missing number is ___.”",
    support="Cubes in 2 colors, a ten frame, a number line to 20, a blank bar model to write on.",
)
L["guide_src"] = "Our custom guide (Guide D format) · 1.OA.D.8"; L["guide_url"] = ""
L["student_intro"] = "In this lesson we will find the missing number in a number sentence."
L["learn_guide"] = gdn(intro="In this part we learn to find the whole and the parts first.", point="A part is missing: count on from the part to the whole. The whole is missing: add the parts.",
                       ell="Point to the top bar for “whole” and to one piece for “part”. Students echo each word and point.", student="“8 and 5 make 13. The missing number is 5.” Rehearse: choral, partner, on your own.",
                       tier2="Make the bar with real cubes. Break it into 2 parts and put it back together.", watch="Students who add the 2 numbers they see. Response: “Which number is all of it?”")
assemble(L, dict(prereq=PRE, ido=IDO, wedo=WEDO, youdo=YOUDO, exit=EXIT), WARM4, WNOTES, WBEST, WNP, "Read every box aloud. Give 2 ten frames for boxes 1, 2 and 4 and rods for box 3.")
L["_warm"] = dict(
    steps=[dict(goal="We find: 10 + 4 = ?", steps=["Start at 10.", "Count on 4: 11, 12, 13, 14.", "So 10 + 4 = 14."], why="10 and 4 ones make 14.", say=["10 and 4 make 14.", "10 + 4 = 14."], answer="10 + 4 = 14."),
           dict(goal="We find: how many counters?", steps=["The first ten frame is full: 10.", "Count on: 11, 12, 13, 14, 15, 16.", "So there are 16 counters."], why="10 and 6 more make 16.", say=["The full frame is 10.", "10 and 6 is 16."], answer="There are 16 counters."),
           dict(goal="We decide: <, > or = for 47 and 74.", steps=["47 has 4 tens. 74 has 7 tens.", "4 tens is less than 7 tens.", "So 47 < 74."], why="The number with fewer tens is less.", say=["Compare the tens first.", "47 is less than 74."], answer="47 < 74."),
           dict(goal="We find: 5 + 3 + 5 = ?", steps=["Make 10 first: 5 + 5 = 10.", "Count on 3: 11, 12, 13.", "So 5 + 3 + 5 = 13."], why="We can add in any order. 5 and 5 make 10.", say=["5 + 5 = 10.", "10 and 3 is 13."], answer="5 + 3 + 5 = 13.")],
    echo=["10 and some ones / make a *teen number*. | 10 + 4 = [14].", "A full ten frame / is *10*. / Count on from 10. | 10 and 6 more / is [16].", "Compare the *tens* first. / 4 tens is less / than 7 tens. | 47 [<] 74.", "I can add / in *any order*. / I make 10 first. | 5 + 5 = [10]. / 10 + 3 = [13]."],
    tier=["Smaller: 10 + 1 first. Then 10 + 4.", "Smaller: a full frame and 1 more first (11). Then a full frame and 6 more.", "Smaller: compare 4 and 7 first. Then compare 4 tens and 7 tens.", "Fewer: add 5 + 5 only. Then count on 3."])
L["_learn"] = dict(echo="Part missing: *count on*. / Whole missing: *add*. | 8 and [5] make 13. / The missing number is [5].", tier="Choice of 2: point to the ?. Ask, is it the whole or a part?")
L["_g3"] = dict(title=("Today we find the missing number in a number sentence.", "Which is all of it, the whole or a part?", "The whole.", "Says a part: mixes up the 2 words."),
                warm=("Do all 4 boxes on your own, then we check.", "What is 10 + 4?", "Box 3: writes >, looking at the ones first."), warmcheck=("Let's check each box together.", "Which has fewer tens, 47 or 74?", "Box 4: writes 10 and forgets the 3."),
                pre=("Show me what you already know about parts.", "What goes with 5 to make 8?", "5: writes 13, adding."), precheck=("Check off each answer that matches.", "What does = mean?", "7: circles False because the total is first."),
                learn=("Find the whole first, then look for the missing number.", "If a part is missing, what do we do?", "We count on from the part to the whole.", "Adds the 2 numbers when a part is missing."),
                youcheck=("Mark your own work with a colored pen.", "Was the missing number the whole or a part?", "Adds the 2 numbers they see every time."))
