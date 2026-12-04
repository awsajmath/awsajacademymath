#!/usr/bin/env python3
"""Weekly decisions page for the teacher (Tim).

The reviewers' "teacher to decide" items, the open design questions and the Arabic word-bank terms
marked "check" go on ONE short page per week, grouped by grade and lesson. Each item is one line:
a numbered question, 2 or 3 lettered options and what we suggest. Tim answers with numbers and letters.

Run (from lessons/_kit):
    python3 make_decisions.py                       # write decisions/<monday>.md and copy to /mnt/project-files/wrm-decisions/
    python3 make_decisions.py --answer 2026-11-23 "1B 2A 7C"   # record Tim's reply, then rebuild the page
    python3 make_decisions.py --check               # list review items that are not on the page yet (for the next run)

Files (lessons/_kit/decisions/):
    <monday>.md      the page for that week (e.g. 2026-11-23.md)
    answers.json     key -> chosen option ("B"; "B*" = left out of the reply, so our suggestion; "ok" for a settled
                     note). Answered keys are left off the page. --answer fills in every item the reply left out.
    numbers.json     key -> the number it has on its week's page. Numbers never change, so a reply
                     to an older copy of the page still means the same items.

Every item has a stable key. To add items in a later week, add entries to ITEMS with week="YYYY-MM-DD" (a Monday).
Review reports are read from handoff/reviews/ (the "teacher to decide" sections) so --check can show anything
new that is not mapped to an item, a settled note or the SKIP list.
"""
import os, re, sys, json, glob, shutil, datetime, importlib

KIT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(KIT, 'decisions')
REVIEWS = os.path.join(KIT, 'handoff', 'reviews')
COPY_TO = '/mnt/project-files/wrm-decisions'
WEEK1 = '2026-11-23'                     # the week the first items were found (Monday)

GRADES = [('ALL', 'All grades'), ('PK', 'PK4'), ('K', 'Kindergarten'), ('G1', 'Grade 1'), ('G2', 'Grade 2'),
          ('G3', 'Grade 3'), ('G4', 'Grade 4'), ('G5', 'Grade 5')]

# Lesson titles in case the lesson defs cannot be imported (the live titles are used when they can).
TITLES = {
    'PK_Represent_4_and_5': 'Represent 4 and 5', 'PK_Subitise_4_and_5': 'Subitize 4 and 5',
    'PK_Describe_position': 'Describe position', 'PK_Shapes_in_the_environment': 'Shapes in the environment',
    'PK_1_less': '1 less', 'K_Order_numbers_to_20': 'Order numbers to 20', 'K_20_30_40_and_50': '20, 30, 40 and 50',
    'K_Count_in_10s': 'Count in 10s', 'K_The_number_line_to_100': 'The number line to 100', 'G1_Count_in_3s': 'Count in 3s',
    'G1_Add_across_a_10': 'Add across a 10', 'G1_Subtract_from_a_10': 'Subtract from a 10',
    'G1_Subtract_two_2digit_across_10': 'Subtract two 2-digit numbers (across a 10)', 'G1_Draw_2D_shapes': 'Draw 2D shapes',
    'G1_Lines_of_symmetry_on_shapes': 'Lines of symmetry on shapes', 'G2_Make_decisions': 'Make decisions',
    'G2_Apply_number_bonds_within_10': 'Apply number bonds within 10', 'G2_Estimate_answers': 'Estimate answers',
    'G2_Add_and_subtract_on_a_number_line': 'Add and subtract within 100 on a number line (jumps of tens and ones)',
    'G2_Reasoning_about_multiplication': 'Reasoning about multiplication',
    'G3_Partition_shapes_into_equal_areas': 'Partition shapes into equal areas', 'G3_Count_beyond_1': 'Count beyond 1',
    'G3_Fractions_on_a_number_line': 'Fractions on a number line', 'G3_Roman_numerals': 'Roman numerals',
    'G3_Round_to_nearest_10_100_or_1000': 'Round to the nearest 10, 100 or 1,000',
    'G4_Efficient_division': 'Efficient division', 'G4_Multiply_2digit_by_2digit': 'Multiply a 2-digit number by a 2-digit number',
    'G4_Divide_4digit_by_1digit': 'Divide a 4-digit number by a 1-digit number', 'G4_Multiples': 'Multiples',
    'G4_Order_fractions_less_than_1': 'Order fractions less than 1',
    'G4_Equivalent_to_a_unit_fraction': 'Find fractions equivalent to a unit fraction',
    'G5_Multiply_decimals_by_integers': 'Multiply decimals by integers',
    'G5_Multiply_and_divide_decimals_in_context': 'Multiply and divide decimals in context', 'G5_Common_factors': 'Common factors',
    'G5_Divide_decimals_by_integers': 'Divide decimals by integers', 'G5_Form_expressions': 'Form expressions',
}

