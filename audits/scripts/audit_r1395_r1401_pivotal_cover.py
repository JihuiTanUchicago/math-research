# Auditor script, run 101: MILESTONE_B_FILTERS Sections 256 to 262 (rounds 1395 to 1401; R438 to R444).
# Standard library only. Exact enumeration over all graphs on NV = 5 vertices (1024 graphs), planted k = 3.
# Usage: python3 audits/scripts/audit_r1395_r1401_pivotal_cover.py     (about 1 minute)
import itertools, math, random
from fractions import Fraction as Fr
random.seed(1395)
NV = 5; KK = 3
V = range(NV)
E = list(itertools.combinations(V, 2)); NE = len(E); eid = {e: i for i, e in enumerate(E)}
NG = 1 << NE
def emask(S): return sum(1 << eid[e] for e in itertools.combinations(sorted(S), 2))
SUBS = {a: [(S, emask(S)) for S in itertools.combinations(V, a)] for a in range(2, NV + 1)}
KS = [emask(S) for S in itertools.combinations(V, KK)]
POP = [bin(g).count("1") for g in range(NG)]
def weights(p): return [p ** POP[g] * (1 - p) ** (NE - POP[g]) for g in range(NG)]
def w_a(a, k=KK, n=NV): return Fr(math.perm(k, a), math.perm(n, a)) if a <= k else Fr(0)
def OR_of(masks): return [int(any(g & m == m for m in masks)) for g in range(NG)]
def P(f, W): return sum(W[g] for g in range(NG) if f[g])
def adv_joint(f, W, on=True):
    # P[f(Y)=1, f(N)=0] (on) or P[f(Y)=0, f(N)=1] (off), Y = N + E(K), K uniform k-set
    t = 0.0
    for g in range(NG):
        for km in KS:
            a, b = f[g | km], f[g]
            if (on and a == 1 and b == 0) or ((not on) and a == 0 and b == 1): t += W[g]
    return t / len(KS)
def min_switch_sets(f, g, mode):
    # minimal vertex sets V' (|V'| <= KK) whose edge addition changes f at g; mode 'on' (0->1), 'off' (1->0), 'both'
    out = []
    for a in range(2, KK + 1):
        for S, m in SUBS[a]:
            x, y = f[g], f[g | m]
            ok = (x != y) if mode == 'both' else ((x == 0 and y == 1) if mode == 'on' else (x == 1 and y == 0))
            if not ok: continue
            if any(set(S2) < set(S) and f[g | m2] != f[g] for b in range(2, a) for S2, m2 in SUBS[b]): continue
            out.append(S)
    return out
TRI = [emask(S) for S in itertools.combinations(V, 3)]

print("T1 PAIR (R438): E N_2 = (1-p) dP/dp and E N_2 <= C(l,2)(1-p)P[A]/p, exact, 60 random triangle families x 3 densities")
bad = 0; worst = 0.0
for trial in range(60):
    fam = random.sample(TRI, random.randint(1, 8)); A = OR_of(fam)
    for p in (0.2, 0.5, 0.8):
        W = weights(p)
        EN2 = sum(W[g] * sum(1 for i in range(NE) if A[g] == 0 and A[g | 1 << i] == 1) for g in range(NG))
        h = 1e-5; dP = (P(A, weights(p + h)) - P(A, weights(p - h))) / (2 * h)
        if abs(EN2 - (1 - p) * dP) > 1e-6: bad += 1
        bnd = 3 * (1 - p) * P(A, W) / p
        if EN2 > bnd + 1e-12: bad += 1
        worst = max(worst, EN2 / bnd)
print(f"   violations {bad}; max E N_2 / bound = {worst:.3f}")

