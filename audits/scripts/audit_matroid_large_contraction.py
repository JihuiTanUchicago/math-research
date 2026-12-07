#!/usr/bin/env python3
# Audit run 88 (second AI audit): MONOTONE_MATROID_LARGE_CONTRACTION_ROBUSTNESS_CHATGPT.md
# Python 3 standard library only. Usage: python3 audit_matroid_large_contraction.py [null|prune|params|all]
import sys, math, itertools, random
from fractions import Fraction

def rank(vecs):
    vecs = list(vecs); r = 0
    while vecs:
        x = vecs.pop()
        if x:
            r += 1; low = x & -x
            vecs = [y ^ x if y & low else y for y in vecs]
    return r

# ---- Section 1: Pr[nullity(k x u uniform matrix) >= l] <= 2^(-l (k - u)), exact rank law
def rank_law(k, u):
    # number of k x u matrices over GF(2) of rank j: prod_{i<j} (2^k - 2^i)(2^u - 2^i)/(2^j - 2^i)
    out = []
    for j in range(min(k, u) + 1):
        c = Fraction(1)
        for i in range(j): c *= Fraction((2**k - 2**i) * (2**u - 2**i), 2**j - 2**i)
        out.append(c / 2**(k * u))
    assert sum(out) == 1
    return out

def mode_null():
    print("null: Section 1, fixed U: Pr[nullity >= l] <= 2^(-l (k - u)) (exact rank law of a k x u uniform matrix)")
    worst = Fraction(0); cases = 0
    for k in range(1, 15):
        for u in range(1, k + 1):
            law = rank_law(k, u)
            for l in range(1, u + 1):
                pr = sum(law[j] for j in range(len(law)) if u - j >= l)
                ratio = pr * 2**(l * (k - u)); cases += 1
                if ratio > worst: worst = ratio; arg = (k, u, l)
    print(f"      {cases} cases k <= 14: max Pr / bound = {float(worst):.4f} at (k, u, l) = {arg} (must be <= 1)")
    # brute-force confirmation of the rank law for one small case
    k, u = 3, 3; cnt = [0] * 4
    for bits in range(1 << (k * u)):
        cols = [(bits >> (k * c)) & (2**k - 1) for c in range(u)]
        cnt[rank(cols)] += 1
    print(f"      3 x 3 brute force rank counts {cnt}; formula {[int(x * 512) for x in rank_law(3, 3)]}")
    # number of column sets of size <= k against (r + 1)^k
    bad = sum(1 for r in range(2, 60) for k in range(2, r + 1) if sum(math.comb(r, j) for j in range(k + 1)) > (r + 1)**k)
    print(f"      sum_(j <= k) C(r, j) <= (r + 1)^k for 2 <= k <= r < 60: violations {bad}")

# ---- Section 2: deterministic pruning lemma, abstract form:
# if every column set U with |U| <= |S| + l t has nullity < l, then the quotient by span(S) (columns outside S and T)
# has no l pairwise disjoint dependent sets of size <= t, and greedy pruning removes at most (l - 1) t columns.
def reduce_mod(basis_rows, x):
    for b in basis_rows:
        low = b & -b
        if x & low: x ^= b
    return x

def echelon(vecs):
    rows = []
    for x in vecs:
        for b in rows:
            if x & (b & -b): x ^= b
        if x:
            low = x & -x
            rows = [b ^ x if b & low else b for b in rows] + [x]
    return rows

