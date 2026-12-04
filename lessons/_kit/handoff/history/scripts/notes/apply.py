"""Insert intro=, steps=[...], tools=[...] into each per-problem _gd(...) call of a lesson file.
usage: python3 apply.py <lesson-file> <dict var name> <notes module name>
The notes module defines NOTES = {part: [dict(intro=..., steps=[...], tools=[...]), ...]}.
An existing steps= keyword is removed (its content is rewritten in the notes module)."""
import ast, importlib, json, sys

PARTS = ("prereq", "ido", "wedo", "youdo", "exit")


def fmt(v):
    if isinstance(v, bool): return "True" if v else "False"
    if isinstance(v, str): return json.dumps(v, ensure_ascii=False)
    if isinstance(v, (int, float)): return repr(v)
    if isinstance(v, (list, tuple)): return "[" + ", ".join(fmt(x) for x in v) + "]"
    if isinstance(v, dict): return "{" + ", ".join(f'{json.dumps(k)}: {fmt(x)}' for k, x in v.items()) + "}"
    raise TypeError(type(v))


def main(path, var, mod):
    notes = importlib.import_module(mod).NOTES
    src = open(path, "rb").read()
    lines = src.split(b"\n")
    starts, o = [], 0
    for ln in lines:
        starts.append(o); o += len(ln) + 1
    off = lambda lineno, col: starts[lineno - 1] + col
    tree = ast.parse(src)
    edits, seen = [], set()
    for node in ast.walk(tree):
        if not (isinstance(node, ast.For) and isinstance(node.iter, ast.Call) and getattr(node.iter.func, "id", "") == "zip"): continue
        a0, a1 = node.iter.args
        if not (isinstance(a0, ast.Subscript) and getattr(a0.value, "id", "") == var): continue
        part = a0.slice.value
        if part not in PARTS: continue
        calls = a1.elts
        want = notes[part]
        assert len(calls) == len(want), (part, len(calls), len(want))
        seen.add(part)
        for c, n in zip(calls, want):
            kws = {k.arg: k for k in c.keywords}
            assert "intro" not in kws and "tools" not in kws, (part, "already has intro/tools")
            assert 1 <= len(n["tools"]) <= 3 and 2 <= len(n["steps"]) <= 5, (part, n["intro"])
            if "steps" in kws:
                k = kws["steps"]
                a = off(k.lineno, k.col_offset); b = off(k.value.end_lineno, k.value.end_col_offset)
                if src[b:b + 1] == b",":
                    b += 1
                    while src[b:b + 1] in (b" ", b"\n"): b += 1
                edits.append((a, b, b""))
            p = off(c.lineno, c.col_offset)
            p = src.index(b"(", p) + 1
            assert "steps" not in kws or off(kws["steps"].lineno, kws["steps"].col_offset) > p
            ind = b"\n" + b" " * (c.col_offset + 4)
            ins = (f'intro={fmt(n["intro"])},'.encode() + ind + f'steps={fmt(n["steps"])},'.encode() + ind +
                   f'tools={fmt(n["tools"])},'.encode() + ind)
            edits.append((p, p, ins))
    assert seen == set(PARTS), seen
    for a, b, t in sorted(edits, key=lambda e: e[0], reverse=True):
        src = src[:a] + t + src[b:]
    open(path, "wb").write(src)
    print(path, "edits:", len(edits))


if __name__ == "__main__":
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    main(*sys.argv[1:])
