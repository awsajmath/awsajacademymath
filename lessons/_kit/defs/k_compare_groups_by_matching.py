"""Kindergarten · Compare groups by matching.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 10 teaching slides, worksheet, answers and its Guide D
teaching guide (Curriculum Hub). Match one to one: draw a line from each thing to one thing in the other group, then look
for any left over. "Each bird can / cannot have a worm." No exact difference and no &lt; &gt; yet. A group that is spread
out is not more. Simplified for Kindergarten (SPED / ELL): at most 2 short lines per problem. Year build yb55.
Support-block lesson in K W25 (no CCSS code on the site; K.CC.C.6 readiness)."""
import svg
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, wq, Wm, calc, nc, match, scatter_match, holds)
from defs._yb40 import frames_v
from defs._cc_b1 import row

YN = fr(pick("Yes", "No"))
OB = lambda *items: {"k": "objects", "items": [{"kind": k, "n": n} for k, n in items]}
CT = lambda n: {"k": "counters", "n": n, "rows": 5}

WARM4 = [
    Wm(wq("Count the dots.", nc(svg.dots(9, per_row=5, r=16, gap=42)), "{B}"), "9", "Count the dots.", "Counting", "fluency"),
    calc("4 + 3 =", "7", "Addition", "last term"),
    Wm(wq("How many cups fill the pitcher?", holds("jug", 4, per=4), "{B} cups"), "4", "Count the cups.", "Capacity", "last week"),
    Wm(wq("Write the number.", frames_v([10, 4], cell=40), "{B}"), "14", "1 full ten frame and 4. Write the number.", "Place value", "last month"),
]

