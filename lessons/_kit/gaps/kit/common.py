import json,re,html as H,os,collections,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')); S=os.path.join(os.getcwd(),'')   # S: the scratch folder you run in
ROW=re.compile(r'<div class="gbest"[^>]*data-best="([^"]*)"[^>]*></div>')
def lesson(slug):
    t=open(f'{ROOT}/{slug}/index.html').read(); i=t.index('window.LESSON = ')+16; return json.JSONDecoder().raw_decode(t[i:])[0]
def chunk(z,mm):
    G2=[g.start() for g in re.finditer(r'<div class="gq[ "]',z)]+[len(z)]
    if len(G2)<2: return z
    for a,b in zip(G2,G2[1:]):
        if a<=mm.start()<b: return z[a:b]
    return z
_c={}
def ends(GS):
    k=id(GS)
    if k not in _c: _c.clear(); _c[k]=[(z,mm) for z in GS for mm in ROW.finditer(z)]
    return _c[k]
def chunks(GS): return {chunk(z,mm) for z,mm in ends(GS)}
def note(x): return re.sub(r'\s+',' ',H.unescape(re.sub('<[^>]+>',' ',x))).split('Introduce',1)[-1].strip()
