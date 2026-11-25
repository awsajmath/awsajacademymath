"""Helpers for year batch yb30 (G2 W10: equal groups, denominators of unit fractions, add fractions; G3 W10: multiples
of 3, add / subtract fractions, convert improper fractions, divide by 100, tenths on a place value chart; G4 W10:
mental strategies). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the finished yb22 / yb20 / yb23 helpers (never edits them):
  add_intros, add_tools   intro= line and Tools row on each problem note
  tf_rows, mc, calc        test formats: true / false rows, a) b) c) d) choices, option A calc cell text
  big_boxes, warm_text, warm_guide, fix_prompts, set_guide, PV, COL
  fnl, vcol                fraction number line; vertical (column) calculation
  SFB, FBOX, frf           stacked fraction answer boxes (box over a bar over box)
  big, fr                  large-type line / sentence frame"""
from defs._yb22 import (add_intros, add_tools, tf_rows, mc, calc, PV, COL, set_guide, big_boxes,  # noqa: F401
                        warm_text, warm_guide, fix_prompts)
from defs._yb20 import fnl, vcol, SFB, big, fr, NC, WR  # noqa: F401
from defs._yb23 import FBOX, frf  # noqa: F401


def all_of(opts):
    """'Circle all that apply' (test format): options to circle, more than one can be right."""
    return '<p class="choices">' + ''.join(f'<span class="ch">{o}</span>' for o in opts) + '</p>'
