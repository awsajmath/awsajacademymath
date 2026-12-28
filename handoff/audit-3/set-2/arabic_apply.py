#!/usr/bin/env python3
"""Arabic key words whose label did not say what the English says (Audit 3, D30). An Arabic speaker checks them first.
  python3 arabic_apply.py --check  ROOT     how many places hold the old and the new words (changes nothing)
  python3 arabic_apply.py --apply  ROOT [--leave-out "bond to 10; scale drawing"]
  python3 arabic_apply.py --undo   ROOT
Undo gives back the same bytes. It prints the sheet.html files whose PDF must be printed again (reprint.sh)."""
import argparse, glob, json, os, re, sys
S = "العدّ القفزي"; St = "al-'add al-qafzi"
B = "رابطة عددية"; Bt = "rabita 'adadiyya"
G = "مجموعات متساوية"; Gt = "majmu'at mutasawiya"
LIST = [  # English, old Arabic, old letters, new Arabic, new letters
 ("bond to 10", B, Bt, B + " للعشرة", Bt + " lil-'ashara"),
 ("number bond to 10", B, Bt, B + " للعشرة", Bt + " lil-'ashara"),
 ("bond to 100", B, Bt, B + " للمئة", Bt + " lil-mi'a"),
 ("groups of 2", G, Gt, "مجموعات من اثنين", "majmu'at min ithnayn"),
 ("groups of 3", G, Gt, "مجموعات من ثلاثة", "majmu'at min thalatha"),
 ("groups of 5", G, Gt, "مجموعات من خمسة", "majmu'at min khamsa"),
 ("multiple of 2", "مضاعف", "muda'af", "مضاعف الاثنين", "muda'af al-ithnayn"),
 ("multiple of 3", "مضاعف", "muda'af", "مضاعف الثلاثة", "muda'af ath-thalatha"),
 ("multiple of 50", "مضاعف", "muda'af", "مضاعف الخمسين", "muda'af al-khamsin"),
 ("count in 2s", S, St, S + " بمقدار اثنين", St + " bi-miqdar ithnayn"),
 ("count in 3s", S, St, S + " بمقدار ثلاثة", St + " bi-miqdar thalatha"),
 ("count in 5s", S, St, S + " بمقدار خمسة", St + " bi-miqdar khamsa"),
 ("count in 50s", S, St, S + " بمقدار خمسين", St + " bi-miqdar khamsin"),
 ("count in 2s, 5s, 10s", S, St, S + " بمقدار اثنين أو خمسة أو عشرة", St + " bi-miqdar ithnayn aw khamsa aw 'ashara"),
 ("50 more / 50 less", "أكثر · أقل", "akthar · aqall", "أكثر بخمسين · أقل بخمسين", "akthar bi-khamsin · aqall bi-khamsin"),
 ("add 20", "جمع", "jam'", "جمع عشرين", "jam' 'ishrin"),
 ("subtract 30", "طرح", "tarh", "طرح ثلاثين", "tarh thalathin"),
 ("multiply by 10", "ضرب", "darb", "الضرب في عشرة", "ad-darb fi 'ashara"),
 ("divide by 10", "قسمة", "qisma", "القسمة على عشرة", "al-qisma 'ala 'ashara"),
 ("divide by 100", "قسمة", "qisma", "القسمة على مئة", "al-qisma 'ala mi'a"),
 ("10 times the size", "أمثال", "amthal", "عشرة أمثال", "'asharat amthal"),
 ("scale drawing", "مقياس الرسم", "miqyas ar-rasm", "رسم بمقياس", "rasm bi-miqyas"),
]
HAD_NEW = {("10 times the size", "words.json")}      # the word card had the right Arabic before: undo leaves it
BANK, ANCHOR = "lessons/_kit/wordbank.py", '    A("scalene", "scalene triangle",'
ANCHOR2 = "\n# PK4 and K say a simpler word for some terms"      # after AR_SAME: a word with its own Arabic no longer borrows one
BLOCK2 = re.compile(r'for _w in \[[^\]]*\]: AR_SAME\.pop\(_w, None\)      # own Arabic \(D30\)\n')
PARENT = {"رابطة عددية": "number bond", G: "equal groups", "مضاعف": "multiple", S: "skip count", "جمع": "add", "طرح": "subtract",
          "ضرب": "multiply", "قسمة": "divide", "مقياس الرسم": "scale (drawing)", "أمثال": "times as many", "أكثر · أقل": "1 more"}

