# Round 1238: exact star excess SX and measure change MC of Lemma VB (R303) by enumeration, n = 6 (15 pairs).
# Planted: K_s vertex rate s, Y = W + E(K_s), W ~ G(6, p'). Random: product measure rate q(s) = p' + (1-p') s^2.
# Identity: F(a) - G(a) = int_0^a sum_v (E Delta_v - s sum_u E I_uv) ds = int sum_v SX_v + int sum_v MC_v.
import numpy as np, itertools, math
n=6; pairs=list(itertools.combinations(range(n),2)); P=len(pairs); idx={e:i for i,e in enumerate(pairs)}
X=np.arange(1<<P,dtype=np.int64); pc=np.array([bin(x).count('1') for x in range(1<<P)])
def emask(K):
    m=0
    for u,v in itertools.combinations(sorted(K),2): m|=1<<idx[(u,v)]
    return m
starbits={v:[idx[tuple(sorted((u,v)))] for u in range(n) if u!=v] for v in range(n)}
adj_cache=None
def degs(x):
    d=np.zeros((len(x),n),dtype=np.int64)
    for i,(u,v) in enumerate(pairs):
        b=(x>>i)&1; d[:,u]+=b; d[:,v]+=b
    return d
D=degs(X)
def has_clique(r):
    out=np.zeros(len(X),dtype=bool)
    for S in itertools.combinations(range(n),r):
        m=emask(S); out|=(X&m)==m
    return out
rng=np.random.default_rng(1238)
def rand_dnf(T,lo,hi):
    terms=[]
    for _ in range(T):
        sz=rng.integers(lo,hi+1); es=rng.choice(P,sz,replace=False); terms.append(sum(1<<int(e) for e in es))
    out=np.zeros(len(X),dtype=bool)
    for t in terms: out|=(X&t)==t
    return out
funcs={'maxdeg>=4':(D.max(1)>=4),'maxdeg>=5':(D.max(1)>=5),'triangle':has_clique(3),'K4':has_clique(4),
       'dnf A':rand_dnf(5,2,4),'dnf B':rand_dnf(10,3,5),'dnf C':rand_dnf(3,2,3)}
p=0.4; a=0.5; q2=a*a; pp=(p-q2)/(1-q2)
wW=pp**pc*(1-pp)**(P-pc)
Ks=[K for r in range(n+1) for K in itertools.combinations(range(n),r)]
gx,gw=np.polynomial.legendre.leggauss(30); ss=a*(gx+1)/2; sw=a*gw/2
out=[]
for name,m in funcs.items():
    m=m.astype(np.float64)
    # per-K precomputation
    A={};Dv={};IK={}
    for K in Ks:
        EK=emask(K); Y=X|EK
        A[K]=wW@m[Y]
        for v in range(n):
            Kp=tuple(sorted(set(K)|{v})); Km=tuple(sorted(set(K)-{v}))
            Dv[(K,v)]=wW@(m[X|emask(Kp)]-m[X|emask(Km)])
        for i in range(P):
            IK[(K,i)]=wW@(m[Y|(1<<i)]-m[Y&~(1<<i)])
    # random side: E I_e under product measure rate q, via popcount histograms over the other 14 pairs
    H={}
    for i in range(P):
        mask=~(1<<i); base=X[(X>>i)&1==0]
        diff=m[base|(1<<i)]-m[base]; c=pc[base]
        H[i]=np.bincount(c,weights=diff,minlength=P)
    def EI(i,q): c=np.arange(P); return float(np.sum(H[i]*q**c*(1-q)**(P-1-c)))
    def piK(K,s): return s**len(K)*(1-s)**(n-len(K))
    def F(s): return sum(piK(K,s)*A[K] for K in Ks)
    def G(s):
        q=pp+(1-pp)*s*s; return float(np.sum(m*q**pc*(1-q)**(P-pc)))
    SX=0.0; MC=0.0
    for s,w in zip(ss,sw):
        q=pp+(1-pp)*s*s
        EDv=np.array([sum(piK(K,s)*Dv[(K,v)] for K in Ks) for v in range(n)])
        EIK=np.array([sum(piK(K,s)*IK[(K,i)] for K in Ks) for i in range(P)])
        EIr=np.array([EI(i,q) for i in range(P)])
        for v in range(n):
            sumIK=sum(EIK[i] for i in starbits[v]); sumIr=sum(EIr[i] for i in starbits[v])
            c1=1-pp; SX+=w*(EDv[v]-s*c1*sumIK); MC+=w*(s*c1*sumIK-s*c1*sumIr)
    tot=F(a)-G(a)
    line=f"{name}: F(a)-G(a)={tot:+.6f}; int sum SX={SX:+.6f}; int sum MC={MC:+.6f}; SX+MC={SX+MC:+.6f} (identity error {SX+MC-tot:+.1e}); Pr_random[m]={G(a):.4f}"
    out.append(line); print(line,flush=True)
open('experiments/s41/r1238_out.txt','w').write(f"n={n} p={p} a={a} p'={pp:.4f}\n"+"\n".join(out)+"\n")
