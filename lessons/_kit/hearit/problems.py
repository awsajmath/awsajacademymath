"""The Arabic of the word problems: the words the Arabic button shows, and their sound (Tim, 26 Dec 2026).

problems_ar.json: { "<the English problem, no stars>": { "ar": shown words, "say": the same with vowel marks and numbers in
words, for the voice } }. A lesson gets an Arabic button where its English is EXACTLY one of these, so a problem whose
English changes loses its Arabic until the new words are written: never the Arabic of another problem.

Writes, for each lesson that has one:
  lessons/papers/<slug>/arabic.json           { "<English>": ["<Arabic>", start, length, id of the sound] }
  lessons/player/wordproblems/<slug>.bin      the lesson's sounds (webm opus), one after the other: one file per lesson
  lessons/player/wordproblems/index.json      the lessons that have one
A sound that is already in a lesson's file is used again; only new ones are made.

    python3 lessons/_kit/hearit/problems.py --voice DIR     make new sounds (DIR = the Supertonic 3 model files; needs
                                                            sherpa_onnx, soundfile and ffmpeg with rubberband)
      ... --ear DIR2                                        up to 4 takes a sentence, the clearest is kept (DIR2 = a Whisper
                                                            small model for faster_whisper); lists the ones still unclear
    python3 lessons/_kit/hearit/problems.py                 write the files; lists what still needs a sound
    python3 lessons/_kit/hearit/problems.py --check         only say what is out of date
Then publish.py --write, and problems_test.js.
"""
import hashlib, html, json, re, subprocess, sys, tempfile
from pathlib import Path

from arabic_numbers import num

ROOT = Path(__file__).resolve().parents[3]
BANK = json.load(open(ROOT / "lessons/_kit/hearit/problems_ar.json", encoding="utf-8"))
OUT = ROOT / "lessons/player/wordproblems"
PROMPT = re.compile(r'<div class="prompt[^"]*"[^>]*>(.*?)</div>', re.S)
SLOW = ("rubberband=tempo=0.75:formant=preserved:transients=smooth,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-18:TP=-2,adelay=60,apad=pad_dur=0.12")
sid = lambda say: hashlib.sha1(say.encode("utf-8")).hexdigest()[:10]