# ---------------------------------------------------------------------------------------------------------------
# Items. key: stable id. grade: ALL/PK/K/G1..G5. lesson: lesson id, None (general) or 'several'.
# q: the question with its facts. opts: the options. sug: the suggested letter and a few words why.
# src: where it came from (review file#bullet number, or a note); used by --check.
# ---------------------------------------------------------------------------------------------------------------
ITEMS = [
    # All grades: design questions
    dict(key='all.box-shape', grade='ALL', q='Answer boxes, "twice as tall as wide":',
         opts=['exactly 2 tall to 1 wide', 'taller than before, width fitted to the answer (now)'], sug='B, long answers still fit',
         src=['handoff:box-shape']),
    dict(key='all.money-over-100', grade='ALL', q='Money of 100¢ or more:', opts=['write $1.00', 'write 100¢'],
         sug='A', src=['handoff:money-100']),
    dict(key='all.money-tool-plain-number', grade='ALL',
         q='Money tool: a price typed as a plain number (like 5) counts as whole dollars or riyals when notes show.',
         opts=['OK', 'always type ¢ or $'], sug='A', src=['handoff:money-tool']),
    dict(key='all.numberline-jumps', grade='ALL', q='Number-line tool: the jumps',
         opts=['start hidden and appear one by one (now)', 'all show at once'], sug='A, students predict each jump',
         src=['handoff:numberline-jumps']),
    dict(key='all.title-spelling', grade='ALL',
         q='Lesson titles use US spelling (Recognize, Subitize), though White Rose step names are UK. 3 titles changed; their web addresses stayed the same.',
         opts=['keep US titles', 'use the White Rose spelling'], sug='A', src=['lead:title-spelling']),
    dict(key='all.visualizer', grade='ALL', q='Teacher notes, the class camera:', opts=['"visualizer"', '"document camera"'],
         sug='B, the usual US word', src=['lead:visualizer']),
    dict(key='all.page1-shrink', grade='ALL',
         q='Some sheets shrink page 1 a little so the warm-up and check fit on one page.',
         opts=['keep shrinking', 'keep full size and run onto page 2'], sug='A, page 1 stays one page', src=['notes:page1-eased']),
    dict(key='all.rollout', grade='ALL',
         q='When you approve the 7 sample lessons, we update all 171 lessons (new sheet layout, extra practice) and put them live:',
         opts=['all at once', 'one grade at a time, you look at each'], sug='B', src=['handoff:rollout']),
    dict(key='all.carry-word', grade='ALL',
         q='White Rose\'s teacher PDFs say "carry". Our lessons say "exchange".',
         opts=['keep "exchange"', 'add "regroup" (the US word) beside it'], sug='A', src=['review_G2.md#3']),
    dict(key='all.board-example-changed', grade='ALL',
         q='When the guide\'s board example (show call) matched a lesson problem, we changed one of them. In 9 lessons (Grade 2: 4, Grade 3: 5) we changed the board example and kept White Rose\'s problem in the lesson.',
         opts=['fine', 'always keep White Rose\'s board example'], sug='A', src=['review_existing_W10_G2.md#1', 'review_existing_W10_G3.md#1']),
    dict(key='all.same-fact-new-model', grade='ALL',
         q='Some facts come back in a new picture or form (only 6 bonds to 10; inverse facts; a check like the board example). No problem repeats exactly.',
         opts=['fine', 'make every number new where we can'], sug='A',
         src=['review_existing_G1.md#1', 'review_existing_K.md#3', 'review_existing_W10_G1.md#7', 'review_existing_W10_G2.md#2',
              'review_existing_W10_G4.md#4', 'review_existing_W10_G5.md#4', 'review_existing_W10_K.md#1', 'review_existing_W10_K.md#2',
              'review_existing_W10_K.md#6']),
    dict(key='all.learn-shows-ido1', grade='ALL',
         q='In many lessons the Learn or intro picture shows the I Do 1 example and its answer.',
         opts=['fine, it previews I Do', 'use a different example'], sug='A',
         src=['review_G3.md#2', 'review_existing_W10_G2.md#3', 'review_existing_W10_G4.md#4', 'review_existing_W10_G5.md#3',
              'review_existing_W10_K.md#3']),

    # PK4
    dict(key='pk.represent45.tracing', grade='PK', lesson='PK_Represent_4_and_5',
         q='Children match numerals (White Rose: "matched, not written"). Our rules allow tracing.',
         opts=['match only', 'bring tracing back'], sug='A', src=['review_PK.md#1']),
    dict(key='pk.subitize45.how-see', grade='PK', lesson='PK_Subitise_4_and_5',
         q='We still ask "How did you see it?" Children may say "3 and 1".', opts=['keep the question', 'remove it'],
         sug='A, White Rose allows it', src=['review_PK.md#2']),
    dict(key='pk.position.pictures', grade='PK', lesson='PK_Describe_position',
         q='"Behind" shows a child peeking out; the chair is a simple side view.', opts=['fine', 'redraw them'], sug='A',
         src=['review_PK.md#3', 'notes:pk-behind']),
    dict(key='pk.shapes.hat', grade='PK', lesson='PK_Shapes_in_the_environment',
         q='The ★ "Trace the triangles" hat is a dotted triangle with a pom-pom and does not look much like a hat.',
         opts=['keep', 'redraw it'], sug='B', src=['review_PK.md#3']),
    dict(key='pk.shapes.tools', grade='PK', lesson='PK_Shapes_in_the_environment',
         q='Digital tools here are only timer, counters and cube.', opts=['fine', 'add the 2D shapes tool'], sug='B',
         src=['notes:pk-shapes-tools']),
    dict(key='pk.1less.zero', grade='PK', lesson='PK_1_less', q='We Do counts down to 0, as White Rose does.',
         opts=['keep', 'stop at 1'], sug='A', src=['notes:pk-1less-zero']),

    # Kindergarten
    dict(key='k.order20.yd3-range', grade='K', lesson='K_Order_numbers_to_20',
         q='You Do ★★★ accepts 10 to 16 counters (White Rose accepts 9 to 17).', opts=['keep', 'change to 9 to 17'],
         sug='B', src=['review_K.md#1']),
    dict(key='k.tens50.exit-40', grade='K', lesson='K_20_30_40_and_50',
         q='Exit 1 and I Do 3 are both "4 tens in 40" (different models); the step has only 4 numbers.',
         opts=['keep', 'change the exit number'], sug='A', src=['review_K.md#2']),
    dict(key='k.count10s.no-2s', grade='K', lesson='K_Count_in_10s',
         q='White Rose lists counting in 2s as a starting skill, but our K pacing teaches 2s in week 31, so the check uses tens words (fifty).',
         opts=['keep', 'use counting in 2s'], sug='A', src=['review_existing_K.md#1']),
    dict(key='k.nl100.tens-lines', grade='K', lesson='K_The_number_line_to_100',
         q='The guide says "avoid jumping in 10s", but White Rose\'s slides and worksheet use 10s lines. We kept 3 lines in 10s.',
         opts=['keep', 'change them to 1s lines'], sug='A', src=['review_existing_K.md#2']),

    # Grade 1
    dict(key='g1.count3s.exit-numbers', grade='G1', lesson='G1_Count_in_3s',
         q='The exit uses 63 to 78 and back from 90 (practice goes up to 60). The guide uses 3 to 18 and back from 30, already in practice.',
         opts=['keep', 'use the guide\'s numbers'], sug='A', src=['review_G1.md#1']),
    dict(key='g1.add-across-10.yellow', grade='G1', lesson='G1_Add_across_a_10',
         q='The ★ ten frames and base-10 pictures (7 + 5, 47 + 5) still show the added counters in yellow.',
         opts=['keep as a model', 'leave them blank'], sug='A', src=['review_existing_G1.md#3']),
    dict(key='g1.subtract-from-10.exit-model', grade='G1', lesson='G1_Subtract_from_a_10',
         q='Exit 1 shows the ten frames.', opts=['keep as support', 'remove them'], sug='B, the exit checks without help',
         src=['review_existing_W10_G1.md#1']),
    dict(key='g1.sub2digit.56-29', grade='G1', lesson='G1_Subtract_two_2digit_across_10',
         q='We Do 1 and We Do 4 both use 56 − 29.', opts=['keep', 'change one'], sug='B', src=['review_existing_W10_G1.md#2']),
    dict(key='g1.sub2digit.73-25-line', grade='G1', lesson='G1_Subtract_two_2digit_across_10',
         q='White Rose\'s number line for 73 − 25 is left out (the guide says skip it if the lesson is too full).',
         opts=['leave it out', 'add it'], sug='A', src=['review_existing_W10_G1.md#5']),
    dict(key='g1.draw2d.pentagon', grade='G1', lesson='G1_Draw_2D_shapes',
         q='White Rose\'s "5 vertices, so a pentagon" became "4 vertices, not a square or a rectangle" (the exit uses the pentagon idea).',
         opts=['keep ours', 'put the pentagon back in We Do'], sug='A', src=['review_existing_W10_G1.md#6']),
    dict(key='g1.symmetry.right-triangle', grade='G1', lesson='G1_Lines_of_symmetry_on_shapes',
         q='The right triangle is the non-example in I Do 2, You Do 1, You Do 4 and Exit 2.',
         opts=['keep', 'use other shapes in You Do'], sug='B', src=['review_existing_W10_G1.md#8']),

    # Grade 2
    dict(key='g2.make-decisions.unknown-start', grade='G2', lesson='G2_Make_decisions',
         q='White Rose\'s "find the starting number" problem (undo the steps) is left out.', opts=['leave it out', 'add it as ★★★'],
         sug='B', src=['review_existing_G2.md#1']),
    dict(key='g2.w08.two-digit', grade='G2', lesson='several',
         q='Week 8 adding and subtracting lessons use 2-digit numbers where White Rose uses 3-digit numbers.',
         opts=['keep 2-digit', 'use 3-digit'], sug='A', src=['review_existing_G2.md#2']),
    dict(key='g2.bonds10.pacing-order', grade='G2', lesson='G2_Apply_number_bonds_within_10',
         q='It is White Rose\'s first step of the block but comes in week 9, after Inverse operations and Make decisions.',
         opts=['keep the pacing', 'move it earlier'], sug='A', src=['review_existing_G2.md#3']),
    dict(key='g2.estimate.3nbt', grade='G2', lesson='G2_Estimate_answers',
         q='Lists Grade 3 rounding (3.NBT.A.1) beside 2.NBT.B.7, as the pacing does.', opts=['keep both', 'only 2.NBT.B.7'],
         sug='A', src=['review_G2.md#2']),
    dict(key='g2.nl-add-sub.dense', grade='G2', lesson='G2_Add_and_subtract_on_a_number_line',
         q='The half-width number lines have a mark for every 1 (about 40 marks), dense for SPED students.',
         opts=['keep half width', 'make them full width (sheet gets taller)'], sug='B', src=['review_existing_W10_G2.md#5']),
    dict(key='g2.reasoning.array-labels', grade='G2', lesson='G2_Reasoning_about_multiplication',
         q='Arrays are labeled both ways: 2 rows of 5 is 2 × 5 in the check but 5 × 2 in You Do 2.',
         opts=['keep both (it is a turn-around lesson)', 'one way: rows × columns'], sug='B', src=['review_existing_W10_G2.md#6']),

    # Grade 3
    dict(key='g3.partition.hexagon', grade='G3', lesson='G3_Partition_shapes_into_equal_areas',
         q='We Do C: a hexagon cut into 3 rhombuses can look like a cube.', opts=['keep', 'use thirds of a rectangle'],
         sug='B', src=['review_G3.md#1']),
    dict(key='g3.count-beyond-1.integer', grade='G3', lesson='G3_Count_beyond_1',
         q='We say "whole number", not White Rose\'s "integer".', opts=['keep "whole number"', 'add "integer"'], sug='A',
         src=['review_G3.md#3']),
    dict(key='g3.fractions-nl.guides', grade='G3', lesson='G3_Fractions_on_a_number_line',
         q='You Do ★★★ 7: guide dots mark the eighths.', opts=['keep the dots', 'remove them (harder)'], sug='B',
         src=['review_G3.md#4']),
    dict(key='g3.roman.hundred-square', grade='G3', lesson='G3_Roman_numerals',
         q='No hundred-square problem (the guide\'s key model: 26, 46, 76, 96).', opts=['leave it', 'swap it in for one You Do'],
         sug='B', src=['review_existing_W10_G3.md#2']),
    dict(key='g3.round.2006-2004', grade='G3', lesson='G3_Round_to_nearest_10_100_or_1000',
         q='Exit 2 (2,006) is close to You Do 4 (2,004); both are White Rose\'s.', opts=['keep', 'change the exit'], sug='A',
         src=['review_existing_W10_G3.md#3']),
    dict(key='g3.nl10000.tags', grade='G3', lesson='several',
         q='Number line to 10,000 and Estimate on a number line to 10,000 are tagged 3.NBT.A.1 (a rounding standard), as the pacing does.',
         opts=['keep', 'change the tag'], sug='A', src=['review_existing_W10_G3.md#4']),

    # Grade 4
    dict(key='g4.efficient-div.split', grade='G4', lesson='G4_Efficient_division',
         q='We say "split the divisor". The guide prefers "factor pair", but factors come in week 8.',
         opts=['keep "split"', 'say "factor pair"'], sug='A', src=['review_G4.md#1']),
    dict(key='g4.mult2x2.column', grade='G4', lesson='G4_Multiply_2digit_by_2digit',
         q='Teaches the column method (a Grade 5 standard), with the area model beside every early problem (4.NBT.B.5).',
         opts=['keep both', 'area model only'], sug='A', src=['review_G4.md#3']),
    dict(key='g4.div4digit.exchange-row', grade='G4', lesson='G4_Divide_4digit_by_1digit',
         q='★★★ 1,045 × 6: the column grid has no row for exchanges.', opts=['add one', 'leave it'], sug='A',
         src=['review_G4.md#4']),
    dict(key='g4.multiples.over-100', grade='G4', lesson='G4_Multiples',
         q='The ★★★ goes above 100 (100 to 160); White Rose goes to 350.', opts=['keep', 'stay under 100'], sug='A',
         src=['review_existing_samples.md#4']),
    dict(key='g4.order-fractions.board', grade='G4', lesson='G4_Order_fractions_less_than_1',
         q='The board example uses hundredths and fiftieths, harder than the lesson (the easy set is in We Do 4).',
         opts=['keep', 'use an easier set'], sug='A', src=['review_existing_W10_G4.md#2']),
    dict(key='g4.unit-fraction.exit2', grade='G4', lesson='G4_Equivalent_to_a_unit_fraction',
         q='Exit 2 asks for a fraction equal to 1/3, but I Do 2 (2/6) and We Do 2 (3/9) already give two answers.',
         opts=['keep (bars point to 4/12)', 'use another unit fraction'], sug='B', src=['review_existing_W10_G4.md#3']),

    # Grade 5
    dict(key='g5.mult-dec-int.grid', grade='G5', lesson='G5_Multiply_decimals_by_integers',
         q='The ★★ mixed set (5.2 × 4, 14.3 × 3, 6 × 9.1) has space but no printed grid.', opts=['add a grid', 'leave it'],
         sug='A', src=['review_G5.md#3']),
    dict(key='g5.context.three-quarters', grade='G5', lesson='G5_Multiply_and_divide_decimals_in_context',
         q='White Rose\'s "¾ of 4.6 m" is left out (fraction of an amount comes in week 18).', opts=['leave it out', 'add it'],
         sug='A', src=['review_existing_G5.md#1']),
    dict(key='g5.common-factors.gcf', grade='G5', lesson='G5_Common_factors',
         q='Greatest common factor is only in the two ★★★ problems.', opts=['keep', 'teach it in I Do'], sug='A',
         src=['review_existing_G5.md#2']),
    dict(key='g5.div-dec-int.4-20', grade='G5', lesson='G5_Divide_decimals_by_integers',
         q='We Do 3 writes 4.2 as 4.20, explained as "0 hundredths" (not "add a zero").', opts=['OK', 'change it'], sug='A',
         src=['review_existing_G5.md#3']),
    dict(key='g5.form-expr.n-less-than', grade='G5', lesson='G5_Form_expressions',
         q='The guide warns about "n less than 5" (5 − n), but no problem practices it.', opts=['leave it', 'add one ★★★'],
         sug='B', src=['review_existing_W10_G5.md#2']),
]

