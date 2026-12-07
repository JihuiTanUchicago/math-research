# Round 1412: correlation factor gamma for two leaves f, g (l-clique ORs over m-sets overlapping in o vertices).
# gamma_emp = P[f(X), g switches] / (P[f(X)] P[g switches]); Janson-type bound (Lemma GAMMA):
# P[f(X), g sw] <= nu_g P[f] P[g sw] + Delta_fg, nu_g = E[#switching terms of g | g sw],
# Delta_fg = sum over terms S of f, T of g sharing an edge of P[S in X, T completes, g off in X] (estimated).
import random, itertools, sys
from math import comb
def isclq(T,adj): return all(adj[T[i]]>>T[j]&1 for i in range(len(T)) for j in range(i+1,len(T)))
def plant(adj,K):
    Y=adj[:]
    for u in K:
        for v in K:
            if u!=v: Y[u]|=1<<v
    return Y
def share_edge(S,T): return len(set(S)&set(T))>=2
def run(n,k,l,o,samples,seed=41,target=0.4):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<target and 2*(m+1)-o<=n: m+=1
    V=list(range(n)); rnd.shuffle(V)
    Uf=V[:m]; Ug=V[m-o:2*m-o]
    Tf=list(itertools.combinations(Uf,l)); Tg=list(itertools.combinations(Ug,l))
    near=[[i for i,S in enumerate(Tf) if share_edge(S,T)] for T in Tg]
    cf=cg=cfg=0; nsw=0; delta=0
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        fX=[isclq(S,adj) for S in Tf]; f=any(fX)
        gX=any(isclq(T,adj) for T in Tg)
        sw=[j for j,T in enumerate(Tg) if (not gX) and isclq(T,Y)]
        g=len(sw)>0
        cf+=f; cg+=g; cfg+=f and g; nsw+=len(sw)
        for j in sw: delta+=any(fX[i] for i in near[j])
    Pf=cf/samples; Pg=cg/samples; Pfg=cfg/samples
    nu=nsw/max(cg,1); D=delta/samples
    gam=Pfg/max(Pf*Pg,1e-12); bnd=(nu*Pf*Pg+D)/max(Pf*Pg,1e-12)
    return p,m,Pf,Pg,Pfg,gam,nu,D,bnd
print("n k o m P[f] P[g sw] P[f,g sw] gamma_emp nu_g Delta bound/(PfPg)")
for n,k in [(24,5),(32,5),(24,6),(32,6)]:
    for o in (0,1,2,3):
        p,m,Pf,Pg,Pfg,gam,nu,D,b=run(n,k,3,o,20000 if n==24 else 12000)
        print(f"{n} {k} {o} {m} {Pf:.3f} {Pg:.4f} {Pfg:.4f} {gam:.2f} {nu:.2f} {D:.4f} {b:.2f}")
        sys.stdout.flush()
