"""Kindergarten · Compare numbers with the same number of tens (K W35).
Sources: WRM Y1 Summer Block 4 (Place value within 100) Step 6 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Build both numbers in base 10 side by side; check the tens are
the same; then the ones decide: more ones = the greater number. Say the sentence first, then write &lt;, &gt; or =
(the open side faces the greater number). Equal tens and equal ones: equal numbers. Pictures are our own: base 10 in
2 frames, straw bundles of 10 and loose straws. Test formats practised: circle 1 of 3, circle all that apply, True /
False, "6 tens 4 ones" form. K rules: at most 2 frame lines a problem, 4-page sheet. Year build yb68."""
from defs._yb68_k import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, trk,
                          pair, bpair, b10, sign, group, CMP, BU, PV, HS)

WARM4 = [
    Wm(wq("Count the stars.", nc(group("star", 8, s=46, per=4)), "{B}"), "8", "Count the stars.", "Counting", "fluency"),
    Wm(wq("What is 1 more than 46?", trk([45, 46, None], cell=78, h=66, fs=34)), "47", "What is 1 more than 46?", "1 more", "last week"),
    Wm(wq("Count the tens and ones. Circle the number.", b10(34, s=16)) + mc([34, 43, 7]), "a) 34", "Count the tens and ones. Is it 34, 43 or 7?",
       "Place value", "last week"),
    calc("5 + 4 =", "9", "Addition", "last term"),
]

