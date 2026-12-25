"""Grade 1 · Word problems: put together and take apart (1.OA.A.1: the total missing, a part missing, and both parts
missing). Custom CCSS lesson Tim asked for on 25 Dec 2026. Nothing comes and nothing goes away in these stories: 2 kinds
of things make 1 group (red and yellow flowers, boys and girls). Read, Circle, Draw, Write, Solve on every story. Two
stories have more than one right answer, because the whole is known and both parts are missing."""
from defs._facts20 import *  # noqa: F401,F403

E = Eq
WU = warm(w_bond(7), w_tens(4, 8), w_double(6), w_three(8, 4, 2))
PRE = [pre_part(7, 4), pre_add(9, 4), pre_sub(12, 5)]
IDO = [
    story("put", E(6, "+", 8, 14, 2), "There are 6 red flowers and 8 yellow flowers. Find how many flowers there are in all.", "how many flowers there are in all", "flowers", "There are {n} flowers in all.", small="2 red and 1 yellow"),
    story("apart", E(5, "+", 8, 13, 1), "There are 13 children on a team. 5 children are girls. The rest are boys. Find how many boys are on the team.", "how many boys are on the team", "boys", "{n} boys are on the team.", small="4 children, 1 girl"),
    two_ways(10, "+", "There are 10 blocks in 2 boxes. How many blocks could be in each box?", 3, 7, "blocks", "In this problem 10 blocks are in 2 boxes. We choose how many are in each box.", "5 blocks"),
]
del IDO[2]["prob"]["stars"]; IDO[2]["note"].pop("reveals"); IDO[2]["note"]["say"] = "“10 is the whole. How can we break it into 2 parts?”"; IDO[2]["note"].pop("tell")
IDO[0]["prob"]["notes"] = "SAY: “Red flowers are one part. Yellow flowers are the other part.” ASK: “Is the ? the whole or a part?” (the whole) Add: 8 + 6 = 14."
IDO[1]["prob"]["notes"] = "SAY: “The rest means all the others.” ASK: “Which number is all the children?” (13) 5 and what make 13?"
IDO[2]["prob"]["notes"] = "SAY: “There is more than one right answer.” Break a tower of 10 in one place, then in a new place. Both ways make 10."
WEDO = [
    story("put", E(9, "+", 3, 12, 2), "There are 9 big shells and 3 small shells. Find how many shells there are in all.", "how many shells there are in all", "shells", "There are {n} shells in all.", small="3 big and 1 small"),
    story("apart", E(7, "+", 9, 16, 1), "There are 16 cups. 7 cups are blue. The rest are green. Find how many cups are green.", "how many cups are green", "green cups", "{n} cups are green.", small="5 cups, 2 blue"),
    two_ways(8, "+", "Put 8 oranges in 2 bowls. How many oranges could be in each bowl?", 2, 6, "oranges", "In this problem we put 8 oranges in 2 bowls. We choose how many go in each bowl.", "4 oranges"),
    story("apart", E(9, "+", 6, 15, 0), "There are some red pens and 6 blue pens. There are 15 pens in all. Find how many pens are red.", "how many pens are red", "red pens", "{n} pens are red.", small="some red, 1 blue, 3 in all"),
]
del WEDO[2]["prob"]["stars"]; WEDO[2]["prob"]["svg"] = None; WEDO[2]["note"].pop("reveals")
YOUDO = [
    story("put", E(7, "+", 4, 11, 2), "There are 7 green apples and 4 red apples. Find how many apples there are in all.", "how many apples there are in all", "apples", "There are {n} apples in all.", stars=1, small="2 green and 2 red"),
    story("apart", E(3, "+", 9, 12, 1), "There are 12 balls. 3 balls are big. The rest are small. Find how many balls are small.", "how many balls are small", "small balls", "{n} balls are small.", stars=1, small="4 balls, 1 big"),
    story("apart", E(9, "+", 8, 17, 1), "There are 17 animals on a farm. 9 are goats. The rest are sheep. Find how many sheep are on the farm.", "how many sheep are on the farm", "sheep", "{n} sheep are on the farm.", stars=2, small="5 animals, 3 goats"),
    two_ways(11, "+", "Ali has 11 cars. Some are in a box and some are on the floor. How many could be in each place?", 5, 6, "cars", "In this problem Ali has 11 cars in 2 places. We choose how many are in each place.", "5 cars"),
    story("put", E(9, "+", 9, 18, 2), "There are 9 hats and 9 scarves in a shop. Find how many hats and scarves there are in all.", "how many hats and scarves there are in all", "things", "There are {n} hats and scarves in all.", stars=1, extra=True, small="2 hats and 2 scarves"),
    story("apart", E(6, "+", 8, 14, 0), "There are some red fish and 8 blue fish in a tank. There are 14 fish in all. Find how many fish are red.", "how many fish are red", "red fish", "{n} fish are red.", stars=2, extra=True, small="some red, 2 blue, 3 in all"),
    story("apart", E(6, "+", 9, 15, 1), "There are 15 books. 6 books are on the table. The rest are on the shelf. Find how many books are on the shelf.", "how many books are on the shelf", "books", "{n} books are on the shelf.", stars=2, extra=True, small="4 books, 2 on the table"),
    is_true(E(5, "+", 9, 14, 1), "There are 14 children. 5 are boys. The rest are girls. Find how many are girls.", "5 + 14 = 19", "Hamad", "how many children are girls", "{n} children are girls.", "girls", "3 children, 1 boy", "In this problem Hamad writes a number sentence for the girls. We check it.", kind="apart"),
    two_ways(13, "+", "There are 13 shells in 2 jars. How many shells could be in each jar?", 4, 9, "shells", "In this problem 13 shells are in 2 jars. We choose how many are in each jar.", "5 shells", extra=True),
]
EXIT = exits([
    story("put", E(8, "+", 7, 15, 2), "There are 8 spoons and 7 forks. Find how many spoons and forks there are in all.", "how many spoons and forks there are in all", "things", "There are {n} spoons and forks in all.", wide=True),
    story("apart", E(5, "+", 7, 12, 1), "There are 12 chairs. 5 chairs are red. The rest are black. Find how many chairs are black.", "how many chairs are black", "black chairs", "{n} chairs are black.", wide=True),
], "Finds the whole from 2 parts, or a part from the whole.")

