# Round 1448: Janson's inequality for mixed conjunctions (edges present / absent), exact on product space,
# with the corrected term Delta/(1-mu); plus the near-duplicate family where Delta/mu = Theta(S).
import random, itertools, math
random.seed(1448)
def run(nv,p,S,maxlit,trials):
    worst=0; viol_plain=0
    for t in range(trials):
        G=[]
        for _ in range(S):
            sz=random.randint(1,maxlit); vs=random.sample(range(nv),sz)
            G.append({v:random.random()<0.6 for v in vs})   # True: present, False: absent
        def pr(lits):
            r=1.0
            for v,b in lits.items(): r*= p if b else 1-p
            return r
        mu=sum(pr(g) for g in G)
        if mu>=0.9: continue
        Delta=0.0
        for i in range(S):
            for j in range(i):
                if set(G[i])&set(G[j]):
                    if any(G[i][v]!=G[j][v] for v in set(G[i])&set(G[j])): continue
                    Delta+=pr({**G[i],**G[j]})
        none=0.0
        for x in itertools.product([0,1],repeat=nv):
            if not any(all(x[v]==b for v,b in g.items()) for g in G):
                none+=math.prod(p if xi else 1-p for xi in x)
        plain=math.exp(-mu+Delta); corr=math.exp(-mu+Delta/(1-mu))
        if none>plain+1e-12: viol_plain+=1
        worst=max(worst,none/corr)
    print(f"nv={nv} p={p} S={S}: max P[none]/exp(-mu+Delta/(1-mu)) = {worst:.4f}; violations of plain Janson exp(-mu+Delta): {viol_plain}/{trials}")
run(12,0.1353,6,4,300); run(12,0.3,8,3,300); run(14,0.1353,10,5,150)
# near-duplicate family: N_i = (N0 minus e_i) plus e'_i, |N0| = s; Lambda = Delta/mu
p=math.exp(-2)
for S in [10,100,1000]:
    s=200
    lam=(S-1)*(1-p)**2   # given g_i, g_j needs e_i and e'_j absent
    print(f"near-duplicate family S={S}, |N|={s}: Delta/mu = (S-1)(1-p)^2 = {lam:.1f}")