L = dict(
    id="K_Compare_numbers_with_the_same_number_of_tens", warm_h=30, check_h=48,
    tools=["compare", "bundles", "pvchart", "hundred"],
    grade="Kindergarten",
    title="Compare numbers with the same number of tens",
    ican="I can compare 2 numbers with the same tens. I look at the ones.",
    ccss="1.NBT.B.2, 1.NBT.B.3",
    wrm="WRM Year 1 · Summer Block 4 · Step 6",
    prereq=[
        dict(q=wq("Count the tens and ones.", b10(68, s=18)) + fr("{B}"), a="68", slide="Count the tens and ones. What is the number?"),
        dict(q=wq("Circle the greater number.") + choices([3, 6]), a="6", slide="Which is greater, 3 or 6?"),
        dict(q=wq("Write &lt;, &gt; or =.") + sign(2, 7), a="2 &lt; 7", slide="2 ___ 7"),
    ],
    intro=dict(
        vocab=[("greater than", "more: &gt;"), ("less than", "fewer: &lt;"), ("ones", "the single cubes")],
        svg=pair(52, 55, labels=True, mid="&lt;"),
        rule="The tens are the same: 5 tens and 5 tens. So we compare the ones. 2 ones is less than 5 ones, so 52 &lt; 55.",
        stem="The tens are the same. ___ is less than ___.",
    ),
    ido=[
        dict(prompt="Compare. Write the greater number.", wide=True, svg=pair(52, 55, labels=True), work=fr("{B} is greater than {B}."),
             a="55 is greater than 52.",
             notes="Both have 5 tens. Cover the tens. 55 has 5 ones, 52 has 2 ones. 55 is greater."),
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=bpair(68, 66), work=sign(68, 66), a="68 &gt; 66",
             notes="6 bundles and 6 bundles: same tens. 8 loose straws and 6 loose straws. 68 is greater: 68 &gt; 66."),
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=pair(55, 55), work=sign(55, 55), a="55 = 55",
             notes="Same tens, same ones. They are equal: 55 = 55."),
    ],
    wedo=[
        dict(prompt="Count. Write &lt;, &gt; or =.", svg=pair(43, 47, labels=True), work=sign(43, 47), a="43 &lt; 47"),
        dict(prompt="Write &lt;, &gt; or =.", work=sign(26, 29) + sign(93, 92), a="26 &lt; 29 · 93 &gt; 92"),
        dict(prompt="Amna says: “The tens are the same. I compare the ones.” Circle True or False.", svg=pair(34, 36, labels=True),
             work=TF, a="True. 34 and 36 both have 3 tens. 4 ones &lt; 6 ones."),
        dict(prompt="Circle the number that is less.", work=mc([74, 79, 77]), a="a) 74"),
    ],
    youdo=[
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=pair(32, 35, labels=True), work=sign(32, 35), a="32 &lt; 35"),
        dict(stars=1, prompt="Count. Write &lt;, &gt; or =.", svg=bpair(46, 43), work=sign(46, 43), a="46 &gt; 43"),
        dict(stars=1, prompt="Circle the greater number.", svg=pair(27, 24), work=choices([27, 24]), a="27"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=sign(54, 58) + sign(71, 71), a="54 &lt; 58 · 71 = 71"),
        dict(stars=2, wide=True, prompt="Write &lt;, &gt; or =.", work=sign(72, "7 tens 5 ones"), a="72 &lt; 75 (7 tens 5 ones)"),
        dict(stars=2, prompt="Majid says: “38 &gt; 39.” Circle True or False.", svg=pair(38, 39, labels=True), work=TF,
             a="False. 8 ones is less than 9 ones, so 38 &lt; 39."),
        dict(stars=3, prompt="Circle all the numbers that make it true.", work=fr("63 &lt; {B}") + choices([65, 61, 68, 62]), a="65 and 68"),
        dict(stars=3, prompt="Write a number between 54 and 58.", work=fr("54 &lt; {B} &lt; 58"), a="55, 56 or 57"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=sign(85, 87) + sign(99, 91), a="85 &lt; 87 · 99 &gt; 91"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=sign(64, "4 ones and 6 tens"), a="64 = 64 (=)"),
    ],
)
L["student_intro"] = "In this lesson we will compare 2 numbers with the same tens. We look at the ones."

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 4 · Step 6 · Compare numbers with the same number of tens"
L["guide_url"] = "https://drive.google.com/file/d/166ntwZbCWe03f1UmhWYgYzoQVDujNNdg/view"
L["guide"] = guide(
    one="When 2 numbers have the same tens, the ones decide: “___ is greater / less than ___ because the ones are ___.”",
    dnm="check the tens FIRST; only when they are the same do we compare the ones. Say the sentence, then write the sign: the open side faces the greater number.",
    model="Base 10 (or straw bundles) side by side in 2 frames, tens lined up so only the ones look different.",
    avoid="Numbers with different tens (next lesson); ordering 3 numbers.",
    strands=["counting (fluency)", "1 more (last week)", "tens and ones (last week)", "addition (last term)"],
    checks=["68 is 6 tens 8 ones.", "6 is greater than 3.", "2 &lt; 7."],
    gate="if children mix up &lt; and &gt; with small numbers, stay with cube towers and straw signs first.",
    vocab=[("greater than", "more: &gt;"), ("less than", "fewer: &lt;"), ("ones", "the single cubes")],
    words=["“How many tens does each number have?”", "“The tens are the same. What do we compare?”",
           "“Which has more ones? How do you know?”", "“Which way does the open side face?”"],
    routine="Build both. Touch the tens: same? Cover them. Compare the ones. Say the sentence. Write the sign. Read it back.",
    route=["Build 52 and 55 side by side.", "Count the tens: 5 and 5, the same.", "Cover the tens; compare the ones: 2 and 5.",
           "Say: “55 is greater than 52.”", "Write 52 &lt; 55 (open side to 55).", "Equal ones too: 55 = 55. Then bare numbers."],
    ido_watch=["<b>Compares the tens digits (5 and 5) and says equal:</b> “The tens are the same. Now look at the ones.”",
               "<b>Mixes up &lt; and &gt;:</b> “The open side faces the greater number.”"],
    talk="Partner A builds 2 numbers with the same tens. Partner B says the sentence and writes the sign. Swap.",
    wedo_watch=["<b>Circles 79 as less:</b> “Same tens. Which has fewer ones?”", "<b>Says False for Amna:</b> “Touch the tens. Are they the same?”"],
    stuck="Build both numbers with base 10. Put a card over the tens. Compare the ones only.",
    indep="Check every child's first ★ problem within 2 minutes. Base 10 on every table. Read each question aloud.",
    skip="Protect: same tens, compare the ones, write the sign. Leave ★★★ (circle all, between) until the signs are secure.",
    exits=["85 &lt; 87 and 99 &gt; 91.", "64 = 4 ones and 6 tens."],
    show="Show 52 and 55 in base 10. “Same tens? Which is greater? Which sign, and why?” 52 &lt; 55.",
    stems="“The tens are the same, so I compare the ones.” “___ is greater than ___.” “___ is less than ___.”",
    support="Base 10, straw bundles, &lt; &gt; = cards, a hundred square, a cover card.",
)
finish_warm(L, WARM4, "Touch each star; show 46 on a hundred square and step 1 on; build 34 with base 10; use fingers for 5 + 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than and ones.",
                      point="52 and 55 both have 5 tens, so the tens do not help. The ones decide: 5 ones is more than 2 ones, so 55 is greater and 52 &lt; 55.",
                      ell="Point to the tens: “same”. Point to the ones: “2 ones, 5 ones.” Students echo: “52 is less than 55.”",
                      student="“The tens are the same, so I compare the ones.” Choral, partner, alone.",
                      tier2="Build both with base 10. Cover the tens with a card. Count the ones only.",
                      watch="Children who look at the tens and say equal. Response: “Same tens. Now look at the ones.”")

