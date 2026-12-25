"""Grade 1 · Word problems: join and take away (1.OA.A.1: adding to and taking from, with the missing number in every
place). Custom CCSS lesson Tim asked for on 25 Dec 2026. Read, Circle, Draw, Write, Solve on every story. In a join
story some more come; in a take away story some go away. The missing number can be at the start, in the middle or at the
end, so we ask "Is the ? the whole or a part?" and never use a key word to pick + or −."""
from defs._facts20 import *  # noqa: F401,F403

E = Eq
WU = warm(w_teen(5), w_tens(3, 6), w_cmp(58, 85), w_three(6, 2, 4))
PRE = [pre_part(9, 6), pre_add(7, 5), pre_sub(13, 5)]
IDO = [
    story("join", E(7, "+", 5, 12, 1), "Noor has 7 shells. Noor finds some more. Now Noor has 12 shells. Find how many shells Noor found.", "how many shells Noor found", "shells", "Noor found {n} shells.", small="has 2, now has 4"),
    story("away", E(13, "−", 6, 7, 1), "Adam has 13 grapes. Adam eats some. Now Adam has 7 grapes. Find how many grapes Adam ate.", "how many grapes Adam ate", "grapes", "Adam ate {n} grapes.", small="has 5, now has 3"),
    story("join", E(9, "+", 5, 14, 0), "Some birds are in a tree. 5 more birds come. Now there are 14 birds. Find how many birds were in the tree at first.", "how many birds were in the tree at first", "birds", "{n} birds were in the tree at first.", small="some birds, 1 more comes, now 4"),
]
IDO[0]["prob"]["notes"] = "SAY: “At first 7. Then some more. Now 12.” ASK: “Is 12 the whole or a part?” (the whole) 7 and what make 12?"
IDO[1]["prob"]["notes"] = "SAY: “13 is all the grapes at first. 7 are left.” ASK: “What is missing, the whole or a part?” (a part) 7 and what make 13?"
IDO[2]["prob"]["notes"] = "SAY: “The missing number is at the start of the story.” 14 is all the birds now. 5 and what make 14?"
WEDO = [
    story("join", E(8, "+", 6, 14, 2), "8 children are in the pool. 6 more children get in. Find how many children are in the pool now.", "how many children are in the pool now", "children", "There are {n} children in the pool now.", small="3 children, 1 more gets in"),
    story("away", E(11, "−", 4, 7, 0), "Maryam has some balloons. 4 balloons pop. Now Maryam has 7 balloons. Find how many balloons Maryam had at first.", "how many balloons Maryam had at first", "balloons", "Maryam had {n} balloons at first.", small="some balloons, 1 pops, 3 left"),
    story("join", E(9, "+", 8, 17, 1), "There are 9 cars in the parking lot. Some more cars come. Now there are 17 cars. Find how many cars came.", "how many cars came", "cars", "{n} cars came.", small="3 cars, some come, now 5"),
    story("away", E(16, "−", 7, 9, 2), "There are 16 cupcakes. The children eat 7 cupcakes. Find how many cupcakes are left.", "how many cupcakes are left", "cupcakes", "{n} cupcakes are left.", small="5 cupcakes, eat 2"),
]