print("T2 MIX (R439), exact at n = 5, k = 3, l = 3 (Delta = ordered pairs of distinct terms sharing an edge)")
bad = 0; worst = 0.0; bad_ii = 0; ex = None
for trial in range(60):
    fam = random.sample(TRI, random.randint(1, 8)); A = OR_of(fam)
    for p in (0.2, 0.4, 0.6):
        W = weights(p); mu = len(fam) * p ** 3
        Delta = sum(p ** bin(a | b).count("1") for a in fam for b in fam if a != b and a & b)
        adv = adv_joint(A, W)
        mix = 3 * float(w_a(2)) * (1 - p) / p + (1 + Delta / mu) * float(w_a(3)) * p ** -3
        if adv > mix + 1e-12: bad += 1
        worst = max(worst, adv / mix)
        # 'exact fact (ii)': E N_a = p^(-C(a,2)) E M_a ?  (a = 2 and a = 3; all pivotal a-sets)
        for a in (2, 3):
            ENa = sum(W[g] for g in range(NG) for S, m in SUBS[a] if A[g] == 0 and A[g | m] == 1)
            EMa = sum(W[g] for g in range(NG) for S, m in SUBS[a] if g & m == m and A[g] == 1 and A[g & ~m] == 0)
            c = math.comb(a, 2)
            if abs(ENa - p ** -c * EMa) > 1e-9:
                bad_ii += 1
                if ex is None and a == 3: ex = (len(fam), p, ENa, p ** -c * EMa, (1 - p ** c) * p ** -c * EMa)
            if ENa > (1 - p ** c) * p ** -c * EMa + 1e-9: bad += 1
print(f"   MIX violations (incl. corrected (ii) as inequality) {bad}; max adv/MIX = {worst:.3f}")
print(f"   fact (ii) as an equality fails in {bad_ii} of 360 cases; e.g. |F|={ex[0]} p={ex[1]} a=3: E N_3={ex[2]:.4f}, p^-3 E M_3={ex[3]:.4f}, (1-p^3)p^-3 E M_3={ex[4]:.4f}")

print("T3 MIX table (b): W with the full a-sum (log space) against the sum truncated at a = 40")
def lw(n_log, k, l, amax):
    # returns log(a>=3 part), log(a=2 part); n = exp(n_log) huge, [k]_a/[n]_a ~ [k]_a / n^a
    lp = -2 * n_log / (k - 1); p = math.exp(lp)
    a2 = math.log(math.comb(l, 2)) + math.log(k * (k - 1)) - 2 * n_log + math.log(1 - p) - lp
    ts = [math.lgamma(l + 1) - math.lgamma(a + 1) - math.lgamma(l - a + 1) + math.lgamma(k + 1) - math.lgamma(k - a + 1)
          - a * n_log - math.comb(a, 2) * lp for a in range(3, min(l, amax) + 1)]
    mx = max(ts); return mx + math.log(sum(math.exp(t - mx) for t in ts)), a2
for e in (64, 256, 1024):
    nl = e * math.log(2)
    for k in (int(nl), int(nl ** 1.5), int(nl * nl)):
        l = min(k - 1, int(math.sqrt(k * nl)))
        (s40, a2), (sf, _) = lw(nl, k, l, 40), lw(nl, k, l, 10 ** 9)
        print(f"   n=2^{e} k={k} l={l}{' (=k-1)' if l == k - 1 else ''}: log10 W truncated {(s40 - a2) / math.log(10):8.1f}   full {(sf - a2) / math.log(10):8.1f}")

print("T4 NS2 (R440) table and the remaining kernels")
for beta, p in ((1e-3, .3), (1e-3, .2), (1e-3, .1), (1e-10, .3), (1e-10, .2), (1e-10, .1)):
    L1 = math.log(1 / beta)
    L = int(L1 / -math.log(1 - p ** 4));
    while (1 - p ** 4) ** L <= beta: L -= 1
    fd = 1 - p ** 3 * (1 - (1 - p ** 4) ** L); D = int(L1 / -math.log(fd))
    while fd ** D <= beta: D -= 1
    fc = 1 - p ** 2 * (1 - fd ** D); R = int(L1 / -math.log(fc))
    while fc ** R <= beta: R -= 1
    Vn = R * D * L; mu = Vn * p ** 9
    kx = 1 - p * (1 - fc ** R)      # kernel {x} (or the empty kernel): P[no term | kernel]
    print(f"   beta={beta:g} p={p}: L={L} D={D} R={R} V={Vn:.2e} mu_B={mu:.0f} ratio={mu / L1 ** 3:.3f} exp={math.log(mu) / math.log(Vn):.3f}; kernel {{x}}: P[no term]={kx:.4f} (1-p^3={1 - p ** 3:.3f})")

