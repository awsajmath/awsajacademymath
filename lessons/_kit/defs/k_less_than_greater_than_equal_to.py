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
        dict(stars=2, prompt="Tiny says: “7 &gt; 4.” Circle True or False.", svg=towers_sym(7, 4), work=TF, a="True. 7 is greater than 4."),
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
