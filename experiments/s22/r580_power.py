# Explicit tensor T (path with 4 edges): sr = GR = 2, but induced matchings in T^{(x)n}
import itertools, sys
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
E=[('v0','v1','p01'),('p12','v1','v2'),('v3','p23','v2'),('v3','v4','p34')]
def power(n): return [tuple(tuple(e[i] for e in combo) for i in range(3)) for combo in itertools.product(E,repeat=n)]
def max_induced_matching(S):
    # var per support element; selected must pairwise differ in all coords; induced: no unselected element whose 3 coords each used by selected ones
    m=len(S); best=0; idx={s:i+1 for i,s in enumerate(S)}
    for k in range(1,m+1):
        cl=[]
        for a,b in itertools.combinations(range(m),2):
            if any(S[a][i]==S[b][i] for i in range(3)): cl.append([-(a+1),-(b+1)])
        # induced: for each element t, if t not selected, it must not have all 3 coords covered by selected elements
        # coordinates covered: coordinate value c in part i covered iff some selected s has s[i]==c
        top=m; covar={}
        for t in range(m):
            for i in range(3):
                key=(i,S[t][i])
                if key not in covar:
                    top+=1; covar[key]=top; holders=[s+1 for s in range(m) if S[s][i]==S[t][i]]
                    cl.append([-top]+holders); [cl.append([top,-h]) for h in holders]
            cl.append([t+1]+[-covar[(i,S[t][i])] for i in range(3)])
        card=CardEnc.atleast(list(range(1,m+1)),bound=k,top_id=top,encoding=EncType.seqcounter)
        with Cadical153(bootstrap_with=cl+card.clauses) as s:
            if s.solve(): best=k
            else: break
    return best
for n in [1,2,3]:
    S=power(n); r=max_induced_matching(S); print(f"n={n}: |supp|={len(S)}, max induced matching {r}, (GR(T))^n = {2**n}, Q~^n = {2**(1.5*n):.2f}", flush=True)
