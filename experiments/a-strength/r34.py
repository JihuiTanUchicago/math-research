# Mixed class: Q = Qcov + sum_{i<=s} A_i B_i, with a k-dimensional cover U of Qcov.
# E(Q) = E(Qcov) * prod (1 + A_i B_i).  For each subset S of the products, adjoin one formal variable z_v per
# factor F_v (v in the 2|S| factors of S) and the cubic terms z_v * F_v; the top coefficient of the enlarged
# system is the wanted term, and U + {z_v} is a cover of it.  Cost: sum_S 2^(k+2|S|) = 2^k 5^s.
from dc import *
from r20 import evaluate_batch
from r31 import wedge
import itertools, random, time
def eval_mixed_strength(Om,Qcov,As,Bs,N,U):
    s=len(As); z=0
    for r in range(s+1):
        for S in itertools.combinations(range(s),r):
            Fs=[]
            for i in S: Fs+=[As[i],Bs[i]]
            extra=set(); Uext=list(U)
            for v,F in enumerate(Fs):
                bit=1<<(N+v); Uext.append(bit)
                extra|={m|bit for m in F}
            z^=evaluate_batch([Om,Qcov,extra],N+len(Fs),Uext)
    return z
if __name__=="__main__":
    from grassmann import brute
    rng=random.Random(36); ok=tot=nz=0; t0=time.time()
    for _ in range(30):
        N=rng.choice([10,12]); k=rng.choice([2,3]); s=rng.choice([1,2])
        ms=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
        Qc={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<0.4}
        while True:
            M=[rng.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: break
        Hc=transform(Qc,M); U=[M[i] for i in range(k)]
        mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
        As=[{m for m in mon2 if rng.random()<0.4} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.4} for _ in range(s)]
        Q=set(Hc)
        for A,B in zip(As,Bs): Q^=wedge(A,B)
        Om={m for m in mon2 if rng.random()<0.5}
        z=eval_mixed_strength(Om,Hc,As,Bs,N,U); zb=brute(Om,Q,N)
        tot+=1; ok+=z==zb; nz+=zb
    print("mixed cover + strength evaluation == brute force:",ok,"/",tot,"nonzero",nz,"%.0fs"%(time.time()-t0))
