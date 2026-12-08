# Round 1425: first discarded union in the chain detector (triangles of V in lexicographic order).
# With V = K: the only error on the chain is at the first gate j* whose prefix union exceeds L2; its error
# D = [U clique] AND [T clique] (U = prefix union, |U| <= L2; T = next triangle). Not X-side unless both
# present in X; then minimal switching set = vertices covered by the X-missing edges of H = E(U) cup E(T);
# large iff these cover all of W = U cup T. Exact: P[large] = sum_(S subset W) (-1)^|S| p^(e_H(S)) minus
# P[X-side] = p^|E(H)|; small = rest. Also Monte Carlo with Y having K as its only k-clique.
import itertools, random, sys
from math import comb, log
sys.path.insert(0,'experiments/s41')
from r1418_cert import plant, kcl, isclq
def first_gate(k,L2):
    tris=list(itertools.combinations(range(k),3)); U=set(tris[0])
    for T in tris[1:]:
        if len(U|set(T))>L2: return U,set(T)
        U|=set(T)
    return None
def exact(k,L2,p):
    fg=first_gate(k,L2)
    if fg is None: return None
    U,T=fg; W=sorted(U|T)
    H={e for e in itertools.combinations(sorted(U),2)}|{e for e in itertools.combinations(sorted(T),2)}
    tot=0.0
    for r in range(len(W)+1):
        for S in itertools.combinations(W,r):
            S=set(S); e=sum(1 for (a,b) in H if a in S or b in S)
            tot+=(-1)**r*p**e
    xside=p**len(H)
    large=tot   # all vertices covered (impossible if no edge missing, so X-side excluded automatically)
    return len(W),len(H),xside,large,1-large-xside
def mc(n,k,L2,samples,seed=97):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    U,T=first_gate(k,L2); H={e for e in itertools.combinations(sorted(U),2)}|{e for e in itertools.combinations(sorted(T),2)}
    c={'X':0,'small':0,'large':0}; cnt=0; tries=0
    while cnt<samples and tries<30*samples:
        tries+=1
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        if kcl(adj,n,k): continue
        K=sorted(rnd.sample(range(n),k)); Y=plant(adj,K)
        if len(kcl(Y,n,k))!=1: continue
        cnt+=1
        miss=[(K[a],K[b]) for (a,b) in H if not (adj[K[a]]>>K[b])&1]
        if not miss: c['X']+=1; continue
        cov={x for e in miss for x in e}
        c['large' if len(cov)>L2 else 'small']+=1
    return p,cnt,{x:round(v/max(cnt,1),3) for x,v in c.items()}
print("exact (V = K): k L2 p |W| |E(H)| P[X-side] P[large] P[small]")
for k,L2 in [(5,3),(5,4),(6,3),(6,4),(6,5)]:
    for p in (0.43,0.34,0.20,0.135):
        W,E,x,lg,sm=exact(k,L2,p)
        print(k,L2,p,W,E,round(x,4),round(lg,4),round(sm,4))
print("asymptotic k = ln n, L2 = k/2 (p -> about 0.135-0.145):")
for k in (12,16,20,30,44):
    L2=k//2
    r=exact(k,L2,0.14)
    print(" k",k,"L2",L2,"|W|",r[0],"P[large]",round(r[3],4),"P[small]",round(r[4],4),"P[X]",r[2])
print("Monte Carlo, Y with K as its only k-clique: n k L2 p samples shares")
for n,k in [(24,5),(32,5),(48,5),(32,6),(48,6)]:
    for L2 in (3,4):
        p,c,s=mc(n,k,L2,200)
        print(n,k,L2,round(p,3),c,s,"exact large",round(exact(k,L2,p)[3],3))
        sys.stdout.flush()
