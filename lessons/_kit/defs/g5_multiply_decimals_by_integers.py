"""G5 · Multiply decimals by integers.
Sources: WRM Y6 Spring Block 3 (Decimals) Step 7 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: place value charts (ones, tenths, hundredths) with equal groups of
counters and exchanges, and column multiplication on squared paper with the decimal points lined up."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._g5_w09 import dpv, colmul
import svg

OT = ("Ones", "Tenths")

L = dict(
    id="G5_Multiply_decimals_by_integers", warm_h=30, check_h=44,
    tools=["pvchart", "counters", "grid"],
    grade="Grade 5",
    title="Multiply decimals by integers",
    ican="I can multiply a decimal by a whole number using counters or the column method, exchanging 10 tenths for 1 one.",
    ccss="5.NBT.B.7",
    wrm="WRM Year 6 · Spring Block 3 · Step 7",
    warm_domains=["Fractions", "Measurement", "Patterns", "Time"],
    warm=[
        dict(low=dict(q=f'Order from smallest to largest.<p class="big">½ &nbsp; ⅓ &nbsp; ¼</p><p class="frame">{SBOX} {SBOX} {SBOX}</p>', a="¼, ⅓, ½", slide="Order from smallest to largest: ½, ⅓, ¼"),
             high=dict(q=f'Order from smallest to largest.<p class="big">⅔ &nbsp; ⅝ &nbsp; ¾</p><p class="frame">{SBOX} {SBOX} {SBOX}</p>', a="⅝, ⅔, ¾ (⅝ is 3/8 from 1, ⅔ is 1/3 from 1, ¾ is 1/4 from 1)", slide="Order from smallest to largest: ⅔, ⅝, ¾")),
        dict(low=dict(q=f'<p class="frame">30 in = {SBOX} ft {SBOX} in</p>', a="2 ft 6 in", slide="30 in = ___ ft ___ in"),
             high=dict(q=f'<p class="frame">3 yd − 4 ft = {SBOX} ft</p>', a="5 ft (3 yd = 9 ft)", slide="3 yd − 4 ft = ___ ft")),
        dict(low=dict(q=f'Rule: add 8.<p class="big">14, 22, 30, {BOX}</p>', a="38", slide="Rule: add 8. 14, 22, 30, ___"),
             high=dict(q=f'Rule: add 5. Start at 3.<p class="big">3, 8, 13, 18, …</p>Will 40 be in the pattern?{yes_no()}', a="No. Every number ends in 3 or 8.", slide="Rule: add 5. Start at 3: 3, 8, 13, 18, … Will 40 be in the pattern?")),
        dict(low=dict(q=f'It is 4:35 p.m. Dinner is in 50 minutes. What time is dinner?<p class="frame">{SBOX} p.m.</p>', a="5:25 p.m.", slide="It is 4:35 p.m. Dinner is in 50 minutes. What time is dinner?"),
             high=dict(q=f'A game starts at 11:48 a.m. and ends at 2:15 p.m. How long is it?<p class="frame">{SBOX} hours {SBOX} minutes</p>', a="2 hours 27 minutes", slide="A game starts at 11:48 a.m. and ends at 2:15 p.m. How long is it?")),
    ],
    prereq=[
        dict(q=f'<p class="big">28 × 3 = {BOX}</p>', a="84", slide="28 × 3 = ___"),
        dict(q=f'<p class="frame">10 tenths = {SBOX} one</p>', a="1", slide="10 tenths = ___ one"),
        dict(q=f'<p class="frame">0.4 = {SBOX} tenths</p>', a="4", slide="0.4 = ___ tenths"),
    ],
    intro=dict(
        vocab=[("integer", "a whole number: 0, 1, 2, 3 …"), ("tenth", "0.1: one whole split into 10"),
               ("exchange", "swap 10 tenths for 1 one")],
        svg=dpv([0, 4], cols=OT, groups=3, per_row=4, cw=170, gap=34, r=15, labels="0.4 × 3 = 12 tenths = 1.2"),
        rule="Multiply each column. If a column has 10 or more, exchange 10 tenths for 1 one (or 10 hundredths for 1 tenth). Keep the decimal points in line.",
        stem="___ groups of ___ is ___.",
    ),
    ido=[
        dict(prompt="Work out 0.6 × 4. Exchange 10 tenths for 1 one.",
             svg=dpv([0, 6], cols=OT, groups=4, per_row=6, cw=220, gap=32, r=14),
             work=S("0.6 × 4 = □ tenths = □"), a="24 tenths = 2.4",
             notes="DO: Make 4 rows of 6 tenths. SAY: “4 groups of 6 tenths is 24 tenths.” Ring 10 tenths, then 10 more: “Exchange each 10 tenths for 1 one.” Move 2 ones in. “2 ones and 4 tenths: 2.4.” “6 × 4 = 24, and tenths × 4 are still tenths.”"),
        dict(prompt="Work out 2.4 × 3.",
             svg=dpv([2, 4], cols=OT, groups=3, per_row=4, cw=180, gap=34, r=15),
             work=S("2.4 × 3 = □"), a="7.2",
             notes="THINK ALOUD: “3 groups of 2 ones is 6 ones. 3 groups of 4 tenths is 12 tenths.” Ring 10 tenths: “Exchange for 1 one. Now 7 ones and 2 tenths.” Write 7.2. “Estimate: 2 × 3 = 6, 3 × 3 = 9. 7.2 is between.”"),
        dict(prompt="Use the column method. Work out 2.83 × 3.",
             svg=colmul("2.83", "3"),
             work=S("2.83 × 3 = □"), a="8.49",
             notes="SAY: “Line up the points. Start with the smallest column.” “3 hundredths × 3 = 9 hundredths. 8 tenths × 3 = 24 tenths: write 4, exchange 2 to the ones. 2 ones × 3 = 6, plus 2 = 8.” “The point drops straight down: 8.49.”"),
    ],
    wedo=[
        dict(prompt="7 × 6 = 42. Use it to work out 0.6 × 7 and 0.06 × 7.",
             work=S("0.6 × 7 = □", "0.06 × 7 = □"), a="4.2 and 0.42",
             notes="ASK: “7 groups of 6 tenths is how many tenths?” 42 tenths = 4.2. “7 groups of 6 hundredths?” 42 hundredths = 0.42. “Same digits. The column tells the value.”"),
        dict(prompt="Alex runs 3.3 km every day for 3 days. How far does Alex run in all?",
             svg=dpv([3, 3], cols=OT, groups=3, cw=160, gap=34, r=15),
             work=S("3.3 × 3 = □ km"), a="9.9 km",
             notes="ASK: “What do we multiply?” 3.3 × 3. Partners count: 9 ones, 9 tenths. “No exchange: 9.9 km.” Estimate: 3 × 3 = 9."),
        dict(prompt="Use the column method. Work out 4.01 × 6.",
             svg=colmul("4.01", "6"),
             work=S("4.01 × 6 = □"), a="24.06",
             notes="ASK: “1 hundredth × 6?” 6 hundredths. “0 tenths × 6?” 0: write it, it holds the place. “4 ones × 6?” 24. 24.06, not 24.6."),
        dict(prompt="213 × 4 = 852. Use it to work out 21.3 × 4 and 2.13 × 4.",
             work=S("21.3 × 4 = □", "2.13 × 4 = □"), a="85.2 and 8.52",
             notes="ASK: “21.3 is 213 ÷ 10. So the answer is 852 ÷ 10.” 85.2. Then 2.13 is 213 ÷ 100: 8.52. Cold call: “Estimate 2.13 × 4.” About 8, so 8.52 makes sense."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the counters. Work out 0.7 × 2.",
             svg=dpv([0, 7], cols=OT, groups=2, per_row=4, cw=170, gap=34, r=15),
             work=S("0.7 × 2 = □"), a="1.4"),
        dict(stars=1, prompt="Use the counters. Work out 3.2 × 3.",
             svg=dpv([3, 2], cols=OT, groups=3, cw=160, gap=34, r=15),
             work=S("3.2 × 3 = □"), a="9.6"),
        dict(stars=1, prompt="8 × 3 = 24. Use it to work out 0.08 × 3.",
             work=S("0.08 × 3 = □"), a="0.24"),
        dict(stars=2, prompt="Use the column method. Work out 4.86 × 4.",
             svg=colmul("4.86", "4"),
             work=S("4.86 × 4 = □"), a="19.44"),
        dict(stars=2, prompt="Use the column method. Work out 2.09 × 6.",
             svg=colmul("2.09", "6"),
             work=S("2.09 × 6 = □"), a="12.54"),
        dict(stars=2, prompt="Work out.",
             work=S("5.2 × 4 = □", "14.3 × 3 = □", "6 × 9.1 = □"), a="20.8, 42.9, 54.6"),
        dict(stars=3, prompt="Amir says: “34 × 4 = 136. Then I multiply by 10, so 3.4 × 4 = 1,360.” Is Amir correct? Explain.",
             svg=svg.speech("Amir", "3.4 × 4 = 1,360", 230),
             work=yes_no() + f'<p class="frame">3.4 × 4 = {SBOX}</p>' + lines(1),
             a="No. 3.4 is 34 ÷ 10, so the answer is 136 ÷ 10 = 13.6. Estimate: 3 × 4 = 12, so 1,360 is far too big."),
        dict(stars=3, prompt="A jar of dates has a mass of 3.25 kg. A shop has 4 jars. What is the total mass?",
             work=S("3.25 × 4 = □ kg"), a="13 kg (13.00)"),
    ],
    exit=[
        dict(wide=True, prompt="Use the column method. Work out 4.3 × 4.",
             svg=colmul("4.3", "4"), work=S("4.3 × 4 = □"), a="17.2"),
        dict(wide=True, prompt="5 × 3 = 15. Use it to work out 0.5 × 3 and 0.05 × 3.",
             work=S("0.5 × 3 = □", "0.05 × 3 = □"), a="1.5 and 0.15"),
    ],
)

# ---------- Guide D (Y6 Spr B3 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 7 · Multiply decimals by integers"
L["guide_url"] = "https://drive.google.com/file/d/1eMtkSf6Tsx0NidiwA-9RSnyZArWjJN01/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To multiply a decimal by a whole number, multiply each column and exchange 10 tenths for 1 one (or 10 hundredths for 1 tenth): “___ groups of ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> 16 tenths is not “.16”: it is 1 one and 6 tenths. Keep the points in line, and estimate first (3.4 × 4 is about 12).</div>
<h4>Key model</h4><p>Counters in equal groups on a place value chart → column method on squared paper.</p>
<h4>Avoid</h4><p>Multiplying as whole numbers and then guessing where the point goes (Amir: 34 × 4 = 136, then × 10 = 1,360). Treating the ones and the tenths as two whole numbers (3.4 × 4 = 12.16). “Count the decimal places” as a rule with no meaning behind it.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, measurement, patterns, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>28 × 3 = 84 (whole-number column method).</li><li>10 tenths = 1 one.</li><li>0.4 = 4 tenths.</li></ul>
<div class="dnm"><b>Gate:</b> if exchanging 10 tenths for 1 one is not secure, do it with counters first. The column method only records the exchange.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>integer</b> = a whole number</li><li><b>tenth</b> = 0.1</li><li><b>exchange</b> = swap 10 tenths for 1 one</li></ul>
<h4>Routine</h4><p>Estimate → make equal groups (or set out the column) → multiply each column, smallest first → exchange 10 for 1 → check against the estimate.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0.6 × 4 = 24 tenths = 2.4 (counters, exchange).</li><li>2.4 × 3 = 7.2 (ones and tenths, exchange).</li><li>2.83 × 3 = 8.49 (column method).</li></ol>
<h4>Watch for</h4><ul><li><b>0.24 for 0.6 × 4:</b> “Tenths × 4 are still tenths. 24 tenths = 2.4.”</li><li><b>No exchange (6.12):</b> “12 tenths. Can we make a one?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A estimates. Partner B works it out and says “___ groups of ___ is ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>24.6 for 4.01 × 6:</b> “0 tenths × 6 = 0 tenths. Write the 0.”</li><li><b>852 for 21.3 × 4:</b> “Estimate: 20 × 4 = 80.”</li></ul>
<h4>If stuck</h4><p>Back to counters: make the groups, then exchange.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters, place value charts and squared paper on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: counters with one exchange and one column method. Leave the mixed set and ★★★ until the exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4.3 × 4 = 17.2. Shows: column method with an exchange.</li><li>0.5 × 3 = 1.5 and 0.05 × 3 = 0.15. Shows: uses a known fact and place value.</li></ul>
<h4>Show call</h4><p>Noor writes 2.5 × 3 = 75. “Estimate first. Where is the point?” (7.5)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ groups of ___ is ___.” “___ tenths is ___ ones and ___ tenths.”</p><h4>Support</h4><p>Place value chart (ones, tenths, hundredths), counters, squared paper.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="Whole-number column method.", say="“8 × 3 = 24: write 4, exchange 2 tens.”",
        ell="Frame: “28 times 3 is ___.”", tier2="Base 10 blocks: 3 groups of 28.",
        watch="Writing 64 (no exchange added). “Add the 2 tens you exchanged.”",
        stuck="Gate: if 2-digit × 1-digit is weak, practice it before decimals."),
    _gd(point="10 tenths make 1 one.", say="“Ten tenths: one whole.”",
        ell="Frame: “10 tenths is ___ one.”", tier2="10 tenth counters swapped for 1 one counter.",
        watch="Writing 10 or 0.10. “Count 10 tenth counters. Swap them for a one.”"),
    _gd(point="Read a decimal in tenths.", say="“0.4 is 4 tenths.”",
        ell="Frame: “0.4 is ___ tenths.”", tier2="Place value chart with counters.",
        watch="Writing 40. “The 4 is in the tenths column.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Multiplying a decimal by a whole number is equal groups. Multiply each column and exchange 10 for 1.",
                       ell="Pre-teach 3 words: integer, tenth, exchange. Show “3 groups of 0.4” with counters.",
                       student="“___ groups of ___ is ___.” Choral, partner, alone.",
                       tier2="Counters and a place value chart on the desk. Estimate with whole numbers first.")
for p, g in zip(L["ido"], [
    _gd(point="24 tenths = 2.4: exchange 20 tenths for 2 ones.", say="“4 groups of 6 tenths is 24 tenths.”",
        student="“4 groups of 6 tenths is 24 tenths, which is 2.4.”",
        steps="1. 4 groups of 6 tenths. 2. 24 tenths. 3. Exchange 20 tenths for 2 ones. 4. 2.4.",
        ell="Frame: “___ tenths is ___ ones and ___ tenths.”", tier2="Counters: ring each 10 tenths.",
        watch="Writing 0.24. “Tenths × 4 are tenths: 24 tenths, not 24 hundredths.”"),
    _gd(point="Ones and tenths with one exchange: 7.2.", say="“12 tenths: exchange 10 for 1 one.”",
        student="“3 groups of 2.4 is 7.2.”",
        steps="1. 2 ones × 3 = 6 ones. 2. 4 tenths × 3 = 12 tenths. 3. Exchange 10 tenths: 7 ones, 2 tenths. 4. 7.2.",
        ell="Frame: “12 tenths is ___ one and ___ tenths.”", tier2="Counters on the chart.",
        watch="Writing 6.12. “Can you make a one from 12 tenths?”"),
    _gd(point="Column method: points in line, exchange: 8.49.", say="“Start with the smallest column.”",
        student="“2.83 times 3 is 8.49.”",
        steps="1. 3 × 3 hundredths = 9. 2. 8 × 3 tenths = 24: write 4, exchange 2. 3. 2 × 3 + 2 = 8. 4. 8.49.",
        ell="Point to each column as you say its name.", tier2="Squared paper; one digit per square.",
        watch="Writing 6.249 (no exchange). “24 tenths: write 4, carry 2 ones.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Use a known fact: 42 tenths, 42 hundredths.", say="“7 groups of 6 tenths?”",
        ell="Frame: “7 groups of 6 tenths is ___ tenths.”", tier2="Counters for 0.6 × 7 only.",
        watch="Writing 42 for 0.6 × 7. “42 tenths, not 42 ones.”"),
    _gd(point="A problem in context: 3.3 × 3 = 9.9 km.", say="“What do we multiply? Estimate first.”",
        ell="Teach “every day for 3 days” = 3 groups.", tier2="Counters on the chart.",
        watch="Adding (6.3 km). “3 days: 3 groups of 3.3.”"),
    _gd(point="A zero in the tenths: 24.06.", say="“0 tenths × 6?”",
        ell="Frame: “0 times 6 is ___.”", tier2="Squared paper; write each digit in its square.",
        watch="Writing 24.6. “Hold the tenths with 0.”"),
    _gd(point="Use 213 × 4 = 852 and place value.", say="“21.3 is 213 ÷ 10.”",
        ell="Frame: “21.3 is 213 divided by ___.”", tier2="Estimate each one first.",
        watch="Writing 852 or 8.52 for 21.3 × 4. “Estimate: about 20 × 4 = 80.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Counters: 14 tenths = 1.4.",
        steps="1. 2 groups of 7 tenths. 2. 14 tenths. 3. Exchange 10 tenths for 1 one. 4. 1.4.",
        tell="“Count all the tenths. Can you make a one?”",
        ell="Frame: “2 groups of 0.7 is ___.”", tier2="Counters on the chart.",
        watch="Writing 0.14. “14 tenths, not 14 hundredths.”"),
    _gd(point="Counters, no exchange: 9.6.",
        steps="1. 3 ones × 3 = 9 ones. 2. 2 tenths × 3 = 6 tenths. 3. 9.6.",
        tell="“Count the ones. Then count the tenths.”",
        ell="Frame: “3 groups of 3.2 is ___.”", tier2="Counters on the chart.",
        watch="Writing 9.06. “6 tenths: tenths column.”"),
    _gd(point="Known fact: 24 hundredths = 0.24.",
        steps="1. 8 × 3 = 24. 2. 8 hundredths × 3 = 24 hundredths. 3. 0.24.",
        tell="“What is 8 hundredths times 3?”",
        ell="Frame: “3 groups of 8 hundredths is ___ hundredths.”", tier2="Hundredth counters.",
        watch="Writing 2.4. “Hundredths × 3 are hundredths.”"),
    _gd(point="★★ Column method, two exchanges: 19.44.",
        steps="1. 6 × 4 = 24 hundredths: 4, exchange 2. 2. 8 × 4 + 2 = 34 tenths: 4, exchange 3. 3. 4 × 4 + 3 = 19. 4. 19.44.",
        tell="“Start with the hundredths. Write the exchange small.”",
        ell="Say the column name each time.", tier2="Squared paper with the columns labeled.",
        watch="Forgetting the exchanges (16.24). “Did you add the 2 and the 3?”"),
    _gd(point="★★ Column method with a 0 in the tenths: 12.54.",
        steps="1. 9 × 6 = 54 hundredths: 4, exchange 5. 2. 0 × 6 + 5 = 5 tenths. 3. 2 × 6 = 12. 4. 12.54.",
        tell="“0 tenths, plus the 5 you exchanged.”",
        ell="Frame: “0 times 6 is 0, plus ___.”", tier2="Squared paper.",
        watch="Writing 12.054 or 12.4. “One digit in each column.”"),
    _gd(point="★★ A mixed set: 20.8, 42.9, 54.6.",
        steps="1. Estimate. 2. Multiply each column. 3. Exchange. 4. Check against the estimate.",
        tell="“6 × 9.1 is the same as 9.1 × 6.”",
        ell="Read each one aloud first.", tier2="Column method on squared paper.",
        watch="Writing 546 for 6 × 9.1. “Estimate: 6 × 9 = 54.”"),
    _gd(point="★★★ Amir multiplied by 10 instead of dividing by 10: 13.6.",
        steps="1. 34 × 4 = 136. 2. 3.4 is 34 ÷ 10. 3. So the answer is 136 ÷ 10 = 13.6. 4. Check: 3 × 4 = 12.",
        tell="“Is 3.4 bigger or smaller than 34? So is the answer.”",
        ell="Frame: “Amir is not correct because ___.”", tier2="Counters: 4 groups of 3.4.",
        watch="Agreeing with Amir, or writing 12.16. “Estimate: 3.4 × 4 is a bit more than 12.”", reveals="Links 34 × 4 to 3.4 × 4 by place value. Skip if overloaded."),
    _gd(point="★★★ 3.25 × 4 = 13 kg.",
        steps="1. 4 jars: × 4. 2. 5 × 4 = 20 hundredths: 0, exchange 2. 3. 2 × 4 + 2 = 10 tenths: 0, exchange 1. 4. 3 × 4 + 1 = 13. 5. 13.00 = 13 kg.",
        tell="“The zeros at the end: does 13.00 kg equal 13 kg?”",
        ell="Teach “total mass” = all the jars together.", tier2="Squared paper; estimate 3 × 4 = 12.",
        watch="Writing 12.820 (no exchanges). “20 hundredths: write 0, exchange 2 tenths.”", reveals="Exchanges across two columns. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="4.3 × 4 = 17.2.", reveals="Column method with one exchange.",
        ell="Read it aloud.", tier2="Squared paper allowed. No other help.",
        watch="16.12 or 172. Note it: re-teach the exchange with counters."),
    _gd(point="0.5 × 3 = 1.5 and 0.05 × 3 = 0.15.", reveals="Uses a known fact and place value.",
        ell="Read it aloud: “5 tenths times 3.”", tier2="Allow a place value chart.",
        watch="0.15 for both, or 15. Note it: re-teach tenths and hundredths."),
]): p["guide"] = g


# ---------- Upgrade (year batch yb25, 24 Nov rules): 4 spaced warm-up boxes, student lines, test formats (true or
# false, multiple choice), a multi-step mass problem with grid paper beside it, landscape answer boxes.
from defs._yb25 import up, mc, tf_rows, split_frames
FR = lambda t: f'<p class="frame">{t}</p>'
L["youdo"][2] = dict(stars=1, wide=True, prompt="Circle True or False.",
                     work=tf_rows("0.08 × 3 = 0.24", "0.6 × 7 = 42", "1.5 × 2 = 3"),
                     a="True (8 × 3 = 24 hundredths), False (0.6 × 7 = 4.2), True (15 tenths × 2 = 30 tenths)",
                     guide=_gd(point="★ Use the whole-number fact, then keep the place value: 6 tenths × 7 = 42 tenths = 4.2.",
                               steps="1. Find the fact: 6 × 7 = 42. 2. Say it in tenths: 42 tenths. 3. 42 tenths = 4.2. 4. Compare and circle.",
                               tell="“Estimate: 0.6 × 7 is less than 7.”",
                               ell="Frame: “___ tenths × 7 = ___ tenths.”", tier2="Place value counters: 7 groups of 6 tenths, exchange 10 tenths for 1.",
                               watch="Circling True for 0.6 × 7 = 42. Response: “Is 42 less than 7? Say it in tenths.”"))
L["youdo"][5] = dict(stars=2, prompt="Find 5.2 × 4. Circle the answer.", work=mc(["20.8", "2.08", "208", "20.08"]), a="a) 20.8",
                     guide=_gd(point="★★ 52 × 4 = 208, and 5.2 has 1 decimal place: 20.8. Estimate: 5 × 4 = 20.",
                               steps="1. Estimate: 5 × 4 = 20. 2. 52 × 4 = 208. 3. 1 decimal place: 20.8. 4. Circle a).",
                               tell="“Estimate first. Which choice is about 20?”", ell="Read the choices aloud. Frame: “5.2 × 4 = ___.”",
                               tier2="Column method on squared paper, points lined up.",
                               watch="Circling 20.08 or 208. Response: “Is it about 20? How many decimal places?”"))
L["youdo"][7] = dict(stars=3, prompt="A jar of dates has a mass of 3.25 kg. A shop has 4 jars and 1 bag of rice of 2.5 kg. Find the total mass.",
                     work=FR(f"4 jars: {BOX} kg") + FR(f"Total: {BOX} kg"), multistep=True,
                     a="3.25 × 4 = 13 kg. 13 + 2.5 = 15.5 kg",
                     guide=_gd(point="★★★ Two steps: multiply for the 4 jars (3.25 × 4 = 13.00 kg), then add the rice: 15.5 kg.",
                               steps="1. 3.25 × 4: 5 × 4 = 20 hundredths, exchange. 2. 13.00 kg. 3. 13 + 2.5 = 15.5 kg.",
                               tell="“2 steps: the jars first. Then add the rice.”",
                               ell="Teach “mass” and “total”. Frame: “The total mass is ___ kg.”",
                               tier2="Column method for step 1. A bar model: 4 equal parts, then 2.5 more.",
                               watch="Writing 13.00 then stopping, or 3.25 × 5. Response: “Is the rice a jar? Add it last.”",
                               reveals="Multi-step problem with decimal × integer."))
up(L,
   warm4=[
       dict(q='<p class="big">7 × 7 =</p>', a="49", slide="7 × 7 = ___", strand="Multiply", when="fluency", calc=True),
       dict(q=f'Find 0.45 × 10.<p class="frame">{BOX}</p>', a="4.5", slide="0.45 × 10 = ___", strand="Decimals", when="last week"),
       dict(q='<p class="big">47 × 36 =</p>', a="1,692", slide="47 × 36 = ___", strand="Multiply", when="last month", calc=True),
       dict(q=f'How many minutes are in 2 hours?<p class="frame">{BOX} minutes</p>', a="120 minutes",
            slide="How many minutes are in 2 hours?", strand="Time", when="last term"),
   ],
   student_intro="In this lesson we will multiply decimals by whole numbers. We exchange 10 tenths for 1 one.",
   strands=["multiply facts", "decimals", "multiply", "time"],
   tier2="Read each box aloud. Allow a multiplication chart, a place value chart, grid paper and a clock.",
   learn_intro="In this part we learn 3 words: integer, tenth and exchange.",
   prereq=["In this problem we multiply a 2-digit number.", "In this problem we exchange 10 tenths.",
           "In this problem we write a decimal in tenths."],
   ido=["In this problem we multiply 0.6 by 4 with counters.", "In this problem we multiply 2.4 by 3.",
        "In this problem we multiply 2.83 by 3 in columns."],
   wedo=["In this problem we use 7 × 6 to multiply decimals.", "In this problem we find how far Alex runs.",
         "In this problem we multiply 4.01 by 6 in columns.", "In this problem we use 213 × 4 to multiply decimals."],
   youdo=["In this problem we multiply 0.7 by 2 with counters.", "In this problem we multiply 3.2 by 3 with counters.",
          "In this problem we decide true or false.", "In this problem we multiply 4.86 by 4.",
          "In this problem we multiply 2.09 by 6.", "In this problem we choose the answer to 5.2 × 4.",
          "In this problem we check what Amir says.", "In this problem we find the total mass."],
   exit=["In this problem we multiply 4.3 by 4.", "In this problem we use 5 × 3 to multiply decimals."])
split_frames(L)
L["prereq"][2]["q"] = f'<p class="frame">0.4 =</p><p class="frame">{BOX} tenths</p>'
