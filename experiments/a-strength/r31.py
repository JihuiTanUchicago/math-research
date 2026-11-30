# Generic-case recovery of a strength decomposition Q = sum_{i<=s} A_i B_i over F2.
# Key fact: for fixed alpha, beta |-> i_beta i_alpha Q = L_{alpha,beta} + N_{alpha,beta}, with L in P = span{A_i,B_i}
# and rank N <= 4s.  L vanishes exactly on T_alpha = {beta : A_i(alpha,beta) = B_i(alpha,beta) = 0 for all i},
# a subspace of codimension <= 2s.  So low rank of i_beta i_alpha Q flags beta in T_alpha (probability 4^-s).
# Then P is inside the solution space of the linear equations F(alpha,beta) = 0 over all found pairs.
from dc import rank_basis, pc
import random, itertools, time
def wedge(A,B):
    out=set()
    for a in A:
        for b in B:
            if a&b==0: out^={a|b}
    return out
def pair_tables(Q,N):
    D={}
    for m in Q:
        bits=[i for i in range(N) if m>>i&1]
        for a,b in itertools.combinations(bits,2):
            c,d=[x for x in bits if x not in (a,b)]
            M=D.setdefault((a,b),[0]*N)
            M[c]^=1<<d; M[d]^=1<<c
    return D
def rank_rows(rows):
    return len(rank_basis([r for r in rows if r]))
def recover_P(Q,N,s,rng,extra=4,max_samples=None):
    D=pair_tables(Q,N); Z=[0]*N
    def Dm(a,b):
        if a==b: return Z
        return D.get((min(a,b),max(a,b)),Z)
    alphas=[1<<a for a in range(N)]+[rng.randrange(1,1<<N) for _ in range(extra)]
    eqs=[]; nsamp=0; thr=4*s
    for al in alphas:
        abits=[a for a in range(N) if al>>a&1]
        G=[]
        for j in range(N):
            M=[0]*N
            for a in abits:
                Mj=Dm(a,j)
                for i in range(N): M[i]^=Mj[i]
            G.append(M)
        T=[]; target=N-2*s; tries=0; lim=max_samples or 60*(4**s)*N
        while len(T)<target and tries<lim:
            tries+=1; be=rng.randrange(1,1<<N)
            R=[0]*N
            for j in range(N):
                if be>>j&1:
                    Gj=G[j]
                    for i in range(N): R[i]^=Gj[i]
            if rank_rows(R)<=thr:
                v=be
                for b in T: v=min(v,v^b)
                if v: T.append(v)
        nsamp+=tries
        if len(T)<target: return None,nsamp
        for be in T: eqs.append((al,be))
    # unknown F: alternating, coordinates over pairs (a<b); equation: sum F_ab (al_a be_b + al_b be_a) = 0
    pairs=[(a,b) for a in range(N) for b in range(a)]; idx={p:i for i,p in enumerate(pairs)}
    piv={}
    for al,be in eqs:
        v=0
        for (a,b) in pairs:
            if ((al>>a&1)&(be>>b&1))^((al>>b&1)&(be>>a&1)): v|=1<<idx[(a,b)]
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    hs=sorted(piv,reverse=True)
    for h in hs:
        for h2 in hs:
            if h2!=h and piv[h2]>>h&1: piv[h2]^=piv[h]
    sols=[]
    for f in range(len(pairs)):
        if f in piv: continue
        v=1<<f
        for h,r in piv.items():
            if r>>f&1: v|=1<<h
        sols.append({(1<<pairs[i][0])|(1<<pairs[i][1]) for i in range(len(pairs)) if v>>i&1})
    return sols,nsamp
def decompose(Q,N,s,rng):
    P,nsamp=recover_P(Q,N,s,rng)
    if P is None or len(P)!=2*s: return None,nsamp,(None if P is None else len(P))
    m=len(P)
    prods={}
    for i in range(m):
        for j in range(i+1,m): prods[(i,j)]=wedge(P[i],P[j])
    mons=sorted(set().union(*prods.values())|set(Q)); mi={x:t for t,x in enumerate(mons)}
    keys=list(prods)
    # solve sum c_ij prods_ij = Q : Gaussian elimination over columns (unknowns) with augmented vector
    rows=[]
    for t,key in enumerate(keys):
        v=0
        for x in prods[key]: v|=1<<mi[x]
        rows.append((v,1<<t))
    target=0
    for x in Q: target|=1<<mi[x]
    piv={}
    for v,tag in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: pv,pt=piv[h]; v^=pv; tag^=pt
            else: piv[h]=(v,tag); break
    comb=0; v=target
    while v:
        h=v.bit_length()-1
        if h not in piv: return None,nsamp,2*s
        pv,pt=piv[h]; v^=pv; comb^=pt
    c=[[0]*m for _ in range(m)]
    for t,(i,j) in enumerate(keys):
        if comb>>t&1: c[i][j]=c[j][i]=1
    # symplectic reduction of the bivector c in Lambda^2(P)
    vecs=[{i} for i in range(m)]   # each basis element as a set of original indices (formal F2 combination)
    def comb_form(S):
        F=set()
        for i in S: F^=P[i]
        return F
    As=[];Bs=[]; alive=list(range(m)); cur=[row[:] for row in c]; basis=[frozenset([i]) for i in range(m)]
    while True:
        pr=next(((i,j) for i in alive for j in alive if i<j and cur[i][j]),None)
        if pr is None: break
        i,j=pr; rest=[k for k in alive if k not in (i,j)]
        y=set(basis[i]); x=set(basis[j])
        for k in rest:
            if cur[j][k]: y^=set(basis[k])
            if cur[i][k]: x^=set(basis[k])
        As.append(comb_form(y)); Bs.append(comb_form(x))
        new=[row[:] for row in cur]
        for k in rest:
            for l in rest:
                if k!=l: new[k][l]=cur[k][l]^(cur[j][k]&cur[i][l])^(cur[j][l]&cur[i][k])
        cur=new; alive=rest
    chk=set()
    for A,B in zip(As,Bs): chk^=wedge(A,B)
    if chk!=set(Q): return None,nsamp,2*s
    return (As,Bs),nsamp,2*s
if __name__=="__main__":
    from r30 import eval_strength
    from grassmann import brute
    rng=random.Random(32)
    print("N s | recovered | length found | samples | recovery time | Z check")
    for N,s,reps in [(12,1,3),(14,2,3),(16,2,2),(20,2,2),(20,3,2),(24,3,1),(30,3,1)]:
        for _ in range(reps):
            mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
            As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
            Q=set()
            for A,B in zip(As,Bs): Q^=wedge(A,B)
            Om={m for m in mon2 if rng.random()<0.5}
            t0=time.time(); dec,nsamp,dimP=decompose(Q,N,s,rng); dt=time.time()-t0
            if dec is None: print(N,s,"| FAILED, dim of solution space",dimP,"| samples",nsamp,"| %.1fs"%dt,flush=True); continue
            A2,B2=dec; z=eval_strength(Om,A2,B2,N)
            if N<=16: ref=brute(Om,Q,N); how="brute"
            else: ref=eval_strength(Om,As,Bs,N); how="planted decomposition"
            print(N,s,"| yes | length",len(A2),"|",nsamp,"| %.1fs"%dt,"| Z",z,how,ref,"OK" if z==ref else "MISMATCH",flush=True)
