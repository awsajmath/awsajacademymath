"""Grade 1 · Draw pictograms (2, 5 and 10).
Sources: WRM Y2 Summer Block 3 (Statistics) Step 6 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). One symbol can stand for 2, 5 or 10 (read from the key), so big data is
quick to draw: skip count to find how many symbols, and half a symbol shows half the key. Choose a sensible key. No
multiplication sign. Test formats added: multiple choice, explain why. Pictures are our own pictograms with a key and
a data column. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, balance, pictogram, CT, NT, HALF)


def blank(cats, head, key, given, ghead="Number", slots=None, sym="circle"):
    return pictogram(cats, [None] * len(cats), sym=sym, key=key, head=head, slots=slots or 5, given=given, ghead=ghead)


SC = lambda step, to: {"k": "numbertrack", "from": 0, "to": to, "label": f"Count in {step}s"}

WARM4 = [
    calc("6 + 7 =", "13", "Addition", "fluency"),
    Wm(wq("Circle the lighter one.", balance("bucket", "cup", "left", s=70, W=300)) + choices(["bucket", "cup"]), "cup",
       "Which is lighter?", "Mass", "last week"),
    Wm(big("Half of 10 = {B}"), "5", "Half of 10 = ___", "Halves", "last month"),
    Wm(wq("Count in 2s.") + fr("4, 6, {S}"), "8", "Count in 2s: 4, 6, ___", "Count in 2s", "last term"),
]

L = dict(
    id="G1_Draw_pictograms_2_5_and_10", warm_h=30, check_h=46,
    tools=["numbertrack", "counters", "grid"],
    grade="Grade 1",
    title="Draw pictograms (2, 5 and 10)",
    ican="I can draw a pictogram where 1 symbol is 2, 5 or 10.",
    ccss="1.MD.C.4, 2.MD.D.10",
    wrm="WRM Year 2 · Summer Block 3 · Step 6",
    prereq=[
        dict(q=wq("Count in 10s.") + fr("20, 30, {S}"), a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q=wq("Count in 5s.") + fr("15, 20, {S}"), a="25", slide="Count in 5s: 15, 20, ___"),
        dict(q=big("Half of 4 = {B}"), a="2", slide="Half of 4 = ___"),
    ],
    intro=dict(
        vocab=[("key", "tells what 1 symbol is worth"), ("represents", "stands for"), ("half symbol", "half of the key")],
        svg=pictogram(["tennis", "rugby", "football"], [1, 3, 4], key="5 votes", head=("Sport", "Number of votes"), given=[5, 15, 20], ghead="Votes"),
        rule="Read the key: 1 circle = 5. Skip count in 5s to find how many circles. Half a circle is half of the key.",
        stem="The key shows 1 circle = ___. To show ___, I draw ___ circles.",
    ),
    ido=[
        dict(prompt="Complete the pictogram. 1 circle = 5 votes.", wide=True,
             svg=blank(["tennis", "rugby", "football"], ("Sport", "Pictogram"), "5 votes", [5, 15, 20], "Votes"),
             a="tennis 1, rugby 3, football 4 circles",
             notes="Skip count in 5s for each row: 20 is 5, 10, 15, 20: 4 circles. Write the count above each circle."),
        dict(prompt="Complete the pictogram. 1 circle = 2 children.", wide=True,
             svg=blank(["apple", "banana", "pear"], ("Fruit", "Pictogram"), "2 children", [6, 3, 4], "Children"),
             a="apple 3, banana 1 and a half, pear 2 circles",
             notes="Count in 2s: 6 is 2, 4, 6: 3 circles. 3 is 2 and 1 more: 1 circle and half a circle (half of 2 is 1)."),
    ],
    wedo=[
        dict(prompt="1 circle = 2 votes. How many circles show 10 votes?", work=big("{B} circles"), a="5 circles (2, 4, 6, 8, 10)",
             notes="Count in 2s to 10 on your fingers: 5 fingers, 5 circles."),
        dict(prompt="1 circle = 10 children. How many circles show 30 children?", work=big("{B} circles"), a="3 circles",
             notes="10, 20, 30: 3 circles."),
        dict(prompt="Complete the pictogram. 1 circle = 10 votes.", wide=True,
             svg=blank(["red", "blue", "green"], ("Color", "Pictogram"), "10 votes", [20, 40, 5], "Votes"),
             a="red 2, blue 4, green half a circle", notes="5 is half of 10, so green is half a circle."),
        dict(prompt="The votes are 20, 35 and 40. Which key is better? Circle.", work=choices(["1 circle = 1 vote", "1 circle = 5 votes"]),
             a="1 circle = 5 votes (fewer circles to draw)", notes="ASK: “Would you draw 40 circles?” With 5: only 8."),
    ],
    youdo=[
        dict(stars=1, prompt="1 circle = 5. How many circles show 15?", work=big("{B} circles"), a="3 circles"),
        dict(stars=1, prompt="1 circle = 2. How many circles show 8?", work=big("{B} circles"), a="4 circles"),
        dict(stars=1, prompt="Draw 20 votes. 1 circle = 10 votes.", svg=pictogram(["red"], [None], key="10 votes", head=("Color", "Pictogram"), given=[20], ghead="Votes", slots=4),
             a="2 circles"),
        dict(stars=2, prompt="Complete the pictogram. 1 circle = 2 pets.", wide=True,
             svg=blank(["dog", "cat", "fish"], ("Pet", "Pictogram"), "2 pets", [4, 7, 2], "Pets"), a="dog 2, cat 3 and a half, fish 1 circle"),
        dict(stars=2, prompt="Draw 25. 1 circle = 10.", svg=pictogram(["books"], [None], key="10 books", head=("Item", "Pictogram"), given=[25], ghead="Number", slots=4),
             a="2 circles and a half circle"),
        dict(stars=2, prompt="Tiny uses 1 circle = 1 vote for 40 votes. Is that a good key? Explain why.",
             work=yes_no() + fr("A better key: 1 circle = {S} votes"), a="No. 40 circles is too many. 1 circle = 10 votes: 4 circles."),
        dict(stars=3, prompt="Complete the pictogram. 1 circle = 5 days.", wide=True,
             svg=blank(["sun", "cloud", "rain"], ("Weather", "Pictogram"), "5 days", [("t", 15), ("t", 10), ("t", 5)], "Tally"),
             a="sun 3, cloud 2, rain 1 circle"),
        dict(stars=3, prompt="1 circle = 10. Kim needs to show 35. Circle the right way.",
             work=choices(["3 circles", "3 and a half circles", "35 circles"]), a="3 and a half circles"),
    ],
    exit=[
        dict(prompt="Complete the pictogram. 1 circle = 5 votes.",
             svg=blank(["tennis", "football"], ("Sport", "Pictogram"), "5 votes", [10, 25], "Votes"), a="tennis 2, football 5 circles"),
        dict(prompt="1 circle = 2. How many circles show 6?", work=big("{B} circles"), a="3 circles"),
    ],
)
L["student_intro"] = "In this lesson we will draw pictograms where 1 symbol is 2, 5 or 10. We read the key and skip count."
finish_warm(L, WARM4, "Make 10 first; act out box 2; fold 10 cubes into 2 equal towers; count in 2s on a number track.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 6 · Draw pictograms (2, 5 and 10)"
L["guide_url"] = "https://drive.google.com/file/d/1gStluqwt3SKQJAbjWjq2BqiZJjOHwfOZ/view"
L["guide"] = guide(
    one="One symbol can stand for 2, 5 or 10 (read the key), so we skip count to find how many symbols to draw: “The key shows 1 circle = ___. To show ___, I draw ___ circles.”",
    dnm="read the key first; skip count by the key, never 1 circle for each one. Half a symbol is half of the key (key 10: 5 is half a circle).",
    model="The key plus a skip-count number track (2s, 5s, 10s); write the count above each symbol as you draw it.",
    avoid="The × sign; quarter symbols; keys other than 2, 5 and 10.",
    strands=["addition (fluency)", "mass (last week)", "halves (last month)", "count in 2s (last term)"],
    checks=["Count in 10s to 40.", "Count in 5s to 25.", "Half of 4."],
    gate="if counting in 2s, 5s and 10s or half of an even number is not secure, practise on the number track first; the key depends on it.",
    vocab=[("key", "tells what 1 symbol is worth"), ("represents", "stands for"), ("half symbol", "half of the key")],
    words=["“What does the key show? What does 1 circle represent?”", "“These numbers are big. Is 1 circle each the best way? Why not?”",
           "“Count in 5s: how many circles?”", "“What is half of the key?”"],
    routine="Read the key, skip count to the number, draw a circle at each count, a half circle for a leftover half.",
    route=["Recap: what a key shows; count in 2s, 5s, 10s.", "Why a bigger key: 1-to-1 is slow for big numbers.", "Key 5: skip count to draw (20 is 4 circles).",
           "Key 2: an odd number needs a half circle (3 is 1 and a half).", "Key 10: 5 is half a circle.", "Choose a sensible key."],
    ido_watch=["<b>Draws 1 circle for each one (20 circles):</b> “Read the key. 1 circle is 5.”",
               "<b>No half circle for 3 with key 2:</b> “2 and 1 more. The 1 is half of 2: half a circle.”"],
    talk="Partner A skip counts aloud. Partner B draws a circle at each count. Swap for the next row.",
    wedo_watch=["<b>Counts in 1s:</b> “Use the key: count in 2s.”",
                "<b>Picks key 1 for big data:</b> “Would you draw 40 circles?”"],
    stuck="Give a number track in the key's steps; put a counter on each jump, then draw a circle for each counter.",
    indep="Check every student's first ★ problem within 2 minutes. Number tracks in 2s, 5s and 10s on the tables. Read each key aloud.",
    skip="Protect: read the key, skip count, whole symbols. Leave half symbols and choosing a key until whole symbols are secure.",
    exits=["Tennis 2, football 5 circles: skip counts in 5s.", "3 circles: 2, 4, 6."],
    show="Show 40 drawn as 40 circles and as 4 circles with key 10. “Which is easier to read? Why?”",
    stems="“The key shows 1 circle = ___.” “To show ___, I draw ___ circles.” “Half a circle shows half of the key.”",
    support="Number tracks in 2s, 5s and 10s, counters, paper circles to fold in half.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: key, represents, half symbol.",
                      point="When 1 circle represents 5, each circle is a group of 5, so we skip count in 5s; half a circle is half the group.",
                      ell="Point to the key and say “1 circle represents 5”. Students repeat. Skip count in 5s touching each circle.",
                      student="“The key shows 1 circle = 5. To show 15, I draw 3 circles.” Rehearse: choral, partner, on your own.",
                      tier2="Put 5 cubes on each circle so students see the group, then skip count.",
                      watch="Students who count each circle as 1. Response: “What does the key say?”")

attach(L, {
    "prereq": [
        N("In this problem we count in 10s.", "10, 20, 30, 40.", ["Say 10, 20, 30.", "Next is 40."], "Frame: “After 30 comes 40.”",
          "Number track in 10s.", "Writing 31. Response: “Count in 10s.”", tools=[SC(10, 50)]),
        N("In this problem we count in 5s.", "5, 10, 15, 20, 25.", ["Say 5, 10, 15, 20.", "Next is 25."], "Frame: “After 20 comes 25.”",
          "Number track in 5s.", "Writing 21. Response: “Count in 5s.”", tools=[SC(5, 30)]),
        N("In this problem we halve 4.", "4 in 2 equal parts: 2 and 2.", ["Share 4 cubes into 2 groups.", "Each group: 2."], "Frame: “Half of 4 is 2.”",
          "4 cubes, 2 plates.", "Writing 8 (double). Response: “Half: share into 2.”", tools=[CT(4)],
          stuck="Gate: if skip counting is not secure, practise on the number track first."),
    ],
    "ido": [
        N("In this problem the key is 5.", "Each circle is 5 votes, so 15 is 3 circles and 20 is 4 circles.", ["Read the key: 1 circle = 5.", "Tennis 5: 1 circle.",
          "Rugby 15: 5, 10, 15: 3 circles.", "Football 20: 4 circles."], "Frame: “To show 15, I draw 3 circles.”", "Number track in 5s.",
          "Drawing 15 circles. Response: “1 circle is 5.”", say="“What does 1 circle represent?”", tools=[SC(5, 25)]),
        N("In this problem the key is 2.", "Each circle is 2; an odd number needs half a circle (half of 2 is 1).",
          ["Apple 6: 2, 4, 6: 3 circles.", "Banana 3: 1 circle and 1 more.", "The 1 more is half a circle.", "Pear 4: 2 circles."],
          "Frame: “Half a circle shows 1.”", "Fold a paper circle in half.", "Drawing 3 circles for 3. Response: “1 circle is 2.”", tools=[SC(2, 10)]),
    ],
    "wedo": [
        N("In this problem we count in 2s to 10.", "2, 4, 6, 8, 10: 5 counts, 5 circles.", ["Count in 2s to 10.", "Count your fingers: 5."], "Partner counts, partner checks.",
          "Number track in 2s.", "Writing 10. Response: “How many circles, not how many votes.”", tools=[SC(2, 10)]),
        N("In this problem we count in 10s to 30.", "10, 20, 30: 3 circles.", ["Count in 10s.", "3 counts."], "Frame: “30 is 3 circles.”",
          "Number track in 10s.", "Writing 30. Response: “How many circles?”", tools=[SC(10, 50)]),
        N("In this problem the key is 10.", "20 is 2 circles, 40 is 4, and 5 is half of 10: half a circle.", ["Red 20: 2 circles.", "Blue 40: 4 circles.", "Green 5: half a circle."],
          "Frame: “5 is half of 10, so I draw half a circle.”", "Paper circles to fold.", "Drawing 5 circles for green. Response: “What is half of 10?”", tools=[SC(10, 50)]),
        N("In this problem we choose a key.", "Big numbers need a bigger key: with 5, 40 is only 8 circles.", ["Think: 40 circles?", "Too many.", "Circle 1 circle = 5 votes."],
          "Frame: “A key of 5 is better. There are fewer circles.”", "Show 40 counters.", "Choosing key 1. Response: “Would you draw 40?”", tools=[SC(5, 40)]),
    ],
    "youdo": [
        N("In this problem we count in 5s to 15.", "5, 10, 15: 3 circles.", ["Count in 5s.", "3 counts: 3 circles."], "Frame: “15 is 3 circles.”",
          "Number track in 5s.", "Writing 15. Response: “How many circles?”", tell="“Count in 5s. Count the counts.”", tools=[SC(5, 20)]),
        N("In this problem we count in 2s to 8.", "2, 4, 6, 8: 4 circles.", ["Count in 2s.", "4 counts."], "Frame: “8 is 4 circles.”",
          "Number track in 2s.", "Writing 8. Response: “How many circles?”", tell="“Use the key.”", tools=[SC(2, 10)]),
        N("In this problem we draw 20 with key 10.", "10, 20: 2 circles.", ["Count in 10s.", "Draw 2 circles."], "Frame: “I draw 2 circles.”",
          "Number track in 10s.", "Drawing 20 circles. Response: “1 circle is 10.”", tell="“Read the key first.”", tools=[SC(10, 30)]),
        N("In this problem the key is 2.", "★★ 4 is 2 circles, 7 is 3 and a half, 2 is 1.", ["Dog 4: 2 circles.", "Cat 7: 2, 4, 6 and 1 more: 3 and a half.", "Fish 2: 1 circle."],
          "Frame: “7 is 3 and a half circles.”", "Number track in 2s.", "Drawing 4 circles for 7. Response: “The 1 left is half a circle.”",
          tell="“A leftover 1 is half a circle.”", tools=[SC(2, 10)]),
        N("In this problem we draw 25 with key 10.", "★★ 10, 20 and 5 more: 2 circles and half a circle.", ["Count in 10s: 10, 20.", "5 more is half of 10.", "Draw 2 and a half circles."],
          "Frame: “25 is 2 and a half circles.”", "Fold a paper circle.", "Drawing 3 circles. Response: “Is 5 a whole 10?”",
          tell="“5 is half of 10.”", tools=[SC(10, 30)]),
        N("In this problem we judge Tiny's key.", "★★ 40 circles is too many; key 10 needs only 4.", ["Circle No.", "Count in 10s to 40: 4.", "Write 10."],
          "Frame: “No. 1 circle = 10 votes is better.”", "Show 40 counters and 4 circles.", "Saying yes. Response: “Would you draw 40?”",
          tell="“A good key makes few symbols.”", tools=[SC(10, 50)]),
        N("In this problem we use a tally chart.", "★★★ Count each tally (15, 10, 5), then count in 5s: 3, 2, 1 circles.",
          ["Count the sun tally: 15.", "15 is 3 circles.", "Cloud 10: 2. Rain 5: 1."], "Frame: “15 days is 3 circles.”",
          "Each tally gate is 5: 1 gate, 1 circle.", "Drawing 15 circles. Response: “1 circle is 5 days.”",
          tell="“1 gate of 5 is 1 circle.”", reveals="Links tally gates to the key. Skip if overloaded.", tools=[SC(5, 20)]),
        N("In this problem we choose how to show 35.", "★★★ 10, 20, 30 and 5 more: 3 and a half circles.", ["Count in 10s: 30 is 3.", "5 more is half.", "Circle 3 and a half."],
          "Frame: “35 is 3 and a half circles.”", "Number track in 10s.", "Circling 35 circles. Response: “1 circle is 10.”",
          tell="“Read the key.”", reveals="Uses a half symbol. Skip if overloaded.", tools=[SC(10, 40)]),
    ],
    "exit": [
        N("In this problem the key is 5.", "10 is 2 circles, 25 is 5 circles.", ["Count in 5s.", "Draw the circles."], "Read the key aloud.",
          "Read aloud; no prompting.", "Drawing 10 circles. Note it.", reveals="Draws with key 5.", tools=[SC(5, 25)]),
        N("In this problem the key is 2.", "2, 4, 6: 3 circles.", ["Write 3."], "Read the question aloud.", "Read aloud.",
          "Writing 6. Note it.", reveals="Skip counts by the key.", tools=[SC(2, 10)]),
    ],
})
finish(L)
