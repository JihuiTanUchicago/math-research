# Bad case of the W-additivity lemma: S2 = p1 q0 s0 + p0 q1 s0 + p0 q0 s1 with p0,q0,s0 of pairwise disjoint supports.
# Counterexample to Q(A (+) W) <= Q(A)+1 exists iff Q(<r> - S2) <= r-2 for some such S2 (take A = <r> - S2). Check over F2.
import itertools, sys, time
exec(open('r572_subrank.py').read().split('tests = {')[0])
import numpy as np
def tens(r,p0,p1,q0,q1,s0,s1):
    T=np.zeros((r,r,r),dtype=int)
    for i in range(r): T[i,i,i]=1
    for a,b,c in [(p1,q0,s0),(p0,q1,s0),(p0,q0,s1)]: T=(T+np.einsum('i,j,k->ijk',a,b,c))%2
    return T
def vecs(r): return [np.array(v) for v in itertools.product([0,1],repeat=r)]
r=int(sys.argv[1]); cfgs=[]
if r==3: cfgs=[(np.eye(3,dtype=int)[0],np.eye(3,dtype=int)[1],np.eye(3,dtype=int)[2])]
if r==4:
    E=np.eye(4,dtype=int); cfgs=[(E[0],E[1],E[2]),(E[0]+E[3],E[1],E[2])]
bad=0; n=0; t=time.time()
for p0,q0,s0 in cfgs:
    for p1 in vecs(r):
        for q1 in vecs(r):
            for s1 in vecs(r):
                T=tens(r,p0,p1,q0,q1,s0,s1); cells=[tuple(x) for x in zip(*np.nonzero(T))]; n+=1
                if not subrank_ge([r]*3,cells,r-1):
                    bad+=1; print("Q <= r-2 for", p0,p1,q0,q1,s0,s1, flush=True)
                    if bad>3: sys.exit()
print(f"r={r}: checked {n} cases, bad {bad} [{time.time()-t:.0f}s]")