print("T5 PIVG (R441)(i): P[E(Y)=1,E(N)=0] <= sum_a w_a E[#minimal on-switching a-sets], 40 random non-monotone events")
bad = 0; worst = 0.0
for trial in range(40):
    f1 = OR_of(random.sample(TRI, random.randint(1, 5))); f2 = OR_of(random.sample(TRI, random.randint(1, 5)))
    f3 = OR_of(random.sample(TRI, random.randint(1, 3)))
    Ev = [f1[g] & f2[g] & (1 - f3[g]) for g in range(NG)] if trial % 2 else [random.randint(0, 1) for g in range(NG)]
    p = random.choice((0.2, 0.4, 0.6)); W = weights(p)
    lhs = adv_joint(Ev, W)
    rhs = sum(W[g] * sum(float(w_a(len(S))) for S in min_switch_sets(Ev, g, 'on')) for g in range(NG))
    if lhs > rhs + 1e-12: bad += 1
    worst = max(worst, lhs / rhs if rhs else 0)
print(f"   violations {bad}; max lhs/rhs = {worst:.3f}")

print("T6 TV (R442)(iii): counterexample with on-switching sets only (n = 4, k = 2, m = e OR f, approximator e)")
def tv_example(p):
    p = Fr(p); n = 4; Ed = list(itertools.combinations(range(n), 2)); e, f = 0, len(Ed) - 1   # edges 01 and 23
    lhs = Fr(0); on = Fr(0); both = Fr(0)
    for g in range(1 << len(Ed)):
        w = Fr(1)
        for i in range(len(Ed)): w *= p if g >> i & 1 else 1 - p
        m = lambda h: int(bool(h >> e & 1 or h >> f & 1)); A = lambda h: h >> e & 1
        D = lambda h: m(h) - A(h)
        for K in range(len(Ed)):                       # k = 2: K is one pair
            y = g | 1 << K
            if m(y) - m(g) != A(y) - A(g): lhs += w / len(Ed)
            if D(g) == 0 and D(y) == 1: on += w / len(Ed)
            if D(g) != D(y): both += w / len(Ed)
    return lhs, on, both
for p in ("1/5", "1/2"):
    lhs, on, both = tv_example(p)
    print(f"   p={p}: P[c not constant]={lhs}  bound with on-switching pairs={on}  with two-sided switching pairs={both}")