L = dict(
    id="G1_Word_problems_put_together_and_take_apart", warm_h=30, check_h=46,
    tools=["barmodel", "numberline", "partwhole", "tenframe"],
    grade="Grade 1", title="Word problems: put together and take apart",
    ican="I can find all of them, or one part, in a story with 2 parts.",
    ccss="1.OA.A.1", wrm="Custom CCSS lesson · put together and take apart stories",
    intro=dict(vocab=[("in all", "all of them together"), ("part", "one piece of the whole"), ("the rest", "all the others")],
               svg=E(4, "+", 5, 9, 1).bar(W=420, h=54),
               rule="Is the ? the whole or a part? The whole is missing: add. A part is missing: count on or subtract.",
               stem="___ are ___. The rest are ___. There are ___ in all."),
)
L["guide"] = guide(
    one="Two kinds of things make 1 group. Put them on a bar model and ask if the ? is the whole or a part: “13 is all the children. 5 are girls, so 8 are boys.”",
    dnm="nothing comes and nothing goes away in these stories. “The rest” means all the others in the same group.",
    model="The bar model: all of them on top, the 2 kinds below. Cubes in 2 colors.",
    avoid="Key word rules. Compare stories (how many more): that is the next lesson. Numbers over 20.",
    strands=["bonds to 10 (fluency)", "tens and ones (last week)", "doubles (last month)", "add three numbers (last week)"],
    checks=["4 and 3 make 7.", "9 + 4 = 13.", "12 − 5 = 7."],
    gate="if a student cannot find the missing part of 7, practice part-whole with cubes first.",
    vocab=[("in all", "all of them together"), ("part", "one piece of the whole"), ("the rest", "all the others")],
    words=["“What are the 2 kinds?”", "“Which number is all of them?”", "“Is the ? the whole or a part?”"],
    routine="Read, Circle, Draw, Write, Solve. The class echoes the story two times and points to the 2 kinds.",
    route=["Put together, the whole is missing: 6 + 8 = ?.", "Take apart, a part is missing: 5 + ? = 13.", "Both parts are missing: 10 blocks in 2 boxes. More than one answer."],
    ido_watch=["<b>Adds 13 and 5:</b> “13 is all the children. Are the girls in the 13?”", "<b>Stops after 1 way for the blocks:</b> “Break the tower in a new place.”"],
    talk="Partner A names the 2 kinds. Partner B points to the ? and says “whole” or “part”. Solve together.",
    wedo_watch=["<b>Does not know “the rest”:</b> cover the blue cups. “These are the rest.”", "<b>Thinks both bowls must be the same:</b> “Can one bowl have more?”"],
    stuck="Build the whole with cubes in 2 colors. Cover the part that is missing.",
    indep="Check every student's first ★ problem within 2 minutes. Keep cubes in 2 colors and a number line to 20 on the tables. Read each story aloud.",
    skip="Protect: the ★ and ★★ stories. Leave Hamad until whole and part are secure.",
    exits=["8 + 7 = 15: the whole is missing, adds.", "5 + 7 = 12: a part is missing, counts on from 5."],
    show="Show 12 + 5 = 17 for the chairs. “Is it right? How do you know?” (No: 12 is all the chairs. 5 and 7 make 12.)",
    stems="“___ are ___. The rest are ___.” “There are ___ in all.” “___ and ___ make ___.”",
    support="Cubes in 2 colors, 2 bowls or boxes, a number line to 20.",
)
L["guide_src"] = "Our custom guide (Guide D format) · 1.OA.A.1"; L["guide_url"] = ""
L["student_intro"] = "In this lesson we will solve stories about 2 parts and the whole."
L["learn_guide"] = gdn(intro="In this part we learn that 2 kinds of things make 1 group.", point="Find all of them and the 2 parts. The ? can be the whole, one part, or both parts.",
                       ell="Point to one color for “part”, the others for “the rest” and all of them for “in all”.", student="“4 are red. The rest are yellow. There are 9 in all.” Rehearse: choral, partner, on your own.",
                       tier2="Use 9 cubes: 4 red, 5 yellow. Put them together and pull them apart.", watch="Students who add 9 and 4. Response: “Which number is all of them?”")
