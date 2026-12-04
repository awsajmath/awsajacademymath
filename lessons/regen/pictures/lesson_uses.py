"""Which CPV lesson slides use each new counting object (dump_new.py), with the lesson's own picture for each.

Reads the CPV lesson problems the way coverage.py does (lessons/_kit/defs, read-only) and finds every problem
whose text names the object (singular or plural). A slide is "counting" when it asks to count the objects
(Count the / How many / Touch and count), the problems MATCH_AUDIT.md lists as "object not in the picture set".
Prints {kind: [{grade, lesson, where, text, counting, svg}]} as JSON.

    python3 lessons/regen/pictures/lesson_uses.py
"""
import contextlib, importlib, io, json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "_kit"))
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import lessons  # noqa: F401  (load every lesson once so the shared modules import cleanly)
    import coverage as C
    import dump_new

PART = {"prereq": "Check", "ido": "I Do", "wedo": "We Do", "youdo": "You Do", "exit": "Exit ticket"}
# extra words a lesson uses for the same thing
ALSO = {"pompom": ["pom pom", "pompom"], "beanbag": [], "bear": ["teddy"], "dot": ["spot"]}
COUNT = re.compile(r"(Count the|How many|Touch and count the|Count how many|Count all the)\s+(?:[\w-]+\s+){0,3}$", re.I)


def main():
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        rows, _ = C.rows()
    defs = {}
    for f in sorted((C.KIT / "defs").glob("*.py")):
        for m in re.finditer(r'id="([A-Za-z0-9_]+)"', f.read_text()):
            defs.setdefault(m.group(1), f.stem)
    out = {}
    for kind, (one, many, _d, _s) in dump_new.NEW.items():
        words = [one, many] + ALSO.get(kind, [])
        rx = re.compile(r"\b(" + "|".join(re.escape(w) for w in sorted(set(words), key=len, reverse=True)) + r")\b", re.I)
        hits = []
        for r in rows:
            m = rx.search(r["text"])
            if not m:
                continue
            L = importlib.import_module("defs." + defs[r["lesson"]]).L
            p = L[r["part"]][r["n"]]
            svg = p.get("svg") or ""
            if not svg:
                mm = re.search(r"<svg.*</svg>", (p.get("q") or "") + (p.get("prompt") or "") + (p.get("work") or ""), re.S)
                svg = mm.group(0) if mm else ""
            # counting: the count words come right before the object's name (at most 3 words between)
            counting = any(COUNT.search(r["text"][max(0, x.start() - 40):x.start()]) for x in rx.finditer(r["text"]))
            hits.append(dict(grade=r["grade"], lesson=r["lesson"], where=f"{PART[r['part']]} {r['n'] + 1}", text=r["text"][:140],
                             counting=counting, svg=svg))
        out[kind] = hits
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
