# Lemma RMI (R340) check: for monotone g on the pairs of [n], W ~ G(n,p),
#   M_u = E[#repairs U, |U| = u ; g(W) = 0] <= (1-p) (1+1/p)^(C(u,2)-1) C(n-2,u-2) I_p(g)   (repairs: g(W+E(U)) = 1)
# with equality at u = 2. Also reports the count of minimal repairs.
import itertools, math
n=6; pairs=list(itertools.combinations(range(n),2)); N=len(pairs); idx={e:i for i,e in enumerate(pairs)}
def deg(m,v): return sum((m>>idx[tuple(sorted((v,w)))])&1 for w in range(n) if w!=v)
def tri(m): return any((m>>idx[(a,b)])&1 and (m>>idx[(a,c)])&1 and (m>>idx[(b,c)])&1 for a,b,c in itertools.combinations(range(n),3))
fams={
 'threshold>=8': lambda m: bin(m).count('1')>=8,
 'triangle': tri,
 'maxdeg>=4': lambda m: max(deg(m,v) for v in range(n))>=4,
 'two-stars(deg>=3 at >=2 vertices)': lambda m: sum(deg(m,v)>=3 for v in range(n))>=2,
}
EU={}
for u in range(2,n+1):
    EU[u]=[]
    for U in itertools.combinations(range(n),u):
        mask=0
        for e in itertools.combinations(U,2): mask|=1<<idx[e]
        EU[u].append((frozenset(U),mask))
for p in [0.3,0.5]:
  for name,g in fams.items():
    G=[g(m) for m in range(1<<N)]
    w=[p**bin(m).count('1')*(1-p)**(N-bin(m).count('1')) for m in range(1<<N)]
    I=sum(w[m] for m in range(1<<N) for i in range(N) if G[m|(1<<i)]!=G[m&~(1<<i)])/1.0
    # I computed as sum_e Pr[pivotal] (each m counted once per e)
    out=[]
    for u in range(2,5):
        Mall=0.0; Mmin=0.0
        for m in range(1<<N):
            if G[m]: continue
            reps=[U for U,mk in EU[u] if G[m|mk]]
            Mall+=w[m]*len(reps)
            for U in reps:
                ok=True
                for u2 in range(2,u):
                    for U2,mk2 in EU[u2]:
                        if U2<U and G[m|mk2]: ok=False;break
                    if not ok: break
                if ok: Mmin+=w[m]
        bound=(1-p)*(1+1/p)**(math.comb(u,2)-1)*math.comb(n-2,u-2)*I
        out.append(f"u={u}: all={Mall:.4g} minimal={Mmin:.4g} bound={bound:.4g}")
    print(f"p={p} {name}: I={I:.4g}; "+"; ".join(out))
