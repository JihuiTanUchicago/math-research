import random, itertools, time
from dc import *
from r31 import wedge
from r35 import decompose3
from r30 import eval_strength
from r34 import eval_mixed_strength
from r36 import recognize_mixed
rng=random.Random(44)
print("A. cover of dimension 2 plus s products, treated as strength s+1 (one factor u1^u2 has rank 2)")
for N,s,reps in [(18,1,3),(20,1,3),(22,2,2)]:
    for _ in range(reps):
        mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
        u1=rng.randrange(1,1<<N); u2=rng.randrange(1,1<<N)
        F0=mul_lin(mul_lin({0},u1),u2)
        B0={m for m in mon2 if rng.random()<0.5}
        As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
        Q=wedge(F0,B0)
        for A,B in zip(As,Bs): Q^=wedge(A,B)
        Om={m for m in mon2 if rng.random()<0.5}
        t0=time.time(); dec,dimP=decompose3(Q,N,s+1,rng); dt=time.time()-t0
        if dec is None: print(" N",N,"s",s,"FAILED (solution space dim",dimP,") %.1fs"%dt,flush=True); continue
        z=eval_strength(Om,dec[0],dec[1],N); ref=eval_strength(Om,[F0]+As,[B0]+Bs,N)
        print(" N",N,"s",s,"recovered as strength",len(dec[0]),"%.1fs"%dt,"Z",z,"ref",ref,"OK" if z==ref else "MISMATCH",flush=True)
print("B. mixed pipeline at larger sizes, nothing given")
for N,k,s in [(30,4,1),(36,4,1),(30,4,2)]:
    Qc=set()
    for a in itertools.combinations(range(k),2):
        for b in itertools.combinations(range(k,N),2):
            if rng.random()<0.5: Qc.add(sum(1<<i for i in a+b))
    for a in itertools.combinations(range(k),3):
        for y in range(k,N):
            if rng.random()<0.5: Qc.add(sum(1<<i for i in a)|(1<<y))
    M=[1<<i for i in range(N)]
    for _ in range(4*N):
        i,j=rng.sample(range(N),2); M[i]^=M[j]
    Hc=transform(Qc,M); U=[M[i] for i in range(k)]
    mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
    As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
    Q=set(Hc)
    for A,B in zip(As,Bs): Q^=wedge(A,B)
    Om={m for m in mon2 if rng.random()<0.5}
    t0=time.time(); res,msg=recognize_mixed(Q,N,k,s,rng); t1=time.time()
    if res is None: print(" N",N,"k",k,"s",s,"FAILED:",msg,"%.0fs"%(t1-t0),flush=True); continue
    U2,Qcov,A2,B2=res; z=eval_mixed_strength(Om,Qcov,A2,B2,N,U2); t2=time.time()
    sameU=len(rank_basis(U2+U))==k
    print(" N",N,"k",k,"s",s,"|Q|",len(Q),"recognized %.0fs (same U: %s), evaluated %.0fs, Z %d"%(t1-t0,sameU,t2-t1,z),flush=True)