YOUDO = [
    story("join", E(6, "+", 5, 11, 2), "6 ducks are on the pond. 5 more ducks come. Find how many ducks are on the pond now.", "how many ducks are on the pond now", "ducks", "There are {n} ducks on the pond now.", stars=1, small="2 ducks, 1 more comes"),
    story("away", E(14, "−", 6, 8, 2), "Dana has 14 pencils. Dana gives away 6 pencils. Find how many pencils are left.", "how many pencils Dana has left", "pencils", "Dana has {n} pencils left.", stars=1, small="5 pencils, gives away 2"),
    story("join", E(9, "+", 3, 12, 1), "Ali has 9 stickers. Ali gets some more. Now Ali has 12 stickers. Find how many stickers Ali got.", "how many stickers Ali got", "stickers", "Ali got {n} stickers.", stars=2, small="has 3, now has 4"),
    two_ways(11, "−", "Lulwa has 11 dates. Lulwa eats some. Some dates are left. How many could there be?", 4, 7, "dates", "In this problem Lulwa has 11 dates. We choose how many Lulwa eats.", "5 dates, eat some"),
    story("away", E(13, "−", 8, 5, 0), "Some children are on a bus. 8 children get off. Now 5 children are on the bus. Find how many children were on the bus at first.", "how many children were on the bus at first", "children", "{n} children were on the bus at first.", stars=2, extra=True, small="some children, 1 gets off, 2 left"),
    story("join", E(8, "+", 7, 15, 0), "Some fish are in a tank. 7 more fish go in. Now there are 15 fish. Find how many fish were in the tank at first.", "how many fish were in the tank at first", "fish", "{n} fish were in the tank at first.", stars=2, extra=True, small="some fish, 1 goes in, now 3"),
    story("away", E(17, "−", 8, 9, 1), "There are 17 apples on a tree. Some apples fall. Now there are 9 apples on the tree. Find how many apples fell.", "how many apples fell", "apples", "{n} apples fell.", stars=2, extra=True, small="5 apples, some fall, 4 left"),
    is_true(E(8, "+", 5, 13, 1), "Omar has 8 balls. Omar gets some more. Now Omar has 13 balls. Find how many balls Omar got.", "8 + 13 = 21", "Sara", "how many balls Omar got", "Omar got {n} balls.", "balls", "has 2, now has 3", "In this problem Sara writes a number sentence for the balls. We check it."),
    two_ways(13, "+", "Some books are on a shelf. Some more books come. Now there are 13 books. How many could there be?", 5, 8, "books", "In this problem we choose how many books are on the shelf at first.", "5 books in all", extra=True),
]
EXIT = exits([
    story("join", E(6, "+", 7, 13, 1), "Lina has 6 beads. Lina gets some more. Now Lina has 13 beads. Find how many beads Lina got.", "how many beads Lina got", "beads", "Lina got {n} beads.", wide=True),
    story("away", E(12, "−", 3, 9, 0), "Some cups are on a table. Hamad takes 3 cups. Now 9 cups are on the table. Find how many cups there were at first.", "how many cups there were at first", "cups", "There were {n} cups at first.", wide=True),
], "Puts the story on a bar, then finds the whole or the part.")

