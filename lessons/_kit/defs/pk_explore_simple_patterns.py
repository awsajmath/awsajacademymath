"""PK4 · Explore simple patterns (Block 2, W03).
Sources: WRM Reception Autumn Block 2 Step 4: the teaching slides ("What pattern do you see?" fabric photos: "This is a
spotty / flower / stripy / check / star pattern."; display a range of patterns and talk about them), the step page (key
questions, sentence stems, adult-led activities: pattern books, action patterns jump, clap; hands up, hands down; In and
Out the Dusty Bluebells; a Bear Hunt trip) and its Guide D teaching guide. All pictures are redrawn as plain
fabric squares and T-shirts."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, row, match, swatch, scarf, _w, V, RED, BLU, YEL, GRN)
from defs._pk_a import pkpic
import svg


def shirts(pats, s=110, gap=24, boxed=True):
    pics = [one("shirt_" + p if p else "shirt", s) for p in pats]
    return side(*[frame(p, pad=8) for p in pics], gap=gap) if boxed else side(*pics, gap=gap)


def actions(seq, s=80):
    """an action pattern as pictures: clap (two hands) and jump (a child with arms up)."""
    def clap():
        return svg._svg(s, s, f'<ellipse cx="{s*0.4}" cy="{s/2}" rx="{s*0.16}" ry="{s*0.34}" fill="#f2c9a0" stroke="#222" stroke-width="2.4" transform="rotate(-15 {s*0.4} {s/2})"/>'
                              f'<ellipse cx="{s*0.6}" cy="{s/2}" rx="{s*0.16}" ry="{s*0.34}" fill="#f2c9a0" stroke="#222" stroke-width="2.4" transform="rotate(15 {s*0.6} {s/2})"/>'
                              f'<path d="M{s*0.15},{s*0.2} l-{s*0.1},-{s*0.08} M{s*0.85},{s*0.2} l{s*0.1},-{s*0.08} M{s*0.5},{s*0.08} l0,-{s*0.07}" stroke="#222" stroke-width="2.4"/>')
    def jump():
        return svg._svg(s, s, f'<circle cx="{s/2}" cy="{s*0.2}" r="{s*0.12}" fill="#f2c9a0" stroke="#222" stroke-width="2.4"/>'
                              f'<line x1="{s/2}" y1="{s*0.32}" x2="{s/2}" y2="{s*0.62}" stroke="#222" stroke-width="4"/>'
                              f'<path d="M{s*0.25},{s*0.18} L{s/2},{s*0.4} L{s*0.75},{s*0.18}" fill="none" stroke="#222" stroke-width="4"/>'
                              f'<path d="M{s*0.32},{s*0.85} L{s/2},{s*0.62} L{s*0.68},{s*0.85}" fill="none" stroke="#222" stroke-width="4"/>'
                              f'<line x1="{s*0.15}" y1="{s*0.95}" x2="{s*0.85}" y2="{s*0.95}" stroke="#9aa3ad" stroke-width="3" stroke-dasharray="6 4"/>')
    return side(*[frame(clap() if a == "clap" else jump(), pad=6) for a in seq], gap=14)


L = dict(
    id="PK_Explore_simple_patterns", warm_h=30, check_h=46,
    tools=["patternmaker", "objects"],
    grade="PK4",
    title="Explore simple patterns",
    ican="I can see a pattern.",
    ccss="Pre-K readiness (patterns; leads to K.OA)",
    wrm="WRM Reception · Autumn Block 2 · Step 4",
    warm_domains=["Capacity", "Sorting"],
    warm=[
        dict(low=dict(q=f'Circle the one that holds more.{V(_w(side(one("bucket", 110), one("mug", 60), gap=50, valign="bottom")))}', a="the bucket", slide="Circle the one that holds more."),
             high=dict(q=f'Circle the one that holds more.{V(_w(side(one("bucket", 110), one("mug", 60), gap=50, valign="bottom")))}', a="the bucket", slide="Circle the one that holds more.")),
        dict(low=dict(q=f'Circle all the red buttons.{V(_w(row([("btn_round4", RED), ("btn_round4", BLU), ("btn_round2", RED), ("btn_round2", YEL)], s=64, gap=20)))}', a="the 2 red buttons", slide="Circle all the red buttons."),
             high=dict(q=f'Circle all the red buttons.{V(_w(row([("btn_round4", RED), ("btn_round4", BLU), ("btn_round2", RED), ("btn_round2", YEL)], s=64, gap=20)))}', a="the 2 red buttons", slide="Circle all the red buttons.")),
    ],
    prereq=[
        dict(q=f'Circle the star.{V(side(one("circle", 110, BLU), one("star", 110, YEL), gap=60))}', a="the star (on the right). The other shape is a circle", slide="Circle the star. Then name the other shape."),
        dict(q=f'Copy me: clap, jump.{V(actions(["clap", "jump"], s=100))}', a="the child claps, then jumps", slide="Copy me: clap, jump."),
    ],
    intro=dict(
        vocab=[("pattern", "the same thing again and again"), ("spotty", "lots of spots"), ("stripy", "lots of stripes")],
        svg=side(swatch("spotty", 170, 120), swatch("stripy", 170, 120), gap=50),
        rule="A pattern shows the same thing again and again.",
        stem="This is a ___ pattern.",
    ),
    ido=[
        dict(prompt="What pattern do you see?", svg=swatch("spotty", 320, 220),
             a="a spotted pattern",
             notes="Show a spotted fabric or T-shirt. SAY: 'I see spots. Spot, spot, spot. Again and again. This is a spotted pattern.' All say: 'This is a spotted pattern.'"),
        dict(prompt="What pattern do you see?", svg=swatch("stripy", 320, 220),
             a="a striped pattern",
             notes="Run a finger down each stripe: 'Stripe, stripe, stripe.' SAY: 'This is a striped pattern.' All say it. Find stripes on clothes in the room."),
    ],
    wedo=[
        dict(prompt="What pattern do you see?", svg=swatch("check", 320, 220),
             a="a check pattern",
             notes="ASK: 'What do you see?' (squares, lines across and down). SAY: 'This is a check pattern.' All say it."),
        dict(prompt="What pattern do you see?", svg=swatch("star", 320, 220),
             a="a star pattern",
             notes="ASK: 'What pattern do you see?' A child answers with the stem: 'This is a star pattern.' Then show the flower pattern."),
        dict(prompt="Clap, jump, clap, jump. Copy the pattern.", svg=actions(["clap", "jump", "clap", "jump", "clap", "jump"], s=86),
             a="children copy: clap, jump, clap, jump",
             notes="Say and do: 'clap, jump, clap, jump.' Children join in. Then 'hands up, hands down'. SAY: 'We can do a pattern with actions too. I can hear a pattern.'"),
        dict(prompt="Find the T-shirts with a pattern. Then find a pattern in our classroom.", svg=shirts(["spotty", None, "stripy", "check", "star"], s=96, gap=18),
             a="T-shirts 1, 3, 4 and 5 (spots, stripes, checks, stars). Not number 2: it is plain. Then any pattern in the room: “This is a ___ pattern.”",
             notes="Children look at clothes, rugs and walls. A child points to a pattern and names it with the stem. Others check: 'Does it happen again and again?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the spotted T-shirt.", svg=_w(shirts([None, "spotty", "stripy"], s=110)),
             a="the spotted T-shirt (middle)"),
        dict(stars=1, prompt="Match the same patterns. Draw a line.", svg=match([swatch("stripy", 90, 70), swatch("spotty", 90, 70), swatch("star", 90, 70)], [swatch("star", 90, 70), swatch("stripy", 90, 70), swatch("spotty", 90, 70)], gap=50),
             a="striped to striped, spotted to spotted, star to star"),
        dict(stars=2, prompt="Circle the check pattern.", svg=_w(side(*[frame(swatch(p, 120, 100), pad=6) for p in ("star", "check", "spotty")], gap=24)),
             a="the check pattern (middle)"),
        dict(stars=3, prompt="Complete the stripes.", svg=scarf(w=360, h=170, stripes_done=2),
             a="the dashed stripes colored in red"),
    ],
    exit=[
        dict(wide=True, prompt="Show a pattern. Say: “This is a ___ pattern.”", svg=shirts(["stripy", "spotty", "flower"], s=150), work="",
             a="any shirt named: striped, spotted or flower pattern"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Circle the striped T-shirt.", svg=_w(shirts(["stripy", None, "spotty"], s=100)),
         a="the striped T-shirt (left)"),
    dict(stars=1, extra=True, prompt="Circle the star pattern.", svg=_w(side(*[frame(swatch(p, 110, 90), pad=6) for p in ("check", "spotty", "star")], gap=22)),
         a="the star pattern (right)"),
    dict(stars=2, extra=True, prompt="Match the same patterns. Draw a line.", svg=match([swatch("check", 90, 70), swatch("flower", 90, 70), swatch("spotty", 90, 70)], [swatch("spotty", 90, 70), swatch("check", 90, 70), swatch("flower", 90, 70)], gap=50),
         a="check to check, flower to flower, spotted to spotted"),
    dict(stars=2, extra=True, prompt="Circle the T-shirt with no pattern.", svg=_w(shirts(["check", "flower", None], s=100)),
         a="the plain T-shirt (right)"),
    dict(stars=3, extra=True, prompt="Complete the stripes.", svg=scarf(w=440, h=150, stripes_done=2),
         a="the 4 dashed stripes colored in red"),
]
L["warm4"] = [dict(L["warm"][0]["low"], strand="Capacity", when="last week"), dict(L["warm"][1]["high"], strand="Sorting", when="last month")]
L["student_intro"] = "In this lesson we will find and name patterns."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 2 · Step 4 · Explore simple patterns"
L["guide_url"] = "https://drive.google.com/file/d/19DgydUApYqcyEuGN6CKyOtl8QGq8DeNT/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A pattern shows the same thing again and again. Children find patterns and say: “This is a ___ pattern.”</p>
<div class="dnm"><b>Do not miss:</b> ask “Does it happen again?” Patterns can be seen (stripes) and heard or done (clap, jump).</div>
<h4>Key model</h4><p>Fabric and clothes: spotted, striped, check, star, flower.</p>
<h4>Avoid</h4><p>Continuing a pattern or naming the repeating unit (next lesson).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: holds more (capacity, this week), red buttons (sorting, earlier). Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a shape.</li><li>Copy an action: clap, jump.</li></ul>
<div class="dnm"><b>Gate:</b> my turn, your turn with one jump and one clap before action patterns.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>pattern</b> = the same thing again and again</li><li><b>spotted</b> = lots of spots</li><li><b>striped</b> = lots of stripes</li></ul>
<h4>Teacher words</h4><ul><li>“What pattern can you see?”</li><li>“What pattern can you hear?”</li><li>“What do you notice?”</li></ul>
<h4>Routine</h4><p>Look, touch the repeats (spot, spot, spot), say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A spotted fabric: spot, spot, spot.</li><li>A striped fabric: stripe, stripe, stripe.</li><li>Say: “This is a ___ pattern.”</li></ol>
<h4>Watch for</h4><ul><li><b>Calls any picture a pattern:</b> “Does it happen again and again?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Check and star patterns, the clap and jump action pattern, find patterns in the classroom.</p>
<h4>Watch for</h4><ul><li><b>Stops the action pattern after one go:</b> “Again! Clap, jump, clap, jump.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Fabric squares on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find and name a spotted and a striped pattern. Leave the ★★★ stripes until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, talk and point)</h4><ul><li>Child points to a pattern and says: “This is a ___ pattern.”</li><li>If time: clap, tap, clap, tap. “Is it a pattern? Why?” (yes, it happens again)</li></ul>
<h4>Show call</h4><p>Show a plain T-shirt and a striped one. “Which has a pattern? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“This is a ___ pattern.” “I can see a ___ pattern.” “I can hear a pattern.”</p><h4>Support</h4><p>Real fabric squares to touch and match.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 2 Step 4 slides and adult-led ideas (pattern books, action patterns, In and Out the Dusty Bluebells, Bear Hunt). Materials: fabric squares and clothes with spotted, striped, check, star and flower patterns; crayons.</p>""",
}
L["warm_guide"] = _gd(intro="We start with capacity and sorting.", point="Warm-up is review: holds more (this week) and sort by color.",
                      ell="Say “holds more” and “red”, children repeat.", tier2="Show a real bucket and cup.",
                      watch="Circling the mug (it is nearer). Response: “Which can more go into?”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the star.", steps=["Point to each shape.", "Find the star: circle it.", "Name the other shape: “a circle”."],
        point="Name shapes first, so we can see them repeat in patterns.", say="“What shape is it? How do you know?”", ell="Frame: “It is a ___.”",
        tier2="Give shape cards to hold.", watch="Naming the color only. Response: “Yes, yellow. What shape? Look at its points.”"),
    _gd(intro="Copy me: clap, jump.", steps=["Watch me: clap, jump.", "Your turn: clap, jump."],
        point="Copy an action: do the same thing in the same order.", say="“Do what I do. What did I do first?”", ell="My turn, your turn.", tier2="Hold the child's hands for the clap.",
        watch="Doing a different action. Response: “Watch again. Clap. Jump. Same as me.”", stuck="Gate: my turn, your turn with one action at a time."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find and name patterns.", point="A pattern shows the same thing again and again.",
                       ell="Pre-teach 3 words: pattern (point again and again), spotted (dot fingers), striped (draw lines in the air).",
                       student="“This is a ___ pattern.” Rehearse: choral, partner, on your own.",
                       tier2="Touch real fabric: spot, spot, spot.",
                       watch="Saying “dots” and “lines” only. Response: “Yes. Dots again and again: a spotted pattern.”")
