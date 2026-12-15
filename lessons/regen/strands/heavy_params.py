"""The lesson's own picture and words, as params for heavier / lighter without a balance (lessons/regen/strands/heavy.js).

coverage_strands calls
    ok(type, text, svg)                     the match stands only when the lesson's picture is the one the type draws:
                                            no balance in it; hv_hands: the child holding one thing in each hand
                                            (_pk_b1.held: the hair, two arms); hv_pics: not that child.
    wording(type, text, answer, pic, grade) look ('k': the K boxes with A / B under them; 'pkab': the PK boxes with a
                                            circled letter beside each; 'pk': the things side by side), ask (heavy |
                                            light; hv_hands heavier | lighter), tier 1 (the Same rung: every lesson
                                            problem is a 2-picture problem), af 'small' (the rung's name, compare.js).
"""
import re
import balance_params

_HAIR = re.compile(r'fill="#2a1d14"')
_ARM = re.compile(r'<line [^>]*stroke="#(?:f2c9a0|c68a5a|8d5a3b)" stroke-width="[\d.]+" stroke-linecap="round"/>')


def held(svg):
    return bool(_HAIR.search(svg or "")) and len(_ARM.findall(svg or "")) == 2


def ok(t, text, svg):
    if balance_params.style(svg):
        return False
    return held(svg) if t == "hv_hands" else not held(svg)


def wording(t, text, answer="", pic=(), grade="PK"):
    svg = getattr(pic, "svg", "") or ""
    q = text.replace("|", " ")
    if t == "hv_hands":
        return {"ask": "lighter" if re.search(r"\blighter\b", q) else "heavier", "tier": 1, "af": "small"}
    look = "k" if grade == "K" else "pkab" if "data-letter=" in svg else "pk"
    return {"look": look, "ask": "light" if re.search(r"\blight one\b", q) else "heavy", "tier": 1, "af": "small"}
