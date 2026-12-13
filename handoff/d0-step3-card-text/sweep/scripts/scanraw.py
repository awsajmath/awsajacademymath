"""scan a git ref (or the working tree if ref=='WT') -> {(slug,slide,q): {'concrete': raw items, 'visual': raw items}}"""
import sys, re, json, subprocess, os
sys.path.insert(0, '/home/user/awsajacademymath/lessons/_kit'); import card_text_k3 as c
R='/home/user/awsajacademymath'
def page(ref, slug):
    if ref=='WT': return open(f'{R}/lessons/{slug}/index.html',encoding='utf-8').read()
    return subprocess.run(['git','-C',R,'show',f'{ref}:lessons/{slug}/index.html'],capture_output=True,text=True).stdout
def scan(ref, slug):
    out={}
    t=page(ref,slug); f=c.field(t,'guideSlides')
    if not f: return out
    for si,s in enumerate(f[2]):
        if not isinstance(s,str): continue
        qs=re.split(r'(?=<div class="gq")', s) if '<div class="gq"' in s else [s]
        qn=0
        for q in qs:
            for card in c.CARD.findall(q):
                qn+=1; rec={}
                for name in ('concrete','visual'):
                    sp=c.part_span(card,name); rec[name]=c.items(sp[3]) if sp else []
                out[(si,qn)]=rec
    return out
