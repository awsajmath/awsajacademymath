"""The Arabic of the key word box: what each key word means, the Rule line and the Say it line (Tim, 26 Dec 2026: "Yes, every line, all lessons").

lines_ar.json: { "<the English line>": { "ar": shown words, "say": the same with the numbers in words, for the voice } }. arabic_lines.py makes
both from one written line. A line gets its Arabic only where its English is one of these (spaces and capitals do not count).

Writes lessons/player/lines/:
  index.json      { lesson: number of its pack }
  <n>.json        the pack's lines: { "<key of the English>": [Arabic, start, length, English for the computer's voice, id of the sound,
                  the pack that holds the sound, only where that is another one] }
  <n>.bin         the pack's sounds (webm opus), one after the other; a sound that more lessons use is in one pack only
About 10 lessons share a pack: one file for each lesson would be too many files for the site (Cloudflare: 19,000).

    python3 lessons/_kit/hearit/lines.py --voice DIR --ear DIR2     make new sounds (the same model folders as problems.py)
    python3 lessons/_kit/hearit/lines.py                            write the files; lists the lines with no Arabic or no sound
    python3 lessons/_kit/hearit/lines.py --check                    only say what is out of date
Then publish.py --write, and lines_test.js.
"""
import html, json, re, subprocess, sys, tempfile
from pathlib import Path

import problems as P

ROOT = P.ROOT
OUT = ROOT / "lessons/player/lines"
CACHE = Path(tempfile.gettempdir()) / "hearit_problems"
PACK = 10
RATE = "10k"      # the speech checker hears it as well as 12k; 9k is less clear
BOX = re.compile(r'<span class="(?:sbox|jbox|gapbox|blank)[^>]*></span>')


def key(s):
    """the English with no spaces, capitals or last full stop; a blank is one _ . hearit.js makes the same key from the page"""
    return re.sub(r"_+", "_", re.sub(r"[\s★]+", "", re.sub("[\u0600-\u06ff].*$", "", s, flags=re.S))).lower().rstrip(".")


def text(h, gap=""):
    h = re.sub(r"<(svg|style|script)\b.*?</\1>", "", BOX.sub("___", h), flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub("</?[a-zA-Z][^>]*>", gap, h))).strip()


# signs the English voice skips or reads badly
SIGNS = [(r"\(([<>≈+−×÷=])\)", ""), (r"\( ?\)", " the parentheses "), (r"\[ \]", " the square brackets "), (r"\{ \}", " the curly brackets "),
         (r"([a-z]) ([←→↑↓↔↕])(?= *(?:[.,:]|$))", r"\1"), (r"[←↑↓] | → (?=right|up|down|left)", " "), (r"(?<=[\da-z)]) → (?=[\d(a-z])", " to "), (r"[←→↑↓↔↕]", " "),
         (r"^< (?=means)", "The less than sign "), (r"^> (?=means)", "The greater than sign "), (r"^< (?=fewer|more)|^<:", "The less than sign: "), (r"^> (?=fewer|more)|^>:", "The greater than sign: "), (r"[:,]? <$", ": the less than sign"), (r"[:,]? >$", ": the greater than sign"),
         (r"<, > or =", "the less than, greater than or equal sign"), (r" < ", " is less than "), (r"≈ means", "The wavy sign means"), (r"\bblank /(\d+)", r"blank over \1"), (r"\b1/ blank", "1 over blank"), (r"\bblank (10|100)(?= as | = )", r"blank over \1"), (r"Then …", "Then blank"),
         (r"\. / ", ". Or: "), (r" / ", " or "), (r" ?…(?=\d)", " "), (r" … (?=\d)", ", and so on to "), (r" … (?=or)", " "), (r" … (?=[A-Z])", ", and so on. "), (r" …", ", and so on"), (r" · ", ", "), (r"\bcm²", "square centimeters"), (r"\bcm³", "cubic centimeters"), (r"\bm²", "square meters"), (r"\bm³", "cubic meters"),
         (r"\b1 cubic centimeters", "1 cubic centimeter"), (r"  +", " "), (r"\bthe (?:the )+", "the "), (r" ([,.:])(?! ?\d)", r"\1"), (r"::", ":")]


def speak(h):
    """for the computer's English voice: a fraction as 1 4 (wordproblem.js says 1 fourth), a blank as the word blank"""
    t = re.sub(r"^(Rule|Say it): *", "", re.sub(r"\b0\.___|(?:^|(?<=is )|(?<=[+=] ))0\. ___", "0 point ___", text(h, " "))).replace("“", "").replace("”", "").replace("< or >", "the sign").lstrip("= ")
    t = re.sub(r" +([.,?!:;)])(?! ?\d)", r"\1", re.sub(r" +", " ", re.sub(r"_+", " blank ", t))).strip()
    for x, y in SIGNS: t = re.sub(x, y, t)
    return t.strip()


def lines(slug):
    """the lines of a lesson: the Let's learn slide, and the box on the student sheet where that says it in other words"""
    d = ROOT / "lessons" / slug; out = []
    m = re.search(r'<section[^>]*data-sec="Learn".*?</section>', (d / "index.html").read_text(encoding="utf-8"), re.S)
    parts = [m[0]] if m else []
    if (d / "sheet.html").is_file():
        s = (d / "sheet.html").read_text(encoding="utf-8"); i = s.find('data-q="learn"')
        if i > 0: parts.append(s[i:].split('data-bi="', 1)[0])
    for h in parts:
        for c in re.split(r'<(?:div|span) class="chip"[^>]*>', h)[1:]:
            c = re.split(r'<(?:div|span) class="arw"|</div>|<div class="(?:rule|say|stem)"', c)[0]
            c = re.sub(r"<svg\b.*?</svg>", "", c, flags=re.S)      # a small picture before the word
            c = re.sub(r"^\s*(?:<(?!b>)[^>]*>)*<b[^>]*>.*?</b>", "", c, count=1, flags=re.S)
            t = re.sub(r"^=\s*", "", text(c))
            if t: out.append((t, speak(c)))
        for c in re.findall(r'<div class="(?:rule|say|stem)"[^>]*>(.*?)</div>', h, re.S):
            if text(c): out.append((text(c), speak(c)))
    got = {}
    for t, s in out: got.setdefault(key(t), (t, s))
    return got


