# Audit run 102 (2026-12-07): Sections 263 to 269 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
# (R445 DIST, R446 PROP, R448 DROP3, R449 CAPS, R450 TWO-OFF, R451 D2).
# Python 3 standard library only. Run: python3 audits/scripts/audit_r1402_r1408_twooff_d2.py
import itertools, random
from math import comb, log, ceil
N=6
V=range(N)
EDGES=list(itertools.combinations(V,2)); EI={e:i for i,e in enumerate(EDGES)}
def cl(S):
    m=0
    for e in itertools.combinations(sorted(S),2): m|=1<<EI[e]
    return m
NG=1<<len(EDGES)
POP=[bin(g).count('1') for g in range(NG)]

# ---------- A. DIST (iv): multiplicity lambda = C(n-2,s-2) p^(C(s,2)-1) at threshold density
print("A. DIST (iv): lambda(s) = C(n-2,s-2) p^(C(s,2)-1), p = C(n,k)^(-1/C(k,2))")
for k in (6,8,12):
    for n in (24,10**3,10**6,10**9):
        p=comb(n,k)**(-1/comb(k,2))
        print("  k=%d n=%.0e p=%.4f  lambda(3)=%.3g  lambda(4)=%.3g  frac_2(tri)=%.3f vs 1-p=%.3f"%(
            k,n,p,(n-2)*p**2,comb(n-2,2)*p**5,(1-p)*(1-(1-p*p)**(n-2)),1-p))

# ---------- B. DROP3 (i),(ii) on the level of term sets
print("B. DROP3: approximators as families of vertex sets")
def approx(W,l,memo):
    W=tuple(sorted(W))
    if W in memo: return memo[W]
    if len(W)==2: r={frozenset(W)}
    else:
        ch=[approx([x for x in W if x!=W[i]],l,memo) for i in range(3)]
        r={a|b|c for a in ch[0] for b in ch[1] for c in ch[2] if len(a|b|c)<=l}
    memo[W]=r; return r
ok=True
for k in (5,6,7):
    for l in (2,3,4):
        memo={}; approx(range(k),l,memo)
        for W,r in memo.items():
            want={frozenset(W)} if len(W)<=l else set()
            if r!=want: ok=False
        # (ii) children cliques cover all edges of W
        for W in memo:
            if len(W)>=3:
                es=lambda S: set(itertools.combinations(sorted(S),2))
                cov=set()
                for i in range(3): cov|=es([x for x in W if x!=W[i]])
                if cov!=es(W): ok=False
print("  (i),(ii) hold for k in 5..7, l in 2..4:",ok)

# ---------- C. TWO-OFF brute force (n = 6, l = 3)
print("C. TWO-OFF: minimal on-switching sets of D_g = AND_i A_i AND NOT A_g, n=6, l=3")
l=3
SUBS=[tuple(S) for r in range(0,N+1) for S in itertools.combinations(V,r)]
CLM={S:cl(S) for S in SUBS}
def ev(terms,g): return any((g&CLM[T])==CLM[T] for T in terms)
def Mset(T,g):
    out=set()
    for e in itertools.combinations(T,2):
        if not (g>>EI[e])&1: out|=set(e)
    return frozenset(out)
