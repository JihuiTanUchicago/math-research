# k=3, n=3 over F_2: planted T = (G1,G2,G3)<3> with random invertible G (Q(T)=3), and T=<3>+random rank-1 perturbation.
import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from prob_test import mats, extends, unit, rank2
rng=np.random.default_rng(7); k=3; n=3
As=list(mats(k,n)); U=unit(k)
def inv():
    while True:
        G=rng.integers(0,2,(3,3))
        if rank2(G)==3: return G
for trial in range(3):
    G=[inv() for _ in range(3)]
    T=np.einsum('ai,bj,ck,ijk->abc',*G,U)%2
    if trial==2:
        x,y,z=(rng.integers(0,2,3) for _ in range(3)); T=(T+np.einsum('a,b,c->abc',x,y,z))%2
    good=[(A,B) for A in As for B in As if extends(T,A,B,k)]
    p=len(good)/len(As)**2
    # Pr_A1 for one witness
    A0,B0=good[0]
    for C in As:
        if (np.einsum('ia,jb,kc,abc->ijk',A0,B0,C,T)%2==U).all(): break
    W=np.einsum('jb,kc,abc->ajk',B0,C,T)%2
    f=sum(((np.einsum('ia,ajk->ijk',A,W)%2)==U).all() for A in As)/len(As)
    print(dict(trial=trial,p_pair=p,bound_pair=2.0**-54,pr_A1=f,bound_A1=2.0**-27),flush=True)
