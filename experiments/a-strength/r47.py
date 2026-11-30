# Round 47: Lemma F  E(sum_j P_j R_j) = prod_j (1 + P_j R_j)  for arbitrary P_j, R_j without
# constant term, and Theorem G: Z by a cut of rank rho between two blocks:
#   Z = sum_{J subset [rho]}  top_a(E(F_a) prod_{j in J} P_j) * top_b(E(F_b) prod_{j in J} R_j)
import random, itertools
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
def E(F):
    out={0}
    for m in F: out=out^pmul(out,{m})
    return out
rng=random.Random(2)
def rand_form(N,p2,p4):
    F=set()
    for c in itertools.combinations(range(N),2):
        if rng.random()<p2: F.add(sum(1<<i for i in c))
    for c in itertools.combinations(range(N),4):
        if rng.random()<p4: F.add(sum(1<<i for i in c))
    return F
def cut_factor(C,amask):
    # crossing part -> list of (P_j,R_j) via F2 rank factorisation of the coefficient matrix
    rows={}
    for m in C: rows.setdefault(m&amask,set()).add(m&~amask)
    basis=[]  # (pivot monomial, R as frozenset, P as set of row labels)
    out=[]
    # Gaussian elimination on rows (as sets of column monomials)
    piv=[]  # list of [Rset, Pset]
    for ra,cols in rows.items():
        cur=set(cols); comb={ra}
        for R,Pset,pm in piv:
            if pm in cur: cur^=R; comb^=Pset
        if cur:
            pm=min(cur); piv.append((frozenset(cur),set(comb),pm))
        # row ra = cur + sum of used pivots  -> record expression
        out.append((ra,cur,comb))
    # simpler exact factorisation: C = sum over pivots  (P_j)(R_j) where P_j = sum of rows r whose
    # reduction uses pivot j. Recompute cleanly:
    pivR=[]; expr={}
    for ra,cols in rows.items():
        cur=set(cols); used=set()
        for j,(R,pm) in enumerate(pivR):
            if pm in cur: cur^=R; used^={j}
        if cur:
            pivR.append((frozenset(cur),min(cur))); used^={len(pivR)-1}
        expr[ra]=used
    fac=[]
    for j,(R,pm) in enumerate(pivR):
        P={ra for ra,u in expr.items() if j in u}
        fac.append((P,set(R)))
    return fac
bad=0; tot=0; info=[]
for trial in range(12):
    N=10; amask=(1<<5)-1; full=(1<<N)-1
    F=rand_form(N,0.35,rng.choice([0.02,0.04]))
    Fa={m for m in F if m&~amask==0}; Fb={m for m in F if m&amask==0}; C=F-Fa-Fb
    Z=1 if full in E(F) else 0
    fac=cut_factor(C,amask)
    # check factorisation
    chk=set()
    for P,R in fac: chk^=pmul(P,R)
    assert chk==C
    Ea=E(Fa); Eb=E(Fb); Z2=0; rho=len(fac)
    for J in range(1<<rho):
        PA={0}; PB={0}
        for j in range(rho):
            if (J>>j)&1: PA=pmul(PA,fac[j][0]); PB=pmul(PB,fac[j][1])
        ta=amask in pmul(Ea,PA); tb=(full&~amask) in pmul(Eb,PB)
        Z2^=int(ta and tb)
    tot+=1; bad+=(Z!=Z2); info.append((len(C),rho))
print('mismatches',bad,'/',tot,'  (crossing monomials, cut rank):',info)
