"""Recounts the learning charge of every generation from the answers alone, and the inventions held at its end. usage: costs.py RAW...
Charge: 1 unit per symbol read and per table cell, at every rebuild (before tasks 0, 25, ..., 175)."""
import sys,gzip,collections,math
op=lambda f:gzip.open(f,'rt') if f.endswith('.gz') else open(f); SLOTS=8
def swap(c,m,i):
    r=[];j=0;steps=0
    while j<len(c):
        steps+=1
        if tuple(c[j:j+len(m)])==m: r.append(i); j+=len(m)
        else: r.append(c[j]); j+=1
    return r,steps
def learn(finds,invent=False,given=()):
    C=[list(c) for c in finds]; held=list(given); cost=0
    for i,m in enumerate(given):
        for j,c in enumerate(C): C[j],s=swap(c,m,21+i); cost+=s
    if invent:
        f=collections.Counter(z for c in C for z in c if z<20); T=sum(map(len,C)); cost+=T
        while len(held)<SLOTS:
            n=collections.Counter()
            for c in C:
                for k in (2,3):
                    for i in range(len(c)-k+1):
                        cost+=1; q=tuple(c[i:i+k])
                        if max(q)<20: n[q]+=1
            best=None;top=0.
            for q in sorted(n):
                if n[q]<3: continue
                e=math.log(n[q]/T)
                for z in q: e-=math.log(f[z]/T)
                g=n[q]*e-len(q)*math.log(20.)
                if g>top: top=g;best=q
            if best is None: break
            held.append(best); C=[swap(c,best,20+len(held))[0] for c in C]
    used={z for c in C for z in c if z>20}; cost+=sum(map(len,C)); N=20+len(held)
    if C: cost+=(2 if invent else 1)*(N+1)*N
    return cost,held,[m for i,m in enumerate(held) if 21+i in used]
G=collections.defaultdict(dict)
for f in sys.argv[1:]:
    for l in op(f):
        x=l.rstrip('\n').split('\t')
        if x[0]=='R' and x[4] in('FRESH','ALL','GUARD','SHAPEF','HAND','SHAPE','EVOF','EVO2','META2'): G[int(x[1]),x[2],int(x[3]),x[4]][int(x[5])]=(int(x[6]),[t.split(':')[2] for t in x[7].split()],[tuple(ord(c)-97 for c in m) for m in (x[9] if len(x)>9 else '').split(',') if m])
n=collections.Counter()
for (d,w,s,a),g in G.items():
    past=[];heir=[]
    for k in sorted(g):
        said,ans,inv=g[k]; own=[tuple(ord(c)-97 for c in p) for p in ans]; mine=0; held=[]
        for i in range(0,len(own),25):
            F=[p for p in own[:i] if p]; A=past+F
            if a in('FRESH','GUARD','EVOF','EVO2','META2'): mine+=learn(F)[0]
            if a in('ALL','GUARD','EVO2','META2'): mine+=learn(A)[0]
            if a in('SHAPEF','EVOF'): c,held,_=learn(F,True); mine+=c
            if a in('SHAPE','EVO2','META2'): c,held,_=learn(A,True); mine+=c
            if a=='HAND': mine+=learn(F,True,heir)[0]
        F=[p for p in own if p]
        if a=='HAND': c,held,heir=learn(F,True,heir); mine+=c
        n[a,'generations']+=1; n[a,'CHARGE DIFFERS']+=mine!=said; n[a,'INVENTIONS DIFFER']+=held!=inv; past+=F
        if mine!=said and n['shown']<4: n['shown']+=1; print('differs',d,w,s,a,k,'said',said,'recount',mine)
for a in sorted({k[0] for k in n if isinstance(k,tuple)}): print(f"{a:7} generations {n[a,'generations']} charge differs {n[a,'CHARGE DIFFERS']} inventions differ {n[a,'INVENTIONS DIFFER']}")