L = dict(
    id="K_Compare_groups_by_matching", warm_h=30, check_h=48,
    tools=["objects", "counters", "tenframe", "numbertrack"],
    grade="Kindergarten",
    title="Compare groups by matching",
    ican="I can match 1 to 1 to see if there are enough.",
    ccss="K.CC.C.6 (readiness)",
    wrm="WRM Year 1 · Autumn Block 1 · Step 10",
    prereq=[
        dict(q=wq("Count the birds.", nc(row("bird", 5, s=70)), "{B}"), a="5", slide="How many birds?"),
        dict(q=wq("Count the apples.", nc(row("apple", 4, s=70)), "{B}"), a="4", slide="How many apples?"),
        dict(q=wq("Count the dogs.", nc(row("dog", 6, s=60)), "{B}"), a="6", slide="How many dogs?"),
    ],
    intro=dict(
        vocab=[("match", "1 with 1"), ("each", "every one"), ("enough", "1 for each, none left out")],
        svg=match("bird", 4, "worm", 4, lines=4),
        rule="Draw a line from each one to 1 in the other group. Look for any left over.",
        stem="Each ___ can have a ___.",
    ),
    ido=[
        dict(prompt="Can each bird have a worm? Circle Yes or No.", svg=match("bird", 5, "worm", 5, lines=5), work=YN, a="Yes",
             notes="Each bird has a line to a worm. No bird is left over."),
        dict(prompt="Can each dog have a bone? Circle Yes or No.", svg=match("dog", 5, "bone", 4, lines=4), work=YN, a="No",
             notes="1 dog has no line. That dog has no bone."),
    ],
    wedo=[
        dict(prompt="Draw lines. Can each child have an apple?", svg=match("child", 4, "apple", 3), work=YN, a="No (1 child has no apple)"),
        dict(prompt="Draw lines. Can each cat have a ball?", svg=match("cat", 3, "ball", 5), work=YN, a="Yes (2 balls are left over)"),
        dict(prompt="Draw lines. Can each bird have a worm?", svg=scatter_match("bird", 4, "worm", 4), work=YN, a="Yes"),
        dict(prompt="4 children get in a car. The car has 5 seats. Draw lines. Can each child sit?", svg=match("child", 4, "seat", 5), work=YN,
             a="Yes (1 seat is left over)"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw lines. Can each bear have a cookie?", svg=match("bear", 3, "cookie", 3), work=YN, a="Yes"),
        dict(stars=1, prompt="Draw lines. Can each child have a ball?", svg=match("child", 5, "ball", 4), work=YN, a="No"),
        dict(stars=1, prompt="Draw lines. Can each dog have a bone?", svg=match("dog", 4, "bone", 6), work=YN, a="Yes"),
        dict(stars=2, prompt="Draw 1 worm for each bird.", svg=match("bird", 4, "worm", 0, write=True), work="", a="4 worms, 1 under each bird"),
        dict(stars=2, prompt="Draw lines. Can each child have a cookie?", svg=scatter_match("child", 5, "cookie", 5), work=YN, a="Yes"),
        dict(stars=2, prompt="Draw lines. Is there a seat for each child?", svg=match("child", 6, "seat", 5, s=64), work=YN, a="No"),
        dict(stars=3, prompt="Joud says: “Each bird can have a worm.” Draw lines. Is Joud right?", svg=scatter_match("bird", 5, "worm", 4), work=YN,
             a="No. 1 bird has no worm. The worms are spread out, but there are not enough."),
        dict(stars=3, prompt="Draw 1 ball for each cat.", svg=match("cat", 3, "ball", 0, s=90, gap=40, write=True), work="", a="3 balls"),
    ],
    exit=[
        dict(wide=True, prompt="Draw lines. Can each bear have an apple?", svg=match("bear", 4, "apple", 2), work=YN, a="No"),
        dict(wide=True, prompt="Draw lines. Can each frog have a cookie?", svg=match("frog", 3, "cookie", 4), work=YN, a="Yes"),
    ],
)
L["student_intro"] = "In this lesson we will match 1 to 1. We find out if there are enough."
finish_warm(L, WARM4, "Give counters for box 1 and box 2, real cups for box 3 and ten frames for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 10 · Compare groups by matching"
L["guide_url"] = "https://drive.google.com/file/d/11_XNKwj0p6kXy-Xlqt0JpYlTcjsN0cTc/view"
L["guide"] = guide(
    one="Match 1 to 1 to compare 2 groups: draw a line from each one to 1 in the other group and look for any left over: “Each ___ can / cannot have a ___.”",
    dnm="1 line, 1 each. A group that is spread out is not more. Read which group must get one each.",
    model="Real objects paired side by side (cups and lids), then lines on the picture.",
    avoid="How many more (later steps); &lt; and &gt;; “bigger group” for a spread-out row.",
    strands=["counting (fluency)", "addition (last term)", "capacity (last week)", "place value (last month)"],
    checks=["Counts 5 birds.", "Counts 4 apples.", "Counts 6 dogs."],
    gate="if touch-and-count is wobbly, practice counting one group by touching each one first.",
    vocab=[("match", "1 with 1"), ("each", "every one"), ("enough", "1 for each, none left out")],
    words=["“Give each bird 1 worm.”", "“Draw 1 line from each one.”", "“Are any left over?”"],
    routine="Count it, match it with a line, look for left over, say it.",
    route=["Pair real cups and lids.", "Draw a line from each bird to 1 worm.", "Look for left over: enough or not enough.",
           "Spread-out groups: match, do not judge by the look.", "Draw 1 for each.", "Say the stem: can / cannot."],
    ido_watch=["<b>Draws 2 lines to one worm:</b> “1 line, 1 each.”",
               "<b>Says the long row is more:</b> “Match them. Is any left over?”"],
    talk="Partner A draws a line; partner B says “This bird can have a worm.” Swap.",
    wedo_watch=["<b>Starts in the wrong group:</b> “Each child gets 1. Start at the children.”",
                "<b>Says No when balls are left over:</b> “Does each cat have a ball? Left over balls are OK.”"],
    stuck="Give real objects. Move one from each group together, then look at what is left.",
    indep="Check every student's first ★ problem within 2 minutes. Real objects on the table.",
    skip="Protect: draw lines and say Yes or No. Leave Joud's problem and drawing 1 for each until it is secure.",
    exits=["No: 2 bears have no apple.", "Yes: 1 cookie is left over."],
    show="Show 5 children and 5 hats spread far apart. “Is there a hat for each child? How do you know?” (Yes, match them: none left over.)",
    stems="“Each ___ can have a ___.” “Each ___ cannot have a ___.” “There are enough because ___.”",
    support="Real objects (cups and lids, cubes), counters, pencil for lines.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: match, each, enough.",
                      point="Matching 1 to 1 shows if a group runs out, without counting: a thing with no partner means not enough.",
                      ell="Give each child 1 pencil: “each”. Pair 2 shoes: “match”. Chorus: “Each child can have a pencil.”",
                      student="“Each bird can have a worm.” Rehearse: choral, partner, on your own.",
                      tier2="Use real cups and lids before pictures.",
                      watch="Students who say a spread-out row is more. Response: “Match them first.”")

attach(L, {
    "prereq": [
        N("In this problem we count birds.", "Touch each bird once: the last number is how many.", ["Touch and count.", "Write 5."],
          "Frame: “There are 5 birds.”", "Push a counter onto each bird.", "Counting a bird twice. Response: “Touch each one once.”", tools=[CT(5)]),
        N("In this problem we count apples.", "Touch each apple once: 4.", ["Touch and count.", "Write 4."], "Frame: “There are 4 apples.”",
          "Cross off each apple as you count.", "Saying 5. Response: “Count again slowly.”", tools=[OB(("apple", 4))]),
        N("In this problem we count dogs.", "Touch each dog once: 6.", ["Touch and count.", "Write 6."], "Frame: “There are 6 dogs.”",
          "Count with a finger under each dog.", "Missing the last dog. Response: “Go to the end.”", tools=[CT(6)]),
    ],
    "ido": [
        N("In this problem we see a match.", "Each bird has a line to 1 worm and none are left over, so there are enough.",
          ["Follow each line.", "Look for a bird with no line.", "None: circle Yes."], "Frame: “Each bird can have a worm.”",
          "Put a cube on each bird and a cube on each worm.", "Counting the lines only. Response: “Is any bird left over?”",
          say="“Are there enough to match them all?”", tools=[OB(("apple", 5), ("ball", 5))]),
        N("In this problem 1 dog is left over.", "4 lines, 5 dogs: 1 dog has no bone, so not enough.", ["Follow each line.", "Find the dog with no line.", "Circle No."],
          "Frame: “Each dog cannot have a bone.”", "Point to the dog with no line.", "Circling Yes. Response: “Does this dog have a bone?”",
          student="“Each dog cannot have a bone.”", tools=[OB(("teddy", 5), ("cube", 4))]),
    ],
    "wedo": [
        N("In this problem we draw the lines.", "4 children, 3 apples: after 3 lines, 1 child is left over.", ["Draw 1 line from each child.", "Find the child with no apple.", "Circle No."],
          "Frame: “Each child cannot have an apple.”", "Give 4 cubes and 3 counters to pair.", "2 lines to 1 apple. Response: “1 line, 1 each.”",
          tools=[OB(("teddy", 4), ("apple", 3))]),
        N("In this problem things are left over.", "Each cat gets a ball; 2 balls are left, and that is OK.", ["Draw 1 line from each cat.", "Every cat has a ball.", "Circle Yes."],
          "Frame: “Each cat can have a ball.”", "Pair real objects.", "Circling No because balls are left. Response: “Does each cat have one?”",
          tools=[OB(("teddy", 3), ("ball", 5))]),
        N("In this problem the worms are spread out.", "Spread out is not more: match them and none are left over.", ["Draw a line from each bird.", "Look for left over.", "Circle Yes."],
          "Frame: “Each bird can have a worm.”", "Move cubes together to match.", "Saying there are more worms. Response: “Match them first.”",
          tools=[CT(4)]),
        N("In this problem we match children to seats.", "4 children, 5 seats: each child sits, 1 seat is empty.", ["Draw 1 line from each child.", "Check every child has a seat.", "Circle Yes."],
          "Frame: “Each child can sit.”", "Act it out with 5 chairs.", "Circling No because a seat is empty. Response: “Does each child have a seat?”",
          tools=[OB(("teddy", 4), ("cube", 5))]),
    ],
    "youdo": [
        N("In this problem we match bears and cookies.", "3 and 3: all match.", ["Draw 1 line from each bear.", "Look for left over.", "Circle."],
          "Frame: “Each bear can have a cookie.”", "Use real objects.", "2 lines to 1 cookie. Response: “1 line each.”", tell="“Start at the bears.”", tools=[OB(("teddy", 3), ("cube", 3))]),
        N("In this problem 1 child is left over.", "5 children, 4 balls: not enough.", ["Draw 1 line from each child.", "Find the child with no ball.", "Circle No."],
          "Frame: “Each child cannot have a ball.”", "Pair cubes.", "Circling Yes. Response: “Look for a child with no line.”", tell="“Look for one left over.”",
          tools=[OB(("teddy", 5), ("ball", 4))]),
        N("In this problem bones are left over.", "Each dog gets a bone; 2 bones are left.", ["Draw 1 line from each dog.", "Every dog has a bone.", "Circle Yes."],
          "Frame: “Each dog can have a bone.”", "Pair real objects.", "Circling No. Response: “Does each dog have one?”", tell="“Left over bones are OK.”",
          tools=[OB(("teddy", 4), ("cube", 6))]),
        N("In this problem we draw 1 for each.", "1 worm under each bird makes 4 worms.", ["Put a finger on a bird.", "Draw 1 worm under it.", "Do each bird."],
          "Frame: “Each bird has a worm.”", "Place a counter under each bird first.", "Drawing too many. Response: “1 for each bird.”", tell="“1 worm under each bird.”",
          tools=[CT(4)]),
        N("In this problem the cookies are spread out.", "Match them: 5 and 5, none left over.", ["Draw a line from each child.", "Look for left over.", "Circle Yes."],
          "Frame: “Each child can have a cookie.”", "Move cubes together.", "Saying there are more cookies. Response: “Match first.”", tell="“Spread out is not more.”",
          tools=[CT(5)]),
        N("In this problem 1 child has no seat.", "6 children, 5 seats: not enough.", ["Draw 1 line from each child.", "Find the child with no seat.", "Circle No."],
          "Frame: “There is not a seat for each child.”", "Act it out with chairs.", "Circling Yes. Response: “Look at the last child.”", tell="“Check every child.”",
          tools=[OB(("teddy", 6), ("cube", 5))]),
        N("In this problem we check Joud's idea.", "The worms are spread out, but 5 birds and 4 worms: 1 bird has no worm.",
          ["Draw a line from each bird.", "Find the bird with no worm.", "Circle No."], "Frame: “Joud is not right. 1 bird has no worm.”",
          "Move cubes to match.", "Agreeing with Joud. Response: “Match them. Is a bird left over?”", tell="“Match first. Do not look at the length.”",
          reveals="Matches instead of judging by the look. Skip if overloaded.", tools=[CT(5)]),
        N("In this problem we draw 1 for each.", "1 ball under each cat makes 3 balls.", ["Put a finger on a cat.", "Draw 1 ball under it.", "Do each cat."],
          "Frame: “Each cat has a ball.”", "Place a counter under each cat first.", "Drawing 4. Response: “1 for each cat.”", tell="“1 ball under each cat.”",
          reveals="Makes a matching group. Skip if overloaded.", tools=[OB(("ball", 3))]),
    ],
    "exit": [
        N("In this problem we match bears and apples.", "2 bears have no apple: No.", ["Draw the lines."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling Yes. Note it.", reveals="Matches and spots the ones left over.", tools=[OB(("teddy", 4), ("apple", 2))]),
        N("In this problem we match frogs and cookies.", "Each frog gets one; 1 cookie left: Yes.", ["Draw the lines."], "Read the question aloud.",
          "Read aloud.", "Circling No because one is left. Note it.", reveals="Knows left over in the other group still means enough.",
          tools=[OB(("fish", 3), ("cube", 4))]),
    ],
})

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {}); kw["support"] = c; p["guide"] = gd(**kw)


def M(a, na, b, nb, ka="teddy", kb="cube"):
    """support card for matching na `a` with nb `b`."""
    left = (f"{na - nb} {a} left over: not enough." if na > nb else
            f"{nb - na} {b} left over: still enough." if nb > na else "None left over: enough.")
    return S([f"Put out {na} cubes for the {a} and {nb} counters for the {b}.", f"Push 1 counter next to each cube for the {a}.", left],
             [f"Put a finger on the first {a[:-1] if a.endswith('s') else a}.", "Draw 1 line to 1 in the other row.", "Do the next one. Then look for left over."],
             f"“1 line, 1 each. Is any {a[:-1] if a.endswith('s') else a} left over?”", [{"k": "objects", "items": [{"kind": ka, "n": na}, {"kind": kb, "n": nb}]}])


def CNT(n, thing, kind):
    return S([f"Put {n} counters in a row, 1 on each {thing}.", "Move each counter down as you count it.", f"The last number is how many: {n}."],
             [f"Cross off each {thing} as you count.", f"Write 1, 2, 3 ... under them. The last number is {n}."],
             "“Touch each one once. The last number tells how many.”", [{"k": "objects", "kind": kind, "n": n}, {"k": "numbertrack", "from": 1, "to": 10, "marker": n}])


def DRAW(n, a, b, kind):
    return S([f"Put {n} cubes in a row for the {a}.", f"Put 1 counter under each cube.", f"Count the counters: {n}."],
             [f"Put a finger on each {a[:-1]}.", f"Draw 1 {b} right under it.", f"Check: every {a[:-1]} has 1 {b}."],
             f"“1 {b} for each {a[:-1]}. Not more, not fewer.”", [{"k": "objects", "kind": kind, "n": n}, {"k": "counters", "n": n}])


_support(L, {
    "prereq": [CNT(5, "bird", "fish"), CNT(4, "apple", "apple"), CNT(6, "dog", "teddy")],
    "ido": [M("birds", 5, "worms", 5, "fish", "leaf"), M("dogs", 5, "bones", 4)],
    "wedo": [M("children", 4, "apples", 3, "teddy", "apple"), M("cats", 3, "balls", 5, "teddy", "ball"),
             M("birds", 4, "worms", 4, "fish", "leaf"), M("children", 4, "seats", 5)],
    "youdo": [M("bears", 3, "cookies", 3), M("children", 5, "balls", 4, "teddy", "ball"), M("dogs", 4, "bones", 6),
              DRAW(4, "birds", "worm", "fish"), M("children", 5, "cookies", 5), M("children", 6, "seats", 5),
              M("birds", 5, "worms", 4, "fish", "leaf"), DRAW(3, "cats", "ball", "ball")],
    "exit": [M("bears", 4, "apples", 2, "teddy", "apple"), M("frogs", 3, "cookies", 4, "fish", "cube")],
})
L["youdo"][6]["guide"] = gd(**{**L["youdo"][6]["guide"].kw, "support": {**L["youdo"][6]["guide"].kw["support"],
                             "ideas": "Push the spread-out worms together first. Spread out is not more."}})

L["warm4_guides"] = [
    _gd(intro="Count the dots.", steps=["Touch each dot once.", "Count the top row: 5.", "Count on: 6, 7, 8, 9.", "Write 9."],
        point="The last number we say tells how many.", ell="Frame: “There are 9 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 9, "layout": "frame"}],
        support=S(["Put 9 counters on a ten frame: 5 on top, 4 below.", "Count them: 5, then 6, 7, 8, 9."], ["Cross off each dot as you count it."],
                  "“5 on top. Count on.”", [{"k": "tenframe", "count": 9}])),
    _gd(intro="Add 4 and 3.", steps=["Start at 4.", "Count on 3: 5, 6, 7.", "Write 7."], point="Start at 4 and count on 3 more.",
        ell="Frame: “4 and 3 make 7.”", tier2="Show 4 fingers and 3 fingers.", watch="Writing 6 (counting 4 again). Response: “Say 4, then count on.”",
        tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]]}],
        support=S(["Put 4 red and 3 yellow counters on a ten frame.", "Count them all: 7."], ["Draw 4 dots and 3 dots.", "Count all the dots: 7."],
                  "“4 and 3 more.”", [{"k": "tenframe", "count": 7}, {"k": "fingers", "n": 7}])),
    _gd(intro="How many cups fill the pitcher?", steps=["Look at the cups under the pitcher.", "Count them: 4.", "Write 4."],
        point="We measure how much a pitcher holds by counting the cups.", ell="Frame: “4 cups fill the pitcher.”", tier2="Pour real cups of water (or rice) into a pitcher.",
        watch="Writing 1 (one pitcher). Response: “Count the cups.”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0.25]}],
        support=S(["Pour 4 small cups of rice into a pitcher.", "Count each cup as you pour: 1, 2, 3, 4."], ["Point to each cup in the picture and count."],
                  "“Each cup goes in the pitcher. How many cups?”", [{"k": "jug", "scale": False, "jugs": [1, 0.25]}])),
    _gd(intro="Write the number.", steps=["A full ten frame is 10.", "Count on the other frame: 11, 12, 13, 14.", "Write 14."],
        point="A full ten frame is 10. 10 and 4 make 14.", ell="Frame: “10 and 4 is 14.”", tier2="Fill 2 real ten frames.",
        watch="Writing 4 or 41. Response: “The full frame is 10. Count on.”", tools=[{"k": "tenframe", "count": 10, "count2": 4, "frames": 2}],
        support=S(["Fill 1 ten frame with 10 counters.", "Put 4 on the next frame.", "Say 10, then 11, 12, 13, 14."], ["Draw 10 dots in a full frame and 4 dots.", "Count on from 10."],
                  "“Full frame: 10. Then count on.”", [{"k": "tenframe", "count": 10, "count2": 4, "frames": 2}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "flashdots", "n": 9, "style": "tenframe", "seconds": 2}, {"k": "tenframe", "count": 9}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 10}, {"k": "tenframe", "count": 10}],
        [{"k": "jug", "scale": False, "jugs": [1, 0.25]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 3, "color": "red"}]}],
        [{"k": "tenframe", "count": 10, "count2": 4, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 14}, {"k": "cube", "towers": [10, 4]}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 5, "kind": "counter", "layout": "line"}, {"k": "counters", "n": 5, "rows": 5}, {"k": "tenframe", "count": 5}],
        [{"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "objects", "items": [{"kind": "apple", "n": 4}]}, {"k": "cube", "towers": [4, 4]}],
        [{"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "counters", "n": 6, "rows": 5}, {"k": "tenframe", "count": 6}],
    ],
    "ido": [
        [{"k": "matchline", "a": 5, "b": 5, "kind_a": "apple", "kind_b": "ball", "mode": "objects"}, {"k": "objects", "items": [{"kind": "apple", "n": 5}, {"kind": "ball", "n": 5}]}, {"k": "cube", "towers": [5, 5]}],
        [{"k": "matchline", "a": 5, "b": 4, "kind_a": "teddy", "kind_b": "cube", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 5}, {"kind": "cube", "n": 4}]}, {"k": "cube", "towers": [5, 4]}],
    ],
    "wedo": [
        [{"k": "matchline", "a": 4, "b": 3, "kind_a": "teddy", "kind_b": "apple", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "apple", "n": 3}]}, {"k": "cube", "towers": [4, 3]}],
        [{"k": "matchline", "a": 3, "b": 5, "kind_a": "teddy", "kind_b": "ball", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 3}, {"kind": "ball", "n": 5}]}, {"k": "cube", "towers": [3, 5]}],
        [{"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "counters", "n": 4, "rows": 4}, {"k": "cube", "towers": [4, 4]}],
        [{"k": "matchline", "a": 4, "b": 5, "kind_a": "teddy", "kind_b": "cube", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "cube", "n": 5}]}, {"k": "cube", "towers": [4, 5]}],
    ],
    "youdo": [
        [{"k": "matchline", "a": 3, "b": 3, "kind_a": "teddy", "kind_b": "cube", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 3}, {"kind": "cube", "n": 3}]}, {"k": "cube", "towers": [3, 3]}],
        [{"k": "matchline", "a": 5, "b": 4, "kind_a": "teddy", "kind_b": "ball", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 5}, {"kind": "ball", "n": 4}]}, {"k": "cube", "towers": [5, 4]}],
        [{"k": "matchline", "a": 4, "b": 6, "kind_a": "teddy", "kind_b": "cube", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "cube", "n": 6}]}, {"k": "cube", "towers": [4, 6]}],
        [{"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "counters", "n": 4, "rows": 4}, {"k": "cube", "towers": [4, 4]}],
        [{"k": "matchline", "a": 5, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "counters", "n": 5, "rows": 5}, {"k": "cube", "towers": [5, 5]}],
        [{"k": "matchline", "a": 6, "b": 5, "kind_a": "teddy", "kind_b": "cube", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 6}, {"kind": "cube", "n": 5}]}, {"k": "cube", "towers": [6, 5]}],
        [{"k": "matchline", "a": 5, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "counters", "n": 5, "rows": 5}, {"k": "cube", "towers": [5, 5]}],
        [{"k": "matchline", "a": 3, "b": 3, "kind_a": "ball", "kind_b": "ball", "mode": "objects"}, {"k": "objects", "items": [{"kind": "ball", "n": 3}]}, {"k": "cube", "towers": [3, 3]}],
    ],
    "exit": [
        [{"k": "matchline", "a": 4, "b": 2, "kind_a": "teddy", "kind_b": "apple", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "apple", "n": 2}]}, {"k": "cube", "towers": [4, 2]}],
        [{"k": "matchline", "a": 3, "b": 4, "kind_a": "fish", "kind_b": "cube", "mode": "objects"}, {"k": "objects", "items": [{"kind": "fish", "n": 3}, {"kind": "cube", "n": 4}]}, {"k": "cube", "towers": [3, 4]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}),
        ({"k": "tenframe", "count": 4, "count2": 3}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 3]}),
        ({"k": "jug", "scale": False, "jugs": [1, 0.25]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 3, "color": "red"}]}),
        ({"k": "tenframe", "count": 1}, {"k": "dotcards", "n": 10, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "countmat", "n": 5, "kind": "counter", "layout": "line"}, {"k": "counters", "n": 5, "rows": 5}),
        ({"k": "countmat", "n": 4, "kind": "apple", "layout": "line"}, {"k": "counters", "n": 1}),
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "counters", "n": 6, "rows": 5}),
    ],
    "ido": [
        ({"k": "matchline", "a": 5, "b": 5, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "apple", "n": 5}, {"kind": "ball", "n": 5}]}),
        ({"k": "matchline", "a": 5, "b": 4, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 5}, {"kind": "cube", "n": 4}]}),
    ],
    "wedo": [
        ({"k": "matchline", "a": 4, "b": 3, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "apple", "n": 3}]}),
        ({"k": "matchline", "a": 3, "b": 5, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 3}, {"kind": "ball", "n": 5}]}),
        ({"k": "cube", "n": 4}, {"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
        ({"k": "matchline", "a": 4, "b": 5, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "cube", "n": 5}]}),
    ],
    "youdo": [
        ({"k": "matchline", "a": 3, "b": 3, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 3}, {"kind": "cube", "n": 3}]}),
        ({"k": "matchline", "a": 5, "b": 4, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 5}, {"kind": "ball", "n": 4}]}),
        ({"k": "matchline", "a": 4, "b": 6, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "cube", "n": 6}]}),
        ({"k": "cube", "n": 4}, {"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
        ({"k": "cube", "n": 5}, {"k": "matchline", "a": 5, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
        ({"k": "matchline", "a": 6, "b": 5, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 6}, {"kind": "cube", "n": 5}]}),
        ({"k": "cube", "n": 5}, {"k": "matchline", "a": 5, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
        ({"k": "cube", "n": 3}, {"k": "counters", "n": 1}),
    ],
    "exit": [
        ({"k": "matchline", "a": 4, "b": 2, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "apple", "n": 2}]}),
        ({"k": "matchline", "a": 3, "b": 4, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "fish", "n": 3}, {"kind": "cube", "n": 4}]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'dotcards', 'n': 9, 'layout': 'frame'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[4, 5, '+1'], [5, 6, '+1'], [6, 7, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.25]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many birds with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'counter', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'apple', 'kind_b': 'apple', 'mode': 'objects'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dogs with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'counter', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each bird have a worm?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'matchline', 'a': 5, 'b': 5, 'kind_a': 'apple', 'kind_b': 'ball', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each dog have a bone?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'matchline', 'a': 5, 'b': 4, 'kind_a': 'teddy', 'kind_b': 'cube', 'mode': 'objects'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each child have an apple?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No (1 child has no apple)', tool={'k': 'matchline', 'a': 4, 'b': 3, 'kind_a': 'teddy', 'kind_b': 'apple', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each cat have a ball?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes (2 balls are left over)', tool={'k': 'matchline', 'a': 3, 'b': 5, 'kind_a': 'teddy', 'kind_b': 'ball', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each bird have a worm?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'apple', 'kind_b': 'apple', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each child sit?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes (1 seat is left over)', tool={'k': 'matchline', 'a': 4, 'b': 5, 'kind_a': 'teddy', 'kind_b': 'cube', 'mode': 'objects'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each bear have a cookie?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'teddy', 'kind_b': 'cube', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each child have a ball?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'matchline', 'a': 5, 'b': 4, 'kind_a': 'teddy', 'kind_b': 'ball', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each dog have a bone?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'matchline', 'a': 4, 'b': 6, 'kind_a': 'teddy', 'kind_b': 'cube', 'mode': 'objects'}),
        dict(mode='build', prompt='Use cubes to show 1 worm for each bird.', correct_when='Builds it: 4 worms, 1 under each bird', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'apple', 'kind_b': 'apple', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each child have a cookie?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'matchline', 'a': 5, 'b': 5, 'kind_a': 'apple', 'kind_b': 'apple', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is there a seat for each child?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'matchline', 'a': 6, 'b': 5, 'kind_a': 'teddy', 'kind_b': 'cube', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 1 bird has no worm. The worms are spread out, but there are not enough.', tool={'k': 'matchline', 'a': 5, 'b': 5, 'kind_a': 'apple', 'kind_b': 'apple', 'mode': 'objects'}),
        dict(mode='build', prompt='Use cubes to show 1 ball for each cat.', correct_when='Builds it: 3 balls', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'ball', 'kind_b': 'ball', 'mode': 'objects'}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each bear have an apple?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'matchline', 'a': 4, 'b': 2, 'kind_a': 'teddy', 'kind_b': 'apple', 'mode': 'objects'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each frog have a cookie?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'matchline', 'a': 3, 'b': 4, 'kind_a': 'fish', 'kind_b': 'cube', 'mode': 'objects'}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_M11 = "Reteach the prerequisite: 1 to 1 matching with real things. Put 1 cup on each plate, then look for left over."
_CNT = "Reteach the prerequisite: touch and count. Push a counter onto each picture as you count."
# decision 7: a partly worked We Do 1 (the I Do 1 type): 4 cats and 4 balls, 3 lines are drawn; students draw the last line and circle Yes
add_problem(L, "wedo", dict(prompt="3 lines are drawn. Draw the last line. Can each cat have a ball?", svg=match("cat", 4, "ball", 4, lines=3, write=True), work=YN, a="Yes",
                            notes="Partly worked: 3 lines are drawn. Students draw 1 line from the last cat and circle Yes."),
            dict(intro="In this problem we finish the last step.", point="3 cats already have a ball. The last cat gets the last ball: none left over, so there are enough.",
                 steps=["Follow the 3 lines together.", "Students draw 1 line from the last cat to the last ball.", "No cat is left over: circle Yes."],
                 say="“3 cats have a ball. Does the last cat have a ball?”", student="“Each cat can have a ball.”",
                 ell="Frame: “Each cat can have a ball.”", tier2="Put a cube on each cat and a counter on each ball. Pair them.",
                 watch="Drawing 2 lines to 1 ball. Response: “1 line, 1 each.”", stuck=_M11, tools=[OB(("teddy", 4), ("ball", 4))]),
            M("cats", 4, "balls", 4, "teddy", "ball"),
            best=[{"k": "matchline", "a": 4, "b": 4, "kind_a": "teddy", "kind_b": "ball", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "ball", "n": 4}]}, {"k": "cube", "towers": [4, 4]}],
            tools=({"k": "matchline", "a": 4, "b": 4, "kind_a": "cube", "kind_b": "counter", "mode": "objects"}, {"k": "objects", "items": [{"kind": "teddy", "n": 4}, {"kind": "ball", "n": 4}]}),
            nopencil=dict(mode='hold_up', card='yesno', prompt='Show yes or no: can each cat have a ball?', choices=['yes', 'no'], answer='yes',
                          correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'teddy', 'kind_b': 'ball', 'mode': 'objects'}),
            at=0)
