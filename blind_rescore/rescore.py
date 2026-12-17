"""Blind rescore of the CIE-1 inheritance study, written from PLAN.md by a second session. Shares no code with the study.
usage: rescore.py TASKS RAW...     TASKS = output of DUMP=1 (B and T lines). Reruns every answer, re-adds work, recomputes all 13 tests with its own statistics."""
import sys,gzip,collections,functools,numpy as np
LIM=12000; op=lambda f:gzip.open(f,'rt') if f.endswith('.gz') else open(f)
cl=lambda x:-99 if x<-99 else 99 if x>99 else x
def seq(o,v):
    v=list(v)
    if o==0: return v[::-1]
    if o==1: return sorted(v)
    if o==2: return [-x for x in v]
    if o==3: return [abs(x) for x in v]
    if o==4: return [cl(x+1) for x in v]
    if o==5: return [cl(x-1) for x in v]
    if o==6: return [cl(x+x) for x in v]
    if o==7: return [x>>1 for x in v]
    if o==8: return v[1:]
    if o==9: return v[:-1]
    if o==10:
        t=0;r=[]
        for x in v: t+=x; r.append(cl(t))
        return r
    if o==11: return [cl(v[i+1]-v[i]) for i in range(len(v)-1)]
    if o==12: return [x for x in v if not x&1]
    if o==13: return [x for x in v if x>0]
    if o==14: return [x for i,x in enumerate(v) if x not in v[:i]]
    if o==15: return v[1:]+v[:1]
    if o==16: return [x%5 for x in v]
    if o==17: return (v*2)[:12]
    if o==18: return v[0::2]
    return [cl(x*x) for x in v]
