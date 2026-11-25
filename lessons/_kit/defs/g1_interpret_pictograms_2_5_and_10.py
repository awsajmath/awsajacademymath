"""Grade 1 · Interpret pictograms (2, 5 and 10).
Sources: WRM Y2 Summer Block 3 (Statistics) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Read a pictogram whose key is 2, 5 or 10: a row's value is found by skip
counting the symbols by the key, a half symbol is half the key; then compare (difference), total and find the most.
No multiplication sign. Test formats added: circle all that apply, explain why, how many in all. Pictures are our own
pictograms with a key. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, balance, pictogram, symrow, CT, CMP)

GOALS = pictogram(["Ben", "Sam", "Tom"], [2, 4, 5], key="2 goals", head=("Name", "Goals"), slots=5)
GOALS_S = pictogram(["Ben", "Sam", "Tom"], [2, 4, 5], key="2 goals", head=("Name", "Goals"), slots=5, slot=False)
SAND = pictogram(["tuna", "cheese", "egg"], [5, 4, 2], sym="triangle", key="5 children", head=("Filling", "Number of children"), slots=5)
SPORT = pictogram(["football", "tennis", "golf", "rugby"], [3, 2, 1.5, 2.5], key="10 children", head=("Sport", "Number of children"), slots=4)
SPORT_S = pictogram(["football", "tennis", "golf", "rugby"], [3, 2, 1.5, 2.5], key="10 children", head=("Sport", "Children"), slots=3, slot=False)
CATS = pictogram(["cheetah", "lion", "tiger"], [3, 2, 4], sym="star", key="2 big cats", head=("Big cat", "Number of big cats"), slots=4)
SC = lambda step, to: {"k": "numbertrack", "from": 0, "to": to, "label": f"Count in {step}s"}
PT = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "answer": sum(parts)}

WARM4 = [
    calc("9 + 8 =", "17", "Addition", "fluency"),
    Wm(wq("Circle the heavier one.", balance("melon", "apple", "left", s=70, W=300)) + choices(["melon", "apple"]), "melon",
       "Which is heavier?", "Mass", "last week"),
    Wm(big("Half of 10 = {B}"), "5", "Half of 10 = ___", "Halves", "last month"),
    Wm(wq("Count in 10s.") + fr("30, 40, {S}"), "50", "Count in 10s: 30, 40, ___", "Count in 10s", "last term"),
]

L = dict(
    id="G1_Interpret_pictograms_2_5_and_10", warm_h=30, check_h=46,
    tools=["numbertrack", "counters", "barmodel", "grid"],
    grade="Grade 1",
    title="Interpret pictograms (2, 5 and 10)",
    ican="I can read a pictogram where 1 symbol is 2, 5 or 10.",
    ccss="1.MD.C.4, 2.MD.D.10",
    wrm="WRM Year 2 · Summer Block 3 · Step 7",
    prereq=[
        dict(q=wq("Count in 2s.") + fr("6, 8, {S}"), a="10", slide="Count in 2s: 6, 8, ___"),
        dict(q=wq("Count in 5s.") + fr("10, 15, {S}"), a="20", slide="Count in 5s: 10, 15, ___"),
        dict(q=big("7 − 4 = {B}"), a="3", slide="7 − 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("key", "tells what 1 symbol is worth"), ("represents", "stands for"), ("difference", "how many more or fewer")],
        svg=GOALS,
        rule="Read the key first. Skip count along the row by the key. Half a symbol is half of the key.",
        stem="1 circle = ___, so ___ circles represent ___.",
    ),
    ido=[
        dict(prompt="Find how many goals Sam scored.", svg=GOALS, work=big("{B} goals"), a="8 goals (2, 4, 6, 8)",
             notes="SAY: “The key shows 1 circle = 2 goals.” Touch each circle and count in 2s: 2, 4, 6, 8."),
        dict(prompt="Find how many more goals Tom scored than Ben.", svg=GOALS, work=big("{B} more"), a="10 − 4 = 6 more",
             notes="Tom 10, Ben 4. The gap is 3 extra circles: 2, 4, 6. Or 10 − 4 = 6."),
    ],
    wedo=[
        dict(prompt="Find how many children chose tuna.", svg=SAND, work=big("{B} children"), a="25 children",
             notes="Count in 5s: 5, 10, 15, 20, 25."),
        dict(prompt="Which filling is the most popular? Circle.", svg=SAND, work=choices(["tuna", "cheese", "egg"]), a="tuna",
             notes="The longest row is the most. Same key for every row."),
        dict(prompt="Find how many more chose tuna than egg.", svg=SAND, work=big("{B} more"), a="25 − 10 = 15 more",
             notes="3 extra triangles: 5, 10, 15."),
        dict(prompt="Find how many goals they scored altogether.", svg=GOALS_S, work=True, a="4 + 8 + 10 = 22 goals",
             notes="Find each row first (4, 8, 10), then add."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many children chose football.", svg=SPORT, work=big("{B}"), a="30"),
        dict(stars=1, prompt="Find how many children chose tennis.", svg=SPORT, work=big("{B}"), a="20"),
        dict(stars=1, prompt="Find how many children chose golf.", svg=SPORT, work=big("{B}"), a="15 (10 and half of 10)"),
        dict(stars=2, prompt="Find how many fewer chose tennis than football.", svg=SPORT, work=big("{B} fewer"), a="30 − 20 = 10 fewer"),
        dict(stars=2, prompt="Find how many more chose rugby than golf.", svg=SPORT, work=big("{B} more"), a="25 − 15 = 10 more"),
        dict(stars=2, prompt="Circle all the sports chosen by more than 20 children.", svg=SPORT, work=choices(["football", "tennis", "golf", "rugby"]),
             a="football and rugby"),
        dict(stars=3, prompt="Find how many children voted in total. Write the number sentence.", svg=SPORT_S, work=True, a="30 + 20 + 15 + 25 = 90 children"),
        dict(stars=3, prompt="Tiny says: “There are 4 tiger symbols, so there are 4 tigers.” Is Tiny right? Explain why.", svg=CATS,
             work=yes_no() + fr("4 symbols = {S} tigers"), a="No. 1 symbol = 2 big cats: 2, 4, 6, 8 tigers."),
    ],
    exit=[
        dict(prompt="Find how many children chose cheese.", svg=SAND, work=big("{B} children"), a="20 children"),
        dict(prompt="Find how many more chose tuna than cheese.", svg=SAND, work=big("{B} more"), a="25 − 20 = 5 more"),
    ],
)
L["student_intro"] = "In this lesson we will read pictograms where 1 symbol is 2, 5 or 10. We skip count by the key."
finish_warm(L, WARM4, "Make 10 first; act out box 2; fold 10 cubes into 2 equal towers; count in 10s on a number track.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 7 · Interpret pictograms (2, 5 and 10)"
L["guide_url"] = "https://drive.google.com/file/d/1jdwlOhCK5mnVd40yIeQ3She8pkmJfruU/view"
L["guide"] = guide(
    one="We read a pictogram whose key is 2, 5 or 10 by skip counting the symbols by the key (half a symbol is half the key), then compare, total and find the most: “1 symbol = ___, so ___ symbols represent ___.”",
    dnm="read the key before counting; never count symbols as 1s. How many more is the difference (extra symbols skip counted, or subtract). Total means add the row values.",
    model="The pictogram and its key, with a number track in the key's steps; for how many more, ring the extra symbols in the gap.",
    avoid="The × sign; scaled bar charts (later).",
    strands=["addition (fluency)", "mass (last week)", "halves (last month)", "count in 10s (last term)"],
    checks=["Count in 2s: 6, 8, 10.", "Count in 5s: 10, 15, 20.", "7 − 4 = 3."],
    gate="if students cannot read a row with the key, secure drawing with a key and skip counting first (TA pre-teach: one row, key 2, cubes alongside).",
    vocab=[("key", "tells what 1 symbol is worth"), ("represents", "stands for"), ("difference", "how many more or fewer")],
    words=["“What does the key show? What is 1 symbol worth?”", "“How many symbols? So how many altogether?”",
           "“Half a symbol: what is half of the key?”", "“Does the question want a total or a difference?”"],
    routine="Read the key, skip count the row, say the value; to compare, find the extra symbols.",
    route=["Read the key: 1 symbol is worth ___.", "Read one row by skip counting.", "Read a half symbol as half the key.",
           "Compare: how many more or fewer (the difference).", "Total: add the row values."],
    ido_watch=["<b>Says Sam scored 4:</b> “Read the key. Each circle is 2 goals.”",
               "<b>Adds for how many more:</b> “More is the gap: the extra circles.”"],
    talk="Partner A reads the key. Partner B skip counts a row aloud. Swap for the next row.",
    wedo_watch=["<b>Counts triangles in 1s (5):</b> “1 triangle is 5 children: count in 5s.”",
                "<b>Adds only 2 rows for altogether:</b> “Altogether: every row.”"],
    stuck="Put cubes in groups of the key on each symbol and count the cubes, then skip count without them.",
    indep="Check every student's first ★ problem within 2 minutes. Number tracks in 2s, 5s and 10s on the tables. Read each key aloud.",
    skip="Protect: read the key and skip count whole symbols. Leave half symbols and totals until whole symbols are secure.",
    exits=["Cheese 20: skip counts in 5s.", "5 more: the difference."],
    show="Show the big cats pictogram. “4 tiger symbols: how many tigers? How do you know?” (8: the key is 2.)",
    stems="“The key shows 1 symbol = ___.” “So ___ symbols represent ___.” “Half a symbol represents ___.” “The difference is ___.”",
    support="Number tracks in 2s, 5s and 10s, cubes, paper circles to fold in half.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: key, represents, difference.",
                      point="Each symbol represents a group (2, 5 or 10), so we skip count to read a row; half a symbol is half a group.",
                      ell="Point to the key and say “1 circle represents 2 goals”. Students repeat, then skip count Sam's row together.",
                      student="“1 circle = 2 goals, so 4 circles represent 8 goals.” Rehearse: choral, partner, on your own.",
                      tier2="Put 2 cubes on each circle and count the cubes, then skip count.",
                      watch="Students who count symbols as 1s. Response: “What does the key say?”")

attach(L, {
    "prereq": [
        N("In this problem we count in 2s.", "6, 8, 10.", ["Say 6, 8.", "Next: 10."], "Frame: “After 8 comes 10.”", "Number track in 2s.",
          "Writing 9. Response: “Count in 2s.”", tools=[SC(2, 12)]),
        N("In this problem we count in 5s.", "10, 15, 20.", ["Say 10, 15.", "Next: 20."], "Frame: “After 15 comes 20.”", "Number track in 5s.",
          "Writing 16. Response: “Count in 5s.”", tools=[SC(5, 25)]),
        N("In this problem we subtract 4 from 7.", "Count on from 4 to 7: 3.", ["Start at 4.", "Count on: 5, 6, 7.", "3."], "Frame: “7 take away 4 is 3.”",
          "Cube towers.", "Writing 11. Response: “It is minus.”", tools=[CMP(7, 4, "7", "4")],
          stuck="Gate: if reading a row with the key is not secure, use the TA pre-teach with cubes."),
    ],
    "ido": [
        N("In this problem we read Sam's row.", "1 circle = 2 goals, so 4 circles represent 8 goals.", ["Read the key: 2.", "Touch each circle.", "Count in 2s: 2, 4, 6, 8."],
          "Frame: “1 circle = 2 goals, so 4 circles represent 8 goals.”", "2 cubes on each circle.", "Writing 4. Response: “What is 1 circle worth?”",
          say="“What does the key show?”", tools=[SC(2, 10)]),
        N("In this problem we compare Tom and Ben.", "Tom 10, Ben 4: the extra 3 circles are 6 goals.", ["Tom: 10.", "Ben: 4.", "10 − 4 = 6."],
          "Frame: “Tom scored 6 more goals than Ben.”", "Ring the extra circles; count in 2s.", "Writing 3 (circles, not goals). Response: “Use the key.”",
          tools=[CMP(10, 4, "Tom", "Ben")]),
    ],
    "wedo": [
        N("In this problem we read the tuna row.", "1 triangle = 5: 5, 10, 15, 20, 25.", ["Read the key: 5.", "Count in 5s along the row."], "Partner A counts; partner B checks.",
          "Number track in 5s.", "Writing 5. Response: “Count in 5s.”", tools=[SC(5, 25)]),
        N("In this problem we find the most popular.", "Same key, so the longest row is the most: tuna.", ["Find the longest row.", "Circle tuna."],
          "Frame: “Tuna is most popular.”", "Ruler along the rows.", "Circling egg. Response: “Most is the longest.”", tools=[SC(5, 25)]),
        N("In this problem we compare tuna and egg.", "25 − 10 = 15: the 3 extra triangles are 15.", ["Tuna 25.", "Egg 10.", "25 − 10 = 15."],
          "Frame: “15 more chose tuna.”", "Ring the extra triangles; count in 5s.", "Writing 3. Response: “Use the key.”", tools=[CMP(25, 10, "tuna", "egg")]),
        N("In this problem we add every row.", "Find each row (4, 8, 10), then add: 22.", ["Ben 4, Sam 8, Tom 10.", "4 + 8 = 12.", "12 + 10 = 22."],
          "Frame: “They scored 22 goals altogether.”", "Number track.", "Adding circles (11). Response: “Add goals, not circles.”", tools=[PT([4, 8, 10])]),
    ],
    "youdo": [
        N("In this problem we read football.", "3 circles: 10, 20, 30.", ["Read the key: 10.", "Count in 10s."], "Frame: “30 children chose football.”",
          "Number track in 10s.", "Writing 3. Response: “Use the key.”", tell="“Read the key first.”", tools=[SC(10, 40)]),
        N("In this problem we read tennis.", "2 circles: 20.", ["Count in 10s: 10, 20."], "Frame: “20 children chose tennis.”",
          "Number track.", "Writing 2. Response: “1 circle is 10.”", tell="“Count in 10s.”", tools=[SC(10, 40)]),
        N("In this problem we read a half symbol.", "1 circle and a half: 10 and 5 is 15.", ["1 circle: 10.", "Half a circle: 5.", "10 + 5 = 15."],
          "Frame: “Half a circle represents 5.”", "Fold a paper circle.", "Writing 20. Response: “Half of 10 is 5.”", tell="“Half a circle is half the key.”", tools=[SC(5, 20)]),
        N("In this problem we find how many fewer.", "★★ Football 30, tennis 20: 10 fewer.", ["Football 30.", "Tennis 20.", "30 − 20 = 10."],
          "Frame: “10 fewer chose tennis.”", "Ring the extra circle.", "Writing 1. Response: “1 circle is 10.”", tell="“Fewer: find the difference.”",
          tools=[CMP(30, 20, "football", "tennis")]),
        N("In this problem we compare rugby and golf.", "★★ Rugby 25, golf 15: 10 more.", ["Rugby 25.", "Golf 15.", "25 − 15 = 10."],
          "Frame: “10 more chose rugby.”", "Number track in 5s.", "Writing 40 (added). Response: “More is the gap.”", tell="“Read both half circles.”",
          tools=[CMP(25, 15, "rugby", "golf")]),
        N("In this problem we circle all sports more than 20.", "★★ Football 30 and rugby 25 are more than 20; tennis is 20, not more.",
          ["Read each row.", "Check: more than 20?", "Circle football and rugby."], "Frame: “Football and rugby are more than 20.”",
          "Write each value next to its row.", "Circling tennis. Response: “20 is not more than 20.”", tell="“Circle ALL the sports.”", tools=[SC(10, 40)]),
        N("In this problem we find the total.", "★★★ 30 + 20 + 15 + 25 = 90.", ["Write each row: 30, 20, 15, 25.", "30 + 20 = 50.", "15 + 25 = 40.", "50 + 40 = 90."],
          "Frame: “90 children voted.”", "Pair numbers that make 10s.", "Adding circles (9). Response: “Add children, not circles.”",
          tell="“Find each row first. Then add.”", reveals="Totals with a key. Skip if overloaded.", tools=[PT([30, 20, 15, 25])]),
        N("In this problem we check Tiny's idea.", "★★★ 1 symbol = 2 big cats, so 4 symbols represent 8 tigers.", ["Read the key: 2.", "Count in 2s: 2, 4, 6, 8.", "Circle No."],
          "Frame: “No. 4 symbols represent 8 tigers.”", "2 cubes on each star.", "Agreeing with Tiny. Response: “What does the key say?”",
          tell="“Always read the key.”", reveals="Uses the key, not the count of symbols. Skip if overloaded.", tools=[SC(2, 10)]),
    ],
    "exit": [
        N("In this problem we read cheese.", "4 triangles: 5, 10, 15, 20.", ["Count in 5s."], "Read the key aloud.", "Read aloud; no prompting.",
          "Writing 4. Note it.", reveals="Reads a row with key 5.", tools=[SC(5, 25)]),
        N("In this problem we compare tuna and cheese.", "25 − 20 = 5.", ["Tuna 25, cheese 20.", "25 − 20 = 5."], "Read the question aloud.", "Read aloud.",
          "Writing 1. Note it.", reveals="Finds the difference with a key.", tools=[CMP(25, 20, "tuna", "cheese")]),
    ],
})
finish(L)
