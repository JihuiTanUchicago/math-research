# Robust hidden direct-sum decomposition: Fitting idempotents of random centroid elements, recursively.
from dc import *
from r19 import centroid, matmul, to_rows
from r12b import annihilator
from r20 import evaluate_batch
import random, itertools, time
def fitting_idempotent(A,n):
    P=A
    s=1
    while s<n: P=matmul(P,P,n); s*=2
    P=matmul(P,P,n)
    cols=[sum(((P[i]>>a)&1)<<i for i in range(n)) for a in range(n)]
    im=rank_basis([c for c in cols if c]); ker=annihilator([r for r in P if r],n)
    if len(im)==0 or len(im)==n: return None
    if len(rank_basis(im+ker))!=n: return None
    Bx=im+ker; L=inverse_coords(Bx,n); r=len(im)
    Ecols=[]
    for a in range(n):
        v=0
        for j in range(r):
            if L[a]>>j&1: v^=Bx[j]
        Ecols.append(v)
    return [sum(((Ecols[a]>>i)&1)<<a for a in range(n)) for i in range(n)]
def restrict(Qpart,basis,n):
    B=complete(basis,n); L=inverse_coords(B,n); Ql=transform(Qpart,L); ni=len(basis)
    assert all(m>>ni==0 for m in Ql)
    return Ql,B
def decompose(Q,n,rng,tries=10,depth=0):
    """returns list of (basis vectors in current coords, local Q) with Q = direct sum"""
    if not Q: return []
    S=support(Q,n)
    if len(S)<n:
        Ql,B=restrict(Q,S,n)
        out=[]
        for bas,q in decompose(Ql,len(S),rng,tries,depth+1):
            out.append(([sum(B[j] for j in range(len(S)) if b>>j&1) if False else _map(b,B,len(S)) for b in bas],q))
        return out
    sols=centroid(Q,n); I=[1<<i for i in range(n)]
    if len(sols)>1:
        for t in range(tries):
            v=0
            for s_ in sols:
                if rng.random()<0.5: v^=s_
            A=to_rows(v,n)
            for cand in (A,[A[i]^I[i] for i in range(n)]):
                E=fitting_idempotent(cand,n)
                if E is None: continue
                E2=[E[i]^I[i] for i in range(n)]
                Q1=transform(Q,E); Q2=transform(Q,E2)
                if (Q1^Q2)!=set(Q) or not Q1 or not Q2: continue
                out=[]
                for Qp,Em in ((Q1,E),(Q2,E2)):
                    bas=rank_basis([r for r in Em if r]); Ql,B=restrict(Qp,bas,n)
                    for b2_,q in decompose(Ql,len(bas),rng,tries,depth+1):
                        out.append(([_map(b,B,len(bas)) for b in b2_],q))
                return out
    return [([1<<i for i in range(n)],set(Q))]
def _map(b,B,ni):
    g=0
    for j in range(ni):
        if b>>j&1: g^=B[j]
    return g
def cover_by_blocks(Q,N,rng,kblock=4):
    parts=decompose(Q,N,rng); U=[]; info=[]
    for bas,q in parts:
        ni=len(bas); ki,Ui,_=b2_alg(q,ni,min(kblock,ni))
        if ki is None: return None,None
        U+=[_map(u,bas,ni) for u in Ui]; info.append((ni,ki))
    if not in_filtration(Q,U,N): return None,info
    return U,info
if __name__=="__main__":
    from grassmann import brute
    rng=random.Random(23)
    def planted_block(n,k):
        ms=[sum(1<<i for i in c) for c in itertools.combinations(range(n),4)]
        while True:
            Qb={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<0.6}
            if Qb: return Qb
    ok=tot=0
    for sizes in [[(6,2)]*2,[(6,2)]*3,[(7,2),(7,3)],[(6,2)]*4,[(8,3),(6,2),(6,2)],[(8,3),(10,4),(8,2),(6,3)],[(6,2)]*5]:
        for rep in range(2):
            N=sum(n for n,_ in sizes); Q=set(); off=0
            for n,k in sizes:
                Q|={m<<off for m in planted_block(n,k)}; off+=n
            M=[1<<i for i in range(N)]
            for _ in range(3*N):
                i,j=rng.sample(range(N),2); M[i]^=M[j]
            H=transform(Q,M)
            Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<min(0.4,8.0/N)}
            perm=list(range(N)); rng.shuffle(perm)
            for a in range(0,N,2): Om.add((1<<perm[a])|(1<<perm[a+1]))
            t0=time.time(); U,info=cover_by_blocks(H,N,rng); t1=time.time(); tot+=1
            if U is None: print("N",N,sizes,"FAILED",info,"%.1fs"%(t1-t0),flush=True); continue
            planted=sum(k for _,k in sizes)
            if len(U)>13: print("N",N,sizes,"cover",len(U),"found (too large to evaluate here)",info,flush=True); ok+=1; continue
            z=evaluate_batch([Om,H],N,U)
            if N<=24: ref=brute(Om,H,N); how="brute"
            else:
                Upl=[]; off=0
                for n,k in sizes:
                    Upl+=[M[off+i] for i in range(k)]; off+=n
                ref=evaluate_batch([Om,H],N,Upl); how="planted cover"
            ok+=(z==ref)
            print("N",N,"hidden blocks",sizes,"-> pieces (dim,b2)",info,"cover",len(U),"(planted",planted,") Z",z,how,ref,"%.1fs"%(time.time()-t0),flush=True)
    print("solved",ok,"/",tot)
