"""Kindergarten · Less than, greater than, equal to. Support block lesson (K W33).
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 12 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Say the whole sentence first (“3 is less than 5”), then write
the matching sign &lt;, &gt; or =: the open side faces the greater number. Cube towers, ten frames and number words, then
bare numbers; draw a picture to show a sentence. Pictures are our own: two cube towers, two ten frames, cards.
Test formats practised: circle 1 answer, circle all that apply, True / False. K rules: at most 2 frame lines a problem,
4-page sheet. Year build yb65."""
from defs._yb65 import N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, nc, W, choices
from defs._yb18 import towers, towers_sym as _tsym, frames2, cards, wshapes, group

towers_sym = lambda a, b, sym=None: _tsym(a, b, sym=sym, s=42, fs=56)
from defs._k_w09 import trk, tfn
import svg

CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
NT = {"k": "numbertrack", "from": 0, "to": 10}
SIGN = lambda a, b: big(f"{a} {{B}} {b}")
PH3 = pick("less than", "greater than", "equal to")
DRAW = lambda: W(svg._svg(420, 150, '<rect x="4" y="4" width="412" height="142" rx="12" fill="white" stroke="#222" stroke-width="2.4"/>'))


def two_draw():
    """2 empty boxes side by side to draw 2 towers or 2 groups in."""
    b = ''.join(f'<rect x="{4 + i * 220}" y="4" width="200" height="150" rx="12" fill="white" stroke="#222" stroke-width="2.4"/>' for i in range(2))
    return W(svg._svg(428, 158, b))


WARM4 = [
    Wm(wq("Count the stars.", nc(group("star", 7, s=46, per=4)), "{B}"), "7", "Count the stars.", "Counting", "fluency"),
    Wm(wq("Circle the square.", wshapes("tri", "square", "circle")), "the square (in the middle)", "Circle the square.", "Shape", "last month"),
    Wm(wq("Count in 5s. What comes next?", trk([5, 10, 15, None], cell=70, h=66, fs=34)), "20", "5, 10, 15, ___", "Count in 5s", "last week"),
    Wm(wq("Count back. What comes next?", trk([6, 5, 4, None], cell=70, h=66, fs=34)), "3", "6, 5, 4, ___", "Count back", "last term"),
]

