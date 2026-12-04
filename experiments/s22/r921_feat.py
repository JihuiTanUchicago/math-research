# Round 921: per-group features in the 36 two-cell acyclic hard cases (r921_cases.pkl), F2.
import pickle, itertools, numpy as np
from collections import Counter
exec(open('r701_K.py').read().split('rng = random.Random')[0].split('from r698_pure import model')[1])  # rank2
CASES=pickle.load(open('r921_cases.pkl','rb')); st=Counter()
def nu_forest(cells):
    # max matching of a bipartite forest given as cells (b,c) via brute force on small sizes
    best=0
    for k in range(len(cells),0,-1):
        for S in itertools.combinations(cells,k):
            if len({x[1] for x in S})==k and len({x[2] for x in S})==k: return k
    return 0
for (H,dims,A,B,C,kap,dele) in CASES:
    d=dims[0]; r=A.shape[0]
    M=[]
    for p in range(d):
        T=np.zeros((dims[1],dims[2]),dtype=int)
        for x in H:
            if x[0]==p: T[x[1],x[2]]=1
        M.append((B@T@C.T)%2)
    off=[m*(1-np.eye(r,dtype=int)) for m in M]
    Ls={tuple(o.flatten()) for p,o in enumerate(off) if o.any()}
    st[('distinct nonzero off-diagonal parts',len(Ls))]+=1
    # rank bound check over all subsets of groups
    ok=True
    for k in range(1,d+1):
        for S in itertools.combinations(range(d),k):
            Ms=sum(M[p] for p in S)%2
            if rank2([row for row in Ms])>nu_forest([x for x in H if x[0] in S]): ok=False
    st[('rank bound holds on all subsets',ok)]+=1
    for p in range(d):
        diag=not off[p].any()
        st[('kappa_p',kap[p],'M_p diagonal',diag,'deletable',p in dele)]+=1
        st[('kappa_p',kap[p],'rank M_p',rank2([row for row in M[p]]),'deletable',p in dele)]+=1
for k,v in sorted(st.items(),key=lambda t:str(t[0])): print(v,k)