attach(L, {
    "prereq": [
        N("In this problem we count tens and ones.", "6 rods are 6 tens and 8 cubes are 8 ones: 68.", ["Count the rods: 6 tens.", "Count the cubes: 8 ones.", "Write 68."],
          "Frame: “6 tens 8 ones is 68.”", "Build 68 with base 10 and count again.", "Writing 8 tens. Response: “Rods are tens. Cubes are ones.”", tools=[BU(68)]),
        N("In this problem we find the greater number.", "6 is more than 3, so 6 is greater.", ["Count 3 and 6 on fingers.", "Circle 6."],
          "Frame: “6 is greater than 3.”", "Build 3 and 6 with cubes.", "Circling 3. Response: “Which has more?”", tools=[CMP(3, 6)]),
        N("In this problem we write a sign.", "2 is less than 7. The open side faces 7: 2 &lt; 7.", ["Say: “2 is less than 7.”", "Write &lt;."],
          "Frame: “2 is less than 7.”", "Straw sign between 2 and 7 cube towers.", "Writing &gt;. Response: “Open side to the greater number.”", tools=[CMP(2, 7)]),
    ],
    "ido": [
        N("In this problem we find the greater number.", "52 and 55 both have 5 tens. The ones decide: 5 ones is more than 2 ones, so 55 is greater.",
          ["Count the tens: 5 and 5.", "Cover the tens.", "Compare the ones: 2 and 5.", "Write 55, then 52."],
          "Frame: “___ is greater than ___.”", "Build both. Cover the tens with a card.", "Writing 52 first. Response: “Which has more ones?”",
          say="“The tens are the same. What do we compare?”", tools=[BU(55)]),
        N("In this problem we compare straws.", "6 bundles and 6 bundles: same tens. 8 loose straws is more than 6, so 68 &gt; 66.",
          ["Count bundles: 6 and 6.", "Count loose straws: 8 and 6.", "Say it. Write &gt;."], "Frame: “68 is greater than 66.”",
          "Real straw bundles; line up the loose straws.", "Writing &lt;. Response: “Open side to the greater number.”", tools=[CMP(68, 66)]),
        N("In this problem we find equal numbers.", "Same tens and same ones: the numbers are equal, 55 = 55.", ["Tens: 5 and 5.", "Ones: 5 and 5.", "Write =."],
          "Frame: “55 is equal to 55.”", "Build both; match cube to cube.", "Writing &lt; or &gt;. Response: “Is one bigger? Then use =.”", tools=[CMP(55, 55)]),
    ],
    "wedo": [
        N("In this problem we compare 43 and 47.", "Both have 4 tens. 3 ones is less than 7 ones, so 43 &lt; 47.", ["Tens: 4 and 4.", "Ones: 3 and 7.", "Write &lt;."],
          "Frame: “43 is less than 47.”", "Cover the tens with a card.", "Writing &gt;. Response: “Which has more ones? Open side faces it.”", tools=[CMP(43, 47)]),
        N("In this problem we compare without a picture.", "26 and 29: 2 tens each, 6 ones &lt; 9 ones. 93 and 92: 9 tens each, 3 ones &gt; 2 ones.",
          ["Say the tens: same.", "Compare the ones.", "Write the sign."], "Frame: “The tens are the same, so I compare the ones.”",
          "Build 26 and 29 with base 10 first.", "Comparing the tens digit only. Response: “Same tens. Look at the ones.”", tools=[PV(29)]),
        N("In this problem we check Amna's rule.", "Amna is right: same tens, so the ones decide. 34 &lt; 36.", ["Touch the tens: 3 and 3.", "Ones: 4 and 6.", "Circle True."],
          "Frame: “Amna is right because the tens are the same.”", "Point to tens, then ones.", "Circling False. Response: “Are the tens the same?”"),
        N("In this problem we choose the number that is less.", "74, 79, 77 all have 7 tens. 4 ones is the fewest, so 74 is less.",
          ["Tens: all 7.", "Ones: 4, 9, 7.", "Circle 74."], "Frame: “74 is less than 79.”", "Show 3 numbers on a hundred square row.",
          "Circling 79. Response: “Less means fewer ones here.”", tools=[HS(74, 77, 79)]),
    ],
    "youdo": [
        N("In this problem we compare 32 and 35.", "3 tens each. 2 ones &lt; 5 ones, so 32 &lt; 35.", ["Tens: same.", "Ones: 2 and 5.", "Write &lt;."],
          "Frame: “32 is less than 35.”", "Base 10 and a cover card.", "Writing &gt;. Response: “Which has more ones?”",
          tell="“Check the tens. Then look at the ones.”", tools=[CMP(32, 35)]),
        N("In this problem we compare straws.", "4 bundles each. 6 loose straws &gt; 3, so 46 &gt; 43.", ["Count bundles: 4 and 4.", "Count loose: 6 and 3.", "Write &gt;."],
          "Frame: “46 is greater than 43.”", "Real straw bundles.", "Counting every straw. Response: “A bundle is 10. Count bundles first.”",
          tell="“Count the bundles first.”", tools=[BU(46)]),
        N("In this problem we circle the greater number.", "27 and 24: 2 tens each. 7 ones &gt; 4 ones, so 27 is greater.", ["Tens: same.", "Ones: 7 and 4.", "Circle 27."],
          "Frame: “27 is greater than 24.”", "Cover the tens.", "Circling 24. Response: “Greater has more ones here.”",
          tell="“Greater means more.”", tools=[CMP(27, 24)]),
        N("In this problem we write 2 signs.", "54 and 58: same tens, 4 &lt; 8. 71 and 71: same tens, same ones, so =.", ["Tens: same.", "Compare ones.", "Write the sign."],
          "Frame: “___ is less than / equal to ___.”", "Build each pair with base 10.", "Writing &lt; for 71 and 71. Response: “Same tens, same ones: equal.”",
          tell="“Same ones? Write =.”"),
        N("In this problem we compare a number and tens and ones.", "7 tens 5 ones is 75. 72 has 2 ones, 75 has 5 ones, so 72 &lt; 75.",
          ["Write 7 tens 5 ones as 75.", "Ones: 2 and 5.", "Write &lt;."], "Frame: “7 tens 5 ones is 75.”", "Build 7 tens 5 ones with base 10.",
          "Reading “7 tens 5 ones” as 12. Response: “Build it. 7 rods, 5 cubes.”", tell="“Make it a number first.”", tools=[PV(75)]),
        N("In this problem we check Majid.", "38 and 39: 3 tens each. 8 ones &lt; 9 ones, so 38 &lt; 39. Majid is wrong.", ["Tens: same.", "Ones: 8 and 9.", "Circle False."],
          "Frame: “Majid is wrong because 8 ones is less than 9 ones.”", "Build both; count the ones.", "Circling True. Response: “Which has more ones?”",
          tell="“Check which side has more ones.”", tools=[CMP(38, 39)]),
        N("In this problem we circle all that are true.", "63 &lt; ?: 65 and 68 have more ones (and 6 tens). 61 and 62 have fewer.",
          ["Try each number.", "Same tens: more ones than 3?", "Circle 65 and 68."], "Frame: “63 is less than ___.”", "Hundred square row 61 to 70.",
          "Circling only 1. Response: “Check every number. There can be more than 1.”", tell="“Check every number.”", tools=[HS(63)],
          reveals="Compares ones with the tens fixed."),
        N("In this problem we find a number between.", "Between 54 and 58: 5 tens and 5, 6 or 7 ones: 55, 56 or 57.", ["Keep 5 tens.", "Ones more than 4, less than 8.", "Write one."],
          "Frame: “___ is greater than 54 and less than 58.”", "Count on from 54 on a hundred square.", "Writing 58. Response: “Is 58 less than 58?”",
          tell="“There is more than 1 answer.”", tools=[HS(54, 58)], reveals="Reasons about the ones."),
    ],
    "exit": [
        N("In this problem we write 2 signs.", "85 &lt; 87 (5 ones &lt; 7 ones); 99 &gt; 91 (9 ones &gt; 1 one).", ["Tens: same.", "Compare ones."], "Read aloud.",
          "Read aloud; no prompting.", "Signs turned the wrong way. Note it.", reveals="Chooses the sign with same tens."),
        N("In this problem we compare 64 and tens and ones.", "4 ones and 6 tens is 64. Same tens, same ones, so =.", ["Write 4 ones and 6 tens as 64.", "Write =."],
          "Read aloud.", "Read aloud.", "Writing &gt; (4 &lt; 6 read in order). Note it.", reveals="Reads tens and ones in any order."),
    ],
})


