"""The knowledge genome: one record for every operation the engine invented, with its whole history. Nothing is deleted: a retired invention keeps its record.
usage: genome.py TASKS ARM raw files... > genome.jsonl"""
import sys,json,collections
from check import rd
arm=sys.argv[2]; B={}; R=collections.defaultdict(dict)
for l in rd(sys.argv[1]):
    x=l.rstrip('\n').split('\t')
    if x[0]=='B': B[int(x[1]),x[2],int(x[3]),int(x[4])]=[b for b in x[5].split(',') if b]
for f in sys.argv[3:]:
    for l in rd(f):
        x=l.rstrip('\n').split('\t')
        if x[4]==arm: R[int(x[1]),x[2],int(x[3])][int(x[5])]=([t.split(':') for t in x[7].split()],int(x[6]),[m for m in (x[9] if len(x)>9 else '').split(',') if m])
tot=collections.Counter()
for (d,w,s),G in sorted(R.items()):
    I={}
    for k in sorted(G):
        rows,cost,mac=G[k]
        for m in mac:
            if m not in I: I[m]=dict(id=f'{d}-{w}-{s}-{m}',domain=d,world=w,lineage=s,steps=m,born=k,held=[],parts=sorted((p for p in I if p in m),key=len),uses={},right={},true_block=None)
            I[m]['held'].append(k)
        for m,r in I.items():
            u=[o for o,_,p in rows if m in p and o!='0']; r['uses'][k]=len(u); r['right'][k]=u.count('1')
            if any(m==b for b in B.get((d,w,s,k),[])): r['true_block']='whole'
            elif r['true_block'] is None and any(m in b for b in B.get((d,w,s,k),[])): r['true_block']='part'
    last=max(G)
    for r in I.values():
        h=r['held']; r['inherited_by']=[k for k in h if k>r['born']]; r['status']='active' if last in h else f'retired after generation {h[-1]}'; r['reused_later']=sum(v for k,v in r['right'].items() if k>r['born']); print(json.dumps(r))
        tot['inventions']+=1; tot['whole hidden block']+=r['true_block']=='whole'; tot['part of a hidden block']+=r['true_block']=='part'; tot['passed on']+=bool(r['inherited_by']); tot['built from earlier inventions']+=bool(r['parts']); tot['retired']+=r['status']!='active'; tot['right answers containing one, in later generations']+=r['reused_later']
print(json.dumps(dict(summary=dict(tot))),file=sys.stderr)