# Already decided by a later rule: shown at the end, nothing to answer.
SETTLED = [
    dict(key='set.spelling', text='UK or US spelling (Grade 2, Grade 4 and PK4 sheets): your rule is US spelling everywhere, PK4 too.',
         src=['review_G2.md#4', 'review_existing_W10_G4.md#1', 'notes:spelling']),
    dict(key='set.warmups', text='Warm-up repeats, easy ★ warm-ups and warm-up rows close to the lesson (all grades): the new spaced warm-ups replace them.',
         src=['review_G1.md#2', 'review_G4.md#2', 'review_G5.md#1', 'review_G5.md#2', 'review_K.md#3', 'review_existing_G1.md#2',
              'review_existing_G2.md#4', 'review_existing_K.md#4', 'review_existing_W10_G1.md#4', 'review_existing_W10_K.md#4']),
    dict(key='set.page-breaks', text='Page breaks we could not check before (Grades 2, 4 and 5): the sheets are now made as PDFs here and checked, with nothing cut off.',
         src=['review_G2.md#1', 'review_G4.md#5', 'review_G5.md#4']),
    dict(key='set.page-caps', text='Trim sheets to a page limit: your rule is PK4 2 pages, K 4, Grades 1 to 5 5, with the rest in Extra Practice.',
         src=['notes:trim']),
    dict(key='set.coins', text='K coins drawn as "1" and the word "pennies" (Addition: add more, Find a part): your money rule is generic ¢ coins, so they become 1¢ coins.',
         src=['review_existing_W10_K.md#5']),
    dict(key='set.small-pictures', text='Small dots and tight boxes (Grade 2 3 times-table exit, Grade 4 Find missing numbers, Grade 5 Common multiples Venn): your rule is bigger pictures and boxes.',
         src=['review_existing_W10_G2.md#4', 'review_existing_W10_G4.md#5', 'review_existing_W10_G5.md#1']),
]