L = dict(
    id="G1_Word_problems_join_and_take_away", warm_h=30, check_h=46,
    tools=["barmodel", "numberline", "partwhole", "tenframe"],
    grade="Grade 1", title="Word problems: join and take away",
    ican="I can solve a join or a take away story. The missing number can be anywhere.",
    ccss="1.OA.A.1", wrm="Custom CCSS lesson · join and take away stories",
    intro=dict(vocab=[("join", "some more come"), ("take away", "some go away"), ("at first", "at the start of the story")],
               svg=E(7, "+", 4, 11, 1).bar(W=420, h=54),
               rule="Is the ? the whole or a part? The whole is missing: add. A part is missing: count on or subtract.",
               stem="At first ___. Then ___. Now ___."),
)
L["guide"] = guide(
    one="Act the story out in order (at first, then, now), put it on a bar model, and ask if the ? is the whole or a part: “7 and what make 12? Noor found 5 shells.”",
    dnm="the words “some more” do not always mean add. Look at which number is missing.",
    model="The bar model: the whole on top, the 2 parts below. A number line to count on. Cubes to act it out.",
    avoid="Key word rules. Compare stories (how many more): that is a later lesson. Numbers over 20.",
    strands=["add 10 and some more (fluency)", "tens and ones (last week)", "compare numbers (last month)", "add three numbers (last week)"],
    checks=["6 and 3 make 9.", "7 + 5 = 12.", "13 − 5 = 8."],
    gate="if a student cannot find the missing part of 9, practice part-whole with cubes first.",
    vocab=[("join", "some more come"), ("take away", "some go away"), ("at first", "at the start of the story")],
    words=["“What happened at first? Then? Now?”", "“Is the ? the whole or a part?”", "“7 and what make 12?”"],
    routine="Read, Circle, Draw, Write, Solve. The class echoes the story two times and acts it out.",
    route=["Join, the middle is missing: 7 + ? = 12.", "Take away, the middle is missing: 13 − ? = 7.", "Join, the start is missing: ? + 5 = 14."],
    ido_watch=["<b>Adds every number in the story:</b> “12 is all the shells now. Is the ? more or less than 12?”", "<b>Thinks “more” means add:</b> “Act it out. Point to the shells Noor found.”"],
    talk="Partner A acts the story with cubes. Partner B draws the bar and points to the ?. Both say “whole” or “part”.",
    wedo_watch=["<b>Takes away for the balloons:</b> “4 popped and 7 are left. How many were there before?”", "<b>Puts the total in a part:</b> “Which number is all of them?”"],
    stuck="Tell the story with cubes. Stop after each sentence. Ask, how many now?",
    indep="Check every student's first ★ problem within 2 minutes. Keep cubes and a number line to 20 on the tables. Read each story aloud.",
    skip="Protect: the ★ and ★★ stories. Leave the stories with the start missing until the middle is secure.",
    exits=["6 + 7 = 13: a part is missing, counts on from 6.", "12 − 3 = 9: the start is missing, adds the parts."],
    show="Show 6 + 13 = 19 for Lina's beads. “Is it right? How do you know?” (No: 13 is all the beads now. 6 and 7 make 13.)",
    stems="“At first ___. Then ___. Now ___.” “The whole is ___.” “A part is missing.”",
    support="Cubes, a story mat with 3 boxes (at first, then, now), a number line to 20.",
)
L["guide_src"] = "Our custom guide (Guide D format) · 1.OA.A.1"; L["guide_url"] = ""
L["student_intro"] = "In this lesson we will solve stories where some more come or some go away."
L["learn_guide"] = gdn(intro="In this part we learn to tell a story in order: at first, then, now.", point="In a join or take away story, find the whole and the parts. The ? can be at the start, in the middle or at the end.",
                       ell="Act out “join” (step together) and “take away” (step back). Point to the first box for “at first”.", student="“At first 7. Then 4 more. Now 11.” Rehearse: choral, partner, on your own.",
                       tier2="Use a story mat with 3 boxes. Put cubes in each box as you tell the story.", watch="Students who add as soon as they hear “more”. Response: “Which number is missing?”")
assemble(L, dict(prereq=PRE, ido=IDO, wedo=WEDO, youdo=YOUDO, exit=EXIT), *map(list, WU[:4]), "Read every box aloud. Give 2 ten frames for boxes 1 and 4 and rods for boxes 2 and 3.")
L["_warm"] = WU[4]
L["_learn"] = dict(echo="Whole missing: *add*. / Part missing: *count on*. | 7 and [4] make 11. / A [part] was missing.", tier="Choice of 2: point to the ?. Ask, is it the whole or a part?")
L["_g3"] = dict(title=("Today we solve stories where some more come or some go away.", "If some birds fly away, are there more or fewer birds?", "Fewer birds.", "Says more: mixes up the 2 words."),
                warm=("Do all 4 boxes on your own, then we check.", "What is 10 + 5?", "Box 2: writes 63, putting the ones first."), warmcheck=("Let's check each box together.", "Which has fewer tens, 58 or 85?", "Box 3: writes >, looking at the ones first."),
                pre=("Show me what you already know about parts.", "What goes with 6 to make 9?", "5: writes 15, adding."), precheck=("Check off each answer that matches.", "What is 13 − 5?", "7: writes 18, adding."),
                learn=("Tell the story in order: at first, then, now.", "Which number is the whole?", "11 is the whole.", "Says 7, the first number in the story."),
                youcheck=("Mark your own work with a colored pen.", "Was the missing number the whole or a part?", "Adds every number in the story."))
import defs._wordprob as WP  # noqa: E402
WP.learn(L, "g1", "Read, Circle, Draw, Write, Solve.<br>? on the whole: add.<br>? on a part: count on or subtract.")
WP.vpics(L)
