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
    calc("4 × 12 =", "48", "Times tables", "last week"),
    calc("503 − 128 =", "375", "Subtract 3-digit numbers", "last month"),
    dict(q=big("Round 238 to the nearest 100.") + big("{B}"), a="200", slide="Round 238 to the nearest 100.", strand="Rounding",
         when="last term", calc=False),
]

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
        svg=plates(4, 1),
        rule="Any number × 1 = the same number. Any number × 0 = 0.",
        stem="___ lots of 1 = ___. ___ lots of 0 = 0.",
    ),
    ido=[
        dict(prompt="There are 4 plates. There is 1 strawberry on each plate.", svg=plates(4, 1),
             work=frs("4 × 1 = {B}", "1 × 4 = {B}"), a="4 and 4", notes="4 lots of 1 = 4. The order does not change the product."),
        dict(prompt="There are 4 plates. There are 0 strawberries on each plate.", svg=plates(4, 0),
             work=fr("4 × 0 = {B}"), a="0", notes="4 lots of 0 = 0. Every plate is empty."),
        dict(prompt="Find 5 × 1 × 3. The 1 does not change the number.", work=frs("5 × 1 = {B}", "{B} × 3 = {B}"),
             a="5; 5 × 3 = 15", notes="5 × 1 = 5. Then 5 × 3 = 15. So 5 × 1 × 3 = 5 × 3."),
    ],
    wedo=[
        dict(prompt="Write a multiplication for the strawberries.", svg=plates(6, 1), work=fr("{B} × {B} = {B}"), a="6 × 1 = 6"),
        dict(prompt="There are 8 vases. There are 0 flowers in each vase. Write a multiplication.", svg=vases(8),
             work=fr("{B} × {B} = {B}"), a="8 × 0 = 0"),
        dict(prompt="Tiny says 9 × 0 = 9. Circle True or False. Explain.", work=TF + fr("9 × 0 = {B}"),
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
        dict(stars=2, prompt="Eva says 1 × 8 = 9. Circle True or False. Explain.", work=TF + fr("1 × 8 = {B}"),
             a="False. 1 lot of 8 = 8. Eva added."),
        dict(stars=3, prompt="Find b. Do not work it out.", work=big("(3 × 6) × 8") + big("= b × (6 × 8)") + fr("b = {B}"),
             a="b = 3 (the same 3 factors, grouped in a different way)"),
        dict(stars=3, prompt="Multiply all the cards. What is the product? Explain how you know.", svg=cards([3, 4, 0, 9, 1, 2]),
             work=fr("product = {B}"), a="0. One factor is 0, so the product is 0."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr("6 × 1 = {B}&emsp;&emsp;6 × 0 = {B}"), a="6 and 0"),
        dict(wide=True, prompt="12 × 0 = 12. Circle True or False. Explain.", work=TF + fr("12 × 0 = {B}"),
             a="False. 12 lots of 0 = 0."),
    ],
)
L["student_intro"] = "In this lesson we will multiply by 1 and by 0. We use plates to see groups of 1 and groups of 0."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 2, the column method for box 3 and a number line in 100s for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 11 · Multiply by 1 and 0"
L["guide_url"] = "https://drive.google.com/file/d/1X9VH8xCQgYoHZVZ4YIlHEoR0rRB41Qh_/view"
L["guide"] = guide(
    one="We see from equal groups that any number × 1 is that number, and any number × 0 is 0: “When a factor is 1, the product is the other factor. When a factor is 0, the product is 0.”",
    dnm="× 1 is not + 1 and × 0 is not + 0: 12 × 0 = 0, not 12. A big factor × 0 is still 0.",
    model="Plates with 1 strawberry each, then empty plates (groups of 0); keep both pictures side by side.",
    avoid="Stating the rule before students see it in the pictures; saying “times zero is the number”.",
    strands=["multiplication facts (fluency)", "times tables (last week)", "subtract 3-digit numbers (last month)", "rounding (last term)"],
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
    wedo_watch=["<b>Agrees with Tiny:</b> “9 lots of 0. Draw 9 empty plates. How many?”", "<b>Picks 379 × 0:</b> “379 groups of 0 is still 0.”"],
    stuck="Draw empty plates for × 0 and plates of 1 for × 1. Ask: “Is the answer the number, or 0?”",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: a × 1 = a and a × 0 = 0 from the pictures. Leave the “Find b” grouping problem and the cards (★★★) until the rules are secure.",
    exits=["6 × 1 = 6 and 6 × 0 = 0.", "False: 12 lots of 0 = 0."],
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

attach(L, {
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
        N("In this problem we test Tiny's work.", "9 × 0 is 9 lots of 0: 0. Tiny gave the number back, like × 1.",
          ["9 groups of 0.", "0 in all.", "Circle False."], "Frame: “Tiny is wrong because ___ lots of 0 = 0.”",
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
        N("In this problem we test Eva's work.", "1 × 8 is 1 lot of 8: 8. Eva added 1 + 8 = 9.", ["1 group of 8.", "8.", "Circle False."],
          "Frame: “Eva added. 1 × 8 = ___.”", "1 plate of 8 counters.", "Circling True. Response: “Is × the same as +?”", tell="“× 1 is not + 1.”"),
        N("In this problem we find b with 3 factors.", "Both sides multiply 3, 6 and 8. Only the grouping changes, so b = 3.",
          ["Left: 3, 6, 8.", "Right: b, 6, 8.", "b = 3."], "Frame: “The factors are the same, so b = ___.”",
          "Match the factors with lines.", "Working out 144. Response: “Do not work it out. Match the factors.”", tell="“Look at the factors on each side.”",
          reveals="Uses the associative property without calculating."),
        N("In this problem we multiply 6 cards.", "One card is 0, so the product is 0. No need to multiply.", ["Find the 0.", "Product = 0.", "Explain: a factor is 0."],
          "Frame: “The product is 0 because ___.”", "Cover all cards but the 0.", "Multiplying 3 × 4 × 9 ... Response: “Is there a 0?”",
          tell="“Look for a 0 first.”", reveals="Applies a × 0 = 0 to a long chain."),
    ],
    "exit": [
        N("In this problem we multiply by 1 and 0.", "6 lots of 1 = 6. 6 lots of 0 = 0.", ["× 1: 6.", "× 0: 0."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 7 or 6 for 6 × 0. Note it.", reveals="Both rules applied."),
        N("In this problem we test 12 × 0 = 12.", "12 lots of 0 = 0, so False.", ["Circle False.", "Write 0."], "Read it aloud.", "Read aloud.",
          "Circling True. Note it.", reveals="Catches the × 0 and × 1 mix-up."),
    ],
})
