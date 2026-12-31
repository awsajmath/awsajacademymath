"""Which lesson problems get the Regenerate corner buttons (lessons/player/regenbtns.js), and with what.

Reads (never writes) the Regenerate engine's coverage scripts:
  lessons/regen/coverage.py          Counting and Place Value lessons: rows(), classify(), params_for(), tiers_for()
  lessons/regen/coverage_strands.py  the other strands (Addition and Subtraction, Multiplication and Division, Fractions)
and writes ONE small data file for the player (no problem text):

  lessons/player/regen_matches.json
    {"v": 1, "lessons": {lessonId: [[part, n, type, params, hide], ...]}}
    (a word problem tagged by hand in lessons/regen/banks/wp_tags.json gets the word-problem bank's type: wp_tagged)
    lessonId = the lesson def's id (= window.LESSON.id on the lesson page)
    part     = "prereq" | "ido" | "wedo" | "youdo" | "exit";  n = the problem's index in that list of the def (-1: no buttons,
               only the Extra practice sheet reads it)
    params   = the engine params: grade, the wording's parameters and tier (the lesson problem's own size: coverage.py
               params_for / tiers_for for CPV, coverage_strands.py params_for / tiers_for for the strands)
    hide     = "" or "e" (Regen.canEasier is false: no Easier button), "h" (Regen.canHarder is false: no Harder button), "eh"

Every match is generated once here (Same, Easier, Harder, and an 8-problem practice page, in node with the same engine
files the player loads); a match the engine cannot make is left out and counted.

It also checks where each match goes on the lesson's page (lessons/<slug>/index.html), the same way the player does
(regenbtns.js placeOf): Check slide boxes = prereq, I Do slides = ido, We Do slides = wedo, You Do list rows and
Extra Practice slides = youdo, Exit boxes = exit (the page's L.guideProblems labels say which You Do and Exit problems
are on the sheet and which went to Extra Practice). It prints matched / on screen / unmatched counts by grade.

    python3 lessons/player/build_regen_matches.py [--report OUT.json]
"""
import argparse, glob, html, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REGEN = ROOT / "lessons" / "regen"
sys.path.insert(0, str(REGEN))
import coverage as cpv            # noqa: E402  (read only)
import coverage_strands as cs     # noqa: E402  (read only)

OUT = HERE / "regen_matches.json"
PARTS = ["prereq", "ido", "wedo", "youdo", "exit"]

# node: load the engine as the player does, generate each match, return the ones that work
CHECK_JS = r"""
const path = require('path'), fs = require('fs');
const D = process.argv[1];
const R = require(path.join(D, 'regen.js'));
for (const dir of ['types', 'strands']) for (const f of fs.readdirSync(path.join(D, dir)).filter(f => /^[a-z0-9]+\.js$/.test(f)).sort()) require(path.join(D, dir, f));
let input = ''; process.stdin.on('data', d => input += d);
process.stdin.on('end', () => {
  const out = JSON.parse(input).map(it => {
    try {
      if (!R.TYPES[it.type]) return 'no type';
      const P = it.params, same = R.generate(it.type, P, 'same', 'v1');
      if (P.fit) { R.generate(it.type, P, 'same', 'v2'); return { e: true, h: true }; }   // its other levels come from its ladder, which leaves out the ones without the lesson's operation
      if (R.canEasier(same)) R.generate(it.type, Object.assign({}, P, { tier: same.tier }), 'easier', 'v1');
      if (R.canHarder(same)) R.generate(it.type, Object.assign({}, P, { tier: same.tier }), 'harder', 'v1');
      R.generate(it.type, P, 'same', 'v2');
      const pg = R.practicePage([{ type: it.type, params: P }], { count: 8, level: 'mixed' }, 'v1');
      if (pg.problems.length !== 8) return 'practice page';
      return { e: R.canEasier(it.type, P), h: R.canHarder(it.type, P) };
    } catch (e) { return String(e.message || e).slice(0, 80); }
  });
  process.stdout.write(JSON.stringify(out));
});
"""


def collect():
    """[(grade, lesson, part, n, type, params, text)] for every matched lesson problem (CPV first; a strand row of the same
    problem is not added twice)"""
    out, seen = [], set()
    rows, skipped = cpv.rows()
    items = []
    for r in rows:
        t = cpv.classify(r["text"], r["grade"], r["answer"])
        if t:
            items.append((r, t, cpv.params_for(t, r["text"], r["grade"], r["answer"])))
    tiered = cpv.tiers_for([(t, P) for r, t, P in items])
    for (r, t, P), Q in zip(items, tiered):
        k = (r["lesson"], r["part"], r["n"])
        if k in seen:
            continue
        seen.add(k)
        out.append((r["grade"], r["lesson"], r["part"], r["n"], t, Q, r["text"]))
    for f in cs.rules_files():
        strand, nyet, rules = cs.load_rules(f)
        srows, sk = cs.strand_rows(strand)
        skipped += sk
        for r in srows:
            t = cs.classify(r["text"], r["grade"], nyet, rules, r.get("pictext", ""))
            k = (r["lesson"], r["part"], r["n"])
            if not t or k in seen:
                continue
            seen.add(k)
            # the lesson problem's own level (coverage_strands.params_for: its wording and size; a CPV type in a strand's
            # rules reads its wording and number like the CPV lessons do)
            out.append((r["grade"], r["lesson"], r["part"], r["n"], t, cs.params_for(t, r["text"], r["grade"], r.get("answer", ""), r.get("pic", ())), r["text"]))
    out += measure2_matches(seen)
    out += review_matches()
    # the warm-up boxes of every lesson (Tim, 5 Dec, "Regenerate buttons everywhere"): matched like lesson problems
    wrows = warm_rows()
    witems = []
    for r in wrows:
        t = cpv.classify(r["text"], r["grade"], r["answer"])
        if t:
            witems.append((r, t, cpv.params_for(t, r["text"], r["grade"], r["answer"])))
    for (r, t, P), Q in zip(witems, cpv.tiers_for([(t, P) for r, t, P in witems])):
        seen.add((r["lesson"], "warm", r["n"]))
        out.append((r["grade"], r["lesson"], "warm", r["n"], t, Q, r["text"]))
    for f in cs.rules_files():
        strand, nyet, rules = cs.load_rules(f)
        for r in wrows:
            k = (r["lesson"], "warm", r["n"])
            if k in seen:
                continue
            t = cs.classify(r["text"], r["grade"], nyet, rules, r.get("pictext", ""))
            if t:
                seen.add(k)
                out.append((r["grade"], r["lesson"], "warm", r["n"], t, cs.params_for(t, r["text"], r["grade"], r.get("answer", ""), r.get("pic", ())), r["text"]))
    # one node call sets every strand problem's tier
    k = [i for i, it in enumerate(out) if "key" in it[5] or "n" in it[5]]
    for i, Q in zip(k, cs.tiers_for([(out[i][4], out[i][5]) for i in k])):
        out[i] = out[i][:5] + (Q,) + out[i][6:]
    now = lesson_words()
    return closed(hand_tagged(wp_tagged(out, now), now)), skipped


REVIEW_NOT = [  # read by a person, 27 Dec: the type's new problem trains another skill than the review problem, so no buttons: (type, words)
    ("addsub_bond", r"Make 10 first"), ("addsub_missing", r"\bfirst\b"), ("addsub_tens", r"\b2 \w*\s?(?:facts|missing)|Find the missing number"),
    ("addsub_objects", r"\bleft\b|not blue|2 facts"), ("addsub_numberline", r"not blue|\bleft\b"), ("count", r"\btens?\b|bundle|\bpack\b|full row"),
    ("tensones", r"Circle the word|\?.*Write the tens"), ("fractions_shaded", r"1 whole"), ("multdiv_column", r"Use \d+ ="),
    ("times10", r"Break"), ("multdiv_divide", r"Break|parts"),
]
REVIEW_OF = {}  # (review day, part, n) -> the old lesson the problem comes from


def measure2_matches(seen):
    """measurement problems the older rules leave out (round 2, Dec 2026: strands/measure2_params.py), then the warm-up
    boxes that practice an earlier number skill"""
    import measure2_params as m2
    out, rules = [], [cs.load_rules(f) for f in cs.rules_files()]
    for r in cs.strand_rows("measurement")[0]:
        k = (r["lesson"], r["part"], r["n"])
        if k in seen:
            continue
        hit = m2.match(r)
        if hit:
            t, P = hit[0], m2.finish(hit[0], hit[1], r, cs)
        else:
            t = m2.warm(r, cs, rules, cpv.classify)
            if not t:
                continue
            P = cs.params_for(t, r["text"], r["grade"], r.get("answer", ""), r.get("pic", ()))
        seen.add(k)
        out.append((r["grade"], r["lesson"], r["part"], r["n"], t, P, r["text"]))
    return out


