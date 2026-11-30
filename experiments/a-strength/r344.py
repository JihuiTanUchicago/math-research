# r344.py: sample pairs (F,G),(F',G') of quadrics on n variables with FG + F'G' = 0 (rank-4 kernel lifts of mu when independent)
# and print invariants: rank of the span, bivector ranks, whether P = FG is zero, support dimensions.
import sys,random
from itertools import combinations
import pycryptosat
ARGV344=sys.argv[1:]
n=int(ARGV344[0]); NS=int(ARGV344[1]); seed=int(ARGV344[2]); nx=int(ARGV344[3]) if len(ARGV344)>3 else 25
pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
rnd=random.Random(seed)
def rank(vs):
    b=[]
    for v in vs:
        for w in b: v=min(v,v^w)
        if v: b.append(v)
    return len(b)
def supp(masks):   # dimension of the smallest subspace M with all quadrics in Lambda^2 M (span of all contractions)
    rows=[]
    for Fm in masks:
        r=[0]*n
        for i,(u,v) in enumerate(pairs):
            if Fm>>i&1: r[u]^=1<<v; r[v]^=1<<u
        rows+=r
    return rank(rows)
def mul(Fm,Gm):
    acc=set()
    for i,(u,v) in enumerate(pairs):
        if Fm>>i&1:
            for j,(s,w) in enumerate(pairs):
                if Gm>>j&1 and len({u,v,s,w})==4: acc^={frozenset((u,v,s,w))}
    return acc
seen={}
for trial in range(NS):
    S=pycryptosat.Solver(threads=1,time_limit=30); nv=[0]
    def new(): nv[0]+=1; return nv[0]
    X=[[new() for _ in range(m)] for _ in range(4)]    # F, G, F', G'
    def AND(x,y):
        z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); return z
    for T in combinations(range(n),4):
        a,b,c,d=T; ts=[]
        for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            i,j=pix[P],pix[P2]
            for (f,g) in ((0,1),(2,3)): ts.append(AND(X[f][i],X[g][j])); ts.append(AND(X[f][j],X[g][i]))
        S.add_xor_clause(ts,False)
    allv=[v for r in X for v in r]
    for _ in range(nx): S.add_xor_clause(rnd.sample(allv,rnd.randint(2,5)),rnd.random()<0.5)
    sat,sol=S.solve()
    if not sat: continue
    M=[sum(1<<i for i in range(m) if sol[X[f][i]]) for f in range(4)]
    if rank(M)<4: continue
    P=mul(M[0],M[1])
    key=(supp(M),tuple(sorted(supp([x]) for x in M)),len(P)>0,len(set().union(*P)) if P else 0, min(supp([sum(M[i] for i in range(4) if c>>i&1 and 1) if False else __import__('functools').reduce(lambda a,b:a^b,[M[i] for i in range(4) if c>>i&1])]) for c in range(1,16)))
    seen[key]=seen.get(key,0)+1
for k,v in sorted(seen.items()): print('support(U4)=%d ranks=%s P!=0:%s vars(P)=%d min rank in span=%d'%k,' x',v)