for p, g in zip(L["ido"], [
    _gd(intro="Look at this fabric. What do you see?", steps=["Touch the spots: spot, spot, spot.", "Say: “The spots happen again and again.”", "Say: “This is a spotted pattern.”"],
        tools=[{"k": "objects", "kind": "ball", "n": 8, "color": "red", "label": "Spots"}], point="Spots again and again make a spotted pattern: the same thing repeats.", say="“What pattern can you see? What happens again and again?”", student="“This is a spotted pattern.”",
        ell="Dot fingers in the air: spotted.", tier2="Touch real spotted fabric.", watch="Saying “black dots”. Response: “Yes. Spots again and again: spotted.”"),
    _gd(intro="Look at this fabric. What do you see?", steps=["Run a finger down each stripe.", "Say: “stripe, stripe, stripe”.", "Say: “This is a striped pattern.”"],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Stripes"}], point="Stripes again and again make a striped pattern.", say="“What do you notice? What happens again and again?”", student="“This is a striped pattern.”",
        ell="Draw lines in the air: striped.", tier2="Touch real striped fabric.", watch="Saying “lines”. Response: “Yes, lines again and again: stripes.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Look at this fabric. What pattern?", steps=["Look: lines across and lines down.", "Say: “This is a check pattern.”"],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}], point="A check pattern has lines across and lines down, again and again.", say="“What pattern can you see? How is it different from stripes?”", student="“This is a check pattern.”",
        ell="Teach “check” with a gesture: hands crossing.", tier2="Touch a check cloth.", watch="Calling it striped. Response: “Stripes go one way. Here lines go across AND down: check.”"),
    _gd(intro="Look at this fabric. What pattern?", steps=["Point to the stars.", "Say: “stars again and again”.", "Say: “This is a star pattern.”"],
        tools=[{"k": "objects", "kind": "star", "n": 8, "color": "yellow", "label": "Stars"}], point="A picture can repeat too: stars again and again make a star pattern.", say="“What pattern do you see? How do you know it is a pattern?”", student="“This is a star pattern.”",
        ell="Frame: “This is a ___ pattern.”", tier2="Point to each star with the child.", watch="Naming one star only. Response: “One star? Or stars again and again? Again and again is a pattern.”"),
    _gd(intro="Listen and watch: clap, jump, clap, jump.", steps=["Say and do: clap, jump.", "Do it again.", "Children join in."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 1, "items": "colors", "label": "AB, like clap, jump"}], point="Patterns can be done and heard too: clap, jump repeats again and again.", say="“What pattern can you hear? What repeats?”", student="“Clap, jump, clap, jump.”",
        ell="Say each action word as you do it.", tier2="Partner does it with the child.", watch="Clap, clap, jump. Response: “Watch: clap, jump. The same part again.”"),
    _gd(intro="Look around our classroom. Find a pattern.", steps=["Look at clothes, rugs, walls.", "Point to a pattern.", "Say the stem."],
        tools=[{"k": "objects", "kind": "ball", "n": 8, "color": "red", "label": "Spots"}, {"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Stripes"}, {"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}, {"k": "objects", "kind": "star", "n": 8, "color": "yellow", "label": "Stars"}], point="Patterns are all around us: anything that repeats again and again.", say="“Where can you see a pattern? How do you know it is a pattern?”", student="“This is a ___ pattern.”",
        ell="Frame: “I can see a ___ pattern.”", tier2="Give 2 choices: “Spotted or striped?”", watch="Pointing to a plain wall. Response: “Does anything happen again and again on it?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the 3 T-shirts. Find the spotted one.", steps=["Look at each T-shirt.", "Find the spots.", "Circle the spotted T-shirt."],
        tools=[{"k": "objects", "kind": "ball", "n": 8, "color": "red", "label": "Spots"}], point="★ The spotted T-shirt has spots again and again.", ell="Frame: “This is a spotted pattern.”", tier2="Touch real spotted fabric first.",
        tell="“Spotted has spots.”", watch="Circling the striped T-shirt. Response: “Spots or stripes? Which shirt has spots again and again?”"),
    _gd(intro="Match the same patterns.", steps=["Touch the striped square.", "Find the other striped square.", "Draw a line.", "Do the next ones."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Stripes"}, {"k": "objects", "kind": "ball", "n": 8, "color": "red", "label": "Spots"}, {"k": "objects", "kind": "star", "n": 8, "color": "yellow", "label": "Stars"}], point="★ Match by the pattern: the same thing repeats on both.", ell="Name each pattern as you match.", tier2="Do the first line together.",
        tell="“Same pattern, same pattern.”", watch="Matching by color only. Response: “Same color is not same pattern. Spots? Stars?”"),
    _gd(intro="Look at the 3 squares. Find the check pattern.", steps=["Look at each square.", "Find lines across and down.", "Circle it."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}], point="★★ A check pattern has lines across and down.", ell="Frame: “This is a check pattern.”", tier2="Show a real check cloth.",
        tell="“Check has lines across and down.”", watch="Circling the spotted square. Response: “Lines across and down? Spots are dots.”"),
    _gd(intro="The scarf has 2 stripes. Make it striped.", steps=["Look at the 2 red stripes.", "Find the dashed stripes.", "Color each one red."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 2, "items": "colors", "label": "Stripes"}], point="★★★ Stripes go again and again, so every dashed stripe gets the same color.", ell="Frame: “This is a striped pattern.”", tier2="Color one stripe together.",
        tell="“Color every dashed stripe.”", watch="Coloring the gaps. Response: “Color the dashed stripes only, so stripe and gap repeat.”",
        reveals="Makes a pattern that repeats. Skip if overloaded."),
    _gd(intro="Look at the 3 T-shirts. Find the striped one.", steps=["Look at each T-shirt.", "Find the stripes.", "Circle the striped T-shirt."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Stripes"}], point="★ The striped T-shirt has stripes again and again.", ell="Frame: “This is a striped pattern.”", tier2="Touch real striped fabric first.",
        tell="“Striped has stripes.”", watch="Circling the spotted T-shirt. Response: “Spots or stripes? Which shirt has lines again and again?”"),
    _gd(intro="Look at the 3 squares. Find the star pattern.", steps=["Look at each square.", "Find the stars.", "Circle it."],
        tools=[{"k": "objects", "kind": "star", "n": 8, "color": "yellow", "label": "Stars"}], point="★ A star pattern has stars again and again.", ell="Frame: “This is a star pattern.”", tier2="Show star wrapping paper.",
        tell="“Look for the stars.”", watch="Circling the spotted square. Response: “Spots are round dots. Stars have points.”"),
    _gd(intro="Match the same patterns.", steps=["Touch the check square.", "Find the other check square.", "Draw a line.", "Do the next ones."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}, {"k": "objects", "kind": "flower", "n": 8, "color": "pink", "label": "Flowers"}, {"k": "objects", "kind": "ball", "n": 8, "color": "red", "label": "Spots"}], point="★★ Match by the pattern: the same thing repeats on both squares.", ell="Name each pattern as you match.", tier2="Do the first line together.",
        tell="“Same pattern, same pattern.”", watch="Joining the first square to the first square. Response: “Is it the same pattern? Look along the other side.”"),
    _gd(intro="Look at the 3 T-shirts. Find the one with no pattern.", steps=["Look at each T-shirt.", "Ask: “Does anything happen again and again?”", "Circle the plain T-shirt."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}, {"k": "objects", "kind": "flower", "n": 8, "color": "pink", "label": "Flowers"}], point="★★ A plain T-shirt has no pattern: nothing happens again and again.", ell="Frame: “This T-shirt has no pattern.”", tier2="Show a plain T-shirt and a patterned one.",
        tell="“Find the one with nothing again and again.”", watch="Circling the check T-shirt. Response: “Lines across and down, again and again: that is a pattern. Which one has none?”"),
    _gd(intro="The scarf has 2 stripes. Make it striped.", steps=["Look at the 2 red stripes.", "Find the 4 dashed stripes.", "Color each one red."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 2, "items": "colors", "label": "Stripes"}], point="★★★ Stripes go again and again, so all 4 dashed stripes get the same red.", ell="Frame: “This is a striped pattern.”", tier2="Color one stripe together.",
        tell="“Color every dashed stripe.”", watch="Stopping after 1 or 2 stripes. Response: “Look to the end of the scarf. Are there more dashed stripes?”",
        reveals="Makes a longer pattern that repeats. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the T-shirts. Show a pattern.", steps=["Point to one T-shirt.", "Say: “This is a ___ pattern.”"],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Stripes"}, {"k": "objects", "kind": "ball", "n": 8, "color": "red", "label": "Spots"}], point="Notice and name a pattern; say what repeats.", reveals="Names a pattern with the stem. Note who needs the word given.",
        ell="Frame: “This is a ___ pattern.”", tier2="Give a choice: “Spotted or striped?”",
        watch="No pattern word. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(2), w.same("sock", ["shell", "leaf", "sock"], when="last month"), _E[1], _E[0]])

