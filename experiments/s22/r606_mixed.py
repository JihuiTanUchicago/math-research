# Mixed-free-factor bound: Q(T) <= B(T) = max q such that for EVERY split (q1,q2,q3) of q a configuration exists:
# q support elements with class labels (q_c of class c), coordinate f values pairwise distinct among elements of classes != f.
import random, itertools, numpy as np, networkx as nx
from scipy.optimize import milp, LinearConstraint, Bounds
exec(open('r580_asym.py').read().split('# sanity')[0])
def feasible(S,split):
    m=len(S); nv=3*m; A=[]; lo=[]; hi=[]
    for c in range(3):
        row=np.zeros(nv); row[c*m:(c+1)*m]=1; A.append(row); lo.append(split[c]); hi.append(split[c])
    for f in range(3):
        for w in {s[f] for s in S}:
            row=np.zeros(nv)
            for idx,s in enumerate(S):
                if s[f]==w:
                    for c in range(3):
                        if c!=f: row[c*m+idx]=1
            A.append(row); lo.append(0); hi.append(1)
    for idx in range(m):
        row=np.zeros(nv); row[[idx,m+idx,2*m+idx]]=1; A.append(row); lo.append(0); hi.append(1)
    res=milp(np.zeros(nv),constraints=LinearConstraint(np.array(A),lo,hi),integrality=np.ones(nv),bounds=Bounds(0,1))
    return res.status==0
def B(S,qmax):
    best=0
    for q in range(1,qmax+1):
        if all(feasible(S,(a,b,q-a-b)) for a in range(q+1) for b in range(q+1-a)): best=q
        else: break
    return best
def mf(T,f):
    others=[i for i in range(3) if i!=f]; G=nx.Graph()
    for s in T: G.add_edge(('L',s[others[0]]),('R',s[others[1]]))
    return len(nx.max_weight_matching(G,maxcardinality=True))
rng=random.Random(1); cnt={'B=nu':0,'B>nu':0}; worst=None
for t in range(120):
    n_per=rng.randint(2,5); parts,E=graph(n_per,3,rng.randrange(10**6))
    if not E: continue
    T=support(parts,E); v=nu(E); m=min(mf(T,f) for f in range(3)); b=B(T,m)
    if b==v: cnt['B=nu']+=1
    else:
        cnt['B>nu']+=1
        if worst is None or len(E)<len(worst[1]): worst=(parts,E,v,b,m)
print(cnt); print("example with B>nu:",worst)