def review_matches():
    """the mixed review days (index.json "review_days"): each problem names the old lesson it comes from (_r.src), and is matched
    with the rules of that lesson's strand"""
    idx = json.loads((ROOT / "lessons" / "index.json").read_text(encoding="utf-8"))
    days = [(d["grade"], d["id"]) for d in idx.get("review_days", [])]
    if not days:
        return []
    lesson = {(x["grade"], html.unescape(x["title"])): x["id"] for x in idx["lessons"]}
    cpv_ids, files = {l for g, l in cpv.cpv_lessons()}, [cs.load_rules(f) for f in cs.rules_files()]
    strands = {s: {l for g, l in cs.strand_lessons(s)} for s, nyet, rules in files}
    out, seen, items, rows, srows, old = [], set(), [], [], [], {}
    import contextlib, io
    sys.path.insert(0, str(cpv.KIT))
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        import lessons as LS
    for L in LS.LESSONS:                 # the same reading as coverage.rows() and coverage_strands.strand_rows()
        g = next((g for g, l in days if l == L["id"]), None)
        for part, n, p in [(part, n, p) for part in ("wedo", "youdo") for n, p in enumerate(L.get(part) or [])] if g else []:
            old[(L["id"], part, n)] = lesson.get((g, html.unescape((p.get("_r") or {}).get("src", ""))))
            t = cs._text(p.get("prompt")) + " | " + cs._text(p.get("work") or p.get("q"))
            svg = cs._text(p.get("svg")) + " " + " ".join(re.findall(r"<svg.*?</svg>", t, flags=re.S))
            pic = cs.PicNums(cs.pic_numbers(svg)); pic.svg = svg
            t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", "[PIC]", t, flags=re.S)))).strip()
            r = dict(grade=g, lesson=L["id"], part=part, n=n, text=t, answer="" if p.get("a") is None else html.unescape(str(p["a"])))
            rows.append(dict(r, pic=bool(p.get("svg")) or "[PIC]" in t))
            srows.append(dict(r, pic=pic, pictext=cs.PicText(cs.pic_text(svg), svg)))
            srows[-1]["pictext"].answer = r["answer"]
    REVIEW_OF.update(old)
    for r in rows:
        k = (r["lesson"], r["part"], r["n"])
        t = cpv.classify(r["text"], r["grade"], r["answer"]) if old.get(k) in cpv_ids else None
        if t:
            items.append((r, t, cpv.params_for(t, r["text"], r["grade"], r["answer"])))
    for (r, t, P), Q in zip(items, cpv.tiers_for([(t, P) for r, t, P in items])):
        seen.add((r["lesson"], r["part"], r["n"]))
        out.append((r["grade"], r["lesson"], r["part"], r["n"], t, Q, r["text"]))
    for strand, nyet, rules in files:
        for r in srows:
            k = (r["lesson"], r["part"], r["n"])
            if k in seen or old.get(k) not in strands[strand]:
                continue
            t = cs.classify(r["text"], r["grade"], nyet, rules, r.get("pictext", ""))
            if t:
                seen.add(k)
                out.append((r["grade"], r["lesson"], r["part"], r["n"], t, cs.params_for(t, r["text"], r["grade"], r.get("answer", ""), r.get("pic", ())), r["text"]))
    return [x for x in out if not any(x[4] == t and re.search(w, x[6], re.I) for t, w in REVIEW_NOT)]


def lesson_words():
    """{(lesson, part, n): "the prompt | the work"} of every problem as the lessons have it now"""
    import contextlib, io
    sys.path.insert(0, str(cpv.KIT))
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        import lessons as LS
    clean = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", "[PIC]", t, flags=re.S)))).strip()
    return {(L["id"], part, n): clean(cs._text(p.get("prompt")) + " | " + cs._text(p.get("work") or p.get("q")))
            for L in LS.LESSONS for part in PARTS for n, p in enumerate(L.get(part) or [])}


