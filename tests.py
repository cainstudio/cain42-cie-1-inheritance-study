"""The planned tests, exactly as listed in PLAN.md.
usage: tests.py LIMIT files... BLOCKS     (BLOCKS: the hidden blocks, written by the engine with DUMP=1; its name must contain 'blocks')
One value per lineage (a domain and seed); each domain has equal weight. One-sided p: random sign flips of whole lineages, 20,000 draws, Holm-corrected over all tests.
Supported = corrected p < 0.05, mean at or above the bar, and (tests marked W) the winner spent no more total work than its control, learning included."""
import sys,io,contextlib,random,statistics as st,runpy,discover
BLK=sys.argv.pop(); assert 'blocks' in BLK
with contextlib.redirect_stdout(io.StringIO()): A=runpy.run_path('analyze.py')   # same parsing and equal-work rule as the full table
S=A['S']; ALLW=('SAME','DRIFT','SWITCH','FLAT'); N=discover.load(BLK,sys.argv[2:])
late=lambda a,m='pct':lambda L:st.mean(L[a][m][1:])
sub=lambda f,g:lambda L:f(L)-g(L)
def world(w,f,ds=(0,1,2)): return {(d,s):f(S[d,x,s]) for (d,x,s) in S if x==w and d in ds}
def over(ws,f): V=[world(w,f) for w in ws]; return {k:st.mean(v[k] for v in V) for k in V[0]}
def slope(y): n=len(y); mx=(n-1)/2; my=st.mean(y); return sum((i-mx)*(v-my) for i,v in enumerate(y))/sum((i-mx)**2 for i in range(n))
gap=lambda L,g:L['EVO2']['pct'][g]-L['EVOF']['pct'][g]
def pair(n,t,a,b,ws,bar,ds=(0,1,2)):
    V=[world(w,sub(late(a),late(b)),ds) for w in ws]; C=[world(w,sub(late(a,'cost'),late(b,'cost')),ds) for w in ws]
    m=lambda X:{k:st.mean(v[k] for v in X) for k in X[0]}
    return (n,t,m(V),bar,m(C))
eq=sub(late('EVO2'),late('EVO2','eq')); SAME=('SAME',)
T=[pair('T1','Inheritance helps: full engine v the same engine inheriting nothing (SAME)','EVO2','EVOF',SAME,3),
 ('T2','First handover: T1 in generation 1 alone (SAME)',world('SAME',lambda L:gap(L,1)),3,world('SAME',lambda L:L['EVO2']['cost'][1]-L['EVOF']['cost'][1])),
 ('T3','It repays its cost: full engine v never learning at equal total work (SAME)',world('SAME',eq),3,None),
 pair('T4','Unseen domain, inheritance: T1 on grids only','EVO2','EVOF',SAME,3,(2,)),
 ('T5','Unseen domain, cost: T3 on grids only',world('SAME',eq,(2,)),3,None),
 pair('T6','Finished inventions alone are worth inheriting: HAND v SHAPEF (SAME)','HAND','SHAPEF',SAME,2),
 pair('T7','Inventions help: full engine v adaptive inheritance without them (SAME)','EVO2','GUARD',SAME,2),
 pair('T8','Choosing per task beats always inheriting: full engine v SHAPE (mean of four worlds)','EVO2','SHAPE',ALLW,2),
 pair('T9','Second order: inheriting trust in the learning methods v starting it afresh (mean of four worlds)','META2','EVO2',ALLW,1),
 ('T10','Gain from inheriting still rises after generation 2: slope over generations 2 to 7, points per generation (SAME)',world('SAME',lambda L:slope([gap(L,g) for g in range(2,len(L['EVO2']['pct']))])),.5,None),
 ('T11','No harm when nothing is shared: full engine v never learning at equal total work (FLAT), allowing 1 point',{k:v+1 for k,v in world('FLAT',eq).items()},0,None),
 ('T12','Inheritance helps find something new: brand-new blocks invented whole in their first generation, full engine v the same engine inheriting nothing (DRIFT), % of 7',{k:100*(v['EVO2'][0]-v['EVOF'][0])/7 for k,v in N.items()},5,None),
 pair('T13','Finished inventions still help when one block changes each generation: HAND v SHAPEF (DRIFT)','HAND','SHAPEF',('DRIFT',),2)]
def wm(v): d={}; [d.setdefault(k[0],[]).append(x) for k,x in v.items()]; return st.mean(st.mean(x) for x in d.values())
R=[]
for n,t,v,bar,cost in T:
    if not v: R.append([n,t,None]); continue
    q=random.Random(42); m=wm(v); c=sum(wm({k:x*q.choice((1,-1)) for k,x in v.items()})>=m-1e-12 for _ in range(20000)); p=(c+1)/20001
    g={}; [g.setdefault(k[0],[]).append(x) for k,x in v.items()]; b=sorted(st.mean(st.mean(q.choices(x,k=len(x))) for x in g.values()) for _ in range(10000))
    R.append([n,t,m,b[250],b[9749],p,bar,sum(x>0 for x in v.values()),len(v),None if cost is None else wm(cost)])
o=sorted((r for r in R if r[2] is not None),key=lambda r:r[5]); h=0
for i,r in enumerate(o): h=max(h,min(1,r[5]*(len(o)-i))); r.append(h)
for r in R:
    if r[2] is None: print(f'{r[0]:4}NO DATA  {r[1]}'); continue
    n,t,m,lo,hi,p,bar,up,k,w,h=r; s=h<.05 and m>=bar and (w is None or w<=0); z=1 if n=='T11' else 0
    print(f"{n:4}{'SUPPORTED    ' if s else 'NOT SUPPORTED'} {m-z:+6.2f} [{lo-z:+.2f}, {hi-z:+.2f}] bar {bar-z:+g} | corrected p {h:.4f} | better in {up} of {k} lineages{'' if w is None else f' | work per task {w:+.0f}'} | {t}")
print('\nBrand-new blocks found (DRIFT, generations 1 to 7)')
for a in ('SHAPEF','HAND','SHAPE','EVOF','EVO2','META2'):
    v=[x[a] for x in N.values() if a in x]
    if v: f=sum(x[0] for x in v); print(f'{a:7} {f} of {7*len(v)} | {1e6*f/sum(x[1] for x in v):.2f} per million units of work | {sum(x[2] for x in v)} new inventions made')
