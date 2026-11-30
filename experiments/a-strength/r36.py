# Generic-case recognition of the mixed class Q = Qcov + sum_{i<=s} A_i B_i  (Qcov in F^2_U, dim U = k).
# Step 1: for alpha, beta in W = U^perp with (alpha,beta) in T, rank(i_beta i_alpha Q) <= 4s + k; hits reveal W.
# Step 2: Q restricted to W equals sum of the restricted products; recover them (r35).
# Step 3: lifting the restricted factors is a LINEAR problem modulo F^2_U.
import random, itertools, time
from dc import *
from r31 import pair_tables, wedge, rank_rows
from r12b import annihilator
from r35 import decompose3
def find_W(Q,N,k,s,rng,max_alpha=None):
    D=pair_tables(Q,N); Z=[0]*N; thr=4*s+k
    def Dm(a,b):
        if a==b: return Z
        return D.get((min(a,b),max(a,b)),Z)
    West=[]; good=0; tried=0; rate=2**(k+2*s)
    while len(West)<N-k and tried<(max_alpha or 40*2**k):
        tried+=1; al=rng.randrange(1,1<<N)
        abits=[a for a in range(N) if al>>a&1]
        G=[]
        for j in range(N):
            M=[0]*N
            for a in abits:
                Mj=Dm(a,j)
                for i in range(N): M[i]^=Mj[i]
            G.append(M)
        hits=[]; budget=12*rate; t=0
        while t<budget:
            t+=1; be=rng.randrange(1,1<<N)
            R=[0]*N
            for j in range(N):
                if be>>j&1:
                    Gj=G[j]
                    for i in range(N): R[i]^=Gj[i]
            if rank_rows(R)<=thr and be!=al:
                hits.append(be)
                if len(hits)==1: budget=max(budget,60*rate)      # promising alpha: spend more
                if len(rank_basis(hits))>=N-k-2*s:
                    extra_needed=getattr(find_W,'_x',None)
                    if len(hits)>=len(rank_basis(hits))+6: break     # six redundant hits: the span has stabilised
            if t==12*rate and not hits: break
        # a wrong alpha (outside W) has hit space (W + <alpha>) ∩ T_alpha, one dimension larger than W ∩ T_alpha
        if len(hits)>=2 and len(rank_basis(hits))==N-k-2*s:
            cand=rank_basis(West+hits)
            if len(cand)<=N-k:              # a wrong alpha drags in a direction outside W: skip it
                good+=1; West=cand
    return West,good,tried
def recognize_mixed(Q,N,k,s,rng,attempts=6):
    last=None
    for a in range(attempts):
        res,msg=_recognize_once(Q,N,k,s,rng)
        if res is not None: return res,"ok (attempt %d)"%(a+1)
        last=msg
    return None,last
def _recognize_once(Q,N,k,s,rng):
    West,good,tried=find_W(Q,N,k,s,rng)
    if len(West)!=N-k: return None,"W not found (dim %d, good alphas %d of %d)"%(len(West),good,tried)
    U=annihilator(West,N)
    B=complete(U,N); L=inverse_coords(B,N); Qn=transform(Q,L); n=N-k; um=(1<<k)-1
    Q0={m>>k for m in Qn if m&um==0}                    # restriction to W
    dec,dimP=decompose3(Q0,n,s,rng)
    if dec is None: return None,"restricted strength recovery failed"
    Abar,Bbar=dec
    Fbar=[x for pair in zip(Abar,Bbar) for x in pair]   # A1,B1,A2,B2,...
    partner=[x for pair in zip(Bbar,Abar) for x in pair]
    # unknown lifts: for factor f, a_f = sum_{u<k, y<n} c[f,u,y] * (u ^ y);  equation: Q_1 = sum_f a_f * partner_f
    Q1={m for m in Qn if pc(m&um)==1}
    cols=[]
    for f in range(2*s):
        Pf={m<<k for m in partner[f]}
        for u in range(k):
            for y in range(n):
                term=wedge({(1<<u)|(1<<(k+y))},Pf)
                cols.append(((f,u,y),term))
    mons=sorted(set().union(*[c[1] for c in cols])|Q1); mi={m:i for i,m in enumerate(mons)}
    piv={}
    for t,(key,term) in enumerate(cols):
        v=0
        for m in term: v|=1<<mi[m]
        tag=1<<t
        while v:
            h=v.bit_length()-1
            if h in piv: pv,pt=piv[h]; v^=pv; tag^=pt
            else: piv[h]=(v,tag); break
    v=0
    for m in Q1: v|=1<<mi[m]
    comb=0
    while v:
        h=v.bit_length()-1
        if h not in piv: return None,"lift system inconsistent"
        pv,pt=piv[h]; v^=pv; comb^=pt
    lifts=[set() for _ in range(2*s)]
    for t,(key,term) in enumerate(cols):
        if comb>>t&1:
            f,u,y=key; lifts[f]^={(1<<u)|(1<<(k+y))}
    full=[{m<<k for m in Fbar[f]}^lifts[f] for f in range(2*s)]
    Qc=set(Qn)
    for i in range(s): Qc^=wedge(full[2*i],full[2*i+1])
    if any(pc(m&um)<2 for m in Qc): return None,"residual not doubly covered"
    # map everything back to the original coordinates
    back=B
    As=[transform(full[2*i],back) for i in range(s)]; Bs=[transform(full[2*i+1],back) for i in range(s)]
    Qcov=transform(Qc,back)
    chk=set(Qcov)
    for A,Bf in zip(As,Bs): chk^=wedge(A,Bf)
    if chk!=set(Q): return None,"reassembly mismatch"
    return (U,Qcov,As,Bs),"ok"
if __name__=="__main__":
    from r34 import eval_mixed_strength
    from grassmann import brute
    rng=random.Random(37)
    for N,k,s,reps in [(16,2,1,2),(18,3,1,3),(20,3,1,2),(24,4,1,1),(24,3,2,2),(22,4,1,2),(26,3,2,1)]:
        for _ in range(reps):
            ms=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
            Qc={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<0.5}
            while True:
                M=[rng.randrange(1,1<<N) for _ in range(N)]
                if len(rank_basis(M))==N: break
            Hc=transform(Qc,M)
            mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
            As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
            Q=set(Hc)
            for A,B in zip(As,Bs): Q^=wedge(A,B)
            Om={m for m in mon2 if rng.random()<0.5}
            t0=time.time(); res,msg=recognize_mixed(Q,N,k,s,rng); t1=time.time()
            if res is None: print("N",N,"k",k,"s",s,"FAILED:",msg,"%.1fs"%(t1-t0),flush=True); continue
            U,Qcov,A2,B2=res
            z=eval_mixed_strength(Om,Qcov,A2,B2,N,U); t2=time.time()
            ref=brute(Om,Q,N) if N<=16 else eval_mixed_strength(Om,Hc,As,Bs,N,[M[i] for i in range(k)])
            sameU=len(rank_basis(U+[M[i] for i in range(k)]))==k
            print("N",N,"k",k,"s",s,msg,"recognized (same U as planted: %s) %.1fs, evaluated %.1fs, Z %d ref %d %s"%(sameU,t1-t0,t2-t1,z,ref,"OK" if z==ref else "MISMATCH"),flush=True)
