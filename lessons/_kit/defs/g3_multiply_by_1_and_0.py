"""Grade 3 · Multiply by 1 and 0.
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 11 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Groups of 1: the product is the number of groups
(a × 1 = a, either order). Groups of 0: the product is 0 (a × 0 = 0). A 1 in a chain changes nothing. Pictures are our
own: plates with 1 or 0 strawberries, empty vases, digit cards. CCSS test item (3.OA.B.5, OA Q8): "Find b. Do not
work it out." with the zero property (37 × b = 0) and the associative property ((3 × 6) × 8 = b × (6 × 8)). Test
formats: multiple choice, "circle all that apply", True / False with "Explain". Year build yb74."""
import svg
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, calc, mc, cq, T, INK, RED, nc)

MCH = lambda c: {"k": "multchart", "col": c}
EQG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
ARR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}


# ---------------------------------------------------------------- pictures (this lesson only)
def plates(n, each, per=6, rx=70, ry=32, gap=24):
    """n plates seen from the side (white ovals with a blue rim), each with `each` red strawberries (0 = empty)."""
    b = ""
    pw = 2 * rx + gap
    for k in range(n):
        r_, c_ = divmod(k, per)
        cx, cy = 6 + rx + c_ * pw, 6 + 40 + ry + r_ * (2 * ry + 60)
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#eef6fc" stroke="#4f8fcc" stroke-width="3"/>'
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * 0.62:.1f}" ry="{ry * 0.55:.1f}" fill="none" stroke="#9ecbe8" stroke-width="2"/>'
        for j in range(each):
            x = cx + (j - (each - 1) / 2) * 36
            b += (f'<path d="M{x - 13},{cy - 18} Q{x},{cy - 26} {x + 13},{cy - 18} Q{x + 12},{cy + 2} {x},{cy + 8} Q{x - 12},{cy + 2} {x - 13},{cy - 18}Z" '
                  f'fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
                  f'<path d="M{x - 8},{cy - 22} L{x},{cy - 30} L{x + 8},{cy - 22}" fill="none" stroke="#3f9b3a" stroke-width="4"/>')
    rows = (n + per - 1) // per
    return nc(svg._svg(12 + min(n, per) * pw - gap, 12 + 40 + rows * (2 * ry + 60) - 60 + 2 * ry, b))


def vases(n, w=56, h=74, gap=22):
    """n empty vases in a row."""
    b = ""
    for k in range(n):
        x = 6 + k * (w + gap)
        b += (f'<path d="M{x},{6} L{x + w},{6} L{x + w - 12},{6 + h} L{x + 12},{6 + h} Z" fill="#a9d18e" stroke="{INK}" stroke-width="2.4"/>'
              f'<ellipse cx="{x + w / 2}" cy="8" rx="{w / 2}" ry="7" fill="#7fb36a" stroke="{INK}" stroke-width="2"/>')
    return nc(svg._svg(12 + n * (w + gap) - gap, h + 14, b))


def cards(digits, w=74, h=92, fs=50, gap=16, per=3):
    """digit cards in a row."""
    b = ""
    for k, d in enumerate(digits):
        r_, c_ = divmod(k, per)
        x, y = 6 + c_ * (w + gap), 6 + r_ * (h + gap)
        b += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="white" stroke="{INK}" stroke-width="3"/>'
              + T(x + w / 2, y + h / 2 + fs * 0.36, str(d), fs))
    rows = (len(digits) + per - 1) // per
    return nc(svg._svg(12 + min(len(digits), per) * (w + gap) - gap, rows * (h + gap) - gap + 12, b))


WARM4 = [
    calc("8 × 3 =", "24", "Multiplication facts", "fluency"),
    calc("56 + 27 =", "83", "Add 2-digit numbers", "last week"),
    calc("503 − 128 =", "375", "Subtract 3-digit numbers", "last month"),
    dict(q=big("Round 238 to the nearest 100.") + big("{B}"), a="200", slide="Round 238 to the nearest 100.", strand="Rounding",
         when="last term", calc=False),
]


def _one_and_none():
    """4 plates with 1 strawberry (4 × 1 = 4) over 4 empty plates (4 × 0 = 0): both rules of the lesson in one picture"""
    inner = lambda pic: pic[pic.index(">") + 1:pic.rindex("</svg>")]
    words = lambda y, t: f'<text x="665" y="{y}" font-family="Andika, sans-serif" font-weight="700" font-size="44">{t}</text>'
    return nc(svg._svg(860, 260, f'<g transform="translate(0,-10)">{inner(plates(4, 1))}</g>{words(82, "4 × 1 = 4")}'
                                 f'<g transform="translate(0,130)">{inner(plates(4, 0))}</g>{words(222, "4 × 0 = 0")}'))


