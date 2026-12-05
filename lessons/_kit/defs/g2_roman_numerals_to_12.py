"""G2 · Roman numerals to 12.
Sources: WRM Y3 Summer Block 3 Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: one big clock face with Roman
numerals I to XII, a Roman / number table, and numeral cards. No CCSS standard (White Rose only)."""
import svg
from lessons import BOX, SBOX, _gd, coins_svg
from defs._yb07 import (w4, fr, big, choices, vis, W, warm_guide, guide_url, TF, rclock, rcards, rtable, ROMAN)

_F = 'font-family="Andika, sans-serif"'


def rect_cm(a, b, s=26):
    """a rectangle a cm by b cm with its side lengths written outside."""
    w, h = a * s, b * s
    body = (f'<rect x="40" y="34" width="{w}" height="{h}" fill="#d6ecd0" stroke="#222" stroke-width="3"/>'
            f'<text x="{40 + w / 2}" y="24" {_F} font-size="22" text-anchor="middle">{a} cm</text>'
            f'<text x="{48 + w}" y="{34 + h / 2 + 7}" {_F} font-size="22">{b} cm</text>')
    return svg._svg(round(w + 110), round(h + 44), body)


def ro(n):
    return f'<span style="font-family: Georgia, serif; font-weight: 700">{ROMAN[n]}</span>'


def CLK(t):
    return {"k": "clock", "time": t}


def TRK(hide=()):
    return {"k": "numbertrack", "from": 1, "to": 12, "hide": list(hide)}


W4, WARM = w4([
    dict(q=big("3 × 4 = {B}"), a="12", slide="3 × 4 = ___", strand="Times tables", when="fluency", calc=True),
    dict(q=f'Count the money.{vis(coins_svg([50, 25, 10], grade="Grade 2"))}<p class="big">{SBOX} dirhams</p>', a="85 dirhams",
         slide="50 dh, 25 dh and 10 dh. How many dirhams?", strand="Money", when="last week"),
    dict(q=f'Find the perimeter.{vis(rect_cm(5, 3))}<p class="big">{SBOX} cm</p>', a="16 cm",
         slide="A rectangle is 5 cm by 3 cm. Find the perimeter.", strand="Length", when="last month"),
    dict(q=big("56 + 37 = {B}"), a="93", slide="56 + 37 = ___", strand="Add", when="last term", calc=True),
])

