"""The 2 review lessons built as real lessons in the pilot (same format as every lesson: slides, sheet, Group view).
Kept OUT of lessons/_kit/defs/ on purpose: a file there joins LESSONS for every builder and the lesson list, and review
lessons must never count as unit lessons. build_review_lessons.py renders them.

The lesson routine is the usual one, used for the 3 parts of a review lesson:
    Check (prereq)  1 quick question
    Learn           the 2 or 3 key words and the model
    I Do            WITH OBJECTS (concrete); each problem says what to use when there are no objects
    We Do           WITH PICTURES
    You Do          WITH NUMBERS
    Exit            the 2 check problems from the spec
15 to 20 minutes, one skill, a small group with the instructional assistant (Group view).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lessons import _gd                                           # noqa: E402
from defs._yb01 import tens_ones, fr, big                         # noqa: E402
from defs._k_w09 import tfn, trk                                  # noqa: E402
from defs._pk_b7 import ntrack, frames                            # noqa: E402
from defs._pk_b5 import tenframe                                  # noqa: E402
from defs._yb37 import Wm, vis, choices                          # noqa: E402
from review_lessons import REVIEW                                 # noqa: E402

# Answer boxes: one {B} per number, marked with its answer by the sheet engine (data-an). The joined box with a space
# per digit (Option 2, Tim 4 Dec) is the engine's digit strip, restyled by the shared kit on branch answer-boxes-joined
# (lessons/_kit/answer_boxes.py); making every number answer a digit strip is that branch's change to render_sheet2.
NOOBJ = '<p class="frame" style="font-size:.8em;color:#555">No objects? Use the picture.</p>'


def _base(key, grade, ccss, tools):
    R = REVIEW[key]
    return dict(id='Review_CPV_' + R['slug'].split('review-cpv-')[1].replace('-', '_'), slug=R['slug'], grade=grade,
                title='Review lesson: ' + R['title'], ican=R['goal'], ccss=ccss, tools=tools,
                wrm='Review lesson (Preskills) · Counting and Place Value · ' + str(R['minutes']) + ' minutes',
                review_lesson=True, warm_h=30, check_h=40, sheet_skip=[], warm4=[])


def tens_and_ones():
    L = _base('tens-ones', 'Grade 1', 'K.NBT.A.1, 1.NBT.B.2', ['base10', 'placevalue', 'hundred'])
    TO = fr('{B} tens {B} ones = {B}')   # one box per digit (Tim, 4 Dec)
    L.update(
        student_intro='In this lesson we will count the tens first, then the ones.',
        warm4=[Wm(f'Count in 10s.{vis(trk([10, 20, None], cell=56, h=52, fs=24))}{fr("{B}")}', '30', 'Count in 10s: 10, 20 ...', 'Count in 10s', 'fluency'),
               Wm(f'How many cubes?{vis(tens_ones(0, 6))}{fr("{B}")}', '6', 'How many cubes?', 'Count', 'earlier grade'),
               Wm(f'How many in 1 rod?{vis(tens_ones(1, 0))}{fr("{B}")}', '10', 'How many cubes in 1 rod?', 'Tens', 'earlier grade'),
               Wm(f'Circle the bigger number.{choices([34, 43])}', '43', 'Circle the bigger number: 34 or 43.', 'Compare', 'earlier grade')],
        prereq=[dict(q=f'Count in 10s.{trk([10, 20, 30, None], cell=60, h=56, fs=26)}{fr("{B}")}', a='40',
                     slide='Count in 10s: 10, 20, 30. What comes next?')],
        intro=dict(vocab=[('tens', 'a rod of 10 cubes'), ('ones', 'single cubes'), ('number', 'tens and ones together: 34')],
                   svg=tens_ones(3, 4), rule='Count the tens first: 10, 20, 30. Then count on the ones: 31, 32, 33, 34.',
                   stem='___ tens and ___ ones is ___.'),
        ido=[dict(wide=True, prompt='With objects: build 34. Count the tens, then the ones.' + NOOBJ,
                  svg=tens_ones(3, 4, s=12), work=TO, a='3 tens and 4 ones is 34.'),
             dict(wide=True, prompt='With objects: build 26. Count the tens first.' + NOOBJ, svg=tens_ones(2, 6, s=12), work=TO,
                  a='2 tens and 6 ones is 26.')],
        wedo=[dict(wide=True, prompt='With pictures: count the tens and ones.', svg=tens_ones(4, 2, s=12), work=TO, a='4 tens and 2 ones is 42.'),
              dict(wide=True, prompt='With pictures: count the tens and ones.', svg=tens_ones(5, 1, s=12), work=TO, a='5 tens and 1 one is 51.')],
        youdo=[dict(stars=1, prompt='With numbers: 2 tens and 5 ones is ___.', work=big('2 tens and 5 ones = {B}'), a='25'),
               dict(stars=2, prompt='With numbers: 6 tens and 3 ones is ___.', work=big('6 tens and 3 ones = {B}'), a='63'),
               dict(stars=3, prompt='With numbers: 4 tens and 0 ones is ___.', work=big('4 tens and 0 ones = {B}'), a='40 (not 4)')],
        exit=[dict(prompt='Write the number.', svg=tens_ones(2, 5), work=fr('{B}'), a='25'),
              dict(prompt='Write the number.', svg=tens_ones(5, 3), work=fr('{B}'), a='53')],
    )
    L['learn_guide'] = _gd(intro='In this review lesson we count tens and ones. It takes 20 minutes.',
                           point='A rod is 10. Count the rods in 10s first, then count on the cubes in 1s. The tens digit is written first.',
                           say='"Count the tens: 10, 20, 30. Now the ones: 31, 32, 33, 34."',
                           ell='Point and say: "tens" (rod), "ones" (cube). Students echo. Frame: "___ tens and ___ ones is ___."',
                           student='"3 tens and 4 ones is 34."',
                           tier2='Real rods and cubes. Cross off each rod and cube on the picture as it is counted.',
                           watch='Counting every cube from 1, or writing 43 for 34. Response: "Tens first. Write the tens digit first."')
    for p, g in zip(L['ido'], [
        _gd(intro='With objects: we build 34.', steps=['Put out 3 rods: "10, 20, 30."', 'Put out 4 cubes: "31, 32, 33, 34."', 'Say: "3 tens and 4 ones is 34."'],
            say='"No rods? Use the picture and touch each rod."', tools=[{'k': 'base10', 'tens': 3, 'ones': 4}]),
        _gd(intro='With objects: the student builds 26.', steps=['Student puts out 2 rods and 6 cubes.', 'Student counts the tens first.'],
            say='"How many tens? How many ones?"', tools=[{'k': 'base10', 'tens': 2, 'ones': 6}])]): p['guide'] = g
    return L


def count_to_20():
    L = _base('count-20', 'Kindergarten', 'K.CC.A.2, K.CC.B.5, K.NBT.A.1', ['tenframe', 'numbertrack', 'counters'])
    TF = fr('10 and {B} more = {B}')   # one box per digit
    L.update(
        student_intro='In this lesson we will count to 20. A full ten frame is 10.',
        warm4=[Wm(f'How many?{vis(tenframe(5, s=40))}{fr("{B}")}', '5', 'How many counters?', 'Count', 'fluency'),
               Wm(f'What comes after 9?{choices([8, 10])}', '10', 'What number comes after 9?', 'Count', 'earlier grade'),
               Wm(f'How many?{vis(tenframe(8, s=40))}{fr("{B}")}', '8', 'How many counters?', 'Count', 'earlier grade'),
               Wm(f'Circle the number ten.{choices([1, 10, 0])}', '10', 'Circle the number ten.', 'Numbers', 'earlier grade')],
        prereq=[dict(q=f'How many?{frames(10, s=40)}{fr("{B}")}', a='10', slide='How many counters? The frame is full.')],
        intro=dict(vocab=[('ten', 'a full ten frame'), ('count on', 'start at 10 and keep counting'), ('teen', '11 to 19: 10 and some more')],
                   svg=frames(14, s=44), rule='A full ten frame is 10. Count on: 11, 12, 13, 14. 10 and 4 more is 14.',
                   stem='10 and ___ more is ___.'),
        ido=[dict(wide=True, prompt='With objects: make 14. Fill 1 ten frame, then count on.' + NOOBJ, svg=frames(14, s=34), work=TF,
                  a='10 and 4 more is 14.'),
             dict(wide=True, prompt='With objects: make 16 the same way.' + NOOBJ, svg=frames(16, s=34), work=TF, a='10 and 6 more is 16.')],
        wedo=[dict(wide=True, prompt='With pictures: how many counters?', svg=frames(12, s=34), work=TF, a='10 and 2 more is 12.'),
              dict(wide=True, prompt='With pictures: how many counters?', svg=frames(18, s=34), work=TF, a='10 and 8 more is 18.')],
        youdo=[dict(stars=1, wide=True, prompt='With numbers: write the missing number.', svg=ntrack(11, 15, s=70, hide=(13,)), work=fr('{B}'), a='13'),
               dict(stars=2, wide=True, prompt='With numbers: write the missing number.', svg=ntrack(15, 20, s=70, hide=(18,)), work=fr('{B}'), a='18'),
               dict(stars=3, wide=True, prompt='With numbers: write the missing number.', svg=ntrack(16, 20, s=70, hide=(17,)), work=fr('{B}'),
                    a='17')],
        exit=[dict(prompt='How many counters?', svg=frames(13, s=36), work=fr('{B}'), a='13'),
              dict(wide=True, prompt='Write the missing number.', svg=ntrack(11, 15, s=70, hide=(14,)), work=fr('{B}'), a='14')],
    )
    L['learn_guide'] = _gd(intro='In this review lesson we count to 20. It takes 20 minutes.',
                           point='A full ten frame is 10. Do not count it again from 1: say "10", then count on.',
                           say='"The frame is full. 10. Now count on: 11, 12, 13, 14."',
                           ell='Show 10 fingers for the full frame. Frame: "10 and ___ more is ___."',
                           student='"10 and 4 more is 14."',
                           tier2='Real ten frames and counters. Move each extra counter as you count it.',
                           watch='Counting the full frame from 1, or writing 41 for 14. Response: "Say 10. Then count on. Write the 1 first."')
    for p, g in zip(L['ido'], [
        _gd(intro='With objects: we make 14.', steps=['Fill a ten frame: "10."', 'Put 4 more counters, one at a time: "11, 12, 13, 14."',
                                                      'Say: "10 and 4 more is 14."'],
            say='"No counters? Use the picture and touch each counter."', tools=[{'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}]),
        _gd(intro='With objects: the student makes 16.', steps=['Student fills a frame and says "10".', 'Student counts on 6 more.'],
            say='"Say 10 for the full frame. Count on."', tools=[{'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}])]): p['guide'] = g
    return L


# ------------------------------------------------------------------ teacher wording (Tim, 4 Dec): the same format as every lesson
# (lessons._gd per problem: intro, steps, say, if stuck, ELL, Tier 2-3, watch for, tools, and the support card with concrete /
# visual / say; L["guide"] tabs; warm4_guides; set_nopencil for the No-writing way). Reused lesson code, no new format.
from lessons import set_nopencil                                  # noqa: E402

GUIDE_TABS = lambda R, model, prereq_name, next_unit: {
    "Title": f"""<h4>Review lesson in one sentence</h4><p>{R['goal']} One skill, {R['minutes']} minutes, a small group: objects first, then pictures, then numbers.</p>