# Review points that are not teacher decisions (build fixes, already fixed, or explained), so --check stays quiet.
SKIP = {
    'review_existing_G2.md#5': 'number-line labels close but readable',
    'review_existing_W10_G1.md#3': 'shared helper detail (lead)',
    'review_existing_W10_G1.md#9': 'small picture fixes in shared helpers (lead)',
    'review_existing_W10_G5.md#5': 'picture detail, readable (lead)',
    'review_existing_samples.md#1': 'picture bug, now fixed',
    'review_existing_samples.md#2': 'pronouns, now fixed',
    'review_existing_samples.md#3': 'explained, no decision',
}

# ---------------------------------------------------------------------------------------------------------------

def load_json(path, default):
    try:
        with open(path, encoding='utf-8') as f: return json.load(f)
    except (OSError, ValueError): return default

def save_json(path, data):
    with open(path, 'w', encoding='utf-8') as f: json.dump(data, f, indent=1, ensure_ascii=False, sort_keys=True); f.write('\n')

def lesson_titles():
    """Live titles from the lesson defs; the TITLES table if they cannot be loaded."""
    t = dict(TITLES)
    try:
        sys.path.insert(0, KIT)
        from lessons import LESSONS
        t.update({L['id']: L['title'] for L in LESSONS})
    except Exception as e:                                        # keep going with the stored titles
        print('note: lesson defs not loaded (%s); using stored titles' % e.__class__.__name__)
    return t

