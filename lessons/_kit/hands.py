"""The approved counting hands (Tim, 4 Dec: "those hands look excellent"), one shared module for every paper and slide.

The drawings are handoff/mockups/hands/hands.js (original art following Tim's reference sheet; never the K5 Learning
art). hands_build.js turns them into hands_data.json, which this module reads, so Python needs no JavaScript.

    hand_svg(n, tone=None, side='R', h=160)   n = 0 (fist) to 5 fingers up; an <svg> h px tall (width 0.75 x h)

Finger order (DESIGN_RULES 4): 1 index; 2 adds middle; 3 adds ring; 4 adds little; 5 open hand.
Tones light, brown, dark: with no tone given they take turns, so the hands on a page are mixed.
"""
import itertools, json, os

_D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hands_data.json'), encoding='utf-8'))
TONES = ('light', 'brown', 'dark')
_tones = itertools.cycle(TONES)
_ids = itertools.count()


def hand_svg(n, tone=None, side='R', h=160):
    n = max(0, min(5, int(n)))
    tone = tone if tone in TONES else next(_tones)
    s = _D[f'{n}-{tone}-{"L" if side == "L" else "R"}'].replace('__HID__', f'hd{next(_ids)}')
    return s.replace('<svg ', f'<svg width="{h * .75:.1f}" height="{h:.1f}" ', 1)
