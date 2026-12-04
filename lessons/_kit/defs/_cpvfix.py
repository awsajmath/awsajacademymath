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


def _rekey(L, sec):
    """after a reorder: each No writing way's key follows its problem's new place (the player opens the board by key)."""
    import json, html
    pre = 'pre' if sec == 'prereq' else sec
    out = []
    for i, p in enumerate(L[sec]):
        g = p.get('guide')
        m = re.search(r'<div class="gnopencil" data-np="([^"]*)"></div>', str(g or ''))
        if not m: out.append(None); continue
        e = json.loads(html.unescape(m.group(1))); e['key'] = f'{pre}-{i}'; out.append(e)
        ns = str(g).replace(m.group(0), f'<div class="gnopencil" data-np="{html.escape(json.dumps(e))}"></div>')
        if hasattr(g, 'kw'):
            n2 = type(g)(ns); n2.kw = dict(g.kw); ns = n2
        p['guide'] = ns
    if 'nopencil' in L: L['nopencil'][sec] = out


def move(L, sec, frm, to):
    """move problem frm of a section to place to (after every list of the def is set), keeping the No writing keys right."""
    L[sec].insert(to, L[sec].pop(frm))
    _rekey(L, sec)


def add_problem(L, sec, prob, note, support, best=None, tools=None, nopencil=None, at=None):
    """add one finished problem after the def has built its lists: note = the _gd fields (intro, point, steps, say, ell,
    tier2, watch, stuck ...), support = the Concrete/visual access card dict, best = its best tools, tools = (concrete_tool,
    visual_tool), nopencil = its No writing way. at = its place in the section (default: the end)."""
    import lessons as LS
    one = {'id': L['id'], 'grade': L.get('grade'), sec: [prob]}
    prob['guide'] = LS._gd(**dict(note, support=support))
    if best: LS.set_best(one, {sec: [best]})
    if tools: LS.set_support_tools(one, {sec: [tools]})
    if nopencil: LS.set_nopencil(one, {sec: [nopencil]})
    L[sec].append(prob)
    if 'nopencil' in L: L['nopencil'].setdefault(sec, [None] * (len(L[sec]) - 1)).append(None)
    move(L, sec, len(L[sec]) - 1, len(L[sec]) - 1 if at is None else at)


def set_stars(p, n):
    """change a You Do problem's star level, and the stars at the start of its note's teaching point"""
    p["stars"] = n
    g = p["guide"]; s = re.sub(r"(<h4>Teaching point</h4><p>)★+", r"\g<1>" + "★" * n, str(g))
    if hasattr(g, "kw"):
        s2 = type(g)(s); s2.kw = dict(g.kw); s = s2
    p["guide"] = s