# decision 7: the first 3 You Do problems are already ★ and one type (draw lines, can each ... have a ...?)
fill_teacher(L, {
    "prereq": [("“Touch each bird once. How many?”", _CNT), ("“Touch each apple once. How many?”", _CNT), ("“Touch each dog once. How many?”", _CNT)],
    "ido": [(None, _M11), ("“Follow each line. Is a dog left over?”", _M11)],
    "wedo": [(None, None), ("“Draw 1 line from each child. Is a child left over?”", _M11), ("“Draw 1 line from each cat. Does each cat have a ball?”", _M11),
             ("“The worms are spread out. Match them first.”", "Reteach the prerequisite: spread out is not more. Line up 4 cubes and spread out 4 cubes; match them."),
             ("“Draw 1 line from each child to a seat.”", "Reteach the prerequisite: 1 to 1 matching. Act it out with children and chairs.")],
    "youdo": [(None, _M11), (None, _M11), (None, _M11), (None, "Reteach the prerequisite: 1 for each. Put 1 counter under each bird first."),
              (None, "Reteach the prerequisite: spread out is not more. Move the cubes together to match."), (None, _M11),
              (None, "Reteach the prerequisite: spread out is not more. Match with real cubes and look for left over."),
              (None, "Reteach the prerequisite: 1 for each. Put 1 counter under each cat first.")],
    "exit": [("“Read it yourself. Draw the lines.”", _M11), ("“Read it yourself. Draw the lines.”", _M11)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ “Draw lines” problems
