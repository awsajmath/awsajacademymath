"""Object pictures from SVG files (assets/pictures/), for kinds whose hand-drawn version was not clear enough
(Tim, Nov 2026: "the quality of these images are subpar" - the cow with two legs, the sandwich that read as a
plain triangle).

    pictures.draw(kind, cx, cy, s, col=None)   -> SVG markup centred at (cx, cy), about s wide, or None

The picture helpers (defs/_k_addition.icon, _k_w13.pic, _k_w10.kpic, _pk_a.pkpic, _cc_b1.obj, ...) call this first
and fall back to their own drawing when it returns None, so a lesson needs no change. A colour asked for (col) keeps
the hand drawing, so "colour the red one" pictures still work.

Style: flat shapes with one dark outline round the whole picture (the same black-edged look as the hand drawings,
and it prints clearly in black and white). Sources and licences: assets/LICENSES.md (Microsoft Fluent Emoji, MIT,
plus a few drawn here in the same style)."""
import os
import re

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'pictures')
INK = '#222'

# kind used by the lessons -> file in assets/pictures (without .svg)
KINDS = {
    'cow': 'cow', 'sheep': 'sheep', 'camel': 'camel', 'ant': 'ant', 'banana': 'banana', 'giraffe': 'giraffe',
    'wolf': 'wolf', 'cakeslice': 'shortcake', 'date': 'date', 'sandwich': 'sandwich',
    'automobile': 'automobile',                       # G1 parts and whole: the car is the whole
    'catbody': 'catbody',                     # a whole cat (picture fixes, 4 Dec); 'cat' stays the cat face
    'childlight': 'child_light', 'childmedium': 'child_medium', 'childdark': 'child_dark',   # a child's face, 3 skin tones (4 Dec)
    'grandma': 'old_woman',          # a new kind (picture fixes, 4 Dec): marks Grandma's house on the PK4 story map
    'mapschool': 'school', 'mapslide': 'playground_slide',   # the school map icons (Explore mapping, picture fixes Dec)
}
KINDS.update({'icecream': 'soft_ice_cream', 'parcel': 'package'})      # G2 picture fixes (find change, measure mass)

_cache = {}


def _inner(name):
    if name not in _cache:
        s = open(os.path.join(DIR, name + '.svg'), encoding='utf-8').read()
        body = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', s, flags=re.S).strip()
        body = re.sub(r'>\s+<', '><', body)
        # the outline: the same shapes, filled and stroked in ink, drawn underneath
        sil = re.sub(r'\s(stroke|stroke-width|stroke-linecap|stroke-linejoin)="[^"]*"', '', body)
        sil = re.sub(r'fill="(?!none)[^"]*"', f'fill="{INK}"', sil)
        _cache[name] = (body, sil)
    return _cache[name]


def has(kind, col=None):
    return col is None and kind in KINDS


def draw(kind, cx, cy, s=50, col=None):
    """the picture for kind centred at (cx, cy), s wide and tall; None when there is no file for it (or a colour
    was asked for)."""
    if not has(kind, col):
        return None
    body, sil = _inner(KINDS[kind])
    sw = min(2.6, max(1.2, 3.4 * 32 / max(s, 1)))      # about a 1.7 px edge, like the hand drawings' 1.8 px stroke
    p = sw / 2 + 0.2
    v = 32 + 2 * p
    return (f'<svg x="{cx - s / 2:.1f}" y="{cy - s / 2:.1f}" width="{s:.1f}" height="{s:.1f}" '
            f'viewBox="{-p:.2f} {-p:.2f} {v:.2f} {v:.2f}" overflow="visible">'
            f'<g stroke="{INK}" stroke-width="{sw:.2f}" stroke-linejoin="round" stroke-linecap="round">{sil}</g>'
            f'{body}</svg>')
