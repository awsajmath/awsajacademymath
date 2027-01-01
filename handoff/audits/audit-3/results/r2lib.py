import json
F='/tmp/a3/results/lessons/reader2.jsonl'
def R(slug,sc,ex,ch,fa=[],good=""):
    k="ease visual teaching coherence steps ell accuracy talk".split()
    assert len(sc)==8
    d={"slug":slug,**{a:int(b) for a,b in zip(k,sc)},"exit_match":ex,
    "challenge":[dict(zip(("slide","right","level","open","note"),(list(c)+[""])[:5])) for c in ch],
    "faults":[dict(zip(("slide","sev","kind","what","seen"),f)) for f in fa],"good":good}
    S={'s':'serious','m':'medium','l':'small'}
    for f in d["faults"]: f["sev"]=S.get(f["sev"],f["sev"])
    old=[l for l in open(F)] if __import__('os').path.exists(F) else []
    old=[l for l in old if json.loads(l)["slug"]!=slug]
    open(F,'w').writelines(old+[json.dumps(d,ensure_ascii=False)+"\n"]); print(len(old)+1,slug)
