"""Independent check of the raw results. Shares no code with engine.cpp: every operation is written again here, in Python.
usage: check.py TASKS RAW     TASKS comes from 'DUMP=1 ./engine ...' and lists every task and hidden block.
Checks, for every answer of every version: the program reproduces all 4 shown examples, its hidden-example verdict is right, and the recorded work is within the limit."""
import sys,gzip,collections
q=lambda x:max(-99,min(99,x)); rot=lambda v:v[1:]+v[:1]; uniq=lambda v:tuple(dict.fromkeys(v))
def psum(v):
    s=0;r=[]
    for x in v: s+=x; s_=q(s); r.append(s_)
    return tuple(r)
def swap2(v):
    v=list(v)
    for i in range(0,len(v)-1,2): v[i],v[i+1]=v[i+1],v[i]
    return tuple(v)
SEQ=[lambda v:v[::-1],lambda v:tuple(sorted(v)),lambda v:tuple(-x for x in v),lambda v:tuple(abs(x) for x in v),lambda v:tuple(q(x+1) for x in v),lambda v:tuple(q(x-1) for x in v),lambda v:tuple(q(2*x) for x in v),lambda v:tuple(x//2 for x in v),
 lambda v:v[1:],lambda v:v[:-1],psum,lambda v:tuple(q(b-a) for a,b in zip(v,v[1:])),lambda v:tuple(x for x in v if x%2==0),lambda v:tuple(x for x in v if x>0),uniq,rot,lambda v:tuple(x%5 for x in v),lambda v:(v+v)[:12],lambda v:v[::2],lambda v:tuple(q(x*x) for x in v)]
WORD=[lambda v:v[::-1],lambda v:tuple(sorted(v)),lambda v:tuple(sorted(v,reverse=True)),uniq,rot,lambda v:v[-1:]+v[:-1],lambda v:v[1:],lambda v:v[:-1],lambda v:(v+v)[:12],lambda v:v[::2],lambda v:v if len(v)<2 else v[-1:]+v[1:-1]+v[:1],
 lambda v:tuple((x+1)%8 for x in v),lambda v:tuple((x-1)%8 for x in v),lambda v:tuple(x for x in v if x%4),lambda v:tuple(x for i,x in enumerate(v) if i==0 or v[i-1]!=x),lambda v:(v+v[::-1])[:12],swap2,lambda v:tuple(x for x in v if x>=4),lambda v:v[:(len(v)+1)//2],lambda v:v[len(v)//2:]]
def grid(f):
    def g(v):
        at=lambda y,x:v[4*y+x] if 0<=y<4 and 0<=x<4 else 0
        return tuple(f(at,y,x) for y in range(4) for x in range(4))
    return g
edge=lambda y,x:y in(0,3) or x in(0,3)
def fall(v):
    c=[[v[4*y+x] for y in range(4) if v[4*y+x]] for x in range(4)]; c=[[0]*(4-len(k))+k for k in c]
    return tuple(c[x][y] for y in range(4) for x in range(4))
GRID=[grid(lambda a,y,x:a(3-x,y)),grid(lambda a,y,x:a(y,3-x)),grid(lambda a,y,x:a(3-y,x)),grid(lambda a,y,x:a(x,y)),grid(lambda a,y,x:a(y,x+1)),grid(lambda a,y,x:a(y,x-1)),grid(lambda a,y,x:a(y+1,x)),grid(lambda a,y,x:a(y-1,x)),
 lambda v:tuple(x and x%3+1 for x in v),lambda v:tuple({1:2,2:1}.get(x,x) for x in v),lambda v:tuple(int(not x) for x in v),grid(lambda a,y,x:max(a(y,x),a(y,3-x))),grid(lambda a,y,x:max(a(y,x),a(3-y,x))),grid(lambda a,y,x:0 if edge(y,x) else a(y,x)),grid(lambda a,y,x:a(y,x) if edge(y,x) else 0),
 lambda v:tuple(0 if x==3 else x for x in v),grid(lambda a,y,x:a(y,x) if a(y,x) and not(a(y-1,x) and a(y+1,x) and a(y,x-1) and a(y,x+1)) else 0),grid(lambda a,y,x:a(y,x) or max(a(y,x-1),a(y-1,x))),fall,lambda v:sum((tuple(sorted(v[i:i+4])) for i in range(0,16,4)),())]
OPS=[SEQ,WORD,GRID]
def run(d,p,v):
    for c in p: v=OPS[d][ord(c)-97](v)
    return v
def rd(f): return gzip.open(f,'rt') if f.endswith('.gz') else open(f)
def tasks(f):
    T={}
    for l in rd(f):
        x=l.rstrip('\n').split('\t')
        if x[0]=='T': T[int(x[1]),x[2],int(x[3]),int(x[4]),int(x[5])]=(x[6],[tuple(tuple(map(int,s.split(','))) if s else () for s in e.split('>')) for e in x[7].split('|')])
    return T
if __name__=='__main__':
    T=tasks(sys.argv[1]); n=collections.Counter(); LIMIT=int(sys.argv[3]) if len(sys.argv)>3 else 12000; MULT=3
    for (d,*_),(c,E) in T.items(): n['tasks']+=1; n['task disagrees with its own hidden program']+=any(run(d,c,a)!=b for a,b in E)
    for l in rd(sys.argv[2]):
        x=l.rstrip('\n').split('\t'); d,w,s,arm,k=int(x[1]),x[2],int(x[3]),x[4],int(x[5])
        for i,t in enumerate(x[7].split()):
            o,u,p=t.split(':'); E=T[d,w,s,k,i][1]; n['answers']+=1; n['work over the limit']+=int(u)>LIMIT*(MULT if arm=='NEVER' else 1)
            if o=='0': continue
            n['programs rerun']+=1; ok=[run(d,p,a)==b for a,b in E]; n['shown examples not reproduced']+=not all(ok[:4]); n['verdict wrong']+=(1 if all(ok[4:]) else -1)!=int(o)
    for k,v in sorted(n.items()): print(f'{k}: {v}')
    bad=sum(v for k,v in n.items() if k.split()[0] in('task','work','shown','verdict')); print('PASS' if not bad else 'FAIL'); sys.exit(bool(bad))
