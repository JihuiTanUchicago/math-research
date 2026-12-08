# Auditor script (run 111, second unit): Sections 324-328 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R506, R509, R510).
# python3 audit_r1463_r1467_rec.py   (about 1 minute)
import itertools, math
from fractions import Fraction as Fr
# --- R506 (i): P[t >= 3] <= (2r (k/n)^2)^3 is false: W = {12, 13, 23, 45} (P = x12 x13 + x23 x45, A_W a perfect matching, r = 2)
n,k=100,10
ptri=Fr(k*(k-1)*(k-2),n*(n-1)*(n-2))
print("R506(i): n=100,k=10,r=2: P[t>=3] >= P[triangle in K] = %.3e > claimed bound (2r(k/n)^2)^3 = %.3e; corrected C(2r,3)(k/n)^3 = %.3e"%(ptri,(4*(k/n)**2)**3,4*(k/n)**3))
# exact P[t>=3] by counting (t>=3 iff {1,2,3} in K, or two of them plus 4,5 ... enumerate by pattern on vertices 1..5)
tot=0
for pat in itertools.product((0,1),repeat=5):
    m=sum(pat); 
    if m>k: continue
    edges=[(0,1),(0,2),(1,2),(3,4)]; t=sum(1 for (a,b) in edges if pat[a] and pat[b])
    if t>=3: tot+=Fr(math.comb(n-5,k-m),math.comb(n,k))
print("  exact P[t>=3] = %.3e"%tot)
# --- R506 (ii) constants
lam=-math.log(1-2*math.exp(-4)); print("  lambda = %.5f; ln(40)/lambda = %.1f; log2(40)/lambda = %.1f"%(lam,math.log(40)/lam,math.log2(40)/lam))
# --- all graphs on 6 vertices: rank tables
N=6; V=range(N); pairs=list(itertools.combinations(V,2)); FULL=(1<<N)-1
def rank_sub(row,S):
    m=[row[i]&S for i in V if S>>i&1]; r=0
    for c in V:
        if not S>>c&1: continue
        pv=next((i for i in range(r,len(m)) if m[i]>>c&1),None)
        if pv is None: continue
        m[r],m[pv]=m[pv],m[r]
        for i in range(len(m)):
            if i!=r and m[i]>>c&1: m[i]^=m[r]
        r+=1
    return r
pc=[bin(S).count("1") for S in range(64)]
qs=[i/20 for i in range(1,20)]
wts=[[q**pc[S]*(1-q)**(N-pc[S]) for S in range(64)] for q in qs]
def matchings(vs):
    if not vs: yield []; return
    a=vs[0]
    for b in vs[1:]:
        rest=[x for x in vs if x!=a and x!=b]
        for m in matchings(rest): yield [(a,b)]+m
ngm=0; rec_fail_gm=0; rec_tested_gm=0; rec_fail_all=0; rec_all=0; no_rec_pivot=0; example=None
for g in range(1,1<<15):
    row=[0]*N
    for i,(a,b) in enumerate(pairs):
        if g>>i&1: row[a]|=1<<b; row[b]|=1<<a
    rk=[rank_sub(row,S) for S in range(64)]; r=rk[FULL]//2
    # good matchings on W with |W| = 2r
    good_pairs=set(); has=False
    for W in range(64):
        if pc[W]!=2*r or rk[W]!=2*r: continue
        for mt in matchings([i for i in V if W>>i&1]):
            ok=True
            for J in range(1,1<<r):
                U=0
                for i in range(r):
                    if J>>i&1: U|=(1<<mt[i][0])|(1<<mt[i][1])
                if rk[U]!=pc[U]: ok=False; break
            if ok: has=True; good_pairs.update(mt)
    ngm+=has
    # (REC) for every pivot
    tailA=[[sum(w[S] for S in range(64) if rk[S]>=2*j) for j in range(0,5)] for w in wts]
    anyrec=False
    for (u,v) in pairs:
        if not row[u]>>v&1: continue
        uv=(1<<u)|(1<<v); ok=True
        for qi,q in enumerate(qs):
            # X_A2 distribution over S0 inside the rest: rank(A2_S0) = rk[S0+u+v]-2
            t2=[0.0]*6
            for S0 in range(64):
                if S0&uv: continue
                x=(rk[S0|uv]-2)//2; wgt=q**pc[S0]*(1-q)**(N-2-pc[S0])
                for j in range(0,x+1): t2[j]+=wgt
            for j in range(1,4):
                if tailA[qi][j] < q*q*t2[j-1]+(1-q*q)*t2[j]-1e-12: ok=False
        rec_all+=1; rec_fail_all+= (not ok); anyrec|=ok
        if (u,v) in good_pairs:
            rec_tested_gm+=1
            if not ok:
                rec_fail_gm+=1
                if example is None: example=(g,[(a,b) for i,(a,b) in enumerate(pairs) if g>>i&1],(u,v))
    no_rec_pivot+= (not anyrec)
print("6 vertices: graphs with a good matching: %d; (REC) fails for %d of %d (graph,pivot) pairs; graphs without a (REC) pivot: %d"%(ngm,rec_fail_all,rec_all,no_rec_pivot))
print("R510(ii): pivots that are pairs of a good matching: %d tested, (REC) fails for %d; first example: %s"%(rec_tested_gm,rec_fail_gm,example))
# --- explicit counterexample to 'pairs of a good matching satisfy (REC)': edges 01,04,05,12,13,23, pivot (0,1)
ed=[(0,1),(0,4),(0,5),(1,2),(1,3),(2,3)]; row=[0]*N
for a,b in ed: row[a]|=1<<b; row[b]|=1<<a
rk=[rank_sub(row,S) for S in range(64)]; uv=3
print("counterexample graph: rank %d; ranks on {0,1},{2,3},{0,1,2,3}: %d %d %d (good matching (0,1),(2,3))"%(rk[63],rk[3],rk[12],rk[15]))
for q in (0.3,0.5,0.7,0.9,0.95):
    for j in (1,2):
        L=sum(q**pc[S]*(1-q)**(N-pc[S]) for S in range(64) if rk[S]>=2*j)
        t=lambda jj: sum(q**pc[S0]*(1-q)**(4-pc[S0]) for S0 in range(64) if not S0&uv and (rk[S0|uv]-2)//2>=jj)
        R=q*q*t(j-1)+(1-q*q)*t(j)
        print("  q=%.2f j=%d: P[X_A>=j]=%.6f  RHS of (REC)=%.6f  %s"%(q,j,L,R,"FAILS" if L<R-1e-12 else "ok"))
