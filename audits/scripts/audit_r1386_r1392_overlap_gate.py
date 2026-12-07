# Audit run 100 (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 247 to 253 (rounds 1386 to 1392, R429 to R435).
# Standard library + numpy. Usage: python3 audits/scripts/audit_r1386_r1392_overlap_gate.py
import sys, math, itertools, random
sys.dont_write_bytecode = True
import numpy as np
C = math.comb
def g(x, n, k, p): return sum(C(x,a)*p**(-C(a,2))*math.perm(k,a)/math.perm(n,a) for a in range(2,x+1))

print("T1 Section 247 table, deterministic columns (n=60, k=6)")
n, k = 60, 6; p = n**(-2/(k-1))
for l, us in ((3,(6,10,15,20,30)),(4,(8,12,16))):
    for u in us:
        mu = C(u,l)*p**C(l,2); D = sum(C(l,s)*C(u-l,l-s)*p**(C(l,2)-C(s,2)) for s in range(2,l)); Delta = mu*D
        jan = min(1.0, math.exp(-mu+Delta/2), math.exp(-mu*mu/(2*Delta)) if Delta >= mu else 1.0)
        print(f"  l={l} u={u:2d} mu={mu:.4f} Delta={Delta:.5f} Delta/mu={D:.3f} JH={g(l,n,k,p)*mu*jan:.3f} gsqrt={g(l,n,k,p)*math.sqrt(Delta/math.e):.3f} g/e={g(l,n,k,p)/math.e:.3f}")

print("T2 exact P_X and adv for the triangle family of a 6-set (Section 247 row l=3, u=6)")
u = 6; E = list(itertools.combinations(range(u),2)); eid = {e:i for i,e in enumerate(E)}
tri = [sum(1 << eid[e] for e in itertools.combinations(T,2)) for T in itertools.combinations(range(u),3)]
G = np.arange(1 << len(E), dtype=np.int64)
pc = np.zeros(len(G), dtype=np.int64)
for i in range(len(E)): pc += (G >> i) & 1
w = p**pc*(1-p)**(len(E)-pc)
def hasT(G):
    out = np.zeros(len(G), bool)
    for t in tri: out |= (G & t) == t
    return out
PX = float((w*hasT(G)).sum()); PY = 0.0
for j in range(0, k+1):
    pj = C(u,j)*C(n-u,k-j)/C(n,k)
    m = sum(1 << eid[e] for e in itertools.combinations(range(j),2))
    PY += pj*float((w*hasT(G | m)).sum())
print(f"  P_X={PX:.4f} adv={PY-PX:.4f}   (table: 0.125, 0.017)")

print("T3 SM chain on random families of 3-sets, n=6, k=3 (exact): adv <= g mu P0 and P0 <= (mu+Delta)/mu^2")
random.seed(100)
def exact_family(nn, kk, pp, terms):
    E = list(itertools.combinations(range(nn),2)); eid = {e:i for i,e in enumerate(E)}
    G = np.arange(1 << len(E), dtype=np.int64); pc = np.zeros(len(G), dtype=np.int64)
    for i in range(len(E)): pc += (G >> i) & 1
    w = pp**pc*(1-pp)**(len(E)-pc)
    tm = [sum(1 << eid[e] for e in itertools.combinations(sorted(T),2)) for T in terms]
    def val(G):
        out = np.zeros(len(G), bool)
        for t in tm: out |= (G & t) == t
        return out
    PX = float((w*val(G)).sum()); PY = 0.0
    Ks = list(itertools.combinations(range(nn),kk))
    for K in Ks:
        m = sum(1 << eid[e] for e in itertools.combinations(K,2)); PY += float((w*val(G | m)).sum())/len(Ks)
    return PX, PY-PX