def pats(w, a, t):
    """(pattern, joins) for every way a word and its Arabic are written; groups 1, 2, 3 stay as they are"""
    W, A, J = re.escape(w), re.escape(a), r'(?:[^"\\]|\\.)*'
    T = re.escape(t); Th = re.escape(t.replace("'", "&#x27;"))
    yield re.compile(r'("w": ?"%s", ?"m": ?"%s", ?"ar": ?")%s(", ?"tr": ?")%s(")' % (W, J, A, T)), 0        # a lesson's keyWords
    yield re.compile(r'("(?:w|word)": ?"%s", ?"ar": ?")%s(", ?"tr": ?")%s(")' % (W, A, T)), 0               # word cards, wordbank_more
    yield re.compile(r'(\["%s","%s",")%s(",")%s(")' % (W, J, A, T)), 0                                        # the search box
    head = r'(<b>%s</b> = (?:(?!</b>|class="arw").)*<(?:div|span) class="arw"><span[^>]*>)%s(</span> <i>\()' % (W, A)
    yield re.compile(head + T + r'(\)</i>)'), 0                                                               # slide and paper
    if Th != T: yield re.compile(head + Th + r'(\)</i>)'), 1

def files(root):
    out = []
    for f in sorted(glob.glob(root + "/lessons/*/index.html") + glob.glob(root + "/lessons/*/sheet.html") + glob.glob(root + "/lessons/*/extra.html")
                    + glob.glob(root + "/lessons/*/group.html") + glob.glob(root + "/lessons/*/cards.html")
                    + [root + "/lessons/player/wordcards/words.json", root + "/lessons/_kit/wordbank_more.json", root + "/home/search_index.json"]):
        if os.path.isfile(f): out.append(f)
    return out

def bank_rows(rows):
    return "".join('    A(%s, %s, %s, %s),\n' % tuple(json.dumps(x, ensure_ascii=False) for x in (w, PARENT[a], na, nt)) for w, a, t, na, nt in rows if a in PARENT)

def main():
    p = argparse.ArgumentParser(); g = p.add_mutually_exclusive_group(required=True)
    for x in ("check", "apply", "undo"): g.add_argument("--" + x, action="store_true")
    p.add_argument("root"); p.add_argument("--leave-out", default="", help="English words to leave as they are, with ; between them"); o = p.parse_args()
    out = {x.strip() for x in o.leave_out.split(";") if x.strip()}
    bad = out - {r[0] for r in LIST}
    if bad: sys.exit("not in the list: " + ", ".join(sorted(bad)))
    rows = [r for r in LIST if r[0] not in out]; count = {r[0]: [0, 0] for r in rows}; where = {r[0]: {} for r in rows}; prints = []; n = 0
    for f in files(o.root):
        t0 = t = open(f, encoding="utf8", newline="").read()
        for w, a, tr, na, ntr in rows:
            if w not in t or (o.undo and (w, os.path.basename(f)) in HAD_NEW): continue
            for i, (x, y, z, q) in enumerate(((a, tr, na, ntr), (na, ntr, a, tr))):       # i 0: old to new, i 1: new to old
                for r, esc in pats(w, x, y):
                    k = len(r.findall(t)); count[w][i] += k
                    if k: where[w][os.path.relpath(f, o.root)] = where[w].get(os.path.relpath(f, o.root), 0) + k
                    if k and ((o.apply and i == 0) or (o.undo and i == 1)):
                        q2 = q.replace("'", "&#x27;") if esc else q
                        t = r.sub(lambda m: m.group(1) + z + m.group(2) + q2 + m.group(3), t)
                if o.apply: break
        if t != t0:
            open(f, "w", encoding="utf8", newline="").write(t); n += 1
            if f.endswith(("/sheet.html", "/extra.html", "/group.html", "/cards.html")): prints.append(os.path.relpath(f, o.root))
    b = o.root + "/" + BANK                                                                   # the bank the builders read
    if os.path.isfile(b) and not o.check:
        t0 = t = open(b, encoding="utf8", newline="").read()
        for r in LIST: t = t.replace(bank_rows([r]), "") if bank_rows([r]) else t
        t = BLOCK2.sub("", t)
        if o.apply:
            if t.count(ANCHOR) != 1 or t.count(ANCHOR2) != 1: sys.exit("wordbank.py: the place for the new rows was not found")
            t = t.replace(ANCHOR, bank_rows(rows) + ANCHOR)
            t = t.replace(ANCHOR2, "for _w in %s: AR_SAME.pop(_w, None)      # own Arabic (D30)\n" % json.dumps([r[0] for r in rows]) + ANCHOR2)
        if t != t0: open(b, "w", encoding="utf8", newline="").write(t); n += 1
    if o.check:
        for w in count: print(w, "| old", count[w][0], "| new", count[w][1])
    print(n, "files changed")
    if prints: print("print again:\n" + "\n".join(prints))
    return where
if __name__ == "__main__": main()
