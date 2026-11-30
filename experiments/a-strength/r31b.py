from r31 import *
from r30 import eval_strength
import random, time
rng=random.Random(33)
for N,s in [(36,3),(40,4)]:
    mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
    As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
    Q=set()
    for A,B in zip(As,Bs): Q^=wedge(A,B)
    Om={m for m in mon2 if rng.random()<0.5}
    t0=time.time(); dec,nsamp,dimP=decompose(Q,N,s,rng); t1=time.time()
    if dec is None: print(N,s,"FAILED dimP",dimP,"samples",nsamp,"%.0fs"%(t1-t0),flush=True); continue
    z=eval_strength(Om,dec[0],dec[1],N); t2=time.time(); ref=eval_strength(Om,As,Bs,N)
    print("N",N,"s",s,"|Q|",len(Q),"recovered length",len(dec[0]),"samples",nsamp,"recovery %.0fs evaluation %.1fs"%(t1-t0,t2-t1),"Z",z,"planted",ref,flush=True)