L = dict(
    id="G2_Roman_numerals_to_12", warm_h=30, check_h=46,
    tools=["clock", "numbertrack", "roman"],
    grade="Grade 2",
    title="Roman numerals to 12",
    ican="I can read and write Roman numerals from I to XII.",
    ccss="",
    wrm="WRM Year 3 · Summer Block 3 · Step 1",
    warm_domains=["Times tables", "Money", "Length", "Add"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the time.{vis(svg.clock(4, 0, r=52))}{choices(["4 o’clock", "half past 4"])}', a="4 o’clock", slide="Circle the time: 4 o’clock or half past 4?"),
        dict(q=f'Circle the time.{vis(svg.clock(2, 30, r=52))}{choices(["2 o’clock", "half past 2"])}', a="half past 2", slide="Circle the time: 2 o’clock or half past 2?"),
        dict(q="Write the number." + big("1 less than 10 is {B}"), a="9", slide="Write the number. 1 less than 10 is ___"),
    ],
    intro=dict(
        vocab=[("Roman numerals", "letters for numbers: I is 1, V is 5, X is 10"), ("before", "on the left: take away. IV is 5 − 1"), ("after", "on the right: add. VI is 5 + 1")],
        svg=rclock(None, r=110),
        rule="I = 1, V = 5, X = 10. A small letter after a big one: add (VI = 6). A small letter before a big one: take away (IV = 4).",
        stem="The Roman numeral ___ represents the number ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the numbers.", svg=rtable([(n, True, False) for n in range(1, 7)], cw=80, h=56, fs=28), work="", a="1, 2, 3, 4, 5, 6",
             notes="DO: Point to I, II, III: “1 line, 2 lines, 3 lines.” Point to V: “V is 5.” SAY: “IV: the I is before the V. Take away: 5 − 1 = 4. VI: the I is after the V. Add: 5 + 1 = 6.”"),
        dict(prompt="Write the numbers.", svg=rcards(["IV", "VI"], w=110, h=80, fs=44), work=fr(f'IV = {BOX}') + fr(f'VI = {BOX}'), a="4 · 6",
             notes="ASK: “Is the I before or after the V?” SAY: “Before: take away. IV is 4. After: add. VI is 6.” Students show 4 and 6 fingers."),
        dict(wide=True, prompt="Write the time.", svg=rclock(3, 0, r=96), work=fr(f'{BOX} o’clock'), a="3 o’clock",
             notes="THINK ALOUD: “The minute hand points to XII: o’clock. The hour hand points to III. III is 3. It is 3 o’clock.”"),
    ],
    wedo=[
        dict(wide=True, prompt="Write the numbers.", svg=rtable([(n, True, False) for n in range(7, 13)], cw=80, h=56, fs=26), work="", a="7, 8, 9, 10, 11, 12",
             notes="ASK: “VII: V and 2 more. What is it?” (7.) “IX: the I is before the X. Take away: 10 − 1.” (9.) Partners do XI and XII."),
        dict(prompt="Write in Roman numerals.", svg=rtable([(2, False, True), (3, False, True), (10, False, True)], cw=84, h=58, fs=28), work="", a="II, III, X",
             notes="ASK: “How do we make 2?” (2 I's.) “10?” (X.) SAY: “I repeats up to 3 times only.”"),
        dict(prompt="Circle the Roman numeral for 9.", work=choices(["IX", "XI"]), a="IX",
             notes="ASK: “Is the I before or after the X?” SAY: “IX: before, take away: 9. XI: after, add: 11.”"),
        dict(wide=True, prompt="Circle the time.", svg=rclock(7, 30, r=96), work=choices(["7 o’clock", "half past 7"]), a="half past 7",
             notes="ASK: “Where is the minute hand?” (VI: half past.) “The hour hand is between VII and VIII. It is half past 7.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the numbers.", svg=rtable([(2, True, False), (5, True, False), (10, True, False)], cw=84, h=58, fs=28), work="", a="2, 5, 10"),
        dict(stars=1, prompt="Write the number.", svg=rcards(["VIII"], w=150, h=80, fs=44), work=fr(f'VIII = {BOX}'), a="8"),
        dict(wide=True, stars=1, prompt="Write the time.", svg=rclock(9, 0, r=96), work=fr(f'{BOX} o’clock'), a="9 o’clock"),
        dict(stars=2, prompt="Write in Roman numerals.", svg=rtable([(4, False, True), (6, False, True), (11, False, True)], cw=84, h=58, fs=28), work="", a="IV, VI, XI"),
        dict(stars=2, wide=True, prompt="Write the missing Roman numerals.", svg=rcards(["I", "II", "III", "", "V", "", "VII"], w=86, h=64, fs=32), work="", a="IV and VI"),
        dict(wide=True, stars=2, prompt="Circle the time.", svg=rclock(11, 30, r=96), work=choices(["half past 11", "half past 12"]), a="half past 11"),
        dict(stars=3, prompt="Circle True or False. IIII is 4.", work=TF + fr(f'4 = {BOX}'), a="False · 4 = IV"),
        dict(wide=True, stars=3, prompt="Draw the hands. Show half past 4.", svg=W(rclock(None, r=100)), work="", a="Minute hand to VI. Hour hand halfway between IV and V."),
    ],
    exit=[
        dict(wide=True, prompt="Write the numbers.", work=fr(f'IX = {BOX}') + fr(f'XI = {BOX}'), a="9 · 11"),
        dict(wide=True, prompt="Write in Roman numerals.", work=fr(f'4 = {BOX}') + fr(f'6 = {BOX}'), a="IV · VI"),
    ],
)
L["student_intro"] = "In this lesson we will read and write Roman numerals from I to XII."

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 1 · Roman numerals to 12"
L["guide_url"] = guide_url("G2", 10, 1)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Roman numerals I to XII stand for 1 to 12, read on a clock face; the position of a small letter changes the value: “The Roman numeral ___ represents the number ___.”</p>
<div class="dnm"><b>Do not miss:</b> I = 1, V = 5, X = 10. After a big letter: add (VI = 6, XI = 11). Before: take away (IV = 4, IX = 9). Never IIII or VIIII.</div>
<h4>Key model</h4><p>A clock face with Roman numerals and a Roman / number table.</p>
<h4>Avoid</h4><p>Numerals above XII. Telling the time to 5 minutes (next step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: times tables, money, length, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read o’clock.</li><li>Read half past.</li><li>1 less than 10.</li></ul>
<div class="dnm"><b>Gate:</b> if o’clock and half past are shaky, run the instructional assistant pre-teach with a clock with hands that move: 4 o’clock, then half past 4.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>Roman numerals</b> = letters for numbers: I is 1, V is 5, X is 10</li><li><b>before</b> = on the left: take away. IV is 5 − 1</li><li><b>after</b> = on the right: add. VI is 5 + 1</li></ul>
<h4>Teacher words</h4><ul><li>“Where have you seen Roman numerals?” (clocks, book chapters)</li><li>“Is the small letter before or after the big one?”</li><li>“How do we write 4? Why not IIII?”</li></ul>
<h4>Routine</h4><p>See the numeral card, match it on the clock, say the stem, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>I, II, III, then V and the before / after rule: IV and VI.</li><li>Read the clock: the hour hand on III is 3 o’clock.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes IIII for 4:</b> “We do not write four I's. 4 is 1 before 5: IV.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A shows a numeral card. B says “The Roman numeral ___ represents the number ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Reads IX as 11:</b> “The I is before the X. Take away: 9.”</li><li><b>Half past: hour hand on the number:</b> “At half past, the hour hand is halfway to the next number.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep the Roman clock face and the table on the board.</p>
<h4>Skip if overloaded</h4><p>Protect: I = 1, V = 5, X = 10, the before / after rule, reading I to XII. Leave the clock problems until the numerals are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>IX = 9, XI = 11. Shows: reads position (before: take away, after: add).</li><li>4 = IV, 6 = VI. Shows: writes with the rule.</li></ul>
<h4>Show call</h4><p>Show “If I = 1, then IIII must equal 4.” True or false? (False: 4 is IV, 1 before 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The Roman numeral ___ represents the number ___.” “IV is 1 before 5, so it is 4.” “VI is 1 after 5, so it is 6.”</p><h4>Support</h4><p>Numeral cards I to XII and a clock with Roman numerals.</p>""",
}
L["warm_guide"] = warm_guide("Read every box aloud. Help: count in 4s 3 times; count the coins from the biggest; add all 4 sides: 5 + 3 + 5 + 3; add tens, then ones.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we read o’clock.", steps=["The minute hand points to 12.", "The hour hand points to 4.", "Circle 4 o’clock."], tools=[CLK("4:00")],
        point="Read o’clock.", say="“Where is the minute hand?”", ell="Frame: “It is ___ o’clock.”", tier2="Use a clock with hands that move.",
        watch="Reading the minute hand as the hour. Response: “The short hand shows the hour.”", stuck="Gate: run the instructional assistant pre-teach with a moving clock."),
    _gd(intro="In this problem we read half past.", steps=["The minute hand points to 6.", "The hour hand is past 2.", "Circle half past 2."], tools=[CLK("2:30")],
        point="Read half past.", say="“The minute hand on 6 is half past.”", ell="Frame: “It is half past ___.”", tier2="Shade half of a paper clock.",
        watch="Saying half past 3. Response: “The hour hand has just passed 2.”"),
    _gd(intro="In this problem we find 1 less than 10.", steps=["Count back 1 from 10.", "Write 9."], tools=[TRK()],
        point="1 less than 10, for IX.", say="“What comes just before 10?”", ell="Count back together.", tier2="Use 10 fingers. Fold 1 down.", watch="Writing 11. Response: “1 less: count back.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: Roman numerals, before and after.",
                       point="Roman numerals use letters. I, V and X are the anchors. A small letter after a big one adds, so VI is 5 and 1 more. A small letter before takes away, so IV is 1 less than 5.",
                       ell="Point to I, V and X on the clock. Chorus: “I is 1. V is 5. X is 10.” Gesture: right hand for after (add), left hand for before (take away).",
                       student="“The Roman numeral ___ represents the number ___.” Rehearse: choral, partner, on your own.",
                       tier2="Teach I, V, X first. Then build II and III by adding I's. Give numeral cards to match on the clock.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read I to VI.", steps=["I, II, III: count the lines.", "V is 5.", "IV: I before V: 5 − 1 = 4.", "VI: I after V: 5 + 1 = 6."], tools=[TRK()],
        point="Repeat I up to 3 times; before takes away, after adds.", say="“Is the I before or after the V?”", student="“IV is 1 before 5, so it is 4.”",
        ell="Gesture: left for before, right for after.", tier2="Match each card to the clock.", watch="Writing 6 for IV. Response: “The I is before the V. Take away.”"),
    _gd(intro="In this problem IV and VI use the same letters.", steps=["IV: the I is before: 5 − 1 = 4.", "VI: the I is after: 5 + 1 = 6."], tools=[TRK()],
        point="Position changes the value.", say="“Same letters. Different places.”", student="“VI is 1 after 5, so it is 6.”", ell="Forced choice: “Before or after?”",
        tier2="Show 5 fingers, then fold or add 1.", watch="Mixing up IV and VI. Response: “Find the V. Where is the I?”"),
    _gd(intro="In this problem we read a Roman clock.", steps=["The minute hand points to XII: o’clock.", "The hour hand points to III.", "III is 3: 3 o’clock."], tools=[CLK("3:00")],
        point="Read o’clock on a Roman clock.", say="“Which hand shows the hour?”", student="“On the hour, the minute hand points to XII.”", ell="Frame: “It is ___ o’clock.”",
        tier2="Put number cards next to the Roman numerals.", watch="Reading XII o’clock. Response: “The short hand shows the hour.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read VII to XII.", steps=["VII, VIII: V and more I's.", "IX: I before X: 9.", "X is 10. XI, XII: add."], tools=[TRK()],
        point="Read VII to XII.", say="“V and 2 more?”", student="“IX is 1 before 10, so it is 9.”", ell="Partners say the stem.", tier2="Use the clock face to check.",
        watch="Writing 11 for IX. Response: “The I is before the X.”"),
    _gd(intro="In this problem we write numbers in Roman numerals.", steps=["2: II.", "3: III.", "10: X."], tools=[TRK()],
        point="Write numerals.", say="“How many I's for 3?”", student="“3 is III.”", ell="Point to the clock.", tier2="Copy from numeral cards.", watch="Writing IIIIIIIIII for 10. Response: “10 has its own letter: X.”"),
    _gd(intro="In this problem we find 9.", steps=["9 is 1 less than 10.", "I before X: IX.", "Circle IX."], tools=[TRK()],
        point="Before takes away.", say="“Before or after?”", student="“IX is 9. XI is 11.”", ell="Forced choice first.", tier2="Show 10 fingers, fold 1.", watch="Circling XI. Response: “XI is 10 + 1.”"),
    _gd(intro="In this problem we read half past on a Roman clock.", steps=["The minute hand points to VI: half past.", "The hour hand is between VII and VIII.", "Circle half past 7."], tools=[CLK("7:30")],
        point="Half past on a Roman clock.", say="“Where is the minute hand?”", student="“At half past, the minute hand points to VI.”", ell="Frame: “It is half past ___.”",
        tier2="Use a moving clock.", watch="Choosing 7 o’clock. Response: “The minute hand is on VI, not XII.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we read II, V and X.", steps=["II: 2 lines: 2.", "V: 5.", "X: 10."], tools=[TRK()],
        point="★ Anchor numerals.", tell="“I is 1, V is 5, X is 10.”", ell="Frame: “II represents ___.”", tier2="Look at the clock.", watch="Writing 11 for II. Response: “Two I's: 1 and 1.”"),
    _gd(intro="In this problem we read VIII.", steps=["V is 5.", "3 I's after: add 3.", "5 + 3 = 8."], tools=[TRK()],
        point="★ After adds.", tell="“Find the V first.”", ell="Frame: “VIII represents ___.”", tier2="5 fingers and 3 more.", watch="Writing 4. Response: “The I's are after the V. Add.”"),
    _gd(intro="In this problem we read o’clock on a Roman clock.", steps=["Minute hand on XII: o’clock.", "Hour hand on IX: 9.", "Write 9."], tools=[CLK("9:00")],
        point="★ o’clock on a Roman clock.", tell="“The short hand shows the hour.”", ell="Frame: “It is ___ o’clock.”", tier2="Put number cards on the clock.", watch="Writing 12. Response: “Which hand is short?”"),
    _gd(intro="In this problem we write 4, 6 and 11.", steps=["4: 1 before 5: IV.", "6: 1 after 5: VI.", "11: 1 after 10: XI."], tools=[TRK()],
        point="★★ Write with the rule.", tell="“Never 4 I's in a row.”", ell="Gesture before and after.", tier2="Copy from the clock face.", watch="Writing IIII. Response: “4 is 1 before 5.”"),
    _gd(intro="In this problem we complete a Roman number track.", steps=["After III comes 4: IV.", "After V comes 6: VI."], tools=[TRK([4, 6])],
        point="★★ Order the numerals.", tell="“Count: 1, 2, 3, 4 ...”", ell="Count aloud with the track.", tier2="Write the numbers under the cards first.", watch="Writing IIII. Response: “4 is IV.”"),
    _gd(intro="In this problem we read half past on a Roman clock.", steps=["Minute hand on VI: half past.", "Hour hand just past XI.", "Circle half past 11."], tools=[CLK("11:30")],
        point="★★ Half past near XII.", tell="“The hour hand is past which number?”", ell="Frame: “It is half past ___.”", tier2="Use a moving clock.", watch="Circling half past 12. Response: “It has not reached XII yet.”"),
    _gd(intro="In this problem we check IIII.", steps=["I can repeat only 3 times.", "4 is 1 before 5: IV.", "Circle False. Write IV."], tools=[TRK()],
        point="★★★ Never four I's.", tell="“How many times can I repeat?”", ell="Frame: “It is false. 4 is IV.”", tier2="Look at the clock: what is at 4?",
        watch="Circling True. Response: “Look at the clock. 4 is IV.”", reveals="Knows the repeat rule. Skip if overloaded."),
    _gd(intro="In this problem we draw half past 4.", steps=["Draw the long hand to VI.", "Draw the short hand halfway between IV and V."], tools=[CLK("4:30")],
        point="★★★ Show half past.", tell="“At half past, the hour hand is halfway.”", ell="Frame: “The minute hand points to VI.”", tier2="Copy from a moving clock.",
        watch="Hour hand on IV exactly. Response: “Half past: halfway to the next number.”", reveals="Places both hands. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we read IX and XI.", steps=["IX: I before X: 9.", "XI: I after X: 11."], tools=[TRK()],
        point="Reads position.", reveals="9 · 11.", ell="Read the prompt aloud.", tier2="Allow the clock face.", watch="11 for IX. Note it for tomorrow."),
    _gd(intro="In this problem we write 4 and 6.", steps=["4: IV.", "6: VI."], tools=[TRK()],
        point="Writes with the rule.", reveals="IV · VI.", ell="Read the prompt aloud.", tier2="Allow the clock face.", watch="IIII for 4. Note it for tomorrow."),
]): p["guide"] = g


# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = str(p.get("guide", "")) + _gd(support=s)
TRKM = lambda m, hide=(): {"k": "numbertrack", "from": 1, "to": 12, "marker": m, "hide": list(hide)}
STRAW = lambda n, how: [f"Build {ROMAN[n]} with straws: {how}.", f"Find {ROMAN[n]} on a Roman clock face.", f"Read the number beside it: {n}."]
LINE = lambda *ns: ["Draw a number line 1 to 12.", "Write the Roman numeral under each number.", "Find " + ", ".join(ROMAN[n] for n in ns) + "."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Set a clock to 4 o'clock.", "Long hand on 12, short hand on 4."], ["Draw a clock.", "Color the short hand red: it points to 4."], "“The long hand on 12 means o'clock.”", [CLK("4:00")]),
    (["Set a clock to 2:30.", "Move the long hand from 12 to 6: half way round."], ["Draw a clock.", "Shade the half from 12 to 6."], "“The long hand on 6 means half past.”", [CLK("2:30")]),
    (["Hold up 10 fingers.", "Fold down 1: 9 fingers."], ["Number track 1 to 12.", "Start on 10. Step back 1: 9."], "“1 less than 10 is 9.”", [TRKM(10)]),
    (["Build I, II, III with 1, 2, 3 straws.", "Make V with 2 straws: 5.", "Put 1 straw before V (IV) and after V (VI)."], LINE(1, 2, 3, 4, 5, 6), "“Before V: take away. After V: add.”", [TRKM(1), CLK("6:00")]),
    (["Make V with straws.", "Put 1 straw on the left: IV. 5 − 1 = 4.", "Move it to the right: VI. 5 + 1 = 6."], ["Draw V.", "Write IV under 4 and VI under 6 on a number line."], "“Same letters, different places.”", [TRKM(4), TRKM(6)]),
    (["Set a Roman clock to 3 o'clock.", "Put the number card 3 next to III."], ["Draw a clock with Roman numerals.", "Write 3 beside III."], "“The short hand points to III: 3 o'clock.”", [CLK("3:00")]),
    (["Build V with straws. Add 2 straws after it: VII.", "Build X. Put 1 straw before it: IX."], LINE(7, 8, 9, 10, 11, 12), "“V and more I's: add. I before X: take away.”", [TRKM(7), CLK("9:00")]),
    (STRAW(3, "3 straws in a row") , ["Draw tally lines: 2 lines is II, 3 lines is III.", "10 has its own letter: X."], "“I repeats up to 3 times.”", [TRKM(2), TRKM(3), TRKM(10)]),
    (["Build X with straws.", "Put 1 straw before X: IX. 10 − 1 = 9.", "Put 1 straw after X: XI. 10 + 1 = 11."], ["Number line 8 to 12.", "Write IX under 9 and XI under 11."], "“I before X is 9. I after X is 11.”", [TRKM(9), TRKM(11)]),
    (["Set a Roman clock to half past 7.", "Long hand on VI. Short hand between VII and VIII."], ["Draw a clock.", "Shade from XII to VI.", "Draw the short hand between VII and VIII."], "“Half past 7: the short hand is half way to VIII.”", [CLK("7:30")]),
    (["Build II with 2 straws, V with 2 straws in a V, X with 2 straws crossed.", "Find each on the Roman clock."], LINE(2, 5, 10), "“I is 1, V is 5, X is 10.”", [TRKM(2), TRKM(5), TRKM(10)]),
    (STRAW(8, "V and 3 straws after it"), ["Draw V and 3 lines.", "5 + 3 = 8."], "“VIII is 5 and 3 more: 8.”", [TRKM(8)]),
    (["Set a Roman clock to 9 o'clock.", "Put the number card 9 next to IX."], ["Draw a clock with Roman numerals.", "Color the short hand pointing to IX."], "“The short hand points to IX: 9 o'clock.”", [CLK("9:00")]),
    (["Make V with straws. Add 1 before: IV. Add 1 after: VI.", "Make X. Add 1 after: XI."], LINE(4, 6, 11), "“4 is 1 before 5. 6 and 11 are 1 after.”", [TRKM(4), TRKM(6), TRKM(11)]),
    (["Lay numeral cards I to VII in a row.", "Count 1, 2, 3 ... at each card.", "Make IV and VI with straws for the gaps."], ["Number track 1 to 7 with 4 and 6 blank.", "Write IV and VI in the gaps."], "“After III comes IV. After V comes VI.”", [TRKM(3, [4, 6])]),
    (["Set a Roman clock to half past 11.", "Long hand on VI. Short hand between XI and XII."], ["Draw a clock. Shade from XII to VI.", "The short hand has not reached XII."], "“Half past 11: the hour hand is past XI, not at XII.”", [CLK("11:30")]),
    (["Build IIII with 4 straws.", "Find 4 on the Roman clock: it shows IV."], ["Draw V and put I before it: IV.", "5 − 1 = 4."], "“I repeats only 3 times. 4 is IV.”", [TRKM(4)]),
    (["Set a Roman clock to half past 4.", "Long hand on VI. Short hand half way between IV and V."], ["Draw the hands on the picture.", "Shade from XII to VI."], "“Half past 4: half way from IV to V.”", [CLK("4:30")]),
    (["Build X with straws.", "1 straw before: IX (9). 1 straw after: XI (11)."], ["Number line 8 to 12 with IX and XI."], "“Before: take away. After: add.”", [TRKM(9), TRKM(11)]),
    (["Build V with straws.", "1 straw before: IV. 1 straw after: VI."], ["Number line 3 to 7 with IV and VI."], "“4 is IV. 6 is VI.”", [TRKM(4), TRKM(6)]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gd(intro="In this box we find 3 × 4.", steps=["3 groups of 4.", "Count in 4s: 4, 8, 12.", "Write 12."],
        point="3 × 4 is 3 groups of 4; counting in 4s 3 times gives 12.", ell="Frame: “3 groups of 4 is ___.”",
        tier2="Use 3 cups of 4 cubes.", watch="Writing 7 (adds). Response: “3 groups of 4. Count in 4s.”",
        tools=[{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}],
        support=dict(concrete=["Make 3 cups of 4 cubes.", "Count in 4s: 12."], visual=["Draw a 3 by 4 array.", "Count in 4s down the rows."],
                     say="“3 fours is 12.”", tools=[{"k": "array", "rows": 3, "cols": 4}])),
    _gd(intro="In this box we count the money.", steps=["Start with the biggest coin: 50.", "Count on 25: 75.", "Count on 10: 85 dirhams."],
        point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
        tier2="Touch each coin as you count on.", watch="Writing 3 (counts coins). Response: “Count the dirhams, not the coins.”",
        tools=[{"k": "coins", "coins": [50, 25, 10], "grade": "Grade 2"}],
        support=dict(concrete=["Lay out play coins: 50, 25, 10 dh.", "Count on: 50, 75, 85."], visual=["Number line 0 to 90.", "Jump 50, 25, 10."],
                     say="“85 dirhams.”", tools=[{"k": "coins", "coins": [50, 25, 10], "grade": "Grade 2"}])),
    _gd(intro="In this box we find the perimeter of a rectangle.", steps=["Write each side: 5, 3, 5, 3.", "Add: 5 + 5 = 10, 3 + 3 = 6.", "10 + 6 = 16 cm."],
        point="The perimeter is the distance all the way around, so we add all 4 sides, not only the 2 we see.", ell="Frame: “The perimeter is ___ cm.”",
        tier2="Trace the 4 sides with a finger and say each length.", watch="Writing 8 (only 2 sides). Response: “Go all the way around: 4 sides.”",
        tools=[{"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 16}, {"k": "grid", "cols": 7, "rows": 5}],
        support=dict(concrete=["Make the rectangle with a 16 cm string.", "Measure each side: 5, 3, 5, 3."], visual=["Draw the rectangle on cm grid paper.", "Write a length on every side and add."],
                     say="“Around the outside: 16 cm.”", tools=[{"k": "grid", "cols": 7, "rows": 5}])),
    _gd(intro="In this box we find 56 + 37.", steps=["Add the tens: 50 + 30 = 80.", "Add the ones: 6 + 7 = 13.", "80 + 13 = 93."],
        point="13 ones is 1 ten and 3 ones, so the tens grow to 9: 93.", ell="Frame: “56 + 37 = ___.”",
        tier2="Build both with base 10; swap 10 cubes for a rod.", watch="Writing 813. Response: “13 ones is 1 ten and 3 ones.”",
        tools=[{"k": "column", "op": "+", "a": 56, "b": 37}, {"k": "numberline", "from": 50, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[56, 86, "+30"], [86, 93, "+7"]]}],
        support=dict(concrete=["Build 56 and 37 with rods and cubes.", "Swap 10 cubes for a rod.", "Count 9 rods and 3 cubes: 93."], visual=["Open number line from 56.", "Jump +30 to 86, then +7 to 93."],
                     say="“10 ones make a new ten.”", tools=[{"k": "bundles", "tens": 9, "ones": 3}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Roman numerals are not in the Common Core (K-8)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['75 dirhams', '85 dirhams', '95 dirhams'], answer='85 dirhams', correct_when='Points to or taps 85 dirhams: 85 dirhams', tool={'k': 'coins', 'coins': [50, 25, 10], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cm (the number cards): 16 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 20, 'start': 0, 'end': 16}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 + 37 with your number cards.', choices=[92, 93, 94], answer=93, correct_when='Shows 93 (the number cards): 93', tool={'k': 'numberline', 'from': 50, 'to': 100, 'step': 10, 'labels': 'all', 'open': True, 'jumps': [[56, 86, '+30'], [86, 93, '+7']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt="Show the card: 4 o'clock or half past 4?", choices=["4 o'clock", 'half past 4'], answer="4 o'clock", correct_when="Shows 4 o'clock: 4 o'clock", tool={'k': 'clock', 'time': '4:00'}),
        dict(mode='hold_up', card='word', prompt="Show the card: 2 o'clock or half past 2?", choices=["2 o'clock", 'half past 2'], answer='half past 2', correct_when='Shows half past 2: half past 2', tool={'k': 'clock', 'time': '2:30'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the numbers.', frame='They are ___, ___, ___, ___.', correct_when='Says them (or points to them): 1, 2, 3, 4, 5, 6', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 and ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 4 · 6', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=["2 o'clock", "3 o'clock", "4 o'clock"], answer="3 o'clock", correct_when="Points to or taps 3 o'clock: 3 o'clock", tool={'k': 'clock', 'time': '3:00'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the numbers.', frame='They are ___, ___, ___, ___.', correct_when='Says them (or points to them): 7, 8, 9, 10, 11, 12', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='say', prompt='Tell me your answer.', frame='___ is III.', correct_when='Says it (or points while the adult says it): II, III, X', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='point', prompt='Point to the Roman numeral for 9.', correct_when='Points to IX', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['half past 6', 'half past 7', 'half past 8'], answer='half past 7', correct_when='Points to or taps half past 7: half past 7', tool={'k': 'clock', 'time': '7:30'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says them (or points to them): 2, 5, 10', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=["8 o'clock", "9 o'clock", "10 o'clock"], answer="9 o'clock", correct_when="Points to or taps 9 o'clock: 9 o'clock", tool={'k': 'clock', 'time': '9:00'}),
        dict(mode='say', prompt='Tell me your answer.', frame='IV, VI, ___.', correct_when='Says it (or points while the adult says it): IV, VI, XI', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='say', prompt='Tell me your answer.', frame='IV and ___.', correct_when='Says it (or points while the adult says it): IV and VI', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': [4, 6]}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['half past 10', 'half past 11', 'half past 12'], answer='half past 11', correct_when='Points to or taps half past 11: half past 11', tool={'k': 'clock', 'time': '11:30'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False · 4 = IV', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='build', prompt='Use the clock to show half past 4.', correct_when='Builds it: Minute hand to VI. Hour hand halfway between IV and V.', tool={'k': 'clock', 'time': '4:30'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '9 and ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 9 · 11', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): IV · VI', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'hide': []}),
    ],
})

# g2-sheet-pictures (5 Dec): every clock face at least 4.5 cm across on paper, also in a picture of 2 or 4 clocks (defs/_pic_size.py).
from defs._pic_size import clock_faces_on_paper as _faces  # noqa: E402
_faces(L, 45)
