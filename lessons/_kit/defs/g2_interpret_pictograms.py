"""Grade 2 · Interpret pictograms.
Sources: WRM Y3 Summer Block 5 (Statistics) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Read pictograms with keys of 1, 2, 5 and 10 (half symbols): find a value,
the most and least, the difference, the total, and check a claim. Two pictograms with different keys can look the same
and show different amounts. Test formats added (2.MD.D.10): true or false, circle all that apply, explain why, multi-step
total and difference. Pictures are our own pictograms with a key. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, TF, pictogram, labeled, CT, CMP)

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
ICE = pictogram(DAYS, [3, 2, 4, 1.5, 2.5], sym="star", key="10 ice creams", head=("Day", "Ice creams sold"), slots=4)
ICE_S = pictogram(DAYS, [3, 2, 4, 1.5, 2.5], sym="star", key="10 ice creams", head=("Day", "Ice creams"), slots=4, slot=False)
CARS = pictogram(["red", "blue", "white", "yellow"], [5, 3.5, 6, 1.5], sym="square", key="2 cars", head=("Color", "Number of cars"), slots=6)
CARS_S = pictogram(["red", "blue", "white", "yellow"], [5, 3.5, 6, 1.5], sym="square", key="2 cars", head=("Color", "Cars"), slots=6, slot=False)
PETS = pictogram(["0 pets", "1 pet", "2 pets", "3 pets"], [4, 6, 5, 2], key="1 child", head=("Pets", "Number of children"), slots=6)
CL3 = pictogram(["Wednesday"], [4], key="5 stickers", head=("Class 3", "Stickers"), slots=4, slot=False, sym="circle")
CL4 = pictogram(["Wednesday"], [4], key="10 stickers", head=("Class 4", "Stickers"), slots=4, slot=False, sym="circle")
PT = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "answer": sum(parts)}
SC = lambda step, to: {"k": "numbertrack", "from": 0, "to": to, "label": f"Count in {step}s"}

WARM4 = [
    calc("5 × 6 =", "30", "Multiply by 5", "fluency"),
    Wm(wq("Write the time 1 hour later.") + fr("3:15 → {S}"), "4:15", "What time is 1 hour after 3:15?", "Time", "last week"),
    calc("45 + 30 =", "75", "Add tens", "last month"),
    Wm(wq("Write how much money.") + fr("25 dh + 25 dh") + fr("+ 10 dh = {S} dh"), "60", "25 dh + 25 dh + 10 dh = ___ dh", "Money", "last term"),
]

L = dict(
    id="G2_Interpret_pictograms", warm_h=30, check_h=46,
    tools=["numbertrack", "barmodel", "counters", "grid"],
    grade="Grade 2",
    title="Interpret pictograms",
    ican="I can read a pictogram with a key. I can compare and find totals.",
    ccss="2.MD.D.10",
    wrm="WRM Year 3 · Summer Block 5 · Step 1",
    prereq=[
        dict(q=big("10 × 4 = {B}"), a="40", slide="10 × 4 = ___", calc=True),
        dict(q=big("Half of 10 = {B}"), a="5", slide="Half of 10 = ___"),
        dict(q=big("40 − 15 = {B}"), a="25", slide="40 − 15 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("pictogram", "a chart that uses symbols to show data"), ("key", "tells what 1 symbol is worth"),
               ("difference", "how many more or fewer")],
        svg=ICE,
        rule="Read the key first. Skip count each row by the key. Half a symbol is half of the key.",
        stem="The key shows 1 star = ___. ___ stars represent ___. ___ more were sold on ___ than on ___.",
    ),
    ido=[
        dict(prompt="Find how many ice creams were sold on Wednesday.", svg=ICE, work=big("{B}"), a="40 ice creams",
             notes="SAY: “1 star = 10 ice creams.” Skip count: 10, 20, 30, 40."),
        dict(prompt="Find how many ice creams were sold on Thursday.", svg=ICE, work=big("{B}"), a="15 ice creams",
             notes="1 star is 10. Half a star is half of 10: 5. 10 + 5 = 15."),
    ],
    wedo=[
        dict(prompt="On which day were the most ice creams sold? Circle.", svg=ICE, work=choices(DAYS), a="Wednesday",
             notes="Same key in every row, so the longest row is the most."),
        dict(prompt="Find how many more were sold on Wednesday than on Tuesday.", svg=ICE, work=big("{B} more"), a="40 − 20 = 20 more",
             notes="2 extra stars: 10, 20. Or 40 − 20 = 20."),
        dict(prompt="True or false? More ice creams were sold on Monday and Tuesday together than on Wednesday.", svg=ICE, work=TF,
             a="True. 30 + 20 = 50. 50 is more than 40.", notes="Find each day, add Monday and Tuesday, then compare."),
        dict(prompt="Find how many ice creams were sold in total.", svg=ICE_S, work=True, a="30 + 20 + 40 + 15 + 25 = 130 ice creams",
             notes="Write each day's value first: 30, 20, 40, 15, 25. Add tens first: 30 + 20 + 40 = 90; 15 + 25 = 40; 90 + 40 = 130."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many cars are red.", svg=CARS, work=big("{B} cars"), a="10 cars"),
        dict(stars=1, prompt="Find how many cars are blue.", svg=CARS, work=big("{B} cars"), a="7 cars (6 and 1)"),
        dict(stars=1, prompt="Which color has the fewest cars? Circle.", svg=CARS, work=choices(["red", "blue", "white", "yellow"]), a="yellow"),
        dict(stars=2, prompt="Find how many more white cars than red cars.", svg=CARS, work=big("{B} more"), a="12 − 10 = 2 more"),
        dict(stars=2, prompt="Circle all the colors with more than 8 cars.", svg=CARS, work=choices(["red", "blue", "white", "yellow"]), a="red and white"),
        dict(stars=2, prompt="Max says: “Blue and yellow together are the same as white.” Is Max right? Explain why.", svg=CARS,
             work=yes_no() + fr("7 + 3 = {S}"), a="No. 7 + 3 = 10, but white is 12."),
        dict(stars=3, prompt="Find how many cars there are in total.", svg=CARS_S, work=True, a="10 + 7 + 12 + 3 = 32 cars"),
        dict(stars=3, prompt="Jo says: “Both classes got the same number of stickers on Wednesday.” Is Jo right? Explain why.",
             svg=labeled([CL3, CL4], gap=40), work=yes_no() + fr("Class 3: {S}") + fr("Class 4: {S}"), a="No. Class 3: 20. Class 4: 40."),
    ],
    exit=[
        dict(prompt="Find how many ice creams were sold on Friday.", svg=ICE, work=big("{B}"), a="25 ice creams"),
        dict(prompt="Find how many more were sold on Wednesday than on Thursday.", svg=ICE, work=big("{B} more"), a="40 − 15 = 25 more"),
    ],
)
L["student_intro"] = "In this lesson we will read pictograms with a key. We will compare rows and find totals."
finish_warm(L, WARM4, "Count in 5s on a number track; use a clock for box 2; add the tens first; count the coins with real dirham coins.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 5 · Step 1 · Interpret pictograms"
L["guide_url"] = "https://drive.google.com/file/d/1xe7RY0IoDrT1uEmsbEfFhRB_03TzpRBs/view"
L["guide"] = guide(
    one="We read pictograms with keys of 1, 2, 5 and 10 by skip counting each row by the key (half a symbol is half the key), then compare, total and check claims: “1 star = ___, so ___ stars represent ___.”",
    dnm="read the key before anything else. Same number of symbols with different keys shows different amounts. How many more is the difference; in total means add every row.",
    model="The pictogram and key with each row's value written at its end; ring the extra symbols for a difference.",
    avoid="Counting symbols as 1s; mixing up the 2 keys when comparing 2 pictograms.",
    strands=["multiply by 5 (fluency)", "time (last week)", "add tens (last month)", "money (last term)"],
    checks=["10 × 4 = 40.", "Half of 10 = 5.", "40 − 15 = 25."],
    gate="if students cannot skip count by 2, 5 and 10 or halve the key, practise that first (TA pre-teach: one row, full symbols, key 2).",
    vocab=[("pictogram", "a chart that uses symbols to show data"), ("key", "tells what 1 symbol is worth"), ("difference", "how many more or fewer")],
    words=["“What does the key show?”", "“How many symbols? So how many altogether?”", "“Half a symbol: what is half of the key?”",
           "“Does the question want a total or a difference?”"],
    routine="Read the key, write each row's value, then answer: compare, total or check.",
    route=["Read the key.", "Read one row by skip counting (Wednesday 40).", "Read a half symbol (Thursday 15).", "Most and least.",
           "Difference: subtract or count the extra symbols.", "Total: add every row.", "Check a claim: true or false."],
    ido_watch=["<b>Says 4 for Wednesday:</b> “Read the key: 1 star is 10.”", "<b>Reads half a star as 1:</b> “Half of the key: half of 10.”"],
    talk="Partner A reads the key and one row. Partner B checks by skip counting. Then they ask each other a how many more question.",
    wedo_watch=["<b>Compares stars, not values:</b> “Write the value at the end of each row first.”",
                "<b>Adds only some days for the total:</b> “Tick each day as you add it.”"],
    stuck="Write the key's skip count above each symbol (10, 20, 30 ...) and read the last number.",
    indep="Check every student's first ★ problem within 2 minutes. Number tracks in 2s, 5s and 10s on the tables. Read each key aloud.",
    skip="Protect: read a row with the key, the difference. Leave the 2-pictogram claim and the total until reading rows is secure.",
    exits=["Friday 25: reads a half symbol.", "25 more: finds the difference."],
    show="Show the 2 sticker pictograms. “Same 4 circles. Same amount? How do you know?” (No: the keys are different.)",
    stems="“The key shows 1 ___ = ___.” “___ symbols represent ___.” “___ more were sold on ___ than on ___.” “In total there are ___.”",
    support="Number tracks in 2s, 5s and 10s, cubes, the pictogram printed big.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: pictogram, key, difference.",
                      point="Each symbol is worth the key, so skip counting a row gives its value; the same symbols with a different key show a different amount.",
                      ell="Point to the key: “1 star represents 10 ice creams.” Students repeat. Skip count Monday together.",
                      student="“1 star = 10, so 3 stars represent 30 ice creams.” Rehearse: choral, partner, on your own.",
                      tier2="Write 10, 20, 30 above the stars in the first row.",
                      watch="Students who count stars as 1s. Response: “What is 1 star worth?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply 10 by 4.", "4 tens is 40.", ["Count in 10s 4 times.", "40."], "Frame: “10 times 4 is 40.”",
          "4 ten rods.", "Writing 14. Response: “4 groups of 10.”", tools=[SC(10, 50)]),
        N("In this problem we halve 10.", "10 in 2 equal parts: 5 and 5.", ["Share 10 into 2.", "5 each."], "Frame: “Half of 10 is 5.”",
          "10 cubes, 2 plates.", "Writing 20. Response: “Half: share into 2.”", tools=[CT(10)]),
        N("In this problem we subtract 15 from 40.", "40 − 10 = 30, 30 − 5 = 25.", ["Take 10: 30.", "Take 5: 25."], "Frame: “40 take away 15 is 25.”",
          "Number line jumps.", "Writing 35. Response: “Take the 10 and the 5.”", tools=[CMP(40, 15, "40", "15")],
          stuck="Gate: if skip counting by the key is not secure, practise on a number track first."),
    ],
    "ido": [
        N("In this problem we read Wednesday.", "1 star = 10, so 4 stars represent 40.", ["Read the key: 10.", "Count the stars: 4.", "Count in 10s: 40."],
          "Frame: “4 stars represent 40 ice creams.”", "Write 10, 20, 30, 40 above the stars.", "Writing 4. Response: “What is 1 star worth?”",
          say="“What does the key show?”", tools=[SC(10, 50)]),
        N("In this problem we read a half star.", "Half a star is half of 10: 5, so 1 and a half stars is 15.", ["1 star: 10.", "Half a star: 5.", "10 + 5 = 15."],
          "Frame: “Half a star represents 5.”", "Fold a paper star or circle.", "Writing 11. Response: “Half of the key.”", tools=[SC(5, 20)]),
    ],
    "wedo": [
        N("In this problem we find the most.", "Same key, so the longest row is the most: Wednesday.", ["Find the longest row.", "Circle Wednesday."],
          "Partner says the frame: “Wednesday has the most.”", "Ruler along the rows.", "Circling Monday (first). Response: “Look for the longest.”", tools=[SC(10, 50)]),
        N("In this problem we compare Wednesday and Tuesday.", "40 − 20 = 20: the 2 extra stars.", ["Wednesday 40.", "Tuesday 20.", "40 − 20 = 20."],
          "Frame: “20 more were sold on Wednesday.”", "Ring the extra stars.", "Writing 2. Response: “Use the key.”", tools=[CMP(40, 20, "Wednesday", "Tuesday")]),
        N("In this problem we check a statement.", "Monday and Tuesday: 30 + 20 = 50. 50 is more than 40, so true.", ["Monday 30, Tuesday 20.", "30 + 20 = 50.", "Wednesday 40.", "50 > 40: True."],
          "Frame: “True. 50 is more than 40.”", "Write each value at the end of its row.", "Comparing stars only. Response: “Find the values first.”",
          tools=[CMP(50, 40, "Mon + Tue", "Wed")]),
        N("In this problem we find the total.", "Add every day: 130.", ["Write 30, 20, 40, 15, 25.", "30 + 20 + 40 = 90.", "15 + 25 = 40.", "90 + 40 = 130."],
          "Frame: “In total 130 ice creams were sold.”", "Pair numbers that make tens.", "Missing a day. Response: “Tick each day.”",
          tools=[PT([30, 20, 40, 15, 25])]),
    ],
    "youdo": [
        N("In this problem we read red.", "1 square = 2 cars: 5 squares is 10.", ["Read the key: 2.", "Count in 2s: 10."], "Frame: “5 squares represent 10 cars.”",
          "Number track in 2s.", "Writing 5. Response: “Read the key.”", tell="“Read the key first.”", tools=[SC(2, 12)]),
        N("In this problem we read blue.", "3 squares (6) and half a square (1): 7.", ["3 squares: 6.", "Half a square: 1.", "6 + 1 = 7."],
          "Frame: “Half a square represents 1 car.”", "Fold a paper square.", "Writing 8. Response: “Half of 2 is 1.”", tell="“Half a symbol is half the key.”",
          tools=[SC(2, 12)]),
        N("In this problem we find the fewest.", "The shortest row: yellow.", ["Find the shortest row.", "Circle yellow."], "Frame: “Yellow has the fewest cars.”",
          "Ruler along the rows.", "Circling white. Response: “Fewest is the shortest.”", tell="“Fewest: the shortest row.”", tools=[SC(2, 12)]),
        N("In this problem we compare white and red.", "★★ 12 − 10 = 2.", ["White 12.", "Red 10.", "12 − 10 = 2."], "Frame: “There are 2 more white cars.”",
          "Ring the extra square.", "Writing 1 (squares). Response: “1 square is 2 cars.”", tell="“Find values, then the difference.”",
          tools=[CMP(12, 10, "white", "red")]),
        N("In this problem we circle all colors more than 8.", "★★ Red 10 and white 12 are more than 8.", ["Write each value.", "Check: more than 8?", "Circle red and white."],
          "Frame: “Red and white have more than 8.”", "Write values at the row ends.", "Circling blue (7). Response: “Is 7 more than 8?”",
          tell="“Circle ALL the colors.”", tools=[SC(2, 12)]),
        N("In this problem we check Max's idea.", "★★ Blue 7 + yellow 3 = 10, but white is 12: Max is wrong.", ["Blue 7.", "Yellow 3.", "7 + 3 = 10.", "White 12: No."],
          "Frame: “No. 7 + 3 = 10, not 12.”", "Write each value first.", "Agreeing because the rows look close. Response: “Find the values.”",
          tell="“Check with numbers.”", tools=[CMP(12, 10, "white", "blue + yellow")]),
        N("In this problem we find the total.", "★★★ 10 + 7 + 12 + 3 = 32.", ["Write 10, 7, 12, 3.", "7 + 3 = 10.", "10 + 10 + 12 = 32."],
          "Frame: “There are 32 cars in total.”", "Make 10 first (7 + 3).", "Adding squares (16). Response: “Add cars, not squares.”",
          tell="“Find each value. Then add.”", reveals="Totals with a key of 2. Skip if overloaded.", tools=[PT([10, 7, 12, 3])]),
        N("In this problem we compare 2 pictograms.", "★★★ Same 4 circles, different keys: 4 × 5 = 20, 4 × 10 = 40.", ["Class 3 key 5: 20.", "Class 4 key 10: 40.", "Circle No."],
          "Frame: “No. Class 3 got 20. Class 4 got 40.”", "Skip count each row with its own key.", "Agreeing with Jo. Response: “Read both keys.”",
          tell="“Check each key.”", reveals="Reads 2 different keys. Skip if overloaded.", tools=[CMP(40, 20, "Class 4", "Class 3")]),
    ],
    "exit": [
        N("In this problem we read Friday.", "2 stars and a half: 25.", ["20 and 5: 25."], "Read the key aloud.", "Read aloud; no prompting.",
          "Writing 21 or 30. Note it.", reveals="Reads a half symbol.", tools=[SC(5, 30)]),
        N("In this problem we compare Wednesday and Thursday.", "40 − 15 = 25.", ["Wednesday 40, Thursday 15.", "40 − 15 = 25."], "Read the question aloud.",
          "Read aloud.", "Writing 55. Note it.", reveals="Finds a difference with a key.", tools=[CMP(40, 15, "Wednesday", "Thursday")]),
    ],
})
finish(L)
