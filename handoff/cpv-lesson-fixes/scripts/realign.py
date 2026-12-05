"""realign.py <slug>... : realign lessons/guide3/<slug>.json with the lesson's current slides (cpv-lesson-fixes, 4 Dec).
Old lines follow their problem (matched by part and prompt against the slides the file was written for, read from
origin/main); LOOK FOR right is rebuilt from the slide's own answers where it no longer matches; new slides (one You Do
problem per slide, the partly worked We Do 1) get short lines from their prompt and answer."""
import json, os, re, subprocess, sys, html
ROOT = '/home/user/awsajacademymath'
sys.path.insert(0, ROOT + '/lessons/guide3'); os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
import check_guide3 as C

def slides_with_prompts(src):
    secs = re.findall(r"<section([^>]*)>(.*?)</section>", src, re.S)
    out = []
    for attrs, body in secs:
        sec = (re.search(r'data-sec="([^"]*)"', attrs) or [None, "?"])[1]
        bar = re.search(r'class="bar"[^>]*><span>(.*?)</span>', body)
        bar = html.unescape(re.sub(r"<[^>]+>", "", bar.group(1))) if bar else ""
        pr = re.search(r'class="(?:prompt|etxt|lead)"[^>]*>(.*?)</div>', body, re.S)
        pr = html.unescape(re.sub(r"<[^>]+>", " ", pr.group(1))) if pr else ""
        pr = re.sub(r"[★\s]+", " ", pr).strip()
        out.append(dict(sec=sec, bar=bar, prompt=pr))
    return out

def key(s):
    return re.sub(r"[^a-z0-9]+", " ", s["prompt"].lower()).strip()

def trunc(t, n):
    ws = t.split()
    return " ".join(ws[:n]).rstrip(",;:") if len(ws) > n else t

def core(a):
    c = re.split(r"\s*\(|\.\s|;\s", a.strip(), maxsplit=1)[0].strip()
    if not c or (len(c.split()) <= 3 and not re.search(r"\d", c) and len(a.strip()) > len(c)):   # "B (the pyramid)", "A. 10 riyals ..."
        return a.strip()
    return c

def right_for(sl, lim):
    if not sl["answers"]: return None
    if sl["multi"]:
        return " · ".join(f"{lab}: {trunc(core(a), max(3, lim - 1))}" for lab, a in sl["answers"])
    return trunc(core(sl["answers"][0][1]), lim)

def ask_for(prompt, lim):
    qs = [q.strip() for q in re.findall(r"[^.?!]*\?", prompt)]
    for q in reversed(qs):
        if q and C.wcount(q) <= lim and C.sentences(q) == 1: return q
    return "What is the answer?"

def run(slug):
    gpath = f"{ROOT}/lessons/guide3/{slug}.json"
    if not os.path.exists(gpath): return None
    data = json.load(open(gpath, encoding="utf-8"))
    old_src = subprocess.run(['git', 'show', f'origin/main:lessons/{slug}/index.html'], cwd=ROOT, capture_output=True, text=True).stdout
    new_src = open(f"{ROOT}/lessons/{slug}/index.html", encoding="utf-8").read()
    old, new = slides_with_prompts(old_src), slides_with_prompts(new_src)
    chk = C.read_slides(slug)
    # the old slides' answers: read_slides on the old page (a scratch copy under a temporary root)
    tmp = f"/tmp/claude-0/s/970520304149/scratchpad/oldroot/lessons/{slug}"; os.makedirs(tmp, exist_ok=True)
    open(tmp + "/index.html", "w", encoding="utf-8").write(old_src)
    R0 = C.ROOT; C.ROOT = "/tmp/claude-0/s/970520304149/scratchpad/oldroot"; ochk = C.read_slides(slug); C.ROOT = R0
    akey = lambda sl: " | ".join(a for _, a in sl["answers"]) if sl and sl["answers"] else ""
    for o, oc in zip(old, ochk): o["ans"] = akey(oc)
    for s2, nc in zip(new, chk): s2["ans"] = akey(nc)
    from collections import Counter
    pcount = Counter(key(o) for o in old)
    g = C.grade_of(slug); lim = C.LIMITS[g]
    ents = data["slides"]
    used = set(); out = []
    for i, s in enumerate(new):
        e = None
        if i < len(old) and i < len(ents) and old[i]["sec"] == s["sec"] and key(old[i]) == key(s) and old[i]["ans"] == s["ans"] and i not in used:
            e = ents[i]; used.add(i)
        for strict in (True, False):
            if e is not None: break
            for j, o in enumerate(old):
                if j in used or j >= len(ents): continue
                if not key(o) or key(o) != key(s): continue
                if not (o["sec"] == s["sec"] or {o["sec"], s["sec"]} <= {"You Do", "We Do", "I Do"}): continue
                if strict and o["ans"] != s["ans"]: continue
                if not strict and pcount[key(o)] > 1: continue       # a prompt used for several problems: answer must match
                e = ents[j]; used.add(j); break
        if e is None:                      # same part and bar at the same place (title, learn, answers slides)
            for j, o in enumerate(old):
                if j in used or j >= len(ents): continue
                if o["sec"] == s["sec"] and o["bar"] == s["bar"] and not s["prompt"] and not o["prompt"]:
                    e = ents[j]; used.add(j); break
        sl = chk[i]
        if e is None:
            lead = {"You Do": "Now try this one on your own.", "We Do": "Let's finish this one together.",
                    "I Do": "Watch me solve this one.", "Exit": "Work on your own now."}.get(s["sec"], "Look at this with me.")
            ask = ask_for(s["prompt"], lim["ask"])
            for j, o in enumerate(old):                  # a problem of the same kind: reuse its question when it names no number
                if j < len(ents) and key(o) and key(o) == key(s) and not re.search(r"\d", ents[j]["ask"]):
                    ask = ents[j]["ask"]; break
            e = {"say": lead, "ask": ask,
                 "look_for": {"right": right_for(sl, lim["right"]) or "Answers with the picture.", "mistake": "Guesses without looking at the picture."}}
        e = json.loads(json.dumps(e)); e["n"] = i + 1
        e = {"n": e["n"], "say": e["say"], "ask": e["ask"], "look_for": e["look_for"]}
        # right must fit this slide's answers
        test = {"slug": slug, "slides": [dict(x, n=k + 1) for k, x in enumerate(out)] + [e]}
        r = e["look_for"]["right"]
        bad = False
        if sl["answers"]:
            if sl["multi"]:
                labs = [l for l, _ in sl["answers"]]; parts = C.split_labeled(r, labs)
                bad = parts is None or any(not p or C.match_one(p, a) or C.wcount(p) > lim["right"] for p, (_, a) in zip(parts, sl["answers"]))
            else:
                bad = bool(C.match_one(r, sl["answers"][0][1])) or C.wcount(r) > lim["right"]
        if bad:
            nr = right_for(sl, lim["right"])
            if nr: e["look_for"]["right"] = nr
        if C.norm(e["look_for"]["mistake"]).strip(" .") == C.norm(e["look_for"]["right"]).strip(" ."):
            e["look_for"]["mistake"] = "Guesses without looking at the picture."
        out.append(e)
    data["slides"] = out
    txt = "{" + f'"slug": {json.dumps(slug)},\n "slides": [\n' + ",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in out) + "\n ]}\n"
    open(gpath, "w", encoding="utf-8", newline="\n").write(txt)
    return len(C.check_file(gpath))

if __name__ == "__main__":
    tot = 0
    for s in sys.argv[1:]:
        n = run(s)
        if n: print(s, n); tot += n
    print("remaining failures:", tot)
