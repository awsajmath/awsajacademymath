import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from g4_spec import SPEC

D = "/home/claude/awsajacademymath/lessons/_kit/defs/"
DRY = "--dry" in sys.argv


def side(t):
    q, a, s = t
    assert "'" not in q and '"' not in a and '"' not in s, t
    return f"q=f'{q}', a=\"{a}\", slide=\"{s}\""


for fn, sp in SPEC.items():
    src = open(D + fn).read()
    lines = src.split("\n")
    i0 = next(i for i, l in enumerate(lines) if l.startswith("    warm_domains="))
    i1 = next(i for i, l in enumerate(lines) if l == "    prereq=[")
    assert lines[i0 + 1] == "    warm=[" and lines[i1 - 1] == "    ],", fn
    body = lines[i0 + 2:i1 - 1]
    starts = [i for i, l in enumerate(body) if l.startswith("        dict(low=")]
    assert len(starts) == 4, (fn, starts)
    old = [body[s:e] for s, e in zip(starts, starts[1:] + [len(body)])]
    out = []
    doms = []
    for k, r in enumerate(sp["rows"]):
        dom = r[0]
        doms.append(dom)
        if r[1] == "KEEP":
            out += old[k]
        elif len(r) == 3 and r[2] == "KEEP_HIGH":
            hi = [l for l in old[k] if l.lstrip().startswith("high=")]
            assert len(hi) == 1, fn
            out.append(f"        dict(low=dict({side(r[1])}),")
            out.append(hi[0])
        else:
            out.append(f"        dict(low=dict({side(r[1])}),")
            out.append(f"             high=dict({side(r[2])})),")
    new = ["    warm_domains=[" + ", ".join(f'"{d}"' for d in doms) + "],", "    warm=["] + out + ["    ],"]
    lines[i0:i1] = new
    src2 = "\n".join(lines)
    # guide Rotate line
    src2, n = re.subn(r"(4 minutes\. Rotate: )[^<]*?\.</p>", lambda m: m.group(1) + sp["rotate"] + ".</p>", src2)
    assert n == 1, (fn, "rotate", n)
    # warm_guide statement
    m = re.search(r'L\["warm_guide"\] = _gd\(.*?\)\n', src2, re.S)
    assert m, fn
    src2 = src2[:m.start()] + ('L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",\n'
                               f'                      tier2="{sp["tier2"]}")\n') + src2[m.end():]
    # imports from lessons
    im = re.search(r"^from lessons import (.*)$", src2, re.M)
    have = [x.strip() for x in im.group(1).split(",")]
    warm_txt = "\n".join(new)
    need = [n_ for n_ in ("BOX", "SBOX", "choices", "yes_no", "lines") if re.search(r"\{" + n_ + r"[(}]", warm_txt)]
    add = [n_ for n_ in need if n_ not in have]
    if add:
        newhave = have[:-1] + add + [have[-1]] if have[-1] == "_gd" else have + add
        src2 = src2[:im.start()] + "from lessons import " + ", ".join(newhave) + src2[im.end():]
        print(fn, "import +", add)
    if DRY:
        print("=====", fn); print(warm_txt)
    else:
        open(D + fn, "w").write(src2)
print("done", len(SPEC))
