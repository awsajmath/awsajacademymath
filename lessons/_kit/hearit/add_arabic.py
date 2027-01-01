"""Gives every key word that has no Arabic yet its Arabic and English letters, from the word bank (wordbank.py and
wordbank_more.json): on the "Let's learn" slide and in the lesson's keyWords (the Support tab). Safe to run again; it
only fills empty ones. Run it after main rebuilds lesson pages, then publish.py --write and hearit_test.js.

    python3 lessons/_kit/hearit/add_arabic.py          # write, and list the words with no Arabic in the bank
"""
import html, json, re, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KIT))
import wordbank as WB

ALIAS = {"three quarters": "three fourths"}      # an old name still in a lesson's keyWords
CHIP = re.compile(r'<div class="chip"><b[^>]*>((?:(?!</b>|<div).)*)</b>((?:(?!<div|</div>).)*)</div>', re.S)
DONE = re.compile(r'<div class="chip"><b[^>]*>((?:(?!</b>).)*)</b>(?:(?!</div>|<div).)*<div class="arw"><span[^>]*>(.*?)</span> <i>\((.*?)\)</i>', re.S)
KW = re.compile(r'\{"w": "((?:[^"\\]|\\.)*)", "m": "((?:[^"\\]|\\.)*)", "ar": "", "tr": ""\}')
plain = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", s))).strip()


def fill(t, missing, slug):
    def chip(m):
        r = WB.resolve(plain(m[1]), plain(m[2]))
        if not r:
            missing.add((slug, plain(m[1])))
            return m[0]
        return m[0][:-6] + f'<div class="arw"><span lang="ar" dir="rtl">{r[0]}</span> <i>({r[1]})</i></div></div>'

    i = t.find('data-sec="Learn"')
    if i >= 0:
        j = t.find("</section>", i)
        t = t[:i] + CHIP.sub(chip, t[i:j]) + t[j:]
    slide = {plain(m[1]): (plain(m[2]), plain(m[3])) for m in DONE.finditer(t)}

    def kw(m):
        w = json.loads('"' + m[1] + '"')
        r = slide.get(w) or WB.resolve(w, m[2]) or WB.resolve(ALIAS.get(w, ""), m[2])
        return m[0].replace('"ar": "", "tr": ""', f'"ar": "{r[0]}", "tr": "{r[1]}"') if r else m[0]

    return KW.sub(kw, t)


if __name__ == "__main__":
    n, missing = 0, set()
    for f in sorted((KIT.parent).glob("*/index.html")):
        with open(f, encoding="utf-8", newline="") as h: old = h.read()
        new = fill(old, missing, f.parent.name)
        if new != old:
            n += 1
            with open(f, "w", encoding="utf-8", newline="") as h: h.write(new)
    print(n, "lessons changed;", len(missing), "words with no Arabic in the bank", sorted(missing)[:20])