<div class="dnm"><b>Who:</b> students whose Preskills result says this review lesson (1 wrong: suggested; 2 wrong: recommended). The teacher decides. If most of the class missed it, teach it to the whole class.</div>
<h4>Key model</h4><p>{model}</p><h4>No objects?</h4><p>{R['picture_only']}</p>""",
    "Warm-up": "<h4>Warm-up (3 minutes)</h4><p>4 quick boxes from earlier skills. Read every box aloud. Students may point, say or write.</p>",
    "Check": f"<h4>Check (1 minute)</h4><p>One question. If a student cannot do it, teach <b>{prereq_name}</b> first with objects, then come back.</p>",
    "Learn": "<h4>Launch (2 minutes)</h4><ul><li>Say: \"Today we practice one thing.\" Read the I can line. Students echo.</li><li>Teach the key words with the model. Point and say each word; students echo.</li></ul>"
             "<h4>Routine</h4><p>I Do with objects, We Do with pictures, You Do with numbers, then the exit ticket.</p>",
    "I Do": "<h4>I Do: with objects (4 minutes)</h4><p>Model with real objects. Say every step out loud. Students copy with their own objects. No objects: use the picture and touch each part.</p>",
    "We Do": "<h4>We Do: with pictures (4 minutes)</h4><p>Students point and count on the picture with you. Choral answer, then partner answer.</p>",
    "You Do": "<h4>You Do: with numbers (4 minutes)</h4><p>Start at ★. Check every student's first problem within 1 minute. Keep objects on the table for anyone who needs them.</p>",
    "Exit": f"<h4>Exit ticket and going over answers (2 minutes)</h4><p>2 problems alone. Go over each answer with the objects or the picture: \"Show me how you know.\"</p>"
            f"<h4>What to do next</h4><ul><li>2 of 2: ready for the unit ({next_unit}).</li><li>1 of 2: start the unit; give a quick reteach with objects on day 1.</li>"
            f"<li>0 of 2: teach this review lesson again with objects only, or {prereq_name} first. Tell the teacher.</li></ul>",
    "Sheet": "<h4>Student sheet</h4><p>Warm-up, Check, then the I Do, We Do and You Do boxes and the exit ticket. Point, say or write: the No-writing way is on every problem.</p>",
}


def _sup(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def _np(prompt, choices_, answer, tool=None):
    e = dict(mode='hold_up', card='number', prompt=prompt, choices=choices_, answer=answer, correct_when=f'Shows {answer}: {answer}')
    if tool: e['tool'] = tool
    return e


def teach_tens_and_ones(L):
    R = REVIEW['tens-ones']
    L['guide_src'] = 'Review lesson (Preskills pilot) · teacher wording in the lesson format'
    L['guide'] = GUIDE_TABS(R, 'Rods and cubes (base 10): a rod is 1 ten, a cube is 1 one.', 'Count in 10s to 100', 'Place Value')
    L['warm_guide'] = '<h4>Warm-up</h4><p>Read each box aloud. Point, say or write.</p>'
    BU = lambda t, o: {'k': 'bundles', 'tens': t, 'ones': o}

    def to(t, o, intro, who='we'):
        n = 10 * t + o
        tens = ', '.join(str(10 * i) for i in range(1, t + 1))
        ones = ', '.join(str(10 * t + i) for i in range(1, o + 1)) or 'no ones'
        return _gd(intro=intro, steps=[f'Count the rods in 10s: "{tens}."', f'Count on the cubes: "{ones}."', f'Say: "{t} tens and {o} ones is {n}."'],
                   say=f'"Tens first. How many tens? How many ones?"', student=f'"{t} tens and {o} ones is {n}."',
                   ell=f'Point and say "tens", "ones". Frame: "___ tens and ___ ones is ___."',
                   tier2=f'Real rods and cubes. Cross off each rod and cube on the picture as it is counted.',
                   watch=f'Writing {10 * o + t if o else t} for {n} (tens and ones swapped). Response: "Tens first. Write the tens digit first."',
                   stuck='If stuck, say or show: "Count in 10s with me: 10, 20, 30." The prerequisite is Count in 10s to 100.',
                   tools=[BU(t, o)],
                   support=_sup([f'Build {n} with {t} bundles of 10 and {o} single sticks.', 'Count the bundles in 10s, then count on the singles.'],
                                [f'Draw {t} rods and {o} cubes.', 'Cross off each one as you count.'], f'"{t} tens and {o} ones is {n}."', [BU(t, o)]))
    L['warm4_guides'] = [
        _gd(intro='In this box we count in 10s.', steps=['Read 10, 20.', 'Say the next 10: 30.'], say='"10, 20 ... what comes next?"',
            ell='Clap on each 10.', tier2='Use a 10s track.', watch='Writing 21. Response: "Count in 10s, not 1s."', tools=[{'k': 'numbertrack', 'from': 10, 'to': 30}],
            support=_sup(['Hold up 10 fingers for each 10.'], ['Point to each box on the track.'], '"10, 20, 30."', [{'k': 'numbertrack', 'from': 10, 'to': 30}])),
        _gd(intro='In this box we count 6 cubes.', steps=['Touch each cube.', 'Say the last number: 6.'], say='"Touch and count."', ell='Frame: "There are 6 cubes."',
            tier2='Real cubes.', watch='Counting a cube twice.', tools=[{'k': 'counters', 'n': 6}],
            support=_sup(['Count 6 real cubes.'], ['Cross off each cube.'], '"6 cubes."', [{'k': 'counters', 'n': 6}])),
        _gd(intro='In this box we count the cubes in 1 rod.', steps=['Count the cubes in the rod.', 'It is 10.'], say='"A rod is 10."', ell='Frame: "1 rod is 10."',
            tier2='Snap 10 cubes into a rod.', watch='Saying 1. Response: "1 rod, 10 cubes."', tools=[BU(1, 0)],
            support=_sup(['Snap 10 cubes together.'], ['Count the squares in the rod.'], '"1 ten is 10 ones."', [BU(1, 0)])),
        _gd(intro='In this box we compare 34 and 43.', steps=['Look at the tens: 3 tens and 4 tens.', '4 tens is more: 43.'], say='"Which has more tens?"',
            ell='Frame: "43 is bigger."', tier2='Build both with rods.', watch='Circling 34. Response: "Look at the tens."', tools=[{'k': 'compare', 'a': 34, 'b': 43}],
            support=_sup(['Build 34 and 43 with rods and cubes.'], ['Draw both; compare the rods.'], '"43 has more tens."', [{'k': 'compare', 'a': 34, 'b': 43}])),
    ]
    L['prereq'][0]['guide'] = _gd(intro='Check: we count in 10s.', steps=['Read 10, 20, 30.', 'Say the next 10: 40.'], say='"10, 20, 30 ... what comes next?"',
                                  ell='Clap on each 10.', tier2='10s track and fingers.', watch='Writing 31.',
                                  stuck='If stuck, teach Count in 10s to 100 first (review lesson review-cpv-count-in-10s).',
                                  tools=[{'k': 'numbertrack', 'from': 10, 'to': 40}],
                                  support=_sup(['Put down bundles of 10, one at a time: 10, 20, 30, 40.'], ['Point to each box of the track.'], '"10, 20, 30, 40."', [BU(4, 0)]))
    for p, (t, o, intro) in zip(L['ido'] + L['wedo'] + L['exit'], [(3, 4, 'With objects: we build 34.'), (2, 6, 'With objects: the student builds 26.'),
                                                                (4, 2, 'With pictures: we count 4 tens and 2 ones.'), (5, 1, 'With pictures: we count 5 tens and 1 one.'),
                                                                (2, 5, 'Exit: the student writes 25 alone.'), (5, 3, 'Exit: the student writes 53 alone.')]):
        p['guide'] = to(t, o, intro)
    for p, (t, o) in zip(L['youdo'], [(2, 5), (6, 3), (4, 0)]):
        n = 10 * t + o
        p['guide'] = _gd(intro=f'With numbers: {t} tens and {o} ones.', steps=[f'Write the tens digit: {t}.', f'Write the ones digit: {o}.', f'Read it: {n}.'],
                         say='"Tens digit first."', ell=f'Frame: "{t} tens and {o} ones is ___."', tier2=f'Build it with rods and cubes first.',
                         watch=('Writing 4 for 40. Response: "0 ones: write a 0 in the ones place."' if o == 0 else f'Writing {10 * o + t}. Response: "Tens first."'),
                         stuck='If stuck, show the rods and cubes again (objects first).', tools=[BU(t, o)],
                         support=_sup([f'Build {t} rods and {o} cubes.'], [f'Draw {t} lines and {o} dots.'], f'"{n}."', [BU(t, o)]))
    W = [_np('Show the next number with a card.', [21, 30, 40], 30), _np('Show how many cubes with a card or fingers.', [5, 6, 7], 6),
         _np('Show how many cubes are in 1 rod.', [1, 5, 10], 10), _np('Point to the bigger number.', [34, 43], 43)]
    set_nopencil(L, {'warm': W, 'prereq': [_np('Show the next number with a card.', [31, 40, 50], 40)],
                     'ido': [_np('Show the number with cards.', [34, 43, 7], 34), _np('Show the number with cards.', [26, 62, 8], 26)],
                     'wedo': [_np('Show the number with cards.', [24, 42, 6], 42), _np('Show the number with cards.', [15, 51, 6], 51)],
                     'youdo': [_np('Show the number with cards.', [25, 52, 7], 25), _np('Show the number with cards.', [36, 63, 9], 63),
                               _np('Show the number with cards.', [4, 40, 44], 40)],
                     'exit': [_np('Show the number with cards.', [25, 52, 7], 25), _np('Show the number with cards.', [35, 53, 8], 53)]})


def teach_count_to_20(L):
    R = REVIEW['count-20']
    L['guide_src'] = 'Review lesson (Preskills pilot) · teacher wording in the lesson format'
    L['guide'] = GUIDE_TABS(R, 'Two ten frames: a full frame is 10, then count on.', 'Count to 10', 'the next unit')
    L['warm_guide'] = '<h4>Warm-up</h4><p>Read each box aloud. Point, say or write.</p>'
    TF2 = lambda n: {'k': 'tenframe', 'count': 10, 'count2': n - 10, 'frames': 2}
    TR = lambda a, b, hide: {'k': 'numbertrack', 'from': a, 'to': b, 'hide': [hide]}

    def tf(n, intro):
        more = ', '.join(str(i) for i in range(11, n + 1))
        return _gd(intro=intro, steps=['Point to the full frame: "10."', f'Count on: "{more}."', f'Say: "10 and {n - 10} more is {n}."'],
                   say='"The frame is full. Say 10. Count on."', student=f'"10 and {n - 10} more is {n}."', ell='Show 10 fingers for the full frame. Frame: "10 and ___ more is ___."',
                   tier2='Real ten frames and counters: move each extra counter as you count it.',
                   watch=f'Counting the full frame from 1, or writing {str(n)[::-1]} for {n}. Response: "Say 10. Then count on. Write the 1 first."',
                   stuck='If stuck, say or show: "Count the full frame with me: 1 to 10." The prerequisite is Count to 10.', tools=[TF2(n)],
                   support=_sup([f'Fill a ten frame with 10 counters. Put {n - 10} more in a second frame.', 'Count on from 10.'],
                                ['Cover the full frame with your hand: "10." Count the rest.'], f'"10 and {n - 10} more is {n}."', [TF2(n)]))

    def trk_(a, b, h, intro, back=False):
        return _gd(intro=intro, steps=[f'Point to {a} and read along the track.', f'Say the missing number: {h}.', 'Write it in the boxes: the 1 first.'],
                   say='"Each box is 1 less."' if back else '"Each box is 1 more."', ell='Frame: "After ___ comes ___."', tier2='Use a floor number track: step on each number.',
                   watch=f'Writing {str(h)[::-1]}. Response: "Write the 1 first."', stuck='If stuck, count with fingers from 10.', tools=[TR(a, b, h)],
                   support=_sup(['Walk a floor number track and say each number.'], ['Touch each box and say the number.'], f'"{h}."', [TR(a, b, h)]))
    L['warm4_guides'] = [
        _gd(intro='In this box we count 5 counters.', steps=['Touch each counter.', 'Say 5.'], say='"Touch and count."', ell='Frame: "There are 5."', tier2='Real counters.',
            watch='Counting empty boxes.', tools=[{'k': 'tenframe', 'count': 5}], support=_sup(['Count 5 real counters.'], ['Cross off each counter.'], '"5."', [{'k': 'tenframe', 'count': 5}])),
        _gd(intro='In this box we say what comes after 9.', steps=['Count: 7, 8, 9 ...', 'Next is 10.'], say='"What comes next?"', ell='Step forward for after.', tier2='Number track.',
            watch='Circling 8.', tools=[{'k': 'numbertrack', 'from': 7, 'to': 11, 'marker': 9}],
            support=_sup(['Stand on 9 on a floor track; step forward.'], ['Point to 9 on a track; move 1 box.'], '"After 9 comes 10."', [{'k': 'numbertrack', 'from': 7, 'to': 11, 'marker': 9}])),
        _gd(intro='In this box we count 8 counters.', steps=['Top row is 5.', 'Count on: 6, 7, 8.'], say='"5 ... 6, 7, 8."', ell='Frame: "There are 8."', tier2='Real counters.',
            watch='Counting empty boxes.', tools=[{'k': 'tenframe', 'count': 8}], support=_sup(['Count 8 real counters.'], ['Cross off each counter.'], '"8."', [{'k': 'tenframe', 'count': 8}])),
        _gd(intro='In this box we find the number ten.', steps=['Ten has 2 digits: 1 and 0.'], say='"Which card says ten?"', ell='Show 10 fingers.', tier2='A full ten frame and the 10 card.',
            watch='Circling 1 or 0.', tools=[{'k': 'tenframe', 'count': 10}], support=_sup(['Fill a ten frame; hold up the 10 card.'], ['Point to the card with 1 and 0.'], '"This is ten."', [{'k': 'tenframe', 'count': 10}])),
    ]
    L['prereq'][0]['guide'] = _gd(intro='Check: we count a full ten frame.', steps=['Touch each counter.', 'Say 10.'], say='"How many? The frame is full."', ell='Show 10 fingers.',
                                  tier2='Real ten frame.', watch='Saying 9 or 11.', stuck='If stuck, teach Count to 10 first (review lesson review-cpv-count-to-10).',
                                  tools=[{'k': 'tenframe', 'count': 10}],
                                  support=_sup(['Fill a ten frame with 10 counters.'], ['Cross off each counter.'], '"Full: 10."', [{'k': 'tenframe', 'count': 10}]))
    for p, (n, intro) in zip(L['ido'] + L['wedo'], [(14, 'With objects: we make 14.'), (16, 'With objects: the student makes 16.'),
                                                   (12, 'With pictures: we count 12.'), (18, 'With pictures: we count 18.')]):
        p['guide'] = tf(n, intro)
    for p, (a, b, h, back) in zip(L['youdo'], [(11, 15, 13, False), (15, 20, 18, False), (16, 20, 17, False)]):
        p['guide'] = trk_(a, b, h, f'With numbers: find the missing number {h}.', back)
    L['exit'][0]['guide'] = tf(13, 'Exit: the student counts 13 alone.')
    L['exit'][1]['guide'] = trk_(11, 15, 14, 'Exit: the student finds 14 alone.')
    set_nopencil(L, {'warm': [_np('Show how many with your fingers or a card.', [4, 5, 6], 5), _np('Point to the number after 9.', [8, 10], 10),
                              _np('Show how many with your fingers or a card.', [7, 8, 9], 8), _np('Point to the number ten.', [1, 10, 0], 10)],
                     'prereq': [_np('Show how many with a card.', [9, 10, 11], 10)],
                     'ido': [_np('Show the number with a card.', [13, 14, 41], 14), _np('Show the number with a card.', [15, 16, 61], 16)],
                     'wedo': [_np('Show the number with a card.', [12, 21, 2], 12), _np('Show the number with a card.', [17, 18, 81], 18)],
                     'youdo': [_np('Show the missing number with a card.', [12, 13, 31], 13), _np('Show the missing number with a card.', [17, 18, 81], 18),
                               _np('Show the missing number with a card.', [17, 18, 71], 17)],
                     'exit': [_np('Show the number with a card.', [13, 31, 3], 13), _np('Show the missing number with a card.', [14, 41, 15], 14)]})


def _with_teach(make, teach):
    def f():
        L = make(); teach(L); return L
    return f


BUILT = [_with_teach(tens_and_ones, teach_tens_and_ones), _with_teach(count_to_20, teach_count_to_20)]
