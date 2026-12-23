"""G5 · Solve one-step equations with a bar model. Key lesson with G6 content (6.EE.B.7), for struggling learners
(Tim, 11 Dec: "put percents, ratios and one-step equations into G5 as key lessons"). Built like the area model
division lessons: one model for the whole lesson, the bar model (defs/_g6_key.py): the whole on top, the parts under
it, the unknown n in orange. The cube balance (defs/_yb67.abal) is the Make it on the Learn slide (Tim's L6 rule:
equations ALWAYS Make it with a cube balance). Solve with the inverse, then check by putting the answer back.
The unknown is n (as in the other G5 lessons); "3 × n" before "3n". ★: + and × with small numbers; ★★: − and ÷
(the unknown is the whole); ★★★: write the equation from words, and a True / False. Pictures are our own."""
from lessons import BOX, _gd, choices
from defs._cc_b5 import frame, finish, warm_guide, N, guide, learn_guide
from defs._g6_key import eqbar, steps_card, fmt  # noqa
from defs._yb67 import abal
from defs._area_div import side_by_side

PW = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
EQ = lambda g, e, t: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": t}
BAL = lambda left, right: {"k": "scale", "mode": "balance", "left": left, "right": right}


class E:
    """one equation: op '+' (n + a = b), '×' (a × n = b), '−' (n − a = b), '÷' (n ÷ a = b); flip writes b = n + a."""
    def __init__(self, op, a, b, flip=False):
        self.op, self.a, self.b, self.flip = op, a, b, flip
        self.n = {"+": b - a, "×": b // a, "−": b + a, "÷": b * a}[op]
        assert self.n > 0 and (op != "×" or b % a == 0)

    def text(self):
        lhs = {"+": f"n + {self.a}", "×": f"{self.a} × n", "−": f"n − {self.a}", "÷": f"n ÷ {self.a}"}[self.op]
        return f"{fmt(self.b)} = {lhs}" if self.flip else f"{lhs} = {fmt(self.b)}"

    def inv(self):
        return {"+": f"n = {fmt(self.b)} − {self.a}", "×": f"n = {fmt(self.b)} ÷ {self.a}",
                "−": f"n = {fmt(self.b)} + {self.a}", "÷": f"n = {fmt(self.b)} × {self.a}"}[self.op]

    def inv_op(self):
        return {"+": f"− {self.a}", "×": f"÷ {self.a}", "−": f"+ {self.a}", "÷": f"× {self.a}"}[self.op]

    def check(self):
        return {"+": f"{fmt(self.n)} + {self.a} = {fmt(self.b)}", "×": f"{self.a} × {fmt(self.n)} = {fmt(self.b)}",
                "−": f"{fmt(self.n)} − {self.a} = {fmt(self.b)}", "÷": f"{fmt(self.n)} ÷ {self.a} = {fmt(self.b)}"}[self.op]

    def pic(self, upto=0):
        o, a, b = self.op, self.a, self.b
        if o == "+":
            return eqbar(b, ["n", a], upto=upto, ans=self.n)
        if o == "×":
            return eqbar(b, ["n"] * a, upto=upto, ans=self.n)
        if o == "−":
            return eqbar("n", [b, a], upto=upto, ans=self.n)
        return eqbar("n", [b] * a, upto=upto, ans=self.n)

    def check_frame(self):
        """Check: put n back in (the student writes n in the box)."""
        o, a, b = self.op, self.a, fmt(self.b)
        return {"+": f"Check: {BOX} + {a} = {b}", "×": f"Check: {a} × {BOX} = {b}", "−": f"Check: {BOX} − {a} = {b}",
                "÷": f"Check: {BOX} ÷ {a} = {b}"}[o]

    def blanks(self):
        """the SOLVE IT card with blanks (We Do): the inverse is named, the student fills the numbers."""
        inv = {"+": "−", "×": "÷", "−": "+", "÷": "×"}[self.op]
        return [self.text(), f"n = {fmt(self.b)} {inv} ___", "n = ___", "Check: put n back in."]

    def tool(self):
        o, a, b = self.op, self.a, self.b
        if o == "+": return PW(b, ["?", a])
        if o == "−": return PW("?", [b, a])
        if o == "×": return EQ(a, "?", b)
        return EQ(a, b, "?")


def P(e, prompt=None, upto=0, stars=None, helper=False, blanks=False, **kw):
    pic = e.pic(upto)
    if helper:
        pic = side_by_side(pic, steps_card([e.text(), e.inv(), f"n = {fmt(e.n)}", f"Check: {e.check()}"]))
    elif blanks:
        pic = side_by_side(pic, steps_card(e.blanks()))
    p = dict(prompt=prompt or f"Solve {e.text()}. Use the bar model.", svg=pic,
             work=frame(f'n = {BOX}') + frame(e.check_frame()), wide=True,
             a=f"{fmt(e.n)} (check: {e.check()})", **kw)
    if stars:
        p["stars"] = stars
    return p


def what(e):
    return {"+": f"{fmt(e.b)} is the whole. n and {e.a} are the parts.",
            "×": f"{fmt(e.b)} is the whole, in {e.a} equal parts. Each part is n.",
            "−": f"n is the whole. {fmt(e.b)} and {e.a} are the parts.",
            "÷": f"n is the whole, in {e.a} equal parts of {fmt(e.b)}."}[e.op]


def steps(e):
    return [f"Draw the bar: {what(e)}", f"Use the inverse: {e.inv_op()}. {e.inv()}.", f"n = {fmt(e.n)}.", f"Check: {e.check()}."]


def sup(e):
    o = e.op
    small = e.b <= 20 and e.n <= 20
    conc = {"+": [f"Balance: 1 cube and {e.a} counters on one side, {e.b} counters on the other.",
                  f"Take {e.a} counters off both sides. The cube balances {e.n}."] if small else
                 [f"Paper strip: write {e.b} on it. Cut off a piece for {e.a}.", f"The other piece is n: {e.b} − {e.a} = {e.n}."],
            "×": [f"Balance: {e.a} cubes on one side, {e.b} counters on the other.",
                  f"Share the counters into {e.a} equal groups: 1 cube balances {e.n}."] if small else
                 [f"Paper strip: write {e.b} on it. Fold it into {e.a} equal parts.", f"Each part is n: {e.b} ÷ {e.a} = {e.n}."],
            "−": [f"Paper strip: cut off {e.a}. {e.b} is left.", f"Put the pieces back: {e.b} + {e.a} = {e.n}."],
            "÷": [f"Paper strip: fold it into {e.a} equal parts. Write {e.b} in each part.", f"The whole strip is n: {e.a} × {e.b} = {e.n}."]}[o]
    return dict(concrete=conc, visual=[f"Draw the bar: {what(e)}", f"Write the inverse: {e.inv()}."],
                say="“Do the inverse. Check it.”", tools=[e.tool()])


def note(e, star="", ell=None, watch=None, tell=None, reveals=None, tier2=None):
    wrong = {"+": e.b + e.a, "×": e.b * e.a, "−": e.b - e.a, "÷": e.b // e.a if e.b % e.a == 0 else e.b}[e.op]
    t = dict(
        intro=f"We solve {e.text()} with a bar model.",
        point=(star + " " if star else "") + f"{what(e)} The inverse of {e.op} {e.a} is {e.inv_op()}: {e.inv()} = {fmt(e.n)}.",
        steps=steps(e),
        ell=ell or f"Frame: “The inverse of {e.op} {e.a} is {e.inv_op()}. n is {fmt(e.n)}.”",
        tier2=tier2 or f"Give the bar with the whole and the parts written in. Student says which part is n, then does {e.inv()}.",
        watch=watch or f"Doing the same operation, not the inverse (n = {fmt(wrong)}). Response: “Put {fmt(wrong)} back in. Does it make {fmt(e.b)}? Use the inverse.”",
        tools=[e.tool()], best=[e.tool(), BAL(["n", e.a], [e.b]) if e.op == "+" else {"k": "multchart", "col": e.a} if e.op in "×÷" else {"k": "numberline", "from": 0, "to": e.n + 5, "step": 1, "labels": "all"}], support=sup(e))
    if tell:
        t["tell"] = tell
    if reveals:
        t["reveals"] = reveals
    return N(**t)


LE = E("+", 3, 8)
I = [E("+", 4, 11), E("×", 3, 12), E("−", 5, 9)]
W = [E("+", 6, 15), E("×", 4, 20), E("÷", 3, 6), E("+", 9, 25, flip=True)]
Y = [E("+", 7, 12), E("×", 2, 14), E("+", 15, 40), E("−", 8, 17), E("×", 6, 42), E("÷", 5, 9)]
Y7, Y8 = E("+", 12, 30), E("×", 5, 40)
X = [E("+", 9, 20), E("×", 7, 56)]

L = dict(
    id="G5_Solve_one_step_equations_with_a_bar_model", warm_h=30, check_h=46,
    slug="g5-solve-one-step-equations-with-a-bar-model",
    tools=["barmodel", "scale", "multchart", "numberline"],
    grade="Grade 5",
    title="Solve one-step equations with a bar model",
    ican="I can solve a one-step equation with a bar model and check my answer.",
    ccss="6.EE.B.7",
    wrm="Custom CCSS lesson · key lesson (Grade 6 content)",
    student_intro="In this lesson we will solve one-step equations with a bar model: find the whole and the parts, use the inverse, then check.",
    warm4=[
        dict(q='<p class="big">15 − 6 =</p>', a="9", slide="15 − 6 = ___", strand="Subtract", when="fluency", calc=True),
        dict(q='<p class="big">42 ÷ 6 =</p>', a="7", slide="42 ÷ 6 = ___", strand="Divide", when="fluency", calc=True),
        dict(q='<p class="big">___ + 8 = 20</p>', a="12", slide="___ + 8 = 20", strand="Missing number", when="last term", calc=True),
        dict(q='<p class="big">6 → × 4 → ___</p>', a="24", slide="Input 6, rule × 4. Output ___", strand="Function machines", when="last week", calc=True),
    ],
    prereq=[
        dict(q=f'Circle the inverse of + 5.{choices(["+ 5", "− 5", "× 5"])}', a="− 5", slide="Circle the inverse of + 5: + 5, − 5 or × 5?"),
        dict(q=f'Circle the inverse of × 4.{choices(["÷ 4", "− 4", "+ 4"])}', a="÷ 4", slide="Circle the inverse of × 4: ÷ 4, − 4 or + 4?"),
        dict(q='<p class="big">___ + 6 = 14</p>', a="8", slide="___ + 6 = 14", calc=True),
    ],
    intro=dict(
        vocab=[("equation", "2 sides with =, worth the same"), ("unknown", "the number we find: n"),
               ("inverse", "the operation that undoes it: + and −, × and ÷")],
        svg=side_by_side(abal(["n", 3], [8], W_=640, caps=("n + 3", "8")), eqbar(8, ["n", 3], W=420, ans=5), gap=40),
        rule="Find the whole and the parts. Use the inverse. Check: put n back in.",
        stem="The inverse of ___ is ___. n = ___. Check: ___.",
    ),
    ido=[P(e, upto=None, helper=True) for e in I],
    wedo=[P(e, blanks=True) for e in W],
    youdo=[P(Y[0], stars=1, blanks=True), P(Y[1], stars=1, blanks=True), P(Y[2], stars=1, blanks=True), P(Y[3], stars=2), P(Y[4], stars=2), P(Y[5], stars=2),
           P(Y7, stars=3, prompt="Sara has some stickers. She gets 12 more. Now she has 30. Solve n + 12 = 30."),
           dict(P(Y8, stars=3, multistep=True, prompt="5 boxes hold 40 pens in all. Each box holds n pens. Write the equation and solve it."),
                a="5 × n = 40; n = 8 (check: 5 × 8 = 40)"),
           dict(stars=3, prompt="Luay solves n + 6 = 10. Luay says: “n = 16.” Circle True or False. Explain.",
                svg=eqbar(10, ["n", 6], upto=0, ans=4), work=frame('True &nbsp; False') + frame(f'n = {BOX}') + frame(f'Check: {BOX} + 6 = 10'), wide=True,
                a="4 (False: the inverse of + 6 is − 6, n = 10 − 6 = 4)")],
    exit=[dict(P(X[0]), wide=False), dict(P(X[1]), wide=False)],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 6.EE.B.7 (key lesson in Grade 5)"
L["guide_url"] = ""
L["guide"] = guide(
    one="To solve a one-step equation, draw the bar model (the whole on top, the parts under it), use the inverse to find n, then check by putting n back in.",
    dnm="An equation is balanced: both sides are worth the same. The inverse undoes the operation: + and −, × and ÷. When n is the whole (n − 5 = 9, n ÷ 3 = 6) we add or multiply.",
    model="A bar model: the whole on top, the parts under it, the unknown n in orange. A cube balance first (n cube and 3 counters balance 8 counters).",
    avoid="Doing the same operation instead of the inverse (n + 6 = 10, n = 16), subtracting when n is the whole (n − 5 = 9, n = 4), and not checking.",
    strands=["subtract", "divide facts", "missing number", "function machines"],
    checks=["The inverse of + 5 is − 5.", "The inverse of × 4 is ÷ 4.", "8 + 6 = 14."],
    gate="if inverse operations are not secure, work the G5 lesson 1-step function machines first, and keep to + and × equations with the bar drawn.",
    vocab=[("equation", "2 sides with =, worth the same"), ("unknown", "the number we find: n"), ("inverse", "the operation that undoes it: + and −, × and ÷")],
    words=["“What is the whole? What are the parts?”", "“Use the inverse.”", "“Check: put n back in.”"],
    routine="Read the equation. Draw the bar: the whole on top. Find n with the inverse. Write n = . Check by putting n back in.",
    route=["n + 4 = 11: 11 is the whole, n = 11 − 4 = 7.", "3 × n = 12: 3 equal parts, n = 12 ÷ 3 = 4.", "n − 5 = 9: n is the whole, n = 9 + 5 = 14."],
    ido_watch=["<b>n − 5 = 9, n = 4:</b> “Is 4 − 5 = 9? n is the whole: add the parts.”"],
    talk="A says what the whole is, B says the inverse. Both check. Swap for the next problem.",
    wedo_watch=["<b>25 = n + 9 read as hard:</b> “The = can be on either side. 25 is still the whole.”"],
    stuck="Give a cube balance (or the bar with the parts written in). The student takes the same off both sides.",
    indep="Check every student's first ★ problem within 2 minutes. Every answer gets a check line.",
    skip="Protect: + and × equations (★). − and ÷ (n is the whole) and word problems (★★ and ★★★) are the Harder level.",
    exits=["n + 9 = 20, n = 11. Shows: 20 is the whole, subtract.", "7 × n = 56, n = 8. Shows: equal parts, divide."],
    show="“Solve n + 7 = 15.” (8.) “How did you check?”",
    stems="“The inverse of ___ is ___.” “n = ___. Check: ___.”",
    support="A cube balance (or a drawn one) with cubes and counters, printed blank bar models, and a multiplication chart.",
)
L["warm_guide"] = warm_guide(["subtract", "divide facts", "missing number", "function machines"],
                             "Give a number line for boxes 1 and 3 and a multiplication chart for boxes 2 and 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will solve one-step equations with a bar model.",
    point="n + 3 = 8: the balance is level. Take 3 off both sides: n balances 5. On the bar, 8 is the whole: n = 8 − 3 = 5. Check: 5 + 3 = 8.",
    ell="Pre-teach equation, unknown, inverse. Point to the = sign: “worth the same.” Frame: “The inverse of + 3 is − 3.”",
    student="“Find the whole. Use the inverse. Check it.” Choral, partner, alone.",
    tier2="Cube balance: 1 cube and 3 counters on one side, 8 counters on the other. Take 3 counters off both sides.",
    watch="Adding 3 (n = 11). Response: “Put it back: is 11 + 3 = 8? Use the inverse.”")

finish(L, {
    "prereq": [
        N("We find the inverse of + 5.", "The inverse undoes it.", ["+ 5 adds 5.", "− 5 takes it away again.", "The inverse is − 5."],
          "Frame: “The inverse of + 5 is − 5.”", "Number line: jump + 5, then back − 5.", "Writing × or ÷. Response: “What undoes adding?”",
          tools=[{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all"}], best=[{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all"}],
          support=dict(concrete=["Add 5 counters to 3. Take 5 away. Back to 3."], visual=["Number line: 3 → 8 → 3."], say="“Minus undoes plus.”",
                       tools=[{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all"}])),
        N("We find the inverse of × 4.", "The inverse undoes it.", ["× 4 makes 4 groups.", "÷ 4 shares them back.", "The inverse is ÷ 4."],
          "Frame: “The inverse of times 4 is divided by 4.”", "Function machine: × 4 forward, ÷ 4 back.", "Writing −. Response: “What undoes times?”",
          tools=[{"k": "ruletable", "inputs": [1, 2, 3], "rule": "× 4"}], best=[{"k": "ruletable", "inputs": [1, 2, 3], "rule": "× 4"}],
          support=dict(concrete=["4 groups of 3 counters: 12. Share 12 into 4 groups: 3."], visual=["3 → × 4 → 12 → ÷ 4 → 3."], say="“Divide undoes times.”",
                       tools=[{"k": "ruletable", "inputs": [1, 2, 3], "rule": "× 4"}])),
        N("We find the missing part: ? + 6 = 14.", "14 is the whole. Subtract the part we know.", ["14 − 6 = 8.", "Check: 8 + 6 = 14."],
          "Frame: “14 take away 6 is 8.”", "Bar model: 14 on top, 6 and ? under it.", "Writing 20 (adds). Response: “Is 20 + 6 = 14?”",
          tools=[PW(14, ["?", 6])], best=[PW(14, ["?", 6])],
          support=dict(concrete=["14 counters. Take 6 away. Count the rest."], visual=["Bar: 14 is the whole, 6 is a part."], say="“Whole take away part.”",
                       tools=[PW(14, ["?", 6])])),
    ],
    "ido": [note(I[0]), note(I[1]), note(I[2], watch="Subtracting (n = 9 − 5 = 4). Response: “Is 4 − 5 = 9? n is the whole: add the parts.”")],
    "wedo": [note(W[0], ell="Frame: “15 is the whole. n is 15 take away 6.” Partners say the check."),
             note(W[1]), note(W[2], tier2="Give the bar: 3 equal parts of 6. Student counts 6, 12, 18."),
             note(W[3], watch="Stuck because 25 is on the left. Response: “The = can be on either side. 25 is the whole.”")],
    "youdo": [
        note(Y[0], "★", tell="“Find the whole. Use the inverse.”"), note(Y[1], "★", tell="“2 equal parts. Divide.”"),
        note(Y[2], "★", tell="“40 is the whole.”"),
        note(Y[3], "★★", tell="“n is the whole. Add the parts.”", watch="Subtracting (n = 9). Response: “Is 9 − 8 = 17? n is the whole.”"),
        note(Y[4], "★★", tell="“6 equal parts. Divide.”"),
        note(Y[5], "★★", tell="“n is the whole: 5 parts of 9.”", watch="Dividing (n = 9 ÷ 5). Response: “n is the whole. Multiply.”"),
        note(Y7, "★★★ n is the stickers she had first.", tell="“30 is the whole.”", ell="Frame: “Sara had 18 stickers.”"),
        note(Y8, "★★★ 5 equal boxes make 40: 5 × n = 40.", tell="“Write 5 × n = 40. Then divide.”",
             ell="Show 5 boxes of pens (picture). Frame: “Each box holds 8 pens.”"),
        N("We check Luay's answer to n + 6 = 10.", "★★★ The inverse of + 6 is − 6. Check by putting n back in.",
          ["Check Luay: 16 + 6 = 22, not 10.", "Inverse: n = 10 − 6 = 4.", "Check: 4 + 6 = 10. False."],
          "Frame: “False. n is 4.”", "Bar: 10 on top, n and 6 under it. Is n more than 10?", "Circling True. Response: “Put 16 back in: is 16 + 6 = 10?”",
          tell="“Put Luay's answer back in.”", tools=[PW(10, ["?", 6])], best=[PW(10, ["?", 6]), BAL(["n", 6], [10])], support=sup(E("+", 6, 10))),
    ],
    "exit": [note(X[0], reveals="Sees 20 as the whole and subtracts: 11."), note(X[1], reveals="Sees 7 equal parts and divides: 8.")],
})

L["warm4_guides"] = [
    _gd(intro="In this box we subtract 15 − 6.", steps=["15 − 5 = 10.", "10 − 1 = 9."], point="Back to 10, then 1 more.", ell="Frame: “15 take away 6 is 9.”",
        tier2="Number line: back 5 to 10, back 1 to 9.", watch="Writing 11. Response: “Count back 6.”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all"}]),
    _gd(intro="In this box we divide 42 by 6.", steps=["6 times what is 42?", "6 × 7 = 42.", "42 ÷ 6 = 7."], point="Use the times fact.", ell="Frame: “42 divided by 6 is 7.”",
        tier2="Multiplication chart: column 6, find 42.", watch="Writing 36 (subtracts). Response: “How many 6s make 42?”", tools=[{"k": "multchart", "col": 6}]),
    _gd(intro="In this box we find the missing number: ? + 8 = 20.", steps=["20 is the whole.", "20 − 8 = 12.", "Check: 12 + 8 = 20."], point="Whole take away part.",
        ell="Frame: “12 plus 8 is 20.”", tier2="Bar model: 20 on top, 8 and ? under it.", watch="Writing 28 (adds). Response: “Is 28 + 8 = 20?”", tools=[PW(20, ["?", 8])]),
    _gd(intro="In this box we put 6 into a × 4 machine.", steps=["6 × 4 = 24.", "The output is 24."], point="Do the rule to the input.", ell="Frame: “6 times 4 is 24.”",
        tier2="Multiplication chart: column 4, row 6.", watch="Writing 10 (adds). Response: “The rule is times 4.”", tools=[{"k": "ruletable", "inputs": [6], "rule": "× 4"}]),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