def test_twooff(d,trials,rnd):
    bad_two=0; bad_ceil=0; bad_union=0; bad_count=0; nsets=0; nlarge=0; example=None
    cand=[S for S in SUBS if 2<=len(S)<=l]
    for _ in range(trials):
        A=[rnd.sample(cand,rnd.randint(1,3)) for _ in range(d)]
        L=max(len(a) for a in A)
        Ag=set()
        for combo in itertools.product(*A):
            U=frozenset().union(*map(frozenset,combo))
            if len(U)<=l: Ag.add(tuple(sorted(U)))
        D=lambda g: all(ev(a,g) for a in A) and not ev(Ag,g)
        for _ in range(6):
            g=rnd.getrandbits(15)&rnd.getrandbits(15)
            if D(g): continue
            sw=[frozenset(S) for S in SUBS if len(S)>=2 and D(g|CLM[S])]
            mins=[S for S in sw if not any(T<S for T in sw)]
            off=[i for i in range(d) if not ev(A[i],g)]
            cnt_large=0
            for S in mins:
                nsets+=1; a=len(S)
                if len(off)<ceil(a/l): bad_ceil+=1
                # union form: S = union of M(T_i), i in off
                if not any(frozenset().union(*[Mset(T,g) for T in combo])==S
                           for combo in itertools.product(*[A[i] for i in off])): bad_union+=1
                if l<a<=2*l:
                    nlarge+=1; cnt_large+=1
                    if not any(S<=set(T1)|set(T2) for i,j in itertools.combinations(off,2)
                               for T1 in A[i] for T2 in A[j]):
                        bad_two+=1
                        if example is None: example=(A,g,sorted(S))
            if cnt_large>L**len(off): bad_count+=1
    return nsets,nlarge,bad_ceil,bad_union,bad_two,bad_count,example
rnd=random.Random(102)
for d in (2,3):
    r=test_twooff(d,400,rnd)
    print("  d=%d: minimal sets %d (size>l: %d); violations: ceil(a/l) %d, union-of-M form %d, 'inside T_i u T_j' %d, count<=L^off %d"%((d,)+r[:6]))
    if r[6]: print("    example (inputs, X mask, set):",r[6])
# explicit d = 3 counterexample: path 0-1-2-3, X empty
A=[[(0,1)],[(1,2)],[(2,3)]]
print("  explicit d=3: A_i = edges 01, 12, 23; X empty; A_g empty (union has 4 > l vertices);")
print("    minimal switching set {0,1,2,3}, size 4 in (l,2l], contained in no T_i u T_j (3 vertices each)")

# ---------- D. D2 exact (n = 6, k = 3, terms = cliques of size <= 3)
print("D. D2 exact enumeration, n=6, k=3")
k=3; p=0.3
W=[p**POP[g]*(1-p)**(15-POP[g]) for g in range(NG)]
KS=[cl(K) for K in itertools.combinations(V,k)]
def table(terms):
    t=bytearray(NG)
    ms=[CLM[T] for T in terms]
    for g in range(NG):
        for m in ms:
            if g&m==m: t[g]=1; break
    return t
def analyse(gates,verbose=""):
    # gates: list of (terms1, terms2)
    tabs=[(table(a),table(b)) for a,b in gates]
    S=len(gates)
    Pj=[sum(W[g] for g in range(NG) if t1[g] and t2[g]) for t1,t2 in tabs]
    beta=sum(W[g] for g in range(NG) if not any(t1[g] and t2[g] for t1,t2 in tabs))
    rho=0
    for t1,t2 in tabs:
        for t in (t1,t2):
            px=sum(W[g] for g in range(NG) if t[g])
            py=sum(W[g]*sum(t[g|K] for K in KS) for g in range(NG))/len(KS)
            rho=max(rho,(py-px)/px)
    small=0; large=0; bound_i=0
    for g in range(NG):
        if any(t1[g] and t2[g] for t1,t2 in tabs): continue
        s=0; lg=0
        for K in KS:
            y=g|K; sm=False; sw=False
            for t1,t2 in tabs:
                if t1[y] and t2[y]:
                    sw=True
                    if t1[g] or t2[g]: sm=True; break
            if sm: s+=1
            elif sw: lg+=1
        small+=W[g]*s/len(KS); large+=W[g]*lg/len(KS)
    mx=max(Pj)
    # Janson quantities for the terms tau = E(T1) u E(T2) of C, and the Russo bound for switching pairs of C
    taus=[CLM[T1]|CLM[T2] for a,b in gates for T1 in a for T2 in b]
    mu=sum(p**POP[t] for t in taus)
    Delta=sum(p**POP[taus[i]|taus[j]] for i in range(len(taus)) for j in range(i+1,len(taus)) if taus[i]&taus[j])
    tmax=max(POP[t] for t in taus)
    Ctab=bytearray(NG)
    for g in range(NG):
        if any(t1[g] and t2[g] for t1,t2 in tabs): Ctab[g]=1
    EN2=sum(W[g]*sum(1 for e in range(15) if not (g>>e)&1 and Ctab[g|(1<<e)]) for g in range(NG) if not Ctab[g])
    rhs_iii=2*rho*log(1/beta)/(1-mx)
    return dict(S=S,beta=beta,sumP=sum(Pj),ln=log(1/beta),ln_over=log(1/beta)/(1-mx),small=small,large=large,
                rho=rho,bound_i=2*rho*sum(Pj),rhs_iii=rhs_iii,
                janson=log(1/beta)+Delta,EN2=EN2,russo=tmax*(1-p)*(1-beta)/p)
