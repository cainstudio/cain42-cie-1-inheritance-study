"""Does inheritance help find something NEW? In DRIFT worlds one hidden block is replaced each generation, and no version inherited it.
Counts, for each lineage, how many of the 7 new blocks stand whole among the operations an engine newly invented (not held a generation earlier) by the end of the generation that introduced them. usage: discover.py BLOCKS raw files..."""
import sys,collections
from check import rd
def load(blocks,files):
    B={}; M=collections.defaultdict(dict)
    for l in rd(blocks):
        x=l.rstrip('\n').split('\t')
        if x[0]=='B': B[int(x[1]),x[2],int(x[3]),int(x[4])]=[b for b in x[5].split(',') if b]
    for f in files:
        for l in rd(f):
            x=l.rstrip('\n').split('\t')
            if x[2]=='DRIFT' and x[4] in('SHAPEF','SHAPE','EVOF','EVO2','META2','HAND'): M[int(x[1]),int(x[3])][x[4],int(x[5])]=((x[9] if len(x)>9 else '').split(','),int(x[6])+sum(int(t.split(':')[1]) for t in x[7].split()))
    out={}
    for (d,s),A in M.items():
        r=collections.Counter(); w=collections.Counter(); c=collections.Counter()
        for (a,k),(mac,work) in A.items():
            if k==0: continue
            new=set(B[d,'DRIFT',s,k])-set(B[d,'DRIFT',s,k-1]); mac=set(mac)-{''}; before=set(A[a,k-1][0]); r[a]+=len(new&(mac-before)); w[a]+=work; c[a]+=len(mac-before)
        out[d,s]={a:(r[a],w[a],c[a]) for a in w}
    return out
if __name__=='__main__':
    o=load(sys.argv[1],sys.argv[2:]); n=len(o)
    for a in [a for a in ('SHAPEF','HAND','SHAPE','EVOF','EVO2','META2') if a in next(iter(o.values()))]: c=sum(v[a][2] for v in o.values()); f=sum(v[a][0] for v in o.values()); w=sum(v[a][1] for v in o.values()); print(f'{a:7} new blocks found whole: {f} of {7*n} | {1e6*f/w:.2f} per million units of work | {c} new inventions made')
