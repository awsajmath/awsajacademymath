"""Preskills pilot, Counting and Place Value (Tim, 4 Dec: handoff/PRESKILLS_PLAN.md).

    python3 lessons/_kit/preskills/build_preskills_cpv.py          # writes lessons/_kit/tests/preskills_cpv.json + checks it
    python3 lessons/_kit/preskills/build_preskills_cpv.py --check  # checks the JSON only

One source for the pilot: the preskill library (PRESKILLS), the 2 questions per preskill (reused strand items or new
items drawn with the source lesson's own picture helper), the preskills chosen for every Counting and Place Value unit
and Intervention rung (TARGETS), and one review lesson spec per preskill (review_lessons.py).

Choice rule (Tim, 4 Dec): take preskills from the Intervention CRITICAL PATH first (steps marked critical, the power
standards, or connection in lessons/intervention/pathways.json), from earlier grades (earlier units of the same grade
only for PK4 and where flagged), and list them from the earliest needed skill to the latest (pathway order).
"needed_by" is computed here: the critical-path step(s) of the unit or rung whose prerequisite chain (requires) reaches
the preskill's step.

Nothing here edits an existing assessment: the output is a NEW file, lessons/_kit/tests/preskills_cpv.json.
Blank items and keys only: no student data.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(KIT))
OUT = os.path.join(KIT, 'tests', 'preskills_cpv.json')
STRAND = 'counting-place-value'
sys.path.insert(0, HERE)
from review_lessons import REVIEW  # noqa: E402

MISS_RULE = {"1": "suggest", "2": "recommend"}      # Tim, 4 Dec: the teacher decides; the key gives this guidance
MISS_GUIDANCE = {'0': 'No review needed.',
                 '1': 'Weak. Best to do the review lesson.',
                 '2': 'Do the review lesson before the unit.',
                 'class': 'Most of the class misses it: teach the review lesson to the whole class.',
                 'note': 'The teacher decides. 1 wrong = suggest (a strong suggestion, not required); 2 wrong = recommend.'}

# ------------------------------------------------------------------ new questions (picture = the lesson's own helper)
# key -> dict(prompt, answer, accept, kind, choices, read_aloud, picture, render{svg, work, incircle}, def_module,
#             source_problem). Every new item is modeled on a problem in its source lesson; only the numbers change.
NEW = {
    'match-1': dict(def_module='pk_match_objects', source_problem='Exit ticket 1',
                    prompt='Find the match. Circle it.', kind='choice', choices=['teddy', 'pencil', 'ball'], answer='ball',
                    accept=['ball', '3', 'the ball'], read_aloud='Look at the ball at the top. Find the same ball. Circle it.',
                    picture='A ball in a yellow box at the top; a teddy, a pencil and a ball in a row under it',
                    render=dict(svg="find_row('ball', ['teddy', 'pencil', 'ball'], s=96, ts=110)", incircle=True)),
    'match-2': dict(def_module='pk_match_objects', source_problem='Exit ticket 1',
                    prompt='Find the match. Circle it.', kind='choice', choices=['ball', 'teddy', 'pencil'], answer='teddy',
                    accept=['teddy', '2', 'the teddy'], read_aloud='Look at the teddy at the top. Find the same teddy. Circle it.',
                    picture='A teddy in a yellow box at the top; a ball, a teddy and a pencil in a row under it',
                    render=dict(svg="find_row('teddy', ['ball', 'teddy', 'pencil'], s=96, ts=110)", incircle=True)),
    'count-3-1': dict(def_module='pk_represent_1_2_and_3', source_problem='You Do 1', mistakes={'2': 'missed one', '1': 'said the first number only'},
                      prompt='How many stars? Circle the number.', kind='choice', choices=['1', '2', '3'], answer='3',
                      accept=['3', 'three'], read_aloud='Count the stars. Touch each star. How many stars? Circle the number.',
                      picture='3 yellow stars in a row', render=dict(svg="line_of('star', 3, s=70, gap=20)")),
    'count-3-2': dict(def_module='pk_represent_1_2_and_3', source_problem='Exit ticket 1', mistakes={'3': 'counted one twice', '1': 'said the first number only'},
                      prompt='How many balls? Circle the number.', kind='choice', choices=['1', '2', '3'], answer='2',
                      accept=['2', 'two'], read_aloud='Count the balls. Touch each ball. How many balls? Circle the number.',
                      picture='2 balls in a row', render=dict(svg="line_of('ball', 2, s=78, gap=24)")),
    'same-diff-1': dict(def_module='pk_match_objects', source_problem='Readiness',
                        prompt='Circle the word: same or different.', kind='choice', choices=['same', 'different'], answer='same',
                        accept=['same', 'the same'], read_aloud='Look at the 2 balls. Are they the same or different? Point to the word.',
                        picture='2 balls side by side, the same', render=dict(svg="side(one('ball', 110), one('ball', 110), gap=70)")),
    'same-diff-2': dict(def_module='pk_match_objects', source_problem='Readiness',
                        prompt='Circle the word: same or different.', kind='choice', choices=['same', 'different'], answer='different',
                        accept=['different', 'not the same'], read_aloud='Look at the teddy and the pencil. Are they the same or different? Point to the word.',
                        picture='A teddy and a pencil side by side', render=dict(svg="side(one('teddy', 110), one('pencil', 110), gap=70)")),
    'count-5-1': dict(mistakes={'3': 'skipped a counter', '5': 'counted the empty box'}, def_module='pk_represent_4_and_5', source_problem='Exit ticket 1',
                      prompt='How many counters? Circle the number.', kind='choice', choices=['3', '4', '5'], answer='4',
                      accept=['4', 'four'], read_aloud='Count the counters. How many counters? Circle the number.',
                      picture='A five frame with 4 red counters and 1 empty box', render=dict(svg='fiveframe(4, s=100)')),
    'count-5-2': dict(mistakes={'3': 'skipped stars', '4': 'missed the last star'}, def_module='pk_represent_4_and_5', source_problem='You Do 1',
                      prompt='How many stars? Circle the number.', kind='choice', choices=['3', '4', '5'], answer='5',
                      accept=['5', 'five'], read_aloud='Count the stars. Touch each star. How many stars? Circle the number.',
                      picture='5 yellow stars in one straight row', render=dict(svg="line_of('star', 5, s=64, gap=16)")),
    'count-10-1': dict(mistakes={'8': 'skipped a counter', '10': 'counted the empty box'}, def_module='pk_represent_9_and_10', source_problem='Exit ticket 1',
                       prompt='How many counters? Circle the number.', kind='choice', choices=['8', '9', '10'], answer='9',
                       accept=['9', 'nine'], read_aloud='Count the counters on the ten frame. How many? Circle the number.',
                       picture='A ten frame with 9 red counters and 1 empty box', render=dict(svg='tenframe(9, s=62)')),
    'count-10-2': dict(mistakes={'8': 'skipped balls', '9': 'missed the last ball'}, def_module='pk_represent_9_and_10', source_problem='You Do 1',
                       prompt='How many balls? Circle the number.', kind='choice', choices=['8', '9', '10'], answer='10',
                       accept=['10', 'ten'], read_aloud='Count the balls. Touch each ball. How many balls? Circle the number.',
                       picture='10 yellow balls in 2 rows of 5', render=dict(svg="stack(line_of('ball', 5, s=60, gap=14), line_of('ball', 5, s=60, gap=14), gap=16)")),
    'compare-10-1': dict(mistakes={'top': 'chose the shorter row'}, def_module='pk_compare_numbers_to_10', source_problem='Exit ticket 1',
                         prompt='Circle the row with more.', kind='choice', choices=['top', 'bottom'], answer='bottom',
                         accept=['bottom', 'the bottom row', '9'], read_aloud='Look at the 2 rows of apples. Which row has more? Circle it.',
                         picture='2 rows of apples lined up one to one: 7 on top, 9 below', render=dict(svg=None, picchoices=["line_of('apple', 7, s=40, gap=10)", "line_of('apple', 9, s=40, gap=10)"])),
    'compare-10-2': dict(mistakes={'6': 'chose the smaller number'}, def_module='pk_compare_numbers_to_10', source_problem='You Do 3',
                         prompt='Circle the bigger number.', kind='choice', choices=['6', '9'], answer='9',
                         accept=['9', 'nine'], read_aloud='Look at 6 and 9. Which number is bigger? Circle it.',
                         picture='No picture: the number cards 6 and 9', render=dict(svg=None)),
    'count-20-1': dict(mistakes={'13': 'missed 1 of the 4', '15': 'counted the full frame as 11'}, def_module='pk_build_numbers_beyond_10_14_20', source_problem='You Do 1',
                       prompt='How many counters? Circle the number.', kind='choice', choices=['13', '14', '15'], answer='14',
                       accept=['14', 'fourteen'], read_aloud='One ten frame is full. That is 10. Count on. How many counters? Circle the number.',
                       picture='2 ten frames: a full frame of 10 red counters and a frame with 4 blue counters', render=dict(svg='frames(14, s=50)')),
    'count-20-2': dict(def_module='pk_verbal_counting_beyond_20', source_problem='Exit ticket 1',
                       prompt='Write the missing number.', kind='number', choices=[], answer='18',
                       accept=['18', 'eighteen'], read_aloud='Count with me: 15, 16, 17 ... What number is missing? Write it.',
                       picture='A number track 15 to 20 with 18 hidden by a ? box', render=dict(svg='ntrack(15, 20, s=80, hide=(18,))')),
    'past-20-1': dict(def_module='pk_verbal_counting_beyond_20', source_problem='Exit ticket 1',
                      prompt='Write the missing number.', kind='number', choices=[], answer='24',
                      accept=['24', 'twenty-four', 'twenty four'], read_aloud='Count with me: 20, 21, 22, 23 ... What number is missing? Write it.',
                      picture='A number track 20 to 26 with 24 hidden by a ? box', render=dict(svg='ntrack(20, 26, s=80, hide=(24,))')),
    'past-20-2': dict(def_module='pk_verbal_counting_beyond_20', source_problem='You Do 2',
                      prompt='What comes after 29? Write the number.', kind='number', choices=[], answer='30',
                      accept=['30', 'thirty'], read_aloud='Count with me: 26, 27, 28, 29 ... What number comes after 29? Write it.',
                      picture='A number track 26 to 30 with 30 hidden by a ? box', render=dict(svg='ntrack(26, 30, s=80, hide=(30,))')),
    'tens-ones-1': dict(def_module='k_groups_of_tens_and_ones', source_problem='You Do 1',
                        prompt='Count the tens and ones. Write the number.', kind='number', choices=[], answer='34',
                        accept=['34', 'thirty-four', 'thirty four'], read_aloud='Count the tens: 10, 20, 30. Now count on the ones. What is the number? Write it.',
                        picture='3 ten rods and 4 one cubes', render=dict(svg='tens_ones(3, 4)')),
    'tens-ones-2': dict(def_module='k_groups_of_tens_and_ones', source_problem='Exit ticket 2',
                        prompt='Count the tens and ones. Write the number.', kind='number', choices=[], answer='26',
                        accept=['26', 'twenty-six', 'twenty six'], read_aloud='Count the tens first. Then count on the ones. What is the number? Write it.',
                        picture='2 ten rods and 6 one cubes', render=dict(svg='tens_ones(2, 6)')),
    'tens-100-1': dict(def_module='k_tens_to_100', source_problem='Exit ticket 1',
                       prompt='Count in 10s. How many counters?', kind='number', choices=[], answer='60',
                       accept=['60', 'sixty', '6 tens'], read_aloud='Each ten frame is full. Each frame is 10. Count in 10s. How many counters? Write the number.',
                       picture='6 full ten frames of red counters', render=dict(svg='tfn(60, cell=26, per=4)')),
    'tens-100-2': dict(def_module='k_tens_to_100', source_problem='You Do 2',
                       prompt='Count in 10s. Write the missing number.', kind='number', choices=[], answer='70',
                       accept=['70', 'seventy'], read_aloud='Count in 10s with me: 40, 50, 60 ... What number is missing? Write it.',
                       picture='A track 40, 50, 60, empty box, 80', render=dict(svg='trk([40, 50, 60, None, 80], cell=64, h=64, fs=30)')),
    'partition-100-1': dict(def_module='g1_flexibly_partition_numbers_to_100', source_problem='You Do 1',
                            prompt='Find the missing part.', kind='number', choices=[], answer='7',
                            accept=['7', 'seven'], read_aloud='47 is the whole. 40 is one part. What is the other part? Write it.',
                            picture='A part-whole model: whole 47, parts 40 and an empty circle',
                            render=dict(svg='PW(47, [40, None], r=50)')),
    'partition-100-2': dict(def_module='g1_flexibly_partition_numbers_to_100', source_problem='Exit ticket 1',
                            prompt='Find the missing part.', kind='number', choices=[], answer='5',
                            accept=['5', 'five'], read_aloud='65 is the whole. 60 is one part. What is the other part? Write it.',
                            picture='A part-whole model: whole 65, parts 60 and an empty circle', render=dict(svg='PW(65, [60, None], r=50)')),
    'nl-100-1': dict(def_module='g1_10s_and_1s_on_the_number_line_to_100', source_problem='Exit ticket 1',
                     prompt='Write the number the arrow points to.', kind='number', choices=[], answer='57',
                     accept=['57', 'fifty-seven', 'fifty seven'], read_aloud='The line goes from 50 to 60. Each mark is 1 more. Where is the arrow? Write the number.',
                     picture='A number line 50 to 60 with 10 marks; an arrow on 57',
                     render=dict(half=True, svg="nl(50, 60, 10, arrows=[(57, '')], W=420, fs=28)")),
    'nl-100-2': dict(def_module='g1_10s_and_1s_on_the_number_line_to_100', source_problem='You Do 1',
                     prompt='Write the number the arrow points to.', kind='number', choices=[], answer='70',
                     accept=['70', 'seventy'], read_aloud='The line goes from 0 to 100. Each mark is 10 more. Where is the arrow? Write the number.',
                     picture='A number line 0 to 100 with 10 marks; an arrow on 70',
                     render=dict(half=True, svg="nl(0, 100, 10, arrows=[(70, '')], W=420, fs=28)")),
    'nl-1000-1': dict(def_module='g2_number_line_to_1000', source_problem='Exit ticket 2',
                      prompt='Write the number the arrow points to.', kind='number', choices=[], answer='600',
                      accept=['600', 'six hundred'], read_aloud='The line goes from 0 to 1,000. Each mark is 100 more. Where is the arrow? Write the number.',
                      picture='A number line 0 to 1,000 with 10 marks; an arrow on 600',
                      render=dict(half=True, svg="nl(0, 1000, 10, labels='ends', arrows=[(600, '')], W=420, fs=26)")),
    'nl-1000-2': dict(def_module='g2_number_line_to_1000', source_problem='Exit ticket 2',
                      prompt='Write the number the arrow points to.', kind='number', choices=[], answer='500',
                      accept=['500', 'five hundred'], read_aloud='The line goes from 400 to 600. The arrow is in the middle. Write the number.',
                      picture='A number line 400 to 600 with 2 parts; an arrow on the middle mark (500)',
                      render=dict(half=True, svg="nl(400, 600, 2, labels='ends', arrows=[(500, '')], W=420, fs=28)")),
    'value-1000000-1': dict(def_module='g4_numbers_to_1000000', source_problem='Exit ticket 1',
                            prompt='What is the value of the 7 in 372,519?', kind='number', choices=[], answer='70000',
                            accept=['70000', '70,000', '70 thousand', 'seventy thousand'],
                            read_aloud='Look at the place value chart. Find the 7. What is the value of the 7 in 372,519? Write it.',
                            picture='A place value chart (HTh TTh Th | H T O) with the digits of 372,519', render=dict(svg="pvc(372519, C6, mode='digits')")),
    'value-1000000-2': dict(def_module='g4_numbers_to_1000000', source_problem='Exit ticket 1',
                            prompt='What is the value of the 3 in 438,206?', kind='number', choices=[], answer='30000',
                            accept=['30000', '30,000', '30 thousand', 'thirty thousand'],
                            read_aloud='Look at the place value chart. Find the 3. What is the value of the 3 in 438,206? Write it.',
                            picture='A place value chart (HTh TTh Th | H T O) with the digits of 438,206', render=dict(svg="pvc(438206, C6, mode='digits')")),
}

# Decision 4 (Tim, 4 Dec): the reused strand questions keep their type and picture helper but get NEW numbers, so the
# Preskills never repeat a placement question. id -> the changed fields (answers recomputed by hand, checked by check()).
def _nc(prompt, answer, accept, read_aloud, picture, render, choices=None):
    return dict(prompt=prompt, answer=answer, accept=accept, read_aloud=read_aloud, picture=picture, render=render,
                choices=choices or [], gform=dict(prompt=prompt, help=read_aloud, rephrased=False))


NEW_NUMBERS = {
    'CPV-PK-A1': _nc('Circle the set with more.', 'bottom', ['bottom', 'the bottom set', 'the bottom row', 'the 6 apples', '6'],
                     'Look at the two sets of apples. Circle the set with more.', 'Two boxed rows of apples: 3 on top, 6 below',
                     dict(svg=None, picchoices=["row([('apple', None)] * 3, s=64, gap=18)", "row([('apple', None)] * 6, s=64, gap=18)"]), ['top', 'bottom']),
    'CPV-PK-B1': _nc('Circle the set with more.', 'top', ['top', 'the top set', 'the top row', 'the 4 apples', '4'],
                     'Look at the two sets of apples. Circle the set with more.', 'Two boxed rows of apples: 4 on top, 2 below',
                     dict(svg=None, picchoices=["row([('apple', None)] * 4, s=64, gap=18)", "row([('apple', None)] * 2, s=64, gap=18)"]), ['top', 'bottom']),
    'CPV-PK-A2': _nc('Circle the number of counters.', '6', ['6', 'six'], 'Look at the ten frame. How many counters? Circle the number.',
                     'A ten frame with 6 counters; number cards 6, 7, 8 to circle', dict(svg='_w(side(tenframe(6, s=56), _nums(6, 7, 8), gap=40))', incircle=True), ['6', '7', '8']),
    'CPV-PK-B2': _nc('Circle the number of counters.', '7', ['7', 'seven'], 'Look at the ten frame. How many counters? Circle the number.',
                     'A ten frame with 7 counters; number cards 6, 7, 8 to circle', dict(svg='_w(side(tenframe(7, s=56), _nums(6, 7, 8), gap=40))', incircle=True), ['6', '7', '8']),
    'CPV-PK-A3': _nc('Circle how many balls in all.', '3', ['3', 'three'], 'Here are 2 balls. Here is 1 more ball. How many balls now? Circle the number on the track.',
                     '2 balls in a line and 1 green ball beside them; a number track 1 to 5',
                     dict(svg="_w(stack(side(line_of('ball', 2, s=78, gap=20), one('ball', 78, '#3f9b3a'), gap=40), track(1, 5, s=72), gap=24))", incircle=True), ['1', '2', '3', '4', '5']),
    'CPV-PK-B3': _nc('Circle how many balls in all.', '2', ['2', 'two'], 'Here is 1 ball. Here is 1 more ball. How many balls now? Circle the number on the track.',
                     '1 ball and 1 green ball beside it; a number track 1 to 5',
                     dict(svg="_w(stack(side(line_of('ball', 1, s=78, gap=20), one('ball', 78, '#3f9b3a'), gap=40), track(1, 5, s=72), gap=24))", incircle=True), ['1', '2', '3', '4', '5']),
    'CPV-K-A1': _nc('Find 1 less than 8 on the track.', '7', ['7', 'seven'], 'Look at the number track. Find 8. What number is 1 less than 8?',
                    'A number track 5 to 10 with 8 circled', dict(svg='TRK([5, 6, 7, 8, 9, 10], ring=(8,))')),
    'CPV-K-B1': _nc('Find 1 less than 4 on the track.', '3', ['3', 'three'], 'Look at the number track. Find 4. What number is 1 less than 4?',
                    'A number track 2 to 7 with 4 circled', dict(svg='TRK([2, 3, 4, 5, 6, 7], ring=(4,))')),
    'CPV-K-A2': _nc('Write the number.', '17', ['17', 'seventeen'], 'One ten frame is full. That is 10. The other has 7. Write the number.',
                    'Two ten frames: 10 and 7', dict(svg='teen(17, cell=56)')),
    'CPV-K-B2': _nc('Write the number.', '16', ['16', 'sixteen'], 'One ten frame is full. That is 10. The other has 6. Write the number.',
                    'Two ten frames: 10 and 6', dict(svg='teen(16, cell=56)')),
    'CPV-K-A3': _nc('Circle the smaller number.', '11', ['11', 'eleven'], 'Look at 16 and 11. Which number is smaller? Circle it.',
                    "Header cards '16' and '11' with their ten frames", dict(svg="nc(named([('16', 16), ('11', 11)], cell=22))"), ['16', '11']),
    'CPV-K-B3': _nc('Circle the smaller number.', '13', ['13', 'thirteen'], 'Look at 13 and 18. Which number is smaller? Circle it.',
                    "Header cards '13' and '18' with their ten frames", dict(svg="nc(named([('13', 13), ('18', 18)], cell=22))"), ['13', '18']),
    'CPV-G1-A3': _nc('Write <, > or = for 52 □ 25.', '>', ['>', 'greater than', 'greater', 'more than'], 'Is 52 less than, greater than, or equal to 25? Choose the sign.',
                     'Tens | Ones tables for 52 and 25', dict(svg='tabs(52, 25)', work="big('52 ', BS(A), ' 25')"), ['<', '>', '=']),
    'CPV-G1-B3': _nc('Write <, > or = for 38 □ 83.', '<', ['<', 'less than', 'less', 'fewer than'], 'Is 38 less than, greater than, or equal to 83? Choose the sign.',
                     'Tens | Ones tables for 38 and 83', dict(svg='tabs(38, 83)', work="big('38 ', BS(A), ' 83')"), ['<', '>', '=']),
    'CPV-G2-A2': _nc('Write the number shown.', '506', ['506', 'five hundred six', 'five hundred and six'], 'Look at the place value chart. 5 hundreds, 0 tens and 6 ones. Write the number.',
                     'A Hundreds | Tens | Ones chart: 5 hundreds, 0 tens, 6 ones', dict(svg='pv3(5, 0, 6)')),
    'CPV-G2-B2': _nc('Write the number shown.', '380', ['380', 'three hundred eighty', 'three hundred and eighty'], 'Look at the place value chart. 3 hundreds, 8 tens and 0 ones. Write the number.',
                     'A Hundreds | Tens | Ones chart: 3 hundreds, 8 tens, 0 ones', dict(svg='pv3(3, 8, 0)')),
    'CPV-G3-A1': _nc('Write the number shown.', '417', ['417', 'four hundred seventeen', 'four hundred and seventeen'], 'Look at the counters. Write the number shown.',
                     'Place value counters: 4 hundreds, 1 ten, 7 ones', dict(svg='svg.pv_counters(4, 1, 7, r=19)')),
    'CPV-G3-B1': _nc('Write the number shown.', '265', ['265', 'two hundred sixty-five', 'two hundred sixty five', 'two hundred and sixty-five'], 'Look at the counters. Write the number shown.',
                     'Place value counters: 2 hundreds, 6 tens, 5 ones', dict(svg='svg.pv_counters(2, 6, 5, r=19)')),
    'CPV-G3-A2': _nc('Round 530 to the nearest 100.', '500', ['500', 'five hundred'], 'Round 530 to the nearest 100. Is it closer to 500 or 600?',
                     'A rounding number line 500 to 600 with 550 marked halfway', dict(svg='half(500, 600, 530)')),
    'CPV-G3-B2': _nc('Round 860 to the nearest 100.', '900', ['900', 'nine hundred'], 'Round 860 to the nearest 100. Is it closer to 800 or 900?',
                     'A rounding number line 800 to 900 with 850 marked halfway', dict(svg='half(800, 900, 860)')),
    'CPV-G4-A1': _nc('Write the number the arrow points to.', '47000', ['47000', '47,000', '47 000', 'forty-seven thousand', 'forty seven thousand'],
                     'Look at the number line from 40,000 to 50,000. What number is the arrow pointing to?', 'A number line 40,000 to 50,000 in 1,000s; the arrow on 47,000',
                     dict(svg='nline(40000, 50000, 1000, at=47000)')),
    'CPV-G4-B1': _nc('Write the number the arrow points to.', '62000', ['62000', '62,000', '62 000', 'sixty-two thousand', 'sixty two thousand'],
                     'Look at the number line from 60,000 to 70,000. What number is the arrow pointing to?', 'A number line 60,000 to 70,000 in 1,000s; the arrow on 62,000',
                     dict(svg='nline(60000, 70000, 1000, at=62000)')),
    'CPV-G4-A3': _nc('Find 10,000 more than 31,568.', '41568', ['41568', '41,568', '41 568', 'forty-one thousand, five hundred sixty-eight', 'forty-one thousand five hundred sixty-eight'],
                     'Look at the place value chart. Find 10,000 more than 31,568.', 'A place value chart with the digits of 31,568, the ten thousands column marked',
                     dict(svg="pvchart([31568], cols=COLS5, hot='TTh')")),
    'CPV-G4-B3': _nc('Find 10,000 more than 72,305.', '82305', ['82305', '82,305', '82 305', 'eighty-two thousand, three hundred five', 'eighty-two thousand three hundred five'],
                     'Look at the place value chart. Find 10,000 more than 72,305.', 'A place value chart with the digits of 72,305, the ten thousands column marked',
                     dict(svg="pvchart([72305], cols=COLS5, hot='TTh')")),
}

# Picture choices (Tim, 4 Dec, DESIGN_RULES 2 / option 5): a letter circle beside each picture box, one per line.
# A reused strand item whose 2 sets were drawn as one picture is split into its 2 sets here (same helper, same counts).
RENDER_OVERRIDE = {
    'CPV-PK-A1': dict(svg=None, picchoices=["row([('apple', None)] * 2, s=64, gap=18)", "row([('apple', None)] * 5, s=64, gap=18)"]),
    'CPV-PK-B1': dict(svg=None, picchoices=["row([('apple', None)] * 5, s=64, gap=18)", "row([('apple', None)] * 1, s=64, gap=18)"]),
}

# ------------------------------------------------------------------ the preskill library
# id -> (plain title, critical-path steps it checks, questions: strand item ids or NEW keys, why in one line)
PRESKILLS = {
    'match':         ('Match objects', ['pk-match-objects'], ['match-1', 'match-2'],
                      'Matching one object to the same object is the first step of counting and comparing.'),
    'more':          ('Find the group with more', ['pk-compare-amounts'], ['CPV-PK-A1', 'CPV-PK-B1'],
                      'Saying which group has more comes before counting and comparing numbers.'),
    '1-more':        ('1 more (to 5)', ['pk-1-more'], ['CPV-PK-A3', 'CPV-PK-B3'],
                      'Knowing the next number is 1 more is how every new number is built.'),
    'count-3':       ('Count 1, 2 and 3', ['pk-represent-1-2-and-3'], ['count-3-1', 'count-3-2'],
                      'Counting 1, 2 and 3 objects is the start of every larger number.'),
    'same-diff':     ('Same or different', ['pk-match-objects'], ['same-diff-1', 'same-diff-2'],
                      'Seeing that two things are the same or different comes before matching, sorting and counting.'),
    'count-5':       ('Count to 5', ['pk-represent-4-and-5'], ['count-5-1', 'count-5-2'],
                      'Counting a set to 5, one number for each object, with the last number telling how many.'),
    'count-8':       ('Count 6, 7 and 8', ['pk-represent-6-7-and-8'], ['CPV-PK-A2', 'CPV-PK-B2'],
                      'Counting to 8 on a ten frame comes right before 9 and 10.'),
    'count-10':      ('Count to 10', ['pk-represent-9-and-10', 'pk-find-9-and-10'], ['count-10-1', 'count-10-2'],
                      'A full ten frame is 10: every number past 10 is built on it.'),
    'compare-10':    ('Compare numbers to 10', ['pk-compare-numbers-to-10'], ['compare-10-1', 'compare-10-2'],
                      'Comparing to 10 is the base for comparing to 20, 100 and beyond.'),
    'count-20':      ('Count to 20', ['pk-build-numbers-beyond-10-14-20'], ['count-20-1', 'count-20-2'],
                      'Teen numbers are 10 and some more: count on from a full ten frame.'),
    'past-20':       ('Count past 20', ['pk-verbal-counting-beyond-20'], ['past-20-1', 'past-20-2'],
                      'Counting keeps the same pattern past 20 (21, 22 ... 29, 30).'),
    '1-less':        ('1 less (to 10)', ['pk-1-less', 'k-1-less', 'k-count-backwards-within-10'], ['CPV-K-A1', 'CPV-K-B1'],
                      'Counting back by 1 is needed to find 1 less and to count below a number.'),
    'compare-20':    ('Compare numbers to 20', ['k-compare-numbers-to-20'], ['CPV-K-A3', 'CPV-K-B3'],
                      'Comparing teen numbers by their ones comes before comparing tens and ones.'),
    'tens-ones':     ('Tens and ones', ['k-groups-of-tens-and-ones'], ['tens-ones-1', 'tens-ones-2'],
                      'Counting the tens first, then the ones, is how every 2-digit number is read.'),
    'tens-100':      ('Count in 10s to 100', ['k-tens-to-100'], ['tens-100-1', 'tens-100-2'],
                      'Counting in 10s (10, 20, 30) is needed to read tens, number lines and 100.'),
    'partition-100': ('Split a number into tens and ones', ['g1-flexibly-partition-numbers-to-100'], ['partition-100-1', 'partition-100-2'],
                      '47 is 40 and 7: splitting into parts is the base for hundreds, tens and ones.'),
    'nl-100':        ('Number line to 100', ['g1-10s-and-1s-on-the-number-line-to-100', 'g1-10s-on-the-number-line-to-100'], ['nl-100-1', 'nl-100-2'],
                      'Reading marks in 1s and 10s on a line is needed for number lines to 1,000 and rounding.'),
    'compare-100':   ('Compare numbers to 100', ['g1-compare-numbers'], ['CPV-G1-A3', 'CPV-G1-B3'],
                      'Comparing by the tens first, then the ones, is the same idea for bigger numbers.'),
    'hto':           ('Hundreds, tens and ones', ['g2-hundreds-tens-and-ones', 'g2-represent-numbers-to-1000'], ['CPV-G2-A2', 'CPV-G2-B2'],
                      'Reading a 3-digit number from blocks (including a 0 in a place) is the base for rounding and big numbers.'),
    'nl-1000':       ('Number line to 1,000', ['g2-number-line-to-1000'], ['nl-1000-1', 'nl-1000-2'],
                      'Reading a number line in 100s is needed for rounding and for numbers below 0.'),
    'read-1000':     ('Read 3-digit numbers', ['g3-represent-numbers-to-1000'], ['CPV-G3-A1', 'CPV-G3-B1'],
                      'Numbers to 10,000 and 1,000,000 repeat the hundreds, tens and ones pattern.'),
    'round-100':     ('Round to the nearest 100', ['g3-round-to-the-nearest-100'], ['CPV-G3-A2', 'CPV-G3-B2'],
                      'Rounding to 100 on a number line comes before rounding to 1,000 and 10,000.'),
    'more-10000':    ('Find 10,000 more', ['g4-10-100-1000-10000-100000-more-or-less'], ['CPV-G4-A3', 'CPV-G4-B3'],
                      'Changing one place by 10, 100, 1,000 or 10,000 is the base for powers of 10.'),
    'nl-1000000':    ('Number line to 1,000,000', ['g4-number-line-to-1000000'], ['CPV-G4-A1', 'CPV-G4-B1'],
                      'Reading big numbers on a line is needed for number lines to 10,000,000.'),
    'value-1000000': ('Value of a digit to 1,000,000', ['g4-numbers-to-1000000'], ['value-1000000-1', 'value-1000000-2'],
                      'Knowing what each digit is worth in a 6-digit number is the base for 7-digit numbers and powers of 10.'),
}

# ------------------------------------------------------------------ preskills per unit and rung
# (target, kind, preskill ids, flags). Order inside the list does not matter: the build sorts by pathway order.
SAME_GRADE = ('PK4 has no earlier grade, and the pathway data has no "requires" links between PK4 units, so these are '
              'chosen by hand from earlier PK4 units (critical steps), earliest first.')
NOCHAIN = 'hand-chosen'          # a flag starting with this word: needed_by cannot be computed from the pathway data
READINESS = 'readiness'         # decision 1: the first skills get readiness checks RC1, RC2 (pre-math), not preskills
READY_ONLY = {'same-diff'}     # pre-math readiness checks: never a preskill
AUTO = None                     # decision 2: picked from the prerequisite links (pathways.json + cpv_preskills_links.json)
TARGETS = [
    ('PK.CC.1', 'unit', ['match', 'same-diff'], [READINESS]),
    ('PK.CC.2', 'unit', AUTO, []),
    ('PK.CC.3', 'unit', AUTO, []),
    ('PK.CC.4', 'unit', AUTO, []),
    ('PK.CC.5', 'unit', AUTO, []),
    ('PK.CC.6', 'unit', AUTO, []),
    ('PK.CC.7', 'unit', AUTO, []),
    ('K.CC.1', 'unit', ['1-more', 'count-10', 'compare-10'], []),
    ('K.CC.2', 'unit', ['1-less', 'compare-10', 'count-20'], ['The 2 "1 less" questions come from the K.CC.1 lesson "1 less" (same grade, the unit before).']),
    ('K.NBT.1', 'unit', ['1-less', 'count-20', 'past-20'], ['The 2 "1 less" questions come from the K.CC.1 lesson "1 less" (same grade, earlier unit).']),
    ('K.NBT.2', 'unit', ['count-20', 'past-20'], ['K.NBT.2 is 1 week long and its critical steps need only the PK4 counting chain; 2 preskills.']),
    ('G1.NBT.1', 'unit', ['compare-20', 'tens-ones', 'tens-100'], []),
    ('G2.NBT.1', 'unit', ['tens-ones', 'partition-100', 'nl-100'], []),
    ('G3.NBT.1', 'unit', ['hto', 'nl-100', 'nl-1000'], []),
    ('G4.NBT.1', 'unit', ['read-1000', 'nl-1000', 'round-100'], []),
    ('G4.NBT.5', 'unit', AUTO, ['Its 2 critical-path steps are new (cpv_preskills_links.json); its unit assessment and short pre are built from its 2 lessons.']),
    ('G5.NBT.1', 'unit', ['value-1000000', 'more-10000', 'nl-1000000'], []),
    ('PK', 'rung', ['match', 'same-diff'], [READINESS]),
    ('K', 'rung', ['1-more', 'count-10', 'compare-10', 'count-20'], []),
    ('G1', 'rung', ['compare-20', 'tens-ones', 'tens-100'], ['Same preskills as G1.NBT.1 (Grade 1 has one unit in this strand).']),
    ('G2', 'rung', ['tens-ones', 'partition-100', 'nl-100'], ['Same preskills as G2.NBT.1 (one unit in this strand).']),
    ('G3', 'rung', ['hto', 'nl-100', 'nl-1000'], ['Same preskills as G3.NBT.1 (one unit in this strand).']),
    ('G4', 'rung', ['read-1000', 'nl-1000', 'round-100'], ['Same preskills as G4.NBT.1.']),
    ('G5', 'rung', ['value-1000000', 'more-10000', 'nl-1000000'], ['Same preskills as G5.NBT.1 (one unit in this strand).']),
]


def auto_pick(steps, tsteps, t, kind, unit_of):
    """the library preskills whose step a critical step of the target needs directly (requires), from before the target,
    in pathway order, at most 4 (decision 2)."""
    need = {r for s_ in tsteps for r in (steps[s_].get('requires') or []) if r in steps and r not in tsteps}
    out = [p for p, v in PRESKILLS.items() if set(v[1]) & need and p not in READY_ONLY]
    return out[:4]
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GNAME = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}


def _j(p):
    return json.load(open(os.path.join(ROOT, p), encoding='utf-8'))


def load_pathway():
    P = _j('lessons/intervention/pathways.json')
    s = next(x for x in P['strands'] if x['id'] == STRAND)
    steps, order = {}, []
    X = _j('lessons/_kit/strands/cpv_preskills_links.json')
    for r in s['rungs']:
        for st in r['steps']:
            st = dict(st, grade=r['grade']); steps[st['step']] = st; order.append(st['step'])
        if r['grade'] == 'G4':                      # decision 3: G4.NBT.5's critical-path steps (new data file)
            for st in X['g4_nbt_5_steps']:
                steps[st['step']] = dict(st, grade='G4', added=True); order.append(st['step'])
    for k, req in X['pk_unit_links'].items():      # decision 2: prerequisite links between PK4 units (new data file)
        steps[k] = dict(steps[k], requires=list(dict.fromkeys((steps[k].get('requires') or []) + req)), linked=req)
    return steps, order


def on_path(st):
    return bool(st.get('critical') or st.get('connection'))


def unit_order():
    U = _j('lessons/_kit/strands/units.json')
    return [u['unit'] for u in U['units'] if u['strand_slug'] == STRAND], {u['unit']: u for u in U['units'] if u['strand_slug'] == STRAND}


def reach(steps, start):
    """every step in this strand that `start` needs (its requires chain)."""
    seen, todo = set(), [start]
    while todo:
        x = todo.pop()
        for r in (steps.get(x) or {}).get('requires') or []:
            if r in steps and r not in seen: seen.add(r); todo.append(r)
    return seen


def target_steps(steps, order, t, kind):
    if kind == 'rung':
        return [s for s in order if steps[s]['grade'] == t and on_path(steps[s])]
    return [s for s in order if steps[s].get('unit') == t and on_path(steps[s])]


def make_item(pid, k, n, strand_items, steps):
    title, psteps, _, _ = PRESKILLS[pid]
    base = dict(id=f'PS-CPV-{pid}-{n}', preskill=pid, preskill_title=title, review_lesson=REVIEW[pid]['slug'], section='preskills', n=n)
    if k in strand_items:
        s = dict(strand_items[k], **NEW_NUMBERS.get(k, {}))
        it = dict(base, prompt=s['prompt'], form_prompt=s['gform']['prompt'], help=s['gform']['help'], read_aloud=s['read_aloud'],
                  kind=s['kind'], choices=s['choices'], answer=s['answer'], accept=s['accept'], ccss=s['ccss'], picture=s['picture'],
                  render=s['render'] if k in NEW_NUMBERS else RENDER_OVERRIDE.get(k, s['render']), def_module=s['def_module'],
                  source_lesson=dict(id=s['lesson_id'], title=s['source_title'], url='/lessons/' + s['source_lesson'] + '/', problem=s['source_problem']),
                  how=(f'from strand item {k}: same type and picture helper, new numbers (decision 4)' if k in NEW_NUMBERS
                       else f'reused: strand item {k}'), reuse_of=k, image=None)
    else:
        s = NEW[k]
        st = steps[psteps[0]]
        lid = st['lessons'][0]
        it = dict(base, prompt=s['prompt'], form_prompt=s['prompt'], help=s['read_aloud'], read_aloud=s['read_aloud'], kind=s['kind'],
                  choices=s['choices'], answer=s['answer'], accept=s['accept'], ccss=[c.strip() for c in (st.get('ccss') or '').split(',') if c.strip()],
                  picture=s['picture'], render=s['render'], def_module=s['def_module'],
                  source_lesson=dict(id=lid, title=st['title'], url='/lessons/' + st['step'] + '/', problem=s['source_problem']),
                  how='new: modeled on the source lesson problem, drawn with its own picture helper; numbers changed', reuse_of=None,
                  image=None)
        if s.get('mistakes'): it['mistakes'] = s['mistakes']
    it['if_stuck'] = (f'Read it again and point to the picture. Do not teach now. Still stuck: record it. '
                      f'The prerequisite is "{title}" (review lesson {REVIEW[pid]["slug"]}).')
    it['no_writing'] = ('Point to the answer (A, B or C) or say it.' if it['kind'] == 'choice' else
                        'Say the number, or show it with number cards or fingers; the adult writes it.')
    if it['kind'] == 'choice':          # students may circle the letter (A, B, C) or the choice itself
        it['accept'] = list(dict.fromkeys(it['accept'] + ['ABCDE'[it['choices'].index(it['answer'])]]))
    it['points'] = 1
    return it


CORE_RULE = dict(n=3, key_line='{right} of 3: may already know this unit; check with the post-assessment and consider faster pacing.',
                 lines={'3': 'may already know this unit: check with the post-assessment and consider faster pacing (or going deeper).',
                        '2': 'knows part of the unit: a starting point for growth (IEP goals); teach the unit.',
                        '1': 'teach the unit; record as the starting point for growth.',
                        '0': 'teach the unit; record as the starting point for growth.'},
                 note='Tim, 4 Dec: the pre-assessment is short (about 10 minutes): Preskills + 3 core unit questions, one per '
                      'key idea. The full assessment is the post-assessment only.')
# Decision 5 (Tim, 4 Dec): 3 unit questions per unit and rung, picked by hand: the main ideas, easy to hard, one idea each.
# An entry is an item id (its number n), or (n, split) where split = the one-idea part of a 2-part question:
# {prompt, answer, work: 'digits' | 'none'}.
def _split(prompt, answer, work='digits'):
    return dict(prompt=prompt, answer=answer, work=work)


CORE_PICK = {
    'PK.CC.1': [1, 3, 6], 'PK.CC.2': [1, 3, 4], 'PK.CC.3': [2, 4, 6], 'PK.CC.4': [2, 4, 5],
    'PK.CC.5': [(2, _split('Build 7 on the ten frame.', '7 counters on the ten frame', 'none')), 4, 5],
    'PK.CC.6': [2, 3, 5], 'PK.CC.7': [1, 3, 5], 'K.CC.1': [2, 4, 6], 'K.CC.2': [1, 6, 7], 'K.NBT.1': [2, 5, 6],
    'K.NBT.2': [3, (4, _split('6 full ten frames. What number?', '60')), 5],
    'G1.NBT.1': [1, 5, 7], 'G2.NBT.1': [4, 6, 3], 'G3.NBT.1': [1, 3, 6],
    'G4.NBT.1': [(1, _split('Find 1,266 − 100.', '1166')), 3, 7], 'G5.NBT.1': [1, 4, 7],
    'RUNG.counting-place-value.PK': [1, 5, 7], 'RUNG.counting-place-value.K': [1, 2, 6], 'RUNG.counting-place-value.G1': [2, 3, 5],
    'RUNG.counting-place-value.G2': [2, 3, 4], 'RUNG.counting-place-value.G3': [2, 1, 5],
    'RUNG.counting-place-value.G4': [(1, _split('Find 3,256 − 100.', '3156')), 3, 7], 'RUNG.counting-place-value.G5': [1, 4, 5],
}

# Decision 3: G4.NBT.5 has no unit assessment yet. Its short pre-assessment's unit questions and its full unit assessment
# (the post-assessment) come straight from its 2 lessons' problems (the lesson's own picture and numbers; at merge,
# render_unit_test.py gives the post new numbers like every unit). (lesson id, section, index, answer parts, key idea)
NEG_U, NEG_C = 'G4_Understand_negative_numbers', 'G4_Compare_and_order_negative_numbers'
G4NBT5_CORE = [(NEG_U, 'youdo', 0, ['−4'], 'Understand negative numbers'), (NEG_C, 'youdo', 0, ['<'], 'Compare negative numbers'),
               (NEG_C, 'youdo', 3, ['−8', '−2', '1', '4'], 'Order negative numbers')]
G4NBT5_POST = [(NEG_U, 'exit', 0, ['−5'], 'Understand negative numbers'), (NEG_U, 'youdo', 1, ['−3'], 'Understand negative numbers'),
               (NEG_U, 'youdo', 2, ['−1', '−2'], 'Understand negative numbers'), (NEG_U, 'youdo', 5, ['−2'], 'Understand negative numbers'),
               (NEG_U, 'youdo', 6, ['7'], 'Understand negative numbers'), (NEG_C, 'exit', 0, ['<'], 'Compare negative numbers'),
               (NEG_C, 'youdo', 2, None, 'Compare negative numbers'), (NEG_C, 'exit', 1, ['−6', '−3', '0', '2'], 'Order negative numbers')]


def lesson_q(entries, tag):
    return [dict(id=f'G4_NBT_5-{tag}-{i + 1}', section='core', lesson=l, sec=sec, i=j, parts=parts, key_idea=k,
                 answer='; '.join(parts) if parts else 'B: −2 °C', kind='number' if parts and len(parts) == 1 else 'text',
                 prompt='', read_aloud='', source_lesson=dict(id=l, problem=f'{sec} {j + 1}'))
            for i, (l, sec, j, parts, k) in enumerate(entries)]


def us(x):
    """US spelling for titles copied from existing lessons (the site titles still have a few UK spellings)."""
    for a, b in (('subitis', 'subitiz'), ('Subitis', 'Subitiz'), ('ecognis', 'ecogniz'), ('ractis', 'ractic')):
        x = x.replace(a, b)
    return x


def core_questions(t, kind, tsteps, steps, assess):
    """3 unit questions per unit or rung, picked by hand (decision 5), read-only from the current pre-assessment."""
    if t == 'G4.NBT.5': return lesson_q(G4NBT5_CORE, 'pre'), 'chosen by hand from the 2 lessons (no unit assessment yet)'
    if not assess: return [], 'no pre-assessment yet'
    p = os.path.join(ROOT, assess, 'items.json')
    d = json.load(open(p, encoding='utf-8'))
    v = d['versions'].get('standard') or d['versions'].get('rung') or next(iter(d['versions'].values()))
    items = v['forms']['pre']['items']
    byn = {it['n']: it for it in items}
    lesson_step = {l: s_ for s_ in steps for l in (steps[s_].get('lessons') or [])}
    pick = []
    for e in CORE_PICK[t if kind == 'unit' else f'RUNG.{STRAND}.{t}']:
        n, split = (e if isinstance(e, tuple) else (e, None))
        it = byn[n]
        st = lesson_step.get(it['source_lesson']['id'])
        c = dict(id=it['id'], section='core', from_items=os.path.relpath(p, ROOT), prompt=it['prompt'], answer=it['answer'],
                 accept=it.get('accept'), kind=it['kind'], read_aloud=it.get('read_aloud'), image=it.get('image'),
                 key_idea=us(steps[st]['title'] if st else it['source_lesson'].get('title', '')),
                 source_lesson=dict(it['source_lesson'], title=us(it['source_lesson'].get('title', ''))))
        if split:
            c.update(prompt=split['prompt'], answer=split['answer'], accept=[split['answer']], read_aloud=f'Say: "{split["prompt"]}"',
                     split=split, kind='number' if split['work'] == 'digits' else 'text')
        pick.append(c)
    return pick, 'chosen by hand: the main ideas, easy to hard, one idea each (2-part questions split)'



UNIT_LINE = ('Unit questions show what is still to learn. No action needed. 3 of 3 right: this student may already know the '
             'unit; consider faster pacing or enrichment.')   # decision 7, word for word
PS_RULE = ('2 right: ready, no review needed. 1 wrong: weak, best to do the review lesson (not required). 2 wrong: do the review '
           'lesson before the unit. Most of the class misses it: teach the review lesson to the whole class.')   # Tim, 4 Dec, word for word


# Teacher wording for the short pre-assessment (Tim, 4 Dec: the same parts as the lesson teacher guide).
TEACHER = dict(
    launch=['Say: "This is a short check. It helps me plan. Try your best. It is OK not to know yet."',
            'Say: "I will read every question. You can point, say or write."'],
    routine=['Part 1, Preskills: read each question aloud, point to the picture, wait. One question at a time.',
             'Part 2, unit questions: read each one aloud. Stop a student who is upset; record what they did.',
             'About 10 minutes. No timer. No teaching during the assessment.'],
    access='Point, say or write: every answer counts. The adult may write what the student says or shows. '
           'The No-writing way for each question is in the table.',
    recording='Mark each question right or wrong. Write the Preskills score (right out of 2) for each preskill and the '
              'unit score (right out of 3). Enter the paper in the Google Form ("Teacher entered paper copy").',
    going_over='Do not go over the answers with the class before the unit. The review lessons and the unit teach them.',
    next=['For each preskill: 2 right: no review needed. 1 wrong: weak, best to do the review lesson. 2 wrong: do the review lesson before the unit. The teacher decides.',
          'Most of the class misses a preskill: teach its review lesson to the whole class.',
          'Unit questions: they show what is still to learn; no action needed. 3 of 3 right: this student may already know the unit; consider faster pacing or enrichment.'],
)


def build():
    steps, order = load_pathway()
    uorder, umeta = unit_order()
    SI = {x['id']: x for x in _j('lessons/_kit/tests/strand_items.json')['items'] if x['strand_slug'] == STRAND}
    pos = {s: i for i, s in enumerate(order)}
    lib = []
    for pid, (title, psteps, qs, why) in PRESKILLS.items():
        st0 = steps[psteps[0]]
        lib.append(dict(id=pid, title=title, grade=st0['grade'], unit=st0.get('unit'), steps=[
            dict(step=s, title=steps[s]['title'], unit=steps[s].get('unit'), critical=bool(steps[s].get('critical')),
                 connection=bool(steps[s].get('connection'))) for s in psteps],
            pathway_position=min(pos[s] for s in psteps), why=why, review_lesson=REVIEW[pid]['slug'],
            questions=[make_item(pid, k, i + 1, SI, steps) for i, k in enumerate(qs)]))
    lib.sort(key=lambda p: p['pathway_position'])
    L = {p['id']: p for p in lib}
    targets = []
    for t, kind, pids, flags in TARGETS:
        tsteps = target_steps(steps, order, t, kind)
        how_picked = 'chosen by hand from the critical path'
        if pids is AUTO:
            pids = auto_pick(steps, tsteps, t, kind, None); how_picked = 'picked from the prerequisite links (requires)'
            if t.startswith('PK.'):
                flags = flags + ['PK4 has no earlier grade: these come from earlier PK4 units, through the new PK4 links (cpv_preskills_links.json).']
        if READINESS in flags: how_picked = 'readiness checks (pre-math)'
        pids = sorted(pids, key=lambda p: L[p]['pathway_position'])
        rows = []
        for p in pids:
            need = [s for s in tsteps if set(PRESKILLS[p][1]) & reach(steps, s)]
            direct = [s for s in need if set(PRESKILLS[p][1]) & set(steps[s].get('requires') or [])]
            rows.append(dict(preskill=p, title=L[p]['title'], from_grade=L[p]['grade'], from_unit=L[p]['unit'],
                             needed_by=[dict(step=s, title=steps[s]['title']) for s in (direct or need)[:3]],
                             review_lesson=L[p]['review_lesson']))
        if kind == 'unit':
            u = umeta[t]
            name, grade = u['name'], u['grade']
            idx = _j('lessons/tests/index.json')['unit_tests']['units']
            hit = next((x for x in idx if x['unit'] == t), None)
            folder = hit['items'].split('/')[0] if hit and hit.get('items') else None
            assess = f'lessons/tests/{folder}/' if folder else None
        else:
            name, grade = f'Counting and Place Value, {GNAME[t]} rung', t
            assess = f'lessons/tests/rung-{STRAND}-{t.lower()}/'
        core, how = core_questions(t, kind, tsteps, steps, assess)
        post = lesson_q(G4NBT5_POST, 'post') if t == 'G4.NBT.5' else None
        if t == 'G4.NBT.5': assess = 'lessons/tests/preskills-pilot/g4-nbt-5/'
        targets.append(dict(label='RC' if READINESS in flags else 'PS', how_picked=how_picked, target=t if kind == 'unit' else f'RUNG.{STRAND}.{t}', kind=kind, name=name, grade=grade,
                            pre_assessment=assess, questions=2 * len(pids), preskills=rows, core=core, core_how=how,
                            short_pre_questions=2 * len(pids) + len(core), flags=flags, **({'post': post} if post else {})))
    rl = []
    for p in lib:
        r = dict(REVIEW[p['id']]); r['preskill'] = p['id']; r['preskill_title'] = p['title']
        r['used_by'] = [t['target'] for t in targets if any(x['preskill'] == p['id'] for x in t['preskills'])]
        rl.append(r)
    return dict(
        about='Preskills pilot, Counting and Place Value (handoff/PRESKILLS_PLAN.md). Built by lessons/_kit/preskills/'
              'build_preskills_cpv.py: do not hand-edit. preskills = the library (2 questions each, section "preskills"); '
              'targets = every Counting and Place Value unit and Intervention rung with its 2 to 4 preskills, in pathway '
              'order (earliest needed first), each with the critical-path step(s) that need it; review_lessons = one '
              'short review lesson per preskill. New file only: no existing assessment is changed. Blank items and keys '
              'only: no student data.',
        ps_rule=PS_RULE, unit_line=UNIT_LINE, teacher=TEACHER, strand=STRAND, miss_rule=MISS_RULE, miss_guidance=MISS_GUIDANCE, core_rule=CORE_RULE,
        key_line='Per preskill: 0 wrong: no review needed. 1 wrong: weak, best to do the review lesson "{title}". 2 wrong: do the review lesson "{title}" before the unit. Most of the class misses it: teach it to the whole class.',
        choice_rule='Critical path first (critical = power standard, or connection) in lessons/intervention/pathways.json; '
                    'earlier grades (PK4: earlier units); ordered earliest needed to latest.',
        preskills=lib, targets=targets, review_lessons=rl)


BANNED = [(r'\btests?\b', 'say "assessment"'), (r'\bTA\b', 'say "instructional assistant"'), ('—', 'no em dashes'),
          (r'subitis|recognis|practis|colour|centre|behaviour|organis', 'US spelling')]
VISIBLE = ('ps_rule', 'unit_line', 'if_stuck', 'no_writing', 'launch', 'routine', 'access', 'recording', 'going_over', 'next', 'title', 'preskill_title', 'prompt', 'form_prompt', 'help', 'read_aloud', 'why', 'name', 'goal', 'words', 'objects',
           'picture_only', 'concrete', 'pictures', 'numbers', 'check', 'still_stuck', 'say', 'key_line', 'flags')


def check(d):
    steps, order = load_pathway()
    uorder, _ = unit_order()
    bad = []
    slugs = {r['slug'] for r in d['review_lessons']}
    L = {p['id']: p for p in d['preskills']}
    for p in d['preskills']:
        for s in p['steps']:
            if p['id'] in READY_ONLY: continue
            if not (s['critical'] or s['connection']): bad.append(f'{p["id"]}: {s["step"]} is not on the critical path')
        if len(p['questions']) != 2: bad.append(f'{p["id"]}: {len(p["questions"])} questions, want 2')
        if p['review_lesson'] not in slugs: bad.append(f'{p["id"]}: review lesson {p["review_lesson"]} has no spec')
        for q in p['questions']:
            for k in ('preskill', 'review_lesson', 'section', 'prompt', 'read_aloud', 'answer', 'accept', 'picture'):
                if not q.get(k): bad.append(f'{q["id"]}: no {k}')
            if q['section'] != 'preskills': bad.append(f'{q["id"]}: section')
            if q['answer'] not in q['accept']: bad.append(f'{q["id"]}: answer not in accept')
            if q['kind'] == 'choice' and q['answer'] not in q['choices']: bad.append(f'{q["id"]}: answer not a choice')
    ids = [q['id'] for p in d['preskills'] for q in p['questions']]
    if len(ids) != len(set(ids)): bad.append('duplicate item ids')
    for t in d['targets']:
        n = len(t['preskills'])
        if t['label'] == 'PS' and not n and not t['flags']: bad.append(f'{t["target"]}: no preskills')
        if n and not 2 <= n <= 4: bad.append(f'{t["target"]}: {n} preskills')
        if not n and not t['flags']: bad.append(f'{t["target"]}: no preskills and no flag')
        posl = [L[x['preskill']]['pathway_position'] for x in t['preskills']]
        if posl != sorted(posl): bad.append(f'{t["target"]}: not in pathway order')
        if len(t.get('core') or []) != 3: bad.append(f'{t["target"]}: {len(t.get("core") or [])} unit questions, want 3')
        for c in t.get('core') or []:
            if re.match(r'^\s*1\.', c['prompt']): bad.append(f'{t["target"]}: unit question {c["id"]} asks 2 things')
        for x in t['preskills']:
            p = L[x['preskill']]
            if t['label'] == 'RC': continue           # readiness checks: pre-math, from the unit itself by design
            if t['kind'] == 'rung':
                g = t['target'].split('.')[-1]
                if GRADES.index(p['grade']) >= GRADES.index(g): bad.append(f'{t["target"]}: {p["id"]} is not from an earlier rung')
            else:
                if p['unit'] not in uorder or uorder.index(p['unit']) >= uorder.index(t['target']):
                    bad.append(f'{t["target"]}: {p["id"]} ({p["unit"]}) is not from an earlier unit')
                if GRADES.index(p['grade']) == GRADES.index(t['grade']) and not t['flags']:
                    bad.append(f'{t["target"]}: {p["id"]} is same-grade with no flag')
            for q in p['questions']:      # the question's source lesson sits before the target
                su = steps.get(re.sub(r'^/lessons/|/$', '', q['source_lesson']['url']))
                sid = q['source_lesson']['id']
                st = su or next((steps[s] for s in order if sid in (steps[s].get('lessons') or [])), None)
                if st is None: bad.append(f'{q["id"]}: source lesson {sid} not on the pathway'); continue
                if t['kind'] == 'unit' and st.get('unit') == t['target']: bad.append(f'{t["target"]}: {q["id"]} comes from inside the unit')
                if t['kind'] == 'rung' and GRADES.index(st['grade']) >= GRADES.index(t['target'].split('.')[-1]):
                    bad.append(f'{t["target"]}: {q["id"]} comes from this rung or above')
            if not x['needed_by'] and not any(f.startswith(NOCHAIN) for f in t['flags']): bad.append(f'{t["target"]}: {p["id"]} has no needed_by')

    def walk(o, key=None):
        if isinstance(o, dict):
            for k, v in o.items(): walk(v, k)
        elif isinstance(o, list):
            for v in o: walk(v, key)
        elif isinstance(o, str) and key in VISIBLE:
            for pat, why in BANNED:
                m = re.search(pat, o)
                if m: bad.append(f'wording ({why}): "{m.group(0)}" in {key}: {o[:70]}')
    walk(d)
    for r in d['review_lessons']:
        if not r['used_by']: bad.append(f'preskill {r["preskill"]} is used by no unit or rung')
    return bad


if __name__ == '__main__':
    if '--check' in sys.argv:
        d = json.load(open(OUT, encoding='utf-8'))
    else:
        d = build()
        json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('wrote', os.path.relpath(OUT, ROOT))
    bad = check(d)
    print(f'{len(d["preskills"])} preskills, {sum(len(p["questions"]) for p in d["preskills"])} questions, '
          f'{len(d["targets"])} units and rungs, {len(d["review_lessons"])} review lessons')
    print('CHECK:', 'PASS' if not bad else f'{len(bad)} problems')
    for b in bad: print('  ', b)
    sys.exit(1 if bad else 0)