L = dict(
    id="K_Less_than_greater_than_equal_to", warm_h=30, check_h=48,
    tools=["compare", "cube", "tenframe", "numbertrack"],
    grade="Kindergarten",
    title="Less than, greater than, equal to",
    ican="I can say and write less than (&lt;), greater than (&gt;) and equal to (=).",
    ccss="",
    wrm="WRM Year 1 · Autumn Block 1 · Step 12",
    prereq=[
        dict(q=wq("Circle the tower with more cubes.", towers(5, 2, gap=70)), a="the 1st tower (5 cubes)", slide="Which tower has more cubes?"),
        dict(q=wq("Count the counters.", nc(tfn(6, cell=52)), "{B}"), a="6", slide="Count the counters."),
        dict(q=f'Which number is smaller? Circle it.{choices([4, 7])}', a="4", slide="Which is smaller, 4 or 7?"),
    ],
    intro=dict(
        vocab=[("less than", "fewer: &lt;"), ("greater than", "more: &gt;"), ("equal to", "the same: =")],
        svg=towers_sym(2, 3, sym="&lt;"),
        rule="Say it first: 2 is less than 3. Then write the sign. The open side faces the greater number: 2 &lt; 3.",
        stem="___ is less than ___. ___ is greater than ___. ___ is equal to ___.",
    ),
    ido=[
        dict(prompt="Count. Circle the words.", svg=towers_sym(2, 3), work=fr("2 is " + pick("less than", "greater than") + " 3."), a="2 is less than 3.",
             notes="Count each tower: 2 and 3. 3 is taller. Say: “2 is less than 3.” The sign is &lt;."),
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=towers_sym(4, 4), work=SIGN(4, 4), a="4 = 4",
             notes="Same height, same number. Say: “4 is equal to 4.” Write =."),
        dict(prompt="Draw towers to show 1 is less than 3.", svg=two_draw(), work=SIGN(1, 3), a="A tower of 1 and a tower of 3. 1 &lt; 3",
             notes="Draw 1 cube, then 3 cubes. The 3 tower is taller. 1 &lt; 3: the open side faces 3."),
    ],
    wedo=[
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=frames2(7, 9, cell=34), work=SIGN(7, 9), a="7 &lt; 9"),
        dict(prompt="Draw towers to show 4 is greater than 3.", svg=two_draw(), work=SIGN(4, 3), a="4 &gt; 3"),
        dict(prompt="Circle the card that is true.", svg=cards(["5 &lt; 2", "6 &gt; 1", "3 = 4"], w=120, fs=34), a="6 &gt; 1"),
    ],
    youdo=[
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=towers_sym(5, 3), work=SIGN(5, 3), a="5 &gt; 3"),
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=frames2(6, 6, cell=34), work=SIGN(6, 6), a="6 = 6"),
        dict(stars=1, prompt="Circle the words.", svg=towers_sym(1, 4), work=fr("1 is " + PH3 + " 4."), a="1 is less than 4."),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=SIGN("five", 5) + SIGN(8, 2), a="five = 5 · 8 &gt; 2"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=SIGN(0, 3) + SIGN(9, 10), a="0 &lt; 3 · 9 &lt; 10"),
        dict(stars=2, wide=True, prompt="Tiny says: “7 &gt; 4.” Circle True or False.", svg=towers_sym(7, 4), work=TF, a="True. 7 is greater than 4."),
        dict(stars=3, prompt="Circle all the numbers that make it true.", work=big("6 &lt; {B}") + choices([3, 7, 9, 6]), a="7 and 9"),
        dict(stars=3, prompt="Draw a picture to show 2 is equal to 2.", svg=two_draw(), work=SIGN(2, 2), a="2 = 2"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=SIGN(4, 4) + SIGN(3, 7), a="4 = 4 · 3 &lt; 7"),
        dict(wide=True, prompt="5 is greater than 2. Write the sign.", work=SIGN(5, 2), a="5 &gt; 2"),
    ],
)
L["student_intro"] = "In this lesson we will say less than, greater than or equal to. Then we write the sign: &lt;, &gt; or =."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 12 · Less than, greater than, equal to"
L["guide_url"] = "https://drive.google.com/file/d/1ooYsPG0oJu66PggGuQ1UxVU7QzeOeJBD/view"
L["guide"] = guide(
    one="We compare 2 numbers with words, then with a sign: “___ is less than / greater than / equal to ___,” then &lt;, &gt; or =.",
    dnm="say the whole sentence BEFORE writing the sign. The open side of &lt; and &gt; faces the greater number. For numbers we say “greater”, not “bigger”.",
    model="2 cube towers side by side, then 2 ten frames, then bare numbers; straws to make the signs.",
    avoid="Comparing more than 2 numbers; reading = as “makes”.",
    strands=["counting (fluency)", "shape (last month)", "count in 5s (last week)", "count back (last term)"],
    checks=["The tower with 5 has more.", "Count 6 counters.", "4 is smaller than 7."],
    gate="if children cannot say which set has more or fewer, stay with towers. Line up 2 towers and compare.",
    vocab=[("less than", "fewer: &lt;"), ("greater than", "more: &gt;"), ("equal to", "the same: =")],
    words=["“Which tower is taller? Which number is greater?”", "“Say the whole sentence.”", "“Which way does the open side face?”",
           "“How do you know?”"],
    routine="Count both, say the sentence, write the sign with the open side to the greater number, read it back.",
    route=["Make the 3 signs with straws.", "Build 2 towers; find the taller one.", "Say the sentence: “2 is less than 3.”",
           "We Do 1, partly worked: “4 is taller” is written; students circle greater than.",
           "Write the sign: the open side faces 3.", "Then ten frames and bare numbers.", "Only then: draw a picture and “6 &lt; ?”."],
    ido_watch=["<b>Mixes up &lt; and &gt;:</b> “The open side faces the greater number.”", "<b>Says “bigger”:</b> “For numbers we say greater.”"],
    talk="Partner A builds 2 towers. Partner B says the sentence and writes the sign. Swap.",
    wedo_watch=["<b>Draws towers the same height:</b> “4 is greater: make that tower taller.”", "<b>Circles 3 = 4:</b> “Build them. Are they the same?”"],
    stuck="Build both numbers with cubes and stand the towers side by side.",
    indep="Check every child's first ★ problem within 2 minutes. Cubes on every table. Read each question aloud.",
    skip="Protect: say the sentence and write the sign for 2 towers. Leave “6 &lt; ?” and drawing (★★★) until the signs are secure.",
    exits=["4 = 4 and 3 &lt; 7.", "5 &gt; 2."],
    show="Show 5 ◯ 2. “Say the sentence. Which sign? Which way does it open?”",
    stems="“___ is less than ___.” “___ is greater than ___.” “___ is equal to ___.”",
    support="Cubes, ten frames, straws for the signs, a 0 to 10 number track.",
)
finish_warm(L, WARM4, "Touch each star; trace the square; count in 5s on fingers; count back on a number track.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: less than, greater than and equal to.",
                      point="The 3 tower is taller, so 3 is greater and 2 is less. The sign opens toward the greater number: 2 &lt; 3.",
                      ell="Make &lt; and &gt; with 2 straws. Point to each tower and say “less than”, “greater than”. Students echo.",
                      student="“2 is less than 3.” Choral, partner, alone.",
                      tier2="Build the 2 towers with real cubes. Put a straw sign between them.",
                      watch="Children who point the sign at the smaller tower. Response: “Open side to the greater number.”")

