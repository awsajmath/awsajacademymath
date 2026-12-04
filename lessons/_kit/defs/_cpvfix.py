"""Counting and Place Value pilot fixes (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md). Not a lesson.

fill_teacher(L, {"ido": [(say, stuck), ...], ...}): give every problem teacher wording in the guide format: "Teacher words"
(what to say) and "If stuck" (the prerequisite skill to reteach, with a ready reteach). Only parts the note does not
have yet are added (None skips one); the note keeps its fields, tools, support card and No writing way. Call it after
set_nopencil, before any final reorder, with one pair per problem in the def's list order.
"""
import re

_ORDER = ['Introduce', 'Teaching point', 'How to do it', 'Teacher words', 'Students say', 'Tell students', 'ELL access',
          'Tier 2-3 access', 'Watch for', 'If stuck', 'This shows']
_TAILS = ('<details class="gsupport"', '<div class="gnopencil', '<div class="gbest"')
_HAS = {'Teacher words': r'<h4>(Teacher words|Tell students|Students say)</h4>', 'If stuck': r'<h4>If stuck</h4>'}


def _insert(g, head, text):
    s = str(g or '')
    if re.search(_HAS[head], s): return g
    later = _ORDER[_ORDER.index(head) + 1:]
    pos = [m.start() for h in later for m in [re.search(f'<h4>{re.escape(h)}</h4>', s)] if m]
    pos += [s.find(t) for t in _TAILS if s.find(t) >= 0]
    at = min(pos) if pos else len(s)
    ns = s[:at] + f'<h4>{head}</h4><p>{text}</p>' + s[at:]
    if hasattr(g, 'kw'):
        n2 = type(g)(ns); n2.kw = dict(g.kw, **{'say' if head == 'Teacher words' else 'stuck': text}); return n2
    return ns


def fill_teacher(L, notes):
    for sec, lst in notes.items():
        assert len(lst) == len(L[sec]), (L['id'], sec, len(lst), len(L[sec]))
        for p, (say, stuck) in zip(L[sec], lst):
            if say: p['guide'] = _insert(p.get('guide'), 'Teacher words', say)
            if stuck: p['guide'] = _insert(p.get('guide'), 'If stuck', stuck)
