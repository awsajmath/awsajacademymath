"""G3 · Multiply three numbers.
Sources: WRM Y4 Autumn Block 4 Step 13 (teaching slides, worksheet Q1 to Q9, answers) and its Guide D teaching guide
(Curriculum Hub). Pictures are our own: copies of one small dot array (4 groups of 3 × 2), digit cards and big number
sentences with landscape write-in boxes (defs/_yb04.py)."""
import svg
from lessons import BOX, choices, money_svg
from defs._yb04 import (finish, N, guide, warm_guide, gd, W, vis, fr, big, eq, cards, arr_groups)

E3 = lambda last: eq([None, "×", None, "×", None, "=", last], fs=34, bw=66, bh=52)

L = dict(
    id="G3_Multiply_three_numbers", warm_h=30, check_h=48,
    tools=["array", "multchart", "counters", "equalgroups"],
    grade="Grade 3",
    title="Multiply three numbers",
    ican="I can multiply three numbers: two numbers first, then the third.",
    ccss="3.OA.B.5",
    wrm="WRM Year 4 · Autumn Block 4 · Step 13",
    warm4=[
        W(big("64 + 28 ="), "92", "64 + 28 = ___", "Add and subtract", "fluency", calc=True),
        W(f'Add the fractions.{big(f"2/7 + 3/7 = {BOX}")}', "5/7", "2/7 + 3/7 = ___", "Fractions", "last week"),
        W(f'Write the total.{vis(money_svg([1], [25, 10], grade="Grade 3"))}{fr(f"QR {BOX} and {BOX} dh")}', "QR 1 and 35 dh",
          "A QR 1 note, a 25 dh coin and a 10 dh coin. Total = QR ___ and ___ dh", "Money", "last month"),
        W(f'Write the time.{vis(svg.clock(4, 35, r=70))}{fr(f"{BOX} : {BOX}")}', "4:35", "What time is it?", "Time", "last term"),
    ],
    prereq=[
        dict(q=f'{big(f"5 × 6 = {BOX}")}{big(f"6 × 5 = {BOX}")}', a="30 and 30", slide="5 × 6 = ___ and 6 × 5 = ___"),
        dict(q=f'Count the dots.{vis(svg.dot_array(3, 4, r=10, gap=27))}{fr(f"3 × 4 = {BOX}")}', a="12",
             slide="3 rows of 4 dots: 3 × 4 = ___"),
        dict(q=f'Find the factor.{vis(eq(["4", "×", None, "=", "24"], fs=34, bw=60, bh=50))}', a="6", slide="4 × ___ = 24"),
    ],
    intro=dict(
        vocab=[("factor", "a number we multiply"), ("product", "the answer when we multiply"), ("order", "which number comes first")],
        svg=arr_groups(4, 3, 2, label=True),
        rule="Multiply two numbers first. Then multiply by the third number. The order does not change the product.",
        stem="First ___ × ___ = ___. Then ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Write the multiplications for the arrays.", svg=arr_groups(4, 3, 2, label=True),
             work=fr(f"3 × 2 = {BOX}") + fr(f"{BOX} × 4 = {BOX}"), a="3 × 2 = 6. 6 × 4 = 24. So 3 × 2 × 4 = 24.",
             notes="SAY: 'One array is 3 rows of 2: 3 × 2 = 6.' Touch each array: 'There are 4 arrays. 4 groups of 6.' Write 6 × 4 = 24. "
                   "SAY: 'So 3 × 2 × 4 = 24. Multiply two numbers first, then the third.'"),
        dict(prompt="Use the cards 2, 5 and 3. Does the order change the product?", svg=cards([2, 5, 3]),
             work=fr(f"2 × 5 = 10, then 10 × 3 = {BOX}") + fr(f"3 × 5 = 15, then 15 × 2 = {BOX}"), a="30 and 30. The order does not change the product.",
             notes="Write 2 × 5 × 3. 'First 2 × 5 = 10. Then 10 × 3 = 30.' Swap the cards: 3 × 5 × 2. '3 × 5 = 15. 15 × 2 = 30.' "
                   "ASK: 'Same product?' (Yes.) SAY: 'The factors are the same, so the product is the same.'"),
        dict(prompt="Find the easiest pair first. Work out 2 × 9 × 5.",
             work=fr(f"2 × 5 = {BOX}") + fr(f"{BOX} × 9 = {BOX}"), a="2 × 5 = 10. 10 × 9 = 90.",
             notes="THINK ALOUD: '2 × 9 is 18, then 18 × 5 is hard. Is there an easier pair? 2 × 5 = 10.' Circle 2 and 5. "
                   "'10 × 9 = 90.' SAY: 'I chose 2 × 5 because it makes 10.'"),
    ],
    wedo=[
        dict(prompt="Write the multiplications for the arrays.", svg=arr_groups(3, 2, 4, label=True),
             work=fr(f"2 × 4 = {BOX}") + fr(f"{BOX} × 3 = {BOX}"), a="2 × 4 = 8. 8 × 3 = 24.",
             notes="ASK: 'What is one array?' (2 × 4 = 8.) 'How many arrays?' (3.) Partners say the stem: 'First 2 × 4 = 8. Then 8 × 3 = 24.'"),
        dict(prompt="Find the easiest pair. Work out 2 × 4 × 5.",
             work=fr(f"{BOX} × {BOX} = {BOX}") + fr(f"{BOX} × {BOX} = {BOX}"), a="2 × 5 = 10. 10 × 4 = 40.",
             notes="ASK: 'Which pair makes 10?' (2 and 5.) Circle them. '10 × 4 = 40.' Cold call one student to say the stem."),
        dict(prompt="True or false? 12 × 4 = 2 × 6 × 4", svg=eq(["12 × 4", "=", "2 × 6 × 4"], fs=34),
             work=choices(["True", "False"]) + fr(f"2 × 6 = {BOX}"), a="True. 2 × 6 = 12, so both sides are 12 × 4 = 48.",
             notes="ASK: 'What is 2 × 6?' (12.) 'So 2 × 6 × 4 is 12 × 4.' Both sides are the same. True. No need to work out 48."),
        dict(prompt="Eggs come in boxes of 2 rows of 3. Find the eggs in 4 boxes.", svg=arr_groups(4, 2, 3),
             work=fr(f"2 × 3 = {BOX}") + fr(f"{BOX} × 4 = {BOX} eggs"), a="2 × 3 = 6. 6 × 4 = 24 eggs.",
             notes="ASK: 'How many eggs in 1 box?' (2 × 3 = 6.) 'How many boxes?' (4.) Partners write 6 × 4 = 24. Say: '24 eggs.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the multiplications for the arrays.", svg=arr_groups(2, 2, 5, label=True),
             work=fr(f"2 × 5 = {BOX}") + fr(f"{BOX} × 2 = {BOX}"), a="2 × 5 = 10. 10 × 2 = 20."),
        dict(stars=1, prompt="Work out.", work=big("2 × 3 × 6 ="), calc=True, a="36 (2 × 3 = 6, 6 × 6 = 36)"),
        dict(stars=1, prompt="Complete. Work out 2 × 5 × 7.",
             work=fr(f"2 × 5 = {BOX}") + fr(f"{BOX} × 7 = {BOX}"), a="2 × 5 = 10. 10 × 7 = 70."),
        dict(stars=2, prompt="Work out.", work=big("3 × 6 × 10 ="), calc=True, a="180 (3 × 6 = 18, 18 × 10 = 180)"),
        dict(stars=2, prompt="True or false? 7 × 8 = 7 × 4 × 2", svg=eq(["7 × 8", "=", "7 × 4 × 2"], fs=34),
             work=choices(["True", "False"]) + fr(f"4 × 2 = {BOX}"), a="True. 4 × 2 = 8."),
        dict(stars=2, prompt="Use the cards 3, 5 and 6. Write 2 different multiplications.", svg=svg.stack(cards([3, 5, 6]), E3(None), E3(None), gap=16), work="",
             a="For example 3 × 5 × 6 = 90 and 5 × 6 × 3 = 90. Every order makes 90."),
        dict(stars=3, multistep=True, prompt="The library has 3 bookcases. Each bookcase has 4 shelves. Each shelf has 5 books. Find the books.",
             work=fr(f"3 × 4 × 5 = {BOX} books"), a="60 books (4 × 5 = 20, 20 × 3 = 60)"),
        dict(stars=3, prompt="Write 30 as the product of 3 numbers. Find 2 ways.",
             svg=svg.stack(E3("30"), E3("30"), gap=16), work="", a="For example 2 × 3 × 5, 1 × 5 × 6, 1 × 3 × 10, 1 × 2 × 15 (any order)."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 3 × 4 × 5. Circle the pair you multiply first.", svg=eq(["3", "×", "4", "×", "5", "=", None], fs=44),
             work="", a="60 (for example 4 × 5 = 20, 20 × 3 = 60)"),
        dict(wide=True, prompt="Is 2 × 7 × 4 = 4 × 7 × 2? Circle True or False.", svg=eq(["2 × 7 × 4", "=", "4 × 7 × 2"], fs=40),
             work=choices(["True", "False"]), a="True. The order does not change the product (56)."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 13 · Multiply three numbers"
L["guide_url"] = "https://drive.google.com/file/d/1nlqmjs9qSU-C-S6zeUda4lv8mtr0Xyjb/view"
L["student_intro"] = "In this lesson we will multiply three numbers. We multiply two numbers first, then the third."
L["guide"] = guide(
    one="To multiply three numbers, multiply two of them first, then multiply by the third; the order does not change the product: “First ___ × ___ = ___. Then ___ × ___ = ___.”",
    dnm="multiply ALL three numbers. Many students stop after the first pair. Choosing an easy pair (2 × 5 = 10) makes the work easier.",
    model="Copies of one small array: 4 groups of (3 × 2) = 6 × 4 = 24. Then digit cards in every order.",
    avoid="A fixed left-to-right rule. Formal column multiplication.",
    strands=["add and subtract", "fractions", "money", "time"],
    checks=["Commutative facts: 5 × 6 = 6 × 5 = 30.", "Read an array: 3 rows of 4 = 3 × 4 = 12.", "Factor pair of 24: 4 × 6."],
    gate="if two-number facts and “the order can swap” are not secure, do not start three numbers. Run the instructional assistant pre-teach (table games) first.",
    vocab=[("factor", "a number we multiply"), ("product", "the answer when we multiply"), ("order", "which number comes first")],
    words=["“Which two will you multiply first? Why that pair?”", "“One array is 3 × 2. How many arrays?”",
           "“Does changing the order change the product?”", "“Can you make 10 first?”"],
    routine="Read it, find the easiest pair, multiply it, multiply by the third, say the stem. Rehearse: choral, partner, alone.",
    route=["One array: 3 × 2 = 6.", "4 copies of the array: 6 × 4 = 24, so 3 × 2 × 4 = 24.", "Digit cards 2, 5, 3 in two orders: both 30.",
           "Choose the easiest pair: 2 × 5 = 10 first."],
    ido_watch=["<b>Stops after two numbers:</b> “How many arrays? Multiply by that too.”", "<b>Tries all three at once:</b> “One pair first. Write it down.”"],
    talk="Partner A says the pair to multiply first, partner B says why; both say the stem.",
    wedo_watch=["<b>Order changes the product:</b> swap the cards and multiply again: same product.",
                "<b>Works out both sides for true or false:</b> “Look for 2 × 6 = 12 first. No need to work it all out.”"],
    stuck="Use smaller numbers (2 × 2 × 3) with cubes or counters, then return.",
    indep="Check every student's first ★ problem within 2 minutes. Keep a multiplication chart and counters on the tables.",
    skip="Protect: two first, then the third, with arrays. Leave the ★★★ library and “30 in 2 ways” until the two-step method is secure.",
    exits=["3 × 4 × 5 = 60. Shows: two-step method and choosing a pair.", "2 × 7 × 4 = 4 × 7 × 2: true. Shows: the order does not change the product."],
    show="Show 2 × 5 × 8. “Which pair do you multiply first? Why?” (2 × 5 = 10, 10 × 8 = 80.)",
    stems="“First ___ × ___ = ___. Then ___ × ___ = ___.” “I chose ___ × ___ first because ___.” “The order does not change the product.”",
    support="Counters, linking cubes and a multiplication chart (read down the columns).")
L["warm_guide"] = warm_guide(["add and subtract", "fractions", "money", "time"],
                             "Read the boxes aloud. Have a 100 square, fraction strips, play QR notes and dirham coins, and a clock.")
L["learn_guide"] = gd(intro="In this lesson we will multiply three numbers.",
                      point="Multiply two numbers first, then the third. 4 groups of 3 × 2 is 4 groups of 6, so the product is 24.",
                      ell="Pre-teach 3 words: factor, product, order. Point: factors go in, the product is the answer.",
                      student="“First ___ × ___ = ___. Then ___ × ___ = ___.” Rehearse: choral, partner, alone.",
                      tier2="Build one 3 × 2 array with cubes, then 3 more copies. Count the arrays: 4 groups of 6.")

AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MC = lambda col, row: {"k": "multchart", "col": col, "row": row, "hit": [row, col]}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}

finish(L, {
    "prereq": [
        N("In this problem we multiply 5 × 6 and 6 × 5.", "The order of two factors does not change the product: 5 groups of 6 and 6 groups of 5 are both 30.",
          ["Work out 5 × 6.", "Work out 6 × 5.", "Say: “Same factors, same product.”"],
          "Frame: “5 × 6 = ___. 6 × 5 = ___.”", "Show a 5 by 6 array, then turn it: same dots.",
          "Different answers. Response: “Turn the array. Did any dots go away?”", tools=[AR(5, 6), MC(6, 5)]),
        N("In this problem we find the product for an array.", "An array shows rows × columns: 3 rows of 4 is 12.",
          ["Count the rows: 3.", "Count in each row: 4.", "Multiply: 3 × 4 = 12."],
          "Point: rows go across. Frame: “There are ___ rows of ___.”", "Cover all rows but one. Count the dots in one row.",
          "Writing 3 + 4 = 7. Response: “3 rows of 4. Is that add or groups of?”", tools=[AR(3, 4)]),
        N("In this problem we find the factor that goes with 4 to make 24.", "Factors multiply to make the product. 4 groups of 6 make 24.",
          ["Count in 4s to 24.", "Count your steps: 6.", "Write 6."],
          "Frame: “4 × ___ = 24.”", "Count in 4s on fingers: 4, 8, 12, 16, 20, 24.",
          "Writing 20 (24 − 4). Response: “4 times what? Count in 4s.”", tools=[MC(4, 6), EG(4, 6)],
          stuck="Gate: if facts are not secure, run the instructional assistant pre-teach table games first."),
    ],
    "ido": [
        N("In this problem we see 3 × 2 × 4 in arrays.", "One array is 3 × 2 = 6. There are 4 arrays, so 4 groups of 6 = 24. The array shows why we multiply two first.",
          ["Look at one array: 3 × 2 = 6.", "Count the arrays: 4.", "Multiply: 6 × 4 = 24.", "Say: “3 × 2 × 4 = 24.”"],
          "Touch one array and say “3 rows of 2”. Frame: “There are ___ groups of ___.”", "Build one 3 × 2 array with cubes, then 3 more.",
          "Stopping at 6. Response: “That is one array. How many arrays?”", tools=[AR(3, 2), EG(4, 6)],
          say="“One array is 6. There are 4 arrays. 6 × 4 = 24.”", student="“First 3 × 2 = 6. Then 6 × 4 = 24.”"),
        N("In this problem we use the cards 2, 5 and 3 in two orders.", "The same three factors give the same product in any order: 30 both times.",
          ["Work out 2 × 5 = 10.", "Then 10 × 3 = 30.", "Swap: 3 × 5 = 15, 15 × 2 = 30.", "Compare: both 30."],
          "Frame: “The order does not change the product.” Choral, then partners.", "Use 3 real cards. Move them and multiply again.",
          "Thinking a new order gives a new product. Response: “Same factors? Then same product.”", tools=[EG(3, 10), MC(5, 3)],
          student="“The order does not change the product.”"),
        N("In this problem we find the easiest pair in 2 × 9 × 5.", "2 × 5 = 10 is an easy pair. Then 10 × 9 = 90. We pick the pair that makes 10.",
          ["Look for a pair that makes 10.", "Circle 2 and 5: 2 × 5 = 10.", "Multiply 10 × 9 = 90."],
          "Frame: “I chose ___ × ___ first because it makes ___.”", "Forced choice: “2 × 9 or 2 × 5 first?”",
          "Doing 2 × 9 = 18, then 18 × 5. Response: “Can you make 10 first?”", tools=[MC(9, 10)],
          student="“I chose 2 × 5 first because it makes 10.”"),
    ],
    "wedo": [
        N("In this problem we write 2 × 4 × 3 from arrays.", "One array is 2 × 4 = 8. There are 3 arrays: 8 × 3 = 24.",
          ["Find one array: 2 × 4 = 8.", "Count the arrays: 3.", "Write 8 × 3 = 24."],
          "Partners say the stem together.", "Cover two arrays. Count one array first.",
          "Writing 2 × 4 × 3 = 9 (adding). Response: “Groups of: multiply.”", tools=[AR(2, 4), EG(3, 8)]),
        N("In this problem we find the easiest pair in 2 × 4 × 5.", "2 × 5 = 10 makes the work easy: 10 × 4 = 40.",
          ["Find the pair that makes 10: 2 and 5.", "Multiply 2 × 5 = 10.", "Multiply 10 × 4 = 40."],
          "Frame: “First ___ × ___ = 10.”", "Highlight 2 and 5 with one color.",
          "Doing 2 × 4 = 8, then 8 × 5 and getting stuck. Response: “Try 2 × 5 first.”", tools=[MC(4, 10)]),
        N("In this problem we check if 12 × 4 = 2 × 6 × 4.", "2 × 6 = 12, so 2 × 6 × 4 is 12 × 4. Same product: true. We reason, we do not need to work it out.",
          ["Look at 2 × 6.", "2 × 6 = 12.", "So both sides are 12 × 4.", "Circle True."],
          "Thumbs up for true, down for false. Frame: “It is true because ___.”", "Show 12 counters as 2 groups of 6.",
          "Working out both sides and making a slip. Response: “Find 2 × 6 first. What do you see?”", tools=[AR(2, 6), MC(12, 4)]),
        N("In this problem we find the eggs in 4 boxes of 2 rows of 3.", "One box is 2 × 3 = 6 eggs. 4 boxes is 6 × 4 = 24 eggs.",
          ["Find the eggs in 1 box: 2 × 3 = 6.", "Count the boxes: 4.", "Multiply 6 × 4 = 24.", "Write 24 eggs."],
          "Pre-teach “box” and “row” with a real egg box picture. Frame: “1 box has ___ eggs.”", "Draw 4 boxes. Write 6 in each.",
          "Answering 6 (one box). Response: “That is one box. How many boxes?”", tools=[EG(4, 6), AR(2, 3)]),
    ],
    "youdo": [
        N("In this problem we write 2 × 5 × 2 from arrays.", "One array is 2 × 5 = 10. Two arrays: 10 × 2 = 20.",
          ["Find one array: 2 × 5 = 10.", "Count the arrays: 2.", "Write 10 × 2 = 20."],
          "Frame: “There are ___ groups of ___.”", "Touch and count one array first.",
          "Writing 10. Response: “How many arrays?”", tell="“Find one array first. Then count the arrays.”", tools=[AR(2, 5), EG(2, 10)]),
        N("In this problem we work out 2 × 3 × 6.", "Multiply two first: 2 × 3 = 6. Then 6 × 6 = 36.",
          ["Multiply 2 × 3 = 6.", "Write 6.", "Multiply 6 × 6 = 36."],
          "Frame: “First ___. Then ___.”", "Use the multiplication chart: column 6, down to row 6.",
          "Writing 11 (adding). Response: “Is it × or +?”", tell="“Write the first product. Then multiply again.”", tools=[MC(6, 6)]),
        N("In this problem we work out 2 × 5 × 7.", "2 × 5 = 10, then 10 × 7 = 70. Making 10 first is easy.",
          ["Multiply 2 × 5 = 10.", "Multiply 10 × 7 = 70."],
          "Frame: “2 × 5 = ___.”", "Count in 10s seven times.",
          "Stopping at 10. Response: “Multiply by the third number too.”", tell="“Look for a pair that makes 10.”", tools=[MC(7, 10)]),
        N("In this problem we work out 3 × 6 × 10.", "3 × 6 = 18. Then 18 × 10 = 180: the digits move one place to the left.",
          ["Multiply 3 × 6 = 18.", "Multiply 18 × 10 = 180."],
          "Frame: “18 × 10 = ___.”", "Use a place value chart for × 10.",
          "Writing 1,800 or 108. Response: “× 10: each digit moves one place left.”", tell="“Do 3 × 6 first. Then × 10.”",
          tools=[MC(6, 3), {"k": "pvchart", "digits": 180}]),
        N("In this problem we check if 7 × 8 = 7 × 4 × 2.", "4 × 2 = 8, so 7 × 4 × 2 is 7 × 8. True.",
          ["Look at 4 × 2.", "4 × 2 = 8.", "Both sides are 7 × 8.", "Circle True."],
          "Frame: “It is true because 4 × 2 = ___.”", "Show 8 counters as 4 groups of 2.",
          "Circling False because the sides look different. Response: “What is 4 × 2?”", tell="“Look for a pair that makes 8.”", tools=[MC(8, 7), AR(4, 2)]),
        N("In this problem we use 3, 5 and 6 in 2 orders.", "Every order of 3, 5 and 6 makes 90. The order does not change the product.",
          ["Write the 3 cards in one order.", "Multiply two, then the third.", "Write a new order.", "Check: the same product, 90."],
          "Frame: “___ × ___ × ___ = ___.”", "Give 3 paper cards to move.",
          "Getting different products. Response: “Check the first pair again. Same factors, same product.”",
          tell="“Use each card once in each line.”", tools=[MC(6, 5)]),
        N("In this problem we find the books in the library.", "3 bookcases × 4 shelves × 5 books. 4 × 5 = 20 books in a bookcase. 20 × 3 = 60.",
          ["Find the books in 1 bookcase: 4 × 5 = 20.", "Count the bookcases: 3.", "Multiply 20 × 3 = 60.", "Write 60 books."],
          "Pre-teach bookcase and shelf with a drawing. Frame: “1 bookcase has ___ books.”", "Draw 3 bookcases. Write 20 in each.",
          "Adding 3 + 4 + 5 = 12. Response: “Each shelf has 5. Groups of: multiply.”", tell="“Find the books in 1 bookcase first.”",
          tools=[EG(3, 20), MC(5, 4)], reveals="Uses three factors in a word problem."),
        N("In this problem we write 30 as the product of 3 numbers.", "30 = 2 × 3 × 5. Many ways work: 1 × 5 × 6, 1 × 3 × 10.",
          ["Think of a pair that makes 30: 5 × 6.", "Split 6 into 2 × 3.", "Write 2 × 3 × 5 = 30.", "Find one more way."],
          "Frame: “___ × ___ × ___ = 30.”", "Give 30 counters to make equal groups.",
          "Using + (10 + 10 + 10). Response: “Product means multiply.”", tell="“You can use 1 as a factor.”",
          tools=[EG(5, 6), MC(6, 5)], reveals="Finds factors of a number."),
    ],
    "exit": [
        N("In this problem we work out 3 × 4 × 5.", "Choose a pair, multiply, then multiply by the third.",
          ["Circle a pair: 4 × 5 = 20.", "Multiply 20 × 3 = 60."],
          "Read it aloud once.", "Allow the multiplication chart.",
          "Writing 12 or 20. Response: note who stops after one pair.", tools=[MC(5, 4)], reveals="Two-step method and choosing an easy pair."),
        N("In this problem we check if 2 × 7 × 4 = 4 × 7 × 2.", "The same three factors in a new order: the product does not change.",
          ["Look at the factors on each side: 2, 7, 4.", "Same factors.", "Circle True."],
          "Frame: “It is true because ___.”", "Forced choice only.",
          "Circling False. Response: note it; reteach with digit cards tomorrow.", tools=[MC(7, 8)], reveals="Knows the order does not change the product."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wadd, ARR, EG, MULT, FB, MON, CLK, PV  # noqa: E402


def m3(a, b, d, first=None, extra=None):
    """support card: a × b × d, multiplying one pair first."""
    x, y = first or (a, b)
    z = [v for v in (a, b, d)]
    z.remove(x); z.remove(y); z = z[0]
    p = x * y
    return S([f"Make {x} rows of {y} cubes: {p}.", f"Make {z} of these: {z} groups of {p}.", f"Count them all: {p} × {z} = {p * z}."],
             [f"Draw a {x} by {y} array. Ring it.", f"Draw it {z} times. {p} × {z} = {p * z}."],
             "“Multiply 2 numbers first. Then multiply by the third.”", [ARR(x, y, showTotal=True), EG(z, p, p * z)], extra)


done(L, warm=[
    wadd(64, 28),
    W("In this box we add 2 sevenths + 3 sevenths.", ["Both are sevenths.", "2 + 3 = 5.", "5 sevenths."],
      "Same denominator: add the numerators. The parts stay sevenths.", "Frame: “2 sevenths plus 3 sevenths is ___ sevenths.”", "Shade 2, then 3 more on a sevenths strip.",
      "Writing 5/14. Response: “The parts are still sevenths.”", [FB(7, 5)],
      S(["Fold a strip into 7 parts. Shade 2, then 3 more.", "Count the shaded parts: 5."], ["Draw a bar in 7 parts. Shade 2 and 3 in 2 colors.", "5 sevenths."], "“Add the parts. The part size stays.”", [FB(7, 5)])),
    W("In this box we count a QR 1 note, a 25 dh coin and a 10 dh coin.", ["The note is QR 1.", "Coins: 25, 35 dh.", "QR 1 and 35 dh."],
      "Count the note, then the coins.", "Frame: “QR ___ and ___ dh.”", "Give play money: a QR 1 note, 25 dh and 10 dh.",
      "Writing 36. Response: “Read the number on each coin.”", [MON([1], [25, 10])],
      S(["Lay the note, then the coins.", "Count on: 25, 35 dh."], ["Draw the note and 2 circles: 25 and 10.", "Write QR 1 and 35 dh."], "“Note first, then coins.”", [MON([1], [25, 10])])),
    W("In this box we read the time 4:35.", ["The hour hand is between 4 and 5: 4.", "The minute hand is on 7: count in 5s to 35.", "4:35."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 4:35.",
      "Writing 5:35 or 4:07. Response: “Count the minutes in 5s. Has the hour hand reached 5?”", [CLK("4:35")],
      S(["Set a real clock to 4:35.", "Count the minute hand in 5s: 35."], ["Draw a clock. Write 5, 10 … 35 to the 7.", "Write 4:35."], "“Hour first. Then the minutes past.”", [CLK("4:35")])),
], sup={
    "prereq": [
        S(["Make 5 rows of 6 counters: 30.", "Turn the tray: 6 rows of 5. Still 30."], ["Draw a 5 by 6 array.", "Count it both ways."], "“Turning the array does not change the total.”", [ARR(5, 6, showTotal=True)]),
        S(["Make 3 rows of 4 counters.", "Count in 4s: 4, 8, 12."], ["Draw a 3 by 4 array.", "Count row by row."], "“3 rows of 4 is 12.”", [ARR(3, 4, showTotal=True)]),
        S(["Share 24 counters into 4 equal rows.", "Count one row: 6."], ["Read the 4 column of the chart to 24.", "4 × 6 = 24."], "“4 times what is 24?”", [EG(4, 6, 24), MULT(4, 6)]),
    ],
    "ido": [
        m3(3, 2, 4),
        S(["Make 2 × 5 with cubes: 10. Make 3 of them: 30.", "Make 5 × 3 first: 15. Make 2 of them: 30."], ["Draw both ways as arrays.", "Both are 30."], "“The order does not change the product.”", [EG(3, 10, 30), EG(2, 15, 30)]),
        m3(2, 9, 5, first=(2, 5), extra="2 × 5 = 10 is the easiest pair."),
    ],
    "wedo": [
        m3(2, 4, 3),
        m3(2, 4, 5, first=(2, 5), extra="2 × 5 = 10 is the easiest pair."),
        S(["Make 2 rows of 6 cubes: 12. Make 4 of them: 48.", "Make 12 × 4 another way: 4 rows of 12. Also 48."], ["Draw 12 × 4 and 2 × 6 × 4.", "2 × 6 is 12, so both are 12 × 4."], "“2 × 6 is 12. Both sides are the same.”", [ARR(2, 6, showTotal=True), EG(4, 12, 48)]),
        m3(2, 3, 4, extra="1 box is 2 rows of 3 eggs."),
    ],
    "youdo": [
        m3(2, 5, 2),
        m3(2, 3, 6),
        m3(2, 5, 7),
        m3(3, 6, 10, extra="18 × 10: the digits move 1 place left: 180."),
        S(["Make 7 rows of 8 counters: 56.", "Make 7 rows of 4, then double: 28 + 28 = 56."], ["Draw a 7 by 8 array. Split it into 2 arrays of 7 by 4.", "4 × 2 = 8."], "“4 × 2 is 8, so both sides match.”", [ARR(7, 8, split=4, showTotal=True)]),
        m3(3, 5, 6, extra="Every order gives 90."),
        m3(3, 4, 5, first=(4, 5), extra="1 bookcase: 4 shelves of 5 books."),
        S(["Take 30 cubes. Split them into equal groups, then split each group again.", "5 groups of 6, and each 6 is 2 groups of 3: 5 × 2 × 3."], ["Draw a factor tree: 30 = 5 × 6 = 5 × 2 × 3.", "Try another start: 3 × 10 = 3 × 2 × 5."], "“Split one number into 2 factors.”", [EG(5, 6, 30), MULT(6, 5)]),
    ],
    "exit": [
        m3(3, 4, 5, first=(4, 5)),
        S(["Make 2 × 7 × 4 with cubes: 14 four times: 56.", "Make 4 × 7 × 2: 28 two times: 56."], ["Draw both as arrays.", "Both are 56."], "“The order does not change the product.”", [EG(4, 14, 56), EG(2, 28, 56)]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 64, "b": 28, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 64, "b": 28, "mode": "steps"}, {"k": "pvchart", "digits": 92}],
        [{"k": "fractionbar", "den": 7, "shaded": 5}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 5}}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "5/7", "show": "?"}]}],
        [{"k": "coins", "bills": [1], "coins": [25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 140, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"], [125, 135, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 35 dh", "?"]], "answers": [135]}],
        [{"k": "clock", "time": "4:35"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 35, "show": "?", "answer": 35}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [7]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 6, "total": "?", "answer": 30}, {"k": "multchart", "col": 6, "row": 5, "hit": [5, 6]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 6}, {"k": "multchart", "col": 4, "row": 6, "hit": [6, 4]}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 6}, {"k": "multchart", "col": 2, "hit": [3, 2]}],
        [{"k": "array", "rows": 3, "cols": 10, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 10}, {"k": "multchart", "col": 5, "row": 3, "hit": [3, 5]}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 9, "each": 10, "total": 90}, {"k": "multchart", "col": 9, "row": 10, "hit": [10, 9]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 8}, {"k": "multchart", "col": 4, "hit": [2, 4]}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 10, "total": 40}, {"k": "multchart", "col": 4, "row": 10, "hit": [10, 4]}],
        [{"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 12, "total": 48}, {"k": "multchart", "col": 12, "row": 4, "hit": [4, 12]}],
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 6}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 10}, {"k": "multchart", "col": 5, "hit": [2, 5]}],
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 6, "total": 36}, {"k": "multchart", "col": 6, "row": 6, "hit": [6, 6]}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 10, "total": 70}, {"k": "multchart", "col": 7, "row": 10, "hit": [10, 7]}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 10, "each": 18, "total": 180}, {"k": "multchart", "col": 6, "row": 3, "hit": [3, 6]}],
        [{"k": "array", "rows": 4, "cols": 2, "showTotal": True}, {"k": "areamodel", "a": 4, "b": 2, "units": True}, {"k": "multchart", "col": 8, "row": 7, "hit": [7, 8]}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 15, "total": 90}, {"k": "multchart", "col": 6, "row": 5, "hit": [5, 6]}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 20}, {"k": "multchart", "col": 5, "row": 4, "hit": [4, 5]}],
        [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 6}, {"k": "multchart", "col": 6, "row": 5, "hit": [5, 6]}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 20, "total": 60}, {"k": "multchart", "col": 5, "row": 4, "hit": [4, 5]}],
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 14, "total": 56}, {"k": "multchart", "col": 7, "row": 8, "hit": [8, 7]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "base10", "a": 64, "b": 28, "op": "+", "cols": ["T", "O"]}, {"k": "pvchart", "digits": 92}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 5}, {"k": "fractionbar", "den": 7, "shaded": 5}),
        ({"k": "coins", "bills": [1], "coins": [25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 140, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"], [125, 135, "+10"]], "label": "dh"}),
        ({"k": "clock", "time": "4:35"}, {"k": "clock", "time": "4:35"}),
    ],
    "prereq": [
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "equalgroups", "groups": 4, "each": 6}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "array", "rows": 3, "cols": 2, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 10, "total": 30}, {"k": "array", "rows": 3, "cols": 10, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 12, "total": 48}),
        ({"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 2, "showTotal": True}, {"k": "array", "rows": 4, "cols": 2, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 6}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
    ],
    "exit": [
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 4, "each": 14, "total": 56}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
