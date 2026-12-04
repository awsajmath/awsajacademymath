"""Step 1 of the picture build (run by build_pictures.js; reads, never writes, lessons/_kit).

Draws each counting object with the lessons' own picture code (defs/_pk_a.pkpic, which falls back to
_k_w10.kpic, _k_w13.pic, _k_addition.icon and the checked SVG files in _kit/assets/pictures via
pictures.draw), centered at (0, 0) and about 50 wide (the size the lessons draw them, so the outline keeps its weight), and prints {kind: markup} as JSON.

    python3 lessons/regen/pictures/dump_kinds.py
"""
import contextlib, io, json, sys
from pathlib import Path

sys.dont_write_bytecode = True
KIT = Path(__file__).resolve().parents[2] / "_kit"
sys.path.insert(0, str(KIT))

# kind -> the nouns the lessons use for it (singular, plural). Only kinds that passed the by-eye check on
# handoff/regen-engine/pictures-sheet.png are listed in KEEP (see build_pictures.js).
KINDS = {
    "apple": ("apple", "apples"), "orange": ("orange", "oranges"), "pear": ("pear", "pears"),
    "banana": ("banana", "bananas"), "strawberry": ("strawberry", "strawberries"), "date": ("date", "dates"),
    "cookie": ("cookie", "cookies"), "sweet": ("candy", "candies"), "bun": ("bun", "buns"),
    "fish": ("fish", "fish"), "frog": ("frog", "frogs"), "duck": ("duck", "ducks"), "chick": ("chick", "chicks"),
    "bird": ("bird", "birds"), "dog": ("dog", "dogs"), "cat": ("cat", "cats"), "bear": ("bear", "bears"),
    "teddy": ("teddy bear", "teddy bears"), "camel": ("camel", "camels"), "sheep": ("sheep", "sheep"),
    "cow": ("cow", "cows"), "shell": ("shell", "shells"), "car": ("car", "cars"), "ball": ("ball", "balls"),
    "balloon": ("balloon", "balloons"), "star": ("star", "stars"), "flower": ("flower", "flowers"),
    "pencil": ("pencil", "pencils"), "crayon": ("crayon", "crayons"), "pen": ("pen", "pens"),
    "beanbag": ("bean bag", "bean bags"), "marble": ("marble", "marbles"), "button": ("button", "buttons"),
    "cube": ("cube", "cubes"), "counter": ("counter", "counters"), "coin": ("coin", "coins"),
}


def main():
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        import importlib
        importlib.import_module("defs")
        pk = importlib.import_module("defs._pk_a")
    out = {}
    for kind, (one, many) in KINDS.items():
        try:
            body = pk.pkpic(kind, 0, 0, 50)
        except Exception as e:  # not drawn by the lesson code
            print(f"skip {kind}: {type(e).__name__}", file=sys.stderr)
            continue
        out[kind] = {"one": one, "many": many, "body": body}
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