def wordbank_items():
    """Arabic key words marked "check" in wordbank.py (or WORDBANK.md), one item each, under the grade first used."""
    rows = []
    try:
        sys.path.insert(0, KIT)
        wb = importlib.import_module('wordbank')
        for name in dir(wb):
            val = getattr(wb, name)
            seq = val.values() if isinstance(val, dict) else val if isinstance(val, (list, tuple)) else None
            if seq is None: continue
            for e in seq:
                if not isinstance(e, dict): continue
                flag = str(e.get('conf') or e.get('flag') or e.get('confidence') or e.get('status') or e.get('check') or '').lower()
                if flag in ('check', 'true') and (e.get('ar') or e.get('arabic')):
                    rows.append((e.get('term') or e.get('en') or e.get('english'), e.get('ar') or e.get('arabic'),
                                 e.get('translit') or e.get('tr') or e.get('latin') or '', e.get('grade')))
            if rows: break
    except Exception:
        pass
    if not rows:                                                  # fall back to the markdown table
        md = os.path.join(KIT, 'WORDBANK.md')
        if os.path.exists(md):
            for line in open(md, encoding='utf-8'):
                cells = [c.strip() for c in line.strip().strip('|').split('|')]
                if len(cells) < 3 or not any(c.lower() == 'check' for c in cells): continue
                ar = next((c for c in cells if re.search(r'[؀-ۿ]', c)), None)
                if not ar: continue
                tr = next((c for c in cells if re.fullmatch(r"\(?[a-z' \-ʿʾ]+\)?", c, re.I) and c.lower() != 'check'
                           and c != cells[0]), '')
                rows.append((cells[0].strip('*` '), ar, tr.strip('()'), None))
    items, seen = [], set()
    grades = {g for g, _ in GRADES}
    for term, ar, tr, g in rows:
        if not term or term.lower() in seen: continue
        seen.add(term.lower())
        word = ar + (' (%s)' % tr if tr else '')
        items.append(dict(key='ar.' + re.sub(r'[^a-z0-9]+', '-', term.lower()).strip('-'), grade=g if g in grades else 'ALL',
                          group='arabic', line='"%s": %s' % (term, word),
                          q='Arabic for "%s": %s.' % (term, word), opts=['right', 'we use another word (tell us)'], sug='A',
                          src=['wordbank']))
    return items