# ---------- QA qw1 (27 Nov): tools preloaded, visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    assert kw, p.get("prompt") or p.get("q")
    kw.update(upd); p["guide"] = gd(**kw)


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def cmp2(a, b, straws=False):     # support card: compare a and b (same tens)
    t, oa, ob = a // 10, a % 10, b % 10
    thing = "bundles of 10 straws" if straws else "ten rods"
    one = "loose straws" if straws else "cubes"
    if a == b:
        ans, why = f"{a} = {b}", f"same tens and same ones, so {a} is equal to {b}"
    else:
        g, l = (a, b) if a > b else (b, a)
        ans, why = (f"{a} &gt; {b}" if a > b else f"{a} &lt; {b}"), f"{max(oa, ob)} ones is more than {min(oa, ob)} ones, so {g} is greater than {l}"
    return _S([f"Build {a} and {b}: {t} {thing} and {oa} {one}, then {t} {thing} and {ob} {one}.", "Line up the tens. They match: put a card over them.",
               f"Line up the {one} 1 to 1: {oa} and {ob}.", f"Say it, then write it: {ans}."],
              [f"Draw {t} long lines for each number (the tens).", f"Draw the ones as dots: {oa} and {ob}. Match the dots with lines.",
               "The open side of the sign faces the number with more ones."],
              f"“The tens are the same, so they do not help. {why[0].upper() + why[1:]}.”", [CMP(a, b), BU(a), BU(b)])


