import json,re,sys
D='/home/user/awsajacademymath/lessons/steps-write/'
class S:
    """edit steps-write in place: only the 'pic' text of a problem changes"""
    def __init__(s,slug): s.p=D+slug+'.json'; s.t=open(s.p).read(); s.v=json.loads(s.t); s.new={}
    def write(s,q,pics): s.new[q]=pics
    def save(s):
        dec=json.JSONDecoder()
        for q,p in s.new.items():
            m=re.search(r'^\s*"%s":\s*'%re.escape(q),s.t,re.M); old,end=dec.raw_decode(s.t,m.end())
            seg=s.t[m.end():end]; i=[k.end() for k in re.finditer(r'"write":\s*',seg)]; assert len(i)==1,(q,len(i))
            _,e=dec.raw_decode(seg,i[0]); assert len(p)==len(old['pic']['write']),(q,len(p))
            seg=seg[:i[0]]+json.dumps(p,ensure_ascii=False)+seg[e:]; s.t=s.t[:m.end()]+seg+s.t[end:]
        w=json.loads(s.t)
        for q in s.new: assert w[q]['pic']['write']==s.new[q]
        open(s.p,'w').write(s.t)
def rr(x,y,w,h,r=14): return f'M{x+r} {y}h{w-2*r}a{r} {r} 0 0 1 {r} {r}v{h-2*r}a{r} {r} 0 0 1 -{r} {r}h-{w-2*r}a{r} {r} 0 0 1 -{r} -{r}v-{h-2*r}a{r} {r} 0 0 1 {r} -{r}Z'
