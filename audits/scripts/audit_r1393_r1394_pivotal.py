# Audit run 100, second part (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 254, 255 (rounds 1393, 1394; R436, R437).
# Standard library + numpy. Usage: python3 audits/scripts/audit_r1393_r1394_pivotal.py
import sys, math, itertools, random
sys.dont_write_bytecode = True
import numpy as np
C = math.comb
random.seed(1001); rng = np.random.default_rng(1001)
nn, kk = 6, 3
E = list(itertools.combinations(range(nn),2)); eid = {e:i for i,e in enumerate(E)}
def em(V): return sum(1 << eid[e] for e in itertools.combinations(sorted(V),2))
G = np.arange(1 << len(E), dtype=np.int64); pcn = np.zeros(len(G), dtype=np.int64)
for i in range(len(E)): pcn += (G >> i) & 1
Ks = list(itertools.combinations(range(nn),kk))
subs = [V for a in range(2,kk+1) for V in itertools.combinations(range(nn),a)]
def g(x, p): return sum(C(x,a)*p**(-C(a,2))*math.perm(kk,a)/math.perm(nn,a) for a in range(2,x+1))

print("P1 Lemma PIV on n=6, k=3 (exact): adv <= minimal <= restricted (inside a term) <= all pivotal sets; restricted <= HARRIS")
viol = 0; r_all = r_res = r_min = 0.0; har = 0
for trial in range(120):
    p = random.choice((0.2,0.4,0.6)); w = p**pcn*(1-p)**(len(E)-pcn)
    pool = list(itertools.combinations(range(nn),3))+list(itertools.combinations(range(nn),4))
    terms = random.sample(pool, random.randint(1,8)); tm = [em(T) for T in terms]
    def A(H):
        out = np.zeros(len(H), bool)
        for t in tm: out |= (H & t) == t
        return out
    A0 = A(G); PX = float((w*A0).sum())
    adv = sum(float((w*A(G | em(K))).sum()) for K in Ks)/len(Ks)-PX
    piv = {}; res = {}
    for V in subs:
        H = G | em(V); piv[V] = (~A0) & A(H)
        r = np.zeros(len(G), bool)
        for T, t in zip(terms, tm):
            if set(V) <= set(T): r |= (H & t) == t
        res[V] = (~A0) & r
    b_all = b_res = b_min = 0.0
    for V in subs:
        c = C(kk,len(V))/C(nn,len(V))
        mn = piv[V].copy()
        for a in range(2,len(V)):
            for U in itertools.combinations(V,a): mn &= ~piv[U]
        b_all += c*float((w*piv[V]).sum()); b_res += c*float((w*res[V]).sum()); b_min += c*float((w*mn).sum())
    hb = (1-PX)*sum(p**C(len(T),2)*g(len(T),p) for T in terms)
    if not (adv <= b_min+1e-12 and b_min <= b_res+1e-12 and b_res <= b_all+1e-12): viol += 1
    if b_res > hb+1e-12: har += 1
    r_all = max(r_all, b_all/adv); r_res = max(r_res, b_res/adv); r_min = max(r_min, b_min/adv)
print(f"  120 families: order violations {viol}; restricted > HARRIS in {har}; max bound/adv: minimal {r_min:.2f}, restricted {r_res:.2f}, all {r_all:.2f}")

print("P2 triangle family of a u-window, n=60, k=6: the sum over ALL pivotal sets (as the lemma is worded) against the restricted sum")
n, k = 60, 6; p = n**(-2/(k-1)); f2 = k*(k-1)/(n*(n-1)); f3 = f2*(k-2)/(n-2); M = 20000
for u in (8,10,15):
    tot_all = tot_res = tot_min = 0.0; hitX = 0; hitY = 0
    iu = np.triu_indices(u,1)
    for _ in range(M):
        A_ = np.zeros((u,u), bool); A_[iu] = rng.random(len(iu[0])) < p; A_ |= A_.T
        Ai = A_.astype(np.int64); Cn = Ai @ Ai
        tri = bool((Cn*Ai).sum() > 0)
        K = rng.choice(n,k,replace=False); KU = [int(v) for v in K if v < u]
        if tri: hitX += 1; hitY += 1; continue
        P2 = (~A_) & (Cn > 0)
        N2 = int(P2[iu].sum())
        tot_res += f2*N2+f3*C(u,3)
        # minimal pivotal: pairs, and triples of the window containing no pivotal pair
        cnt3 = 0
        for a,b,c in itertools.combinations(range(u),3):
            if not (P2[a,b] or P2[a,c] or P2[b,c]): cnt3 += 1
        tot_min += f2*N2+f3*cnt3
        # all pivotal subsets of this K: S subset KU good (contains a pivotal pair or has >= 3 elements), times 2^(k-|KU|)
        good = 0
        for a in range(2,len(KU)+1):
            for S in itertools.combinations(KU,a):
                if a >= 3 or P2[S[0],S[1]]: good += 1
        tot_all += good*2**(k-len(KU))
        if good > 0: hitY += 1
    print(f"  u={u}: P_X={hitX/M:.3f} adv={(hitY-hitX)/M:.4f} (coupled, se~{math.sqrt(0.04/M):.4f}) minimal={tot_min/M:.4f} restricted={tot_res/M:.4f} all pivotal sets={tot_all/M:.3f}")

print("P3 several kernels (Section 254.2): adv(OR_j A_j) <= sum_j adv(A_j) <= sum_j GATE_j, exact on n=6, k=3, kernels {0,1},{2,3}")
viol = 0; mx = 0.0
for trial in range(60):
    p = random.choice((0.2,0.4,0.6)); w = p**pcn*(1-p)**(len(E)-pcn)
    fams = []
    for B in ((0,1),(2,3)):
        rest = [v for v in range(nn) if v not in B]
        cands = [B+(h,) for h in rest]+[B+c for c in itertools.combinations(rest,2)]
        fams.append((B, random.sample(cands, random.randint(1,5))))
    def Aof(terms, H, drop=None):
        out = np.zeros(len(H), bool)
        for T in terms:
            t = em(T)
            if drop is not None: t &= ~drop
            out |= (H & t) == t
        return out
    allterms = [T for B, ts in fams for T in ts]
    PXu = float((w*Aof(allterms,G)).sum()); advU = sum(float((w*Aof(allterms,G | em(K))).sum()) for K in Ks)/len(Ks)-PXu
    s_adv = s_gate = 0.0
    for B, ts in fams:
        eB = em(B); PXa = float((w*Aof(ts,G)).sum())
        s_adv += sum(float((w*Aof(ts,G | em(K))).sum()) for K in Ks)/len(Ks)-PXa
        PXR = float((w*Aof(ts,G,eB)).sum()); byW = {}
        for K in Ks: byW.setdefault(tuple(sorted(set(K) & set(B))), []).append(float((w*Aof(ts,G | em(K),eB)).sum()))
        s_gate += (kk*(kk-1)/(nn*(nn-1)))*(1-p)+p*max(sum(v)/len(v)-PXR for v in byW.values())
    if not (advU <= s_adv+1e-12 and s_adv <= s_gate+1e-12): viol += 1
    mx = max(mx, advU/s_gate)
print(f"  60 families: violations {viol}, max adv/GATE sum {mx:.3f}")