worst1 = worst2 = 0.0
for trial in range(60):
    pp = random.choice((0.2,0.35,0.5,0.7)); all3 = list(itertools.combinations(range(6),3))
    terms = random.sample(all3, random.randint(1,12))
    PX, adv = exact_family(6,3,pp,terms)
    mu = len(terms)*pp**3
    Delta = sum(pp**(6-1) for a in terms for b in terms if a != b and len(set(a)&set(b)) == 2)
    gg = g(3,6,3,pp)
    worst1 = max(worst1, adv/(gg*mu*(1-PX))); worst2 = max(worst2, (1-PX)/((mu+Delta)/mu**2)); 
    assert adv <= gg*(1+Delta/mu)+1e-12
print(f"  max adv/(g mu P0) = {worst1:.3f}, max P0/((mu+Delta)/mu^2) = {worst2:.3f}, SM violated 0 of 60")

print("T4 Section 249: recursion bound and D of clique families (log space)")
def recursion(l, L1):
    Phi = {l-1: L1}
    for b in range(l-2, 1, -1):
        Phi[b] = max(2*L1, 2*L1*sum(C(l-b,bp-b)*Phi[bp] for bp in range(b+1,l)))
    return sum(C(l,b)*Phi[b] for b in range(2,l))
L64 = (64*math.log(2))**2; L256 = (256*math.log(2))**2
print(f"  L1(2^64)={L64:.0f} L1(2^256)={L256:.0f}; recursion l=6: {recursion(6,L64):.2e}, l=17: {recursion(17,L64):.2e}, l=13 (2^256): {recursion(13,L256):.2e}")
def lC(a, b): return math.lgamma(a+1)-math.lgamma(b+1)-math.lgamma(a-b+1)
def Dclique(e, k, l, u):
    lp = -2*e*math.log(2)/(k-1)
    return sum(math.exp(lC(l,s)+lC(u-l,l-s)+(C(l,2)-C(s,2))*lp) for s in range(2,l))
for e,k_,l,u in ((64,44,6,466),(64,295,17,85),(256,177,13,9.7e5),(256,2363,48,654)):
    print(f"  n=2^{e} k={k_} l={l} u={u:g}: D={Dclique(e,k_,l,u):.3g}")

print("T5 Lemma L4 on random H_B (exact enumeration of S): Delta_B < 2 L1 mu_B, mu_B < max(2 L1, 4 L1^2), Janson")
bad = 0; worst = 0.0; cnt = 0
for trial in range(400):
    m = random.randint(3,11); pp = random.choice((0.2,0.4,0.6,0.8))
    edges = [e for e in itertools.combinations(range(m),2) if random.random() < random.choice((0.2,0.5,0.9))]
    if not edges: continue
    deg = [sum(1 for e in edges if v in e) for v in range(m)]
    P = 0.0
    for S in range(1 << m):
        s = bin(S).count("1"); eS = sum(1 for (a,b) in edges if S >> a & 1 and S >> b & 1)
        P += (pp*pp)**s*(1-pp*pp)**(m-s)*(1-pp)**eS
    beta = min(P, min((1-pp**3)**d for d in deg))*(1-1e-9); L1 = math.log(1/beta)
    mu = len(edges)*pp**5; Delta = pp**8*sum(d*(d-1) for d in deg)
    jan = min(math.exp(-mu+Delta/2), math.exp(-mu*mu/(2*Delta)) if Delta >= mu else 1.0)
    cnt += 1
    if not (Delta < 2*L1*mu + 1e-12 and mu < max(2*L1, 4*L1*L1) and P <= jan + 1e-12): bad += 1
    worst = max(worst, mu/max(2*L1, 4*L1*L1))
print(f"  instances {cnt}, violations {bad}, max mu_B/max(2 L1, 4 L1^2) = {worst:.3f}")

print("T6 Section 251 table: exact maxima for complete K_m and K_(t,t) (beta = 1e-3)")
beta = 1e-3; L1 = math.log(1/beta)
def logbin(m, j, q): return lC(m,j)+j*math.log(q)+(m-j)*math.log(1-q)
def P_complete(m, pp):
    q = pp*pp; tot = 0.0
    for j in range(0, min(m,400)+1):
        t = logbin(m,j,q)+C(j,2)*math.log(1-pp)
        if t > -80: tot += math.exp(t)
    return tot
