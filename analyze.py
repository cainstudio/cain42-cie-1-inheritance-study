"""CIE-1 inheritance scoring (from HEART-1). usage: analyze.py LIMIT files...   Work = search units + learning units. 'never=' is the never-learning engine given the same total work, every generation."""
import sys,gzip,collections,random,statistics as st
L=int(sys.argv[1]); R=collections.defaultdict(dict)
for f in sys.argv[2:]:
    for l in (gzip.open(f,"rt") if f.endswith(".gz") else open(f)):
        x=l.rstrip('\n').split('\t'); rows=[(int(a),int(b)) for a,b,_ in (t.split(':') for t in x[7].split())]
        R[int(x[1]),x[2],int(x[3])].setdefault(x[4],{})[int(x[5])]=(rows,int(x[6]))
def equal(rows,total):
    """never-learning solves when its per-task limit is set so that its total work is the largest not above `total`"""
    lo,hi=0,max(u for _,u in rows)
    if sum(u for _,u in rows)<=total: return sum(o==1 for o,_ in rows),True
    while lo<hi:
        m=(lo+hi+1)//2
        if sum(min(u,m) for _,u in rows)<=total: lo=m
        else: hi=m-1
    return sum(o==1 and u<=lo for o,u in rows),False
def need(rows,k):
    """least total work at which the never-learning engine solves k tasks in this set; None if never within its longest search"""
    us=sorted(u for o,u in rows if o==1)
    if k==0: return 0
    if k>len(us): return None
    return sum(min(u,us[k-1]) for _,u in rows)
S=collections.defaultdict(dict); capped=0
for key,A in sorted(R.items()):
    nv={k:[(o if u<=L else 0,min(u,L)) for o,u in r] for k,(r,_) in A['NEVER'].items()}
    for a,G in A.items():
        pct=[];eq=[];cost=[];save=[]; cum=0; ahead=None
        for k,(r,c) in sorted(G.items()):
            if a=='NEVER': r,c=nv[k],0
            w=sum(u for _,u in r)+c; s=sum(o==1 for o,_ in r); e,cap=equal(A['NEVER'][k][0],w); capped+=cap; pct.append(100*s/len(r)); eq.append(100*e/len(r)); cost.append(w/len(r)); n=need(A['NEVER'][k][0],s); save.append(None if n is None else n/w)
        S[key][a]=dict(pct=pct,eq=eq,cost=cost,save=save,wrong=st.mean(100*sum(o==-1 for o,_ in r)/len(r) for r,_ in (G if a!='NEVER' else {k:(v,0) for k,v in nv.items()}).values()))
def ci(x):
    q=random.Random(7); b=sorted(st.mean(q.choices(x,k=len(x))) for _ in range(10000)); return f'{st.mean(x):+6.2f} [{b[250]:+.2f}, {b[9749]:+.2f}] up {sum(v>0 for v in x)} down {sum(v<0 for v in x)}'
D=sorted({k[0] for k in S}); W=[w for w in ('SAME','DRIFT','SWITCH','FLAT') if any(k[1]==w for k in S)]
for d in D:
    for w in W:
        ks=[k for k in S if k[:2]==(d,w)]
        if not ks: continue
        print(f'\ndomain {d} {w}: {len(ks)} lineages | solved % by generation | never= | work per task | times the work NEVER needs to match (median; inf = not within its longest search)')
        for a in S[ks[0]]:
            G=range(len(S[ks[0]][a]['pct'])); v=[x if x is not None else float('inf') for k in ks for x in S[k][a]['save']]
            print(f'  {a:5}',' '.join(f"{st.mean(S[k][a]['pct'][g] for k in ks):5.1f}" for g in G),f"| {st.mean(st.mean(S[k][a]['eq']) for k in ks):5.1f} | {st.mean(st.mean(S[k][a]['cost']) for k in ks):6.0f} | {st.median(v):.2f} | wrong {st.mean(S[k][a]['wrong'] for k in ks):.1f}")