def words(s):
    return re.sub(r"[^a-z0-9]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s.replace("[PIC]", " "))).lower()).strip()


def same_problem(q, text):
    """is a tag's own copy of its problem (q) still the problem the lesson has (text)? Names and small wording edits are fine."""
    a, b = words(q), words(text)
    if not a or not b or a in b or b in a:
        return True
    A, B = set(a.split()), set(b.split())
    return len(A & B) > 0.8 * len(A | B) and re.findall(r"\d+", a) == re.findall(r"\d+", b)


# an open problem ("Find 3 ways.", "Use 2 cards to make ..."): the engine's types ask for one answer, so a new problem would be
# another, easier kind. No buttons, except for a type that asks for ways itself
OPEN = re.compile(r"\bfind (?:all |all the )?(?:\d )?(?:different )?ways\b|\bfind both ways|\bfind all \d\b|\bfind \d (?:numbers|ways)\b|\bin 2 different ways|"
                  r"\buse (?:all )?\d (?:blue |red )?cards?\b|\buse the cards\. make|\bchoose \d cards|\bpick a (?:whole|number)|\bwhat could\b|"
                  r"\bmake \d+\. add one time|\bone (?:is 1 more than|comes just after) the other|\bmake \d facts|\bfind all the (?:numbers|ways|numerators|points|equivalent)", re.I)
OPEN_OK = {"pv_ways", "match_ways", "fractions_twoways", "fl_open", "multdiv_combos", "est_arrow"}
NOT = [("pk_draw", r"^\W*Circle"), ("addsub_objects", r"\btake some away")]  # read by a person, 27 Dec: the type makes another kind: (type, words)


def closed(out):
    """the matches without the open problems. A lesson whose only taught match was an open one keeps it as n = -1: no slide has
    it, so no buttons, and the Extra practice sheet (xpsheet.js) still knows the lesson's skill"""
    ok = lambda it: (it[4] in OPEN_OK or not OPEN.search(it[6])) and not any(it[4] == t and re.search(w, it[6], re.I) for t, w in NOT)
    taught = lambda it: it[2] in PARTS[1:]
    left = [it for it in out if ok(it)]
    have = {it[1] for it in left if taught(it)}
    for it in out:
        if not ok(it) and taught(it) and it[1] not in have:
            have.add(it[1])
            left.append(it[:3] + (-1,) + it[4:])
    return left


def wp_tagged(out, now):
    """the word-problem bank (L1, Tim 11 Dec): a word problem tagged BY HAND in lessons/regen/banks/wp_tags.json gets the
    bank's type for its schema (wp_puttogether ...), its unknown and its band; the tag replaces any match the wording rules
    made. No regex picks a bank type: an untagged problem never gets one (lessons/regen/wp_audit.py checks this)."""
    tags = json.loads((REGEN / "banks" / "wp_tags.json").read_text(encoding="utf-8"))["tags"]
    at = {(it[1], it[2], it[3]): i for i, it in enumerate(out)}
    for key, tg in tags.items():
        l, part, n = key.split("|")
        if not same_problem(tg["q"], now.get((l, part, int(n)), "")):
            print(f"  old tag, not used (the lesson has another problem there now): {key}")
            continue
        g = "K" if l.startswith("K_") else l.split("_")[0]
        row = (g, l, part, int(n), tg["type"], {"grade": g, "tier": tg["band"], "unknown": tg["unknown"]}, tg["q"])
        i = at.get((l, part, int(n)))
        if i is None:
            out.append(row)
        else:
            out[i] = row
    return out


def hand_tagged(out, now):
    """number problems matched BY HAND in lessons/regen/banks/hand_tags.json (the wording rules do not know their words):
    the engine type and its params as written there; the tag replaces any match the wording rules made."""
    tags = json.loads((REGEN / "banks" / "hand_tags.json").read_text(encoding="utf-8"))["tags"]
    at = {(it[1], it[2], it[3]): i for i, it in enumerate(out)}
    for key, tg in tags.items():
        l, part, n = key.split("|")
        if not same_problem(tg["q"], now.get((l, part, int(n)), "")):
            print(f"  old tag, not used (the lesson has another problem there now): {key}")
            continue
        row = (tg["params"]["grade"], l, part, int(n), tg["type"], dict(tg["params"]), tg["q"])
        i = at.get((l, part, int(n)))
        if i is None:
            out.append(row)
        else:
            out[i] = row
    return out


GCODE = {"PK4": "PK", "PK": "PK", "Kindergarten": "K", "KG": "K", "K": "K"}


def warm_rows():
    """the warm-up slide's boxes (render_html.warm4: the 4 boxes the slide and the sheet show, warm-0 .. warm-3) of every
    lesson, as rows like coverage.rows(): text "instruction | the problem", the answer"""
    import contextlib, io
    sys.path.insert(0, str(cpv.KIT))
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        import lessons as LS
        import render_html as RH
    out, other = [], page_other()
    clean = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
    for L in LS.LESSONS:
        g = str(L.get("grade", ""))
        m = re.search(r"Grade (\d)", g)
        grade = "G" + m.group(1) if m else GCODE.get(g.strip())
        if not grade:
            continue
        for i, w in enumerate(RH.warm4(L)):
            q = str(w.get("q") or "")
            pic = cs.pic_numbers(" ".join(re.findall(r"<svg.*?</svg>", q, flags=re.S)))  # a picture-only box: its numbers
            q = re.sub(r"<svg.*?</svg>", "[PIC]", q, flags=re.S)
            cut = re.search(r"<(p|div)\b", q)
            head, rest = (q[:cut.start()], q[cut.start():]) if cut else ("", q)
            row = dict(grade=grade, lesson=L["id"], part="warm", n=i, text=clean(head) + " | " + clean(rest), answer=html.unescape(str(w.get("a", ""))), pic=pic)
            shown = other.get(f"{L['id']}|warm|{i}", {}).get("as")
            if shown:   # the slide shows another problem than the def: matched by the slide's
                row.update(text=shown[0], answer=shown[1], pic=[])
            row["pictext"] = cs.PicText("", "")  # no picture is read here; the geometry types read the answer from it
            row["pictext"].answer = row["answer"]
            out.append(row)
    return out


def page_other():
    """{"lesson|part|n": {"slide", "as"}}: the problems whose slide shows another problem than the def (banks/page_other.json)"""
    return json.loads((REGEN / "banks" / "page_other.json").read_text(encoding="utf-8"))["pages"]


# the operations of the lesson's own problem (30 Dec 2026: "4/8 − 2/8" must not become "1/10 × 5"): params.fit, read by
# Regen.generate. Only the types that mix operations need it, so it is written only where a made problem leaves the lesson's
OP_WORDS = [("−", r"\bsubtract|\btake (?:some |\d+ )?away|\btaken away|\bhow many (?:are |is )?left|\bdifference\b|\bminus\b|\bcross out \d"), ("+", r"\badd\b|\bin all\b|\baltogether\b|\bplus\b|\bcount on\b"),
            ("÷", r"\bdivide\b|\bshare\b"), ("×", r"\bmultiply\b|\btimes\b|\bfactor\.")]
DIMS = [("length", r"\bmm\b|\bcm\b|\bk?m\b|meters?\b|\binch|\bfoot\b|\bfeet\b|\byards?\b|\bmiles?\b|\blong\b|\bwide\b|length|\btall\b"), ("mass", r"\bk?g\b|grams?\b|\bounces?\b|\bpounds?\b|\blb\b|\boz\b|mass|heav|weigh"),
        ("capacity", r"\bmL\b|\bL\b|liters?\b|\bpints?\b|\bquarts?\b|\bgallons?\b|\bcups?\b|capacity"), ("time", r"\bseconds?\b|\bminutes?\b|\bhours?\b|\bdays?\b|\bweeks?\b|\bmonths?\b|\byears?\b|o'clock")]


def dims_of(text):
    """what the problem measures: a time problem's easier problem is about time, never the mass of a chair"""
    return [d for d, w in DIMS if re.search(w, text)]


# problems whose words fit a type of another number kind (read by a person, 30 Dec): (type, question, answer, new type or None for no buttons, params)
REMAP = [
    ("fractions_dec_partwhole", r"^(?!.*\d\.\d)", r"^\D*\d+/\d+\D*$", "fractions_decompose", {}),
    ("fractions_dec_numline", r"^(?!.*\d\.\d)", r"^\D*(?:\d+ )?\d+/\d+\D*$", "fractions_numline", {}),
    ("fractions_dec_missing", r"^(?!.*\d\.\d)(?!.*÷ 10)", r"^\d+$", "multdiv_missing", {}),
    ("fractions_dec_shift", r"^(?!.*\d\.\d)(?!.*[Ff]raction)\D*\d+0 [×÷] 1", r"^(?!.*\d\.\d)", "times10", {}),
    ("fractions_dec_pv", r"XIV|% of a number", r"", None, {}),
    ("fractions_missing", r"Then subtract", r"", "fractions_addsub", {"tier": 0, "op": "−"}),
    ("addsub_missing", r"missing digits", r"", "addsub_digits", {}),
    ("multdiv_share", r"[Hh]ow many groups of", r"", "same", {"kind": "group"}),
]


def remapped(items):
    import contextlib, io
    sys.path.insert(0, str(cpv.KIT))
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        import lessons as LS
    ans = {(L["id"], part, n): re.sub(r"<[^>]+>", "", str(p.get("answer") or p.get("a") or "")).strip() for L in LS.LESSONS for part in PARTS for n, p in enumerate(L.get(part) or [])}
    out, n = [], Counter()
    for it in items:
        a = ans.get((it[1], it[2], it[3]), "")
        for t, q, w, to, P in REMAP:
            if it[4] == t and re.search(q, it[6]) and re.search(w, a):
                n[t] += 1
                if to == "same":
                    it = it[:5] + ({**it[5], **P},) + it[6:]
                elif to:
                    it = it[:4] + (to, {"grade": it[5]["grade"], **P}) + it[6:]
                else:
                    it = None
                break
        if it:
            out.append(it + (a,) if len(it) == 7 else it)
    print(f"  moved to the type of their own kind of number: {dict(n)}")
    return out


def ops_of(text, answer="", P=None):
    """the operations in the question; in its answer when the question shows none (True or False lines drawn as pictures)"""
    got = _ops(text) or _ops(re.sub(r"[(].*", "", answer) if "=" in answer.split("(")[0] else answer)
    return got or (P or {}).get("op") if (P or {}).get("op") in ("+", "−", "×", "÷") else got


def _ops(text):
    s = re.sub(r"(?<=[\d\s])[-–](?=\s*\d)", "−", text)
    got = "".join(c for c in "+−×÷" if c in s)
    if "÷" in got and "×" in got or "+" in got and "×" in got:  # 3 × 4 with its addition 4 + 4 + 4, a division checked by multiplying: both are the lesson's
        return got
    return got or "".join(c for c, w in OP_WORDS if re.search(w, s, re.I))


FIT_JS = r"""
const path = require('path'), fs = require('fs'), D = process.argv[1];
const R = require(path.join(D, 'regen.js'));
for (const dir of ['types', 'strands']) for (const f of fs.readdirSync(path.join(D, dir)).filter(f => /^[a-z0-9]+\.js$/.test(f)).sort()) require(path.join(D, dir, f));
const LD = require(path.join(D, 'ladder.js')), S = require(path.join(D, 'skills.js'));
let input = ''; process.stdin.on('data', d => input += d);
process.stdin.on('end', () => { const M = {};
  const made = (t, P) => { const k = t + JSON.stringify(P); if (!M[k]) { M[k] = []; for (let i = 1; i <= 6; i++) try { M[k].push(R.generate(t, P, 'same', 'v' + i * 7)); } catch (e) { M[k].push(null); } } return M[k]; };
  const FIT = {};
  const out = JSON.parse(input).map(([t, P, ops]) => {
    const k = t + JSON.stringify(P) + ops; if (k in FIT) return FIT[k];
    return (FIT[k] = (() => { try {
      if (!ops || /^wp_/.test(t) || !['add', 'mul', 'frac', 'dec', 'units', 'money'].includes(S.of(t)[0])) return null;
      const bad = Q => made(t, Q).some(p => p && R.opsOf(p).some(o => o && ![...ops].some(c => o.includes(c))));
      const C = LD.core(t, P), tiers = C.tiers;
      if (!bad(Object.assign({}, P, { tier: tiers[C.at] })) && !tiers.some(x => bad(Object.assign({}, P, { tier: x })))) return null;
      // the lesson's own level with its operation; else the nearest level that has it
      const n = R.tiers(t, P).length, at = tiers[C.at], order = [...Array(n).keys()].sort((a, b) => Math.abs(a - at) - Math.abs(b - at) || a - b);
      for (const x of order) { const Q = Object.assign({}, P, { fit: ops, tier: x }); if (made(t, Q).every(Boolean)) return x === at && P.tier == null ? { fit: ops } : { fit: ops, tier: x }; }
      return 'none';
    } catch (e) { return null; } })()); });
  process.stdout.write(JSON.stringify(out)); });
"""


def fitted(items):
    """the matches with params.fit (and the level that has the operation) where the type would leave the lesson's operation"""
    items = remapped(items)
    r = subprocess.run(["node", "-e", FIT_JS, str(REGEN)], input=json.dumps([[it[4], {k: v for k, v in it[5].items() if v is not None}, ops_of(it[6], it[7], it[5])] for it in items]), capture_output=True, text=True, check=True)
    out, miss, n = [], Counter(), 0
    for it in items:
        OPS[(it[1], it[2], it[3])] = (ops_of(it[6], it[7], it[5]), dims_of(it[6]))
    for it, f in zip(items, json.loads(r.stdout)):
        if f == "none":
            miss[it[4]] += 1
            FIT_MISS.append([it[1], it[2], it[3], it[4], it[6]])
        elif f:
            n += 1
            it = it[:5] + ({**it[5], **f},) + it[6:]
        out.append(it[:7])
    print(f"  kept to the lesson's operation: {n} problems; a type that cannot make it: {dict(miss.most_common(12))}")
    return out


FIT_MISS, OPS = [], {}


def check(items):
    req = [dict(type=t, params=P) for g, l, part, n, t, P, _ in items]
    res = subprocess.run(["node", "-e", CHECK_JS, str(REGEN)], input=json.dumps(req), capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


# ---------------------------------------------------------------- where a match goes on the lesson page (mirrors regenbtns.js)
def lesson_pages():
    """lesson id -> index.html path"""
    m = {}
    for f in glob.glob(str(ROOT / "lessons" / "*" / "index.html")):
        with open(f, encoding="utf-8") as fh:
            g = re.search(r'window\.LESSON = \{"id": "([^"]+)"', fh.read())
        if g:
            m.setdefault(g.group(1), f)
    return m


def page_slots(path):
    """{(part, n): the element the buttons go on} for every problem the page shows (None: the page has no problem map)"""
    from bs4 import BeautifulSoup
    t = open(path, encoding="utf-8").read()
    gm = re.search(r"Object\.assign\(window\.LESSON, (\{.*?\})\);</script>", t, re.S)
    GP = json.loads(gm.group(1)).get("guideProblems", {}) if gm else {}
    if not GP:
        return None
    s = BeautifulSoup(t, "html.parser")
    secs = s.select("#stage > section") or s.select("#stage section")
    bar = lambda sec: (sec.select_one(":scope > .bar").get_text(" ", strip=True) if sec.select_one(":scope > .bar") else "")
    keys = lambda p: sorted(int(k.split("-")[1]) for k in GP if k.startswith(p + "-"))
    num = lambda k, pre: int(re.match(pre + r" (\d+)", GP[k]["label"]).group(1)) - 1
    at = {}
    # Warm-up: the first warm-up slide's 4 boxes (warm-0 .. warm-3), not its answers slide
    ws = [x for x in secs if x.get("data-sec") == "Warm-up" and x.select(".w4grid") and not x.select(".aval")]
    for i, c in enumerate(ws[0].select(".w4grid > .wcell") if ws else []):
        at[("warm", i)] = c
    # Check: the first Check slide with boxes and no answers; its boxes in order
    chk = [x for x in secs if x.get("data-sec") == "Check" and x.select(".ccell") and not x.select(".aval")]
    cells, pre = (chk[0].select(".cgrid > .ccell") if chk else []), keys("pre")
    if len(cells) == len(pre):
        for i, n in enumerate(pre): at[("prereq", n)] = cells[i]
    # I Do, We Do: one problem per slide, in order
    for part, sec in (("ido", "I Do"), ("wedo", "We Do")):
        sl, ks = [x for x in secs if x.get("data-sec") == sec and x.select(":scope > .badge.pb")], keys(part)
        if len(sl) == len(ks):
            for i, n in enumerate(ks): at[(part, n)] = sl[i]
    # You Do: the list's rows ("You Do 3" is row 3); a lesson built with one You Do problem per slide: those slides
    yl = [x for x in secs if x.get("data-sec") == "You Do" and x.select(".ylist") and not x.select(".ylist.ans")]
    lis = yl[0].select(".ylist > li") if yl else []
    single = [x for x in secs if x.get("data-sec") == "You Do" and x.select(":scope > .badge.pb") and not bar(x).startswith("Extra Practice")]
    yd = [k for k in GP if k.startswith("youdo-") and re.match(r"You Do \d+", GP[k]["label"])]
    y0 = min((num(k, "You Do") for k in yd), default=0)   # a mixed review day numbers its You Do 5 to 8
    for k in yd:
        i, n = num(k, "You Do") - y0, int(k.split("-")[1])
        if len(lis) == len(yd): at[("youdo", n)] = [lis[i]] + yl[0].select("template.ypop")[i:i + 1]   # a row shows its prompt; its big copy has the rest
        elif len(single) == len(yd): at[("youdo", n)] = single[i]
    # Exit: the exit slide's boxes ("Exit 2" is box 2)
    ecs = [x for x in secs if x.get("data-sec") == "Exit"]
    ex = [k for k in GP if k.startswith("exit-") and re.match(r"Exit \d+", GP[k]["label"])]
    eb = ecs[0].select(".egrid > .ecell") if ecs else []
    if len(eb) == len(ex):
        for k in ex: at[("exit", int(k.split("-")[1]))] = eb[num(k, "Exit")]
    # Extra Practice slides (after the exit ticket): You Do and exit problems that did not fit on the sheet
    extra = [x for x in secs if x.get("data-sec") == "You Do" and bar(x).startswith("Extra Practice")]
    xp = [k for k in GP if re.match(r"Extra Practice \d+", GP[k]["label"])]
    if len(extra) == len(xp):
        for k in xp:
            part = k.split("-")[0]
            if part in ("youdo", "exit"): at[(part, int(k.split("-")[1]))] = extra[num(k, "Extra Practice")]
    return at



# ---------------------------------------------------------------- the difficulty ladder of each match (lessons/regen/ladder.js)
# Tim, 5 Dec ("Easier / Harder: a full ladder for every problem"): Prerequisite levels below the type's own levels (the
# lesson's own Check, then the pathway's "Builds on" chain), Enrichment levels above them (reasoning with the same model,
# the next lessons in the chain, Grade 6 CCSS for Grade 5 and the top of a strand). The core levels are the type's own tiers
# that keep the model (Regen.ladder.core). node picks the candidates that can be made, in order.
LADDER_JS = r"""
const path = require('path'), fs = require('fs');
const D = process.argv[1];
const R = require(path.join(D, 'regen.js'));
for (const dir of ['types', 'strands']) for (const f of fs.readdirSync(path.join(D, dir)).filter(f => /^[a-z0-9]+\.js$/.test(f)).sort()) require(path.join(D, dir, f));
const LD = require(path.join(D, 'ladder.js')), SK = require(path.join(D, 'skills.js'));
const ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6'], gi = g => ORDER.indexOf(g);
let input = ''; process.stdin.on('data', d => input += d);
process.stdin.on('end', () => {
  const MK = {};
  const make = (type, P, code) => { const k = type + JSON.stringify(P) + code; if (!(k in MK)) { try { MK[k] = R.generate(type, P, 'same', code); } catch (e) { MK[k] = null; } } return MK[k]; };
  const big = (type, P) => Math.max(...['v1', 'v2', 'v3'].map(c => { const p = make(type, P, c); return p ? LD.measure(p).max : 0; }));
  const deep = (type, P) => Math.max(...['v1', 'v2', 'v3'].map(c => { const p = make(type, P, c); return p ? LD.measure(p).dp : 0; }));
  const IN = JSON.parse(input), POOL = IN.pool, PC = {};
  // the lessons' own problems of the same skill (30 Dec 2026, "Easier and Harder stay in the lesson"): for the levels below, this
  // grade's and the grades before (the nearest first); for the levels above, this grade's and the ones after
  const pool = (it, up) => { const k = kin(it) + it.grade + up; if (!PC[k]) { const g = gi(it.grade);
      PC[k] = POOL.map(([type, params, grade, n]) => ({ type, params, grade, n, near: SK.near(kin(it), type), kind: up ? 'enr' : 'pre', std: '', label: (up ? 'Enrichment' : 'Prerequisite') + ': {label} (' + LD.GNAME[grade] + ')' }))
        .filter(c => c.near >= 2 && (up ? gi(c.grade) >= g && gi(c.grade) <= g + 2 : gi(c.grade) <= g && gi(c.grade) >= g - 2) && !/^(wp_|ms_plot)/.test(c.type))
        .sort((a, b) => b.near - a.near || Math.abs(gi(a.grade) - g) - Math.abs(gi(b.grade) - g) || b.n - a.n);
      const per = {}; PC[k] = PC[k].filter(c => (per[c.type + c.grade] = (per[c.type + c.grade] || 0) + 1) <= 6).slice(0, 120); }
    return PC[k]; };
  const CALC = { add: 1, mul: 1, frac: 1, dec: 1 };
  // how close a level is to the lesson problem's skill (skills.js near), with the lesson's operation when the level's type has it
  const DIM = { length: /\b(mm|cm|k?m|\w*meters?|inch(es)?|foot|feet|yards?|miles?|long|wide|length|tall)\b/, mass: /\b(k?g|\w*grams?|ounces?|pounds?|lb|oz|mass|heav\w*|weigh\w*)\b/, capacity: /\b(mL|L|\w*liters?|pints?|quarts?|gallons?|cups?|capacity)\b/, time: /\b(seconds?|minutes?|hours?|days?|weeks?|months?|years?)\b|o'clock/ };
  const words = p => [p.story, p.prompt, p.frame, p.choices && (p.choices.items || []).join(' '), p.choices && (p.choices.rows || []).map(x => x.text).join(' ')].join(' ');
  // counting ten ones as 1 ten, or the next number in 10s, is place value (the type also has sums)
  const kin = it => it.type === 'addsub_fill' && !it.ops ? 'pv_units' : it.type;
  const close = (it, cs) => cs.map(c => { let near = c.near != null ? c.near : SK.near(kin(it), c.type), params = c.params; const ops = it.ops;
      if (it.dims.length && ['units', 'length', 'mass', 'capacity', 'time'].includes(SK.of(it.type)[0])) { const ps = ['v1', 'v2', 'v3'].map(k => make(c.type, params, k)).filter(Boolean); if (ps.some(p => { const w = words(p), d = Object.keys(DIM).filter(k => DIM[k].test(w)); return d.length && !d.some(k => it.dims.includes(k)); })) near = 0; }
      if (ops && CALC[SK.of(c.type)[0]] && !/^wp_/.test(c.type)) { const ps = ['v1', 'v2', 'v3'].map(k => make(c.type, params, k)).filter(Boolean), off = p => R.opsOf(p).some(o => o && ![...ops].some(x => o.includes(x)));
        if (ps.some(off)) { const Q = Object.assign({}, params, { fit: ops }); if (['v1', 'v2', 'v3'].every(k => make(c.type, Q, k))) params = Q; else near = Math.min(near, 1); } }
      // a story has no signs, its steps say what to do: "2/3 of 45 palms" is no level of a problem that subtracts
      if (ops && !ops.includes('<') && /^(multdiv|fractions)_(\w*story2?)$/.test(c.type)) { const ps = ['v1', 'v2', 'v3'].map(k => make(c.type, params, k)).filter(Boolean); if (ps.some(p => { const t = JSON.stringify([p.steps, p.key]); const o = [...'+\u2212×÷'].filter(x => t.includes(x)); return o.length && !o.some(x => ops.includes(x)); })) near = Math.min(near, 1); }
      // a claim that only compares or names fractions is no level of a problem that adds, subtracts, multiplies or divides
      if (ops && !ops.includes('<') && /^fractions_(claim|tfrows)$/.test(c.type)) { const ps = ['v1', 'v2', 'v3'].map(k => make(c.type, params, k)).filter(Boolean); if (ps.some(p => R.opsOf(p).every(o => !/[+\u2212×÷]/.test(o)))) near = Math.min(near, 1); }
      return Object.assign({}, c, { params, near }); });
  const out = IN.items.map(it => {
    try {
      it.ops = it.params.fit || it.ops || '';
      // the core levels, cut above the lesson's own where they climb more than one grade past the lesson (audit, 22 Dec: a
      // Kindergarten "order 3 numbers" climbed to 10,000,000); the lesson's own level and all below it always stay
      it.next = (it.next || []).filter(c => R.TYPES[c.type].grades.includes(c.grade));
      const C = Object.assign({}, LD.core(it.type, it.params)), at = C.tiers[C.at], top = Math.min(6, gi(it.grade) + 1);
      C.tiers = C.tiers.filter((t, i) => i <= C.at || ['v1', 'v2', 'v3'].every(k => { const p = make(it.type, Object.assign({}, it.params, { tier: t }), k); return !p || gi(LD.gradeFor(p)) <= top; }) || gi(it.grade) >= 5);
      const tp = t => Object.assign({}, it.params, { tier: t });
      // the lesson's own size: the biggest of its level's 3 versions (a lesson past the grade's range keeps its size)
      const same = ['v1', 'v2', 'v3'].map(k => make(it.type, tp(at), k)).filter(Boolean)
        .reduce((a, b) => { const x = LD.measure(a), y = LD.measure(b); return y.max > x.max || (y.max === x.max && y.dp > x.dp) ? b : a; });
      // the grade each core level's numbers belong to: the lesson's grade while in its range, else the next grade up
      const g = C.tiers.map(t => { const ps = ['v1', 'v2', 'v3'].map(k => make(it.type, tp(t), k)).filter(Boolean);
        const out = ps.filter(p => !LD.within(p, it.grade, same)); if (!out.length) return it.grade;
        const f = out.map(p => LD.gradeFor(p)).sort((a, b) => gi(b) - gi(a))[0]; return gi(f) > gi(it.grade) ? f : ORDER[Math.min(7, gi(it.grade) + 1)]; });
      // the lesson's own level and the levels below it are the lesson's grade, never "Enrichment" on Same
      for (let i = 0; i <= C.at; i++) g[i] = it.grade;
      const floorMax = big(it.type, tp(C.tiers[0])), topMax = Math.max(...(R.TYPES[it.type].ladderOrder ? C.tiers : C.tiers.slice(-1)).map(t => big(it.type, tp(t))));
      // a level is the same level as another when it makes the same problem (or is the same type, model and kind)
      const sigs = new Set(C.tiers.map(t => { const p = make(it.type, tp(t), 'v1'); return p ? R.signature(p) : ''; }));
      const pick = (cands, max, test) => { const got = [];
        for (const c of cands) { if (got.length >= max) break;
          const P = Object.assign({}, c.params), p = make(c.type, P, 'v1');
          if (!p || !make(c.type, P, 'v2') || sigs.has(R.signature(p))) continue;
          if (c.type === it.type && LD.modelOf(p) === C.model && (c.params.op || null) === (it.params.op || null) && (c.params.unit || null) === (it.params.unit || null)) continue;
          if (got.some(x => x.type === c.type && JSON.stringify(x.params) === JSON.stringify(Object.assign({}, c.params, { tier: p.tier })))) continue;
          if (test && !test(c, p, P)) continue;
          // in its own grade's number range (or no bigger than this lesson's problem): never an 824 labelled Grade 1
          if (c.grade !== 'G6' && !['v1', 'v2', 'v3'].every(k => { const q = make(c.type, P, k); return !q || LD.within(q, c.grade, same); })) continue;
          const lab = c.label.replace('{label}', (R.TYPES[c.type].label || c.type).replace(/:.*$/, ''));
          got.push(Object.assign({}, c, { params: Object.assign({}, c.params, { tier: p.tier }), label: lab }));
          sigs.add(R.signature(p)); }
        return got; };
      // Prerequisite: an earlier or the same grade, no bigger than the type's easiest level (counting before adding ...)
      const MR = { measure_convert: 0, measure_compare: 1, measure_join: 1, measure_split: 2 };
      const unitsOk = (c, up) => !(c.type in MR) || !(it.type in MR) || (up ? MR[c.type] >= MR[it.type] : MR[c.type] <= MR[it.type]);
      // and no more decimal places (audit, 22 Dec: "8.5 × 10" came before whole-number place value)
      const floorDp = deep(it.type, tp(C.tiers[0]));
      const easy = (c, p, P) => unitsOk(c, false) && gi(c.grade) <= gi(it.grade) && big(c.type, P) <= Math.max(floorMax, 10) && deep(c.type, P) <= floorDp;
      // the same skill first: this lesson's own Check and the lessons before it, then any lesson's; a skill that comes just
      // before it only when there is no more; another topic never
      const PRE = close(it, it.pre.concat(it.fallback)), PP = close(it, pool(it, false)), at3 = (cs, n) => cs.filter(c => c.near === n);
      const pre = [];
      for (const [cs, t] of [[at3(PRE, 3), easy], [at3(PP, 3), easy], [at3(PRE, 2), easy], [at3(PP, 2), easy], [at3(PRE, 1), easy], [at3(PRE, 1), null]]) if (pre.length < 2) pre.push(...pick(cs, 2 - pre.length, t));
      // Enrichment, above the core levels (bigger numbers or more steps in the same model), in Tim's order (6 Dec):
      // reasoning with the same model at the top level's size (explain, missing number, true or false); the next lessons
      // only where truly harder; then Grade 6 CCSS (always 2 levels for Grade 5, else to fill 2)
      const enr = [];
      // one skill with units: change one unit (measure_convert), then compare or join two units, then split into two. A level
      // below never asks for more of them, a level above never for fewer (22 Dec audit: "3 hours and 50 minutes = [] minutes"
      // was the Prerequisite of "3 hours = [] minutes")
      const rfit = it.reason && R.TYPES[it.reason] && Object.assign(close(it, [{ type: it.reason, params: Object.assign({ grade: it.grade }, it.reasonParams || {}) }])[0]);
      if (rfit && it.ops && CALC[SK.of(it.reason)[0]]) rfit.params = Object.assign({}, rfit.params, { fit: it.ops });
      if (rfit && (rfit.near === 3 || rfit.near === 2 && it.ops)) {
        const base = rfit.params, rl = R.tiers(it.reason, base); let best = null;
        for (let t = rl.length - 1; t >= 0; t--) {
          const P = Object.assign({}, base, { tier: t }), p = make(it.reason, P, 'v1');
          if (!p || !make(it.reason, P, 'v2')) continue;
          const sameModel = LD.modelOf(p).split('+')[0] === C.model.split('+')[0], gap = Math.abs(Math.log10((big(it.reason, P) + 1) / (topMax + 1)));
          const score = (sameModel ? 0 : 10) + gap;
          if (!best || score < best.s - 1e-9) best = { s: score, t };
        }
        if (best) enr.push(...pick([{ type: it.reason, params: Object.assign({}, base, { tier: best.t }), kind: 'enr', label: it.reasonLabel, grade: it.grade, std: '' }], 1));
      }
      // a next lesson's problem only when it is truly harder (Tim, 6 Dec: never "219 − 8" after "857 − 9"): not this
      // problem's own type (its bigger numbers are the core levels above), a grade the same or later, numbers at least as
      // big as the top core level's, and never fewer steps: after a reasoning problem (true or false, find the mistake)
      // only reasoning; after a missing number, a missing number or reasoning
      const rank = t => /^(check|checkall|tiny|tf)_/.test(t) ? 2 : /_(missing|balance)$/.test(t) ? 1 : 0;
      const harder = (c, p, P) => unitsOk(c, true) && c.type !== it.type && gi(c.grade) >= gi(it.grade) && rank(c.type) >= rank(it.type) && big(c.type, P) >= topMax;
      const ENR = close(it, it.enr.concat(it.next)), PE = close(it, pool(it, true)), G6 = close(it, it.g6);
      const own0 = LD.measure(same).max, onward0 = (c, p, P) => unitsOk(c, true) && c.type !== it.type && gi(c.grade) >= gi(it.grade) && rank(c.type) >= rank(it.type) && big(c.type, P) >= own0;
      for (const [cs, t] of [[at3(ENR, 3), harder], [at3(PE, 3), harder], [at3(PE, 3), onward0], [at3(G6, 3), null], [at3(ENR, 2), harder], [at3(PE, 2), harder], [at3(ENR, 2), onward0], [at3(PE, 2), onward0], [at3(ENR.concat(PE), 3), c => unitsOk(c, true) && c.type !== it.type && gi(c.grade) >= gi(it.grade)]]) if (enr.length < 2) enr.push(...pick(cs, 2 - enr.length, t));
      it.enr = at3(ENR, 1); it.next = []; it.g6 = G6.filter(c => c.near >= 2);   // no Harder button is better than another topic
      // Grade 6 is for Grades 4 and 5 (audit, 22 Dec: PK "1 more" ended at "Find 10²"). PK to Grade 3: the next lessons past
      // this lesson's own size, then the next grades' levels in the same strand; Grade 6 only when nothing else can be made
      if (gi(it.grade) <= gi('G3')) {
        const own = LD.measure(same).max, onward = (c, p, P) => unitsOk(c, true) && c.type !== it.type && gi(c.grade) >= gi(it.grade) && rank(c.type) >= rank(it.type) && big(c.type, P) >= own;
        if (enr.length < 2) enr.push(...pick(it.enr, 2 - enr.length, onward));
        if (enr.length < 2) enr.push(...pick(it.next, 2 - enr.length, onward));
        if (enr.length < 2) enr.push(...pick(it.next, 2 - enr.length, (c) => unitsOk(c, true) && c.type !== it.type));
      } else {
        // Grade 4: a later level of the same skill (NEXT_TYPE) before a Grade 6 one
        if (it.grade === 'G4' && enr.length < 2) enr.push(...pick(it.next, 2 - enr.length, (c, p, P) => gi(c.grade) >= gi(it.grade) && rank(c.type) >= rank(it.type) && big(c.type, P) >= Math.min(topMax, 10) && unitsOk(c, true)));
        enr.push(...pick(it.g6, Math.max(0, 2 - enr.length)));
      }
      if (enr.length < 2) enr.push(...pick(it.g6, 2 - enr.length));
      // easiest first: the lower grade, then the smaller numbers (Prerequisite levels climb to the lesson, Enrichment on from it)
      const ease = (x, y) => (gi(x.grade) - gi(y.grade)) || (big(x.type, x.params) - big(y.type, y.params));
      const L = { c: C.tiers, a: C.at, p: pre.sort((x, y) => (x.near - y.near) || ease(x, y)), e: enr.map((x, i) => [x, i]).sort((x, y) => ((y[0].near || 3) - (x[0].near || 3)) || (gi(x[0].grade) - gi(y[0].grade)) || (x[1] - y[1])).map(x => x[0]) };   // the closest skill next to the lesson's own level
      if (g.some(x => x !== it.grade)) L.g = g;
      return L;
    } catch (e) { return String(e.message || e).slice(0, 120); }
  });
  process.stdout.write(JSON.stringify(out));
});
"""

GNAME = {"PK": "PK4", "K": "Kindergarten", "G1": "Grade 1", "G2": "Grade 2", "G3": "Grade 3", "G4": "Grade 4", "G5": "Grade 5"}
PART_ORDER = {"ido": 0, "wedo": 1, "youdo": 2, "exit": 3}
CPV_REASON = {"tensones": "tiny_tensones", "moreless": "tiny_moreless", "compare": "tiny_compare", "partition": "tiny_partition",
              "round": "tiny_round", "count": "tiny_count", "numberline": "tiny_numberline"}
G6 = {  # Grade 6 CCSS levels: (type, tier, label)
    "cpv": [("g6_exponent", 0, "6.EE.A.1 Powers of 10"), ("g6_decimal", 0, "6.NS.B.3 Add decimals")],
    "addsub": [("g6_decimal", 0, "6.NS.B.3 Add decimals"), ("g6_decimal", 1, "6.NS.B.3 Subtract decimals"), ("g6_equation", 0, "6.EE.B.7 Solve x + a = b")],
    "multdiv": [("g6_longdiv", 1, "6.NS.B.2 Long division"), ("g6_gcf", 0, "6.NS.B.4 Greatest common factor"), ("g6_exponent", 1, "6.EE.A.1 Exponents")],
    "fractions": [("g6_fracdiv", 1, "6.NS.A.1 Divide fractions by fractions"), ("g6_percent", 0, "6.RP.A.3c Percent of a number"), ("g6_ratio", 0, "6.RP.A.3a Equivalent ratios")],
    "measure": [("g6_ratio", 0, "6.RP.A.3a Equivalent ratios"), ("g6_decimal", 2, "6.NS.B.3 Multiply decimals")],
    "geo": [("g6_triangle", 0, "6.G.A.1 Area of a triangle"), ("g6_triangle", 1, "6.G.A.1 Area of a triangle")],
    "stats": [("g6_mean", 0, "6.SP.B.5c The mean of a data set"), ("g6_mean", 1, "6.SP.B.5c The mean of a data set")],
}
G6_TYPE = {
    "multdiv_area": [("g6_triangle", 0, "6.G.A.1 Area of a triangle"), ("g6_triangle", 1, "6.G.A.1 Area of a triangle")],
    "multdiv_array": [("g6_triangle", 0, "6.G.A.1 Area of a triangle"), ("g6_exponent", 1, "6.EE.A.1 Exponents")],
    "addsub_three": [("g6_mean", 0, "6.SP.B.5c The mean of a data set"), ("g6_mean", 1, "6.SP.B.5c The mean of a data set")],
    "multdiv_factors": [("g6_gcf", 0, "6.NS.B.4 Greatest common factor"), ("g6_gcf", 2, "6.NS.B.4 Least common multiple")],
    "multdiv_primefactors": [("g6_gcf", 1, "6.NS.B.4 Greatest common factor"), ("g6_gcf", 2, "6.NS.B.4 Least common multiple")],
    "multdiv_divide": [("g6_longdiv", 1, "6.NS.B.2 Long division"), ("g6_longdiv", 2, "6.NS.B.2 Long division")],
    "multdiv_remainder": [("g6_longdiv", 1, "6.NS.B.2 Long division"), ("g6_longdiv", 2, "6.NS.B.2 Long division")],
    "times10": [("g6_exponent", 0, "6.EE.A.1 Powers of 10"), ("g6_decimal", 2, "6.NS.B.3 Multiply decimals")],
    "fractions_dec_shift": [("g6_exponent", 0, "6.EE.A.1 Powers of 10"), ("g6_decimal", 2, "6.NS.B.3 Multiply decimals")],
    "fractions_of_amount": [("g6_percent", 0, "6.RP.A.3c Percent of a number"), ("g6_percent", 2, "6.RP.A.3c Find the whole")],
    "multdiv_missing": [("g6_equation", 1, "6.EE.B.7 Solve ax = b"), ("g6_equation", 2, "6.EE.B.7 Solve x ÷ a = b")],
    "addsub_missing": [("g6_equation", 0, "6.EE.B.7 Solve x + a = b"), ("g6_decimal", 1, "6.NS.B.3 Subtract decimals")],
    "addsub_balance": [("g6_equation", 0, "6.EE.B.7 Solve x + a = b"), ("g6_expression", 0, "6.EE.A.2c Evaluate an expression")],
    "multdiv_three": [("g6_exponent", 1, "6.EE.A.1 Exponents"), ("g6_expression", 1, "6.EE.A.2c Evaluate an expression")],
    "multdiv_compare": [("g6_expression", 0, "6.EE.A.2c Evaluate an expression"), ("g6_expression", 1, "6.EE.A.2c Evaluate an expression")],
}
NEXT_TYPE = {  # a later level of the same skill, when the chain has no Enrichment (Kindergarten to Grade 4): (type, grade) of a lesson's level
    "ml_now": [("ml_missing", "K"), ("addsub_moreless", "G1"), ("moreless", "G2")],
    "ml_missing": [("addsub_missing", "G1"), ("addsub_missing", "G2")],
    "rj_thermo": [("rj_scale", "G3"), ("rj_jug", "G3")],
    "rj_ruler": [("measure_compare", "G2"), ("rj_scale", "G3"), ("rj_jug", "G3")],
    "rj_jug": [("measure_convert", "G4")],
    "chart_tally": [("chart_pict", "G2"), ("chart_bar", "G2"), ("chart_pict", "G3"), ("chart_bar", "G3")],
    "chart_pict": [("chart_bar", "G2"), ("chart_bar", "G3"), ("chart_pict", "G3")],
    "chart_bar": [("chart_pict", "G3"), ("chart_bar", "G5"), ("stats_mean", "G5")],
    "measure_convert": [("measure_compare", "G2"), ("measure_compare", "G3"), ("measure_join", "G2"), ("measure_join", "G3"), ("measure_split", "G2"), ("measure_split", "G3"),
                        ("measure_split", "G4")],
    "measure_join": [("measure_split", "G2"), ("measure_split", "G3"), ("measure_compare", "G3")],
    "measure_money": [("measure_compare", "G3"), ("fractions_dec_addsub", "G4")],
    "measure_time24": [("tt_read", "G4"), ("tt_line", "G4")],
    "tt_line": [("tt_long", "G4"), ("tt_read", "G4")],
    "tt_long": [("tt_line", "G4")],
    "tt_read": [("tt_long", "G4"), ("tt_line", "G4")],
}
PREV = {  # reading the tool comes before changing its units: unit -> (type, grade)
    "cm": ("rj_ruler", "G2"), "m": ("rj_ruler", "G2"), "mm": ("rj_ruler", "G2"), "inch": ("rj_ruler", "G2"), "ft": ("rj_ruler", "G2"),
    "h": ("clock_read", "G2"), "min": ("clock_read", "G2"), "g": ("rj_scale", "G3"), "kg": ("rj_scale", "G3"),
    "L": ("rj_jug", "G3"), "mL": ("rj_jug", "G3"),
}


def units(P):
    """the units of a units problem: pair ["m", "cm"] or pairs [["m", "cm"]]"""
    return {u for p in [P.get("pair") or []] + list(P.get("pairs") or []) for u in p}


# Kindergarten to Grade 3 multiplication and division: the next two grades' work fills the Enrichment levels before any
# Grade 6 level (audit, Dec 22: a Grade 2 "Double 6" went to 3,618 ÷ 18)
UP_MULTDIV = {
    "G2": [("multdiv_fact", {"grade": "G3", "op": "÷", "table": 4, "tier": 2}, "Times-table facts (Grade 3)"), ("multdiv_missing", {"grade": "G3", "table": 3, "tier": 2}, "Missing number (Grade 3)"),
           ("multdiv_remainder", {"grade": "G3", "tier": 0}, "Division with remainders (Grade 3)"), ("multdiv_area", {"grade": "G3", "tier": 0}, "Area model (Grade 3)")],
    "G3": [("multdiv_remainder", {"grade": "G4", "tier": 2}, "Division with remainders (Grade 4)"), ("multdiv_column", {"grade": "G4", "tier": 2}, "Column multiplication (Grade 4)"),
           ("multdiv_divide", {"grade": "G4", "tier": 2}, "Short division (Grade 4)")],
}
UP_MULTDIV.update({"PK": UP_MULTDIV["G2"], "K": UP_MULTDIV["G2"], "G1": UP_MULTDIV["G2"]})
FALLBACK = {  # when the chain has no Prerequisite that can be made: (type, params, label)
    "cpv": [("count", {"grade": "K", "tier": 2}, "Count objects to 10"), ("sequence", {"grade": "PK", "step": 1, "tier": 0}, "Say the next number"),
            ("compare", {"grade": "PK", "tier": 0}, "Which group has more?")],
    "addsub": [("addsub_objects", {"grade": "K", "tier": 0}, "Add with objects"), ("count", {"grade": "K", "tier": 2}, "Count objects to 10")],
    "multdiv": [("multdiv_groups", {"grade": "G2", "tier": 0}, "Equal groups"), ("sequence", {"grade": "G1", "step": 2, "tier": 0}, "Count in 2s"),
                ("count", {"grade": "K", "tier": 2}, "Count objects to 10")],
    "fractions": [("fractions_parts", {"grade": "G1", "tier": 0}, "Equal parts"), ("multdiv_share", {"grade": "G2", "tier": 0}, "Share equally")],
    "measure": [("count", {"grade": "K", "tier": 2}, "Count objects to 10"), ("compare", {"grade": "PK", "tier": 0}, "Which group has more?")],
    "stats": [("addsub_three", {"grade": "G1", "tier": 0}, "Add three numbers"), ("multdiv_share", {"grade": "G2", "tier": 0}, "Share equally")],
    "geo": [("geo_pick", {"grade": "PK", "t": "circle", "tier": 0}, "Find the circle"), ("geo_pick", {"grade": "PK", "t": "triangle", "tier": 0}, "Find the triangle"),
            ("geo_sides", {"grade": "K", "tier": 0}, "Count the sides")],
}

NEXT = {  # PK to Grade 3, when the chain has no harder lesson: the same strand in the next grades (type, params, label); one of each type
    "cpv": [("compare", {}, "Compare numbers"), ("moreless", {"delta": 1, "dir": "more"}, "1 more"), ("order", {"dir": "up"}, "Order numbers"),
            ("moreless", {"delta": 10, "dir": "more"}, "10 more"), ("digitvalue", {}, "The value of a digit"), ("tiny_compare", {}, "Find the mistake: compare"),
            ("tiny_partition", {}, "Find the mistake: break apart")],
    "addsub": [("addsub_missing", {}, "Find the missing number"), ("addsub_three", {}, "Add three numbers"), ("check_addsub", {}, "Is it right?"), ("addsub_balance", {}, "Make both sides equal")],
    "multdiv": [("multdiv_missing", {}, "Find the missing number"), ("check_multdiv", {}, "Is it right?"), ("multdiv_three", {}, "Multiply three numbers"), ("multdiv_remainder", {}, "Divide with a remainder")],
    "fractions": [("fractions_compare", {}, "Compare fractions"), ("check_fraction", {}, "Is it right?"), ("fractions_of_amount", {}, "A fraction of an amount"), ("fractions_order", {}, "Order fractions"), ("check_decimal", {}, "Is it right?")],
    "measure": [("compare", {}, "Compare numbers"), ("order", {"dir": "up"}, "Order numbers"), ("addsub_missing", {}, "Find the missing number"), ("check_addsub", {}, "Is it right?")],
    "stats": [("addsub_missing", {}, "Find the missing number"), ("addsub_three", {}, "Add three numbers"), ("check_addsub", {}, "Is it right?"), ("order", {"dir": "up"}, "Order numbers")],
    "geo": [("geo_sides", {}, "Count the sides"), ("geo_name", {}, "Name the shape"), ("geo_solidcount", {}, "Faces, edges and vertices"), ("geo_pick", {"t": "right angle"}, "Find the right angle"),
            ("geo_measure", {}, "Measure angles"), ("geo_angle", {"k": "line"}, "Find the missing angle"), ("geo_coord", {}, "Coordinates")],
}


def next_levels(fam, g):
    """NEXT's levels for the grades after g (PK: Kindergarten and Grade 1), the nearest grade first; [] from Grade 4 up"""
    if g not in ("PK", "K", "G1", "G2", "G3"):
        return []
    o = list(GNAME)
    return [dict(type=t, params=dict(p, grade=h), kind="enr", grade=h, label="Enrichment: " + c + " (" + GNAME[h] + ")", std="")
            for f in ([fam] if fam == "cpv" else [fam, "cpv"]) for h in o[o.index(g) + 1:o.index(g) + 3] for t, p, c in NEXT[f]]


def family(t):
    if t.startswith("geo_"):
        return "geo"
    if t.startswith(("ms_", "measure_", "rj_", "tt_", "clock_", "time_", "money_")):
        return "measure"
    if t.startswith(("stats_", "chart_", "data_")):
        return "stats"
    if t.startswith("addsub_") or t in ("check_addsub", "checkall_addsub"):
        return "addsub"
    if t.startswith("multdiv_") or t in ("check_multdiv", "checkall_multdiv"):
        return "multdiv"
    if t.startswith("fractions_") or t.startswith("check_") or t.startswith("checkall_"):
        return "fractions"
    return "cpv"


def reason_for(t, P):
    """the reasoning type with the same model ("Is Saad right?", a named claim, for CPV, "Is it right?" for the strands)"""
    if t in CPV_REASON:
        # the find-the-mistake problem keeps this problem's own settings (more or less by how much, round to which place ...)
        return CPV_REASON[t], {k: v for k, v in P.items() if k not in ("tier", "grade", "story", "avoid")}, "Enrichment: reasoning, find the mistake"
    f = family(t)
    if t.startswith("check") or t.startswith("tiny_") or t.startswith("tf_"):
        return None, {}, ""
    if f == "addsub":
        return "check_addsub", {k: P[k] for k in ("op",) if k in P}, "Enrichment: reasoning, is it right?"
    if f == "multdiv":
        return "check_multdiv", {}, "Enrichment: reasoning, is it right?"
    if f == "fractions":
        return ("check_decimal" if t.startswith("fractions_dec") else "check_fraction"), {}, "Enrichment: reasoning, is it right?"
    return None, {}, ""


def ladders(data, grades):
    """data: lesson -> [[part, n, type, params, hide]]; grades: lesson -> grade. Returns (ladder per entry, specs)"""
    pw = json.loads((ROOT / "lessons/intervention/pathways.json").read_text())
    step, lstep = {}, {}
    for st_ in pw["strands"]:
        for rung in st_["rungs"]:
            for x in rung["steps"]:
                step[x["step"]] = dict(x, grade=rung["grade"])
                for l in x["lessons"]:
                    lstep[l] = x["step"]
    fwd = defaultdict(list)
    for k, x in step.items():
        for r in x.get("requires", []):
            fwd[r].append(k)
        for nf in x.get("needed_for", []):
            fwd[k].append(nf["step"])
    anchors = {}
    for l, ms in data.items():
        lst = sorted([m for m in ms if m[0] in PART_ORDER and not m[2].startswith("wp_")], key=lambda m: (PART_ORDER[m[0]], m[1]))
        anchors[l] = lst

    def from_step(k, kind):
        x = step.get(k)
        if not x:
            return []
        out = []
        for l in x["lessons"]:
            for m in anchors.get(l, []):
                out.append(dict(type=m[2], params=dict(m[3]), kind=kind, grade=x["grade"],
                                label=("Prerequisite: " if kind == "pre" else "Enrichment: ") + x["title"] + " (" + GNAME[x["grade"]] + ")", std=""))
        return out

    def walk(start, nxt, kind, depth=4):
        seen, frontier, out = {start}, [start], []
        for _ in range(depth):
            new = []
            for k in frontier:
                for n2 in nxt(k):
                    if n2 not in seen:
                        seen.add(n2); new.append(n2); out += from_step(n2, kind)
            frontier = new
        return out

    # a review day teaches no new skill: it never decides another problem's levels, and its own follow the old lesson
    days = {k[0] for k in REVIEW_OF}
    taught = {l: ms for l, ms in data.items() if l not in days}
    cnt = Counter()
    for l, ms in taught.items():
        for m in ms:
            if m[0] not in ("warm", "prereq"):
                cnt[(m[3].get("grade"), m[2], l)] += 1
    home, wps = {}, {}
    later = defaultdict(list)  # (type, grade) -> the lessons' own levels, the ones used most first (NEXT_TYPE)
    seenp = Counter((m[2], m[3].get("grade") or grades.get(l), json.dumps(m[3], sort_keys=True)) for l, ms in taught.items() for m in ms)
    for (a, b, q), _c in sorted(seenp.items(), key=lambda kv: (-kv[1], kv[0])):
        later[(a, b)].append(json.loads(q))
    for (g, t, l), c in sorted(cnt.items(), key=lambda kv: -kv[1]):
        home.setdefault((g, t), l)
    req = []
    for l, ms in data.items():
        for m in ms:
            part, n, t, P = m[0], m[1], m[2], m[3]
            g = P.get("grade") or grades.get(l)
            if t.startswith("wp_"):
                wps[len(req) + len(wps)] = wp_ladder(t, P, g)
                continue
            own = [dict(type=x[2], params=dict(x[3]), kind="pre", grade=g, std="",
                        label="Prerequisite: {label} (this lesson's Check)") for x in ms if x[0] == "prereq" and not (x[0] == part and x[1] == n)]
            # a warm-up or Check problem reviews an earlier skill: its ladder follows the lesson that teaches that skill
            # (the lesson of that grade with the most problems of its type), not this lesson
            st = lstep.get(REVIEW_OF.get((l, part, n)) or l)
            if part in ("warm", "prereq"):
                h = home.get((g, t))
                st = lstep.get(h, st) if h else (None if part == "warm" else st)
                if part == "warm":
                    own = []
            chain = walk(st, lambda k: step.get(k, {}).get("requires", []), "pre") if st else []
            fam = family(t)
            fb = [dict(type=a, params=dict(b), kind="pre", grade=b["grade"], label="Prerequisite: " + c, std="") for a, b, c in FALLBACK[fam]]
            ahead = walk(st, lambda k: fwd.get(k, []), "enr") if st else []
            g6 = [dict(type=a, params={"grade": "G5", "tier": b}, kind="enr", grade="G6", label="Enrichment: Grade 6, " + c, std=c.split(" ")[0])
                  for a, b, c in G6_TYPE.get(t, []) + G6[fam] + [x for f in G6 if f != fam for x in G6[f]]]
            nxt = [dict(type=a, params=dict(q), kind="enr", grade=b, std="", label="Enrichment: {label} (" + GNAME[b] + ")")
                   for a, b in NEXT_TYPE.get(t, []) if g != "G5"
                   for q in [q for q in later[(a, b)] if not units(P) or units(P) & units(q)][:4]]
            prev = [dict(type=a, params=dict(q), kind="pre", grade=b, std="", label="Prerequisite: {label} (" + GNAME[b] + ")")
                    for a, b in sorted({PREV[u] for u in units(P) if u in PREV}) for q in later[(a, b)][:3]]
            if fam == "multdiv" and g in UP_MULTDIV:  # the next grades' own levels first
                nxt = [dict(type=a, params=dict(b), kind="enr", grade=b["grade"], label="Enrichment: " + c, std="") for a, b, c in UP_MULTDIV[g]] + nxt
            rt, rp, rl = reason_for(t, P)
            req.append(dict(type=t, params=P, grade=g, ops=OPS.get((l, part, n), ("",))[0], dims=OPS.get((l, part, n), ("", []))[1], pre=own + prev + chain, fallback=fb, enr=ahead, next=nxt + next_levels(fam, g), g6=g6, reason=rt, reasonParams=rp, reasonLabel=rl))
    def part(L):  # in parts: all problems in one text is more than node can hold (512 MB)
        return json.loads(subprocess.run(["node", "-e", LADDER_JS, str(REGEN)], input=json.dumps(dict(items=L, pool=pool)), capture_output=True, text=True, check=True).stdout)
    pool = [[t, {k: v for k, v in json.loads(q).items() if k != "fit"}, g, c] for (t, g, q), c in sorted(seenp.items(), key=lambda kv: (-kv[1], kv[0])) if not t.startswith("wp_") and g and "edge" not in q]
    with ThreadPoolExecutor(3) as ex:
        lads = [x for r in ex.map(part, [req[i:i + 1500] for i in range(0, len(req), 1500)]) for x in r]
    for i in sorted(wps):
        lads.insert(i, wps[i])
    specs, sid, out = [], {}, []
    for L in lads:
        if isinstance(L, str):
            out.append(L)
            continue
        def ref(c):
            row = [c["type"], c["params"], c["kind"], c["label"], c["grade"], c.get("std", "")]
            k = json.dumps(row, sort_keys=True)
            if k not in sid:
                sid[k] = len(specs); specs.append(row)
            return sid[k]
        out.append({"p": [ref(c) for c in L["p"]], "c": L["c"], "a": L["a"], **({"g": L["g"]} if "g" in L else {}), "e": [ref(c) for c in L["e"]]})
    return out, specs


WP_ORDER = ["K", "G1", "G2", "G3", "G4", "G5"]


def wp_ladder(t, P, g):
    """a word-problem bank match's ladder (the same shape as the node ladders): its own grade's bands 0, 1, 2 in the middle
    (at = its tag's band); 2 Prerequisite levels from the same schema a grade below (hard, then medium; Equal groups below
    Times as many in Grade 4, Put together below Compare in Grade 1); 2 Enrichment levels from the same schema a grade
    above (easy, then medium; none above Grade 5). Every grade of every schema has bands 0, 1 and 2 (types/wp_solve.js)."""
    style = json.loads((REGEN / "banks" / "wp_style.json").read_text(encoding="utf-8"))["schemas"]
    i, u = WP_ORDER.index(g), P.get("unknown")
    word = ["easy", "medium", "hard"]
    lvl = lambda x, gr, b, kind: dict(type=x, params=dict({"grade": gr, "tier": b}, **({"unknown": u} if x == t and u else {})),
                                      kind=kind, grade=gr, std="", label=("Prerequisite: " if kind == "pre" else "Enrichment: ")
                                      + style[x]["schema"] + " word problem, " + word[b] + " (" + GNAME[gr] + ")")
    pre, enr = [], []
    if i > 0:
        gb = WP_ORDER[i - 1]
        x = t if gb in style[t]["grades"] else {"wp_timesmany": "wp_equalgroups", "wp_compare": "wp_puttogether"}.get(t)
        if x and gb in style[x]["grades"]:
            pre = [lvl(x, gb, b, "pre") for b in (1, 2)]
    if i + 1 < len(WP_ORDER) and WP_ORDER[i + 1] in style[t]["grades"]:
        enr = [lvl(t, WP_ORDER[i + 1], b, "enr") for b in (0, 1)]
    # no grade below or above with this schema (K; Equal groups starts in Grade 2; nothing above Grade 5): the schema's own
    # EDGE TIERS, still word problems with the same Read, Circle, Draw, Write, Solve routine (Tim, 11 Dec: "This does not seem
    # to be a word problem so should not be on the Harder"). wp_style.json edges: K within 3, then within 5; Grade 2 Equal
    # groups with pictures (Grade 1 style), then small groups; above Grade 5: Grade 6 numbers, then Grade 6 decimals.
    edges = json.loads((REGEN / "banks" / "wp_style.json").read_text(encoding="utf-8"))["edges"]
    def edge(e, kind):
        E = edges[e]
        lg = E["ladderGrade"]
        return dict(type=t, params={"grade": E["grade"], "edge": e, "tier": 0}, kind=kind, grade=lg, std=E.get("std", ""),
                    label=("Prerequisite: " if kind == "pre" else "Enrichment: ") + style[t]["schema"] + " word problem, " + E["words"]
                    + ("" if lg == "G6" else " (" + GNAME[lg] + ")"))
    if len(pre) < 2 and (t, g) in WP_BELOW:
        pre = [edge(e, "pre") for e in WP_BELOW[(t, g)]]
    if len(enr) < 2 and g == "G5":
        enr = [edge(e, "enr") for e in ("g6n", "g6d")]
    # "8 birds. 3 are big. The rest are small." is taken away: its easier story is a Take away one, not "4 more come", and its
    # own levels are the bands that ask for a part (30 Dec 2026)
    if t == "wp_puttogether" and u == "part":
        fr = json.loads((REGEN / "banks" / "wp_puttogether.json").read_text(encoding="utf-8"))["frames"]
        c = [b for b in (0, 1, 2) if b == P["tier"] or any(f["grade"] == g and f["band"] == b and f["unknown"] == "part" for f in fr)]
        if c[0] == P["tier"]:
            pre = [edge("w5", "pre")] if g == "K" else [lvl("wp_takeaway", WP_ORDER[i - 1], 0, "pre")]
            pre = [dict(x, type="wp_takeaway", label=x["label"].replace(style[t]["schema"], style["wp_takeaway"]["schema"])) for x in pre] + [lvl("wp_takeaway", g, 0, "pre")]
        return {"p": pre, "c": c, "a": c.index(P["tier"]), "e": [x for x in enr if x["params"].get("edge") or any(f["grade"] == x["grade"] and f["band"] == x["params"]["tier"] and f["unknown"] == "part" for f in fr)] or enr}
    return {"p": pre, "c": [0, 1, 2], "a": P["tier"], "e": enr}


# word-problem ladders with no grade below (easiest first): the schema's edge tiers (lessons/regen/banks/wp_style.json edges)
WP_BELOW = {("wp_puttogether", "K"): ["w3", "w5"], ("wp_takeaway", "K"): ["w3", "w5"], ("wp_equalgroups", "G2"): ["pic", "small"]}


def slide_words(el):
    """the words on the slide, no pictures (lessons/regen/banks/page_other.json keeps them)"""
    e = el[0] if isinstance(el, list) else el
    t = " ".join(x for x in e.find_all(string=True) if x.find_parent("svg") is None)
    return re.sub(r"[^a-z0-9+×÷−]+", " ", t.lower()).strip()[:160]


def nums(s):
    return {x.replace(",", "") for x in re.findall(r"\d[\d,]*\d|\d", s)}


def keep_others(data, specs):
    """--review: puts every lesson that is not a review day back as the file on disk has it. Returns the specs of both."""
    old = json.loads(OUT.read_text(encoding="utf-8"))
    days, rows = {k[0] for k in REVIEW_OF}, list(old["specs"])
    at = {json.dumps(x, sort_keys=True): i for i, x in enumerate(rows)}
    def ref(i):
        k = json.dumps(specs[i], sort_keys=True)
        if k not in at:
            at[k] = len(rows); rows.append(specs[i])
        return at[k]
    for l in days & set(data):
        for m in data[l]:
            if len(m) > 5:
                m[5] = {**m[5], "p": [ref(i) for i in m[5]["p"]], "e": [ref(i) for i in m[5]["e"]]}
    for l in [l for l in data if l not in days]:
        del data[l]
    data.update({l: v for l, v in old["lessons"].items() if l not in days})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report")
    ap.add_argument("--review", action="store_true", help="write the mixed review days only; every other lesson keeps what the file has")
    a = ap.parse_args()
    items, skipped = collect()
    items = fitted(items)
    errs = check(items)
    bad = Counter(e for e in errs if isinstance(e, str))
    pages = lesson_pages()
    slots = {}
    by = defaultdict(Counter)
    other = page_other()
    data = defaultdict(list)
    for (g, l, part, n, t, P, text), e in zip(items, errs):
        if isinstance(e, str):
            by[g]["engine"] += 1
            continue
        by[g]["matched"] += 1
        if l not in slots:
            slots.clear()  # one lesson's page at a time (every page at once took 4.7 GB)
            slots[l] = page_slots(pages[l]) if l in pages else None
        if n < 0:   # for the Extra practice sheet only (closed)
            data[l].append([part, n, t, {k: v for k, v in P.items() if v is not None}, ""])
            continue
        el = (slots[l] or {}).get((part, n))
        if el is None:
            why = "no page" if l not in pages else "no map" if slots[l] is None else "not placed"
            by[g][why] += 1
            continue
        # the problem on the page is this def problem: its own numbers are on screen (a page built from an older def is left out)
        bits = text.split(" | ")
        want = nums(bits[0] + " " + bits[-1].replace("[PIC]", " "))
        have = set().union(*(nums(x.get_text(" ")) for x in (el if isinstance(el, list) else [el])))
        if len(want - have) > len(want) // 2:
            by[g]["text differs"] += 1
            continue
        o = other.get(f"{l}|{part}|{n}")
        if o and (o["slide"] != slide_words(el) or "as" not in o):
            by[g]["other problem"] += 1
            if o["slide"] != slide_words(el):
                print(f"  page_other.json: {l}|{part}|{n} has new words on its slide, read it again: no buttons")
            continue
        by[g]["on screen"] += 1
        # the 5th item: what to hide ("e": no Easier, the lesson problem is already the easiest kind; "h": no Harder)
        data[l].append([part, n, t, {k: v for k, v in P.items() if v is not None}, ("" if e["e"] else "e") + ("" if e["h"] else "h")])
    # the ladders (Easier / Harder one level at a time, "Level n of N"): the 6th item; hide from the ladder's ends
    grades = {l: g for (g, l, *_r) in items}
    order = [(l, i) for l in sorted(data) for i in range(len(data[l]))]
    lads, specs = ladders({l: data[l] for l in sorted(data)}, grades)
    nolad = Counter()
    for (l, i), L in zip(order, lads):
        if isinstance(L, str):
            nolad[L] += 1
            continue
        below, above = len(L["p"]) + L["a"], len(L["e"]) + len(L["c"]) - 1 - L["a"]
        data[l][i] = data[l][i][:4] + [("" if below else "e") + ("" if above else "h"), L]
    if nolad:
        print("  no ladder:", dict(nolad.most_common(5)))
    if a.review:
        specs = keep_others(data, specs)
    OUT.write_text(json.dumps({"v": 2, "specs": specs, "lessons": {k: data[k] for k in sorted(data)}}, separators=(",", ":"), ensure_ascii=False) + "\n")
    order = ["PK", "K", "G1", "G2", "G3", "G4", "G5"]
    tot = Counter()
    print(f"{sum(map(len, data.values()))} problems with buttons in {len(data)} lessons -> {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB);"
          f" {len(skipped)} lessons skipped (their def does not import alone)")
    print(f"  the engine could not make {sum(bad.values())}: {dict(bad.most_common(4))}")
    for g in order:
        if g in by:
            tot.update(by[g])
            un = by[g]["not placed"] + by[g]["text differs"] + by[g]["no page"] + by[g]["no map"]
            print(f"  {g:3} matched {by[g]['matched']:5}  on screen {by[g]['on screen']:5}  unmatched {un:4}"
                  f" (count off {by[g]['not placed']}, numbers differ {by[g]['text differs']}, no page {by[g]['no page']},"
                  f" no problem map {by[g]['no map']}), another problem on the slide {by[g]['other problem']}  engine failed {by[g]['engine']}")
    print(f"  all: matched {tot['matched']}  on screen {tot['on screen']}  count off {tot['not placed']}  numbers differ {tot['text differs']}"
          f"  no page {tot['no page']}  no map {tot['no map']}  engine failed {tot['engine']}")
    if a.report:
        Path(a.report).write_text(json.dumps({g: dict(by[g]) for g in order if g in by}, indent=1))


if __name__ == "__main__":
    main()