attach(L, {
    "prereq": [
        N("In this problem we find more.", "The taller tower has more cubes: 5.", ["Look at both towers.", "Circle the taller one."], "Frame: “5 is more than 2.”",
          "Build both towers.", "Circling the short tower. Response: “Which has more cubes?”", tools=[CMP(5, 2)]),
        N("In this problem we count counters.", "5 on top and 1 more: 6.", ["Count the top row: 5.", "1 more: 6."], "Frame: “There are 6.”",
          "Touch each counter.", "Writing 5. Response: “Count the bottom row too.”", tools=[{"k": "tenframe", "count": 6}]),
        N("In this problem we find the smaller number.", "4 comes before 7 when we count, so 4 is smaller.", ["Find 4 and 7 on the track.", "4 comes first."],
          "Frame: “4 is smaller than 7.”", "Point to both on a number track.", "Circling 7. Response: “Which comes first when we count?”", tools=[NT]),
    ],
    "ido": [
        N("In this problem we say the words.", "The 3 tower is taller, so 2 is less than 3.", ["Count both towers.", "Find the taller one.", "Say “2 is less than 3.”"],
          "Frame: “2 is less than 3.”", "Build both towers.", "Circling greater than. Response: “Is 2 the taller tower?”",
          say="“Which tower is taller? Say the sentence.”", tools=[CMP(2, 3)]),
        N("In this problem the towers are the same.", "Same height, same number: 4 is equal to 4.", ["Count both: 4 and 4.", "Same: write =."],
          "Frame: “4 is equal to 4.”", "Stand the towers side by side.", "Writing &lt;. Response: “Is one taller?”", tools=[CMP(4, 4)]),
        N("In this problem we draw towers.", "1 cube and 3 cubes. The 3 tower is taller, so 1 &lt; 3.", ["Draw 1 cube.", "Draw 3 cubes.", "Write &lt;."],
          "Frame: “1 is less than 3.”", "Build it with cubes first.", "Drawing towers the same height. Response: “3 is more cubes.”", tools=[CMP(1, 3)]),
    ],
    "wedo": [
        N("In this problem we compare ten frames.", "7 and 9: 9 has more, so 7 is less than 9: 7 &lt; 9.", ["Count each frame.", "Say the sentence.", "Write &lt;."],
          "Frame: “7 is less than 9.”", "Put counters on 2 ten frames.", "Writing &gt;. Response: “Open side to 9.”", tools=[CMP(7, 9)]),
        N("In this problem we draw to show greater.", "4 cubes and 3 cubes: the 4 tower is taller: 4 &gt; 3.", ["Draw 4 cubes.", "Draw 3 cubes.", "Write &gt;."],
          "Frame: “4 is greater than 3.”", "Build it first.", "Writing &lt;. Response: “Which is greater? Open to it.”", tools=[CMP(4, 3)]),
        N("In this problem we find the true card.", "6 is greater than 1: true. 5 is not less than 2. 3 is not equal to 4.",
          ["Read each card.", "Build each with cubes.", "Circle 6 &gt; 1."], "Frame: “6 is greater than 1.”", "Cubes for each card.",
          "Circling 5 &lt; 2. Response: “Say it: 5 is less than 2?”"),
    ],
    "youdo": [
        N("In this problem we write a sign.", "5 is greater than 3: 5 &gt; 3.", ["Count both.", "Say it.", "Write &gt;."], "Frame: “5 is greater than 3.”",
          "Cubes.", "Writing &lt;. Response: “Open to the greater number.”", tell="“Say it before you write.”", tools=[CMP(5, 3)]),
        N("In this problem the frames are the same.", "6 and 6: equal to.", ["Count both.", "Write =."], "Frame: “6 is equal to 6.”", "Counters on frames.",
          "Writing &gt;. Response: “Are they the same?”", tell="“Same number: =.”", tools=[CMP(6, 6)]),
        N("In this problem we circle the words.", "4 is taller, so 1 is less than 4.", ["Count both.", "Circle less than."], "Frame: “1 is less than 4.”",
          "Cubes.", "Circling greater than. Response: “Which tower is taller?”", tell="“Read the sentence aloud.”", tools=[CMP(1, 4)]),
        N("In this problem we compare a word and numbers.", "five is 5, so five = 5. 8 is greater than 2.", ["Read five as 5.", "Write =.", "Then 8 and 2: &gt;."],
          "Frame: “five is equal to 5.”", "Show 5 fingers for five.", "Writing &lt; for five and 5. Response: “five is the number 5.”",
          tell="“A word can be a number.”", tools=[CMP(5, 5)]),
        N("In this problem we compare numbers.", "0 is less than 3. 9 is less than 10.", ["0 and 3: &lt;.", "9 and 10: &lt;."], "Frame: “0 is less than 3.”",
          "Number track.", "Writing &gt; for 9 and 10. Response: “Which comes first?”", tell="“0 means none.”", tools=[NT]),
        N("In this problem we check Tiny.", "7 is taller than 4, so 7 &gt; 4 is true.", ["Count both.", "Say it.", "Circle True."], "Frame: “7 is greater than 4.”",
          "Cubes.", "Circling False. Response: “Which way does it open?”", tell="“Say the sentence first.”", tools=[CMP(7, 4)]),
        N("In this problem we find greater numbers.", "Numbers greater than 6: 7 and 9.", ["Find 6 on the track.", "Numbers after 6 are greater.", "Circle 7 and 9."],
          "Frame: “7 is greater than 6.”", "Number track.", "Circling 6. Response: “6 is equal to 6, not greater.”", tell="“There may be more than 1.”",
          reveals="Sees many numbers fit. Skip if overloaded.", tools=[NT]),
        N("In this problem we draw equal towers.", "2 cubes and 2 cubes: the same: 2 = 2.", ["Draw 2 cubes.", "Draw 2 cubes.", "Write =."],
          "Frame: “2 is equal to 2.”", "Build it first.", "Drawing different heights. Response: “Equal means the same.”", tell="“Make them the same.”",
          reveals="Shows equal with a picture."),
    ],
    "exit": [
        N("In this problem we write signs.", "4 = 4. 3 is less than 7: &lt;.", ["Say each sentence.", "Write the sign."], "Read the question aloud.",
          "Read aloud; no prompting.", "Mixing up &lt; and &gt;. Note it.", reveals="Chooses the sign for numbers."),
        N("In this problem we match words to a sign.", "Greater than is &gt;: 5 &gt; 2.", ["Read the sentence.", "Write &gt;."], "Read the question aloud.",
          "Read aloud.", "Writing &lt;. Note it.", reveals="Links the words to the sign."),
    ],
})


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
from lessons import _gd as _gd0


