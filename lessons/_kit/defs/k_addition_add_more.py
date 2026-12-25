"""Kindergarten · Addition - add more.
Sources: WRM Y1 Autumn Block 2 Step 9 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: First / Then / Now story bands,
two-color ten frames (first group red, the more added in yellow), a bead string, plain dirham coins and a big
0 to 10 number line with jumps, big and uncluttered for SPED/ELL Kindergarten students.
Upgraded 24 Nov (yb06): 4-box spaced warm-up, student intro, intro / steps / tools on every note, Qatari coins,
US spelling (Mom), 4-page Kindergarten sheet."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils  # noqa: F401
from lessons import BOX, SBOX, yes_no, choices, _gd, coins_svg
from defs._k_addition import (tf2, pw, ftn, ftn_rows, nline, beads, group, rect_big, circle_big, add_sent, ftn_stem, TF,  # noqa: F401
                              RED, YEL, BLU)
from defs._k_w09 import trk, vrods
from defs._k_addition import icon

_F = 'font-family="Andika, sans-serif"'


def soft(s):
    """A ten frame (or any picture) whose white squares are only for counters, not numbers: a near-white fill,
    so the sheet does not read the squares as write-in number boxes (it would force the whole page width)."""
    return s.replace('fill="white"', 'fill="#fdfdfd"')


def tfs(a, b=0, cell=40, write=False):
    """two-color ten frame (a red, then b yellow) for a half-width cell."""
    return soft(tf2(a, b, cell=cell, write=write))


def bands(kind, first, more, now=False, col=None, col2=None, s=30, write=True, v=1):
    """First / Then / Now as 3 compact stacked bands (small natural size, so a half-width sheet cell stays short; the
    sheet grows the picture into any free space). kind: an _k_addition icon, or "coin" for plain gray "1 dh" coins.
    Then shows only the new ones with a red +. Now: all of them, or an empty band with "?" (now=False)."""
    col2 = col2 or col
    lw, per, pad, gap = 78, 5, 6, 5
    W = lw + per * (s + gap) + 2 * pad
    y, body = 2, ""
    rows = (("First", [col] * first), ("Then", [col2] * more), ("Now", ([col] * first + [col2] * more) if now else None))
    for i, (lab, cols) in enumerate(rows):
        n = len(cols) if cols else 0
        lines = max(1, (n + per - 1) // per)
        h = lines * (s + gap) + 6
        body += (f'<rect x="2" y="{y}" width="{W-4}" height="{h}" rx="8" fill="{"#fff8e1" if i == 2 else "#fbfbfb"}" stroke="#222" stroke-width="2"/>'
                 f'<text x="10" y="{y+h/2+7}" {_F} font-size="20" font-weight="bold">{lab}</text>')
        if i == 1:
            body += f'<text x="{lw-6}" y="{y+h/2+9}" {_F} font-size="28" font-weight="bold" text-anchor="end" fill="{RED}">+</text>'
        if cols is None:
            body += f'<text x="{lw + (W-lw)/2}" y="{y+h/2+10}" {_F} font-size="28" text-anchor="middle" fill="#999">?</text>'
        elif n == 0:
            body += f'<text x="{lw+pad+s/2}" y="{y+h/2+9}" {_F} font-size="26" text-anchor="middle">0</text>'
        for j, c in enumerate(cols or []):
            cx = lw + pad + s / 2 + (j % per) * (s + gap)
            cy = y + 3 + s / 2 + gap / 2 + (j // per) * (s + gap)
            if kind == "coin":
                body += (f'<circle cx="{cx}" cy="{cy}" r="{s/2}" fill="#efefef" stroke="#333" stroke-width="1.8"/>'
                         f'<text x="{cx}" y="{cy+s*0.14}" {_F} font-size="{s*0.4:.1f}" font-weight="bold" text-anchor="middle">{v} dh</text>')
            else:
                body += icon(kind, cx, cy, s * 0.95, c)
        y += h + 5
    out = svg._svg(W, y - 3, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out


def NL(start, to, extra=()):
    """numberline tool cfg: 0 to 10, start marked, the jumps from start to `to`."""
    return {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [start, *extra],
            "jumps": [[v, v + 1, str(v + 1 - start)] for v in range(start, to)]}


L = dict(
    id="K_Addition_add_more", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "numberline", "rekenrek"],
    grade="Kindergarten",
    title="Addition - add more",
    ican="I can start with a group, add more and find how many now.",
    ccss="K.OA.A.2",
    wrm="WRM Year 1 · Autumn Block 2 · Step 9",
    warm_domains=["Counting", "Shape", "Compare", "Tens and ones"],
    warm=[
        dict(low=dict(q=f'Circle the <b>smaller</b> number.{choices([9, 4])}', a="4", slide="Which is smaller: 9 or 4?"),
             high=dict(q=f'Circle the <b>biggest</b> number.{choices([14, 11, 19])}', a="19", slide="Which is biggest: 14, 11 or 19?")),
        dict(low=dict(q=f'Circle the number <b>six</b>.{choices([9, 6, 2])}', a="6", slide="Which number is six: 9, 6 or 2?"),
             high=dict(q=f'Circle the number <b>thirteen</b>.{choices([30, 13, 3])}', a="13", slide="Which number is thirteen: 30, 13 or 3?")),
        dict(low=dict(q=f'Circle the <b>rectangle</b>.<div class="vis">{wshapes("tri", "rect", "circle")}</div>', a="the rectangle (2nd shape)", slide="Circle the rectangle."),
             high=dict(q=f'Circle the shape that is <b>not</b> a circle.<div class="vis">{wshapes("circle_s", "tri_thin", "circle")}</div>', a="the thin triangle (2nd shape)", slide="Circle the shape that is not a circle.")),
        dict(low=dict(q=f'Circle the <b>shorter</b> pencil.<div class="vis">{wpencils(130, 200)}</div>', a="the top pencil", slide="Circle the shorter pencil."),
             high=dict(q=f'Circle the <b>shortest</b> pencil.<div class="vis">{wpencils(150, 90, 200)}</div>', a="the middle pencil", slide="Circle the shortest pencil.")),
    ],
    prereq=[
        dict(q=f'Count on.<div class="vis">{trk([6, 7, None], cell=88, h=56, fs=30)}</div>', a="8", slide="Start at 6. Count on: 6, 7, ___"),
        dict(q=f'How many in all?<div class="vis">{tfs(4, 3)}</div><p class="big">{SBOX}</p>', a="7", slide="4 red and 3 yellow. How many in all?"),
        dict(q=f'<b>1 more</b> than 5 is<p class="big">{SBOX}</p>', a="6", slide="1 more than 5 is ___"),
    ],
    intro=dict(
        vocab=[("more", "a bigger amount"), ("add", "put more with it"), ("now", "how many at the end")],
        svg=bands("counter", 3, 2, now=True, col=RED, col2=YEL, s=34, write=False),
        rule="Start with the first group. Add more. Count on to find how many now.",
        stem="First there were ___. Then ___ more. Now there are ___.",
    ),
    ido=[
        dict(prompt="3 birds on a tree. 2 more birds come.", svg=bands("bird", 3, 2, now=True, col=BLU, col2="#7fb3ff"),
             work=add_sent(), a="First 3. Then 2 more. Now there are 5. 3 + 2 = 5",
             notes="DO: Point to the First band: 'First there were 3 birds.' Point to the Then band: 'Then 2 more birds came.' Point to the Now band: 'Now there are 5 birds.' Write 3 + 2 = 5. SAY: '3 add 2 more is equal to 5.'"),
        dict(prompt="4 children play. 2 more come. Jump on the number line.", svg=nline(4, 2, circles=(4, 6), lo=2, write=True, unit=60, fs=40),
             work=add_sent(), a="4 + 2 = 6",
             notes="DO: Find 4 and put your finger on it. SAY: 'First there are 4.' Make 2 jumps, counting the jumps: '1, 2.' Read where you land: 6. 'Now there are 6. 4 + 2 = 6.' Start on 4, never on 0."),
    ],
    wedo=[
        dict(prompt="7 children sit at a table. 2 more sit down.", svg=tfs(7, 2, write=True),
             work=add_sent(), a="7 + 2 = 9",
             notes="ASK: 'How many first? How many more? How many now?' Count on from 7: '8, 9.' Partners say: 'First there were 7. Then 2 more. Now there are 9.'"),
        dict(prompt="Tell the story. Write the number sentence.", svg=beads(4, 1),
             work=add_sent(), a="First there were 4. Then 1 more. Now there are 5. 4 + 1 = 5",
             notes="DO: Use a bead string or rekenrek. Slide 4 red beads across: 'First 4.' Slide 1 yellow bead: 'Then 1 more.' 'Now 5.' Partners tell the story, then write 4 + 1 = 5."),
        dict(prompt="Start on 7. Jump 3 more.", svg=nline(7, 3, circles=(7,), lo=2, write=True, unit=60, fs=40),
             work=add_sent(), a="7 + 3 = 10",
             notes="ASK: 'Where do we start?' Point to 7. 'Make 3 jumps.' Count the jumps, not the numbers: '1, 2, 3.' 'Where do we land?' 10. 7 + 3 = 10."),
        dict(prompt="Mo has 4 stickers. Mo gets some more. Now Mo has 7. How many more?", svg=nline(4, 3, circles=(4, 7), lo=2, write=True, unit=60, fs=40),
             work=f'<p class="frame">4 + {BOX} = 7</p>', a="3 more. 4 + 3 = 7",
             notes="ASK: 'How many first?' 4. 'How many now?' 7. 'How many jumps from 4 to 7?' Count the jumps: 1, 2, 3. Mo got 3 more. 4 + 3 = 7."),
    ],
    youdo=[
        dict(stars=1, prompt="2 frogs. 4 more frogs jump in. How many now?", svg=bands("frog", 2, 4),
             work=add_sent(), a="6 frogs. 2 + 4 = 6"),
        dict(stars=1, prompt="5 children on the bus. 2 more get on. How many now?", svg=bands("child", 5, 2, col=BLU, col2="#e85d9a"),
             work=add_sent(), a="7 children. 5 + 2 = 7"),
        dict(stars=1, prompt="6 counters. Add 1 more.", svg=tfs(6, 1, write=True),
             work=add_sent(), a="6 + 1 = 7"),
        dict(stars=2, prompt="Start on 3. Jump 4 more.", svg=nline(circles=(3,), lo=2, write=True, unit=60, fs=40),
             work=add_sent(3, 4), a="7. 3 + 4 = 7"),
        dict(stars=2, prompt="Mo has 4 coins. Bilal gives Mo 5 more coins. How many coins now?", svg=bands("coin", 4, 5),
             work=add_sent(), a="9 coins. 4 + 5 = 9"),
        dict(stars=2, prompt="Start on 6. Jump 3 more.", svg=nline(circles=(6,), lo=2, write=True, unit=60, fs=40),
             work=add_sent(6, 3), a="9. 6 + 3 = 9"),
        dict(stars=3, prompt="Khadija has 3 coins. Mom gives Khadija some more. Now Khadija has 8. Draw more to make 8.", svg=tfs(3, write=True),
             work=f'<p class="frame">3 + {BOX} = 8</p>', a="5 more. 3 + 5 = 8"),
        dict(stars=3, prompt="5 counters. 0 more. Esraa says now there are 6. Is Esraa right?", svg=tfs(5, write=True),
             work=yes_no() + add_sent(5, 0), a="No. 5 + 0 = 5. Adding 0 changes nothing"),
    ],
    exit=[
        dict(prompt="First there were 6. Then 2 more. How many now?", svg=tfs(6, 2),
             work=f'<p class="frame">6 + 2 = {BOX}</p>', a="8. 6 + 2 = 8"),
        dict(prompt="Start on 5. Jump 3 more. Where do you land?", svg=nline(circles=(5,), lo=2, write=True, unit=60, fs=40),
             work=f'<p class="frame">5 + 3 = {BOX}</p>', a="8. 5 + 3 = 8"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 9 · Addition - add more"
L["guide_url"] = "https://drive.google.com/file/d/13DTPjpWjhM99SuIx1QgxxRTHOhIYnt1p/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Adding more means starting with a group and making it bigger: “First there were ___. Then ___ more were added. Now there are ___ in all.”</p>
<div class="dnm"><b>Do not miss:</b> count on from the first number, do not start again at 1. On the number line, start on the first number, not on 0.</div>
<h4>Key model</h4><p>Ten frame: the first group in red, the more in yellow. Then the number line: jumps from the start number.</p>
<h4>Avoid</h4><p>Clearing the frame and recounting from 1. Jumps that start at 0. “Add together” (2 groups) was the last lesson: today one group grows.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting, shape, money, tens and ones.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on from a number: 6, 7, 8.</li><li>Add 2 groups together (last lesson): 4 + 3 = 7.</li><li>1 more than a number: 1 more than 5 is 6.</li></ul>
<div class="dnm"><b>Gate:</b> if a child must recount a set from 1 to say how many, or cannot say 1 more, secure that first. Run the instructional assistant pre-teach: 3 red counters, then add 3 yellow.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>more</b> = a bigger amount</li><li><b>add</b> = put more with it</li><li><b>now</b> = how many at the end (in all)</li></ul>
<h4>Teacher words</h4><ul><li>“How many were there first?”</li><li>“How many more are added?”</li><li>“Count on. Do not start again at 1.”</li><li>“How many are there now?”</li><li>“What is the addition sentence?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it (first, then, now), write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show the first group. Say how many.</li><li>Add more in a second color.</li><li>Count on the new ones: do not restart at 1.</li><li>Say the first, then, now story.</li><li>Write first + more = now.</li><li>Then the number line: start on the first number and jump.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the start as one of the more (3 then “3, 4”):</b> “You already have 3. The next one is 4.”</li><li><b>Recounts from 1:</b> cover the first group. “That is 5. Count on: 6, 7.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “First there were ___.” Partner B says “Then ___ more. Now there are ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Number line jumps start at 0:</b> “Find and point to the first number. Now jump.”</li><li><b>Missing part guessed (Mo):</b> “How many first? How many now? Count the jumps between.”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers (3 + 1) on a ten frame first, then come back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, two-color counters, 1 dh coins and a 0 to 10 number line on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: add more on a ten frame, count on, complete ___ + ___ = ___. Leave the number line and the ★★★ questions until adding more on the frame is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>First 6, then 2 more: 6 + 2 = 8. Shows: adds more and writes the sentence.</li><li>Start on 5, jump 3: land on 8. Shows: jumps from the start number, not from 0.</li></ul>
<h4>Show call</h4><p>Show 4 red counters on a ten frame, then add 4 yellow: “Tell me the first, then, now story. What is the addition sentence?” (4 + 4 = 8)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone. More practice is on the Extra Practice sheet.</p>
<h4>Sentence stem</h4><p>“First there were ___. Then ___ more. Now there are ___.” “___ + ___ = ___.”</p><h4>Support</h4><p>Ten frames, two-color counters, 1 dh coins and a 0 to 10 number line on the tables. Students can draw in the empty Now bands and on the number lines.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “I see ___.” “The number is ___.”",
    tier2="Read every box aloud. Let students point first. Help: touch each counter once; trace each shape with a finger; find both numbers on a number track; touch each ten rod and say “10, 20”, then count the ones.",
    watch="Box 4: counting every cube in a rod as 1. Response: “A rod is 1 ten. Count the rods: 10, 20. Then the ones.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count on from 6.",
        steps=["Touch 6, then 7.", "Say the next number.", "Write 8."],
        tools=[{"k": "numbertrack", "from": 6, "to": 8, "hide": [8], "marker": 6}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6]}],
        point="Count on from a number, not from 1, because the 6 is already counted.", say="“Start at 6. Count on: 7, 8.”", ell="Teach “count on”: tap your head for 6, then hold up a finger for each new number. Students echo: “6, 7, 8.”",
        tier2="Use a number track and point to each number. Cover 1 to 5 with a card so they start at 6.", watch="Starting again at 1. Response: “6 is already said. Put your finger on 6. What comes next?”"),
    _gd(intro="In this problem we put 2 groups together.",
        steps=["Count the red: 4.", "Count on the yellow: 5, 6, 7.", "Write 7."],
        tools=[{"k": "tenframe", "count": 7}, {"k": "counters", "n": 4, "color": "red"}],
        point="Add 2 groups together (last lesson): the whole is both colors.", say="“How many red? How many yellow? How many in all?”", ell="Point and say “red”, “yellow”, “in all” (sweep your hand around both). Frame: “There are ___ in all.”",
        tier2="Put real red and yellow counters on the frame and touch each one once.", watch="Saying only one part (4). Response: “That is the red part. Count the yellow too. How many in all?”",
        stuck="Revisit the last lesson: combine 2 groups on a ten frame."),
    _gd(intro="In this problem we find 1 more than 5.",
        steps=["Show 5 fingers.", "Add 1 more finger.", "Say the next number: 6."],
        tools=[{"k": "numbertrack", "from": 3, "to": 8, "hide": [6], "marker": 5}, {"k": "tenframe", "count": 5}],
        point="1 more is the next number when we count. Adding more always starts here.", say="“5. 1 more. Next number?”", ell="Hold up 1 finger and say “1 more”. Frame: “1 more than 5 is ___.”",
        tier2="5 counters on a ten frame; add 1 and say the new number.", watch="Writing 4 (1 less). Response: “More is bigger. Count forward: 5, 6.”",
        stuck="Gate: if 1 more is not secure, practice on a number track before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will add more. We start with a group and it gets bigger.",
                       steps=["Show the First band: 3.", "Show the Then band: 2 more.", "Show the Now band: 5.", "Say the stem together."],
                       tools=[{"k": "tenframe", "count": 5}, {"k": "counters", "n": 3, "color": "red"}],
                       point="Adding more: start with a group, add more, find how many now. The first group stays, so we count on from it.",
                       ell="Pre-teach 3 words only: more, add, now. Act it out: hold 3 cubes, add 2 more, “now 5.”",
                       student="“First there were ___. Then ___ more. Now there are ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: first counters in red, the more in yellow, on a real ten frame. Do not clear and recount.",
                       watch="Thinking the new group is the answer. Response: “2 came. How many are there now, all of them?”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we tell a story. First 3 birds, then 2 more come.",
        steps=["Point to First: 3 birds.", "Point to Then: 2 more birds.", "Count on from 3: “4, 5.”", "Write 3 + 2 = 5."],
        tools=[{"k": "tenframe", "count": 3}, {"k": "counters", "n": 3, "color": "red"}],
        point="A first, then, now story: one group gets bigger. The 3 birds stay, so Now is 3 and 2 more.", say="“First there were 3. Then 2 more. Now there are 5.”", student="“First there were 3 birds. Then 2 more. Now there are 5.”",
        ell="Point to each band as you say First, Then, Now; students echo.", tier2="Act it out with 3 students, then 2 more join.",
        watch="Counting the 2 new birds as the answer. Response: “2 came. How many birds are on the tree now?”"),
    _gd(intro="In this problem we jump on a number line. We start on 4 and jump 2.",
        steps=["Put your finger on 4.", "Make 2 jumps: “1, 2.”", "Read where you land: 6.", "Write 4 + 2 = 6."],
        tools=[NL(4, 6), {"k": "numbertrack", "from": 0, "to": 10, "marker": 4}],
        point="Number line: start on the first number, then jump. Each jump is 1 more.", say="“Find 4. Make 2 jumps. Where do you land?”", student="“4 + 2 = 6.”",
        ell="Make a jump with your hand for each jump and say “jump”. Frame: “I start on 4. I land on 6.”", tier2="Use a floor number line: a student stands on 4 and takes 2 big steps.",
        watch="Starting at 0: 2 jumps from 0 land on 2, not 6. Response: “Point to 4 first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 7 children sit down. Then 2 more come.",
        steps=["Say the first number: 7.", "Touch the yellow: “8, 9.”", "Say the story with a partner.", "Write 7 + 2 = 9."],
        tools=[{"k": "tenframe", "count": 9}, {"k": "counters", "n": 7, "color": "red"}],
        point="Add more on a ten frame: count on from 7, because 7 is already there.", say="“How many first? How many more? How many now?”", ell="Partners say the story together, then one alone.",
        tier2="Cover the 7 red with your hand: “That is 7.” Then touch the yellow: “8, 9.”", watch="Saying “7, 8” for 2 more (counting the 7 again). Response: “7 is already there. Touch the first yellow: 8.”"),
    _gd(intro="In this problem we tell a story with beads.",
        steps=["Count the red beads: 4.", "Count the yellow bead: 1 more.", "Say: “Now there are 5.”", "Write 4 + 1 = 5."],
        tools=[{"k": "rekenrek", "beads": 20, "show": 5}, {"k": "tenframe", "count": 5}],
        point="Tell a first, then, now story from a bead string: the beads that moved are the more.", say="“How many first? How many moved across?”", ell="Slide the beads as you say “first”, “then”, “now”. Students echo each word with the slide gesture.",
        tier2="Use a real bead string or rekenrek.", student="“First there were 4. Then 1 more. Now there are 5.”",
        watch="Writing 4 + 5 (writing the now as the more). Response: “How many moved across? Just 1. So 4 + 1.”"),
    _gd(intro="In this problem we start on 7 and jump 3 more.",
        steps=["Put your finger on 7.", "Draw 3 jumps: “1, 2, 3.”", "Read where you land: 10.", "Write 7 + 3 = 10."],
        tools=[NL(7, 10), {"k": "tenframe", "count": 10}],
        point="Number line: jump from the start number. We count the jumps because each jump is 1 more.", say="“Where do we start? How many jumps? Where do we land?”", ell="Frame: “I start on 7. I jump 3. I land on ___.” Choral, then partner.",
        tier2="Draw the jumps with a finger first, then with a pencil. Say “1, 2, 3” on each arc.", watch="Counting the start number as a jump. Response: “Count the jumps, not the numbers. The first jump lands on 8.”"),
    _gd(intro="In this problem Mo has 4 stickers. Now Mo has 7. We find how many more.",
        steps=["Find 4 on the number line.", "Find 7.", "Count the jumps from 4 to 7: 3.", "Write 4 + 3 = 7."],
        tools=[NL(4, 7, extra=(7,)), {"k": "counters", "n": 4, "color": "red"}],
        point="Find how many more: count the jumps between first and now. The jumps show the more.", say="“How many first? How many now? How many jumps?”", ell="Teach “some more” means we do not know yet. Frame: “Mo got ___ more.”",
        tier2="Give 4 cubes and ask them to add cubes until there are 7, counting on.", watch="Writing 7 or 11 in the box. Response: “Mo has 7 now. How many did Mo get? Count the jumps.”",
        stuck="Build 4 on a ten frame and add counters until there are 7.", reveals="Can find an unknown amount added. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem 2 frogs are in the pond. 4 more jump in.",
        point="First, then, now: the 2 frogs stay, so count on the 4 new frogs.", steps="1. Count the first frogs: 2. 2. Count the frogs that jump in: 4. 3. Count on from 2: “3, 4, 5, 6.” 4. Write 2 + 4 = 6.",
        tools=[{"k": "tenframe", "count": 2}, {"k": "counters", "n": 4, "color": "yellow"}],
        tell="“Find the first frogs. Then count on the more. Do not start at 1 again.”", ell="Point to “frogs” and “jump in”; do a jump with your hand. Frame: “Now there are ___ frogs.”",
        tier2="Use real counters: 2, then 4 more.", watch="Writing 4 (only the new frogs). Response: “How many frogs are in the pond now, all of them?”"),
    _gd(intro="In this problem 5 children are on the bus. 2 more get on.",
        point="Count on from 5: the 5 children are still on the bus.", steps="1. Say the first number: 5. 2. Count on the children getting on: “6, 7.” 3. Write 5 + 2 = 7.",
        tools=[{"k": "tenframe", "count": 5}, NL(5, 7)],
        tell="“Say 5 in your head. Then count on 2 more on your fingers.”", watch="Counting all 7 from 1. Response: “There are 5. Count on: 6, 7.”", ell="Point: on the bus, getting on. Frame: “Now there are ___ children.”",
        tier2="Give a ten frame with 5 counters already on it; they add 2 more."),
    _gd(intro="In this problem we have 6 counters. We add 1 more.",
        point="Add 1 more: the next number, because 1 more is one step on.", say="“1 more than 6 is?”", steps="1. Count the counters: 6. 2. Add 1 more. 3. Say the next number: 7. 4. Write 6 + 1 = 7.",
        tools=[{"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 4, "to": 9, "marker": 6}],
        tell="“1 more is the next number when you count.”", ell="Hold up 1 finger and say “1 more”. Frame: “1 more than 6 is ___.”",
        tier2="Point to 6 on a number track and move one step.", watch="Writing 6 + 1 = 6 or 8. Response: “Put 1 more counter on. Count on: 7.”"),
    _gd(intro="In this problem we start on 3 and jump 4 more.",
        point="★★ Number line: draw the jumps from 3. Each jump adds 1.", steps="1. Put your finger on 3. 2. Draw 4 jumps, saying “1, 2, 3, 4.” 3. Read where you land: 7. 4. Write 7.",
        tools=[NL(3, 7), {"k": "tenframe", "count": 3}],
        tell="“Start on 3, not on 0. Count the jumps, not the numbers.”", ell="Make a jump with your hand for each jump. Frame: “I start on 3. I land on ___.”",
        tier2="Use a floor number line or a counter that jumps along the line first.", watch="Jumping from 0 and landing on 4. Response: “Put your finger on 3 first.”"),
    _gd(intro="In this problem Mo has 4 coins. Bilal gives Mo 5 more coins.",
        point="★★ Story with coins: count on from 4. Each 1 dh coin is 1 more.", ell="Read the story aloud twice. Point to Mo's coins, then Bilal's. Frame: “Now Mo has ___ coins.”", tier2="Use real 1 dh coins or counters.",
        steps="1. How many first? Mo has 4. 2. How many more? Bilal gives 5. 3. Count on from 4: “5, 6, 7, 8, 9.” 4. Write 4 + 5 = 9.",
        tools=[{"k": "coins", "coins": [1, 1, 1, 1, 1, 1, 1, 1, 1]}, {"k": "tenframe", "count": 4}],
        tell="“Find Mo's coins first. Then count on Bilal's coins.”", watch="Writing 4 + 5 = 10 from losing count. Response: “Show 5 fingers. Say 4, then count one per finger.”"),
    _gd(intro="In this problem we start on 6 and jump 3 more.",
        point="★★ Number line: draw the jumps from 6. The first jump lands on 7.", steps="1. Put your finger on 6. 2. Draw 3 jumps, saying “1, 2, 3.” 3. Read where you land: 9. 4. Write 9.",
        tools=[NL(6, 9), {"k": "tenframe", "count": 6}],
        tell="“The first jump goes to 7. Do not count 6 as a jump.”", ell="Students say each jump aloud with a jump gesture: “1, 2, 3.”",
        tier2="Cover the numbers before 6 with a card so they start in the right place.", watch="Counting 6 as the first jump, landing on 8. Response: “The first jump lands on 7. Count the jumps.”"),
    _gd(intro="In this problem Khadija has 3 coins. Mom gives Khadija more. Now Khadija has 8.",
        point="★★★ Missing amount: draw more to make 8. The new counters show how many Mom gave.", tier2="Add counters one at a time, counting on: 4, 5, 6, 7, 8.", reveals="Can find how many were added. Skip if overloaded.",
        steps="1. Khadija has 3 first. 2. Draw counters one at a time, counting on: “4, 5, 6, 7, 8.” 3. Count the new counters: 5. 4. Write 3 + 5 = 8.",
        tools=[{"k": "tenframe", "count": 3}, NL(3, 8, extra=(8,))],
        tell="“Stop drawing when you reach 8. Then count only the new ones.”", ell="Point to “some more” and “now Khadija has 8”. Frame: “Mom gave Khadija ___ more.”",
        watch="Writing 8 in the box. Response: “8 is how many now. How many did Mom give? Count the new ones.”"),
    _gd(intro="In this problem we add 0 more. We check what Esraa says.",
        point="★★★ Adding 0 changes nothing: no new counters, so the group stays 5.", student="“Esraa is wrong. 5 + 0 = 5. None were added.”", reveals="Understands zero as no change. Skip if overloaded.",
        steps="1. Count the counters: 5. 2. How many more? 0, none. 3. So now there are still 5. 4. Circle No. Write 5.",
        tools=[{"k": "tenframe", "count": 5}, {"k": "counters", "n": 5, "color": "red"}],
        tell="“0 more means you add nothing. Look: did the counters change?”", ell="Show an empty hand and say “zero, nothing”. Frame: “Esraa is wrong. Now there are ___.”",
        tier2="Hold 5 cubes, pretend to add from an empty hand, count again: still 5.", watch="Agreeing with Esraa (thinking add always means 1 more). Response: “How many did we add? 0. Did it get bigger?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add more. First 6, then 2 more.",
        steps=["Count the red: 6.", "Count on the yellow: 7, 8.", "Write 8."],
        tools=[{"k": "tenframe", "count": 8}],
        point="Add more and record the sentence.", reveals="Writes 6 + 2 = 8. Students who write 6 + 8 or 2 need tomorrow's pre-teach.",
        ell="Read the question aloud. Point to First and Then. Students may say the answer before writing.", tier2="Keep a ten frame and counters on the table; read the question twice.",
        watch="Writing 6 + 8 (putting the now in the more box). Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we start on 5 and jump 3 more.",
        steps=["Put your finger on 5.", "Jump 3: “1, 2, 3.”", "Write where you land: 8."],
        tools=[NL(5, 8)],
        point="Number line: jump from the start, not from 0.", reveals="Lands on 8. Students who answer 3 started at 0.",
        ell="Read “start on 5” and “jump 3” aloud and show the jump gesture once.", tier2="Read aloud; allow a finger on the line for each jump.",
        watch="Answering 3 or 7 (started at 0 or counted 5 as a jump). Note it for tomorrow's pre-teach."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'Count the counters.<div class="vis">{soft(tf2(8, cell=40))}</div><p class="big">{SBOX}</p>', a="8", slide="Count the counters.",
         strand="Counting", when="fluency", calc=False),
    dict(q=f'Circle the triangle.<div class="vis">{wshapes("square", "rect", "tri")}</div>', a="the triangle (3rd shape)", slide="Circle the triangle.",
         strand="Shape", when="last term", calc=False),
    dict(q=f'Circle the <b>greater</b> number.{choices([7, 4])}', a="7", slide="Circle the greater number: 7 or 4.",
         strand="Compare", when="last month", calc=False),   # was a money box (off-grade audit 27 Nov: money is 2.MD.C.8)
    dict(q=f'Count the tens and ones.<div class="vis">{vrods(2, s=16, ones=7)}</div><p class="big">{SBOX}</p>', a="27", slide="Count the tens and ones. What is the number?",
         strand="Tens and ones", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will add more. We start with a group, add more and find how many now."

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


TFA = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "frame", "parts": [a, b]}
add_support(L, {
    "prereq": [
        S(["Build a tower of 6 cubes. Say 6.", "Add 1 cube: 7. Add 1 more: 8."], ["Draw the track 6, 7, ___.", "Jump on 1 box: 8."],
          "“6 is already counted. We say the next numbers: 7, 8.”", [{"k": "numbertrack", "from": 6, "to": 8, "hide": [8], "marker": 6}]),
        S(["Put 4 red counters on a ten frame.", "Add 3 yellow counters.", "Touch each one once: 7."], ["Draw 4 red dots and 3 yellow dots.", "Count all the dots: 7."],
          "“Both colors together make the whole: 7.”", [TFA(4, 3)]),
        S(["Show 5 fingers.", "Put up 1 more finger. Count: 6."], ["Draw 5 dots and 1 more dot.", "Count all: 6."],
          "“1 more is the next number: 6.”", [{"k": "fingers", "n": 6, "hide": True}, {"k": "numbertrack", "from": 3, "to": 8, "hide": [6], "marker": 5}]),
    ],
    "ido": [
        S(["Put 3 blue counters in a row: First.", "Add 2 more in a new color: Then.", "Count on from 3: 4, 5. Now there are 5."],
          ["Draw 3 birds as 3 dots.", "Draw 2 more dots in a new color.", "Count on: 4, 5."],
          "“The 3 birds stay. 2 more come, so now there are 5.”", [TFA(3, 2), {"k": "numberline", "from": 0, "to": 10, "marks": [3], "jumps": [[3, 4, "1"], [4, 5, "2"]]}]),
        S(["Make a floor number line 0 to 10.", "Stand on 4. Take 2 big steps: 5, 6.", "Say: “I land on 6.”"],
          ["Draw a line 0 to 10. Ring 4.", "Draw 2 jumps: 5, 6."], "“Start on 4. Each jump is 1 more. 2 jumps land on 6.”", [NL(4, 6), TFA(4, 2)]),
    ],
    "wedo": [
        S(["Put 7 red counters on a ten frame.", "Add 2 yellow counters.", "Say 7, then count on: 8, 9."], ["Draw 7 red dots, 2 yellow dots.", "Cover the red: say 7. Count on: 8, 9."],
          "“7 are already sitting. Count on the 2 new ones: 8, 9.”", [TFA(7, 2), NL(7, 9)]),
        S(["Slide 4 red beads across a bead string.", "Slide 1 yellow bead across.", "Count all the beads that moved: 5."], ["Draw 4 red beads and 1 yellow bead.", "Count on from 4: 5."],
          "“4 beads first, then 1 more bead. Now there are 5.”", [{"k": "rekenrek", "beads": 20, "show": 5}, TFA(4, 1)]),
        S(["Stand on 7 on a floor number line.", "Take 3 steps: 8, 9, 10."], ["Draw a line 0 to 10. Ring 7.", "Draw 3 jumps: 8, 9, 10."], "“Count the jumps: 1, 2, 3. We land on 10.”",
          [NL(7, 10), TFA(7, 3)]),
        S(["Give 4 cubes.", "Add cubes one at a time, counting on: 5, 6, 7.", "Count the new cubes: 3."], ["Draw a line. Ring 4 and 7.", "Draw jumps from 4 to 7. Count the jumps: 3."],
          "“The jumps from 4 to 7 are the more: 3.”", [NL(4, 7, extra=(7,)), {"k": "tenframe", "count": 4}]),
    ],
    "youdo": [
        S(["Put 2 counters for the frogs.", "Add 4 more counters.", "Count on from 2: 3, 4, 5, 6."], ["Draw 2 dots and 4 more dots.", "Count on from 2: 6."],
          "“2 frogs stay. 4 jump in. Now there are 6.”", [TFA(2, 4), NL(2, 6)]),
        S(["Put 5 counters for the children on the bus.", "Add 2 more.", "Say 5, then count on: 6, 7."], ["Draw 5 dots, then 2 more dots.", "Count on: 6, 7."],
          "“5 are on the bus. 2 more get on: 7.”", [TFA(5, 2), NL(5, 7)]),
        S(["Put 6 counters on a ten frame.", "Add 1 more. Count: 7."], ["Draw 6 dots. Draw 1 more.", "Count on: 7."], "“1 more than 6 is the next number: 7.”",
          [TFA(6, 1), {"k": "numbertrack", "from": 4, "to": 9, "marker": 6, "hide": [7]}]),
        S(["Stand on 3 on a floor number line.", "Take 4 steps: 4, 5, 6, 7."], ["Draw a line 0 to 10. Ring 3.", "Draw 4 jumps. Count them: 1, 2, 3, 4."],
          "“Start on 3. 4 jumps land on 7.”", [NL(3, 7), TFA(3, 4)]),
        S(["Give Mo 4 coins of 1 dh.", "Bilal gives 5 more 1 dh coins.", "Count on from 4: 5, 6, 7, 8, 9."], ["Draw 4 coins and 5 more coins.", "Count on from 4: 9."],
          "“Each 1 dh coin is 1 more. 4 and 5 more make 9.”", [{"k": "coins", "coins": [1] * 9}, TFA(4, 5)]),
        S(["Stand on 6 on a floor number line.", "Take 3 steps: 7, 8, 9."], ["Draw a line 0 to 10. Ring 6.", "Draw 3 jumps: 7, 8, 9."],
          "“The first jump lands on 7. 3 jumps land on 9.”", [NL(6, 9), TFA(6, 3)]),
        S(["Put 3 counters on a ten frame.", "Add counters one at a time, counting on: 4, 5, 6, 7, 8.", "Count the new counters: 5."],
          ["Draw 3 dots.", "Draw more dots until there are 8. Ring the new dots: 5."], "“3 and how many more make 8? Count on and count the new ones: 5.”",
          [{"k": "tenframe", "count": 3}, NL(3, 8, extra=(8,))]),
        S(["Put 5 counters on a ten frame.", "Show an empty hand: add 0.", "Count again: still 5."], ["Draw 5 dots.", "Draw 0 more dots. Count: 5."],
          "“0 more means nothing is added, so there are still 5, not 6.”", [{"k": "tenframe", "count": 5}, {"k": "fingers", "n": 5}]),
    ],
    "exit": [
        S(["Put 6 red counters and 2 yellow counters on a ten frame.", "Say 6, count on: 7, 8."], ["Draw 6 dots and 2 dots.", "Count on: 8."], "“6 and 2 more make 8.”", [TFA(6, 2)]),
        S(["Stand on 5 on a floor number line.", "Take 3 steps: 6, 7, 8."], ["Draw a line 0 to 10. Ring 5.", "Draw 3 jumps: 6, 7, 8."], "“Start on 5, not 0. 3 jumps land on 8.”", [NL(5, 8)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count 8 counters.", steps=["Touch each counter once.", "Say one number for each.", "Write the last number: 8."],
        point="The last number we say tells how many. 8 is 5 and 3 more on the ten frame.", ell="Frame: “There are 8 counters.”",
        tier2="Count the full row of 5, then count on: 6, 7, 8.", watch="Counting a counter twice. Response: “Touch each one once.”",
        tools=[{"k": "tenframe", "count": 8}],
        support=S(["Put 8 counters on a ten frame.", "Count the top row: 5. Count on: 6, 7, 8."], ["Draw 8 dots on a ten frame.", "Check off each dot as you count."],
                  "“A full row is 5. 5 and 3 more is 8.”", [{"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides.", "Circle the shape with 3 sides."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Trace each shape with a finger.", watch="Circling the rectangle. Response: “Count the sides: 3 or 4?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "rectangle", "triangle"], "hideNames": True}],
        support=S(["Hold a square, a rectangle and a triangle block.", "Run a finger around each. Count the sides."], ["Draw a triangle.", "Number its 3 sides."],
                  "“3 straight sides: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "rectangle", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we find the greater number: 7 or 4.", steps=["Find 4 on the number track.", "Find 7 on the number track.", "7 comes later, so 7 is greater. Circle 7."],
        point="On a number track the number that comes later is greater.", ell="Frame: “7 is greater than 4.”",
        tier2="Build 7 and 4 as cube towers and compare.", watch="Circling 4. Response: “Which tower is taller? Which number comes later?”",
        tools=[{"k": "numbertrack", "from": 1, "to": 10, "marker": 4}],
        support=S(["Build a tower of 7 cubes and a tower of 4 cubes.", "Stand them side by side. The taller tower is 7."], ["Draw 7 dots and 4 dots in 2 rows.", "Match them in pairs. 7 has more."],
                  "“7 is more than 4. 7 is greater.”", [{"k": "numbertrack", "from": 1, "to": 10, "marker": 4}])),
    _gd(intro="In this box we count tens and ones.", steps=["Touch each rod: 10, 20.", "Count on the ones: 21, 22 ... 27.", "Write 27."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “2 tens and 7 ones is 27.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 2, "ones": 7}],
        support=S(["Put 2 tens rods and 7 cubes on the table.", "Touch the rods: 10, 20. Touch the cubes: 21 to 27."], ["Draw 2 long sticks and 7 dots.", "Write 10, 20 under the sticks. Count on the dots."],
                  "“2 tens is 20. 7 more ones make 27.”", [{"k": "bundles", "tens": 2, "ones": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 27}])),
]

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
# R7/qw7 merge (page cap 4): K pictures stay full size, so the I Do model is on the slides only too
L["ido"][0]["sheet"] = False

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 4}, {"k": "compare", "a": 7, "b": 4}, {"k": "cube", "towers": [7, 4]}],
        [{"k": "bundles", "tens": 2, "ones": 7}, {"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 27, "frames": 3}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 6, "to": 8, "hide": [8], "marker": 6}, {"k": "numberline", "from": 6, "to": 8, "labels": "all", "marks": [{"at": 8, "show": "?", "answer": 8}]}, {"k": "cube", "towers": [6, 7, 8]}],
        [{"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "numbertrack", "from": 2, "to": 9, "hide": [6], "marker": 5}, {"k": "cube", "towers": [5, 6]}, {"k": "tenframe", "count": 5}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 3, "count2": 2}, {"k": "storymat", "scene": "tree", "item": "bird", "start": 3, "change": 2, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4], "jumps": [[4, 5, "1"], [5, 6, "2"]]}, {"k": "storymat", "scene": "bus", "item": "child", "start": 4, "change": 2, "action": "join"}, {"k": "tenframe", "count": 4, "count2": 2}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 7, "count2": 2}, {"k": "storymat", "scene": "bus", "item": "child", "start": 7, "change": 2, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [7, 2], "answer": 9}],
        [{"k": "rekenrek", "beads": 20, "show": 5}, {"k": "tenframe", "count": 4, "count2": 1}, {"k": "partwhole", "whole": "?", "parts": [4, 1], "answer": 5}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [7], "jumps": [[7, 8, "1"], [8, 9, "2"], [9, 10, "3"]]}, {"k": "tenframe", "count": 7, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [7, 3], "answer": 10}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4, 7], "jumps": [[4, 5, "1"], [5, 6, "2"], [6, 7, "3"]]}, {"k": "storymat", "scene": "plate", "item": "sticker", "start": 4, "change": 3, "action": "join"}, {"k": "tenframe", "count": 4, "count2": 3}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 2, "count2": 4}, {"k": "storymat", "scene": "pond", "item": "frog", "start": 2, "change": 4, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [2, 4], "answer": 6}],
        [{"k": "tenframe", "count": 5, "count2": 2}, {"k": "storymat", "scene": "bus", "item": "child", "start": 5, "change": 2, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [5, 2], "answer": 7}],
        [{"k": "tenframe", "count": 6, "count2": 1}, {"k": "partwhole", "whole": "?", "parts": [6, 1], "answer": 7}, {"k": "cube", "towers": [6, 1]}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [3], "jumps": [[3, 4, "1"], [4, 5, "2"], [5, 6, "3"], [6, 7, "4"]]}, {"k": "tenframe", "count": 3, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7}],
        [{"k": "coins", "coins": [1, 1, 1, 1, 1, 1, 1, 1, 1]}, {"k": "storymat", "scene": "plate", "item": "counter", "start": 4, "change": 5, "action": "join"}, {"k": "tenframe", "count": 4, "count2": 5}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6], "jumps": [[6, 7, "1"], [7, 8, "2"], [8, 9, "3"]]}, {"k": "tenframe", "count": 6, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}],
        [{"k": "tenframe", "count": 3, "count2": 5}, {"k": "storymat", "scene": "plate", "item": "counter", "start": 3, "change": 5, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [3, 5], "answer": 8}],
        [{"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": "?", "parts": [5, 0], "answer": 5}, {"k": "cube", "towers": [5, 0]}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 6, "count2": 2}, {"k": "partwhole", "whole": "?", "parts": [6, 2], "answer": 8}, {"k": "cube", "towers": [6, 2]}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5], "jumps": [[5, 6, "1"], [6, 7, "2"], [7, 8, "3"]]}, {"k": "tenframe", "count": 5, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}),
        ({"k": "shapes2d", "shapes": ["square", "rectangle", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "cube", "towers": [7, 4]}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 4}),
        ({"k": "bundles", "tens": 2, "ones": 7}, {"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}),
    ],
    "prereq": [
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 6, "to": 7}),
        ({"k": "tenframe", "count": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "fingers", "n": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
    ],
    "ido": [
        ({"k": "countmat", "n": 3, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4], "jumps": [[4, 5, "1"], [5, 6, "2"]]}, {"k": "storymat", "scene": "bus", "item": "child", "start": 4, "change": 2, "action": "join"}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "rekenrek", "beads": 20, "show": 5}, {"k": "tenframe", "count": 4, "count2": 1}),
        ({"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [7], "jumps": [[7, 8, "1"], [8, 9, "2"], [9, 10, "3"]]}, {"k": "tenframe", "count": 7, "count2": 3}),
        ({"k": "cube", "n": 4}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4, 7], "jumps": [[4, 5, "1"], [5, 6, "2"], [6, 7, "3"]]}),
    ],
    "youdo": [
        ({"k": "countmat", "n": 2, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "countmat", "n": 5, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [3], "jumps": [[3, 4, "1"], [4, 5, "2"], [5, 6, "3"], [6, 7, "4"]]}, {"k": "tenframe", "count": 3, "count2": 4}),
        ({"k": "coins", "coins": [1, 1, 1, 1, 1, 1, 1, 1, 1]}, {"k": "storymat", "scene": "plate", "item": "counter", "start": 4, "change": 5, "action": "join"}),
        ({"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6], "jumps": [[6, 7, "1"], [7, 8, "2"], [8, 9, "3"]]}, {"k": "tenframe", "count": 6, "count2": 3}),
        ({"k": "tenframe", "count": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line", "parts": [6, 2]}),
        ({"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5], "jumps": [[5, 6, "1"], [6, 7, "2"], [7, 8, "3"]]}, {"k": "tenframe", "count": 5, "count2": 3}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='point', prompt='Point to the triangle.', at=3, correct_when='Points to the triangle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'rectangle', 'triangle'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 4], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 4}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[26, 27, 28], answer=27, correct_when='Shows the 27 card: 27', tool={'k': 'bundles', 'tens': 2, 'ones': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 6, 'to': 8, 'hide': [8], 'marker': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numbertrack', 'from': 2, 'to': 9, 'hide': [6], 'marker': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): First 3. Then 2 more. Now there are 5. 3 + 2 = 5', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 4 + 2 = 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [4], 'jumps': [[4, 5, '1'], [5, 6, '2']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 7 + 2 = 9', tool={'k': 'tenframe', 'count': 7, 'count2': 2}),
        dict(mode='say', prompt='Say the number sentence.', frame='First there were ___.', correct_when='Says it (or points while the adult says it): First there were 4. Then 1 more. Now there are 5. 4 + 1 = 5', tool={'k': 'rekenrek', 'beads': 20, 'show': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 7 + 3 = 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [7], 'jumps': [[7, 8, '1'], [8, 9, '2'], [9, 10, '3']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 more. 4 + 3 = 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [4, 7], 'jumps': [[4, 5, '1'], [5, 6, '2'], [6, 7, '3']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 frogs. 2 + 4 = 6', tool={'k': 'tenframe', 'count': 2, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 children. 5 + 2 = 7', tool={'k': 'tenframe', 'count': 5, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 6 + 1 = 7', tool={'k': 'tenframe', 'count': 6, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 3 + 4 = 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [3], 'jumps': [[3, 4, '1'], [4, 5, '2'], [5, 6, '3'], [6, 7, '4']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many coins with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 coins. 4 + 5 = 9', tool={'k': 'coins', 'coins': [1, 1, 1, 1, 1, 1, 1, 1, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9. 6 + 3 = 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [6], 'jumps': [[6, 7, '1'], [7, 8, '2'], [8, 9, '3']]}),
        dict(mode='build', prompt='Put more counters to make 8.', correct_when='Builds it: 5 more. 3 + 5 = 8', tool={'k': 'tenframe', 'count': 3, 'count2': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Esraa right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 5 + 0 = 5. Adding 0 changes nothing', tool={'k': 'tenframe', 'count': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. 6 + 2 = 8', tool={'k': 'tenframe', 'count': 6, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. 5 + 3 = 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [5], 'jumps': [[5, 6, '1'], [6, 7, '2'], [7, 8, '3']]}),
    ],
})