# ---- qw7 b15 (26 Nov additions): pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _sup26(L, cards):
    """cards: {section: [support or (tools, support), ...]}; puts tools first in a note that has none and adds the
    support card at the end of each problem's note."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            tools, sup = c if isinstance(c, tuple) else (None, c)
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


_SP = {"k": "objects", "kind": "ball", "n": 8, "color": "red", "label": "Spots"}
_ST = {"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Stripes"}
_STAR = {"k": "objects", "kind": "star", "n": 8, "color": "yellow", "label": "Stars"}
_sup26(L, {
    "prereq": [
        ([{"k": "objects", "items": [{"kind": "star", "n": 1, "color": "yellow"}]}, {"k": "shapes2d", "shape": "circle"}],
         _S(["Hold a star shape and a circle shape.", "Feel the points on the star. Feel the round circle."], ["Point to each shape.", "Count the points on the star: 5. The circle has none."],
            "“The star has points. The circle is round.”", [{"k": "objects", "items": [{"kind": "star", "n": 1, "color": "yellow"}]}, {"k": "shapes2d", "shape": "circle", "show": ["sides"]}])),
        ([{"k": "patternmaker", "pattern": "AB", "repeats": 1, "blanks": 0, "items": "colors", "label": "AB, like clap, jump"}],
         _S(["Say “clap” and clap. Say “jump” and jump.", "The child does the same after you."], ["Point to the clap picture, then the jump picture.", "Do each one as you point."],
            "“First clap, then jump.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 1, "blanks": 1, "items": "colors"}])),
    ],
    "ido": [
        _S(["Hold up spotted fabric.", "Touch each spot: spot, spot, spot.", "The spots go again and again."], ["Draw a square.", "Draw spots all over it."],
           "“Spots again and again make a spotted pattern.”", [_SP]),
        _S(["Hold up striped fabric.", "Run a finger down each stripe: stripe, stripe, stripe."], ["Draw lines across a square, one under another.", "Color every other stripe."],
           "“Stripes again and again make a striped pattern.”", [_ST]),
    ],
    "wedo": [
        _S(["Hold up check fabric (a tea towel).", "Run a finger across a line, then down a line."], ["Draw lines across a square, then lines down.", "Color every other little square."],
           "“Lines across and lines down make a check pattern.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}]),
        _S(["Hold up star fabric or wrapping paper.", "Touch each star: star, star, star."], ["Draw a square.", "Draw stars all over it."],
           "“Stars again and again make a star pattern.”", [_STAR]),
        _S(["Clap, jump, clap, jump with the class.", "Say each word as you do it."], ["Point to each picture and do it.", "Say what comes next: clap."],
           "“Clap, jump goes again and again: a pattern.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 1, "items": "colors", "label": "AB, like clap, jump"}]),
        _S(["Walk around the room with a child.", "Touch a pattern on a rug, a shirt or the wall.", "Ask: “What goes again and again?”"], ["Point to each T-shirt and name its pattern.", "Find one like it in the room."],
           "“If it happens again and again, it is a pattern.”", [_SP, _ST, _STAR]),
    ],
    "youdo": [
        _S(["Touch spotted fabric, then plain and striped fabric."], ["Point to each T-shirt.", "Find the spots. Circle that T-shirt."],
           "“Spots again and again: spotted.”", [_SP]),
        _S(["Give out fabric squares: striped, spotted, star.", "Put each one on the one that is the same."], ["Name the first pattern.", "Find the same one on the other side. Draw a line."],
           "“Same pattern, same thing again and again.”", [_ST, _SP, _STAR]),
        _S(["Hold up check, star and spotted fabric.", "Find the one with lines across and down."], ["Run a finger along the lines on each square.", "Circle the one with lines across and down."],
           "“Lines across and down: check.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}]),
        _S(["Lay red and white paper strips: red, white, red, white.", "Add the next strips the same way."], ["Point to each stripe and say its color.", "Color each dashed stripe red, like the others."],
           "“Stripes go again and again, so every dashed stripe is red.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 2, "items": "colors", "label": "Stripes"}]),
        _S(["Touch striped fabric, then plain and spotted fabric."], ["Point to each T-shirt.", "Find the stripes. Circle that T-shirt."],
           "“Stripes again and again: striped.”", [_ST]),
        _S(["Hold up check, spotted and star fabric.", "Find the one with stars."], ["Point to each square.", "Touch a star. Circle that square."],
           "“Stars again and again: a star pattern.”", [_STAR]),
        _S(["Give out fabric squares: check, flower, spotted.", "Put each one on the one that is the same."], ["Name the first pattern.", "Find the same one on the other side. Draw a line."],
           "“Same pattern, same thing again and again.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}, {"k": "objects", "kind": "flower", "n": 8, "color": "pink", "label": "Flowers"}, _SP]),
        _S(["Hold up a plain T-shirt and a check T-shirt.", "Touch each one: does anything happen again and again?"], ["Point to each T-shirt.", "Circle the one with nothing again and again."],
           "“No spots, no stripes, no flowers: no pattern.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 4, "blanks": 0, "items": "colors", "label": "Check"}, {"k": "objects", "kind": "flower", "n": 8, "color": "pink", "label": "Flowers"}]),
        _S(["Lay red and white paper strips: red, white, red, white.", "Add 4 more red strips, with white between."], ["Point to each stripe and say its color.", "Color each dashed stripe red, to the end."],
           "“Stripes go again and again, to the end of the scarf.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 2, "items": "colors", "label": "Stripes"}]),
    ],
    "exit": [
        _S(["Hold up striped, spotted and flower fabric.", "The child picks one and touches what repeats."], ["Point to a T-shirt.", "Say what you see again and again."],
           "“This is a ___ pattern.”", [_ST, _SP, {"k": "objects", "kind": "flower", "n": 8, "color": "pink", "label": "Flowers"}]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 2."],
          point="The last number we say tells how many: 2.", ell="Frame: “There are 2 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Saying 1, 2, 3. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 2}],
          support=_S(["Put a counter on each dot.", "Move each one off as you count: 1, 2."], ["Draw the 2 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 2.”", [{"k": "dotcards", "n": 2}, {"k": "fingers", "n": 2}])),
    _gd26(intro="In this box we find the one that is the same.", steps=["Look at the sock at the top.", "Look at each picture below.", "Circle the sock."],
          point="The same means it matches: a sock and a sock.", ell="Frame: “This is the same. It is a sock.”", tier2="Match real socks.",
          watch="Circling the shell or the leaf. Response: “Is it a sock? Look again.”", tools=[{"k": "objects", "items": [{"kind": "sock", "n": 2, "color": "purple"}, {"kind": "leaf", "n": 1, "color": "green"}]}],
          support=_S(["Hold up a sock.", "Find the same in a basket: a shell, a leaf, a sock."], ["Point to the top sock.", "Point to each picture: same or not?"],
                     "“A sock matches a sock.”", [{"k": "objects", "items": [{"kind": "sock", "n": 2, "color": "purple"}, {"kind": "leaf", "n": 1, "color": "green"}]}])),
    _gd26(intro="In this box we find all the red buttons.", steps=["Look at each button.", "Find the red ones.", "Circle the 2 red buttons."],
          point="We sort by color: all the red ones, big or small.", ell="Frame: “These buttons are red.”", tier2="Sort real buttons into a red pot.",
          watch="Circling only one red button. Response: “Is there another red one?”", tools=[{"k": "objects", "items": [{"kind": "ball", "n": 2, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "blue", "size": "small"}, {"kind": "ball", "n": 1, "color": "yellow", "size": "small"}]}],
          support=_S(["Put out 4 buttons: 2 red, a blue, a yellow.", "Put the red ones in a red hoop."], ["Point to each button and say its color.", "Circle each red one."],
                     "“Red, red: both go together.”", [{"k": "objects", "items": [{"kind": "ball", "n": 2, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "blue", "size": "small"}, {"kind": "ball", "n": 1, "color": "yellow", "size": "small"}]}])),
    _gd26(intro="In this box we find the one that holds more.", steps=["Look at the bucket and the mug.", "Ask: which holds more water?", "Circle the bucket."],
          point="The bucket is bigger inside, so it holds more.", ell="Frame: “The bucket holds more.”", tier2="Pour a mug of water into a bucket.",
          watch="Circling the mug. Response: “Pour the mug into the bucket. Is the bucket full?”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0.3]}],
          support=_S(["Fill a mug with water.", "Pour it into an empty bucket.", "The bucket is not full: it holds more."], ["Draw the bucket.", "Color the mug of water at the bottom: only a little."],
                     "“The mug did not fill the bucket, so the bucket holds more.”", [{"k": "jug", "scale": False, "jugs": [1, 0.3]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Patterns around us: the fabric's own picture (spots, stars: picture counters or a scattered
# dot card; stripes, check: patternmaker and grid paper to color), and actionpattern (planned) for clap, jump.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
c = lambda s, i, j=0, **k: bt.card(L, s, i, j, **k)
GR = {"k": "grid", "cols": 6, "rows": 6}
SPOT = bt.DC(8, "scatter")
CJ = lambda r, bl: bt.AP("AB", r, bl, acts=["clap", "jump"])
_sb(L, {
    "warm": [[bt.DC(2), bt.FD(2, "dice"), bt.FG(2)],
             [o("warm", 1), bt.OBS(("sock", 1, "purple"), ("sock", 1, "purple"))],
             [o("warm", 2), bt.VE(["red"], ["red button", "red button", "blue button", "yellow button"])],
             [o("warm", 3), bt.JG(0.3, 1)]],
    "prereq": [[o("prereq", 0), c("prereq", 0, 1)], [CJ(1, 0), o("prereq", 1)]],
    "ido": [[o("ido", 0), SPOT], [o("ido", 1), GR, CJ(4, 0)]],
    "wedo": [[o("wedo", 0), GR], [o("wedo", 1), SPOT], [CJ(3, 1), o("wedo", 2)], [o("wedo", 3, 0), o("wedo", 3, 1), o("wedo", 3, 2)]],
    "youdo": [[o("youdo", 0), SPOT], [o("youdo", 1, 0), o("youdo", 1, 1), o("youdo", 1, 2)], [o("youdo", 2), GR],
              [o("youdo", 3), bt.PM("AB", "colors", 2, 2), GR],
              [o("youdo", 4), GR], [o("youdo", 5), SPOT], [o("youdo", 6, 0), o("youdo", 6, 1), o("youdo", 6, 2)],
              [o("youdo", 7, 0), o("youdo", 7, 1)], [o("youdo", 8), bt.PM("AB", "colors", 3, 2), GR]],
    "exit": [[o("exit", 0, 0), o("exit", 0, 1), c("exit", 0, 2)]],
})
_sst(L, {
    "warm": [(bt.CT(2), bt.DC(2)), (o("warm", 1), o("warm", 1)), (o("warm", 2), bt.VE(["red"], ["red button", "red button", "blue button", "yellow button"])), (o("warm", 3), bt.JG(0.3, 1))],
    "prereq": [(bt.PB(["triangle", "hexagon"]), c("prereq", 0, 1)), (CJ(1, 1), o("prereq", 1))],
    "ido": [(o("ido", 0), SPOT), (o("ido", 1), GR)],
    "wedo": [(o("wedo", 0), GR), (o("wedo", 1), SPOT), (CJ(2, 1), o("wedo", 2)), (o("wedo", 3, 1), o("wedo", 3, 0))],
    "youdo": [(o("youdo", 0), SPOT), (o("youdo", 1, 0), o("youdo", 1, 1)), (o("youdo", 2), GR), (bt.PM("AB", "colors", 2, 2), o("youdo", 3)),
              (o("youdo", 4), GR), (o("youdo", 5), SPOT), (o("youdo", 6, 0), o("youdo", 6, 1)), (o("youdo", 7, 0), o("youdo", 7, 1)), (bt.PM("AB", "colors", 3, 2), o("youdo", 8))],
    "exit": [(o("exit", 0, 0), o("exit", 0, 1))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dotcards', 'n': 2, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the sock (on the right)', tool={'k': 'objects', 'items': [{'kind': 'sock', 'n': 2, 'color': 'purple'}, {'kind': 'leaf', 'n': 1, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to all the red buttons.', correct_when='Points to the 2 red buttons', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 2, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'blue', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'yellow', 'size': 'small'}]}),
        dict(mode='point', prompt='Point to the one that holds more.', correct_when='Points to the bucket', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.3]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the star.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the star (on the right) and says the other shape: a circle', tool={'k': 'objects', 'items': [{'kind': 'star', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='say', prompt='Copy me: clap, jump.', frame='I clap, then I ___.', correct_when='Does it (or says it while the adult does it): the child claps, then jumps'),
    ],
    "ido": [
        dict(mode='say', prompt='What pattern do you see?', frame='I can see ___.', correct_when='Says it (or points while the adult says it): a spotted pattern', tool={'k': 'objects', 'kind': 'ball', 'n': 8, 'color': 'red', 'label': 'Spots'}),
        dict(mode='say', prompt='What pattern do you see?', frame='I can see ___.', correct_when='Says it (or points while the adult says it): a striped pattern', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 4, 'blanks': 0, 'items': 'colors', 'label': 'Stripes'}),
    ],
    "wedo": [
        dict(mode='say', prompt='What pattern do you see?', frame='I can see ___.', correct_when='Says it (or points while the adult says it): a check pattern', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 4, 'blanks': 0, 'items': 'colors', 'label': 'Check'}),
        dict(mode='say', prompt='What pattern do you see?', frame='I can see ___.', correct_when='Says it (or points while the adult says it): a star pattern', tool={'k': 'objects', 'kind': 'star', 'n': 8, 'color': 'yellow', 'label': 'Stars'}),
        dict(mode='say', prompt='Clap, jump, clap, jump: copy the pattern.', frame='Clap, jump, clap, ___.', correct_when='Does it (or says it while the adult does it): children copy: clap, jump, clap, jump'),
        dict(mode='point', prompt='Point to the T-shirts with a pattern.', choices=[1, 2, 3, 4, 5], at=[1, 3, 4, 5], answers=[1, 3, 4, 5], correct_when='Points to the spotty, stripy, check and star T-shirts (not the plain one); then names a pattern in the classroom: “This is a ___ pattern.”'),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the spotted T-shirt.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the spotted T-shirt (middle)', tool={'k': 'objects', 'kind': 'ball', 'n': 8, 'color': 'red', 'label': 'Spots'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['stripy', 'stripy'], ['spotty', 'spotty'], ['star', 'star']], correct_when='Moves or points each one to its match: striped to striped; spotted to spotted; star to star', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 4, 'blanks': 0, 'items': 'colors', 'label': 'Stripes'}),
        dict(mode='point', prompt='Point to the check pattern.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the check pattern (middle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 4, 'blanks': 0, 'items': 'colors', 'label': 'Check'}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to the dashed stripes colored in red', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 2, 'blanks': 2, 'items': 'colors', 'label': 'Stripes'}),
        dict(mode='point', prompt='Point to the striped T-shirt.', choices=['left', 'middle', 'right'], answer='left', at='left', correct_when='Points to the striped T-shirt (left)', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 4, 'blanks': 0, 'items': 'colors', 'label': 'Stripes'}),
        dict(mode='point', prompt='Point to the star pattern.', choices=['left', 'middle', 'right'], answer='right', at='right', correct_when='Points to the star pattern (right)', tool={'k': 'objects', 'kind': 'star', 'n': 8, 'color': 'yellow', 'label': 'Stars'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['check', 'check'], ['flower', 'flower'], ['spotty', 'spotty']], correct_when='Moves or points each one to its match: check to check; flower to flower; spotted to spotted', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 4, 'blanks': 0, 'items': 'colors', 'label': 'Check'}),
        dict(mode='point', prompt='Point to the T-shirt with no pattern.', choices=['left', 'middle', 'right'], answer='right', at='right', correct_when='Points to the plain T-shirt (right)', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 4, 'blanks': 0, 'items': 'colors', 'label': 'Check'}),
        dict(mode='point', prompt='Point to each stripe you will color red.', correct_when='Points to each of the 4 dashed stripes (they are colored red)', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 3, 'blanks': 2, 'items': 'colors', 'label': 'Stripes'}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “This is a ___ pattern.”?', frame='This is a ___ pattern.', correct_when='Says it (or points while the adult says it): any shirt named: striped, spotted or flower pattern', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 4, 'blanks': 0, 'items': 'colors', 'label': 'Stripes'}),
    ],
})