def _cmp(a, b, how="towers"):
    """support: compare a and b with cube towers and a number track."""
    w = "less than" if a < b else ("greater than" if a > b else "equal to")
    sg = "&lt;" if a < b else ("&gt;" if a > b else "=")
    con = [f"Build a tower of {a} cubes and a tower of {b} cubes.", "Stand them side by side.",
           ("Same height: equal." if a == b else f"The taller tower is {max(a, b)}.")]
    if how == "frames":
        con[0] = f"Put {a} counters on one ten frame and {b} on another."
        con[2] = "Same: equal." if a == b else f"The frame with more is {max(a, b)}."
    vis = [f"Draw {a} dots in a row and {b} dots below.", "Match them 1 to 1.", f"Write {a} {sg} {b}: the open side faces the greater number."]
    if a == b:
        vis[2] = f"Every dot has a partner: {a} = {b}."
    return dict(concrete=con, visual=vis, say=f"“{a} is {w} {b}.” Say it, then write {sg}.",
                ideas="Make the sign with 2 straws: open it toward the taller tower.", tools=[CMP(a, b), {"k": "numbertrack", "from": 0, "to": 10}])


_SUP = {
    "prereq": [_cmp(5, 2), dict(concrete=["Put 6 counters on a ten frame.", "Touch each one and count.", "5 on top, 1 below: 6."],
                                visual=["Cross each counter as you count.", "Write 6."], say="“5 and 1 more is 6.”", tools=[{"k": "tenframe", "count": 6}]),
               dict(concrete=["Build towers of 4 and 7 cubes.", "The shorter tower is 4.", "4 is smaller."], visual=["Ring 4 and 7 on a track.", "4 comes first: it is smaller."],
                    say="“4 comes before 7. 4 is smaller.”", tools=[CMP(4, 7), NT])],
    "ido": [_cmp(2, 3), _cmp(4, 4), _cmp(1, 3)],
    "wedo": [_cmp(7, 9, "frames"), _cmp(4, 3),
             dict(concrete=["Build each card with 2 towers: 5 and 2, 6 and 1, 3 and 4.", "Say each card: is it true?", "Only 6 &gt; 1 is true."],
                  visual=["Find both numbers of each card on a track.", "Check: is the open side at the greater number?"], say="“6 is greater than 1. True.”",
                  tools=[CMP(6, 1), CMP(5, 2), CMP(3, 4)])],
    "youdo": [_cmp(5, 3), _cmp(6, 6, "frames"), _cmp(1, 4),
              dict(concrete=["Show five with 5 fingers. Build 5 cubes.", "five and 5 are the same: =.", "Build 8 and 2: 8 is taller, &gt;."],
                   visual=["Write 5 under the word five.", "Draw 8 dots and 2 dots. Match them."], say="“five is equal to 5. 8 is greater than 2.”",
                   tools=[CMP(5, 5), CMP(8, 2)]),
              dict(concrete=["0 cubes and 3 cubes: 0 is none, so it is less.", "Build 9 and 10: 10 is taller.", "Both signs: &lt;."],
                   visual=["Ring 0 and 3, then 9 and 10 on a track.", "The first number comes first both times: less than."], say="“0 is less than 3. 9 is less than 10.”",
                   tools=[CMP(0, 3), CMP(9, 10), NT]),
              _cmp(7, 4),
              dict(concrete=["Build a tower of 6.", "Build towers of 3, 7, 9 and 6.", "Which are taller than 6? 7 and 9."],
                   visual=["Draw a track 0 to 10. Ring 6.", "Numbers after 6 are greater: ring 7 and 9."], say="“7 and 9 are greater than 6. 6 is equal to 6.”",
                   tools=[{"k": "numbertrack", "from": 0, "to": 10, "marker": 6}, CMP(6, 7)]),
              _cmp(2, 2)],
    "exit": [dict(_cmp(3, 7), concrete=["Build towers of 4 and 4: same, =.", "Build towers of 3 and 7: 7 is taller, &lt;."],
                  say="“4 is equal to 4. 3 is less than 7.”", tools=[CMP(4, 4), CMP(3, 7)]), _cmp(5, 2)],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd0(support=_s)

L["warm4_guides"] = [
    _gd0(intro="In this box we count stars.", steps=["Touch each star once.", "Say 1 number for each.", "Write 7."], point="The last number we say is how many: 7.",
         ell="Frame: “There are 7 stars.”", tier2="Put a counter on each star.", watch="Counting a star twice. Response: “Touch each one once.”",
         tools=[{"k": "objects", "kind": "star", "n": 7}],
         support=dict(concrete=["Put a counter on each star.", "Move them to a ten frame. Count: 7."], visual=["Cross each star as you count."], say="“4 and 3 more is 7.”",
                      tools=[{"k": "tenframe", "count": 7}])),
    _gd0(intro="In this box we find the square.", steps=["Look at each shape.", "Count the sides of the middle shape: 4.", "Circle the square."],
         point="A square has 4 straight sides, all the same length.", ell="Frame: “This is a square.”", tier2="Trace real shapes.",
         watch="Circling the triangle. Response: “Count its sides.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}],
         support=dict(concrete=["Give a triangle, square and circle block.", "Count the sides of each.", "4 same sides: the square."], visual=["Dot each side.", "4 dots: the square."],
                      say="“A square has 4 sides, all the same.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["sides"]}])),
    _gd0(intro="In this box we count in 5s.", steps=["Read 5, 10, 15.", "Add 1 more hand of 5.", "Write 20."], point="Counting in 5s adds 5 each time: 15 and 5 more is 20.",
         ell="Frame: “After 15 comes 20.”", tier2="Hold up hands of 5 as you count.", watch="Writing 16. Response: “We count in 5s, not 1s.”",
         tools=[{"k": "hundred", "window": [1, 30], "multiples": 5}],
         support=dict(concrete=["Show 3 hands (5 fingers each): 5, 10, 15.", "Add 1 more hand.", "Count: 20."], visual=["Draw 4 hands or 4 rows of 5 dots.", "Count in 5s: 5, 10, 15, 20."],
                      say="“5, 10, 15, 20. 5 more each time.”", tools=[{"k": "hundred", "window": [1, 30], "multiples": 5}, {"k": "fingers", "n": 5}])),
    _gd0(intro="In this box we count back.", steps=["Read 6, 5, 4.", "Say the next number going back.", "Write 3."], point="Counting back: each number is 1 less.",
         ell="Frame: “After 4 comes 3 when we count back.”", tier2="Step back along a number track.", watch="Writing 5. Response: “Going back, smaller numbers.”",
         tools=[{"k": "numbertrack", "from": 6, "to": 3, "hide": [3]}],
         support=dict(concrete=["Put 6 cubes in a tower.", "Take 1 off at a time: 5, 4, 3."], visual=["Point to 6, 5, 4 on a track.", "The next box back: 3."],
                      say="“6, 5, 4, 3. 1 less each time.”", tools=[{"k": "numbertrack", "from": 6, "to": 3, "hide": [3]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "star", "n": 7}, {"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "hundred", "window": [1, 30], "multiples": 5}, {"k": "numberline", "from": 1, "to": 30, "labels": "all"}],
        [{"k": "numbertrack", "from": 6, "to": 3, "hide": [3]}, {"k": "numberline", "from": 3, "to": 6, "labels": "all", "marks": [{"at": 3, "show": "?", "answer": 3}]}, {"k": "cube", "towers": [3, 4, 5, 6]}],
    ],
    "prereq": [
        [{"k": "compare", "a": 5, "b": 2}, {"k": "matchline", "a": 5, "b": 2, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [5, 2]}],
        [{"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 6}],
        [{"k": "compare", "a": 4, "b": 7}, {"k": "matchline", "a": 4, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [4, 7]}],
    ],
    "ido": [
        [{"k": "compare", "a": 2, "b": 3}, {"k": "matchline", "a": 2, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [2, 3]}],
        [{"k": "compare", "a": 4, "b": 4}, {"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [4, 4]}],
        [{"k": "compare", "a": 1, "b": 3}, {"k": "matchline", "a": 1, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [1, 3]}],
    ],
    "wedo": [
        [{"k": "compare", "a": 7, "b": 9}, {"k": "matchline", "a": 7, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [7, 9]}],
        [{"k": "compare", "a": 4, "b": 3}, {"k": "matchline", "a": 4, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [4, 3]}],
        [{"k": "compare", "a": 6, "b": 1}, {"k": "matchline", "a": 6, "b": 1, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [6, 1]}],
    ],
    "youdo": [
        [{"k": "compare", "a": 5, "b": 3}, {"k": "matchline", "a": 5, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [5, 3]}],
        [{"k": "compare", "a": 6, "b": 6}, {"k": "matchline", "a": 6, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [6, 6]}],
        [{"k": "compare", "a": 1, "b": 4}, {"k": "matchline", "a": 1, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [1, 4]}],
        [{"k": "compare", "a": 5, "b": 5}, {"k": "matchline", "a": 5, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [5, 5]}],
        [{"k": "compare", "a": 0, "b": 3}, {"k": "matchline", "a": 0, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [0, 3]}],
        [{"k": "compare", "a": 7, "b": 4}, {"k": "matchline", "a": 7, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [7, 4]}],
        [{"k": "numbertrack", "from": 0, "to": 10}, {"k": "numberline", "from": 0, "to": 10, "labels": "all"}, {"k": "numcards", "from": 0, "to": 10}],
        [{"k": "compare", "a": 2, "b": 2}, {"k": "matchline", "a": 2, "b": 2, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [2, 2]}],
    ],
    "exit": [
        [{"k": "compare", "a": 4, "b": 4}, {"k": "matchline", "a": 4, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [4, 4]}],
        [{"k": "compare", "a": 5, "b": 2}, {"k": "matchline", "a": 5, "b": 2, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [5, 2]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "objects", "kind": "star", "n": 7}),
        ({"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "numberline", "from": 1, "to": 30, "labels": "all"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 4, "to": 6}),
    ],
    "prereq": [
        ({"k": "cube", "n": 5}, {"k": "compare", "a": 5, "b": 2}),
        ({"k": "tenframe", "count": 6}, {"k": "counters", "n": 6}),
        ({"k": "cube", "towers": [4, 7]}, {"k": "numbertrack", "from": 4, "to": 7, "marker": 4}),
    ],
    "ido": [
        ({"k": "cube", "n": 2}, {"k": "compare", "a": 2, "b": 3}),
        ({"k": "cube", "n": 4}, {"k": "compare", "a": 4, "b": 4}),
        ({"k": "cube", "n": 1}, {"k": "compare", "a": 1, "b": 3}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 7}, {"k": "compare", "a": 7, "b": 9}),
        ({"k": "cube", "n": 4}, {"k": "compare", "a": 4, "b": 3}),
        ({"k": "cube", "towers": [2, 5, 2, 6, 1, 3]}, {"k": "compare", "a": 6, "b": 1}),
    ],
    "youdo": [
        ({"k": "cube", "n": 5}, {"k": "compare", "a": 5, "b": 3}),
        ({"k": "tenframe", "count": 6}, {"k": "compare", "a": 6, "b": 6}),
        ({"k": "cube", "n": 1}, {"k": "compare", "a": 1, "b": 4}),
        ({"k": "cube", "n": 5}, {"k": "compare", "a": 5, "b": 5}),
        ({"k": "cube", "n": 0}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 0}),
        ({"k": "cube", "n": 7}, {"k": "compare", "a": 7, "b": 4}),
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}),
        ({"k": "cube", "n": 2}, {"k": "compare", "a": 2, "b": 2}),
    ],
    "exit": [
        ({"k": "cube", "towers": [4, 4]}, {"k": "compare", "a": 4, "b": 4}),
        ({"k": "cube", "n": 5}, {"k": "compare", "a": 5, "b": 2}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'objects', 'kind': 'star', 'n': 7}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[15, 20, 25], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'hundred', 'window': [1, 30], 'multiples': 5}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'numbertrack', 'from': 6, 'to': 3, 'hide': [3]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the tower with more cubes.', at=1, correct_when='Points to the 1st tower (5 cubes)', tool={'k': 'compare', 'a': 5, 'b': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 7], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'compare', 'a': 4, 'b': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: 2 is less than 3.', tool={'k': 'compare', 'a': 2, 'b': 3}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='4 is ___ 4.', correct_when='Says it: 4 = 4 (4 is equal to 4)', tool={'k': 'compare', 'a': 4, 'b': 4}),
        dict(mode='build', prompt='Use cubes to show 1 is less than 3.', correct_when='Builds it: A tower of 1 and a tower of 3. 1 < 3', tool={'k': 'compare', 'a': 1, 'b': 3}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='7 is ___ 9.', correct_when='Says it: 7 < 9 (7 is less than 9)', tool={'k': 'compare', 'a': 7, 'b': 9}),
        dict(mode='build', prompt='Use cubes to show 4 is greater than 3.', correct_when='Builds it: 4 > 3', tool={'k': 'compare', 'a': 4, 'b': 3}),
        dict(mode='point', prompt='Point to the card that is true.', correct_when='Points to 6 > 1', tool={'k': 'compare', 'a': 6, 'b': 1}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='5 is ___ 3.', correct_when='Says it: 5 > 3 (5 is greater than 3)', tool={'k': 'compare', 'a': 5, 'b': 3}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='6 is ___ 6.', correct_when='Says it: 6 = 6 (6 is equal to 6)', tool={'k': 'compare', 'a': 6, 'b': 6}),
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: 1 is less than 4.', tool={'k': 'compare', 'a': 1, 'b': 4}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='It is ___.', correct_when='Says it: five = 5 · 8 > 2', tool={'k': 'compare', 'a': 5, 'b': 5}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='0 is ___ 3.', correct_when='Says it: 0 < 3 · 9 < 10 (0 is less than 3)', tool={'k': 'compare', 'a': 0, 'b': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 7 is greater than 4.', tool={'k': 'compare', 'a': 7, 'b': 4}),
        dict(mode='point', prompt='Point to all the numbers that make it true.', correct_when='Points to 7 and 9', tool={'k': 'numbertrack', 'from': 0, 'to': 10}),
        dict(mode='build', prompt='Use cubes to show 2 is equal to 2.', correct_when='Builds it: 2 = 2', tool={'k': 'compare', 'a': 2, 'b': 2}),
    ],
    "exit": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='4 is ___ 4.', correct_when='Says it: 4 = 4 · 3 < 7 (4 is equal to 4)', tool={'k': 'compare', 'a': 4, 'b': 4}),
        dict(mode='say', prompt='Say the answer.', frame='5 > ___', correct_when='Says it (or points while the adult says it): 5 > 2', tool={'k': 'compare', 'a': 5, 'b': 2}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
_BEST = lambda a, b: [CMP(a, b), {"k": "matchline", "a": a, "b": b, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [a, b]}]
# decision 7: a partly worked We Do 1 (the I Do 1 type): the towers are counted and the taller one is found; students circle the words
add_problem(L, "wedo", dict(prompt="Count. Circle the words.", svg=towers_sym(4, 2), work=fr("4 is taller. 4 is more.") + fr("4 is " + pick("less than", "greater than") + " 2."),
                            a="4 is greater than 2.", notes="Partly worked: the towers are counted and the taller one is found. Students circle greater than."),
            dict(intro="In this problem we finish the last step.", point="The 4 tower is taller, so 4 is more. 4 is greater than 2.",
                 steps=["Read the first line: 4 is taller. 4 is more.", "Say the sentence: “4 is greater than 2.”", "Students circle greater than."],
                 say="“The 4 tower is taller. Say the sentence. Circle the words.”", student="“4 is greater than 2.”",
                 ell="Frame: “4 is greater than 2.”", tier2="Build both towers with real cubes.", watch="Circling less than. Response: “Which tower is taller? Is it 4?”",
                 stuck="Reteach the prerequisite: which has more. Stand a tower of 4 and a tower of 2 side by side. Touch the taller one: more.", tools=[CMP(4, 2)]),
            _cmp(4, 2), best=_BEST(4, 2), tools=({"k": "cube", "n": 4}, CMP(4, 2)),
            nopencil=dict(mode='say', prompt='Say greater than or less than.', frame='4 is ___ 2.', correct_when='Says it: 4 is greater than 2', tool=CMP(4, 2)), at=0)
# decision 7: 3 ★ problems of one type in a row (count, write the sign): 5 and 3, 6 and 6, and a new 2 and 4. Circle the words follows.
add_problem(L, "youdo", dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=towers_sym(2, 4), work=SIGN(2, 4), a="2 &lt; 4"),
            dict(intro="In this problem we write a sign.", point="★ 4 is taller, so 2 is less than 4: 2 &lt; 4.", steps=["Count both.", "Say it.", "Write &lt;."],
                 tell="“Say it before you write.”", ell="Frame: “2 is less than 4.”", tier2="Cubes.", watch="Writing &gt;. Response: “Open to the greater number.”",
                 stuck="Reteach the prerequisite: which has more. Build towers of 2 and 4 and touch the taller one.", tools=[CMP(2, 4)]),
            _cmp(2, 4), best=_BEST(2, 4), tools=({"k": "cube", "n": 2}, CMP(2, 4)),
            nopencil=dict(mode='say', prompt='Say greater than, less than or equal to.', frame='2 is ___ 4.', correct_when='Says it: 2 < 4 (2 is less than 4)', tool=CMP(2, 4)), at=2)
_M = "Reteach the prerequisite: which has more. Stand 2 cube towers side by side and touch the taller one: more."
_O = "Reteach the prerequisite: the open side faces the greater number. Make the sign with 2 straws between 2 towers."
_E = "Reteach the prerequisite: equal means the same. Build 2 towers and match them cube to cube."
_C = "Reteach the prerequisite: count to 10 with 1 touch for each object. Touch each cube and say 1 number."
_T = "Reteach the prerequisite: numbers on a track. Find both numbers on a 0 to 10 track: the one further along is greater."
fill_teacher(L, {
    "prereq": [("“Which tower is taller? It has more cubes.”", _C), ("“Count the top row, then the bottom row.”", "Reteach the prerequisite: count to 10. Put a cube on each counter and count them."),
               ("“Which comes first when we count, 4 or 7?”", "Reteach the prerequisite: count to 10 on a track. Walk along it: 4 comes before 7.")],
    "ido": [(None, _M), ("“Are the towers the same? Say the sentence.”", _E), ("“Draw 1 cube. Then draw 3 cubes. Which is taller?”", _O)],
    "wedo": [(None, None), ("“Count each frame. Say the sentence. Then write the sign.”", _O), ("“Draw 4 cubes and 3 cubes. Say the sentence.”", _M),
             ("“Read each card. Is it true?”", _T)],
    "youdo": [(None, _O), (None, _E), (None, None), (None, _M), (None, "Reteach the prerequisite: number words to 10. Show five with 5 fingers."),
              (None, "Reteach the prerequisite: 0 means none. Show 0 cubes and 3 cubes."), (None, _O), (None, _T), (None, _E)],
    "exit": [("“Read it yourself. Say it, then write the sign.”", _O), ("“Read it yourself. Greater than: which sign?”", _O)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count. Write <, > or =." problems
