#!/usr/bin/env python3
"""Auditor script (run 83): MILESTONE_B_FILTERS Sections 131 to 136 (rounds 1271 to 1276; R331 to R336).
Standard library only.  Modes (default: all):
  dec  : decoding lemma behind auditor Lemma ENC.  For a hypergraph E of rank <= w, a set G is VALID if it meets every edge
         and is a union of inclusion-minimal traces {e & G}.  The branching procedure of the audit must list every valid G.
  enc  : on 5 vertices, exact: (a) every minimal vertex repair is V(F) for an inclusion-minimal missing set F;
         (b) Pr[B'_{v0}] <= sum_G a^|V(G)| Pr_W[G valid for W]  (union bound of Lemma ENC);
         (c) sum_G Pr_W[D(W)=0, G valid] <= (number of decodings) * rho^|G| by the map W -> W + G.
  hvy  : interface gap R331 / R332: kind (i) repairs through terms with a second (present) heavy pair; light residuals empty.
  eta  : calibration of Section 132: eta_h for a triangle pair of F182's DNF.
  unif : E[number of valid G of size k; D = 0] stays bounded when the number of terms grows (width 3, 12 variables).
  exp  : exponents of R335 / R336 (first-regime bound and the 'mu_far >= mu/2' condition)."""
import sys, random, itertools
from fractions import Fraction as Fr
pc = lambda x: bin(x).count("1")

# ---------- decoding ----------
def valid(E, G):
    if any(e & G == 0 for e in E): return False
    tr = set(e & G for e in E)
    mins = [t for t in tr if not any(u != t and u & t == u for u in tr)]
    c = 0
    for t in mins: c |= t
    return c == G
def subsets(m):
    s = m
    while s:
        yield s
        s = (s - 1) & m
def decode(E, k):
    """all sets reachable by the branching procedure (E is an ordered list); returns set of final G0 and number of leaves"""
    out = set(); leaves = [0]
    def rec(X, G0):
        if pc(G0) > k: return
        for e in E:                      # phase A: first edge not hit
            if e & G0 == 0:
                for A in subsets(e & ~X): rec(X | e, G0 | A)
                return
        leaves[0] += 1; out.add(G0)      # guess 'stop'
        for B in subsets(G0):            # phase B: guess B = F & G0
            for e in E:
                if (e & G0) & ~B == 0:   # first edge of E_B
                    for A in subsets(e & ~X): rec(X | e, G0 | A)
                    break
    rec(0, 0)
    return out, leaves[0]
def dec():
    rng = random.Random(83); tot = miss = 0; worst = 0
    for trial in range(400):
        m = rng.randint(5, 9); w = rng.randint(1, 3)
        E = list({sum(1 << i for i in rng.sample(range(m), rng.randint(1, w))) for _ in range(rng.randint(1, 9))})
        k = rng.randint(1, 5)
        truth = {G for G in range(1, 1 << m) if pc(G) <= k and valid(E, G)}
        got, leaves = decode(E, k)
        tot += len(truth); miss += len(truth - got); worst = max(worst, len(truth))
        assert len(truth) <= 2 ** (k * (k + w + 1))
    print("dec: 400 random hypergraphs (5..9 points, rank <= 3, |G| <= k <= 5): %d valid sets in total, missed by the branching procedure: %d; largest number of valid sets for one hypergraph: %d" % (tot, miss, worst))

# ---------- 5 vertices ----------
n = 5
P = [(u, v) for u in range(n) for v in range(u + 1, n)]
PI = {e: i for i, e in enumerate(P)}
FULL = (1 << len(P)) - 1
def Vmask(pm):
    v = 0
    for i, e in enumerate(P):
        if pm >> i & 1: v |= 1 << e[0] | 1 << e[1]
    return v
EKT = [sum(1 << PI[e] for e in P if K >> e[0] & 1 and K >> e[1] & 1) for K in range(1 << n)]
def minimal(sets):
    sets = set(sets)
    return [s for s in sets if not any(t != s and t & s == t for t in sets)]