def mode_prune():
    print("prune: Section 2 in abstract form (hypothesis checked by brute force on random matrices)")
    rnd = random.Random(19)
    stats = {"hyp_true": 0, "hyp_false": 0, "viol": 0, "maxP": 0, "tight": 0}
    for trial in range(6000):
        k = rnd.randint(4, 7); r = rnd.randint(k + 2, 11)
        cols = [rnd.getrandbits(k) for _ in range(r)]
        s = rnd.randint(0, k - 2)
        S = rnd.sample(range(r), s)
        if rank([cols[i] for i in S]) < s: continue
        rest = [i for i in range(r) if i not in S]
        T = rnd.sample(rest, rnd.randint(0, 2)); out = [i for i in rest if i not in T]
        l = rnd.randint(1, 3); t = rnd.randint(1, 3)
        # hypothesis: nullity(M_U) < l for all |U| <= s + l t
        hyp = True
        for size in range(1, min(r, s + l * t) + 1):
            for U in itertools.combinations(range(r), size):
                if size - rank([cols[i] for i in U]) >= l: hyp = False; break
            if not hyp: break
        ech = echelon([cols[i] for i in S])
        qc = {i: reduce_mod(ech, cols[i]) for i in out}
        def dep_sets(avail):
            for size in range(1, t + 1):
                for V in itertools.combinations(avail, size):
                    if rank([qc[i] for i in V]) < size: return V
            return None
        # greedy pruning
        avail = list(out); P = []; nsets = 0
        while True:
            V = dep_sets(avail)
            if V is None: break
            nsets += 1; P += list(V); avail = [i for i in avail if i not in V]
        if hyp:
            stats["hyp_true"] += 1
            if nsets >= l or len(P) > (l - 1) * t: stats["viol"] += 1
            stats["maxP"] = max(stats["maxP"], len(P))
            if len(P) == (l - 1) * t and l > 1: stats["tight"] += 1
            # after pruning: no dependency on <= t columns
            assert dep_sets(avail) is None
        else:
            stats["hyp_false"] += 1
    print(f"      trials with hypothesis true: {stats['hyp_true']}, false: {stats['hyp_false']}; violations of the conclusion: {stats['viol']};"
          f" largest |P|: {stats['maxP']}; cases with |P| = (l - 1) t: {stats['tight']}")

# ---- Section 3: parameter arithmetic
def mode_params():
    print("params: Section 3 with k = ceil(4 a ln a), r = ceil(C a^1.5 ln a), l = ceil(8 log2(r+1)), t = floor(k / (4 l)), d0 = floor(r/8)")
    print("        columns: a, C, k, r, l, t, |P| <= (l-1) t, k/4, r/4 - r/16 - k/4 - r/8 (must be > 0), d0 / (2k), d0 / (k sqrt t),")
    print("        union bounds (log2): primal distance k - r/(8 ln 2) (must be << 0), dual distance a log2(r+1) - k (must be << 0)")
    for C in (8, 64):
        for a in (10**2, 10**4, 10**6, 10**9):
            k = math.ceil(4 * a * math.log(a)); r = math.ceil(C * a**1.5 * math.log(a))
            l = math.ceil(8 * math.log2(r + 1)); t = k // (4 * l); d0 = r // 8
            print(f"        a = {a:.0e}, C = {C}: k = {k:.3e}, r = {r:.3e}, l = {l}, t = {t} (t/a = {t / a:.4f}), |P| <= {(l - 1) * t:.3e} <= k/4 = {k / 4:.3e}: {(l - 1) * t <= k / 4};"
                  f" slack {r / 4 - r // 16 - k / 4 - r / 8:.3e}; d0/(2k) = {d0 / (2 * k):.2f}; d0/(k sqrt t) = {d0 / (k * math.sqrt(max(t, 1))):.3f};"
                  f" {k - r / (8 * math.log(2)):.3e}, {a * math.log2(r + 1) - k:.3e}")
    print("        general q: q^2 >= 32 k log2(r+1) implies t_q >= 2 and l_q t_q <= q/2; check on a grid")
    bad = 0; n = 0
    for k in (50, 200, 1000, 5000):
        for r in (k, 4 * k, k * k):
            for q in range(1, k + 1):
                if q * q < 32 * k * math.log2(r + 1): continue
                lq = math.ceil(4 * k * math.log2(r + 1) / q); tq = q // (2 * lq); n += 1
                if tq < 2 or lq * tq > q // 2 or (k - q) + lq * tq > k - math.ceil(q / 2) or tq > q * q / (8 * k * math.log2(r + 1)) or tq < q * q / (32 * k * math.log2(r + 1)):
                    bad += 1
    print(f"        {n} (k, r, q) triples: violations {bad}")

MODES = {"null": mode_null, "prune": mode_prune, "params": mode_params}
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for kname, f in MODES.items():
        if which in (kname, "all"): f()
