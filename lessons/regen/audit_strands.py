"""Level audit of the strand matches (Addition and Subtraction, Multiplication and Division, Fractions):
is the regenerated Same problem within the lesson problem's own tier?

For every strand lesson problem the rules match to a strand type, coverage_strands.params_for / tiers_for give its
params (the wording's parameters and the tier from its size key). Same is made with 3 codes.
Same is "in tier" when the lesson problem fits Same's tier: some problem of that tier (10 codes) has the lesson problem's
size key (band of its biggest number | most decimal places, regen.js sizeKey); "exact" counts the matches whose 3 Same
problems all have that very key. Not in tier: an exception when no tier of the type (of the lesson's own kind: its op, 1/10/100
more ...) makes that key (the type has no problem that size), else a miss.
Easier and Harder are checked to step one tier down and up from Same (or are hidden: canEasier / canHarder).

    python3 lessons/regen/audit_strands.py [--json OUT.json] [--list N] [--before]
"""
import argparse, json, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import coverage as cpv  # noqa: E402
import coverage_strands as cs  # noqa: E402

GEN_JS = r"""
const path = require('path'), fs = require('fs'), D = process.argv[1], R = require(path.join(D, 'regen.js'));
for (const dir of ['types', 'strands']) for (const f of fs.readdirSync(path.join(D, dir)).filter(f => /^[a-z0-9]+\.js$/.test(f)).sort()) require(path.join(D, dir, f));
let input = ''; process.stdin.on('data', d => input += d);
process.stdin.on('end', () => {
  const out = JSON.parse(input).map(it => {
    try {
      const P = it.params, same = ['v1', 'v2', 'v3'].map(c => R.generate(it.type, P, 'same', c));
      const r = { keys: same.map(R.sizeKey), tier: same[0].tier, text: (same[0].prompt + ' ' + same[0].frame).slice(0, 80) };
      const Q = Object.assign({}, P, { tier: same[0].tier });
      r.e = R.canEasier(same[0]) ? R.generate(it.type, Q, 'easier', 'v1').tier : null;
      r.h = R.canHarder(same[0]) ? R.generate(it.type, Q, 'harder', 'v1').tier : null;
      // does the lesson problem fit Same's tier (some problem of that tier has its size key)? and any tier?
      // only the tiers of the lesson's own kind (a wording param that is also a tier field, as Regen.tierForSize keeps them)
      const list = R.tiers(it.type, P), skip = { grade: 1, story: 1, avoid: 1, form: 1, which: 1, tier: 1 };
      const kind = (i) => Object.keys(P).every((k) => skip[k] || list[i][k] == null || list[i][k] === P[k]);
      const fit = (i) => { if (!kind(i) && list.some((x, j) => kind(j))) return false; for (let s = 1; s <= 10; s++) { try { if (R.sizeKey(R.generate(it.type, Object.assign({}, P, { tier: i }), 'same', s)) === it.key) return true; } catch (e) { } } return false; };
      if (it.key) {
        r.inTier = fit(same[0].tier);
        r.fits = r.inTier;
        const n = R.tiers(it.type, P).length;
        for (let i = 0; i < n && !r.fits; i++) r.fits = fit(i);
      }
      return r;
    } catch (e) { return { error: String(e.message || e).slice(0, 80) }; }
  });
  process.stdout.write(JSON.stringify(out));
});
"""


def audit(before=False):
    items = []
    for f in sorted((HERE / "strands").glob("*_rules.json")):
        strand, nyet, rules = cs.load_rules(f)
        rs, _ = cs.strand_rows(strand)
        for r in rs:
            t = cs.classify(r["text"], r["grade"], nyet, rules, r.get("pictext", ""))
            if t and t not in cpv.GRADES:
                items.append((t, r, cs.params_for(t, r["text"], r["grade"], r.get("answer", ""), r.get("pic", ()))))
    params = [dict(grade=r["grade"]) for t, r, P in items] if before else cs.tiers_for([(t, P) for t, r, P in items])
    req = [dict(type=t, params=Q, key=P["key"]) for (t, r, P), Q in zip(items, params)]
    out = json.loads(subprocess.run(["node", "-e", GEN_JS, str(HERE)], input=json.dumps(req), capture_output=True, text=True,
                                    check=True).stdout)
    res = []
    for (t, r, P), q, g in zip(items, req, out):
        row = dict(type=t, grade=r["grade"], lesson=r["lesson"], where=f"{r['part']} {r['n'] + 1}", text=r["text"][:100],
                   key=P["key"], params=q["params"], gen=g)
        if g.get("error"):
            row["kind"] = "error"
        elif not P["key"]:
            row["kind"] = "no numbers"
        elif g.get("inTier"):
            row["kind"] = "in tier"
            row["exact"] = all(k == P["key"] for k in g["keys"])
        else:
            row["kind"] = "exception (no tier that size)" if not g.get("fits") else "miss"
        if not g.get("error"):
            row["steps"] = "ok" if (g["e"] is None or g["e"] < g["tier"]) and (g["h"] is None or g["h"] > g["tier"]) else "bad"
        res.append(row)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--list", type=int, default=0)
    ap.add_argument("--before", action="store_true", help="the old params (grade only), for the before count")
    a = ap.parse_args()
    res = audit(a.before)
    tot, by = Counter(r["kind"] for r in res), defaultdict(Counter)
    for r in res:
        by[r["type"]][r["kind"]] += 1
    steps = Counter(r.get("steps") for r in res)
    exact = sum(1 for r in res if r.get("exact"))
    print(f"{len(res)} strand matches: " + ", ".join(f"{k} {v}" for k, v in tot.most_common())
          + f" (exact size {exact}); Easier/Harder one tier from Same: ok {steps['ok']}, bad {steps['bad']}")
    for t in sorted(by, key=lambda t: -(by[t]["miss"] + by[t]["exception (no tier that size)"])):
        off = by[t]["miss"] + by[t]["exception (no tier that size)"]
        if off:
            print(f"  {t:28} miss {by[t]['miss']:3}  exception {by[t]['exception (no tier that size)']:3}  of {sum(by[t].values())}")
    for r in [r for r in res if r["kind"] not in ("in tier", "no numbers")][:a.list]:
        print(f"    {r['kind'][:9]} {r['type']} {r['grade']} {r['lesson']} {r['where']}: {r['text'][:60]!r} key {r['key']} -> "
              f"{r['gen'].get('keys')} {r['gen'].get('text', r['gen'].get('error'))!r}")
    if a.json:
        Path(a.json).write_text(json.dumps(dict(summary=dict(tot), by_type={k: dict(v) for k, v in by.items()}, rows=res), indent=1))


if __name__ == "__main__":
    main()
