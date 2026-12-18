"""The find-the-mistake character's name (Tim, 18 Dec: "why are we keeping the name tiny? get rid of it. and replace
with contextually appropriate name for Qatar").

The class character "Tiny" is gone. Each find-the-mistake problem now has a local first name (option B): one name all
through the problem (prompt, work, answer, key, Steps, Guide, Class echo, Tier 2-3, Materials, sheets, tests), seeded
by lesson + part + problem number, varied across a lesson's problems, never another character's name in the same
lesson, boys and girls balanced. The names are the 36 local names of the story-name swap (PR 158).

THE NAME CHOICE LIVES HERE:
  tiny_names.json      lesson slug -> problem key (ido-1, youdo-3 ...) -> name, made once by the swap.
  name_for_text(text)  a name for a problem with no lesson (warm-up bank items): from the problem's own text.
  FIXED                option A: set FIXED = "Hamad" (any name) for one fixed name everywhere; name_for_text and
                       lesson_name then give it. (The built pages carry the names in their text, so after a switch run
                       the swap scripts again: /mnt/project-files/regen-80/tiny-scripts/.)
The regenerate engine has the same list and rule in lessons/regen/regen.js (K.MISTAKE_NAMES, K.mistakeName).
"""
import hashlib, json, os, re

FIXED = None   # option A: one fixed name everywhere (e.g. "Hamad"); None = option B (a name per problem)

BOYS = ['Ahmed', 'Badr', 'Bilal', 'Dawood', 'Dhiyab', 'Faisal', 'Hamad', 'Jaber', 'Jassim', 'Laith', 'Luay', 'Majid',
        'Nasser', 'Rashid', 'Saad', 'Talal', 'Tamim', 'Tariq']
GIRLS = ['Amal', 'Amna', 'Asma', 'Dalal', 'Dana', 'Ebtisam', 'Eman', 'Esraa', 'Fatima', 'Joud', 'Khadija', 'Khawla',
         'Lulwa', 'Maha', 'Nouf', 'Rania', 'Reem', 'Wafa']
# boy, girl, boy, girl ... (the same order as K.MISTAKE_NAMES in regen.js)
POOL = [n for pair in zip(BOYS, GIRLS) for n in pair]
GENDER = {**{n: 'm' for n in BOYS}, **{n: 'f' for n in GIRLS}}
NAME_RX = re.compile(r'\b(?:' + '|'.join(POOL) + r')\b')

_HERE = os.path.dirname(os.path.abspath(__file__))
_MAP = None


def name_for_text(text, avoid=()):
    """a name from the problem's own text (with "Tiny" standing for the name): the same text always gets the same name"""
    if FIXED: return FIXED
    i = int(hashlib.sha1(text.encode('utf-8')).hexdigest(), 16) % len(POOL)
    for k in range(len(POOL)):
        n = POOL[(i + k) % len(POOL)]
        if n not in avoid and not re.search(r'\b' + n + r'\b', text): return n
    return POOL[i]


def lesson_names():
    """slug -> {problem key: name}"""
    global _MAP
    if _MAP is None:
        with open(os.path.join(_HERE, 'tiny_names.json'), encoding='utf-8') as f: _MAP = json.load(f)
    return _MAP


def lesson_name(slug, key):
    """the name of a lesson problem's find-the-mistake character (None: the problem has none)"""
    if FIXED: return FIXED
    return lesson_names().get(slug, {}).get(key)


def canon(text, slug, key=None):
    """the text with the problem's character written "Tiny" again: the coverage rules and the regenerate parameters
    read find-the-mistake problems by that one word, so coverage stays the same whatever the name is"""
    if not text: return text
    names = lesson_names().get(slug, {})
    if key is not None:
        n = FIXED or names.get(key)
        return re.sub(r'\b' + n + r'\b', 'Tiny', text) if n else text
    ns = {FIXED} if FIXED else set(names.values())
    if not ns: return text
    return re.sub(r'\b(?:' + '|'.join(sorted(ns)) + r')\b', 'Tiny', text)


_GRADE_ID = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}
_PART = {'warm4': 'warm', 'prereq': 'pre', 'ido': 'ido', 'wedo': 'wedo', 'youdo': 'youdo', 'exit': 'exit'}


def lesson_slug(L):   # = render_site.slug
    if L.get('slug'): return L['slug']
    g = _GRADE_ID.get(L['grade'], L['grade']).lower()
    return g + '-' + re.sub(r'[^a-z0-9]+', '-', re.sub(r'(\d),(\d)', r'\1\2', L['title'].lower())).strip('-')


def problem_key(part, k):
    """("youdo", 2) -> "youdo-2" (k counts from 0 in the def's list)"""
    return f'{_PART.get(part, part)}-{k}'


def canon_problem(L, part, k, text):
    """canon() for problem k of a def part (coverage readers)"""
    if not text or not isinstance(text, str): return text
    return canon(text, lesson_slug(L), problem_key(part, k))