def pieces(say):
    """the sentences; a very short one is said with the one before it, the voice is clearer that way"""
    o = []
    for x in P.sentences(say):
        if o and len(x.split()) < 3 and len(o[-1]) < 70: o[-1] = re.sub(r"[.؟?!]+$", "", o[-1]) + ("؟ " if o[-1].endswith("؟") else "، ") + x
        else: o.append(x)
    return o


def have():
    got = {}
    for f in OUT.glob("*.json"):
        if f.stem == "index" or not f.with_suffix(".bin").is_file(): continue
        b = f.with_suffix(".bin").read_bytes()
        for _, a, n, _, i, *other in json.loads(f.read_text(encoding="utf-8")).values():
            if not other: got[i] = b[a:a + n]
    return got


def join(says, got):
    """each line's sentences, one after the other, in one small file"""
    from concurrent.futures import ThreadPoolExecutor
    def one(say):
        q = pieces(say); a = ["ffmpeg", "-v", "error", "-y"]; n = len(q)
        for x in q: a += ["-i", str(CACHE / (P.sid(x) + ".wav"))]
        f = "".join(f"[{k}]apad=pad_dur={.45 if k < n - 1 else .05}[a{k}];" for k in range(n)) + "".join(f"[a{k}]" for k in range(n)) + f"concat=n={n}:v=0:a=1"
        o = CACHE / (P.sid(say) + ".line.webm")
        subprocess.run(a + ["-filter_complex", f, "-ac", "1", "-c:a", "libopus", "-b:a", RATE, "-application", "voip", "-frame_duration", "60", "-map_metadata", "-1", "-fflags", "+bitexact", str(o)], check=True)
        return say, o.read_bytes()
    with ThreadPoolExecutor(4) as t:
        for say, b in t.map(one, says): got[P.sid(say)] = b


def main(a):
    bank = {key(k): v for k, v in json.load(open(ROOT / "lessons/_kit/hearit/lines_ar.json", encoding="utf-8")).items()}
    slugs = sorted(f.parent.name for f in (ROOT / "lessons").glob("*/index.html") if re.match(r"(pk|k|g\d)-", f.parent.name))
    L = {s: lines(s) for s in slugs}
    none = {t: s for s in slugs for k, (t, _) in L[s].items() if k not in bank}
    got = have(); need = list(dict.fromkeys(bank[k]["say"] for s in slugs for k in L[s] if k in bank and P.sid(bank[k]["say"]) not in got))
    if "--voice" in a and need:
        from multiprocessing import get_context
        CACHE.mkdir(exist_ok=True); ear = a[a.index("--ear") + 1] if "--ear" in a else None
        S = list(dict.fromkeys(x for say in need for x in pieces(say)))
        with get_context("spawn").Pool(4) as pool:
            for _, r, note in pool.imap_unordered(P.takes, [(x, a[a.index("--voice") + 1], ear, str(CACHE)) for x in S]):
                if r < .8: print("listen to this one:", note, flush=True)
        join(need, got); need = []
    want, index, at = {}, {}, {}      # at: { id of a sound: (pack, start) }
    for g in dict.fromkeys(s.split("-")[0] for s in slugs):
        Q = [s for s in slugs if s.split("-")[0] == g and any(k in bank for k in L[s])]
        for i in range(0, len(Q), PACK):
            n = f"{g}-{i // PACK + 1}"; b, m = b"", {}
            for s in Q[i:i + PACK]:
                index[s] = n
                for k, (_, en) in L[s].items():
                    if k in m or k not in bank: continue
                    x = P.sid(bank[k]["say"])
                    if x not in got: continue
                    if x not in at: at[x] = (n, len(b)); b += got[x]
                    m[k] = [bank[k]["ar"], at[x][1], len(got[x]), en, x] + ([at[x][0]] if at[x][0] != n else [])
            want[OUT / f"{n}.json"] = (json.dumps(m, ensure_ascii=False, separators=(",", ":")) + "\n").encode(); want[OUT / f"{n}.bin"] = b
    want[OUT / "index.json"] = (json.dumps(index, separators=(",", ":")) + "\n").encode()
    gone = [p for p in OUT.glob("*.*") if p not in want]
    stale = [p for p, b in want.items() if not p.is_file() or p.read_bytes() != b]
    if "--check" not in a:
        OUT.mkdir(exist_ok=True)
        for p in stale: p.write_bytes(want[p])
        for p in gone: p.unlink()
    print(f"{len(index)} lessons, {sum(map(len, L.values()))} lines, {sum(len(b) for p, b in want.items() if p.suffix == '.bin') / 1e6:.1f} MB of sound; "
          f"{len(stale) + len(gone)} files {'out of date' if '--check' in a else 'changed'}; {len(need)} need a sound; {len(none)} have no Arabic", *[f"{s}: {t}" for t, s in list(none.items())[:12]], sep="\n  ")
    return 1 if need or none or ("--check" in a and (stale or gone)) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