print("T7 TV / COVER, repaired forms, random telescopings m_0..m_S (each step up or down), exact:")
print("   (a) P[c not constant] <= sum_a w_a E|Pi_a| with two-sided minimal switching sets of the D_i (distinct sets)")
print("   (b) adv(m_0) - adv(m_S) <= sum_down P[D_i switched on] + sum_up P[D_i switched off]")
print("   (c) number of switches <= 2 (alternations + 1)")
bad = [0, 0, 0]; cnt_on_fail = 0; worst = 0.0
for trial in range(40):
    S = random.randint(2, 5); cur = set(random.sample(TRI, random.randint(2, 6))); seq = [OR_of(cur)]; dirs = []
    for i in range(S):
        if random.random() < 0.5 and len(cur) > 1:
            cur = set(random.sample(sorted(cur), random.randint(1, len(cur) - 1))); dirs.append(-1)
        else:
            cur = cur | set(random.sample(TRI + [1 << j for j in range(NE)], random.randint(1, 3))); dirs.append(+1)
        seq.append(OR_of(cur))
    Ds = [[abs(seq[i][g] - seq[i + 1][g]) for g in range(NG)] for i in range(S)]
    p = random.choice((0.2, 0.4, 0.6)); W = weights(p)
    alt = sum(1 for i in range(1, S) if dirs[i] != dirs[i - 1])
    lhs = 0.0
    for g in range(NG):
        for km in KS:
            c = [seq[i][g | km] - seq[i][g] for i in range(S + 1)]
            sw = sum(1 for i in range(S) if c[i] != c[i + 1])
            if sw: lhs += W[g] / len(KS)
            if sw > 2 * (alt + 1): bad[2] += 1
    rb = ro = 0.0
    for g in range(NG):
        sb = set(); so = set()
        for Dv in Ds:
            sb.update(min_switch_sets(Dv, g, 'both')); so.update(min_switch_sets(Dv, g, 'on'))
        rb += W[g] * sum(float(w_a(len(Sx))) for Sx in sb); ro += W[g] * sum(float(w_a(len(Sx))) for Sx in so)
    if lhs > rb + 1e-12: bad[0] += 1
    if lhs > ro + 1e-12: cnt_on_fail += 1
    worst = max(worst, lhs / rb if rb else 0)
    tot = adv_joint(seq[0], W) - adv_joint(seq[-1], W)
    rhs = sum(adv_joint(Ds[i], W, on=(dirs[i] == -1)) for i in range(S))
    if tot > rhs + 1e-12: bad[1] += 1
print(f"   violations (a) {bad[0]}, (b) {bad[1]}, (c) {bad[2]}; max lhs/rhs in (a) {worst:.3f}; the on-only form of (a) fails in {cnt_on_fail} of 40 instances")

print("T8 Poincare form of CAP: E[#two-sided switching pairs of D] = (1-p) sum_e I_e(D) >= Var(D)/p, any event D; 60 events")
bad = 0; mn = 1e9
for trial in range(60):
    f1 = OR_of(random.sample(TRI, random.randint(1, 5))); f2 = OR_of(random.sample(TRI, random.randint(1, 5)))
    com = OR_of([1 << j for j in random.sample(range(NE), 2)])
    Dv = [f1[g] & f2[g] & (1 - com[g]) for g in range(NG)] if trial % 2 else [random.randint(0, 1) for g in range(NG)]
    p = random.choice((0.1, 0.3, 0.6)); W = weights(p); q = P(Dv, W)
    if q in (0.0, 1.0): continue
    EN = sum(W[g] * sum(1 for i in range(NE) if not g >> i & 1 and Dv[g] != Dv[g | 1 << i]) for g in range(NG))
    if EN < q * (1 - q) / p - 1e-12: bad += 1
    mn = min(mn, EN / (q * (1 - q) / p))
print(f"   violations {bad}; min ratio E N_2(two-sided) / (Var/p) = {mn:.3f}")
f = OR_of(random.sample(TRI, 5)); Dz = [f[g] & f[g] & (1 - f[g]) for g in range(NG)]
print(f"   g = f AND f (inputs on with probability {P(f, weights(0.5)):.2f} at p = 1/2): error D = g AND NOT A~ has {sum(Dz)} points, capacity 0")

print("T9 Section 262 table: w_2 as a power of n")
for e in (64, 256, 1024):
    nl = e * math.log(2)
    for k in (int(nl), int(nl * nl)):
        lp = -2 * nl / (k - 1); p = math.exp(lp)
        lw2 = math.log(k * (k - 1)) - 2 * nl + math.log(1 - p) - lp
        lC = math.lgamma(k + 1) - k * nl
        print(f"   n=2^{e} k={k}: p={p:.3f} w2=10^{lw2 / math.log(10):.2f}=n^{lw2 / nl:.2f}; 1/C(n,k)=n^{lC / nl:.1f}")
