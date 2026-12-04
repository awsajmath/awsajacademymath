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

NOOBJ = '<p class="frame" style="font-size:.8em;color:#555">No objects? Use the picture.</p>'


def _base(key, grade, ccss, tools):
    R = REVIEW[key]
    return dict(id='Review_CPV_' + R['slug'].split('review-cpv-')[1].replace('-', '_'), slug=R['slug'], grade=grade,
                title='Review lesson: ' + R['title'], ican=R['goal'], ccss=ccss, tools=tools,
                wrm='Review lesson (Preskills) · Counting and Place Value · ' + str(R['minutes']) + ' minutes',
                review_lesson=True, warm_h=30, check_h=40, sheet_skip=[], warm4=[])


def tens_and_ones():
    L = _base('tens-ones', 'Grade 1', 'K.NBT.A.1, 1.NBT.B.2', ['base10', 'placevalue', 'hundred'])
    TO = fr('{B} tens and {B} ones.') + fr('The number is {B}{B}.')   # one box per digit (Tim, 4 Dec)
    L.update(
        student_intro='In this lesson we will count the tens first, then the ones.',
        warm4=[Wm(f'Count in 10s.{vis(trk([10, 20, None], cell=56, h=52, fs=24))}{fr("{B}{B}")}', '30', 'Count in 10s: 10, 20 ...', 'Count in 10s', 'fluency'),
               Wm(f'How many cubes?{vis(tens_ones(0, 6))}{fr("{B}")}', '6', 'How many cubes?', 'Count', 'earlier grade'),
               Wm(f'How many in 1 rod?{vis(tens_ones(1, 0))}{fr("{B}{B}")}', '10', 'How many cubes in 1 rod?', 'Tens', 'earlier grade'),
               Wm(f'Circle the bigger number.{choices([34, 43])}', '43', 'Circle the bigger number: 34 or 43.', 'Compare', 'earlier grade')],
        prereq=[dict(q=f'Count in 10s.{trk([10, 20, 30, None], cell=60, h=56, fs=26)}{fr("{B}{B}")}', a='40',
                     slide='Count in 10s: 10, 20, 30. What comes next?')],
        intro=dict(vocab=[('tens', 'a rod of 10 cubes'), ('ones', 'single cubes'), ('number', 'tens and ones together: 34')],
                   svg=tens_ones(3, 4), rule='Count the tens first: 10, 20, 30. Then count on the ones: 31, 32, 33, 34.',
                   stem='___ tens and ___ ones is ___.'),
        ido=[dict(wide=True, prompt='With objects: build 34 with 3 rods and 4 cubes. Count the tens, then the ones.' + NOOBJ,
                  svg=tens_ones(3, 4), work=TO, a='3 tens and 4 ones is 34.'),
             dict(wide=True, prompt='With objects: build 26. Count the tens first.' + NOOBJ, svg=tens_ones(2, 6), work=TO,
                  a='2 tens and 6 ones is 26.')],
        wedo=[dict(wide=True, prompt='With pictures: count the tens and ones.', svg=tens_ones(4, 2), work=TO, a='4 tens and 2 ones is 42.'),
              dict(wide=True, prompt='With pictures: count the tens and ones.', svg=tens_ones(5, 1), work=TO, a='5 tens and 1 one is 51.')],
        youdo=[dict(stars=1, prompt='With numbers: 2 tens and 5 ones is ___.', work=big('2 tens and 5 ones = {B}{B}'), a='25'),
               dict(stars=2, prompt='With numbers: 6 tens and 3 ones is ___.', work=big('6 tens and 3 ones = {B}{B}'), a='63'),
               dict(stars=3, prompt='With numbers: 4 tens and 0 ones is ___.', work=big('4 tens and 0 ones = {B}{B}'), a='40 (not 4)')],
        exit=[dict(prompt='Write the number.', svg=tens_ones(2, 5), work=fr('{B}{B}'), a='25'),
              dict(prompt='Write the number.', svg=tens_ones(5, 3), work=fr('{B}{B}'), a='53')],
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
    TF = fr('10 and {B} more.') + fr('The number is {B}{B}.')   # one box per digit
    L.update(
        student_intro='In this lesson we will count to 20. A full ten frame is 10.',
        warm4=[Wm(f'How many?{vis(tenframe(5, s=40))}{fr("{B}")}', '5', 'How many counters?', 'Count', 'fluency'),
               Wm(f'What comes after 9?{choices([8, 10])}', '10', 'What number comes after 9?', 'Count', 'earlier grade'),
               Wm(f'How many?{vis(tenframe(8, s=40))}{fr("{B}")}', '8', 'How many counters?', 'Count', 'earlier grade'),
               Wm(f'Circle the number ten.{choices([1, 10, 0])}', '10', 'Circle the number ten.', 'Numbers', 'earlier grade')],
        prereq=[dict(q=f'How many?{frames(10, s=40)}{fr("{B}{B}")}', a='10', slide='How many counters? The frame is full.')],
        intro=dict(vocab=[('ten', 'a full ten frame'), ('count on', 'start at 10 and keep counting'), ('teen', '11 to 19: 10 and some more')],
                   svg=frames(14, s=44), rule='A full ten frame is 10. Count on: 11, 12, 13, 14. 10 and 4 more is 14.',
                   stem='10 and ___ more is ___.'),
        ido=[dict(wide=True, prompt='With objects: fill 1 ten frame. Put 4 more. Count on from 10.' + NOOBJ, svg=frames(14, s=44), work=TF,
                  a='10 and 4 more is 14.'),
             dict(wide=True, prompt='With objects: make 16 the same way.' + NOOBJ, svg=frames(16, s=44), work=TF, a='10 and 6 more is 16.')],
        wedo=[dict(wide=True, prompt='With pictures: how many counters?', svg=frames(12, s=36), work=TF, a='10 and 2 more is 12.'),
              dict(wide=True, prompt='With pictures: how many counters?', svg=frames(18, s=36), work=TF, a='10 and 8 more is 18.')],
        youdo=[dict(stars=1, wide=True, prompt='With numbers: write the missing number.', svg=ntrack(11, 15, s=70, hide=(13,)), work=fr('{B}{B}'), a='13'),
               dict(stars=2, wide=True, prompt='With numbers: write the missing number.', svg=ntrack(15, 20, s=70, hide=(18,)), work=fr('{B}{B}'), a='18'),
               dict(stars=3, wide=True, prompt='With numbers: count back. Write the missing number.', svg=ntrack(16, 20, s=70, hide=(17,)), work=fr('{B}{B}'),
                    a='17')],
        exit=[dict(prompt='How many counters?', svg=frames(13, s=36), work=fr('{B}{B}'), a='13'),
              dict(wide=True, prompt='Write the missing number.', svg=ntrack(11, 15, s=70, hide=(14,)), work=fr('{B}{B}'), a='14')],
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


BUILT = [tens_and_ones, count_to_20]