def word(o,v):
    v=list(v); n=len(v)
    if o==0: return v[::-1]
    if o==1: return sorted(v)
    if o==2: return sorted(v)[::-1]
    if o==3: return [x for i,x in enumerate(v) if x not in v[:i]]
    if o==4: return v[1:]+v[:1]
    if o==5: return v[-1:]+v[:-1]
    if o==6: return v[1:]
    if o==7: return v[:-1]
    if o==8: return (v*2)[:12]
    if o==9: return v[0::2]
    if o==10:
        if n>1: v[0],v[-1]=v[-1],v[0]
        return v
    if o==11: return [(x+1)&7 for x in v]
    if o==12: return [(x+7)&7 for x in v]
    if o==13: return [x for x in v if x&3]
    if o==14: return [v[i] for i in range(n) if not i or v[i]!=v[i-1]]
    if o==15: return (v+v[::-1])[:12]
    if o==16: return [v[i^1] if (i^1)<n else v[i] for i in range(n)]
    if o==17: return [x for x in v if x>3]
    if o==18: return v[:(n+1)//2]
    return v[n//2:]
def grid(o,v):
    a=np.array(v).reshape(4,4); p=np.pad(a,1)
    up,dn,lf,rt=p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]; e=np.ones((4,4),int); e[1:3,1:3]=0
    if o==0: r=np.rot90(a,-1)       # new[y][x]=old[3-x][y]
    elif o==1: r=a[:,::-1]
    elif o==2: r=a[::-1]
    elif o==3: r=a.T
    elif o==4: r=rt
    elif o==5: r=lf
    elif o==6: r=dn
    elif o==7: r=up
    elif o==8: r=np.where(a>0,a%3+1,0)
    elif o==9: r=np.choose(a,[0,2,1,3])
    elif o==10: r=(a==0).astype(int)
    elif o==11: r=np.maximum(a,a[:,::-1])
    elif o==12: r=np.maximum(a,a[::-1])
    elif o==13: r=a*(1-e)
    elif o==14: r=a*e
    elif o==15: r=np.where(a==3,0,a)
    elif o==16: r=np.where((up>0)&(dn>0)&(lf>0)&(rt>0),0,a)
    elif o==17: r=np.where(a>0,a,np.maximum(lf,up))
    elif o==18: r=np.array([sorted(c,key=lambda x:x>0) for c in a.T]).T
    else: r=np.sort(a,axis=1)
    return [int(x) for x in r.ravel()]
F=[seq,word,grid]
@functools.lru_cache(400000)
def step(d,o,v): return tuple(F[d](o,v))
def run(d,p,v):
    for c in p: v=step(d,ord(c)-97,v)
    return v
T={};B={}
for l in op(sys.argv[1]):
    x=l.rstrip('\n').split('\t'); k=(int(x[1]),x[2],int(x[3]),int(x[4]))
    if x[0]=='B': B[k]={b for b in x[5].split(',') if b}
    elif x[0]=='T': T[k+(int(x[5]),)]=[tuple(tuple(int(q) for q in s.split(',')) if s else () for s in e.split('>')) for e in x[7].split('|')]
n=collections.Counter(); P={};W={};M={};NV={}; arms=set()
for f in sys.argv[2:]:
    for l in op(f):
        x=l.rstrip('\n').split('\t')
        if x[0]!='R': continue
        d,w,s,a,g=int(x[1]),x[2],int(x[3]),x[4],int(x[5]); learn=int(x[6]); rows=[]; arms.add(a)
        for i,t in enumerate(x[7].split()):
            o,u,p=t.split(':'); o=int(o);u=int(u)
            if T and p:
                r=[run(d,p,i_)==o_ for i_,o_ in T[d,w,s,g,i]]; n['answers rerun']+=1; mine=1 if all(r) else -1; n['BAD verdicts']+=mine!=o; n['BAD misses a shown example']+=not all(r[:4])
            if a!='NEVER': n['BAD over the limit']+=u>LIM
            rows.append((o,u))
        key=(d,w,s,a,g); assert key not in P,key; M[key]={m for m in (x[9] if len(x)>9 else '').split(',') if m}
        if a=='NEVER': NV[d,w,s,g]=rows; rows=[(o if u<=LIM else 0,min(u,LIM)) for o,u in rows]; learn=0
        P[key]=100*sum(o==1 for o,_ in rows)/len(rows); W[key]=sum(u for _,u in rows)+learn
def never(k,total):
    "most that never-learning solves with one limit for all tasks of a generation and total work at most `total`"
    r=NV[k]; u=np.sort(np.array([x for _,x in r])); m=len(u); c=np.concatenate([[0],np.cumsum(u)]); best=u[-1]
    if c[-1]>total:
        j=next(j for j in range(m) if c[j]+u[j]*(m-j)>total); best=(total-c[j])//(m-j)   # j tasks finish under the limit, the rest pay the limit
    else: n['NEVER hit its ceiling']+=1
    return 100*sum(o==1 and x<=best for o,x in r)/m
L=sorted({k[:3] for k in P}); GEN=sorted({k[4] for k in P}); late=GEN[1:]; av=lambda f,gs=late:float(np.mean([f(g) for g in gs]))
def diff(ws,a,b,ds=(0,1,2),gs=late,D=P):
    c=[[(d,s) for (d,w,s) in L if w==w0 and d in ds] for w0 in ws]; keys=sorted(set(c[0]).intersection(*c[1:]))
    return {(d,s):float(np.mean([av(lambda g:D[d,w,s,a,g]-D[d,w,s,b,g],gs) for w in ws])) for d,s in keys}
def equal(w0,ds=(0,1,2)): return {(d,s):av(lambda g:P[d,w,s,'EVO2',g]-never((d,w,s,g),W[d,w,s,'EVO2',g])) for (d,w,s) in L if w==w0 and d in ds}
def slope(d,s): y=[P[d,'SAME',s,'EVO2',g]-P[d,'SAME',s,'EVOF',g] for g in GEN[2:]]; return float(np.polyfit(GEN[2:],y,1)[0])
def new(d,s,a): return 100/len(late)*sum(len((B[d,'DRIFT',s,g]-B[d,'DRIFT',s,g-1])&(M[d,'DRIFT',s,a,g]-M[d,'DRIFT',s,a,g-1])) for g in late)
A4=('SAME','DRIFT','SWITCH','FLAT'); S=('SAME',); same=[(d,s) for d,w,s in L if w=='SAME']; dr=[(d,s) for d,w,s in L if w=='DRIFT']; X=lambda *a,**k:(diff(*a,**k),diff(*a,**k,D=W))
Q=[('T1',*X(S,'EVO2','EVOF'),3),('T2',*X(S,'EVO2','EVOF',gs=[1]),3),('T3',equal('SAME'),None,3),('T4',*X(S,'EVO2','EVOF',ds=(2,)),3),('T5',equal('SAME',(2,)),None,3),('T6',*X(S,'HAND','SHAPEF'),2),('T7',*X(S,'EVO2','GUARD'),2),('T8',*X(A4,'EVO2','SHAPE'),2),('T9',*X(A4,'META2','EVO2'),1),
 ('T10',{k:slope(*k) for k in same},None,.5),('T11',equal('FLAT'),None,-1),('T12',{k:new(*k,'EVO2')-new(*k,'EVOF') for k in dr},None,5),('T13',*X(('DRIFT',),'HAND','SHAPEF'),2)]
def wmean(v): return float(np.mean([np.mean([x for (d,_),x in v.items() if d==e]) for e in sorted({d for d,_ in v})]))
out=[]; rng=np.random.default_rng(20261216)
for t,v,c,bar in Q:
    if not v: out.append([t,None]); continue
    null=-1 if t=='T11' else 0; z=np.array([x-null for x in v.values()]); dom=np.array([d for d,_ in v]); wt=np.array([1/(dom==d).sum() for d in dom])/len(set(dom)); obs=(z*wt).sum()
    sg=rng.choice((-1,1),(100000,len(z))); p=(1+(sg@(z*wt)>=obs-1e-9).sum())/100001
    out.append([t,wmean(v),p,bar,None if c is None else wmean(c)/200,sum(x>0 for x in z),len(z)])
h=0; live=sorted((o for o in out if o[1] is not None),key=lambda o:o[2])
for i,o in enumerate(live): h=max(h,min(1,o[2]*(len(live)-i))); o.append(h)
print(dict(n)); print('versions',sorted(arms),'lineages',len(L))
for o in out:
    if o[1] is None: print(o[0],'no data'); continue
    t,m,p,bar,c,up,k,hh=o; print(f"{t:4}{'SUPPORTED    ' if hh<.05 and m>=bar and (c is None or c<=0) else 'NOT SUPPORTED'} {m:+7.2f} bar {bar:+g} Holm p {hh:.4f} up {up}/{k}"+('' if c is None else f' work/task {c:+.0f}'))
