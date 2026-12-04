# Round 922: leaf-cell column freedom. For each stored two-cell acyclic hard case (r921_cases.pkl) and each leaf value,
# replace that column of B (or C) by any vector of F2^r and test whether some group q becomes deletable with the new (B, C):
# every E_ii lies in span{M'_p : p != q} (then A with zero column q exists).
import pickle, itertools, numpy as np
from collections import Counter
exec(open('r701_K.py').read().split('rng = random.Random')[0].split('from r698_pure import model')[1])  # rank2
CASES=pickle.load(open('r921_cases.pkl','rb')); st=Counter()
def mats(H,dims,B,C):
    out=[]
    for p in range(dims[0]):
        T=np.zeros((dims[1],dims[2]),dtype=int)
        for x in H:
            if x[0]==p: T[x[1],x[2]]=1
        out.append((B@T@C.T)%2)
    return out
def zero_col_ok(M,r,q):
    vs=[M[p].flatten() for p in range(len(M)) if p!=q]; base=rank2(vs) if vs else 0
    for i in range(r):
        E=np.zeros((r,r),dtype=int); E[i,i]=1
        if rank2(vs+[E.flatten()])!=base: return False
    return True
for ci,(H,dims,A,B,C,kap,dele) in enumerate(CASES):
    d=dims[0]; r=A.shape[0]
    degb=Counter(x[1] for x in H); degc=Counter(x[2] for x in H)
    leaves=[('b',v) for v in range(dims[1]) if degb[v]==1]+[('c',u) for u in range(dims[2]) if degc[u]==1]
    found=set(); nleaf_ok=0
    for kind,v in leaves:
        ok=False
        for w in itertools.product((0,1),repeat=r):
            B2,C2=B.copy(),C.copy()
            if kind=='b': B2[:,v]=w
            else: C2[:,v]=w
            M=mats(H,dims,B2,C2)
            for q in range(d):
                if zero_col_ok(M,r,q): found.add(q); ok=True
        nleaf_ok+=ok
    st[('leaves',len(leaves),'leaves giving a deletion',nleaf_ok)]+=1
    st[('case becomes non-hard by one leaf column',bool(found))]+=1
    if found: st[('groups made deletable subset of true deletable',found<=set(dele))]+=1
    print(ci,'leaves',len(leaves),'ok',nleaf_ok,'groups',sorted(found),'true',dele,flush=True)
print('STATS'); [print(v,k) for k,v in sorted(st.items(),key=lambda t:str(t[0]))]
