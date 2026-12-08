#!/usr/bin/env python3
# Second AI audit, run 105: Sections 282 to 285 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
# (R464 RZ, R465 PATH, R466 SMALLC, R467 CON84).  Standard library only.
#  A. Brute force over ALL graphs on 5 vertices: random monotone circuits with clique leaves,
#     approximation exactly as in the Setting of Section 282 (AND: unions of size <= l, no plucking;
#     OR: union, then pluck sunflowers with P petals while more than L terms).  Checks RZ (i), (ii),
#     the term count at AND outputs, and the sentence of PATH (i) 'so C~ is off'.
#  B. Exact positive error of one plucking step under G(n,p): p^C(z,2) * prod_i (1 - p^(e_i)).
#  C. The table of Section 282 recomputed (log-space floats), and the same bound when P is large
#     enough that one plucking step with a core of at most one vertex has positive error <= 1/e.
import itertools, math, random
random.seed(20261208)

# ---------- A ----------
n = 5
V = range(n)
E = list(itertools.combinations(V, 2)); m = len(E); NG = 1 << m
eidx = {e: i for i, e in enumerate(E)}
def emask(T):
    vs = [v for v in V if T >> v & 1]
    return sum(1 << eidx[e] for e in itertools.combinations(vs, 2))
FULL = (1 << NG) - 1
_tt = {}
def clique_tt(T):                      # truth table (bitset over all graphs) of 'T is a clique'
    if T not in _tt:
        em = emask(T); t = 0
        for G in range(NG):
            if G & em == em: t |= 1 << G
        _tt[T] = t
    return _tt[T]
def tt_terms(terms):
    t = 0
    for T in terms: t |= clique_tt(T)
    return t
pc = lambda x: bin(x).count("1")
def find_sunflower(terms, P):
    ts = sorted(terms)
    for comb in itertools.combinations(ts, P):
        Z = comb[0] & comb[1]
        if all((a & b) == Z for a, b in itertools.combinations(comb, 2)): return comb, Z
    return None
def run_circuit(l, L, P, ngates, stats):
    leaves = [T for T in range(1 << n) if 2 <= pc(T) <= l]
    nodes = []                          # (kind, exact tt, approx terms, approx tt)
    for _ in range(6):
        T = random.choice(leaves); nodes.append(("leaf", clique_tt(T), frozenset([T]), clique_tt(T)))
    neg_and = 0; pos_any = 0; bad = []
    for _ in range(ngates):
        a, b = random.sample(range(len(nodes)), 2)
        (_, ea, Aa, ta), (_, eb, Ab, tb) = nodes[a], nodes[b]
        if random.random() < 0.5:
            ex = ea & eb; op = ta & tb
            terms = frozenset(x | y for x in Aa for y in Ab if pc(x | y) <= l)
            at = tt_terms(terms)
            if at & ~op & FULL: bad.append("AND gate with a positive error")
            neg_and |= op & ~at & FULL
            stats["and_terms_max"] = max(stats["and_terms_max"], len(terms))
            if len(terms) > L: stats["and_over_L"] += 1
            nodes.append(("and", ex, terms, at))
        else:
            ex = ea | eb; op = ta | tb
            terms = set(Aa | Ab)
            while len(terms) > L:
                s = find_sunflower(terms, P)
                if s is None: stats["no_sunflower"] += 1; break
                comb, Z = s
                terms -= set(comb); terms.add(Z); stats["plucks"] += 1
                if pc(Z) <= 1: stats["plucks_core_le1"] += 1
            terms = frozenset(terms); at = tt_terms(terms)
            if op & ~at & FULL: bad.append("OR gate with a negative error")
            pos_any |= at & ~op & FULL
            nodes.append(("or", ex, terms, at))
        stats["gates"] += 1
    _, C, _, Ct = nodes[-1]
    if (C & ~Ct & FULL) & ~neg_and: bad.append("RZ (ii) first implication fails")
    if (Ct & ~C & FULL) & ~pos_any: bad.append("RZ (ii) second implication fails")
    # PATH (i): is there a graph with D_g = 1 at some AND gate while C~ = 1 ?
    if neg_and & Ct: stats["neg_error_with_Capprox_on"] += 1
    if Ct == FULL: stats["approx_constant_one"] += 1
    return bad