L = dict(
    id="G3_Multiply_by_1_and_0", warm_h=30, check_h=46,
    tools=["equalgroups", "array", "multchart", "counters"],
    grade="Grade 3",
    title="Multiply by 1 and 0",
    ican="I can multiply by 1 and by 0.",
    ccss="3.OA.B.5",
    wrm="WRM Year 4 · Autumn Block 4 · Step 11",
    prereq=[
        calc("4 × 3 =", "12", "Multiplication facts", "check"),
        dict(q=big("12 + 0 = {B}"), a="12", slide="12 + 0 = ___"),
        dict(q=big("12 + 1 = {B}"), a="13", slide="12 + 1 = ___"),
    ],
    intro=dict(
        vocab=[("factor", "a number we multiply"), ("product", "the answer when we multiply"), ("zero", "0, none")],
        svg=_one_and_none(),
        rule="Any number × 1 = the same number. Any number × 0 = 0.",
        stem="___ lots of 1 = ___. ___ lots of 0 = 0.",
    ),
    ido=[
        dict(prompt="There are 4 plates. There is 1 strawberry on each plate.", svg=plates(4, 1, per=2),
             work=frs("4 × 1 = {B}", "1 × 4 = {B}"), a="4 and 4", notes="4 lots of 1 = 4. The order does not change the product."),
        dict(prompt="There are 4 plates. There are 0 strawberries on each plate.", svg=plates(4, 0, per=2),
             work=fr("4 × 0 = {B}"), a="0", notes="4 lots of 0 = 0. Every plate is empty."),
        dict(prompt="Find 5 × 1 × 3. The 1 does not change the number.", work=frs("5 × 1 = {B}", "{B} × 3 = {B}"),
             a="5; 5 × 3 = 15", notes="5 × 1 = 5. Then 5 × 3 = 15. So 5 × 1 × 3 = 5 × 3."),
    ],
    wedo=[
        dict(prompt="Write a multiplication for the strawberries.", svg=plates(6, 1, per=4), work=fr("{B} × {B} = {B}"), a="6 × 1 = 6"),
        dict(prompt="There are 8 vases. There are 0 flowers in each vase. Write a multiplication.", svg=vases(8, w=46, h=62, gap=14),
             work=fr("{B} × {B} = {B}"), a="8 × 0 = 0"),
        dict(prompt="Faisal says 9 × 0 = 9. Circle True or False. Explain.", work=TF + fr("9 × 0 = {B}"),
             a="False. 9 lots of 0 = 0."),
        dict(prompt="Which is greater? Circle it.", work=mc(["379 × 0", "1 × 7", "They are equal."]),
             a="b) 1 × 7 = 7. 379 × 0 = 0."),
    ],
    youdo=[
        dict(stars=1, prompt="Write a multiplication for the strawberries.", svg=plates(5, 1), work=fr("{B} × {B} = {B}"), a="5 × 1 = 5"),
        dict(stars=1, prompt="Complete.", work=frs("3 × 1 = {B}", "1 × 9 = {B}", "7 × 0 = {B}"), a="3, 9, 0"),
        dict(stars=1, prompt="Find the missing number.", work=frs("1 × {B} = 14", "12 × {B} = 0"), a="14, 0"),
        dict(stars=2, prompt="Circle all the calculations with a product of 0.", work=mc(["39 × 1", "95 × 0", "0 × 16", "42 × 1"]),
             a="b) 95 × 0 and c) 0 × 16"),
        dict(stars=2, prompt="Find b. Do not work it out.", work=big("37 × b = 0") + fr("b = {B}") + big("25 × b = 25") + fr("b = {B}"),
             a="b = 0; b = 1"),
        dict(stars=2, prompt="Eman says 1 × 8 = 9. Circle True or False. Explain.", work=TF + fr("1 × 8 = {B}"),
             a="False. 1 group of 8 = 8. Eman added."),
        dict(stars=3, prompt="Find b. Do not work it out.", work=big("(3 × 6) × 8") + big("= b × (6 × 8)") + fr("b = {B}"),
             a="b = 3 (the same 3 factors, grouped in a different way)"),
        dict(stars=3, prompt="Multiply all the cards. What is the product? Explain how you know.", svg=cards([3, 4, 0, 9, 1, 2]),
             work=fr("product = {B}"), a="0. One factor is 0, so the product is 0."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr("11 × 1 = {B}&emsp;&emsp;11 × 0 = {B}"), a="11 and 0"),
        dict(wide=True, prompt="15 × 0 = 15. Circle True or False. Explain.", work=TF + fr("15 × 0 = {B}"),
             a="False. 15 lots of 0 = 0."),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="There are 6 vases. There are 0 flowers in each vase. Write a multiplication.", svg=vases(6, w=34, h=46, gap=10),
         work=fr("{B} × {B} = {B}"), a="6 × 0 = 0"),
    dict(stars=1, extra=True, prompt="Complete.", work=frs("6 × 1 = {B}", "1 × 4 = {B}", "0 × 8 = {B}"), a="6, 4, 0"),
    dict(stars=2, extra=True, prompt="Circle all the calculations with a product of 7.", work=mc(["7 × 1", "7 × 0", "1 × 7", "7 + 1"]),
         a="a) 7 × 1 and c) 1 × 7"),
    dict(stars=2, extra=True, prompt="Which is greater? Circle it.", work=mc(["250 × 1", "250 × 0", "They are equal."]),
         a="a) 250 × 1 = 250. 250 × 0 = 0."),
    dict(stars=3, extra=True, prompt="Multiply all the cards. What is the product? Explain how you know.", svg=cards([5, 1, 1, 6], w=56, h=70, fs=40, gap=12, per=4),
         work=fr("product = {B}"), a="30. The 1s do not change the number, so 5 × 6 = 30."),
]
L["student_intro"] = "In this lesson we will multiply by 1 and by 0. We use plates to see groups of 1 and groups of 0."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 blocks for box 2, the column method for box 3 and a number line in 100s for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 11 · Multiply by 1 and 0"
L["guide_url"] = "https://drive.google.com/file/d/1X9VH8xCQgYoHZVZ4YIlHEoR0rRB41Qh_/view"
L["guide"] = guide(
    one="We see from equal groups that any number × 1 is that number, and any number × 0 is 0: “When a factor is 1, the product is the other factor. When a factor is 0, the product is 0.”",
    dnm="× 1 is not + 1 and × 0 is not + 0: 12 × 0 = 0, not 12. A big factor × 0 is still 0.",
    model="Plates with 1 strawberry each, then empty plates (groups of 0); keep both pictures side by side.",
    avoid="Stating the rule before students see it in the pictures; saying “times zero is the number”.",
    strands=["multiplication facts (fluency)", "add 2-digit numbers (last week)", "subtract 3-digit numbers (last month)", "rounding (last term)"],
    checks=["4 × 3 = 12.", "12 + 0 = 12.", "12 + 1 = 13."],
    gate="if students cannot read a picture as “___ groups of ___”, build groups on real plates with cubes first, then take the cubes away.",
    vocab=[("factor", "a number we multiply"), ("product", "the answer when we multiply"), ("zero", "0, none")],
    words=["“How many groups? How many in each group?”", "“What happens to a number when you multiply by 1?”",
           "“Every plate has 0. How many altogether?”", "“Which numbers are the factors? Which is the product?”"],
    routine="Count the plates (groups). Count on 1 plate (in each). Say “___ lots of ___ = ___.” Write the multiplication.",
    route=["Start: 12 + 0 and 12 + 1, so adding stays separate.", "4 plates of 1: “4 lots of 1 = 4.” Also 1 × 4 = 4.",
           "Take the strawberries away: “4 lots of 0 = 0.”", "Name the rules: × 1 keeps the number; × 0 makes 0.",
           "Use the rule in a chain: 5 × 1 × 3 = 5 × 3."],
    ido_watch=["<b>4 × 0 = 4:</b> “Look at the plates. How many strawberries in all?”", "<b>4 × 1 = 5:</b> “That is 4 + 1. We have 4 lots of 1.”"],
    talk="Partner A points to the plates and says “___ lots of ___.” Partner B writes the multiplication.",
    wedo_watch=["<b>Agrees with Faisal:</b> “9 lots of 0. Draw 9 empty plates. How many?”", "<b>Picks 379 × 0:</b> “379 groups of 0 is still 0.”"],
    stuck="Draw empty plates for × 0 and plates of 1 for × 1. Ask: “Is the answer the number, or 0?”",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: a × 1 = a and a × 0 = 0 from the pictures. Leave the “Find b” grouping problem and the cards (★★★) until the rules are secure.",
    exits=["11 × 1 = 11 and 11 × 0 = 0.", "False: 15 lots of 0 = 0."],
    show="Show 379 × 0 and 1 × 7. “Which is greater? Convince me.” (0 and 7, so 1 × 7.)",
    stems="“___ lots of 1 = ___.” “___ lots of 0 = 0.” “When a factor is 1, the product is the other factor.” “When a factor is 0, the product is 0.”",
    support="Paper plates and cubes, counters, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: factor, product and zero.",
                      point="4 plates with 1 on each is 4 lots of 1, so 4 × 1 = 4. Take them away: 4 lots of 0 is 0, so 4 × 0 = 0.",
                      ell="Point to the plates: “4 groups.” Point to 1 strawberry: “1 in each.” Students echo “4 lots of 1 = 4.”",
                      student="“4 lots of 1 = 4.” “4 lots of 0 = 0.” Choral, partner, alone.",
                      tier2="Real plates and cubes: put 1 cube on each plate, count, then take the cubes away and count again.",
                      watch="Students who say 4 × 0 = 4. Response: “Look at the plates. How many strawberries now?”")

