"""The approved counting hands (handoff/mockups/hands/hands.js), for the Python lesson builder.
assets/hands/hands.json is made from hands.js by assets/hands/build_hands.js (run it again if hands.js changes).
Finger order: 1 index; 2 adds middle; 3 adds ring; 4 adds little (thumb folded); 5 open hand; 0 a fist.
Skin tones light, brown, dark: pass tone, or leave it out and the tones take turns, so a page mixes them."""
import json
import os
import re

import svg

_F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'hands', 'hands.json')
_H = None
_n = [0]
TONES = ('light', 'brown', 'dark')


def _get(key):
    global _H
    if _H is None:
        _H = json.load(open(_F, encoding='utf-8'))
    return _H[key]


def ahand_inner(n, x, y, s=150, tone=None, side='R'):
    """the hand with n fingers up as an <svg> placed at (x, y), s tall (s * 0.75 wide)."""
    _n[0] += 1
    t = tone or TONES[(_n[0] - 1) % 3]
    m = _get(f'{max(0, min(5, n))}{t[0]}{side}')
    m = re.sub(r'\bhd(\d+)', lambda g: f'hp{_n[0]}x{g.group(1)}', m)       # ids unique on the page
    return m.replace('<svg ', f'<svg x="{x:.1f}" y="{y:.1f}" width="{s * 0.75:.1f}" height="{s:.1f}" ', 1)


def ahand(n, s=150, tone=None, side='R'):
    """one approved hand, n fingers up, as its own svg (s tall)."""
    return svg._svg(round(s * 0.75 + 4), round(s + 4), ahand_inner(n, 2, 2, s, tone, side))