def random_dnf(rng, maxterms=6):
    D = []
    for _ in range(rng.randint(1, maxterms)):
        vs = rng.sample(range(n), rng.randint(2, 4))
        cand = [PI[tuple(sorted(e))] for e in itertools.combinations(vs, 2)]
        D.append(sum(1 << i for i in rng.sample(cand, rng.randint(1, len(cand)))))
    return list(set(D))
def enc():
    rng = random.Random(831); pp = Fr(1, 2); a = Fr(1, 5); bad_a = bad_b = bad_c = 0; tests = 0; worst = Fr(0)
    for trial in range(40):
        D = random_dnf(rng); q = max(pc(t) for t in D)
        for v0 in (2, 3, 4):
            lhs = Fr(0); rhs = Fr(0); cnt = {}
            for W in range(1 << len(P)):
                if any(t & W == t for t in D): continue
                pw = pp ** pc(W) * (1 - pp) ** (len(P) - pc(W))
                miss = [t & ~W for t in D]
                mm = minimal(miss)                               # inclusion-minimal missing sets
                # (a) minimal vertex repairs by brute force
                reps = [U for U in range(1 << n) if any(t & ~(W | EKT[U]) == 0 for t in D)]
                mr = minimal(reps)
                if set(mr) - set(Vmask(F) for F in mm): bad_a += 1
                # unions G of at most v0 minimal missing sets
                Gs = set()
                for r in range(1, v0 + 1):
                    for fam in itertools.combinations(mm, r):
                        g = 0
                        for F in fam: g |= F
                        Gs.add(g)
                for g in Gs:
                    if pc(Vmask(g)) >= v0: rhs += pw * a ** pc(Vmask(g))
                    cnt[(W | g, pc(g))] = cnt.get((W | g, pc(g)), 0) + 1
                for K in range(1 << n):
                    u = 0
                    for r in mr:
                        if r & K == r: u |= r
                    if pc(u) >= v0: lhs += pw * a ** pc(K) * (1 - a) ** (n - pc(K))
            tests += 1
            if lhs > rhs: bad_b += 1
            if rhs: worst = max(worst, lhs / rhs)
            for (W1, k), c in cnt.items():
                if c > 2 ** (k * (k + q + 1)): bad_c += 1
    print("enc: %d exact tests (random DNFs on 5 vertices, v0 = 2, 3, 4): minimal repair not of the form V(minimal missing set): %d; union bound violated: %d (largest Pr[B'] / bound = %.3f); decoding count above 2^(k(k+q+1)): %d" % (tests, bad_a, bad_b, float(worst), bad_c))

def hvy():
    # D = (h1 or h2) and (g1 or g2) as a DNF of four 2-pair terms; every pair has degree 2 (heavy for d = 1), light residuals are empty
    h1, h2, g1, g2 = (1 << PI[(0, 1)]), (1 << PI[(0, 2)]), (1 << PI[(1, 2)]), (1 << PI[(3, 4)])
    D = [h1 | g1, h1 | g2, h2 | g1, h2 | g2]; pp = Fr(1, 2); a = Fr(1, 10); pr = Fr(0)
    for W in range(1 << len(P)):
        if any(t & W == t for t in D): continue
        pw = pp ** pc(W) * (1 - pp) ** (len(P) - pc(W))
        kind1 = [Vmask(1 << i) for i in range(len(P)) if not W >> i & 1 and any(t >> i & 1 and t & ~(W | 1 << i) == 0 for t in D)]
        for K in range(1 << n):
            u = 0
            for r in kind1:
                if r & K == r: u |= r
            if pc(u) >= 4: pr += pw * a ** pc(K) * (1 - a) ** (n - pc(K))
    print("hvy: D = (h1 or h2) and (g1 or g2), d = 1 (all four pairs heavy, all light residuals empty, R = 0): Pr[D(W) = 0, union of kind (i) repairs >= 4] = %s = %.3e > 0 (a = 1/10; a^4 = 1e-4); step (2) of Section 131 bounds it by C prod nu_h = 0" % (pr, float(pr)))