def P_bip(t_, pp):
    q = pp*pp; tot = 0.0; lb = [logbin(t_,j,q) for j in range(0, min(t_,120)+1)]
    for a in range(len(lb)):
        if lb[a] < -60: continue
        for b in range(len(lb)):
            t = lb[a]+lb[b]+a*b*math.log(1-pp)
            if t > -60: tot += math.exp(t)
    return tot
for pp, m_a, t_a in ((0.3,137,95),(0.2,372,229),(0.1,1807,1157)):
    cap = math.floor(math.log(beta)/math.log(1-pp**3))
    m = 2
    while P_complete(m+1,pp) > beta and m < cap: m += 1
    t_ = 2
    while P_bip(t_+1,pp) > beta and t_+1 < cap: t_ += 1
    print(f"  p={pp}: cap {cap}; complete: exact max m={m} (mu_B/L1={C(m,2)*pp**5/L1:.2f}; author m={m_a}, P={P_complete(m_a,pp):.2e}); "
          f"bipartite: exact max t={t_} (mu_B/L1={t_*t_*pp**5/L1:.2f}; author t={t_a}, P={P_bip(t_a,pp):.2e})")

print("T7 STARS (Section 252): exact d, r, mu_B, D(T); nested stars of depth 2 (l = 5)")
def stars(beta, pp):
    L1 = math.log(1/beta)
    d = math.floor(math.log(beta)/math.log(1-pp**3)-1e-9)
    while (1-pp**3)**d <= beta: d -= 1
    f = 1-pp*pp*(1-(1-pp**3)**d); r = math.floor(math.log(beta)/math.log(f)-1e-9)
    while f**r <= beta: r -= 1
    return L1, d, r, f
for beta in (1e-3,1e-10,1e-30):
    for pp in (0.3,0.05):
        L1, d, r, f = stars(beta, pp); mu = r*d*pp**5; DT = (r-1)*d*pp**5+(d-1)*pp**3
        # depth 2, l = 5: members B + c_i + c_ij + v; leaves: prob p^4 given K_(B,c_i,c_ij); second centres p^3; first p^2
        d2 = math.floor(math.log(beta)/math.log(1-pp**4)-1e-9)
        while (1-pp**4)**d2 <= beta: d2 -= 1
        f2 = 1-pp**3*(1-(1-pp**4)**d2); r2 = math.floor(math.log(beta)/math.log(f2)-1e-9)
        while f2**r2 <= beta: r2 -= 1
        f1 = 1-pp**2*(1-f2**r2); r1 = math.floor(math.log(beta)/math.log(f1)-1e-9)
        while f1**r1 <= beta: r1 -= 1
        mu5 = r1*r2*d2*pp**9
        print(f"  beta={beta:g} p={pp}: d={d} r={r} P0={f**r:.3e} mu_B/L1^2={mu/L1**2:.3f} D(T)/L1^2={DT/L1**2:.3f} | l=5: d={d2} r2={r2} r1={r1} "
              f"vertices={r1*(1+r2*(1+d2)):.2e} mu_B/L1^3={mu5/L1**3:.3f} P[none|K_B]={f1**r1:.2e}")