assemble(L, dict(prereq=PRE, ido=IDO, wedo=WEDO, youdo=YOUDO, exit=EXIT), *map(list, WU[:4]), "Read every box aloud. Give 2 ten frames for boxes 1, 3 and 4 and rods for box 2.")
L["_warm"] = WU[4]
L["_learn"] = dict(echo="Whole missing: *add*. / Part missing: *count on*. | 4 and [5] make 9. / A [part] was missing.", tier="Choice of 2: point to the ?. Ask, is it all of them or a part?")
L["_g3"] = dict(title=("Today we solve stories about 2 parts and the whole.", "What do 2 parts make?", "The whole.", "Says a part: mixes up the 2 words."),
                warm=("Do all 4 boxes on your own, then we check.", "What is 7 + 3?", "Box 2: writes 84, putting the ones first."), warmcheck=("Let's check each box together.", "What is double 6?", "Box 4: writes 10 and forgets the 4."),
                pre=("Show me what you already know about parts.", "What goes with 4 to make 7?", "5: writes 11, adding."), precheck=("Check off each answer that matches.", "What is 12 − 5?", "7: writes 17, adding."),
                learn=("The rest means all the others.", "Which number is the whole?", "9 is the whole.", "Says 4, the first number."),
                youcheck=("Mark your own work with a colored pen.", "Was the missing number the whole or a part?", "Adds every number in the story."))
import defs._wordprob as WP  # noqa: E402
WP.learn(L, "g1", "Read, Circle, Draw, Write, Solve.<br>? on the whole: add.<br>? on a part: count on or subtract.")
WP.vpics(L)
