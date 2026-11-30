# Theorem 11: polynomial-time cover recovery from the kernel of the flattening.
from dc import *
import itertools, random, time
def flat_kernel_cover(Q,N):
    pairs=[(a,b) for a in range(N) for b in range(a)]
    idx={(1<<a)|(1<<b):i for i,(a,b) in enumerate(pairs)}
    D=len(pairs); rows=[0]*D
    for m in Q:
        bits=[i for i in range(N) if m>>i&1]
        for a,b in itertools.combinations(bits,2):
            p=(1<<a)|(1<<b); rows[idx[p]]|=1<<idx[m^p]
    # kernel of symmetric matrix M (row vectors r with r*M=0): eliminate with identity tracking
    piv={}; kern=[]
    for i in range(D):
        v=rows[i]; t=1<<i
        while v:
            h=v.bit_length()-1
            if h in piv:
                pv,pt=piv[h]; v^=pv; t^=pt
            else:
                piv[h]=(v,t); break
        if v==0: kern.append(t)
    rank=D-len(kern)
    # support of kernel 2-forms: sum of row spaces
    basis=[]
    def add(v):
        for b in basis: v=min(v,v^b)
        if v: basis.append(v)
    for t in kern:
        rowsN=[0]*N; i=0
        while t:
            if t&1:
                a,b=pairs[i]; rowsN[a]|=1<<b; rowsN[b]|=1<<a
            t>>=1; i+=1
        for r in rowsN:
            if r: add(r)
        if len(basis)==N: break
    S=basis
    # U = annihilator of S : v with <s,v>=0
    # solve nullspace
    red=[]; 
    mat=[s for s in S]
    # nullspace via elimination on columns
    pivcols={}; 
    R=[]
    for s in mat:
        for h,r in pivcols.items():
            if s>>h&1: s^=r
        if s:
            h=s.bit_length()-1
            for hh in list(pivcols):
                if pivcols[hh]>>h&1: pivcols[hh]^=s
            pivcols[h]=s
    free=[c for c in range(N) if c not in pivcols]
    U=[]
    for f in free:
        v=1<<f
        for h,r in pivcols.items():
            if r>>f&1: v|=1<<h
        U.append(v)
    return U,rank,len(kern)
if __name__=="__main__":
    rng=random.Random(12)
    # A: exact comparison at small N with dense hiding
    monos={}
    succ=tot=0; byk={}
    for trial in range(120):
        N=rng.choice([10,12,14]); k=rng.choice([2,3,4])
        ms=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
        dens=rng.choice([0.1,0.3,0.6])
        Q={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<dens}
        if not Q: continue
        while True:
            M=[rng.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: break
        H=transform(Q,M)
        U,rank,kd=flat_kernel_cover(H,N)
        good=len(U)<=k and in_filtration(H,U,N)
        tight=(rank==k*(N-1))
        tot+=1; succ+=good
        key=(N,k,dens); a,b,c=byk.get(key,(0,0,0)); byk[key]=(a+1,b+good,c+tight)
        if tight and (N-k-1>k*(k-1)//2) and not good: print("THEOREM VIOLATED",N,k)
    print("small N: recovered a valid cover of dim <= k in",succ,"/",tot)
    for key in sorted(byk): print("  N,k,density",key,"instances,recovered,bound-tight",byk[key])