def con(name,f,sel): x=[f(S[k]) for k in S if sel(k)]; x and print(f'{name:66}',ci(x))
print('\nGenerations 1 to last (the ones that inherit), points of tasks solved, one value per lineage')
late=lambda A,a,m='pct':st.mean(A[a][m][1:])
grow=lambda A,a,b:(A[a]['pct'][-1]-A[b]['pct'][-1])-(A[a]['pct'][1]-A[b]['pct'][1])
have=lambda *n:[x for x in n if x in S[next(iter(S))]]
PAIRS=[('EVO2','EVOF','full engine - the same engine inheriting nothing'),('HAND','SHAPEF','finished inventions alone are inherited - nothing is'),('SHAPE','HAND','all finds inherited - finished inventions alone'),('EVO2','FRESH','full engine - learns without inheriting'),('EVO2','SHAPEF','full engine - same inventions, nothing inherited'),('EVO2','GUARD','full engine - adaptive inheritance without inventions'),('EVO2','ALL','full engine - static inheritance'),('SHAPE','SHAPEF','inventions with shape: inherited - not'),('SHAPE','ALL','inherit all: inventions with shape - none'),('SHAPE','INV','inventions: with shape - without'),('SHAPEF','FRESH','no inheritance: inventions with shape - none'),('EVO2','SHAPE','full engine - always use inventions'),('META2','EVO2','second order: inherited trust - trust restarts'),('GUARD','FRESH','adaptive inheritance - none'),('GUARD','ALL','adaptive - static inheritance'),('ALL','FRESH','static inheritance - none'),('TRUES','TRUE','ceiling: perfect finds, shape - none')]
PAIRS=[p for p in PAIRS if all(x in S[next(iter(S))] for x in p[:2])]
for w in W:
    s=lambda k:k[1]==w
    for a in have('FRESH','ALL','GUARD','SHAPEF','HAND','SHAPE','EVOF','EVO2'): con(f'{w}: {a} - never learns, equal work',lambda A:late(A,a)-late(A,a,'eq'),s)
    for a,b,t in PAIRS: con(f'{w}: {t}',lambda A:late(A,a)-late(A,b),s)
    for a,b in [p for p in (('EVO2','EVOF'),('HAND','SHAPEF'),('SHAPE','SHAPEF'),('ALL','FRESH')) if have(*p)==list(p)]: con(f'{w}: growth of {a} - {b}, generation 1 to last',lambda A:grow(A,a,b),s)
def ahead(A,B):
    '''tasks after which A has, for good, solved at least as many as B while having spent no more work (None: never)'''
    n=0; at=0; sa=sb=ua=ub=0
    for (ra,ca),(rb,cb) in zip(A,B):
        ua+=ca; ub+=cb
        for (o,u),(p,v) in zip(ra,rb):
            sa+=o==1; sb+=p==1; ua+=u; ub+=v; n+=1
            if sa<sb or ua>ub: at=n
    return None if at==n else at
print('\nBreak-even: tasks after which the first engine stays ahead for good on both tasks solved and total work (learning charged at the start of each generation); last = never within the lineage')
for w in W:
    for a,b in [p for p in (('EVO2','NEVER'),('EVO2','EVOF'),('SHAPE','NEVER'),('HAND','NEVER'),('ALL','NEVER')) if have(*p)==list(p)]:
        v=[]
        for key,A in R.items():
            if key[1]!=w: continue
            g=lambda x:[([(o if u<=L else 0,min(u,L)) for o,u in r],c) for _,(r,c) in sorted(A[x].items())]; v.append(ahead(g(a),g(b)))
        z=sorted(x if x is not None else float('inf') for x in v); print(f'{w:6} {a} v {b:7} median {z[len(z)//2]} | ahead for good in {sum(x is not None for x in v)} of {len(v)} lineages')
if have('EVO2','EVOF')==['EVO2','EVOF']:
    print('\nWhat inheriting adds in each generation (full engine - the same engine inheriting nothing)')
    for w in W:
        for g in range(len(next(iter(S.values()))['EVO2']['pct'])): con(f'{w}: generation {g}',lambda A:A['EVO2']['pct'][g]-A['EVOF']['pct'][g],lambda k:k[1]==w)
if 'EVO2' in have('EVO2'):
    print('\nIf learning were charged more: full engine - never learns at equal total work, all generations that inherit')
    for w in W:
        for m in (1,3,10,30):
            x=[st.mean(S[k]['EVO2']['pct'][g]-100*equal(R[k]['NEVER'][g][0],sum(u for _,u in r)+m*c)[0]/len(r) for g,(r,c) in sorted(R[k]['EVO2'].items()) if g) for k in S if k[1]==w]; x and print(f'{w:6} x{m:<3}',ci(x))
print('capped equal-work cases:',capped)
