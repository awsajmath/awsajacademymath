import json,re
from lib import D,rr
import collections
F={}
def ed(a,fn,wr=None):
    s,q=a.split(':'); F.setdefault(s,open(D+s+'.json').read()); t=F[s]; dec=json.JSONDecoder()
    m=re.search(r'^\s*"%s":\s*'%re.escape(q),t,re.M); v,end=dec.raw_decode(t,m.end()); seg=t[m.end():end]
    P=v['pic']; n=0
    def one(o,part,i,c):
        nonlocal n
        if o=='=' or not isinstance(o,(dict,list)): return o
        if isinstance(o,dict):
            if o.get('k')!='own': return o
            r=fn(part,i,c[0],dict(o)); c[0]+=1; n+=1
            if r is not None: r={'k':'own',**{k:r[k] for k in r if k!='k'}}
            return r
        r=[y for y in (one(x,part,i,c) for x in o) if y is not None]
        return r[0] if len(r)==1 and isinstance(o,list) and len(o)>1 and isinstance(r[0],dict) else r
    for part in('make','see','write'):
        L=P.get(part)
        for i,it in enumerate(L or []):
            if isinstance(it,list) and it and isinstance(it[0],str): L[i]=[it[0]]+[one(x,part,i,[0]) if k==0 else x for k,x in enumerate(it[1:])]
            else: L[i]=one(it,part,i,[0])
    if wr: P['write']=wr
    if v.get('keep'):
        K=[one(it,'keep',i,[0]) for i,it in enumerate(v['keep'])]
        kk=[x.end() for x in re.finditer(r'"keep":\s*',seg)]; assert len(kk)==1,a
        _,e=dec.raw_decode(seg,kk[0]); seg=seg[:kk[0]]+json.dumps(K,ensure_ascii=False)+seg[e:]
    k=[x.end() for x in re.finditer(r'"pic":\s*',seg)]; assert len(k)==1,a
    _,e=dec.raw_decode(seg,k[0]); seg=seg[:k[0]]+json.dumps(P,ensure_ascii=False)+seg[e:]
    F[s]=t[:m.end()]+seg+t[end:]; w=json.loads(F[s]); assert w[q]['pic']==P; 
    w2=dict(w[q]);v2=dict(v);[z.pop(y,0) for z in(w2,v2) for y in('pic','keep')];assert w2==v2; return n
def save():
    for s in F: open(D+s+'.json','w').write(F[s])
def aff(a,b,c,d):
    """x'=ax+b, y'=cy+d on every mark"""
    X=lambda x:round(a*x+b,1); Y=lambda y:round(c*y+d,1)
    def f(q):
        q=list(q);t=q[0]
        if t in('ring','oval','fill','x'): q[1:5]=[X(q[1]),Y(q[2]),round(q[3]*a,1),round(q[4]*c,1)]
        elif t in('t','dot'): q[1:3]=[X(q[1]),Y(q[2])]
        elif t in('line','arrow'): q[1:5]=[X(q[1]),Y(q[2]),X(q[3]),Y(q[4])]
        elif t in('path','paint'):
            out=[];
            for cmd,args in re.findall(r'([A-Za-z])([^A-Za-z]*)',q[1]):
                n=[float(z) for z in re.findall(r'-?\d*\.?\d+',args)]; r=lambda z:('%g'%round(z,1))
                if cmd in'MLQC': n=[X(z) if i%2==0 else Y(z) for i,z in enumerate(n)]
                elif cmd=='H': n=[X(z) for z in n]
                elif cmd=='V': n=[Y(z) for z in n]
                elif cmd=='h': n=[z*a for z in n]
                elif cmd=='v': n=[z*c for z in n]
                elif cmd in'mlqc': n=[z*(a if i%2==0 else c) for i,z in enumerate(n)]
                elif cmd in'aA':
                    m=[]
                    for i in range(0,len(n),7):
                        g=n[i:i+7]; m+=[g[0]*a,g[1]*c,g[2],g[3],g[4]]+([X(g[5]),Y(g[6])] if cmd=='A' else [g[5]*a,g[6]*c])
                    n=m
                elif cmd in'Zz': pass
                else: raise Exception(cmd)
                out.append(cmd+' '.join(r(z) for z in n))
            q[1]=''.join(out)
        return q
    return f
