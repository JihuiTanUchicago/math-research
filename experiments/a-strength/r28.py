# Recovery through evaluation vectors: for x in J^perp, L_x = {v : w(v,x)=0 for all w in ker M_Q} = U + <x>.
from r12b import flattening, rowspace, annihilator
from r13 import recover2
from dc import *
import random, itertools, time
def recover_eval(Q,N,kmax,rng,budget=3000):
    """Sample x in V; S_x = span{w.x : w in ker M_Q}; L_x = S_x^perp has dimension at most k+1,
    with equality exactly when x avoids the junk (x in J^perp), and then L_x = U + <x>."""
    pairs,kern,rank=flattening(Q,N)
    mats=[rowspace(t,pairs,N) for t in kern]
    byd={}; tries=0; checked=set()
    while tries<budget:
        tries+=1
        x=rng.randrange(1,1<<N)
        S=[]
        for A in mats:
            v=0
            for i in range(N):
                if pc(A[i]&x)&1: v|=1<<i
            if v:
                for b in S: v=min(v,v^b)
                if v: S.append(v)
            if N-len(S)<2: break
        d=N-len(S)
        if d<2 or d>kmax+1: continue
        byd.setdefault(d,[]).append(annihilator(S,N))
        top=max(byd)
        if d==top and len(byd[top])>=2:
            L=byd[top][-1]
            for j,L2 in enumerate(byd[top][:-1]):
                A1=annihilator(L,N); A2=annihilator(L2,N)
                U=annihilator(rank_basis(A1+A2),N)
                key=tuple(sorted(rank_basis(U)))
                if len(U)!=top-1 or key in checked: continue
                checked.add(key)
                if in_filtration(Q,U,N): return U,rank,tries
    return None,rank,tries
if __name__=="__main__":
    rng=random.Random(28)
    def inst(N,k,s,dens=0.5):
        # s of the y-variables never occur in a two-in/two-out monomial (they occur only with three u's)
        ys=list(range(k,N)); absent=ys[:s]; present=ys[s:]
        Q=set()
        for a in itertools.combinations(range(k),2):
            for b in itertools.combinations(present,2):
                if rng.random()<dens: Q.add(sum(1<<i for i in a+b))
        for a in itertools.combinations(range(k),3):
            for y in ys:
                if rng.random()<0.5 or y in absent: Q.add(sum(1<<i for i in a)|(1<<y))
        while True:
            M=[rng.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: break
        return transform(Q,M),[M[i] for i in range(k)]
    print("N k s | deficiency e | single-sampling: found tries | evaluation-vector method: found tries (same subspace as planted)")
    for N,k,s in [(16,4,0),(16,4,1),(16,4,2),(16,4,3),(18,4,4),(18,5,3),(20,5,4),(20,4,5)]:
        for rep in range(2):
            H,Upl=inst(N,k,s)
            r1=random.Random(rep); r2=random.Random(rep)
            U1,rank,a1=recover2(H,N,k,r1,budget=3000)
            t0=time.time(); U2,_,a2=recover_eval(H,N,k,r2,budget=3000); dt=time.time()-t0
            same=U2 is not None and len(rank_basis(U2+Upl))==k==len(U2)
            print(N,k,s,"| e =",k*(N-1)-rank,"|",U1 is not None,a1,"|",U2 is not None,a2,same,"%.1fs"%dt,flush=True)
