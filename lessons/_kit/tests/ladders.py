"""Vertical diagnostic ladders (UNIT_TEST_DESIGN.md section 3). A ladder is assembled, not written: each rung is one
unit of the strand chain in unit_map.json (grade, then first week) and takes that unit's 3 Form C items (U['diag'] in
tests/defs). Pilot: the place value ladder only.

Place value chain: K.CC.2 (teen numbers, shared with counting) > K.NBT.1 > K.NBT.2 > G1.NBT.1 > G2.NBT.1 > G3.NBT.1 >
G4.NBT.1 > G5.NBT.1. G4.NBT.5 Negative Numbers is left out (no K-5 CCSS: 6.NS), so the ladder has 8 rungs, not 9.
"""
import json, os

TEAM = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'handoff', 'team', 'tests')
LADDER = dict(id='place_value', slug='place-value', title='Place value check', strand='place_value', extra_first=['K.CC.2'],
              skip={'G4.NBT.5': 'no K-5 CCSS (negative numbers are 6.NS)'})
SHORT = {'K.CC.2': 'to 20', 'K.NBT.1': 'to 50', 'K.NBT.2': 'to 100', 'G1.NBT.1': 'to 100', 'G2.NBT.1': 'to 1,000',
         'G3.NBT.1': 'rounding', 'G4.NBT.1': 'to 1,000,000', 'G5.NBT.1': 'to 10,000,000'}
GORD = {'PK': -1, 'K': 0, 'G1': 1, 'G2': 2, 'G3': 3, 'G4': 4, 'G5': 5}


def chain():
    um = json.load(open(os.path.join(TEAM, 'unit_map.json'), encoding='utf-8'))['units']
    core = [u for u in um if u['strand'] == LADDER['strand'] and u['kind'] == 'core']
    core.sort(key=lambda u: (GORD[u['grade']], int(u['weeks'][0][1:])))
    return LADDER['extra_first'] + [u['id'] for u in core]


def rungs(units):
    out = []
    for uid in chain():
        if uid in LADDER['skip']: continue
        U = units.get(uid)
        if not U or len(U.get('diag', [])) != 3: continue
        out.append(dict(unit=uid, short=SHORT.get(uid, ''), items=U['diag'], U=U))
    return out


def check(units, item_gate):
    """every unit of the chain has a rung of 3 Form C items (or a reason to skip); the rung items pass the item gate."""
    F = []
    have = {r['unit'] for r in rungs(units)}
    for uid in chain():
        if uid in LADDER['skip']:
            F.append(dict(level='WARN', where=f'ladder {uid}', rule='ladder', msg=f'rung left out: {LADDER["skip"][uid]}')); continue
        if uid not in have:
            F.append(dict(level='FAIL', where=f'ladder {uid}', rule='ladder', msg='no rung (needs 3 Form C items in U["diag"])'))
    # CCSS progression (alignment rule, 27 Nov): rungs climb the grades in order and no rung item uses a standard above its
    # rung's grade (a rung never assumes a later step of the progression)
    prev = -2
    for i, r in enumerate(rungs(units), 1):
        rg = GORD[r['unit'].split('.')[0]]
        if rg < prev:
            F.append(dict(level='FAIL', where=f'ladder rung {i}', rule='progression', msg=f'{r["unit"]} comes after a higher grade rung'))
        prev = max(prev, rg)
        for it in r['items']:
            for c in (it.get('ccss') or next((k.get('ccss') for k in r['U']['skills'] if k['id'] == it['skill']), '') or '').split():
                cgr = 0 if c.startswith('K.') else int(c[0]) if c[:1].isdigit() else None
                if cgr is not None and cgr > rg:
                    F.append(dict(level='FAIL', where=f'ladder rung {i}', rule='progression', msg=f'{c} is above the rung grade ({r["unit"]})'))
    for i, r in enumerate(rungs(units), 1):
        for it in r['items']:
            if it.get('form', 'C') != 'C':
                F.append(dict(level='FAIL', where=f'ladder rung {i}', rule='forms', msg='rung items are Form C'))
        F += item_gate(r['U'], r['items'], units, f'ladder rung {i}')
    return F