def eta():
    pp = Fr(1, 2); e0 = PI[(0, 1)]; h = PI[(2, 3)]
    tri = [sum(1 << PI[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(n), 3)]
    res = [(t | 1 << e0) & ~(1 << h) for t in tri if t >> h & 1]
    fail = Fr(0)
    for W in range(1 << len(P)):
        if W >> h & 1: continue           # R_h does not involve h: enumerate W - h
        if not any(t & W == t for t in res): fail += pp ** pc(W) * (1 - pp) ** (len(P) - 1 - pc(W))
    form = (1 - pp) + pp * (1 - pp ** 2) ** (n - 2)
    print("eta: F182's DNF on 5 vertices, e0 = {0,1}, triangle pair h = {2,3}: eta_h = %s (formula (1 - p') + p'(1 - p'^2)^(n-2) = %s); eta_h >= 1 - p' = %s for every n: NOT exponentially small" % (fail, form, 1 - pp))

def exps():
    print("exp: exponents of n (o(1) terms dropped), a = n^-1, split mu* = n^delta, A = n^(delta - 1): first-regime bound a A^(v0-1) = n^(-1 - (1 - delta)(v0 - 1)); threshold of (*'): n^-4")
    for name, delta in (("R335, mu* = n^(1/8)", Fr(1, 8)), ("R336, mu* = n^(1/2)", Fr(1, 2))):
        row = ", ".join("v0 = %d: %s" % (v0, -1 - (1 - delta) * (v0 - 1)) for v0 in (5, 6, 7, 8))
        need = min(v0 for v0 in range(2, 40) if -1 - (1 - delta) * (v0 - 1) < -4)
        print("     %s: %s; smallest v0 with exponent < -4: %d" % (name, row, need))
    print("     R336 far terms: d |Z|^2 = n^(1/2 - eps + 2 kexp) with |K| <= n^kexp must be <= mu/2 for mu >= n^(1/2): needs kexp < eps/2; the text takes kexp = 1/8:")
    for eps in (Fr(1, 10), Fr(1, 5), Fr(1, 4), Fr(1, 3)):
        print("       eps = %s: exponent of d |Z|^2 = %s (%s 1/2)" % (eps, Fr(1, 2) - eps + Fr(1, 4), "<=" if Fr(1, 2) - eps + Fr(1, 4) <= Fr(1, 2) else ">"))
    print("     R335 far terms: d (|K| + s v0)^2 with |K| < n^(1/16) is d n^(1/8)(1 + o(1)) > n^(1/8)/2 for every d >= 1: the tail threshold must be lowered (n^(1/32) works for d, s = n^(o(1)))")

def unif():
    """abstract variables (m = 12), width <= 3, p = 1/2: S_k = E[ #{G valid for W, |G| = k} ; D(W) = 0 ] against the number of terms"""
    rng = random.Random(832); m = 12; best = {}
    for L in (1, 2, 4, 8, 16, 32, 64, 128):
        for rep in range(6):
            D = list({sum(1 << i for i in rng.sample(range(m), rng.randint(1, 3))) for _ in range(L)})
            S = [0, 0, 0, 0]
            for W in range(1 << m):
                if any(t & W == t for t in D): continue
                mm = minimal([t & ~W for t in D]); Gs = set()
                for r in (1, 2, 3):
                    for fam in itertools.combinations(mm, r):
                        g = 0
                        for F in fam: g |= F
                        if pc(g) <= 3: Gs.add(g)
                for g in Gs: S[pc(g)] += 1
            for k in (1, 2, 3): best[(L, k)] = max(best.get((L, k), 0), S[k] / 2 ** m)
    print("unif: random width-3 DNFs on 12 variables, p = 1/2; max over 6 DNFs of S_k = E[#valid G with |G| = k; D = 0]  (k = 1: bound w (1-p)/p = 3)")
    for L in (1, 2, 4, 8, 16, 32, 64, 128):
        print("     %3d terms: S_1 = %.3f, S_2 = %.3f, S_3 = %.3f" % (L, best[(L, 1)], best[(L, 2)], best[(L, 3)]))

modes = dict(dec=dec, enc=enc, hvy=hvy, eta=eta, exp=exps, unif=unif)
for m in (sys.argv[1:] or ["dec", "hvy", "eta", "exp", "enc", "unif"]): modes[m]()