def monday(d):
    return d - datetime.timedelta(days=d.weekday())

def week_title(w):
    d = datetime.date.fromisoformat(w)
    return 'Decisions for the week of %s %d %s %d' % (d.strftime('%A'), d.day, d.strftime('%B'), d.year)

def build(write=True):
    os.makedirs(OUT, exist_ok=True)
    answers = load_json(os.path.join(OUT, 'answers.json'), {})
    numbers = load_json(os.path.join(OUT, 'numbers.json'), {})
    titles = lesson_titles()
    items = [dict(it) for it in ITEMS] + wordbank_items()
    for it in items: it.setdefault('week', WEEK1)
    keys = [it['key'] for it in items] + [s['key'] for s in SETTLED]
    dup = {k for k in keys if keys.count(k) > 1}
    if dup: raise SystemExit('duplicate keys: %s' % ', '.join(sorted(dup)))
    weeks = sorted({it['week'] for it in items} | {s.get('week', WEEK1) for s in SETTLED})
    pages = {}
    for w in weeks:
        wk = [it for it in items if it['week'] == w and it['key'] not in answers]
        st = [s for s in SETTLED if s.get('week', WEEK1) == w and s['key'] not in answers]
        # page order: grade, then general before lessons, then lesson title; Arabic words last in All grades
        gorder = {g: i for i, (g, _) in enumerate(GRADES)}
        def sortkey(it):
            les = it.get('lesson')
            return (gorder[it['grade']], it.get('group') == 'arabic', les is not None, les == 'several',
                    titles.get(les, '') if les not in (None, 'several') else '')
        wk.sort(key=sortkey)
        # stable numbers: an item keeps its number; new items get the next free number for that week
        used = [n for k, n in numbers.items() if k.startswith(w + ':')]
        nxt = max([v for v in used] + [0]) + 1
        for it in sorted(wk, key=sortkey):
            nk = w + ':' + it['key']
            if nk not in numbers: numbers[nk] = nxt; nxt += 1
            it['n'] = numbers[nk]
        lines = ['# ' + week_title(w), '']
        if not wk:
            lines += ['Nothing to decide this week.', '']
        else:
            na = sum(1 for it in wk if it.get('line'))
            lines += ['%d questions%s. Each question has 2 or 3 choices and what we suggest. "The guide" means the White Rose teaching guide.'
                      % (len(wk) - na, ' and %d Arabic words to check' % na if na else ''), '']
        for g, gname in GRADES:
            gi = [it for it in wk if it['grade'] == g]
            if not gi: continue
            lines += ['## ' + gname, '']
            cur = object()
            for it in gi:
                les = 'Arabic key words' if it.get('group') == 'arabic' else it.get('lesson')
                if les != cur:
                    if les == 'Arabic key words':
                        lines += ['**Arabic key words** (we are not sure these are the usual Qatar classroom words)', '']
                    elif les is not None:
                        lines += ['**%s**' % ('Several lessons' if les == 'several' else titles.get(les, les)), '']
                    cur = les
                opts = ' '.join('%s) %s' % (chr(65 + i), o) for i, o in enumerate(it['opts']))
                sug = it['sug']
                if it.get('line'):                                   # Arabic word: only the wrong ones need an answer
                    lines.append('**%d.** %s' % (it['n'], it['line']))
                else:                                                # bold, not a list: keeps the numbers
                    lines.append('**%d.** %s %s. We suggest %s.' % (it['n'], it['q'], opts, sug))
                lines.append('')
        if st:
            lines += ['## Already decided by a later rule', '', 'Nothing to answer; we will apply the rule.', '']
            lines += ['- ' + s['text'] for s in st] + ['']
        lines += ['## How to answer', '',
                  'Reply with the numbers and letters, for example "1B 2A 5C". Leave out any you want us to decide; '
                  'we will use our suggestion.', '']
        if any(it.get('line') for it in wk):
            first = min(it['n'] for it in wk if it.get('line'))
            lines += ['Arabic words: send only the wrong ones, as the number, B and your word, for example "%dB" and the word. '
                      'The rest count as right.' % first, '']
        text = '\n'.join(lines).rstrip() + '\n'
        bad = [ch for ch in ('—', '–') if ch in text]
        if bad: raise SystemExit('dash found in page text')
        pages[w] = (text, wk)
        if write:
            path = os.path.join(OUT, w + '.md')
            with open(path, 'w', encoding='utf-8') as f: f.write(text)
            print('wrote %s (%d questions, %d settled notes)' % (path, len(wk), len(st)))
            try:
                os.makedirs(COPY_TO, exist_ok=True)
                shutil.copy(path, os.path.join(COPY_TO, w + '.md'))
                print('copied to %s' % os.path.join(COPY_TO, w + '.md'))
            except OSError as e:
                print('note: could not copy to %s (%s)' % (COPY_TO, e))
    if write: save_json(os.path.join(OUT, 'numbers.json'), numbers)
    return pages, items, numbers

