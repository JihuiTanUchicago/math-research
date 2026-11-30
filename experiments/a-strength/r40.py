# Candidate-space lemma, reconstructed.  For P = span{A_i, B_i} (dim <= 2r) define
#   E0 = span{ alpha ^ beta : F(alpha,beta) = 0 for all F in P }   (pairs with L = 0, hence contraction rank <= 4r)
#   Phat = E0^perp = { G in Lambda^2 V : G(alpha,beta) = 0 on all such pairs }  (contains P, and contains C_r(Q)).
# Question: how much bigger than P can Phat be?  (If dim Phat is bounded in terms of r alone, the candidate space is small.)
import random, itertools
from dc import rank_basis, pc
def form_from_pairs(prs):
    F=set()
    for a,b in prs: F^={(1<<a)|(1<<b)}
    return F
def rows_of(F,N):
    rows=[0]*N
    for m in F:
        i=(m&-m).bit_length()-1; j=m.bit_length()-1
        rows[i]^=1<<j; rows[j]^=1<<i
    return rows
def nullspace(cons,N):
    piv={}
    for c in cons:
        while c:
            h=c.bit_length()-1
            if h in piv: c^=piv[h]
            else: piv[h]=c; break
    hs=sorted(piv,reverse=True)
    for h in hs:
        for h2 in hs:
            if h2!=h and piv[h2]>>h&1: piv[h2]^=piv[h]
    out=[]
    for f in range(N):
        if f in piv: continue
        v=1<<f
        for h,r in piv.items():
            if r>>f&1: v|=1<<h
        out.append(v)
    return out
def dim_Phat(forms,N):
    pairs=[(a,b) for a in range(N) for b in range(a)]; idx={p:i for i,p in enumerate(pairs)}
    R=[rows_of(F,N) for F in forms]
    piv={}; dimE=0
    for al in range(1,1<<N):
        cons=[]
        for rows in R:
            v=0; x=al; i=0
            while x:
                if x&1: v^=rows[i]
                x>>=1; i+=1
            cons.append(v)            # F(alpha, .) as a functional
        for be in nullspace(cons,N):
            w=0
            for (a,b) in pairs:
                if ((al>>a&1)&(be>>b&1))^((al>>b&1)&(be>>a&1)): w|=1<<idx[(a,b)]
            while w:
                h=w.bit_length()-1
                if h in piv: w^=piv[h]
                else: piv[h]=w; dimE+=1; break
        if dimE==len(pairs)-0 : break
    dimP=len(rank_basis([sum(1<<idx[(max(i,j),min(i,j))] for m in F for i in [(m&-m).bit_length()-1] for j in [m.bit_length()-1]) for F in forms if F]))
    return len(pairs)-dimE, dimP
rng=random.Random(46)
def rand_form(N,dens=0.5): return {(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<dens}
print("family | N | dim P | dim Phat | excess")
worst=0
for N in (8,10,12):
    fams=[]
    for r in (1,2,3):
        fams.append(("random, r=%d"%r,[rand_form(N) for _ in range(2*r)]))
    fams.append(("one rank-2 form + random",[form_from_pairs([(0,1)]),rand_form(N)]))
    fams.append(("two rank-2 forms, disjoint",[form_from_pairs([(0,1)]),form_from_pairs([(2,3)])]))
    fams.append(("two rank-2 forms sharing x0",[form_from_pairs([(0,1)]),form_from_pairs([(0,2)])]))
    fams.append(("star: x0^x1, x0^x2, x0^x3, x0^x4",[form_from_pairs([(0,i)]) for i in (1,2,3,4)]))
    fams.append(("rank-4 forms on overlapping supports",[form_from_pairs([(0,1),(2,3)]),form_from_pairs([(1,2),(3,4)]),form_from_pairs([(0,2),(4,5)]),form_from_pairs([(1,5),(3,6)])]))
    fams.append(("all forms inside a 5-dim support",[{(1<<i)|(1<<j) for i in range(5) for j in range(i) if rng.random()<0.5} for _ in range(4)]))
    fams.append(("low-rank + random mix, r=2",[form_from_pairs([(0,1)]),rand_form(N),form_from_pairs([(2,3),(4,5)]),rand_form(N)]))
    for name,forms in fams:
        dPh,dP=dim_Phat(forms,N); worst=max(worst,dPh-dP)
        print(name,"|",N,"|",dP,"|",dPh,"|",dPh-dP,flush=True)
print("largest excess dim Phat - dim P seen:",worst)
