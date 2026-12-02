# R130 construction check: for (G,t) and eps, build S = T_G (+) <m> (+) zero padding in format n x n x n with
# sr(S) = VC(G) + m (slice covering, Sawin-Tao) and threshold ceil((1-eps) n) = t + 1 + m.
import math, random, sys
from fractions import Fraction
sys.path.insert(0,'.')
from r625_srasym import tau
def construct(n0,t,eps):
    m=0
    while m+t+1 < math.ceil((1-eps)*(n0+m)): m+=1
    z=0
    while math.ceil((1-eps)*(n0+m+z)) < m+t+1: z+=1
    n=n0+m+z
    return m,z,n
random.seed(632); ok=tot=0
for trial in range(30):
    nv=random.randint(4,8); col=[random.randrange(3) for _ in range(nv)]
    G=[(u,v) for u in range(nv) for v in range(u+1,nv) if col[u]!=col[v] and random.random()<0.5]
    if not G: continue
    vc=tau(G,nv)
    parts=[sum(1 for v in range(nv) if col[v]==c) + sum(1 for (u,v) in G if 3-col[u]-col[v]==c) for c in range(3)]
    n0=max(parts)
    for eps in [Fraction(1,2),Fraction(1,5),Fraction(1,10)]:
        for t in [vc-1,vc]:
            if t<0: continue
            m,z,n=construct(n0,t,eps)
            thr=math.ceil((1-eps)*n)
            # hypergraph of S: graph-tensor cells + m disjoint diagonal cells; tau = VC + m
            E=[]; 
            for i,(u,v) in enumerate(G):
                e=[None]*3; e[col[u]]=('g',u); e[col[v]]=('g',v); e[3-col[u]-col[v]]=('p',i); E.append(tuple(e))
            for j in range(m): E.append((('d',j),('d',j),('d',j)))
            ids={}; Ei=[tuple(ids.setdefault((f,x),len(ids)) for f,x in enumerate(e)) for e in E]
            sr=tau(Ei,len(ids))
            good = (sr==vc+m) and (thr==t+1+m) and ((sr>=thr)==(vc>t))
            tot+=1; ok+=good
print(f"PASS {ok}/{tot}")
# largeness: log_q of fraction of n x n x n tensors with sr <= (1-eps) n is at most n*log_q(3) + r(n+n^2) - n^3
for n in [10,50,200]:
    r=int(0.9*n); print(n, "log_q fraction bound (q=2):", round(n*math.log2(3)+r*(n+n*n)-n**3,1))
