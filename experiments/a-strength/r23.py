from r21 import decompose, _map
from r13 import recover2
from dc import *
from r20 import evaluate_batch
import random, itertools, time
def cover_combined(Q,N,rng,kblock=6):
    parts=decompose(Q,N,rng); U=[]; info=[]
    for bas,q in parts:
        ni=len(bas); Ui=None; how=None
        if ni>=10:
            for kk in range(1,kblock+1):          # smallest budget first, so the cover is minimal among those found
                Ui,_,_=recover2(q,ni,kk,rng,budget=1200); how='kernel'
                if Ui is not None: break
        if Ui is None:
            if ni>14: return None,info+[(ni,'unsolved')]
            ki,Ui,_=b2_alg(q,ni,min(4,ni)); how='exact'
            if ki is None: return None,info+[(ni,'unsolved')]
        U+=[_map(u,bas,ni) for u in Ui]; info.append((ni,len(Ui),how))
    if not in_filtration(Q,U,N): return None,info
    return U,info
if __name__=="__main__":
    rng=random.Random(25)
    def dense_block(n,k):
        Q=set()
        for a in itertools.combinations(range(k),2):
            for b in itertools.combinations(range(k,n),2):
                if rng.random()<0.5: Q.add(sum(1<<i for i in a+b))
        for a in itertools.combinations(range(k),3):
            for y in range(k,n):
                if rng.random()<0.5: Q.add(sum(1<<i for i in a)|(1<<y))
        return Q
    ok=tot=0
    for sizes in [[(14,3),(14,3)],[(16,3),(16,4)],[(16,4),(8,3),(6,2)],[(14,3)]*3,[(20,4),(20,5)]]:
        N=sum(n for n,_ in sizes); Q=set(); off=0
        for n,k in sizes:
            Q|={m<<off for m in dense_block(n,k)}; off+=n
        M=[1<<i for i in range(N)]
        for _ in range(2*N):
            i,j=rng.sample(range(N),2); M[i]^=M[j]
        H=transform(Q,M)
        Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<6.0/N}
        perm=list(range(N)); rng.shuffle(perm)
        for a in range(0,N,2): Om.add((1<<perm[a])|(1<<perm[a+1]))
        t0=time.time(); U,info=cover_combined(H,N,rng); t1=time.time(); tot+=1
        if U is None: print("N",N,sizes,"FAILED",info,"%.1fs"%(t1-t0),flush=True); continue
        Upl=[]; off=0
        for n,k in sizes:
            Upl+=[M[off+i] for i in range(k)]; off+=n
        same=len(rank_basis(U))==len(Upl)==len(rank_basis(U+Upl))
        line="N %d |Q| %d hidden blocks %s -> %s total cover %d (planted %d) same subspace as planted: %s  recognition %.1fs"%(N,len(H),sizes,info,len(U),len(Upl),same,t1-t0)
        good=same
        if len(U)<=9 and N<=42:
            z=evaluate_batch([Om,H],N,U); t2=time.time(); line+="  Z %d eval %.1fs"%(z,t2-t1)
            if not same:
                zp=evaluate_batch([Om,H],N,Upl); good=(z==zp); line+=" planted Z %d"%zp
        ok+=good; print(line,flush=True)
    print("solved",ok,"/",tot)