def record(week, reply):
    """Turn "1B 2A 7C" for that week's page into answers.json entries."""
    numbers = load_json(os.path.join(OUT, 'numbers.json'), {})
    byn = {n: k.split(':', 1)[1] for k, n in numbers.items() if k.startswith(week + ':')}
    optcount = {it['key']: len(it['opts']) for it in ITEMS + wordbank_items()}
    answers = load_json(os.path.join(OUT, 'answers.json'), {})
    for n, letter in re.findall(r'(\d+)\s*([A-Za-z])\b', reply):
        key = byn.get(int(n))
        if not key: print('no item %s on the %s page' % (n, week)); continue
        letter = letter.upper()
        if ord(letter) - 65 >= optcount.get(key, 3): print('item %s has no option %s' % (n, letter)); continue
        answers[key] = letter
        print('%s -> %s' % (key, letter))
    # the page says: an item left out takes our suggestion, an Arabic word left out is right ("A*" = not chosen by Tim)
    sug = {it['key']: it['sug'][0] for it in ITEMS + wordbank_items()}
    for n, key in sorted(byn.items()):
        if key not in answers and key in sug:
            answers[key] = sug[key] + '*'
    os.makedirs(OUT, exist_ok=True)
    save_json(os.path.join(OUT, 'answers.json'), answers)