def show(name,r):
    print("  %-34s S=%2d beta=%.4f sumP=%.4f ln(1/b)/(1-max)=%.4f | small=%.5f (i)-bound=%.5f (iii)-bound=%.5f large=%.5f"%(
        name,r['S'],r['beta'],r['sumP'],r['ln_over'],r['small'],r['bound_i'],r['rhs_iii'],r['large']))
g0=([(0,1,2)],[(3,4,5)])
for S in (1,5,20):
    r=analyse([g0]*S); show("duplicates of one gate x%d"%S,r)
    print("     (ii) claims sumP <= ln(1/beta)/(1-max): %s"%("holds" if r['sumP']<=r['ln_over']+1e-12 else "FAILS"))
# mutually edge-disjoint gates
dis=[([(0,1)],[(2,3)]),([(0,2)],[(1,3)]),([(0,3)],[(1,2)]),([(4,5)],[(0,4)]),([(1,4)],[(2,5)])]
r=analyse(dis); show("5 mutually edge-disjoint gates",r)
print("     sumP <= ln(1/beta): %s (exact product formula)"%(r['sumP']<=r['ln']+1e-12))
# random overlapping families: look for a violation of (ii) and of the statement (iii)
rnd=random.Random(7)
cand2=[S for S in SUBS if len(S) in (2,3)]
viol_ii=0; viol_iii=0; viol_i=0; worst=0; tested=0; viol_j=0; viol_r=0
while tested<60:
    gates=[]
    for _ in range(rnd.randint(2,8)):
        a=rnd.sample(cand2,rnd.randint(1,2)); b=rnd.sample(cand2,rnd.randint(1,2))
        ea=0; eb=0
        for T in a: ea|=CLM[T]
        for T in b: eb|=CLM[T]
        if ea&eb: continue
        gates.append((a,b))
    if len(gates)<2: continue
    r=analyse(gates); tested+=1
    if r['sumP']>r['ln_over']+1e-12: viol_ii+=1
    if r['small']>r['rhs_iii']+1e-12: viol_iii+=1
    if r['small']>r['bound_i']+1e-12: viol_i+=1
    worst=max(worst,r['small']/r['rhs_iii'])
    if r['sumP']>r['janson']+1e-12: viol_j+=1
    if r['EN2']>r['russo']+1e-12: viol_r+=1
print("  60 random overlapping families: (i) violated %d, (ii) violated %d, statement (iii) violated %d, max small/(iii)-bound = %.3f"%(viol_i,viol_ii,viol_iii,worst))
# 'large' switch (both inputs off) with minimal switching set of size <= l
print("  repairs on the same families: sumP <= ln(1/beta) + Delta' (Janson) violated %d; E N_2(C) <= t (1-p)(1-beta)/p (Russo) violated %d"%(viol_j,viol_r))
print("  'large => minimal size > l': gate AND(edge 01, edge 12), l=3, X empty, K={0,1,2}: both inputs off,")
print("    switching set {0,1,2} has size 3 <= l. So 'both inputs off' does not imply size > l.")