_NOTES = {
    "prereq": [
        N("In this problem we multiply.", "4 × 3 is 4 groups of 3: 12.", ["4 groups.", "3 in each.", "12."], "Frame: “4 groups of 3 = ___.”",
          "Draw 4 plates with 3 dots each.", "Writing 7. Response: “That is 4 + 3. We need 4 groups of 3.”", tools=[EQG(4, 3)]),
        N("In this problem we add 0.", "Adding 0 adds nothing, so 12 + 0 = 12.", ["Start at 12.", "Add nothing.", "12."], "Frame: “12 add 0 is ___.”",
          "12 counters; add none.", "Writing 0. Response: “We add, we do not multiply. Start with 12.”"),
        N("In this problem we add 1.", "12 + 1 is 1 more than 12: 13.", ["Start at 12.", "1 more.", "13."], "Frame: “1 more than 12 is ___.”",
          "Number line: 1 jump.", "Writing 12. Response: “We add 1 more.”"),
    ],
    "ido": [
        N("In this problem we see groups of 1.", "4 plates, 1 on each plate: 4 lots of 1 = 4. 1 × 4 is the same product.",
          ["Count the plates: 4.", "1 on each plate.", "Say “4 lots of 1 = 4.”", "1 × 4 = 4 too."], "Frame: “___ lots of 1 = ___.”",
          "Real plates and cubes.", "Writing 5. Response: “That is 4 + 1. Count the strawberries.”",
          say="“When a factor is 1, the product is the other factor.”", tools=[EQG(4, 1)]),
        N("In this problem we see groups of 0.", "4 plates, 0 on each plate: 4 lots of 0 = 0. There is nothing to count.",
          ["Count the plates: 4.", "0 on each plate.", "Say “4 lots of 0 = 0.”"], "Frame: “___ lots of 0 = 0.”",
          "Take the cubes off the plates.", "Writing 4. Response: “Count the strawberries. How many?”",
          say="“When a factor is 0, the product is 0.”", tools=[EQG(4, 0)]),
        N("In this problem we multiply 3 numbers with a 1.", "5 × 1 = 5, so the 1 does nothing. 5 × 3 = 15.",
          ["5 × 1 = 5.", "5 × 3 = 15."], "Frame: “The 1 does not change the number.”", "Cover the × 1 with a finger.",
          "Writing 6 for 5 × 1. Response: “5 lots of 1, not 5 add 1.”", tools=[ARR(5, 3)]),
    ],
    "wedo": [
        N("In this problem we write a multiplication.", "6 plates of 1: 6 × 1 = 6.", ["6 plates.", "1 on each.", "6 × 1 = 6."],
          "Frame: “6 lots of 1 = ___.”", "Touch each plate.", "Writing 6 × 6. Response: “How many on each plate?”", tools=[EQG(6, 1)]),
        N("In this problem we write a multiplication for empty vases.", "8 vases, 0 in each: 8 × 0 = 0.", ["8 vases.", "0 in each.", "8 × 0 = 0."],
          "Point to “each”. Frame: “8 lots of 0 = 0.”", "Draw 8 empty circles.", "Writing 8 × 0 = 8. Response: “How many flowers in all?”"),
        N("In this problem we check Faisal's work.", "9 × 0 is 9 lots of 0: 0. Faisal gave the number back, like × 1.",
          ["9 groups of 0.", "0 in all.", "Circle False."], "Frame: “Faisal is wrong because ___ lots of 0 = 0.”",
          "Draw 9 empty plates.", "Circling True. Response: “Is that × 1 or × 0?”"),
        N("In this problem we compare 379 × 0 and 1 × 7.", "379 × 0 = 0 and 1 × 7 = 7. 7 is greater.", ["379 × 0 = 0.", "1 × 7 = 7.", "Circle b)."],
          "Frame: “___ is greater because ___.”", "Forced choice: “Is it 379 or 0?”", "Picking 379 × 0. Response: “379 groups of nothing. How many?”"),
    ],
    "youdo": [
        N("In this problem we write a multiplication.", "5 plates, 1 on each: 5 × 1 = 5.", ["Count the plates.", "Count on 1 plate.", "Write it."],
          "Frame: “5 lots of 1 = ___.”", "Touch each plate.", "Writing 5 × 5. Response: “How many on each plate?”",
          tell="“Plates first, then how many on each.”", tools=[EQG(5, 1)]),
        N("In this problem we complete × 1 and × 0 facts.", "× 1 keeps the number: 3, 9. × 0 makes 0.", ["Look at the factor: 1 or 0?", "× 1: write the other factor.", "× 0: write 0."],
          "Frame: “A factor is ___, so the product is ___.”", "Forced choice: “The number, or 0?”", "7 × 0 = 7. Response: “7 lots of 0?”",
          tell="“Look for the 1 or the 0 first.”"),
        N("In this problem we find missing factors.", "1 × 14 = 14. 12 × 0 = 0.", ["1 × ___ = 14: the same number.", "12 × ___ = 0: 0."],
          "Frame: “1 lot of ___ is 14.”", "Plates: 1 plate of 14.", "Writing 13. Response: “× 1, not + 1.”", tell="“Which rule fits?”"),
        N("In this problem we circle all products of 0.", "A factor of 0 makes the product 0: 95 × 0 and 0 × 16. × 1 keeps the number.",
          ["Look for a 0 factor.", "Circle every one."], "Frame: “It has a factor of 0, so the product is 0.”", "Highlight each 0.",
          "Missing 0 × 16. Response: “The 0 can be first or second.”", tell="“Check every calculation.”"),
        N("In this problem we find b without working it out.", "37 × b = 0, so b is 0. 25 × b = 25, so b is 1.", ["Product 0: b = 0.", "Same number: b = 1."],
          "Frame: “The product is ___, so b is ___.”", "Forced choice: 0 or 1.", "b = 37. Response: “37 × 37 is not 0.”",
          tell="“b is a letter for a number.”"),
        N("In this problem we check Eman's work.", "1 × 8 is 1 lot of 8: 8. Eman added 1 + 8 = 9.", ["1 group of 8.", "8.", "Circle False."],
          "Frame: “Eman added. 1 × 8 = ___.”", "1 plate of 8 counters.", "Circling True. Response: “Is × the same as +?”", tell="“× 1 is not + 1.”"),
        N("In this problem we find b with 3 factors.", "Both sides multiply 3, 6 and 8. Only the grouping changes, so b = 3.",
          ["Left: 3, 6, 8.", "Right: b, 6, 8.", "b = 3."], "Frame: “The factors are the same, so b = ___.”",
          "Match the factors with lines.", "Working out 144. Response: “Do not work it out. Match the factors.”", tell="“Look at the factors on each side.”",
          reveals="Uses the associative property without calculating."),
        N("In this problem we multiply 6 cards.", "One card is 0, so the product is 0. No need to multiply.", ["Find the 0.", "Product = 0.", "Explain: a factor is 0."],
          "Frame: “The product is 0 because ___.”", "Cover all cards but the 0.", "Multiplying 3 × 4 × 9 ... Response: “Is there a 0?”",
          tell="“Look for a 0 first.”", reveals="Applies a × 0 = 0 to a long chain."),
        N("In this problem we write a multiplication for empty vases.", "6 vases, 0 in each: 6 × 0 = 0.", ["Count the vases: 6.", "0 in each.", "6 × 0 = 0."],
          "Frame: “6 lots of 0 = 0.”", "Draw 6 empty circles.", "Writing 6 × 0 = 6. Response: “How many flowers in all?”",
          tell="“Vases first, then how many in each.”"),
        N("In this problem we complete × 1 and × 0 facts.", "× 1 keeps the number: 6, 4. × 0 makes 0, even when the 0 is first.", ["Look for the 1 or the 0.", "× 1: write the other factor.", "× 0: write 0."],
          "Frame: “A factor is ___, so the product is ___.”", "Forced choice: “The number, or 0?”", "0 × 8 = 8. Response: “0 lots of 8?”",
          tell="“Look for the 1 or the 0 first.”"),
        N("In this problem we circle all products of 7.", "★★ × 1 keeps the number: 7 × 1 = 7 and 1 × 7 = 7. 7 × 0 = 0 and 7 + 1 = 8.",
          ["Work out each one.", "Circle every 7."], "Frame: “It has a factor of 1, so the product is 7.”", "Highlight each 1.",
          "Circling 7 + 1. Response: “Is that × or +?”", tell="“Check every calculation.”"),
        N("In this problem we compare 250 × 1 and 250 × 0.", "★★ 250 × 1 = 250 and 250 × 0 = 0. 250 is greater.", ["250 × 1 = 250.", "250 × 0 = 0.", "Circle a)."],
          "Frame: “___ is greater because ___.”", "Forced choice: “Is it 250 or 0?”", "Circling c). Response: “250 groups of nothing. How many?”",
          tell="“Find each product first.”"),
        N("In this problem we multiply 4 cards.", "★★★ The 1s do not change the number, so 5 × 1 × 1 × 6 = 5 × 6 = 30.", ["Is there a 0? No.", "Cover the 1s.", "5 × 6 = 30."],
          "Frame: “The 1s do not change the number, so ___.”", "Cover the 1 cards with a finger.", "Writing 0 or 13 (adds). Response: “Is there a 0? What does × 1 do?”",
          tell="“Look for a 0 or a 1 first.”", reveals="Uses a × 1 = a in a chain."),
    ],
    "exit": [
        N("In this problem we multiply by 1 and 0.", "11 lots of 1 = 11. 11 lots of 0 = 0.", ["× 1: 11.", "× 0: 0."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 12, or 11 for 11 × 0. Note it.", reveals="Both rules applied."),
        N("In this problem we check 15 × 0 = 15.", "15 lots of 0 = 0, so False.", ["Circle False.", "Write 0."], "Read it aloud.", "Read aloud.",
          "Circling True. Note it.", reveals="Catches the × 0 and × 1 mix-up."),
    ],
}

# Tools for every problem (pre-loaded with its numbers) and the Visual / concrete support card (27 Nov).
NL = lambda a, b, jumps: {"k": "numberline", "from": a, "to": b, "step": 1, "jumps": jumps}
_TOOLS = {
    "prereq": [[EQG(4, 3), ARR(4, 3)], [NL(10, 14, []) | {"marks": [12]}], [NL(10, 14, [[12, 13, "+1"]])]],
    "ido": [[EQG(4, 1), ARR(4, 1)], [EQG(4, 0)], [ARR(5, 1), ARR(5, 3)]],
    "wedo": [[EQG(6, 1)], [EQG(8, 0)], [EQG(9, 0)], [EQG(379, 0), EQG(1, 7)]],
    "youdo": [[EQG(5, 1)], [EQG(3, 1), EQG(1, 9), EQG(7, 0)], [{"k": "equalgroups", "groups": 1, "each": "?", "total": 14, "answer": 14}, {"k": "equalgroups", "groups": 12, "each": "?", "total": 0, "answer": 0}],
              [EQG(95, 0), EQG(0, 16)], [{"k": "equalgroups", "groups": 37, "each": "?", "total": 0, "answer": 0}, {"k": "equalgroups", "groups": 25, "each": "?", "total": 25, "answer": 1}],
              [EQG(1, 8), NL(0, 10, [[8, 9, "+1"]])], [ARR(3, 6), ARR(6, 8)], [EQG(3, 0)],
              [EQG(6, 0)], [EQG(6, 1), EQG(1, 4), EQG(0, 8)], [EQG(7, 1), EQG(1, 7), EQG(7, 0)], [EQG(250, 0), EQG(1, 250)], [ARR(5, 1), ARR(5, 6)]],
    "exit": [[EQG(11, 1), EQG(11, 0)], [EQG(15, 0)]],
}
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
G1 = lambda n, what="cube": S([f"Put out {n} paper plates.", f"Put 1 {what} on each plate.", f"Count all the {what}s: {n}."], [f"Draw {n} circles.", "Draw 1 dot in each.", "Count the dots."],
                              f"“{n} lots of 1 = {n}. When a factor is 1, the product is the other factor.”", "Turn it around: 1 plate with " + str(n) + " cubes is the same total.", [EQG(n, 1)])
G0 = lambda n: S([f"Put out {n} paper plates.", "Put nothing on them.", "Count the cubes: 0."], [f"Draw {n} empty circles.", "Count the dots: 0."],
                 f"“{n} lots of 0 = 0. When a factor is 0, the product is 0.”", "Put 1 cube on each plate first, then take them all away.", [EQG(n, 0)])
_SUP = {
    "prereq": [
        S(["Put out 4 plates.", "Put 3 cubes on each plate.", "Count in 3s: 12."], ["Draw 4 circles with 3 dots each.", "Count in 3s."], "“4 groups of 3 = 12.”", "Skip count 3, 6, 9, 12 on fingers.", _TOOLS["prereq"][0]),
        S(["Make 12 with cubes.", "Add no cubes.", "Count: still 12."], ["Draw 12 on a number line.", "Jump 0: stay on 12."], "“Adding 0 adds nothing.”", "Compare with 12 × 0 later in the lesson.", _TOOLS["prereq"][1]),
        S(["Make 12 with cubes.", "Add 1 cube: 13."], ["Draw a number line.", "Jump 1 from 12 to 13."], "“1 more than 12 is 13.”", "Say the number after 12.", _TOOLS["prereq"][2]),
    ],
    "ido": [G1(4, "strawberry"), G0(4),
            S(["Put out 5 plates with 1 cube each: 5.", "Make 3 groups of that 5: 15."], ["Draw 5 dots. Ring them as 1 group of 5.", "Draw 3 groups of 5.", "Count in 5s."],
              "“× 1 does not change the number, so 5 × 1 × 3 = 5 × 3.”", "Cover the × 1 with a finger.", _TOOLS["ido"][2])],
    "wedo": [G1(6, "strawberry"), G0(8),
             S(["Put out 9 plates.", "Put 0 cubes on each.", "Count the cubes: 0."], ["Draw 9 empty circles.", "Count the dots: 0."], "“9 lots of 0 = 0, not 9.”", "Ask: “Is that × 1 or × 0?”", _TOOLS["wedo"][2]),
             S(["Show 0 cubes for 379 × 0.", "Show 1 plate with 7 cubes for 1 × 7.", "Which pile has more?"], ["Write 379 × 0 = 0 and 1 × 7 = 7.", "Compare 0 and 7."],
               "“379 groups of nothing is still nothing.”", "Forced choice: “Is it 379 or 0?”", _TOOLS["wedo"][3])],
    "youdo": [G1(5, "strawberry"),
              S(["Plates: 3 plates of 1 cube, 1 plate of 9 cubes, 7 empty plates.", "Count each."], ["Draw each one with circles and dots."], "“× 1: the other factor. × 0: 0.”", "Look for the 1 or the 0 first.", _TOOLS["youdo"][1]),
              S(["1 plate with how many cubes makes 14? 14.", "12 plates: how many on each to make 0? 0."], ["Draw 1 circle with 14 dots.", "Draw 12 empty circles."], "“Which rule fits: × 1 or × 0?”", "Try a number and check.", _TOOLS["youdo"][2]),
              S(["Model each one with plates and cubes.", "Which ones have 0 cubes in all?"], ["Circle each 0 factor.", "Write the product next to each."], "“A factor of 0 makes the product 0.”", "The 0 can be first or second.", _TOOLS["youdo"][3]),
              S(["37 plates: what goes on each to make 0? Nothing: 0.", "25 plates: what goes on each to make 25? 1."], ["Write 37 × 0 = 0 and 25 × 1 = 25."], "“Product 0: b is 0. Same number: b is 1.”", "Forced choice: 0 or 1.", _TOOLS["youdo"][4]),
              S(["Put 1 plate with 8 cubes.", "Count: 8, not 9."], ["Draw 1 circle with 8 dots.", "Draw 8 + 1 on a number line: that is 9."], "“1 × 8 is 1 group of 8. Eman added.”", "Compare + 1 and × 1 side by side.", _TOOLS["youdo"][5]),
              S(["Write 3, 6, 8 on cards for each side.", "Match the cards with string."], ["Draw lines from each factor on the left to the same factor on the right."], "“Same factors, grouped in a different way: same product.”", "Do not work it out: match.", _TOOLS["youdo"][6]),
              S(["Put the 6 cards in a row.", "Cover all but the 0.", "Any number × 0 = 0."], ["Circle the 0 card.", "Write: a factor is 0, so the product is 0."], "“If one factor is 0, the product is 0.”", "Start with 3 × 0, then add more cards.", _TOOLS["youdo"][7]),
              G0(6),
              S(["6 plates of 1 cube, 1 plate of 4 cubes, 0 plates of 8.", "Count each."], ["Draw each one with circles and dots."], "“× 1: the other factor. × 0: 0.”", "Look for the 1 or the 0 first.", _TOOLS["youdo"][9]),
              S(["Model each one with plates and cubes.", "Which ones have 7 cubes in all?"], ["Write the product next to each.", "Circle each 7."], "“A factor of 1 keeps the other number.”", "The 1 can be first or second.", _TOOLS["youdo"][10]),
              S(["Show 1 big pile for 250 × 1.", "Show nothing for 250 × 0.", "Which has more?"], ["Write 250 × 1 = 250 and 250 × 0 = 0.", "Compare 250 and 0."], "“250 groups of nothing is still nothing.”", "Forced choice: “Is it 250 or 0?”", _TOOLS["youdo"][11]),
              S(["Put the 4 cards in a row.", "Take away the 1 cards.", "5 × 6 = 30."], ["Cross out each 1 card.", "Draw 5 rows of 6 dots: 30."], "“× 1 does not change the number.”", "Do 5 × 1 = 5 first, then 5 × 1 = 5, then 5 × 6.", _TOOLS["youdo"][12])],
    "exit": [S(["Use plates and cubes."], ["Draw circles and dots."], "“× 1: the same number. × 0: 0.”", "Exit ticket: support only after the student tries alone.", _TOOLS["exit"][0]),
             S(["Use empty plates."], ["Draw 15 empty circles."], "“15 lots of 0 = 0.”", "Exit ticket: support only after the student tries alone.", _TOOLS["exit"][1])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]) == len(_TOOLS[_sec]), _sec
    for _n, _s, _t in zip(_NOTES[_sec], _ss, _TOOLS[_sec]):
        _n["tools"] = _t
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 3.", steps=["Read 8 × 3.", "Count in 3s 8 times.", "Write 24."],
       point="8 × 3 is 8 groups of 3.", ell="Frame: “8 × 3 = ___.”", tier2="Give a multiplication chart.",
       watch="Writing 11 (8 + 3). Response: “8 groups of 3.”", tools=[MCH(3), EQG(8, 3)],
       support=S(["Make 8 groups of 3 counters.", "Count in 3s: 24."], ["Draw 8 circles with 3 dots each.", "Count in 3s."], "“8 groups of 3.”", "Use 4 × 3 = 12, then double.", [EQG(8, 3)])),
    gd(intro="In this box we add.", steps=["Write 56 + 27 in columns.", "Ones: 6 + 7 = 13. Write 3, exchange 10 ones for 1 ten.", "Tens: 5 + 2 + 1 = 8.", "Write 83."],
       point="13 ones is 1 ten and 3 ones, so we exchange.", ell="Frame: “56 + 27 = ___.”", tier2="Give base 10 blocks.",
       watch="Writing 713 (no regrouping). Response: “13 ones: make a ten.”", tools=[{"k": "column", "op": "+", "a": 56, "b": 27, "mode": "steps"}],
       support=S(["Make 56 and 27 with tens and ones.", "Put the ones together: 13. Swap 10 ones for 1 ten.", "Count: 83."], ["Draw a number line.", "Jump 20 from 56 to 76, then 7 to 83."],
                 "“10 ones make 1 ten.”", "Add 56 + 20 first.", [{"k": "numberline", "from": 50, "to": 90, "step": 5, "marks": [56], "jumps": [[56, 76, "+20"], [76, 83, "+7"]]}])),
    gd(intro="In this box we subtract 3-digit numbers.", steps=["Write 503 − 128 in columns.", "Ones: 3 − 8? No tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "13 − 8 = 5. 9 − 2 = 7. 4 − 1 = 3.", "Write 375."],
       point="When a place is 0, we exchange from the next place first.", ell="Frame: “503 − 128 = ___.”", tier2="Give base 10 blocks.",
       watch="Writing 425 (smaller from bigger). Response: “Top number first. Exchange.”", tools=[{"k": "column", "op": "−", "a": 503, "b": 128, "mode": "steps"}],
       support=S(["Make 503 with base 10 blocks.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 128: 375."], ["Draw a number line.", "Jump back 100 from 503 to 403, then 28 to 375."],
                 "“No tens, so exchange a hundred first.”", "Check: 375 + 128 = 503.", [{"k": "numberline", "from": 370, "to": 510, "step": 10, "marks": [503], "jumps": [[503, 403, "− 100"], [403, 375, "− 28"]]}])),
    gd(intro="In this box we round to the nearest 100.", steps=["238 is between 200 and 300.", "Look at the tens digit: 3.", "3 is less than 5: round down.", "Write 200."],
       point="238 is closer to 200 than to 300.", ell="Frame: “238 rounds to ___.”", tier2="Give a number line 200 to 300.",
       watch="Writing 300. Response: “Which hundred is 238 closer to?”", tools=[{"k": "numberline", "from": 200, "to": 300, "step": 10, "marks": [238]}],
       support=S(["Put a counter on 238 on a 200 to 300 number line.", "Count the steps to 200 and to 300."], ["Draw the number line.", "Mark 250 in the middle.", "238 is before the middle."],
                 "“Before the middle, round down.”", "Round 23 to the nearest 10 first.", [{"k": "numberline", "from": 200, "to": 300, "step": 10, "marks": [238, 250]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}],
        [{"k": "base10", "a": 56, "b": 27, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 56, "b": 27, "mode": "steps"}, {"k": "numberline", "from": 50, "to": 90, "step": 5, "marks": [56], "jumps": [[56, 76, "+20"], [76, 83, "+7"]]}],
        [{"k": "base10", "a": 503, "b": 128, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 503, "b": 128, "mode": "steps"}, {"k": "numberline", "from": 370, "to": 510, "step": 10, "marks": [503], "jumps": [[503, 403, "− 100"], [403, 375, "− 28"]]}],
        [{"k": "numberline", "from": 200, "to": 300, "step": 10, "marks": [238]}, {"k": "zoomline", "n": 238, "from": 200, "to": 300, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 238}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}],
        [{"k": "numberline", "from": 10, "to": 14, "step": 1, "marks": [12]}, {"k": "partwhole", "whole": "?", "parts": [12, 0], "answer": 12}, {"k": "cube", "towers": [12, 0]}],
        [{"k": "numberline", "from": 10, "to": 14, "step": 1, "jumps": [[12, 13, "+1"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 1], "answer": 13}, {"k": "column", "op": "+", "a": 12, "b": 1, "mode": "steps"}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 4, "each": 1, "total": 4}, {"k": "array", "rows": 4, "cols": 1, "showTotal": True}, {"k": "countingstick", "step": 1}],
        [{"k": "equalgroups", "groups": 4, "each": 0, "total": 0}, {"k": "array", "rows": 4, "cols": 0, "showTotal": True}, {"k": "countingstick", "step": 0}],
        [{"k": "array", "rows": 5, "cols": 1, "showTotal": True}, {"k": "countingstick", "step": 1, "ask": [5]}, {"k": "multchart", "col": 1, "hit": [5, 1]}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 6, "each": 1, "total": 6}, {"k": "array", "rows": 6, "cols": 1, "showTotal": True}, {"k": "countingstick", "step": 1}],
        [{"k": "equalgroups", "groups": 8, "each": 0, "total": 0}, {"k": "array", "rows": 8, "cols": 0, "showTotal": True}, {"k": "countingstick", "step": 0}],
        [{"k": "equalgroups", "groups": 9, "each": 0, "total": 0}, {"k": "array", "rows": 9, "cols": 0, "showTotal": True}, {"k": "countingstick", "step": 0}],
        [{"k": "equalgroups", "groups": 379, "each": 0, "total": 0}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 0}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 5, "each": 1, "total": 5}, {"k": "array", "rows": 5, "cols": 1, "showTotal": True}, {"k": "countingstick", "step": 1}],
        [{"k": "equalgroups", "groups": 3, "each": 1, "total": 3}, {"k": "array", "rows": 3, "cols": 1, "showTotal": True}, {"k": "countingstick", "step": 1}],
        [{"k": "barmodel", "mode": "share", "total": 14, "groups": 1, "each": "?", "answer": 14}, {"k": "sharemat", "total": 14, "groups": 1, "mode": "share", "answer": 14}, {"k": "equalgroups", "groups": 1, "each": "?", "total": 14, "answer": 14}],
        [{"k": "equalgroups", "groups": 95, "each": 0, "total": 0}, {"k": "countingstick", "step": 0}, {"k": "barmodel", "mode": "group", "total": 0, "groups": 95, "each": 0}],
        [{"k": "barmodel", "mode": "share", "total": 0, "groups": 37, "each": "?", "answer": 0}, {"k": "sharemat", "total": 0, "groups": 37, "mode": "share", "answer": 0}, {"k": "equalgroups", "groups": 37, "each": "?", "total": 0, "answer": 0}],
        [{"k": "equalgroups", "groups": 1, "each": 8, "total": 8}, {"k": "array", "rows": 1, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [3]}, {"k": "multchart", "col": 6, "hit": [3, 6]}],
        [{"k": "equalgroups", "groups": 3, "each": 0, "total": 0}, {"k": "array", "rows": 3, "cols": 0, "showTotal": True}, {"k": "countingstick", "step": 0}],
        [{"k": "equalgroups", "groups": 6, "each": 0, "total": 0}, {"k": "array", "rows": 6, "cols": 0, "showTotal": True}, {"k": "countingstick", "step": 0}],
        [{"k": "equalgroups", "groups": 6, "each": 1, "total": 6}, {"k": "array", "rows": 6, "cols": 1, "showTotal": True}, {"k": "countingstick", "step": 1}],
        [{"k": "equalgroups", "groups": 7, "each": 1, "total": 7}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 1, "hit": [7, 1]}],
        [{"k": "equalgroups", "groups": 250, "each": 0, "total": 0}, {"k": "countingstick", "step": 0}, {"k": "barmodel", "mode": "group", "total": 0, "groups": 250, "each": 0}],
        [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [5]}, {"k": "multchart", "col": 6, "hit": [5, 6]}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 11, "each": 1, "total": 11}, {"k": "array", "rows": 11, "cols": 1, "showTotal": True}, {"k": "countingstick", "step": 1}],
        [{"k": "equalgroups", "groups": 15, "each": 0, "total": 0}, {"k": "countingstick", "step": 0}, {"k": "barmodel", "mode": "group", "total": 0, "groups": 15, "each": 0}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 8, "each": 3, "total": 24}, {"k": "equalgroups", "groups": 8, "each": 3, "total": 24}),
        ({"k": "numberline", "from": 50, "to": 90, "step": 5, "marks": [56], "jumps": [[56, 76, "+20"], [76, 83, "+7"]]}, {"k": "numberline", "from": 50, "to": 90, "step": 5, "marks": [56], "jumps": [[56, 76, "+20"], [76, 83, "+7"]]}),
        ({"k": "base10", "a": 503, "b": 128, "op": "-", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 370, "to": 510, "step": 10, "marks": [503], "jumps": [[503, 403, "− 100"], [403, 375, "− 28"]]}),
        ({"k": "numberline", "from": 200, "to": 300, "step": 10, "marks": [238]}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "marks": [238]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}),
        ({"k": "cube", "towers": [12, 0]}, {"k": "numberline", "from": 10, "to": 14, "step": 1, "jumps": [], "marks": [12]}),
        ({"k": "numberline", "from": 10, "to": 14, "step": 1, "jumps": [[12, 13, "+1"]]}, {"k": "numberline", "from": 10, "to": 14, "step": 1, "jumps": [[12, 13, "+1"]]}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 4, "each": 1, "total": 4}, {"k": "equalgroups", "groups": 4, "each": 1, "total": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 0, "total": 0}, {"k": "equalgroups", "groups": 4, "each": 0, "total": 0}),
        ({"k": "equalgroups", "groups": 5, "each": 1, "total": "?", "answer": 5}, {"k": "equalgroups", "groups": 5, "each": 1, "total": "?", "answer": 5}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 6, "each": 1, "total": 6}, {"k": "equalgroups", "groups": 6, "each": 1, "total": 6}),
        ({"k": "equalgroups", "groups": 8, "each": 0, "total": 0}, {"k": "equalgroups", "groups": 8, "each": 0, "total": 0}),
        ({"k": "equalgroups", "groups": 9, "each": 0, "total": 0}, {"k": "equalgroups", "groups": 9, "each": 0, "total": 0}),
        ({"k": "equalgroups", "groups": 379, "each": 0, "total": 0}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 5, "each": 1, "total": 5}, {"k": "equalgroups", "groups": 5, "each": 1, "total": 5}),
        ({"k": "equalgroups", "groups": 3, "each": 1, "total": 3}, {"k": "equalgroups", "groups": 3, "each": 1, "total": 3}),
        ({"k": "sharemat", "total": 14, "groups": 1, "mode": "share", "answer": 14}, {"k": "equalgroups", "groups": 1, "each": "?", "total": 14, "answer": 14}),
        ({"k": "equalgroups", "groups": 95, "each": 0, "total": 0}, {"k": "countingstick", "step": 0}),
        ({"k": "sharemat", "total": 0, "groups": 37, "mode": "share", "answer": 0}, {"k": "barmodel", "mode": "share", "total": 0, "groups": 37, "each": "?", "answer": 0}),
        ({"k": "equalgroups", "groups": 1, "each": 8, "total": 8}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "jumps": [[8, 9, "+1"]]}),
        ({"k": "perimeter", "sides": [6, 3, 6, 3], "show": "perimeter", "units": "cm"}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 0, "total": 0}, {"k": "array", "rows": 3, "cols": 0, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 0, "total": 0}, {"k": "equalgroups", "groups": 6, "each": 0, "total": 0}),
        ({"k": "equalgroups", "groups": 6, "each": 1, "total": 6}, {"k": "equalgroups", "groups": 6, "each": 1, "total": 6}),
        ({"k": "equalgroups", "groups": 7, "each": 1, "total": 7}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 250, "each": 0, "total": 0}, {"k": "countingstick", "step": 0}),
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 11, "each": 1, "total": 11}, {"k": "equalgroups", "groups": 11, "each": 1, "total": 11}),
        ({"k": "equalgroups", "groups": 15, "each": 0, "total": 0}, {"k": "equalgroups", "groups": 15, "each": 0, "total": 0}),
    ],
})