print("A. all graphs on 5 vertices; random circuits, 6 leaves, 12 gates")
for (l, L, P) in ((3, 3, 2), (3, 4, 3), (3, 6, 3), (4, 5, 3)):
    stats = dict(gates=0, plucks=0, plucks_core_le1=0, and_terms_max=0, and_over_L=0, no_sunflower=0,
                 neg_error_with_Capprox_on=0, approx_constant_one=0)
    bad = []
    for _ in range(300): bad += run_circuit(l, L, P, 12, stats)
    print("   l=%d L=%d P=%d: violations of RZ (i)/(ii): %d; %s" % (l, L, P, len(bad), stats))

# ---------- B ----------
print("B. exact positive error of one plucking step (enumeration of the edges involved) against")
print("   p^C(z,2) * prod_i (1 - p^(e_i)), e_i = C(|T_i|,2) - C(z,2)")
def pluck_err_enum(petals, core, p):
    es = sorted(set(e for T in petals + [core] for e in itertools.combinations(sorted(T), 2)))
    tot = 0.0
    for bits in itertools.product((0, 1), repeat=len(es)):
        pres = {e for e, b in zip(es, bits) if b}
        cl = lambda T: all(e in pres for e in itertools.combinations(sorted(T), 2))
        if cl(core) and not any(cl(T) for T in petals):
            k1 = sum(bits); tot += p ** k1 * (1 - p) ** (len(es) - k1)
    return tot
for petals, core in (([{0,1,2},{0,3,4},{0,5,6}], {0}), ([{0,1,2},{0,1,3},{0,1,4}], {0,1}),
                     ([{0,1,2},{3,4,5}], set()), ([{0,1,2,3},{0,1,2,4},{0,1,2,5}], {0,1,2})):
    for p in (0.14, 0.4):
        z = len(core); f = p ** math.comb(z, 2)
        for T in petals: f *= 1 - p ** (math.comb(len(T), 2) - math.comb(z, 2))
        print("   petals %s core %s p=%.2f: enumeration %.6f formula %.6f" % (petals, core or "{}", p, pluck_err_enum(petals, core, p), f))

# ---------- C ----------
def lff(x, a): return sum(math.log(x - i) for i in range(a))
# n = 2^bits is handled through ln n: ln [n]_a = a ln n up to a relative error below 2^-50 for bits >= 64
def lffN(lnN, a): return a * lnN
def lbinomN(lnN, k_): return k_ * lnN - math.lgamma(k_ + 1)
print("C. Section 282 table (log2 L, log2 kappa_large, exponent of n) and the positive error of ONE")
print("   plucking step with a core of at most one vertex and P petals of size l: (1 - p^C(l,2))^P")
for bits in (64, 256, 1024):
    lnN = bits * math.log(2); k = int(round(lnN)); l = k // 2
    lp = -lbinomN(lnN, k) / math.comb(k, 2)        # ln p at threshold density
    for P in (2, k):
        logL = (l * math.log(P - 1) if P > 2 else 0.0) + math.lgamma(l + 1)
        lk = 2 * logL + lff(k, l + 1) - lffN(lnN, l + 1)
        lS = math.log(0.5) - lk
        lq = math.comb(l, 2) * lp               # ln of p^C(l,2)
        # 1 - (1-q)^P <= P q
        print("   bits %d k %d l %d P %d: log2 L %.1f log2 kappa %.1f S >= n^%.1f ; p=%.4f ; "
              "1 - (positive error of one such pluck) <= P p^C(l,2) = 10^%.0f"
              % (bits, k, l, P, logL / math.log(2), lk / math.log(2), lS / lnN, math.exp(lp),
                 (math.log(P) + lq) / math.log(10)))
print("   Same bound with P = p^(-C(l,2)) (one such pluck then has positive error about 1/e; a smaller")
print("   error needs a larger P), L = P^l l!, S >= 1/(2 L^2 [k]_(l+1)/[n]_(l+1)), best l:")
for bits in (64, 256, 1024, 4096):
    lnN = bits * math.log(2); k = int(round(lnN))
    lp = -lbinomN(lnN, k) / math.comb(k, 2)
    rows = []
    for l in range(2, k // 2 + 1):
        logP = -math.comb(l, 2) * lp
        logL = l * logP + math.lgamma(l + 1)
        lS = math.log(0.5) - (2 * logL + lff(k, l + 1) - lffN(lnN, l + 1))
        rows.append((lS / lnN, l))
    best = max(rows); half = rows[-1]
    print("   bits %d k %d: best l = %d gives S >= n^%.2f (sqrt(k) = %.1f); l = 2,3,4,5,6: %s; l = k/2 = %d gives n^%.0f (vacuous)"
          % (bits, k, best[1], best[0], math.sqrt(k), " ".join("%.2f" % r[0] for r in rows[:5]), half[1], half[0]))
