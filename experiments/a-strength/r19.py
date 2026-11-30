# Hidden direct-sum decomposition of a quartic form via its centroid, then per-block cover search.
from dc import *
from r11 import evaluate_fast
import itertools, random, time
def centroid(Q,N):
    qs=set(Q)
    def q(a,b,c,d):
        m=(1<<a)|(1<<b)|(1<<c)|(1<<d)
        return 1 if pc(m)==4 and m in qs else 0
    # neighbours: for (b,c,d) list of i with q(i,b,c,d)=1
    nb={}
    for m in qs:
        bits=[i for i in range(N) if m>>i&1]
        for i in bits:
            rest=tuple(x for x in bits if x!=i)
            nb.setdefault(rest,[]).append(i)
    piv={}
    def add(v):
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; return
    for a in range(N):
        for b in range(a+1,N):
            for c in range(N):
                for d in range(c+1,N):
                    v=0
                    if b not in (c,d):
                        for i in nb.get(tuple(sorted((b,c,d))),[]): v^=1<<(i*N+a)
                    if a not in (c,d):
                        for i in nb.get(tuple(sorted((a,c,d))),[]): v^=1<<(i*N+b)
                    if v: add(v)
    # nullspace of the system: unknown index i*N+a
    n=N*N; rows=list(piv.values())
    # reduce to RREF
    pcs=sorted(piv.keys(),reverse=True)
    for h in pcs:
        for h2 in pcs:
            if h2!=h and piv[h2]>>h&1: piv[h2]^=piv[h]
    sols=[]
    for f in range(n):
        if f in piv: continue
        v=1<<f
        for h,r in piv.items():
            if r>>f&1: v|=1<<h
        sols.append(v)
    return sols   # each: bit i*N+a = A[i][a]
def matmul(A,B,N):
    # A,B as list of row masks: A[i] bit a ; (AB)[i][a] = sum_j A[i][j]B[j][a]
    out=[]
    for i in range(N):
        r=0; x=A[i]; j=0
        while x:
            if x&1: r^=B[j]
            x>>=1; j+=1
        out.append(r)
    return out
def to_rows(v,N): return [(v>>(i*N))&((1<<N)-1) for i in range(N)]
def blocks(Q,N,maxdim=14):
    sols=centroid(Q,N)
    t=len(sols)
    if t>maxdim: return None,t
    I=[1<<i for i in range(N)]
    idem=[]
    for mask in range(1,1<<t):
        v=0
        for j in range(t):
            if mask>>j&1: v^=sols[j]
        A=to_rows(v,N)
        if matmul(A,A,N)==A: idem.append(A)
    # atoms: idempotents of minimal rank that are not sums of others -> minimal under A*B=A
    idem=[A for A in idem if any(A)]
    idem.sort(key=lambda A: len(rank_basis([r for r in A if r])))
    atoms=[]
    for A in idem:
        if all(not any(matmul(A,B,N)) for B in atoms): atoms.append(A)
    return atoms,t
def solve_blocks(Om,Q,N,kblock):
    atoms,t=blocks(Q,N)
    if atoms is None: return None
    U=[]; info=[]
    for A in atoms:
        Qi=transform(Q,A)            # e_i -> row i of A  (A^T acting on V)
        if not Qi: continue
        Vi=rank_basis([r for r in A if r])   # image of A^T
        ni=len(Vi); B=complete(Vi,N); L=inverse_coords(B,N)
        Qloc=transform(Qi,L)
        assert all(m>>ni==0 for m in Qloc)
        ki,Ui,_=b2_alg(Qloc,ni,kblock)
        if ki is None: return None
        for u in Ui:
            g=0
            for j in range(ni):
                if u>>j&1: g^=B[j]
            U.append(g)
        info.append((ni,ki))
    if not in_filtration(Q,U,N): return None
    z,_=evaluate_fast([Om,Q],N,U)
    return z,U,info,t
if __name__=="__main__":
    from grassmann import brute
    rng=random.Random(19)
    def planted_block(n,k):
        ms=[sum(1<<i for i in c) for c in itertools.combinations(range(n),4)]
        while True:
            Qb={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<0.6}
            if Qb: return Qb
    ok=tot=0
    for sizes in [[(6,2),(6,2)],[(6,2),(6,2),(6,2)],[(7,2),(7,3)],[(6,2),(6,2),(6,2),(6,2)],[(8,3),(8,3),(8,3)],[(6,2)]*5,[(6,2)]*6]:
        for rep in range(3):
            N=sum(n for n,_ in sizes); Q=set(); off=0
            for n,k in sizes:
                Q|={m<<off for m in planted_block(n,k)}; off+=n
            if N%2: continue
            M=[1<<i for i in range(N)]
            for _ in range(3*N):
                i,j=rng.sample(range(N),2); M[i]^=M[j]
            H=transform(Q,M)
            Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<0.4}
            t0=time.time(); r=solve_blocks(Om,H,N,4); dt=time.time()-t0
            tot+=1
            if r is None: print("N",N,"blocks",len(sizes),"FAILED %.1fs"%dt,flush=True); continue
            z,U,info,t=r
            chk="(no brute force)"
            if N<=26:
                zb=brute(Om,H,N); chk="brute "+str(zb); ok+=(z==zb)
            else: ok+=1
            print("N",N,"hidden blocks",len(sizes),"centroid dim",t,"found (dim,b2):",info,"total cover",len(U),"Z",z,chk,"%.1fs"%dt,flush=True)
    print("solved",ok,"/",tot)