for p, s in zip(L["prereq"], [
    _S(["Build 68: 6 ten rods and 8 cubes.", "Touch the rods: 10, 20, 30, 40, 50, 60.", "Count on the cubes: 61 to 68."], ["Draw 6 lines and 8 dots. Count the lines in tens, the dots in ones."],
       "“6 tens is 60. 60 and 8 ones is 68.”", [BU(68), PV(68)]),
    _S(["Build a tower of 3 cubes and a tower of 6 cubes.", "Stand them side by side.", "The taller one has more: 6."], ["Draw 3 dots and 6 dots in 2 rows. Match them 1 to 1."],
       "“6 has 3 more than 3, so 6 is greater.”", [CMP(3, 6)]),
    _S(["Build towers of 2 and 7 cubes.", "Put a straw sign between them, open side to the 7 tower."], ["Draw 2 dots and 7 dots. Draw the sign: the open side faces 7."],
       "“2 is less than 7. The open side faces the greater number.”", [CMP(2, 7)]),
]): _set(p, support=s)
_set(L["ido"][0], support=cmp2(52, 55), tools=[CMP(52, 55), BU(52), BU(55)])
_set(L["ido"][1], support=cmp2(68, 66, True), tools=[CMP(68, 66), BU(68), BU(66)])
_set(L["ido"][2], support=cmp2(55, 55))
_set(L["wedo"][0], support=cmp2(43, 47))
w2 = cmp2(26, 29); w2["concrete"].append("Do the same for 93 and 92: 9 tens each, 3 ones is more than 2 ones, 93 &gt; 92."); w2["tools"] = [CMP(26, 29), CMP(93, 92), BU(29), BU(93)]
_set(L["wedo"][1], support=w2, tools=[CMP(26, 29), CMP(93, 92)])
_set(L["wedo"][2], support=cmp2(34, 36), tools=[CMP(34, 36), BU(34), BU(36)])
_set(L["wedo"][3], support=_S(["Build 74, 79 and 77: 7 ten rods each.", "Cover the tens. Count the ones: 4, 9, 7.", "The fewest ones is 4: 74 is less."],
                              ["Hundred square row 71 to 80: ring 74, 77 and 79.", "The one furthest left is less: 74."],
                              "“All 3 have 7 tens. 74 has the fewest ones, so 74 is less.”", [HS(74, 77, 79), BU(74)]))
for i, s in enumerate([cmp2(32, 35), cmp2(46, 43, True), cmp2(27, 24)]): _set(L["youdo"][i], support=s)
_set(L["youdo"][1], tools=[CMP(46, 43), BU(46), BU(43)])
_set(L["youdo"][2], tools=[CMP(27, 24), BU(27), BU(24)])
y4 = cmp2(54, 58); y4["concrete"].append("Then build 71 and 71: same tens, same ones, so =."); y4["tools"] = [CMP(54, 58), CMP(71, 71), BU(54), BU(58)]
_set(L["youdo"][3], support=y4, tools=[CMP(54, 58), CMP(71, 71)])
y5 = cmp2(72, 75); y5["concrete"].insert(0, "Build 7 tens 5 ones: 7 ten rods and 5 cubes. Count: 75.")
_set(L["youdo"][4], support=y5, tools=[PV(75), CMP(72, 75)])
_set(L["youdo"][5], support=cmp2(38, 39))
_set(L["youdo"][6], support=_S(["Build 63: 6 ten rods and 3 cubes.", "Build each number: 65, 61, 68, 62.", "Same tens. Which have more than 3 ones? 65 and 68."],
                               ["Hundred square row 61 to 70: ring 63.", "Numbers after 63 are greater: 65 and 68."],
                               "“63 is less than a number with 6 tens and more than 3 ones.”", [HS(61, 62, 63, 65, 68), CMP(63, 65)]))