def review_points():
    """Top-level points in each review's "for the teacher" section, as file#number."""
    pts = {}
    for path in sorted(glob.glob(os.path.join(REVIEWS, 'review*.md'))):
        name, on, n = os.path.basename(path), False, 0
        for line in open(path, encoding='utf-8'):
            if line.startswith('## '):
                on = bool(re.search(r'teacher|coordinator', line, re.I)); continue
            if on and re.match(r'(\d+\.|-)\s', line):
                n += 1; pts['%s#%d' % (name, n)] = line.strip()[:100]
    return pts

def check():
    mapped = set(SKIP)
    for it in ITEMS + SETTLED: mapped.update(it['src'])
    pts = review_points()
    missing = {k: v for k, v in pts.items() if k not in mapped}
    stale = sorted(s for s in mapped if '.md#' in s and s not in pts)
    print('%d review points, %d on the page, settled or skipped' % (len(pts), len(pts) - len(missing)))
    for k, v in sorted(missing.items()): print('NOT MAPPED  %s  %s' % (k, v))
    for s in stale: print('NO LONGER IN REVIEWS  %s' % s)
    return not missing

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--answer'] and len(a) == 3:
        record(a[1], a[2]); build()
    elif a[:1] == ['--check']:
        sys.exit(0 if check() else 1)
    elif not a:
        build(); check()
    else:
        print(__doc__); sys.exit(2)
