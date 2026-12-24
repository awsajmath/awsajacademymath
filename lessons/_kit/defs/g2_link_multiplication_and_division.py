"""Grade 2 · Link multiplication and division (G2 W32).
Sources: WRM Year 3 Spring Block 1 (Multiplication and division B) Step 6 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). One array shows a fact family (3 × 4, 4 × 3, 12 ÷ 3, 12 ÷ 4);
swap the ones counters for tens counters to get the related tens facts (3 × 40 = 120, 120 ÷ 3 = 40). Only ONE number
becomes 10 times bigger. Simplified for Grade 2 (SPED / ELL). Test formats practised: 4-option multiple choice,
"circle all that are true", True / False, missing numbers, "Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, arr, pvc,
                        ARR_T, MC_T, PV_T, EQG_T, BAR_T, coins_svg, BOX)

TENS = lambda rows, k: pvc([(k, 0)] * rows, n=2, sign="", cw=150, r=13)
SP = "&nbsp;&nbsp;&nbsp;"
F4 = lambda a, b: fr(SP.join((f"{a} × {b} = {{B}}", f"{b} × {a} = {{B}}", f"{a * b} ÷ {a} = {{B}}", f"{a * b} ÷ {b} = {{B}}")))

WARM4 = [
    calc("8 × 2 =", "16", "Multiply by 2", "fluency"),
    Wm(wq("Share 10 into 2 equal groups.", None, "10 ÷ 2 = {B}"), "5", "10 ÷ 2 = ___", "Divide", "last week"),
    Wm(wq("Find the total.", coins_svg([50, 25, 10], grade="Grade 2"), "{B} dh"), "85 dh", "Find the total: 50 dh, 25 dh, 10 dh.", "Money", "last term"),
    calc("36 + 23 =", "59", "Add 2-digit numbers", "last month"),
]

L = dict(
    id="G2_Link_multiplication_and_division", warm_h=30, check_h=46,
    tools=["array", "pvchart", "multchart", "equalgroups"],
    grade="Grade 2",
    title="Link multiplication and division",
    ican="I can use a fact I know to find related multiplication and division facts.",
    ccss="3.OA.B.6, 3.OA.C.7",
    wrm="WRM Year 3 · Spring Block 1 · Step 6",
    prereq=[
        dict(q=wq("Count. 2 rows of 5.", arr(2, 5), "2 × 5 = {B}"), a="10", slide="2 rows of 5: 2 × 5 = ___"),
        calc("3 × 4 =", "12", "Multiply", "check"),
        calc("12 ÷ 3 =", "4", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("array", "equal rows and columns"), ("related fact", "a fact I get from a fact I know"),
               ("inverse", "÷ undoes ×: 3 × 4 = 12, so 12 ÷ 4 = 3")],
        svg=arr(3, 4),
        rule="1 array gives 4 facts. Tens counters give the tens facts: only 1 number is 10 times bigger.",
        stem="___ × ___ = ___, so ___ ÷ ___ = ___.",
    ),
    ido=[
        dict(prompt="Write 4 facts for the array.", svg=arr(3, 4, r=34, gap=18), work=F4(3, 4),
             a="12; 12; 4; 3", notes="3 rows of 4 is 12. Turn it: 4 columns of 3 is 12. Share 12 into 3 rows: 4 each. Into 4 columns: 3 each."),
        dict(prompt="The counters are tens. Write the facts.", svg=TENS(3, 4), work=frs("3 × 40 = {B}", "120 ÷ 3 = {B}"),
             a="120; 40", notes="Same array, but each counter is 10. 3 × 4 tens = 12 tens = 120. 12 tens ÷ 3 = 4 tens = 40."),
    ],
    wedo=[
        dict(prompt="Write 4 facts for the array.", svg=arr(2, 6, r=26, gap=14), work=F4(2, 6),
             a="12; 12; 6; 2"),
        dict(prompt="Use 6 ÷ 3 = 2.", wide=True, work=frs("6 tens ÷ 3 = {B} tens", "60 ÷ 3 = {B}"), a="2; 20"),
        dict(prompt="Amal says: “240 ÷ 80 = 30.” Circle True or False.", work=TF + frs("24 ÷ 8 = {B}", "So 240 ÷ 80 = {B}"), a="False. 24 ÷ 8 = 3, so 240 ÷ 80 = 3."),
    ],
    youdo=[
        dict(stars=1, prompt="Write 4 facts for the array.", svg=arr(5, 4, r=30, gap=14), work=F4(5, 4),
             a="20; 20; 4; 5"),
        dict(stars=1, prompt="Use 5 × 4 = 20.", work=frs("5 × 40 = {B}", "50 × 4 = {B}"), a="200; 200"),
        dict(stars=1, prompt="Use 9 ÷ 3 = 3.", work=fr("90 ÷ 3 = {B}"), a="30"),
        dict(stars=2, prompt="Write the missing numbers.", work=frs("{B} × 4 = 80", "60 ÷ {B} = 20"), a="20; 3"),
        dict(stars=2, prompt="80 ÷ 4 = ? Circle the answer.", work=mc(["2", "20", "200", "320"]), a="b) 20"),
        dict(stars=2, prompt="3 × 6 = 18. Circle all that are true.", work=mc(["30 × 6 = 180", "3 × 60 = 180", "30 × 60 = 180", "6 × 30 = 180"]),
             a="a), b) and d). 30 × 60 is 1,800."),
        dict(stars=3, prompt="150 pencils go into 5 boxes. Each box has the same. How many pencils are in 1 box?",
             work=frs("15 ÷ 5 = {B}", "150 ÷ 5 = {B}"), a="3; 30 pencils", multistep=True),
        dict(stars=3, prompt="Amir says: “4 × 3 = 12, so 40 × 30 = 120.” Explain why Amir is wrong.",
             work=frs("40 × 3 = {B}", "40 × 30 = {B}"), a="120; 1,200. Only 1 number may be 10 times bigger.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use 8 ÷ 2 = 4.", work=frs("80 ÷ 2 = {B}", "80 ÷ 4 = {B}"), a="40; 20"),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("240 ÷ 80 = 30"), a="False. 240 ÷ 80 = 3."),
    ],
)
L["student_intro"] = "In this lesson we will use 1 fact to find more facts. We use arrays and tens."
finish_warm(L, WARM4, "Count in 2s for box 1, give 10 counters for box 2, coins for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 6 · Link multiplication and division"
L["guide"] = guide(
    one="One known fact gives a family of facts: an array shows 4 facts, and tens counters give the tens facts: “6 ones ÷ 3 = 2 ones, so 6 tens ÷ 3 = 2 tens: 60 ÷ 3 = 20.”",
    dnm="use the fact you know, do not work it out again. Only ONE number becomes 10 times bigger (30 × 6, not 30 × 60).",
    model="The same array with ones counters, then with tens counters (a tens and ones chart).",
    avoid="“Add a zero” (say “tens”); scaling both numbers (30 × 60 = 180); long division.",
    strands=["multiply (fluency)", "divide (last week)", "money (last term)", "add 2-digit numbers (last month)"],
    checks=["2 rows of 5: 2 × 5 = 10.", "3 × 4 = 12.", "12 ÷ 3 = 4."],
    gate="if a student does not see × and ÷ in one array, run the instructional assistant pre-teach first: build 3 rows of 4 and write 4 facts.",
    vocab=[("array", "equal rows and columns"), ("related fact", "a fact I get from a fact I know"), ("inverse", "÷ undoes ×")],
    words=["“What 4 facts does this array show?”", "“What if the counters were tens?”", "“Which number is 10 times bigger: one, or both?”"],
    routine="Say the fact you know, change ones to tens, say the new fact, check only 1 number changed.",
    route=["Array 3 rows of 4: 4 facts.", "Same array, tens counters: 3 × 40 = 120, 120 ÷ 3 = 40.",
           "8 ÷ 2 = 4, so 8 tens ÷ 2 = 4 tens = 40.", "Which are true? Only 1 number is 10 times bigger."],
    ido_watch=["<b>Writes 12 ÷ 3 = 12:</b> “Share 12 into 3 rows. How many in each row?”", "<b>Writes 12 for 3 × 40:</b> “12 what? 12 tens.”"],
    talk="Partner A says the fact: “3 × 4 = 12.” Partner B says the tens fact: “3 × 40 = 120.” Swap.",
    wedo_watch=["<b>Circles 30 × 60 = 180:</b> “Both numbers are 10 times bigger. Is it 10 times or 100 times?”",
                "<b>Agrees with Amal:</b> “24 tens ÷ 8 tens. How many 8 tens in 24 tens?”"],
    stuck="Go back to the array with ones counters. Then put tens counters on top of each one.",
    indep="Check every student's first ★ problem within 2 minutes. Arrays and tens counters on the tables.",
    skip="Protect: the 4 array facts and the tens facts (★). Leave the Explain problem until the tens facts are secure.",
    exits=["40 and 20. Shows: uses 8 ÷ 2 = 4 for the tens facts.", "False: 240 ÷ 80 = 3. Shows: only 1 number is 10 times bigger."],
    show="Write 150 ÷ 5. “What fact helps?” (15 ÷ 5 = 3, so 15 tens ÷ 5 = 3 tens = 30.)",
    stems="“___ × ___ = ___, so ___ ÷ ___ = ___.” “___ ones ÷ ___ = ___ ones, so ___ tens ÷ ___ = ___ tens.”",
    support="Counters, tens counters (or base 10 rods), an array mat, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: array, related fact, inverse.",
                      point="An array shows × and ÷ at the same time: 3 rows of 4 is 12, and 12 shared into 3 rows is 4. That is why the facts are related.",
                      ell="Point to a row, then a column. Students echo “3 rows of 4”.",
                      student="“3 × 4 = 12, so 12 ÷ 3 = 4.” Rehearse: choral, partner, on your own.",
                      tier2="Build the array with real counters. Cover it with a hand to share.",
                      watch="Students who think the division is a new fact. Response: “Look: it is the same array.”")

attach(L, {
    "prereq": [
        N("In this problem we read an array.", "2 rows of 5 is 2 × 5 = 10.", ["Count the rows: 2.", "Count in each row: 5.", "2 × 5 = 10."],
          "Frame: “___ rows of ___.”", "Point and count each row.", "Writing 2 + 5. Response: “2 rows of 5: multiply.”", tools=[ARR_T(2, 5)]),
        N("In this problem we recall a fact.", "3 × 4 = 12.", ["Count in 4s: 4, 8, 12."], "Frame: “3 × 4 = ___.”", "Use the multiplication chart.",
          "Writing 7. Response: “× means groups of.”", tools=[MC_T(3)]),
        N("In this problem we divide.", "12 ÷ 3 = 4 because 3 × 4 = 12.", ["Think: 3 × ? = 12.", "Write 4."], "Frame: “12 ÷ 3 = ___.”",
          "Share 12 counters into 3 groups.", "Writing 9. Response: “Share, do not subtract.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach.",
          tools=[EQG_T(3, 4)]),
    ],
    "ido": [
        N("In this problem we write 4 facts for 1 array.", "3 rows of 4 and 4 columns of 3 are the same 12 counters, so 1 array gives 2 × facts and 2 ÷ facts.",
          ["Count the rows: 3 × 4 = 12.", "Count the columns: 4 × 3 = 12.", "Share into rows: 12 ÷ 3 = 4.", "Share into columns: 12 ÷ 4 = 3."],
          "Point to the rows, then the columns. Frame: “3 rows of 4 is 12.”", "Real counters; cover the columns with paper.",
          "Writing 12 ÷ 3 = 12. Response: “How many in each row?”", say="“What 4 facts does this array show?”", tools=[ARR_T(3, 4)]),
        N("In this problem the counters are tens.", "Each counter is 10, so 3 × 4 tens = 12 tens = 120. 12 tens ÷ 3 = 4 tens = 40.",
          ["Same array: 3 rows of 4.", "Each counter is 10.", "3 × 40 = 120.", "120 ÷ 3 = 40."],
          "Frame: “3 × 4 tens = 12 tens.”", "Put a tens rod on each counter.", "Writing 12. Response: “12 tens. What is 12 tens?”",
          say="“What if the counters were tens?”", tools=[PV_T(120, ["H", "T", "O"]), ARR_T(3, 4)]),
    ],
    "wedo": [
        N("In this problem we write 4 facts.", "2 rows of 6 = 12; 6 columns of 2 = 12; 12 ÷ 2 = 6; 12 ÷ 6 = 2.", ["Rows: 2 × 6.", "Columns: 6 × 2.", "Share: 12 ÷ 2, 12 ÷ 6."],
          "Partners say the 4 facts in turn.", "Real counters.", "Mixing up 12 ÷ 2 and 12 ÷ 6. Response: “How many groups? How many in each?”", tools=[ARR_T(2, 6)]),
        N("In this problem we use 6 ÷ 3 = 2.", "6 tens ÷ 3 = 2 tens = 20.", ["Say the fact.", "Say it in tens.", "2 tens = 20."], "Frame: “6 tens ÷ 3 = ___ tens.”",
          "6 tens rods into 3 groups.", "Writing 2. Response: “2 tens is 20.”", tools=[EQG_T(3, 20)]),
        N("In this problem we check Amal.", "24 tens ÷ 8 tens = 3, the same as 24 ÷ 8 = 3. Both numbers are tens, so the answer is 3, not 30.",
          ["24 ÷ 8 = 3.", "240 is 24 tens. 80 is 8 tens.", "How many 8 tens in 24 tens? 3.", "Circle False."],
          "Frame: “I disagree because ___.”", "Count in 80s: 80, 160, 240.", "Circling True. Response: “3 × 80 = 240. Check it.”", tools=[MC_T(8)]),
    ],
    "youdo": [
        N("In this problem we write 4 facts.", "5 rows of 4 = 20.", ["Rows: 5 × 4.", "Columns: 4 × 5.", "Share: 20 ÷ 5, 20 ÷ 4."],
          "Frame: “5 rows of 4 is ___.”", "Real counters.", "Writing 20 ÷ 5 = 20. Response: “How many in each row?”", tell="“Count the rows first.”", tools=[ARR_T(5, 4)]),
        N("In this problem we use 5 × 4 = 20.", "5 × 4 tens = 20 tens = 200. 5 tens × 4 = 20 tens = 200.", ["5 × 4 = 20.", "20 tens = 200."],
          "Frame: “5 × 4 tens = ___ tens.”", "Tens rods.", "Writing 20. Response: “20 tens.”", tell="“Say it in tens.”", tools=[PV_T(200, ["H", "T", "O"])]),
        N("In this problem we use 9 ÷ 3 = 3.", "9 tens ÷ 3 = 3 tens = 30.", ["9 ÷ 3 = 3.", "3 tens = 30."], "Frame: “9 tens ÷ 3 = ___ tens.”",
          "9 tens rods in 3 groups.", "Writing 3. Response: “3 tens.”", tell="“Use the fact.”", tools=[EQG_T(3, 30)]),
        N("In this problem we find missing numbers.", "2 tens × 4 = 8 tens, so 20 × 4 = 80. 6 tens ÷ 3 = 2 tens, so 60 ÷ 3 = 20.",
          ["Think: ? × 4 = 8, so ? tens × 4 = 8 tens.", "Think: 6 ÷ ? = 2."], "Frame: “___ × 4 = 80.”", "Use the multiplication chart.",
          "Writing 2 for the first. Response: “2 or 2 tens?”", tell="“Check: put your number in. Is it true?”", tools=[MC_T(4)]),
        N("In this problem we choose the answer.", "8 ÷ 4 = 2, so 8 tens ÷ 4 = 2 tens = 20.", ["8 ÷ 4 = 2.", "2 tens = 20.", "Circle b)."],
          "Frame: “80 ÷ 4 = ___.”", "8 tens rods in 4 groups.", "Circling 320 (multiplies). Response: “÷ means share.”", tell="“Is it × or ÷?”",
          tools=[EQG_T(4, 20)]),
        N("In this problem we circle all the true facts.", "30 × 6, 3 × 60 and 6 × 30 have 1 number 10 times bigger: 180. 30 × 60 has 2: 1,800.",
          ["Check each one.", "Which number is 10 times bigger?", "Circle a), b) and d)."], "Frame: “Only 1 number is 10 times bigger.”",
          "Underline the number with a 0.", "Circling 30 × 60. Response: “Both numbers changed.”", tell="“Check every one.”", tools=[MC_T(6)]),
        N("In this problem we share pencils.", "150 is 15 tens. 15 ÷ 5 = 3, so 15 tens ÷ 5 = 3 tens = 30.", ["15 ÷ 5 = 3.", "15 tens ÷ 5 = 3 tens.", "30 pencils."],
          "Pre-teach “each box has the same”. Frame: “There are ___ pencils in 1 box.”", "A bar model with 5 equal parts.",
          "Writing 3. Response: “3 pencils or 3 tens?”", tell="“Share means ÷.”", reveals="Uses a fact in a story. Skip if overloaded.",
          tools=[BAR_T(150, 5, 30)]),
        N("In this problem we explain Amir's mistake.", "40 × 30 makes BOTH numbers 10 times bigger: 4 × 3 = 12, 40 × 3 = 120, 40 × 30 = 1,200.",
          ["40 × 3 = 120.", "Only 1 number is 10 times bigger.", "40 × 30 is 1,200."], "Frame: “Only 1 number is 10 times bigger.”",
          "Tens rods: 4 tens × 3.", "Agreeing with Amir. Response: “How many numbers got a 0?”", tell="“Look at both numbers.”",
          reveals="Sees only 1 number scales. Skip if overloaded.", tools=[MC_T(4)]),
    ],
    "exit": [
        N("In this problem we use 8 ÷ 2 = 4.", "8 tens ÷ 2 = 4 tens = 40; 8 tens ÷ 4 = 2 tens = 20.", ["Say it in tens."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 4 and 2. Note it.", reveals="Derives tens facts."),
        N("In this problem we check a fact.", "24 tens ÷ 8 tens = 3. False.", ["Check with 3 × 80."], "Read the question aloud.", "Read aloud.",
          "Circling True. Note it.", reveals="Only 1 number scales."),
    ],
})

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _ar(r, c):
    """support card: 4 facts from an r by c array"""
    return _S([f"Build {r} rows of {c} counters.", f"Count the rows: {r} × {c} = {r * c}. Turn the mat: {c} × {r}.",
               f"Cover all but 1 row: {r * c} ÷ {r} = {c}. Cover all but 1 column: {r * c} ÷ {c} = {r}."],
              [f"Draw {r} rows of {c} dots.", "Ring the rows, then the columns. Write a fact for each."],
              f"“One array, {r * c} counters. Rows and columns give 2 × facts and 2 ÷ facts.”", ARR_T(r, c), {"k": "equalgroups", "groups": r, "each": c, "total": r * c})


def _tn(fact, tens, n_t, g, ans):
    """support card: a tens fact from a known fact (n_t tens shared or grouped)"""
    return _S([f"Say the fact: {fact}.", f"Swap each cube for a ten rod: {tens}.", "Count the rods in 10s to read the answer."],
              [f"Draw {n_t} sticks (tens).", f"Ring them in groups of the fact. Count in 10s: {ans}."],
              "“Same fact, but each counter is worth 10. Only 1 number is 10 times bigger.”",
              {"k": "equalgroups", "groups": g, "each": ans // g if "÷" not in tens else ans, "total": ans * g if "÷" in tens else ans}, {"k": "pvchart", "digits": ans})


_sup(L, {
    "prereq": [_ar(2, 5), _ar(3, 4), _ar(3, 4)],
    "ido": [_ar(3, 4), _S(["Build 3 rows of 4 counters. Put a ten rod on each counter.", "Count the rods in 10s: 120.", "Share the 12 rods into 3 rows: 4 rods = 40 each."],
                         ["Draw the array with “10” in each circle.", "Count the row in 10s: 10, 20, 30, 40."], "“3 × 4 tens = 12 tens = 120.”",
                         ARR_T(3, 4), {"k": "pvchart", "digits": 120})],
    "wedo": [_ar(2, 6), _tn("6 ÷ 3 = 2", "6 tens ÷ 3", 6, 3, 20),
             _S(["Make 24 rods (240). Make groups of 8 rods (80).", "Count the groups: 3."], ["Count in 80s on a number line: 80, 160, 240.", "3 jumps."],
                "“24 tens ÷ 8 tens is 3 groups, so the answer is 3, not 30.”", {"k": "numberline", "from": 0, "to": 240, "step": 80, "labels": "all", "jumps": [[0, 80, "80"], [80, 160, "80"], [160, 240, "80"]]})],
    "youdo": [_ar(5, 4), _S(["Build 5 rows of 4. Put a ten rod on each.", "Count the rods: 20 tens = 200."], ["Draw 5 groups of 40.", "Count in 40s: 40, 80, 120, 160, 200."],
                            "“5 × 4 tens is 20 tens: 200.”", {"k": "equalgroups", "groups": 5, "each": 40, "total": 200}, {"k": "pvchart", "digits": 200}),
              _tn("9 ÷ 3 = 3", "9 tens ÷ 3", 9, 3, 30),
              _S(["? × 4 = 80: share 8 rods into 4 groups: 2 rods = 20.", "60 ÷ ? = 20: make groups of 2 rods from 6 rods: 3 groups."], ["Draw 8 sticks in 4 groups.", "Draw 6 sticks in groups of 2."],
                 "“Use the fact: 2 × 4 = 8, so 20 × 4 = 80.”", {"k": "equalgroups", "groups": 4, "each": "?", "total": 80, "answer": 20}, {"k": "equalgroups", "groups": "?", "each": 20, "total": 60, "answer": 3}),
              _tn("8 ÷ 4 = 2", "8 tens ÷ 4", 8, 4, 20),
              _S(["Build 3 × 6 with counters: 18.", "Put a ten rod on each counter of one number only: 180.", "Put rods on both? That is 100 times: 1,800."],
                 ["Draw 3 rows of 6 tens.", "Count in 10s."], "“Only 1 number 10 times bigger gives 180.”", ARR_T(3, 6), {"k": "multchart", "hit": [3, 6]}),
              _S(["Make 150 with 15 ten rods.", "Share the rods into 5 boxes, 1 at a time.", "Count 1 box: 3 rods = 30."], ["Draw a bar of 150 in 5 equal parts.", "Write 30 in each part."],
                 "“15 tens ÷ 5 = 3 tens. 30 pencils.”", BAR_T(150, 5, 30)),
              _S(["Build 4 rows of 3 tens: 120.", "Now make 30 rows? Too many: 40 × 30 is 1,200."], ["Draw 40 × 3 as 4 groups of 30.", "Count in 30s: 30, 60, 90, 120."],
                 "“When both numbers are 10 times bigger, the answer is 100 times bigger.”", {"k": "equalgroups", "groups": 4, "each": 30, "total": 120}, MC_T(4))],
    "exit": [_tn("8 ÷ 2 = 4", "8 tens ÷ 2", 8, 2, 40),
             _S(["Make 24 rods. Make groups of 8 rods.", "Count the groups: 3."], ["Count in 80s: 80, 160, 240."], "“3 groups of 80 make 240, so 240 ÷ 80 = 3.”",
                {"k": "numberline", "from": 0, "to": 240, "step": 80, "labels": "all"})],
})

L["warm4_guides"] = [
    gd(intro="We multiply by 2.", steps=["8 × 2 is 8 groups of 2.", "Count in 2s 8 times: 2, 4 ... 16.", "Write 16."],
       point="× 2 is double: 8 and 8 more is 16.", ell="Frame: “Double 8 is ___.”", tier2="Count pairs of cubes.",
       watch="Writing 10 (added). Response: “× means groups.”", tools=[{"k": "array", "rows": 2, "cols": 8, "showTotal": True}],
       support=_S(["Make 8 pairs of cubes.", "Count in 2s."], ["Draw 2 rows of 8 dots.", "Count them all."], "“8 groups of 2 is 16.”", {"k": "equalgroups", "groups": 8, "each": 2, "total": 16})),
    gd(intro="We share 10 into 2 equal groups.", steps=["Take 10 counters.", "Share 1 at a time into 2 groups.", "Count 1 group: 5."],
       point="Sharing equally makes groups of the same size; half of 10 is 5.", ell="Frame: “10 shared into 2 groups is ___ each.”", tier2="Share real counters into 2 cups.",
       watch="Writing 8 (subtracted). Response: “÷ means share.”", tools=[{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}],
       support=_S(["Share 10 counters into 2 cups.", "Count 1 cup."], ["Draw 2 circles. Draw 10 dots, 1 in each circle in turn."], "“2 equal groups of 5.”", {"k": "counters", "n": 10, "rows": 5})),
    gd(intro="We count coins.", steps=["Start with 50.", "Count on 25: 75.", "Count on 10: 85."],
       point="We add the value of each coin, biggest first.", ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin and say the total so far.",
       watch="Writing 3 (counted coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [50, 25, 10]}],
       support=_S(["Lay out 50 dh, 25 dh and 10 dh coins.", "Count on from 50: 75, 85."], ["Draw a number line. Jump +25 and +10 from 50."], "“We count the value, not the coins.”",
                  {"k": "numberline", "from": 50, "to": 90, "step": 5, "labels": "all", "jumps": [[50, 75, "+25"], [75, 85, "+10"]]})),
    gd(intro="We add 36 and 23.", steps=["Ones: 6 + 3 = 9.", "Tens: 3 + 2 = 5.", "Write 59."],
       point="We add ones to ones and tens to tens because they are different sizes.", ell="Frame: “36 and 23 is ___.”", tier2="Build both with rods and cubes.",
       watch="Writing 5 9 in the wrong order. Response: “Tens on the left.”", tools=[{"k": "column", "op": "+", "a": 36, "b": 23}],
       support=_S(["Build 36 and 23 with rods and cubes.", "Push the cubes together, then the rods."], ["Draw sticks and dots for both.", "Count the sticks, then the dots."],
                  "“5 tens and 9 ones is 59.”", {"k": "bundles", "tens": 5, "ones": 9})),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Division as an unknown-factor problem is Grade 3 (3.OA.B.6)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 × 2 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'array', 'rows': 2, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 ÷ 2 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['75 dh', '85 dh', '95 dh'], answer='85 dh', correct_when='Points to or taps 85 dh: 85 dh', tool={'k': 'coins', 'coins': [50, 25, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 + 23 with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 59'),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'array', 'rows': 2, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'multchart', 'col': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 3 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12; 12; 4; 3', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 40 with your number cards.', choices=[110, 120, 130], answer=120, correct_when='Shows 120 (number cards, arrow cards or base ten): 120; 40', tool={'k': 'pvchart', 'digits': 120, 'cols': ['H', 'T', 'O']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12; 12; 6; 2', tool={'k': 'array', 'rows': 2, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 ÷ 3 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 2; 20', tool={'k': 'equalgroups', 'groups': 3, 'each': 20, 'total': 60}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 24 ÷ 8 = 3, so 240 ÷ 80 = 3.', tool={'k': 'multchart', 'col': 8}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20; 20; 4; 5', tool={'k': 'array', 'rows': 5, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 × 4 with your number cards.', choices=[100, 200, 300], answer=200, correct_when='Shows 200 (number cards, arrow cards or base ten): 200; 200', tool={'k': 'pvchart', 'digits': 200, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 90 ÷ 3 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 3, 'each': 30, 'total': 90}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 and ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 20; 3', tool={'k': 'multchart', 'col': 4}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[2, 20, 200, 320], answer=20, correct_when='Points to or taps 20: b) 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 20, 'total': 80}),
        dict(mode='tap', card='word', prompt='Point to all that are true.', choices=['30 × 6 = 180', '3 × 60 = 180', '30 × 60 = 180', '6 × 30 = 180'], answers=['30 × 6 = 180', '3 × 60 = 180', '6 × 30 = 180'], correct_when='Points to a), b) and d). 30 × 60 is 1,800.', tool={'k': 'multchart', 'col': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 ÷ 5 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3; 30 pencils', tool={'k': 'barmodel', 'mode': 'share', 'total': 150, 'groups': 5, 'each': 30}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 120; 1,200. Only 1 number may be 10 times bigger.', tool={'k': 'multchart', 'col': 4}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 80 ÷ 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 40; 20', tool={'k': 'equalgroups', 'groups': 2, 'each': 40, 'total': 80}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 240 ÷ 80 = 3.', tool={'k': 'numberline', 'from': 0, 'to': 240, 'step': 80, 'labels': 'all'}),
    ],
})

# ---- exit ticket 1 checks what the lesson teaches (23 Dec, Intervention audit) ----
L["exit"][1] = dict(wide=True, prompt="Circle True or False.", work='<p class="frame">120 ÷ 4 = 3&nbsp;&nbsp; <span class="pick">True</span> <span class="pick">False</span></p>',
                    a="False. 120 ÷ 4 = 30.", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;equalgroups&quot;, &quot;groups&quot;: 4, &quot;each&quot;: 30, &quot;total&quot;: 120}]"></div><h4>Introduce</h4><p>In this problem we check a fact.</p><h4>Teaching point</h4><p>12 tens ÷ 4 = 3 tens = 30. False.</p><h4>How to do it</h4><ol><li>Use 12 ÷ 4 = 3.</li><li>120 is 12 tens, so the answer is 3 tens.</li></ol><h4>ELL access</h4><p>Read the question aloud.</p><h4>Tier 2-3 access</h4><p>Read aloud.</p><h4>Watch for</h4><p>Circling True. Note it.</p><h4>This shows</h4><p>12 ÷ 4 = 3, so 120 ÷ 4 = 30: 10 times bigger.</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="[{&quot;k&quot;: &quot;equalgroups&quot;, &quot;groups&quot;: 4, &quot;each&quot;: 30, &quot;total&quot;: 120}]"></div><h5>Concrete (hands-on)</h5><ol><li>Make 120 with 12 ten rods.</li><li>Share the rods into 4 equal groups.</li><li>Count 1 group in 10s: 30.</li></ol><h5>Visual</h5><ol><li>Draw 12 sticks for 12 tens.</li><li>Circle them in 4 equal groups.</li><li>Count 1 group in 10s: 30.</li></ol><h5>Teacher words</h5><p>“Same fact, but each rod is worth 10. 3 tens is 30, not 3.”</p></details><div class="gnopencil" data-np="{&quot;mode&quot;: &quot;hold_up&quot;, &quot;card&quot;: &quot;word&quot;, &quot;prompt&quot;: &quot;Show true or false.&quot;, &quot;choices&quot;: [&quot;true&quot;, &quot;false&quot;], &quot;answer&quot;: &quot;false&quot;, &quot;correct_when&quot;: &quot;Shows false: False. 120 \\u00f7 4 = 30.&quot;, &quot;tool&quot;: {&quot;k&quot;: &quot;equalgroups&quot;, &quot;groups&quot;: 4, &quot;each&quot;: 30, &quot;total&quot;: 120}, &quot;pics&quot;: {&quot;true&quot;: &quot;<svg viewBox=\\&quot;0 0 100 100\\&quot; xmlns=\\&quot;http://www.w3.org/2000/svg\\&quot;><path d=\\&quot;M18 52 L42 76 L84 26\\&quot; fill=\\&quot;none\\&quot; stroke=\\&quot;#111\\&quot; stroke-width=\\&quot;12\\&quot; stroke-linecap=\\&quot;round\\&quot; stroke-linejoin=\\&quot;round\\&quot;/></svg>&quot;, &quot;false&quot;: &quot;<svg viewBox=\\&quot;0 0 100 100\\&quot; xmlns=\\&quot;http://www.w3.org/2000/svg\\&quot;><path d=\\&quot;M24 24 L76 76 M76 24 L24 76\\&quot; fill=\\&quot;none\\&quot; stroke=\\&quot;#111\\&quot; stroke-width=\\&quot;12\\&quot; stroke-linecap=\\&quot;round\\&quot;/></svg>&quot;}, &quot;key&quot;: &quot;exit-1&quot;}"></div>')
L["guide"]["Exit"] = L["guide"]["Exit"].replace("False: 240 ÷ 80 = 3. Shows: only 1 number is 10 times bigger.", "False: 120 ÷ 4 = 30. Shows: uses 12 ÷ 4 = 3 for the tens fact.")