def norm(s):
    s = re.sub(r"<(svg|style|script)\b.*?</\1>", " ", s, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", s)).replace("★", "")).strip()


def have():
    """the sounds already in the lessons' files: { id: bytes }"""
    got = {}
    for f in OUT.glob("*.bin"):
        j = ROOT / "lessons/papers" / f.stem / "arabic.json"
        if j.is_file():
            b = f.read_bytes()
            for _, a, n, i in json.load(open(j, encoding="utf-8")).values():
                got[i] = b[a:a + n]
    return got


def sentences(say):
    return [x.strip() for x in re.findall(r"[^.؟?!]+[.؟?!]*", say) if x.strip()]


def bare(t):
    """the letters alone, spelled one way, numbers in words: to compare what was heard with what was meant"""
    t = re.sub("[\u064b-\u0652\u0670\u0640]", "", t)
    t = re.sub(r"\d+", lambda m: num(int(m[0])) if len(m[0]) < 6 else m[0], re.sub(r"(\d),(\d)", r"\1\2", t))
    for a, b in (("أإآٱ", "ا"), ("ى", "ي"), ("ة", "ه")):
        t = re.sub(f"[{a}]", b, t)
    return re.sub(r"[^\u0621-\u064a0-9]", "", t)


def takes(job):
    """one sentence: up to 4 takes, the speech checker keeps the clearest. (sentence, model folder, checker folder, cache folder)"""
    import difflib, sherpa_onnx as so, soundfile as sf
    say, d, ear, cache = job
    out = Path(cache) / (sid(say) + ".wav"); note = out.with_suffix(".txt")
    if out.is_file() and note.is_file():
        return say, float(note.read_text().split("\t")[0]), note.read_text()
    g = globals()
    if "_t" not in g:
        p = lambda n: str(Path(d) / n)
        g["_t"] = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=1, supertonic=so.OfflineTtsSupertonicModelConfig(
            duration_predictor=p("duration_predictor.onnx"), text_encoder=p("text_encoder.onnx"), vector_estimator=p("vector_estimator.onnx"),
            vocoder=p("vocoder.onnx"), tts_json=p("tts.json"), unicode_indexer=p("unicode_indexer.bin"), voice_style=p("voice.bin")))))
        if ear:
            from faster_whisper import WhisperModel
            g["_e"] = WhisperModel(ear, device="cpu", compute_type="int8", cpu_threads=1)
    best = (-1, "")
    plain = re.sub("[\u064b-\u0650\u0652\u0670]", "", say)                     # the last takes: only the shadda, the voice adds its own vowels
    for n, t in enumerate((say, say, plain, plain) if ear else (say,)):
        c = so.GenerationConfig(); c.sid = 5; c.speed = .9; c.num_steps = 12; c.extra = {"lang": "ar"}
        a = g["_t"].generate(t, c); w = str(out) + f".{n}.wav"; sf.write(w, a.samples, a.sample_rate)
        o = w[:-4] + "s.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", SLOW, "-ac", "1", "-ar", "24000", o], check=True)
        r, heard = 1, ""
        if ear:
            import numpy as np
            x16 = np.frombuffer(subprocess.run(["ffmpeg", "-v", "0", "-i", o, "-ac", "1", "-ar", "16000", "-af", "apad=pad_dur=0.4", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
            heard = "".join(x.text for x in g["_e"].transcribe(x16, language="ar", beam_size=3, chunk_length=10, without_timestamps=True, temperature=0)[0]).strip()
            r = difflib.SequenceMatcher(None, bare(heard), bare(say), autojunk=False).ratio()
        if r > best[0]:
            best = (r, heard); Path(o).replace(out)
        else: Path(o).unlink()
        Path(w).unlink()
        if r >= .93: break
    note.write_text(f"{best[0]:.2f}\t{say}\t{best[1]}")
    return say, best[0], note.read_text()


def voice(d, ear, need, got):
    from multiprocessing import get_context
    cache = Path(tempfile.gettempdir()) / "hearit_problems"; cache.mkdir(exist_ok=True)            # a stopped run goes on from here
    S = list(dict.fromkeys(x for say in need for x in sentences(say)))
    with get_context("spawn").Pool(4) as pool:
        for say, r, note in pool.imap_unordered(takes, [(x, d, ear, str(cache)) for x in S]):
            if r < .8: print("listen to this one:", note, flush=True)
    for say in need:
        o = cache / (sid(say) + ".webm"); q = sentences(say); a = ["ffmpeg", "-v", "error", "-y"]
        for x in q: a += ["-i", str(cache / (sid(x) + ".wav"))]
        f = "".join(f"[{k}]apad=pad_dur={.45 if k < len(q) - 1 else .05}[a{k}];" for k in range(len(q))) + "".join(f"[a{k}]" for k in range(len(q))) + f"concat=n={len(q)}:v=0:a=1"
        subprocess.run(a + ["-filter_complex", f, "-ac", "1", "-c:a", "libopus", "-b:a", "16k", "-application", "voip", "-frame_duration", "60", "-map_metadata", "-1", "-fflags", "+bitexact", str(o)], check=True)
        got[sid(say)] = o.read_bytes()


def main(a):
    use = {}
    for f in sorted((ROOT / "lessons").glob("*/index.html")):
        q = [x for x in dict.fromkeys(norm(m) for m in PROMPT.findall(f.read_text(encoding="utf-8"))) if x in BANK]
        if q: use[f.parent.name] = q
    got = have()
    need = list(dict.fromkeys(BANK[x]["say"] for q in use.values() for x in q if sid(BANK[x]["say"]) not in got))
    if "--voice" in a and need:
        voice(a[a.index("--voice") + 1], a[a.index("--ear") + 1] if "--ear" in a else None, need, got); need = []
    want = {}
    for s, q in use.items():
        b, m = b"", {}
        for x in q:
            i = sid(BANK[x]["say"])
            if i in got:
                m[x] = [BANK[x]["ar"], len(b), len(got[i]), i]; b += got[i]
        if m:
            want[ROOT / "lessons/papers" / s / "arabic.json"] = (json.dumps(m, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
            want[OUT / f"{s}.bin"] = b
    want[OUT / "index.json"] = (json.dumps(sorted(p.stem for p in want if p.suffix == ".bin")) + "\n").encode("utf-8")
    old = set(OUT.glob("*.bin")) | set((ROOT / "lessons/papers").glob("*/arabic.json"))
    gone = [p for p in old if p not in want]
    stale = [p for p, b in want.items() if not p.is_file() or p.read_bytes() != b]
    if "--check" not in a:
        OUT.mkdir(exist_ok=True)
        for p in stale:
            p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(want[p])
        for p in gone: p.unlink()
    unused = set(BANK) - {x for q in use.values() for x in q}
    print(f"{len(use)} lessons, {sum(map(len, use.values()))} problems; {len(stale) + len(gone)} files {'out of date' if '--check' in a else 'changed'}; "
          f"{len(need)} need a sound; {len(unused)} in the bank are in no lesson now", *sorted(unused)[:5], sep="\n  ")
    return 1 if need or ("--check" in a and (stale or gone)) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
