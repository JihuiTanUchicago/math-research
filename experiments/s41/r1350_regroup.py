# Regrouping check (n = 7, exhaustive over W, K = all vertices, p = 1/2). For a DNF D of clique indicators and fixed W with D(W) = 0,
#   f_W(U) = D(W + E(U)) = OR_t [V_t(W) subset U],  V_t(W) = vertex set spanned by the missing pairs F_t(W) = E(X_t) - W,
# so the Moebius coefficient mu_W(U) = sum_{J : union_{t in J} V_t = U} (-1)^(|J|+1) (zero if D(W) = 1, except at the empty set).
# Window (signed, averaged): Win = E_W sum_{|U| > v_c} mu_W(U)   (= sum_{v > v_c} c_v [k]_v/[n]_v with k = n).
# One-sided quantities: H1 = sum_t Pr_W[D(W) = 0, |V_t| > v_c] (CID's missing-set part), A = E_W sum_{|U| > v_c} |mu_W(U)|,
#   M = E_W #{minimal V_t of size > v_c}, U2 = E_W #{pairs of minimal sets with union of size > v_c}.
import numpy as np, itertools, random
n=7; E=list(itertools.combinations(range(n),2)); Ne=len(E); idx={e:i for i,e in enumerate(E)}
rng=random.Random(1350)
def cmask(S): return sum(1<<idx[e] for e in itertools.combinations(sorted(S),2))
def vset(mask):
    s=0
    for b in range(Ne):
        if mask>>b&1: a,c=E[b]; s|=(1<<a)|(1<<c)
    return s
allU=list(range(1<<n)); pc=[bin(u).count('1') for u in allU]
for trial in range(6):
    xs=rng.choice([3,4]); terms=[cmask(rng.sample(range(n),xs)) for _ in range(rng.choice([3,6,12]))]
    vc=rng.choice([3,4])
    Win=H1=A=M=U2=0.0
    Wall=np.arange(1<<Ne,dtype=np.int64)
    alive=np.ones(1<<Ne,bool)
    for t in terms: alive&=((Wall&t)!=t)
    Wa=Wall[alive]
    cols=[]
    for t in terms:
        vs=np.zeros(len(Wa),dtype=np.int64)
        for b in range(Ne):
            if t>>b&1:
                a,c=E[b]; vs|=(((~Wa)>>b)&1)*((1<<a)|(1<<c))
        cols.append(vs)
    keys,counts=np.unique(np.stack(cols,1),axis=0,return_counts=True)
    for row,cnt in zip(keys,counts):
        wt=cnt*0.5**Ne
        V=sorted(set(int(x) for x in row))
        mins=[a for a in V if not any(b!=a and (b&a)==b for b in V)]
        fv=[1 if any((u&a)==a for a in mins) else 0 for u in allU]
        mu=list(fv)
        for i in range(n):
            for u in allU:
                if u>>i&1: mu[u]-=mu[u^(1<<i)]
        Win+=wt*sum(mu[u] for u in allU if pc[u]>vc)
        A+=wt*sum(abs(mu[u]) for u in allU if pc[u]>vc)
        H1+=wt*sum(1 for x in row if bin(int(x)).count('1')>vc)
        M+=wt*sum(1 for a in mins if bin(a).count('1')>vc)
        U2+=wt*sum(1 for a,b in itertools.combinations(mins,2) if bin(a|b).count('1')>vc and bin(a).count('1')<=vc and bin(b).count('1')<=vc)
    print(f"terms={len(terms)} x {xs}-cliques, v_c={vc}: window={Win:+.4f}  |mu| sum A={A:.4f}  H1 (CID single missing sets)={H1:.4f}  minimal-large M={M:.4f}  pair-unions U2={U2:.4f}  |window|<=H1+U2: {abs(Win)<=H1+U2+1e-12}")