_set(L["youdo"][7], support=_S(["Build 54 and 58 with ten rods and cubes.", "Add cubes to 54 one at a time: 55, 56, 57.", "Stop before 58."],
                               ["Number track 54 to 58: ring the numbers in the middle: 55, 56, 57."],
                               "“Between means after 54 and before 58. Same 5 tens; the ones are 5, 6 or 7.”", [{"k": "numbertrack", "from": 54, "to": 58}, HS(54, 58)]))
e1 = cmp2(85, 87); e1["concrete"].append("Then 99 and 91: 9 tens each, 9 ones is more than 1 one, 99 &gt; 91."); e1["tools"] = [CMP(85, 87), CMP(99, 91)]
_set(L["exit"][0], support=e1, tools=[CMP(85, 87), CMP(99, 91)])
e2 = cmp2(64, 64); e2["concrete"].insert(0, "Build 4 ones and 6 tens: 6 ten rods and 4 cubes. Count: 64.")
_set(L["exit"][1], support=e2, tools=[PV(64), CMP(64, 64)])

L["warm4_guides"] = [
    _lgd(intro="In this box we count the stars.", steps=["Touch each star once.", "Count: 1 to 8.", "Write 8."], point="The last number we say is how many.",
         ell="Frame: “There are ___ stars.”", tier2="Put a counter on each star, then count the counters.", watch="Counting a star twice. Response: “Touch each one once.”",
         tools=[{"k": "objects", "kind": "star", "n": 8}],
         support=_S(["Put a counter on each star.", "Move each counter off as you count: 1 to 8."], ["Draw a dot on each star as you count: 4 and 4."],
                    "“The last number tells how many: 8.”", [{"k": "objects", "kind": "star", "n": 8}, {"k": "tenframe", "count": 8}])),
    _lgd(intro="In this box we find 1 more than 46.", steps=["Find 46.", "1 more: step 1 to the right.", "Write 47."], point="1 more is the next number when we count.",
         ell="Frame: “1 more than 46 is ___.”", tier2="Build 46 with base 10 and add 1 cube.", watch="Writing 45 or 56. Response: “1 more is one cube.”",
         tools=[{"k": "numbertrack", "from": 43, "to": 49, "marker": 46}],
         support=_S(["Build 46: 4 ten rods and 6 cubes.", "Add 1 cube. Count on: 46, 47."], ["Number track 43 to 49: step 1 right from 46."],
                    "“1 more adds one ONE: 46, 47.”", [{"k": "numbertrack", "from": 43, "to": 49, "marker": 46}, BU(46)])),
    _lgd(intro="In this box we count tens and ones.", steps=["Count the rods: 10, 20, 30.", "Count on the cubes: 31 to 34.", "Circle 34."],
         point="3 rods are 3 tens (30); 4 cubes are 4 ones. 30 and 4 is 34.", ell="Frame: “3 tens and 4 ones is ___.”", tier2="Build 34 with real base 10.",
         watch="Circling 43 or 7. Response: “Tens first: 3 tens is 30.”", tools=[BU(34), PV(34)],
         support=_S(["Build 34 with 3 ten rods and 4 cubes.", "Count the rods in tens, then the cubes in ones."], ["Draw 3 lines and 4 dots. Write 30 and 4."],
                    "“The tens digit tells the rods, the ones digit tells the cubes: 34.”", [BU(34), PV(34)])),
    _lgd(intro="In this box we add 5 and 4.", steps=["Start at 5.", "Count on 4: 6, 7, 8, 9.", "Write 9."], point="Adding puts 2 parts together: 5 and 4 make 9.",
         ell="Frame: “5 and 4 make ___.”", tier2="Use fingers: 5 on one hand, 4 on the other.", watch="Writing 8 (counting 5 again). Response: “Start at 5, then say 6.”",
         tools=[{"k": "tenframe", "count": 5, "count2": 4}],
         support=_S(["Put 5 red counters on a ten frame.", "Add 4 yellow counters.", "Count all: 9 (1 box is empty)."], ["Draw 5 dots and 4 dots. Count on from 5."],
                    "“5 and 4 more make 9. The ten frame shows 1 short of 10.”", [{"k": "tenframe", "count": 5, "count2": 4}, {"k": "fingers", "n": 9}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Comparing 2-digit numbers by tens and ones is Grade 1 (1.NBT.B.3); Kindergarten compares numbers to 10 (K.CC.C.7)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "star", "n": 8}, {"k": "countmat", "n": 8, "kind": "star", "layout": "scatter"}, {"k": "tenframe", "count": 8}],
        [{"k": "numbertrack", "from": 43, "to": 50, "hide": [47], "marker": 46}, {"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 6}],
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 34, "frames": 4}],
        [{"k": "tenframe", "count": 5, "count2": 4}, {"k": "dotcards", "n": 9, "layout": "frame", "parts": [5, 4]}, {"k": "rekenrek", "beads": 20, "show": 9}],
    ],
    "prereq": [
        [{"k": "bundles", "tens": 6, "ones": 8}, {"k": "base10", "a": 68, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "window": [1, 100], "shade": [68]}],
        [{"k": "compare", "a": 3, "b": 6}, {"k": "matchline", "a": 3, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [3, 6]}],
        [{"k": "compare", "a": 2, "b": 7}, {"k": "matchline", "a": 2, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [2, 7]}],
    ],
    "ido": [
        [{"k": "compare", "a": 52, "b": 55}, {"k": "base10", "a": 52, "b": 55, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [52, 55]}],
        [{"k": "compare", "a": 68, "b": 66}, {"k": "base10", "a": 68, "b": 66, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [68, 66]}],
        [{"k": "compare", "a": 55, "b": 55}, {"k": "base10", "a": 55, "b": 55, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [55, 55]}],
    ],
    "wedo": [
        [{"k": "compare", "a": 43, "b": 47}, {"k": "base10", "a": 43, "b": 47, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [43, 47]}],
        [{"k": "compare", "a": 26, "b": 29}, {"k": "base10", "a": 26, "b": 29, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 10, "marks": [26, 29]}],
        [{"k": "compare", "a": 34, "b": 36}, {"k": "base10", "a": 34, "b": 36, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "step": 10, "marks": [34, 36]}],
        [{"k": "hundred", "shade": [74, 77, 79]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [74, 77, 79]}, {"k": "bundles", "tens": 7, "ones": 4}],
    ],
    "youdo": [
        [{"k": "compare", "a": 32, "b": 35}, {"k": "base10", "a": 32, "b": 35, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "step": 10, "marks": [32, 35]}],
        [{"k": "compare", "a": 46, "b": 43}, {"k": "base10", "a": 46, "b": 43, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [46, 43]}],
        [{"k": "compare", "a": 27, "b": 24}, {"k": "base10", "a": 27, "b": 24, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 10, "marks": [27, 24]}],
        [{"k": "compare", "a": 54, "b": 58}, {"k": "base10", "a": 54, "b": 58, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [54, 58]}],
        [{"k": "compare", "a": 72, "b": 75}, {"k": "base10", "a": 72, "b": 75, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [72, 75]}],
        [{"k": "compare", "a": 38, "b": 39}, {"k": "base10", "a": 38, "b": 39, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "step": 10, "marks": [38, 39]}],
        [{"k": "hundred", "shade": [63]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [63]}, {"k": "bundles", "tens": 6, "ones": 3}],
        [{"k": "hundred", "shade": [54, 58]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [54, 58]}, {"k": "bundles", "tens": 5, "ones": 4}],
    ],
    "exit": [
        [{"k": "compare", "a": 85, "b": 87}, {"k": "base10", "a": 85, "b": 87, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [85, 87]}],
        [{"k": "compare", "a": 64, "b": 64}, {"k": "base10", "a": 64, "b": 64, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [64, 64]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 1, "kind": "star", "layout": "scatter"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "numbertrack", "from": 43, "to": 49}),
        ({"k": "bundles", "tens": 3, "ones": 4}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [5, 4]}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 6, "ones": 8}, {"k": "base10", "a": 68, "op": "show", "cols": ["T", "O"]}),
        ({"k": "cube", "n": 3}, {"k": "compare", "a": 3, "b": 6}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "dotcards", "n": 2, "layout": "line", "parts": [2, 7]}),
    ],
    "ido": [
        ({"k": "base10", "a": 52, "b": 55, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 52, "b": 55}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "compare", "a": 68, "b": 66}),
        ({"k": "base10", "a": 55, "b": 55, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 55, "b": 55}),
    ],
    "wedo": [
        ({"k": "base10", "a": 43, "b": 47, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 43, "b": 47}),
        ({"k": "base10", "a": 26, "b": 29, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 26, "b": 29}),
        ({"k": "base10", "a": 34, "b": 36, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 34, "b": 36}),
        ({"k": "bundles", "tens": 7, "ones": 4}, {"k": "hundred", "shade": [74, 77, 79]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 32, "b": 35, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 32, "b": 35}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "compare", "a": 46, "b": 43}),
        ({"k": "base10", "a": 27, "b": 24, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 27, "b": 24}),
        ({"k": "base10", "a": 54, "b": 58, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 54, "b": 58}),
        ({"k": "base10", "a": 72, "b": 75, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 72, "b": 75}),
        ({"k": "base10", "a": 38, "b": 39, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 38, "b": 39}),
        ({"k": "bundles", "tens": 6, "ones": 3}, {"k": "hundred", "shade": [63]}),
        ({"k": "bundles", "tens": 5, "ones": 4}, {"k": "numbertrack", "from": 54, "to": 58}),
    ],
    "exit": [
        ({"k": "base10", "a": 85, "b": 87, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 85, "b": 87}),
        ({"k": "base10", "a": 64, "b": 64, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 64, "b": 64}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'objects', 'kind': 'star', 'n': 8}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[46, 47, 48], answer=47, correct_when='Shows the 47 card: 47', tool={'k': 'numbertrack', 'from': 43, 'to': 50, 'hide': [47], 'marker': 46}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[34, 43, 7], answer=34, correct_when='Points to or taps 34: a) 34', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 5, 'count2': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[67, 68, 69], answer=68, correct_when='Shows the 68 card: 68', tool={'k': 'bundles', 'tens': 6, 'ones': 8}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 6], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'compare', 'a': 3, 'b': 6}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='2 is ___ 7.', correct_when='Says it: 2 < 7 (2 is less than 7)', tool={'k': 'compare', 'a': 2, 'b': 7}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the numbers.', frame='55 is greater than ___.', correct_when='Says it (or points while the adult says it): 55 is greater than 52.', tool={'k': 'compare', 'a': 52, 'b': 55}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='68 is ___ 66.', correct_when='Says it: 68 > 66 (68 is greater than 66)', tool={'k': 'compare', 'a': 68, 'b': 66}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='55 is ___ 55.', correct_when='Says it: 55 = 55 (55 is equal to 55)', tool={'k': 'compare', 'a': 55, 'b': 55}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='43 is ___ 47.', correct_when='Says it: 43 < 47 (43 is less than 47)', tool={'k': 'compare', 'a': 43, 'b': 47}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='26 is ___ 29.', correct_when='Says it: 26 < 29 · 93 > 92 (26 is less than 29)', tool={'k': 'compare', 'a': 26, 'b': 29}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amna right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 34 and 36 both have 3 tens. 4 ones < 6 ones.', tool={'k': 'compare', 'a': 34, 'b': 36}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[73, 74, 75], answer=74, correct_when='Shows the 74 card: a) 74', tool={'k': 'hundred', 'shade': [74, 77, 79]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='32 is ___ 35.', correct_when='Says it: 32 < 35 (32 is less than 35)', tool={'k': 'compare', 'a': 32, 'b': 35}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='46 is ___ 43.', correct_when='Says it: 46 > 43 (46 is greater than 43)', tool={'k': 'compare', 'a': 46, 'b': 43}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[26, 27, 28], answer=27, correct_when='Shows the 27 card: 27', tool={'k': 'compare', 'a': 27, 'b': 24}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='54 is ___ 58.', correct_when='Says it: 54 < 58 · 71 = 71 (54 is less than 58)', tool={'k': 'compare', 'a': 54, 'b': 58}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='72 is ___ 75.', correct_when='Says it: 72 < 75 (7 tens 5 ones) (72 is less than 75)', tool={'k': 'compare', 'a': 72, 'b': 75}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 8 ones is less than 9 ones, so 38 < 39.', tool={'k': 'compare', 'a': 38, 'b': 39}),
        dict(mode='point', prompt='Point to all the numbers that make it true.', correct_when='Points to 65 and 68', tool={'k': 'hundred', 'shade': [63]}),
        dict(mode='say', prompt='Say the numbers.', frame='55, 56 or ___', correct_when='Says it (or points while the adult says it): 55, 56 or 57', tool={'k': 'hundred', 'shade': [54, 58]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='85 is ___ 87.', correct_when='Says it: 85 < 87 · 99 > 91 (85 is less than 87)', tool={'k': 'compare', 'a': 85, 'b': 87}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='64 is ___ 64.', correct_when='Says it: 64 = 64 (=) (64 is equal to 64)', tool={'k': 'compare', 'a': 64, 'b': 64}),
    ],
})
