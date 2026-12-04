"""G2 · Reasoning with fractions of an amount (support block, G2 W18).
Sources: WRM Year 3 Summer Block 1 (Fractions B) Step 6 teaching slides, worksheet, TA pre-teach, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb39.py): bar models with the
whole above, equal parts, the parts we know shaded and a brace with "?" under the part the question asks for.
Route (Guide D): draw the bar, find one part, decide what is asked (the part, the rest or the whole), answer it,
re-read. Money is in dirhams (G2). Two-step problems get grid paper (work=True)."""
from defs._yb39 import (BOX, SFB, big, fr, vis, fbar, choices, mc, tf_rows, done, guide, C, Wb, BAR_T, FB_T, MC_T)
from defs._w07_g3 import clock
from defs._cc_b2 import poly

PWB = lambda w, parts: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": parts}

L = dict(
    id="G2_Reasoning_with_fractions_of_an_amount", warm_h=30, check_h=48,
    tools=["barmodel", "fractionbar", "counters", "multchart"],
    grade="Grade 2",
    title="Reasoning with fractions of an amount",
    ican="I can use a bar model to find the rest, or the whole, in a fraction problem.",
    ccss="3.NF.A.1, 3.OA.A.3",
    wrm="WRM Year 3 · Summer Block 1 · Step 6",
    student_intro="In this lesson we will solve fraction stories with a bar. We find one part. Then we find what the question asks.",
    warm4=[
        C("5 × 6 =", "30", "Multiply", "fluency"),
        Wb(f'How many sides?{vis(poly(5, r=60))}{big(f"{BOX} sides")}', "5 sides", "How many sides does this shape have?", "Shapes", "last term"),
        C("56 − 23 =", "33", "Subtract", "last month"),
        Wb(f'Write the time.{vis(clock(4, 15, r=70))}{big(f"{BOX} : {BOX}")}', "4:15", "What time does the clock show?", "Time", "last month"),
    ],
    prereq=[
        dict(q=f'3/5 of 15 = ? Circle.{choices(["3", "5", "9"])}', a="9", slide="3/5 of 15 = ? 3, 5 or 9?"),
        dict(q=f'3/5 of the bar is shaded. What fraction is not shaded?{vis(fbar(5, False, shade=3, w=300, h=56))}{choices(["2/5", "3/5", "5/5"])}', a="2/5",
             slide="3/5 of the bar is shaded. What fraction is not shaded?"),
        dict(q=f'100 ÷ 2 = ? Circle.{choices(["20", "50", "98"])}', a="50", slide="100 ÷ 2 = ? 20, 50 or 98?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("equal parts", "parts that are the same size"), ("the rest", "the parts we did not take")],
        svg=fbar(5, 15, parts=["3"] * 5, shade=3, under=(3, 4, "?"), w=440),
        rule="Draw the bar. Find one part. Then find what the question asks: the part, the rest or the whole.",
        stem="The whole is ___. One part is ___. The rest is ___ parts, so ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="There are 15 balloons. 3/5 are red. The rest are green. How many are green?",
             svg=fbar(5, 15, parts=["3"] * 5, shade=3, under=(3, 4, "?"), w=440), work=fr(f"{BOX} green balloons"),
             a="15 ÷ 5 = 3. The rest is 2 parts: 2 × 3 = 6 green balloons.",
             notes="SAY: “The whole is 15. 5 equal parts: 15 ÷ 5 = 3.” Shade 3 parts red. ASK: “Which color does the question ask for?” (Green.) “The rest is 2 parts: 2 × 3 = 6.” Check: 9 red + 6 green = 15."),
        dict(prompt="Alex runs in a 10 km race. Alex has run 4/5 of it. How far is left?",
             svg=fbar(5, "10 km", parts=["2"] * 5, shade=4, under=(4, 4, "?"), w=440), work=fr(f"{BOX} km left"),
             a="10 ÷ 5 = 2. 1 part is left: 2 km.",
             notes="SAY: “10 km in 5 equal parts: 2 km in each.” Shade 4 parts. ASK: “How many parts are left?” (1.) “So 2 km are left.”"),
        dict(prompt="Sam spends 1/3 of his money. He has 40 dirhams left. How much did Sam have?",
             svg=fbar(3, "?", parts=["", "", ""], shade=1, under=(1, 2, "40 dirhams"), w=420), work=fr(f"{BOX} dirhams"),
             a="40 dirhams is 2 parts. 40 ÷ 2 = 20 in one part. 3 × 20 = 60 dirhams.",
             notes="ASK: “Is 40 the whole?” (No.) “40 is 2 parts.” SAY: “40 ÷ 2 = 20. One part is 20. The whole is 3 parts: 60.”"),
    ],
    wedo=[
        dict(prompt="32 children are in a class. 7/8 have a brother or sister. How many do not?",
             svg=fbar(8, 32, parts=[None] * 8, shade=7, under=(7, 7, "?"), w=520), work=fr(f"{BOX} children"),
             a="32 ÷ 8 = 4. 1 part does not: 4 children.",
             notes="Partners: “32 ÷ 8 = 4. Write 4 in each part.” ASK: “Which part is asked?” (The part not shaded.) 4 children. Check: 28 + 4 = 32."),
        dict(prompt="True or false? 4/5 of 20 = 20 − 1/5 of 20", svg=fbar(5, 20, parts=["4"] * 5, shade=4, w=420),
             work=choices(["True", "False"]), a="True. 4/5 of 20 = 16. 20 − 4 = 16.",
             notes="ASK: “What is 4/5 of 20?” (16.) “What is 1/5 of 20?” (4.) “20 − 4?” (16.) Both are 16: True. The 4 shaded parts are the whole take away 1 part."),
        dict(prompt="Votes: 2 chose milk, 6 chose water, 3 chose juice. What fraction chose juice?",
             svg=fbar(11, False, fills=["#9ecbe8"] * 2 + ["#fffdf2"] * 6 + ["#f6c17a"] * 3, w=540, h=56), work=big(SFB),
             a="3/11 (2 + 6 + 3 = 11 in all)",
             notes="ASK: “How many votes in all?” (2 + 6 + 3 = 11.) SAY: “The whole is 11. 3 parts are juice: 3/11.”"),
        dict(prompt="170 dirhams are shared equally between 2 children. How much does each child get?",
             svg=fbar(2, "170 dirhams", parts=[None, None], w=420), work=fr(f"{BOX} dirhams"),
             a="100 ÷ 2 = 50. 70 ÷ 2 = 35. 50 + 35 = 85 dirhams.",
             notes="SAY: “Partition 170: 100 and 70.” “100 ÷ 2 = 50. 70 ÷ 2 = 35. 50 + 35 = 85.” Check: 85 + 85 = 170."),
    ],
    youdo=[
        dict(stars=1, prompt="There are 12 dates. 1/4 are eaten. How many are left?", svg=fbar(4, 12, counters=3, shade=1, under=(1, 3, "?"), w=420),
             work=fr(f"{BOX} dates left"), a="9 dates (3 eaten, 3 parts of 3 left)"),
        dict(stars=1, prompt="Noor walks 20 km. Noor has walked 3/4 of it. How far is left?", svg=fbar(4, "20 km", parts=[None] * 4, shade=3, under=(3, 3, "?"), w=420),
             work=fr(f"{BOX} km left"), a="5 km (20 ÷ 4 = 5, 1 part left)"),
        dict(stars=1, prompt="Find the answer.", work=big("3/5 of 10 + 1/5 of 10 ="), calc=True, a="8 (6 + 2)"),
        dict(stars=2, prompt="There are 18 cakes. 2/3 of the cakes have icing. The rest are plain. How many cakes are plain?", work=True,
             a="18 ÷ 3 = 6. The rest is 1 part: 6 plain cakes."),
        dict(stars=2, prompt="True or false? Circle.", work=tf_rows("3/4 of 8 + 1/4 of 8 = 8", "1/3 of 9 + 2/3 of 9 = 6"),
             a="True (6 + 2 = 8). False (3 + 6 = 9)."),
        dict(stars=2, prompt="Ali spends 1/4 of his money. He has 30 dirhams left. How much did Ali have? Circle.",
             svg=fbar(4, "?", parts=[""] * 4, shade=1, under=(1, 3, "30 dirhams"), w=420), work=mc(["40", "120", "10", "30"]),
             a="a) 40 dirhams (30 is 3 parts, 10 in each, 4 parts = 40)"),
        dict(stars=3, prompt="Eva has 24 candies. She eats 1/4 of them. Then she gives 1/3 of the rest to Mo. How many candies does Eva have now?", work=True,
             a="24 ÷ 4 = 6 eaten, 18 left. 18 ÷ 3 = 6 to Mo. 18 − 6 = 12 candies."),
        dict(stars=3, prompt="Explain why 2/5 of 20 and 3/5 of 20 add to 20.", svg=fbar(5, 20, parts=["4"] * 5, shade=2, w=420),
             work=fr(f"8 + {BOX} = 20") + choices(["2 fifths + 3 fifths = 5 fifths, the whole", "The numbers are small"]),
             a="12. 2 fifths + 3 fifths = 5 fifths, the whole bar, so 8 + 12 = 20."),
    ],
    exit=[
        dict(wide=True, prompt="There are 15 cakes. 2/5 have icing. The rest are plain. How many are plain?",
             svg=fbar(5, 15, parts=[None] * 5, shade=2, under=(2, 4, "?"), w=460), work=fr(f"{BOX} plain cakes"), a="9 (15 ÷ 5 = 3, 3 parts × 3)"),
        dict(wide=True, prompt="Sam spends 1/3 of his money. He has 8 dirhams left. How much did Sam have?",
             svg=fbar(3, "?", parts=[""] * 3, shade=1, under=(1, 2, "8 dirhams"), w=420), work=fr(f"{BOX} dirhams"), a="12 dirhams (8 is 2 parts, 4 each, 3 × 4)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 1 · Step 6 · Reasoning with fractions of an amount"
L["guide_url"] = "https://drive.google.com/file/d/1Le6w0YWOfjcaXFOM52BCOHBJlfECgzaV/view"
L["guide"] = guide(
    one="We use a bar model to reason with fractions of an amount: find the other part (the rest), work back to the whole, or solve 2 steps: “The whole is ___. One part is ___. The rest is ___ parts.”",
    dnm="Mark the ? on the bar before working: is it the part, the rest or the whole? Re-read: did you answer the question?",
    model="A bar model with the whole above, the known parts shaded and a brace with ? under the part we want.",
    avoid="Solving without the bar. Answering the part found instead of the part asked. Treating a known part as the whole.",
    rotate="multiply facts (fluency), 2D shapes (last term), subtract 3-digit numbers (last month), time (last month)",
    checks=["3/5 of 15 = 9.", "3/5 shaded, so 2/5 not shaded.", "100 ÷ 2 = 50."],
    gate="if 3/5 of an amount is not fluent, go back to the last lesson's bar and counters first; the method must not be the barrier.",
    vocab=[("whole", "all of it"), ("equal parts", "parts the same size"), ("the rest", "the parts we did not take")],
    words=["“What is the whole? Draw the bar and split it.”", "“What are we asked to find: the part, the rest or the whole?”",
           "“This part is known. How many parts is it? Divide to find one.”", "“Now re-read: did you answer the question?”"],
    routine="Read it, draw and split the bar, label the ?, find one part, answer the ?, re-read and check.",
    route=["Balloons: 3/5 red, the rest green: 2 parts of 3 = 6.", "Race: 4/5 run, 1 part left: 2 km.", "Sam: 40 dirhams left is 2 parts, so 1 part is 20 and the whole is 60."],
    ido_watch=["<b>Answers red, not green:</b> “Re-read. Which color is asked?”", "<b>Treats 40 as the whole:</b> “Is the bar full? 40 is 2 parts, not 3.”"],
    talk="Partner A points to the whole, the known part and the ?, partner B says what to find. Swap.",
    wedo_watch=["<b>Whole unclear in the votes:</b> “Add all the groups: 2 + 6 + 3.”", "<b>Halving 170 wrongly:</b> “Partition: 100 and 70. Halve each.”"],
    stuck="Forced choice: “Is the ? the part, the rest or the whole?” Cover the second step until the first is done.",
    indep="Check every student's first ★ problem within 2 minutes. Bar strips, counters and a multiplication chart on the tables.",
    skip="Protect: the rest and the whole with a labeled bar (★ problems). Leave the ★★★ 2-step problem until one step is secure.",
    exits=["15 cakes, 2/5 iced: 9 plain. Shows: finds the other part with a bar.", "1/3 spent, 8 dirhams left: 12 dirhams. Shows: works back to the whole."],
    show="A 10 km bar: Noor has run 3/5. “How far is LEFT? Show it on the bar.” (10 ÷ 5 = 2, 2 parts left = 4 km.)",
    stems="“The whole is ___. One part is ___.” “The rest is ___ parts, so ___ × ___ = ___.” “The parts add up to the whole.”",
    support="Paper bar strips, counters, a multiplication chart, play dirham coins.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we find 3/5 of 15.", point="15 ÷ 5 = 3 in one part; 3 parts are 9.", ell="Frame: “One part is ___.”",
         tier2="Deal 15 counters into 5 parts.", watch="Circling 3 (one part). Response: “Take 3 parts.”", tools=[BAR_T(15, 5, 3)],
         stuck="Gate: if this is slow, re-run the bar from the last lesson."),
    dict(intro="In this problem we name the parts not shaded.", point="5 fifths make the whole: 3 fifths shaded, 2 fifths not.",
         ell="Frame: “___ fifths are not shaded.”", tier2="Touch and count the white parts.", watch="Circling 3/5. Response: “Count the white parts.”", tools=[FB_T(5, 3)]),
    dict(intro="In this problem we halve 100.", point="100 shared into 2 equal parts is 50 each.", ell="Frame: “Half of 100 is ___.”",
         tier2="10 tens shared into 2 rows.", watch="Circling 98 (100 − 2). Response: “÷ means share equally.”", tools=[BAR_T(100, 2, 50)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we find how many balloons are green.", point="The rest is the parts not taken: 5 − 3 = 2 parts, 2 × 3 = 6. The bar shows red and green make the whole.",
         steps=["15 ÷ 5 = 3 in each part.", "Shade 3 parts red.", "The rest is 2 parts.", "2 × 3 = 6 green."],
         say="“Which color does the question ask for?”", student="“The rest is 2 parts, so 2 × 3 = 6.”",
         ell="Pre-teach “the rest”: sweep a hand over the white parts.", tier2="15 counters on a paper bar.",
         watch="Answering 9 (red). Response: “You found the red. Re-read: which color is asked?”", tools=[BAR_T(15, 5, 3), PWB(15, [9, "?"])]),
    dict(intro="In this problem we find how far is left in the race.", point="4/5 run, so 1/5 is left: 10 ÷ 5 = 2 km.",
         steps=["10 ÷ 5 = 2 km in each part.", "Shade 4 parts: run.", "1 part is left: 2 km."],
         say="“How many parts are left?”", student="“1 part is left, so 2 km.”",
         ell="Gesture: run with fingers along the bar, stop at 4 parts.", tier2="Number line from 0 to 10 in 2s.",
         watch="Answering 8 km (the part run). Response: “Is 8 km run or left?”", tools=[BAR_T(10, 5, 2), PWB(10, [8, "?"])]),
    dict(intro="In this problem we find how much money Sam had.", point="40 dirhams is not the whole: it is 2 of the 3 parts. 40 ÷ 2 = 20, 3 × 20 = 60.",
         steps=["Shade 1 part: spent.", "40 dirhams is the other 2 parts.", "40 ÷ 2 = 20 in one part.", "3 parts: 60 dirhams."],
         say="“Is 40 the whole, or part of it?”", student="“40 is 2 parts. One part is 20. The whole is 60.”",
         ell="Frame: “It is only part of the whole.”", tier2="Play dirham coins: 40 shared into 2 parts.",
         watch="Answering 40 or 120. Response: “40 is 2 parts. Divide by 2 first.”", tools=[PWB("?", [20, 40]), BAR_T(60, 3, 20)]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we find how many children do not have a brother or sister.", point="7/8 do, so 1/8 does not: 32 ÷ 8 = 4.",
         steps=["32 ÷ 8 = 4.", "Write 4 in each part.", "The part not shaded: 4 children."],
         ell="Teach “do not”: the white part.", tier2="Multiplication chart, 8 column.", watch="Answering 28. Response: “28 DO. How many do NOT?”",
         tools=[BAR_T(32, 8, 4), PWB(32, [28, "?"])]),
    dict(intro="In this problem we check a true or false statement.", point="4 shaded parts are the whole take away 1 part: 16 = 20 − 4.",
         steps=["4/5 of 20 = 16.", "1/5 of 20 = 4.", "20 − 4 = 16. True."],
         ell="Frame: “It is true because ___.”", tier2="Cover the white part, then uncover it.", watch="Saying false (different signs). Response: “Work out both sides.”",
         tools=[FB_T(5, 4)]),
    dict(intro="In this problem we find the whole from groups.", point="The whole is all the votes: 2 + 6 + 3 = 11. Juice is 3 of the 11 parts.",
         steps=["Add all the groups: 11.", "Juice: 3.", "Write 3/11."],
         ell="Frame: “___ out of ___ chose juice.”", tier2="Count the colored parts on the bar.", watch="Writing 3/8 (milk and water only). Response: “The whole is ALL the votes.”",
         tools=[FB_T(11, 3)]),
    dict(intro="In this problem we share 170 dirhams into 2 equal parts.", point="Partition to halve: 100 ÷ 2 = 50, 70 ÷ 2 = 35, so 85 each.",
         steps=["170 = 100 + 70.", "100 ÷ 2 = 50.", "70 ÷ 2 = 35.", "50 + 35 = 85."],
         ell="Frame: “Each child gets ___ dirhams.”", tier2="Play coins: 1 hundred and 7 tens, shared.", watch="Writing 80 (halves only 160). Response: “Halve each part.”",
         tools=[BAR_T(170, 2, 85), PWB(170, [100, 70])]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we find how many dates are left.", point="1 part eaten, 3 parts left: 3 × 3 = 9.",
         steps=["1. 3 dates in each part.", "2. 1 part is eaten.", "3. 3 parts are left: 9."], tell="“The question asks for the dates LEFT.”",
         ell="Frame: “___ dates are left.”", tier2="Cross out the eaten counters.", watch="Answering 3. Response: “3 are eaten. How many are left?”", tools=[BAR_T(12, 4, 3)]),
    dict(intro="In this problem we find how far Noor has left.", point="20 ÷ 4 = 5 km; 1 part left: 5 km.",
         steps=["1. 20 ÷ 4 = 5.", "2. Write 5 in each part.", "3. 1 part left: 5 km."], tell="“Shaded is walked. White is left.”",
         ell="Frame: “___ km are left.”", tier2="Count in 5s along the bar.", watch="Answering 15 km. Response: “Is 15 walked or left?”", tools=[BAR_T(20, 4, 5)]),
    dict(intro="In this problem we add two fractions of 10.", point="3/5 of 10 = 6 and 1/5 of 10 = 2, so 8. That is 4/5 of 10.",
         steps=["1. 10 ÷ 5 = 2.", "2. 3 parts: 6. 1 part: 2.", "3. 6 + 2 = 8."], tell="“Find each part first. Then add.”",
         ell="Frame: “6 + 2 = ___.”", tier2="Draw a 5-part bar on the grid.", watch="Writing 4/5. Response: “Of 10: what number is it?”", tools=[BAR_T(10, 5, 2)]),
    dict(intro="In this problem we find how many cakes are plain.", point="2/3 iced, the rest is 1/3: 18 ÷ 3 = 6 plain.",
         steps=["1. Draw a bar with 3 parts.", "2. 18 ÷ 3 = 6.", "3. Shade 2 parts: iced.", "4. 1 part plain: 6."], tell="“Draw the bar first. Mark the ? on the plain part.”",
         ell="Pre-teach “icing” and “plain” with a picture.", tier2="Give a ready 3-part bar.", watch="Answering 12 (iced). Response: “Which cakes are asked?”", tools=[BAR_T(18, 3, 6)]),
    dict(intro="In this problem we decide true or false.", point="The parts add to the whole: 6 + 2 = 8 is true; 3 + 6 = 9, not 6, so false.",
         steps=["1. Work out the first: 6 + 2 = 8. True.", "2. Work out the second: 3 + 6 = 9.", "3. 9 is not 6. False."], tell="“Work out the left side. Then compare.”",
         ell="Frame: “It is false because ___.”", tier2="Draw each bar.", watch="Circling True for both. Response: “What is 1/3 of 9 + 2/3 of 9?”", tools=[FB_T(4, 3), FB_T(3, 2)]),
    dict(intro="In this problem we find how much money Ali had.", point="30 dirhams is 3 parts: 10 in one part, 40 in all.",
         steps=["1. 1 part spent, 3 parts left.", "2. 30 ÷ 3 = 10.", "3. 4 × 10 = 40.", "4. Circle a) 40."], tell="“30 is not the whole. It is the part left.”",
         ell="Read the choices aloud.", tier2="Play coins: 30 dirhams into 3 parts.", watch="Circling 120 (30 × 4). Response: “30 is 3 parts, not 1 part.”", tools=[BAR_T(40, 4, 10)]),
    dict(intro="In this problem Eva eats candies, then gives some away.", point="2 steps: the rest after step 1 is the new whole for step 2.",
         steps=["1. 24 ÷ 4 = 6 eaten. 18 left.", "2. Draw a new bar for 18.", "3. 18 ÷ 3 = 6 to Mo.", "4. 18 − 6 = 12 left."], tell="“After step 1, draw a new bar for what is left.”",
         ell="Frame: “Eva has ___ left.”", tier2="Cover the second sentence until step 1 is done.", watch="Taking 1/3 of 24. Response: “1/3 of the REST: 18.”",
         reveals="Carries a remainder into a second step.", tools=[BAR_T(24, 4, 6), BAR_T(18, 3, 6)]),
    dict(intro="In this problem we explain why the parts make the whole.", point="2 fifths and 3 fifths are all 5 fifths, the whole bar: 8 + 12 = 20.",
         steps=["1. 2/5 of 20 = 8.", "2. 3/5 of 20 = 12.", "3. 8 + 12 = 20.", "4. Circle the reason."], tell="“Count the parts on the bar: 2 and 3.”",
         ell="Frame: “2 fifths + 3 fifths = ___ fifths.”", tier2="Color the 2 parts and the 3 parts in two colors.", watch="Choosing “the numbers are small”. Response: “How many fifths make the whole?”",
         reveals="Explains that the parts sum to the whole.", tools=[FB_T(5, 2)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we find the plain cakes.", point="15 ÷ 5 = 3; the rest is 3 parts: 9.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="Answering 6 (iced). Note who answers the wrong part.", reveals="Finds the other part with a bar.", tools=[BAR_T(15, 5, 3)]),
    dict(intro="In this problem we find how much Sam had.", point="8 is 2 parts: 4 each, 12 in all.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="Answering 24 or 8. Note who treats 8 as one part or the whole.", reveals="Works back to the whole.", tools=[BAR_T(12, 3, 4)]),
]): p["g"] = g

done(L, ["multiply facts", "2D shapes", "subtract 2-digit numbers", "time"],
     "Read the boxes aloud. Have a multiplication chart, shape cards, base 10 blocks and a real clock.",
     dict(intro="In this lesson we will solve fraction stories with a bar. We find one part. Then we find what the question asks.",
          point="All the parts together make the whole. If we know one part, we know them all, so the bar lets us find the part, the rest or the whole.",
          ell="Pre-teach 3 words with the bar: whole (sweep the whole bar), equal parts (tap each), the rest (sweep the white parts).",
          student="“The whole is ___. One part is ___. The rest is ___ parts, so ___ × ___ = ___.” Choral, partner, alone.",
          tier2="Paper bar strips and counters. Draw the bar for every problem; label the ? first.",
          watch="Students who answer the part they found, not the part asked. Response: “Re-read. Point to the ?.”"))


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL, EQ, ARR, BUN, PW, SHARE, FB, CNT, CLK, COL, SH2

_N = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 8: "eighths"}


def _rest(tot, d, n, what):
    e = tot // d
    left = d - n
    return S([f"Count out {tot} counters for the {what}.", f"Share them into {d} equal groups: {e} in each.", f"{n} groups are used. {left} group{'s' if left > 1 else ''} left: {left * e}."],
             [f"Draw a bar of {tot} in {d} equal parts of {e}.", f"Shade {n} parts. The rest is {left} part{'s' if left > 1 else ''}: {left * e}."],
             "“Find 1 part first. Then count the parts that are left.”", [SHARE(tot, d, e), PW(tot, [n * e, "?"], answer=left * e), FB(d, n)])


def _whole(left, d, spent, unit="dirhams"):
    parts = d - spent
    e = left // parts
    return S([f"Make {left} {unit} with play coins. It is {parts} equal parts.", f"Share it into {parts} groups: {e} in each.", f"The whole is {d} parts: {d} × {e} = {d * e}."],
             [f"Draw a bar in {d} equal parts. Label {parts} parts {left} together.", f"Each part is {e}. Write {e} in every part. Add."],
             "“Find 1 part. Then find all the parts.”", [PW("?", [e * spent, left], answer=d * e), SHARE(d * e, d, e)])


sup(L, {
    "prereq": [
        S(["Share 15 counters into 5 equal groups: 3 each.", "Take 3 groups: 9."], ["Draw a bar of 15 in 5 parts of 3. Shade 3 parts: 9."],
          "“Divide by 5. Then take 3 parts.”", [SHARE(15, 5, 3), FB(5, 3)]),
        S(["Fold a paper strip into 5 parts. Shade 3.", "Count the parts not shaded: 2 fifths."], ["Draw a bar in 5 parts. Shade 3. 2 parts are white."],
          "“3 fifths and 2 fifths make the whole.”", [FB(5, 3)]),
        S(["Share 10 rods (100) into 2 equal groups: 5 rods each.", "5 rods is 50."], ["Draw a bar of 100 in 2 equal parts of 50."], "“Half of 100 is 50.”",
          [SHARE(100, 2, 50), BUN(100)]),
    ],
    "ido": [_rest(15, 5, 3, "balloons"),
            S(["Lay out a 10 m rope (or 10 cubes) for the race.", "Split it into 5 equal parts: 2 each. 4 parts are run.", "1 part is left: 2 km."],
              ["Draw a bar of 10 in 5 parts of 2. Shade 4 parts.", "1 part is left: 2."], "“Find 1 part. 1 part is left.”", [SHARE(10, 5, 2), PW(10, [8, "?"], answer=2)]),
            _whole(40, 3, 1)],
    "wedo": [_rest(32, 8, 7, "children"),
             S(["Share 20 counters into 5 groups: 4 each.", "4 fifths is 4 groups: 16. 20 take away 1 fifth (4) is also 16."], ["Draw a bar of 20 in 5 parts. Shade 4. The white part is 4."],
               "“4 fifths is the whole take away 1 fifth.”", [SHARE(20, 5, 4), FB(5, 4)]),
             S(["Make a tower of cubes: 2 white (milk), 6 blue (water), 3 red (juice).", "Count all the cubes: 11. 3 are red."], ["Draw a bar of 11 parts. Shade 3 for juice."],
               "“The whole is all 11 votes. 3 out of 11 chose juice.”", [FB(11, 3), CNT(11)]),
             S(["Make 170 dh: 1 note of 100 and 7 coins of 10.", "Share the 100: 50 each. Share the 70: 35 each.", "50 + 35 = 85 each."],
               ["Draw a bar of 170 split into 100 and 70.", "Halve each part: 50 and 35."], "“Split 170 into 100 and 70. Halve each part.”",
               [SHARE(170, 2, 85), PW(170, [100, 70])])],
    "youdo": [_rest(12, 4, 1, "dates"),
              S(["Lay out 20 cubes for the 20 km walk. Split into 4 equal parts: 5 each.", "3 parts are walked. 1 part is left: 5 km."],
                ["Draw a bar of 20 in 4 parts of 5. Shade 3. 1 part is left."], "“1 part is left: 5.”", [SHARE(20, 4, 5), PW(20, [15, "?"], answer=5)]),
              S(["Share 10 counters into 5 groups: 2 each.", "3 groups is 6. 1 group is 2. 6 + 2 = 8."], ["Draw a bar of 10 in 5 parts. Shade 3, then 1 more: 4 parts, 8."],
                "“3 fifths and 1 fifth make 4 fifths.”", [SHARE(10, 5, 2), FB(5, 4)]),
              _rest(18, 3, 2, "cakes"),
              S(["Share 8 counters into 4 groups. Take 3 and 1: all 4 groups, 8. True.", "Share 9 into 3 groups. Take 1 and 2: all 3 groups, 9, not 6. False."],
                ["Draw each bar. Shade the parts. All parts shaded is the whole."], "“All the parts together make the whole amount.”", [FB(4, 3), FB(3, 2), SHARE(9, 3, 3)]),
              _whole(30, 4, 1),
              S(["Count 24 counters. Share into 4 groups: 6 each. Eat 1 group: 18 left.", "Share the 18 into 3 groups: 6 each. Give 1 group: 12 left."],
                ["Draw a bar of 24 in 4 parts. Cross out 1.", "Draw a bar of 18 in 3 parts. Cross out 1. 12 is left."], "“Do one step at a time.”",
                [SHARE(24, 4, 6), SHARE(18, 3, 6)]),
              S(["Share 20 counters into 5 groups: 4 each.", "Take 2 groups (8) and 3 groups (12). All 5 groups: 20."], ["Draw a bar of 20 in 5 parts. Shade 2 red, 3 blue. No part is white."],
                "“2 fifths and 3 fifths make 5 fifths: the whole.”", [FB(5, 2), SHARE(20, 5, 4)])],
    "exit": [_rest(15, 5, 2, "cakes"), _whole(8, 3, 1)],
})

warm(L, [
    Wn("In this box we find 5 × 6.", ["6 groups of 5.", "Count in 5s: 5, 10 ... 30.", "Write 30."],
       "5 × 6 is 6 equal groups of 5.", "Frame: “6 groups of 5 is ___.”", "Count in 5s on fingers.",
       "Writing 11 (5 + 6). Response: “× means groups. Count in 5s.”", [EQ(6, 5), ARR(6, 5)],
       S(["Make 6 groups of 5 counters.", "Count in 5s: 5, 10 ... 30."], ["Draw 6 rows of 5 dots."], "“6 fives is 30.”", [ARR(6, 5)])),
    Wn("In this box we count the sides.", ["Put a dot on one side.", "Count each side once.", "Stop at the dot: 5."],
       "This shape has 5 straight sides: a pentagon.", "Frame: “It has ___ sides.”", "Trace each side with a finger.",
       "Counting a side twice. Response: “Mark where you start.”", [SH2(["pentagon"])],
       S(["Make the shape with 5 straws.", "Count the straws: 5."], ["Draw the shape. Tick each side."], "“5 sides.”", [SH2(["pentagon"])])),
    Wn("In this box we subtract 23 from 56.", ["Ones: 6 − 3 = 3.", "Tens: 5 − 2 = 3.", "Write 33."],
       "Subtract the ones, then the tens.", "Frame: “5 tens take away 2 tens is 3 tens.”", "Build 56 with base 10.",
       "Writing 79 (added). Response: “The sign is minus. Take away.”", [COL("-", 56, 23)],
       S(["Build 56. Take away 2 rods and 3 cubes.", "Count what is left: 33."], ["Draw 5 sticks and 6 dots. Cross out 2 sticks and 3 dots."],
         "“Take away the ones, then the tens.”", [BUN(56), COL("-", 56, 23)])),
    Wn("In this box we read the time.", ["The long hand points to 3: 15 minutes.", "The short hand is just past 4.", "Write 4:15."],
       "Quarter past 4 is 4:15: 15 minutes past 4.", "Frame: “It is 4:15.”", "Use a real clock. Count in 5s to 3.",
       "Writing 3:20 (reading the hands the wrong way). Response: “The short hand is the hour.”", [CLK("4:15", digital=True, hands=True)],
       S(["Set a toy clock to 4 o’clock. Move the long hand to 3.", "Count in 5s: 5, 10, 15. 4:15."], ["Draw a clock. Shade the quarter from 12 to 3."],
         "“15 minutes past 4 is 4:15.”", [CLK("4:15", digital=True, hands=True)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Fractions of an amount are beyond Grade 2 (3.NF.A.1, 4.NF.B.4)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 6 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': '?', 'answer': 30}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 − 23 with your number cards.', choices=[32, 33, 34], answer=33, correct_when='Shows 33 (the number cards): 33'),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['4:10', '4:15', '4:20'], answer='4:15', correct_when='Points to or taps 4:15: 4:15', tool={'k': 'clock', 'time': '4:15', 'digital': True, 'hands': True}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 5, 9], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 5, 'each': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 fifth', '2 fifths', '3 fifths'], answer='2 fifths', correct_when='Points to or taps 2 fifths: 2 fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[20, 50, 98], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'barmodel', 'mode': 'share', 'total': 100, 'groups': 2, 'each': 50}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many are green on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 15 ÷ 5 = 3. The rest is 2 parts: 2 × 3 = 6 green balloons.', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 5, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 10 ÷ 5 = 2. 1 part is left: 2 km.', tool={'k': 'barmodel', 'mode': 'share', 'total': 10, 'groups': 5, 'each': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 dirhams after the steps: 40 dirhams is 2 parts. 40 ÷ 2 = 20 in one part. 3 × 20 = 60 dirhams.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [20, 40]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many do not on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 32 ÷ 8 = 4. 1 part does not: 4 children.', tool={'k': 'barmodel', 'mode': 'share', 'total': 32, 'groups': 8, 'each': 4}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 4 fifths of 20 = 16. 20 − 4 = 16.', tool={'k': 'fractionbar', 'den': 5, 'shaded': 4}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 out of 11', '3 out of 11', '4 out of 11'], answer='3 out of 11', correct_when='Points to or taps 3 out of 11: 3 out of 11 (2 + 6 + 3 = 11 in all)', tool={'k': 'fractionbar', 'den': 11, 'shaded': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[84, 85, 86], answer=85, correct_when='Shows 85 dirhams after the steps: 100 ÷ 2 = 50. 70 ÷ 2 = 35. 50 + 35 = 85 dirhams.', tool={'k': 'barmodel', 'mode': 'share', 'total': 170, 'groups': 2, 'each': 85}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many are left on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 dates (fingers or the 9 card): 9 dates (3 eaten, 3 parts of 3 left)', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 km (fingers or the 5 card): 5 km (20 ÷ 4 = 5, 1 part left)', tool={'k': 'barmodel', 'mode': 'share', 'total': 20, 'groups': 4, 'each': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 (6 + 2)', tool={'k': 'barmodel', 'mode': 'share', 'total': 10, 'groups': 5, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cakes on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 18 ÷ 3 = 6. The rest is 1 part: 6 plain cakes.', tool={'k': 'barmodel', 'mode': 'share', 'total': 18, 'groups': 3, 'each': 6}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True (6 + 2 = 8). False (3 + 6 = 9).', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[40, 120, 10, 30], answer=40, correct_when='Points to or taps 40: a) 40 dirhams (30 is 3 parts, 10 in each, 4 parts = 40)', tool={'k': 'barmodel', 'mode': 'share', 'total': 40, 'groups': 4, 'each': 10}),
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ eaten, ___ left.', correct_when='Says 6 eaten, 18 left (or holds up the number cards): 24 ÷ 4 = 6 eaten, 18 left. 18 ÷ 3 = 6 to Mo. 18 − 6 = 12 candies.', tool={'k': 'barmodel', 'mode': 'share', 'total': 24, 'groups': 4, 'each': 6}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 12. 2 fifths + 3 fifths = 5 fifths, the whole bar, so 8 + 12 = 20.', tool={'k': 'fractionbar', 'den': 5, 'shaded': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many are plain on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 (15 ÷ 5 = 3, 3 parts × 3)', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 5, 'each': 3}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['11 dirhams', '12 dirhams', '13 dirhams'], answer='12 dirhams', correct_when='Points to or taps 12 dirhams: 12 dirhams (8 is 2 parts, 4 each, 3 × 4)', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 3, 'each': 4}),
    ],
})