print("T8 Lemma GATE, exact on n=6, k=3: families with common edge kernel B={0,1}")
nn, kk = 6, 3; E = list(itertools.combinations(range(nn),2)); eid = {e:i for i,e in enumerate(E)}
G = np.arange(1 << len(E), dtype=np.int64); pcn = np.zeros(len(G), dtype=np.int64)
for i in range(len(E)): pcn += (G >> i) & 1
Ks = list(itertools.combinations(range(nn),kk)); viol = 0; tight = 0.0; ident = 0.0
for trial in range(80):
    pp = random.choice((0.2,0.4,0.6)); w = pp**pcn*(1-pp)**(len(E)-pcn)
    cands = [(0,1,h) for h in range(2,6)]+[(0,1)+c for c in itertools.combinations(range(2,6),2)]
    terms = random.sample(cands, random.randint(1,6))
    pet = [sum(1 << eid[e] for e in itertools.combinations(T,2) if e != (0,1)) for T in terms]
    def R(G):
        out = np.zeros(len(G), bool)
        for t in pet: out |= (G & t) == t
        return out
    eB = 1 << eid[(0,1)]
    PXR = float((w*R(G)).sum()); PXA = float((w*(R(G) & ((G & eB) > 0))).sum())
    PYA = 0.0; byW = {}
    for K in Ks:
        m = sum(1 << eid[e] for e in itertools.combinations(K,2)); GY = G | m
        PYA += float((w*(R(GY) & ((GY & eB) > 0))).sum())/len(Ks)
        W = tuple(sorted(set(K) & {0,1})); byW.setdefault(W, []).append(float((w*R(GY)).sum()))
    advA = PYA-PXA; advKB = (kk*(kk-1)/(nn*(nn-1)))*(1-pp)
    sup = max(sum(v)/len(v)-PXR for v in byW.values())
    bound = advKB+pp*sup
    if advA > bound+1e-12: viol += 1
    tight = max(tight, advA/bound)
    ident = max(ident, abs(PXA-pp*PXR))
print(f"  80 families: violations {viol}, max adv/bound {tight:.3f}, max |P_X[A] - p P_X[R]| {ident:.1e}")

print("T9 STARS advantage (Section 253): first term and the leading second-order term (x or y with one centre in K)")
for beta, pp in ((1e-3,0.3),(1e-3,0.05),(1e-10,0.2),(1e-30,0.3),(1e-30,0.05)):
    L1, d, r, f = stars(beta, pp); P0 = f**r; V = r*(d+1)+2; n_ = 10*V; k_ = round(1+2*math.log(n_)/math.log(1/pp))
    pair = k_*(k_-1)/(n_*(n_-1)); first = pair*(1-pp)*(1-P0); bp = (1-pp**3)**d
    second = 2*r*pair*pp*(P0/f)*pp*(1-pp)*(1-bp)
    leaf = 2*r*d*pair*pp*(P0/f)*pp**2*bp*(pp**2-pp**3)/(1-pp**3)
    print(f"  beta={beta:g} p={pp}: n={n_:.2e} k={k_} first={first:.2e} second(x,c)={second:.2e} ({second/first:.2%}) leaf pairs={leaf:.1e} "
          f"author bound r*pair*P0={r*pair*P0:.1e}; g(4)={g(4,n_,k_,pp):.2e} first/g={first/g(4,n_,k_,pp):.4f} E[#K in V(H)]={k_*V/n_:.1f}")

print("T10 nested stars of depth 2 (l = 5), exact enumeration on 7 vertices (r1=1, r2=2, d=1) against the product formula")
V7 = 7; E = list(itertools.combinations(range(V7),2)); eid = {e:i for i,e in enumerate(E)}
mem = [(0,1,2,3,5),(0,1,2,4,6)]          # B={0,1}, c_1=2, c_11=3 with leaf 5, c_12=4 with leaf 6
G = np.arange(1 << len(E), dtype=np.int64); pcn = np.zeros(len(G), dtype=np.int64)
for i in range(len(E)): pcn += (G >> i) & 1
for pp in (0.3,0.6):
    w = pp**pcn*(1-pp)**(len(E)-pcn); eB = 1 << eid[(0,1)]
    tm = [sum(1 << eid[e] for e in itertools.combinations(T,2)) for T in mem]
    anym = np.zeros(len(G), bool)
    for t in tm: anym |= (G & t) == t
    hasB = (G & eB) > 0
    exact = 1-float((w*anym).sum())/float((w*hasB).sum())
    f2 = 1-pp**3*(1-(1-pp**4)**1); formula = 1-pp**2*(1-f2**2)
    print(f"  p={pp}: exact P[no member | K_B]={exact:.10f} formula={formula:.10f}")
