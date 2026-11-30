# One low-rank factor: Q = F0 ^ B0 + sum_{i<=s} A_i B_i with F0 = u1 ^ u2 (the k = 2 mixed case).
# The rank test then returns the space P' = span{F0, A_i, B_i} (B0 is lost: pairs with only B0 nonzero look like hits).
# Fix: pick the rank-2 element F0 of P', solve the LINEAR system Q = F0 ^ B0 + sum_{i<j} c_ij F_i F_j for (B0, c),
# then run the usual symplectic reduction on P' + <B0>.
import random, itertools, time
from dc import *
import r31
from r31 import wedge
from r35 import recover_eqs
def form_rank(F,N):
    rows=[0]*N
    for m in F:
        i=(m&-m).bit_length()-1; j=m.bit_length()-1
        rows[i]^=1<<j; rows[j]^=1<<i
    return len(rank_basis([r for r in rows if r]))
def solution_space(eqs,N):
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
    return sols
def decompose_lowrank(Q,N,s_total,rng):
    eqs=recover_eqs(Q,N,s_total,rng)
    if eqs is None: return None,"no low-rank locus"
    P=solution_space(eqs,N)
    if len(P)==2*s_total: sols=P
    elif len(P)==2*s_total-1:
        m=len(P); F0=None
        for mask in range(1,1<<m):
            F=set()
            for i in range(m):
                if mask>>i&1: F^=P[i]
            if F and form_rank(F,N)==2: F0=F; break
        if F0 is None: return None,"no rank-2 element in the recovered space"
        mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
        cols=[('b',x,wedge(F0,{x})) for x in mon2]
        for i in range(m):
            for j in range(i+1,m): cols.append(('c',(i,j),wedge(P[i],P[j])))
        mons=sorted(set().union(*[c[2] for c in cols])|set(Q)); mi={x:t for t,x in enumerate(mons)}
        piv={}
        for t,(kind,key,term) in enumerate(cols):
            v=0
            for x in term: v|=1<<mi[x]
            tag=1<<t
            while v:
                h=v.bit_length()-1
                if h in piv: pv,pt=piv[h]; v^=pv; tag^=pt
                else: piv[h]=(v,tag); break
        v=0
        for x in Q: v|=1<<mi[x]
        comb=0
        while v:
            h=v.bit_length()-1
            if h not in piv: return None,"linear system for the lost factor is inconsistent"
            pv,pt=piv[h]; v^=pv; comb^=pt
        B0=set()
        for t,(kind,key,term) in enumerate(cols):
            if kind=='b' and comb>>t&1: B0^={key}
        sols=P+[B0]
    else:
        return None,"recovered space has dimension %d"%len(P)
    orig=r31.recover_P
    r31.recover_P=lambda Q_,N_,s_,rng_,extra=4,max_samples=None:(sols,0)
    try: dec,_,dimP=r31.decompose(Q,N,s_total,rng)
    finally: r31.recover_P=orig
    if dec is None: return None,"final reduction failed"
    return dec,"ok"
if __name__=="__main__":
    from r30 import eval_strength
    from grassmann import brute
    rng=random.Random(45)
    for N,s,reps in [(16,1,3),(18,1,3),(20,1,2),(22,2,2),(24,2,1)]:
        for _ in range(reps):
            mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
            u1=rng.randrange(1,1<<N); u2=rng.randrange(1,1<<N)
            F0=mul_lin(mul_lin({0},u1),u2); B0={m for m in mon2 if rng.random()<0.5}
            As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
            Q=wedge(F0,B0)
            for A,B in zip(As,Bs): Q^=wedge(A,B)
            Om={m for m in mon2 if rng.random()<0.5}
            t0=time.time(); dec,msg=decompose_lowrank(Q,N,s+1,rng); dt=time.time()-t0
            if dec is None: print("N",N,"cover 2 +",s,"product(s): FAILED:",msg,"%.1fs"%dt,flush=True); continue
            z=eval_strength(Om,dec[0],dec[1],N)
            ref=brute(Om,Q,N) if N<=16 else eval_strength(Om,[F0]+As,[B0]+Bs,N)
            print("N",N,"cover 2 +",s,"product(s): recovered as strength",len(dec[0]),"%.1fs"%dt,"Z",z,"ref",ref,"OK" if z==ref else "MISMATCH",flush=True)
