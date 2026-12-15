#!/usr/bin/env python3
"""Audit run 242, pass 1 of proofs/MONOTONE_SHARED_MATRIX_CODE_CONTRACTION_CHATGPT.md (ChatGPT round 18).
Standard library only.  python3 audits/scripts/audit_shared_matrix_code_contraction_pass1.py
S1 Section 2: the two union bounds (exact binomial form) against Monte Carlo at toy sizes; the asymptotic
   bounds evaluated for a range of a (from which a they are < 1); hypotheses of the cited theorem.
S2 Section 3: F = B OR (A AND AND_i h_{M(p)}(x^i)) built for k = 2, r = 3, N = 2 (2^18 inputs): monotone in
   every bit, restriction to a valid description, rank is not monotone in the matrix entries.
S3 duality: swapping AND/OR (and constants) in a circuit with NOT gates computes 1 - F(1 - x).
S4 Section 4: parameters and the deficit constant.
S5 Section 6: contraction/deletion lemma by brute force; quotient predicate = restriction; truncation remark.
S6 Section 5: E_up and the general shared-description function are monotone (toy sizes).
"""
import itertools, random, math
from fractions import Fraction as Fr
random.seed(2420)

def wt(x): return bin(x).count("1")

def rank(vecs):
    basis = []
    for v in vecs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def code_dist(cols, k):
    """min weight of a nonzero codeword (phi . col_j)_j, phi nonzero in F_2^k; 0 if not full row rank"""
    return min(sum(wt(phi & c) & 1 for c in cols) for phi in range(1, 1 << k))

def dual_dist(cols):
    """min size of a nonempty set of columns with zero sum (inf if none)"""
    best = math.inf; r = len(cols)
    for size in range(1, r + 1):
        for S in itertools.combinations(range(r), size):
            x = 0
            for j in S: x ^= cols[j]
            if x == 0: return size
    return best

# ------------------------------------------------------------------ S1
def s1():
    def binom_cdf(r, w0): return Fr(sum(math.comb(r, i) for i in range(w0 + 1)), 2 ** r)
    for (k, r, w0, a) in [(4, 16, 4, 2), (5, 24, 7, 3), (10, 12, 2, 3), (9, 14, 3, 3)]:
        trials = 4000; badp = badd = 0
        for _ in range(trials):
            cols = [random.getrandbits(k) for _ in range(r)]
            if code_dist(cols, k) <= w0: badp += 1
            dd = False
            for size in range(1, a + 1):
                for S in itertools.combinations(range(r), size):
                    x = 0
                    for j in S: x ^= cols[j]
                    if x == 0: dd = True; break
                if dd: break
            badd += dd
        ub_p = float((2 ** k - 1) * binom_cdf(r, w0)); ub_d = sum(math.comb(r, i) for i in range(1, a + 1)) / 2 ** k
        sd = 4 * math.sqrt(0.25 / trials)
        assert badp / trials <= ub_p + sd and badd / trials <= ub_d + sd
        print("S1 k = %d, r = %d: Pr[dist <= %d] = %.4f <= union bound %.4f; Pr[dual dist <= %d] = %.4f <= union bound %.4f"
              % (k, r, w0, badp / trials, ub_p, a, badd / trials, ub_d))
    # Hoeffding form exp(-r/8) dominates the exact tail
    for r in range(8, 400, 4):
        assert float(binom_cdf(r, r // 4)) <= math.exp(-r / 8)
    # asymptotic bounds for a range of a, C = 100
    C = 100; first = None
    for a in [4, 8, 16, 64, 256, 2 ** 10, 2 ** 16, 2 ** 24, 2 ** 40]:
        la = math.log2(a)
        k = math.ceil(4 * a * la); r = math.ceil(C * a ** 1.5 * la)
        log2_p = k - (r / 8) / math.log(2)                              # 2^k exp(-r/8)
        log2_d = -k + math.log2(a + 1) + a * math.log2(math.e * r / a)  # 2^-k (a+1)(er/a)^a
        d0 = r // 5; ratio = d0 / (k * math.sqrt(a))
        ok = log2_p < 0 and log2_d < 0 and k < r and a < r / 2 and d0 > 2 * k and r / 4 >= d0
        if ok and first is None: first = a
        print("   a = 2^%d: k = %d, r = %d, log2(primal bound) = %.3g, log2(dual bound) = %.3g, d0/(k sqrt a) = %.2f (C/20 = %.0f), d0 > 2k: %s"
              % (round(la), k, r, log2_p, log2_d, ratio, C / 20, d0 > 2 * k))
    print("   with C = 100 all conditions hold on this grid from a = %d" % first)
    # sum_{i<=a} binom(r,i) <= (a+1)(er/a)^a
    for r in range(2, 60):
        for a in range(1, r + 1):
            assert sum(math.comb(r, i) for i in range(1, a + 1)) <= (a + 1) * (math.e * r / a) ** a

# ------------------------------------------------------------------ S2
def s2():
    k, r, N = 2, 3, 2
    kr = k * r
    def h(cols, x):  # selected columns span F_2^k
        return int(rank([cols[j] for j in range(r) if x >> j & 1]) == k)
    hcache = {}
    def F(p, q, xs):
        B = int(p & q != 0); A = int((p | q) == (1 << kr) - 1)
        if B: return 1
        if not A: return 0
        cols = [sum(((p >> (i * r + j)) & 1) << i for i in range(k)) for j in range(r)]   # entry (i, j) = bit i*r+j
        key = (p, xs)
        if key not in hcache:
            hcache[key] = int(all(h(cols, (xs >> (i * r)) & ((1 << r) - 1)) for i in range(N)))
        return hcache[key]
    nbits = 2 * kr + N * r
    tab = {}
    for p in range(1 << kr):
        for q in range(1 << kr):
            for xs in range(1 << (N * r)):
                tab[(p, q, xs)] = F(p, q, xs)
    viol = 0
    for (p, q, xs), v in tab.items():
        if v == 0: continue
        for j in range(kr):
            if not p >> j & 1: assert tab[(p | 1 << j, q, xs)] == 1
            if not q >> j & 1: assert tab[(p, q | 1 << j, xs)] == 1
        for j in range(N * r):
            if not xs >> j & 1: assert tab[(p, q, xs | 1 << j)] == 1
    # restriction to a valid description is AND_N h_M
    for p in range(1 << kr):
        q = ~p & ((1 << kr) - 1)
        cols = [sum(((p >> (i * r + j)) & 1) << i for i in range(k)) for j in range(r)]
        for xs in range(1 << (N * r)):
            assert tab[(p, q, xs)] == int(all(h(cols, (xs >> (i * r)) & 7) for i in range(N)))
    # rank is not monotone in matrix entries: I_2 spans, the all-ones 2 x 2 matrix does not
    assert rank([0b01, 0b10]) == 2 and rank([0b11, 0b11]) == 1
    print("S2 shared-description function, k = 2, r = 3, N = 2: monotone in each of the %d bits on all 2^%d inputs; valid descriptions give AND_N h_M; rank not monotone in matrix entries (I_2 -> J_2)" % (nbits, nbits))

# ------------------------------------------------------------------ S3
def s3():
    def rand_circ(n, size):
        gates = []
        for g in range(size):
            t = random.choice(["AND", "OR", "NOT", "AND", "OR", "C0", "C1"])
            gates.append((t, random.randrange(n + g), random.randrange(n + g)))
        return gates
    def ev(gates, x, n, dual=False):
        vals = [(x >> i) & 1 for i in range(n)]
        for (t, a, b) in gates:
            if dual: t = {"AND": "OR", "OR": "AND", "C0": "C1", "C1": "C0"}.get(t, t)
            vals.append({"AND": vals[a] & vals[b], "OR": vals[a] | vals[b], "NOT": 1 - vals[a], "C0": 0, "C1": 1}[t])
        return vals[-1]
    for _ in range(300):
        n = 5; g = rand_circ(n, random.randint(1, 14))
        for x in range(1 << n):
            assert ev(g, x, n, dual=True) == 1 - ev(g, x ^ 31, n)
    print("S3 duality: 300 random circuits with NOT gates, dual circuit computes 1 - F(1 - x) (same gates, same NOTs)")

# ------------------------------------------------------------------ S4
def s4():
    C = 100; worst = -math.inf; minexp = math.inf
    for e in [200, 400, 1000, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8]:
        L = e + 1; U = math.ceil(math.log2(L + 1))
        for H in (1, math.ceil(math.log2(U + 1)), 2 ** math.floor(math.log2(U))):
            a = (L * U * H) ** 2; la = math.log2(a)
            k = math.ceil(4 * a * la); r = math.ceil(C * a ** 1.5 * la)
            if math.log2(4 * k * r) >= e - 1: continue          # description does not fit yet
            # N = floor((n - 2kr)/r) >= n/(2r) - 1: log2 N >= e - 1 - log2 r - small
            logN_low = e - 1 - math.log2(r) - 1e-6
            deficit = e - logN_low - (3 * math.log2(e) + 4 * math.log2(math.log2(e)) + 3 * math.log2(H))
            worst = max(worst, deficit)
            assert r <= 3 * C * 8 * L ** 3 * U ** 4 * H ** 3 and k <= 4 * 2 * 3 * L ** 2 * U ** 3 * H ** 2 + 1
            minexp = min(minexp, math.sqrt(a) / math.log2(r) / (L * H))
    print("S4 parameters (C = 100): log n - log N - 3 log log n - 4 log log log n - 3 log H <= %.2f on the grid (an O(1) depending on C); sqrt(a)/log r >= %.3f L H" % (worst, minexp))
    assert worst < math.log2(C) + 9 and minexp > 0.05
    for d in [12, 13.5, 30, 61]:
        for U in [4, 9, 33, 1000]:
            H = 2 ** min(math.floor(d / 6), math.floor(math.log2(U)))
            assert 3 * math.log2(H) <= d / 2 and H <= U

# ------------------------------------------------------------------ S5
def s5():
    done = 0; tight_p = tight_d = 0
    while done < 1500:
        k = random.randint(2, 5); r = random.randint(k + 1, 10)
        cols = [random.getrandbits(k) for _ in range(r)]
        if rank(cols) < k: continue
        d = code_dist(cols, k); ds = dual_dist(cols)
        c = random.randint(0, min(k, ds - 1 if ds != math.inf else k)); 
        S = random.sample(range(r), c)
        assert rank([cols[j] for j in S]) == c          # automatic for |S| < d*
        rest = [j for j in range(r) if j not in S]
        e = random.randint(0, min(d - 1, len(rest)))
        T = random.sample(rest, e)
        surv = [j for j in rest if j not in T]
        # quotient coordinates: reduce modulo an echelon basis of S, keep non-pivot coordinates
        basis = []                                       # (pivot bit, vector)
        for j in S:
            v = cols[j]
            for (pb, b) in basis:
                if v >> pb & 1: v ^= b
            pb = v.bit_length() - 1
            basis = [(q, b ^ v if b >> pb & 1 else b) for (q, b) in basis] + [(pb, v)]
        piv = {pb for pb, _ in basis}; free = [i for i in range(k) if i not in piv]
        def proj(v):
            for (pb, b) in basis:
                if v >> pb & 1: v ^= b
            return sum(((v >> i) & 1) << t for t, i in enumerate(free))
        q = [proj(cols[j]) for j in surv]; kq = k - c
        if kq == 0:
            done += 1; continue
        assert rank(q) == kq
        dq = code_dist(q, kq); dsq = dual_dist(q)
        assert dq >= d - e
        assert dsq >= (ds - c if ds != math.inf else math.inf)
        tight_p += (dq == d - e); tight_d += (dsq == ds - c)
        # quotient predicate = restriction S := 1, T := 0
        for _ in range(6):
            X = [j for j in surv if random.random() < 0.6]
            assert (rank([cols[j] for j in X] + [cols[j] for j in S]) == k) == (rank([proj(cols[j]) for j in X]) == kq)
            # truncation remark: for D < k - c, [spans quotient] OR [|X| > D] = [|X| > D]
            for D in range(kq):
                assert int(rank([proj(cols[j]) for j in X]) == kq or len(X) > D) == int(len(X) > D)
        done += 1
    print("S5 contraction/deletion lemma: %d random instances (k <= 5, r <= 10): full rank k - c, dist >= d - e (equality %d times), dual dist >= d* - c (equality %d times); quotient predicate = restriction; truncation remark" % (done, tight_p, tight_d))
    # application constants: |S| <= a/2, |T| <= r/16, d > r/4, d* > a
    for a in [16, 64, 1000]:
        for r in [1600, 10 ** 5]:
            assert Fr(r, 4) - r // 16 >= Fr(3 * r, 16) and Fr(3 * r, 16) > r // 8 and (a + 1) - a // 2 > a // 2

# ------------------------------------------------------------------ S6
def s6():
    p, r, N = 2, 2, 2
    for trial in range(40):
        E = {(d, x): random.randint(0, 1) for d in range(1 << p) for x in range(1 << r)}
        Eup = {(d, x): int(any(E[(d, y)] for y in range(1 << r) if y & x == y)) for d in range(1 << p) for x in range(1 << r)}
        for d in range(1 << p):
            assert all(Eup[(d, x)] <= Eup[(d, x | 1 << j)] for x in range(1 << r) for j in range(r))
            if all(E[(d, x)] <= E[(d, x | 1 << j)] for x in range(1 << r) for j in range(r)):
                assert all(Eup[(d, x)] == E[(d, x)] for x in range(1 << r))
        for outer in ("AND", "OR", "MAJ-like"):
            def out(bits):
                return {"AND": all(bits), "OR": any(bits), "MAJ-like": bits[0] and bits[1] or bits[0]}[outer]
            def F(pp, qq, xs):
                if pp & qq: return 1
                if (pp | qq) != (1 << p) - 1: return 0
                return int(out([Eup[(pp, (xs >> (i * r)) & ((1 << r) - 1))] for i in range(N)]))
            for pp in range(1 << p):
                for qq in range(1 << p):
                    for xs in range(1 << (N * r)):
                        if F(pp, qq, xs):
                            for j in range(p):
                                assert F(pp | 1 << j, qq, xs) and F(pp, qq | 1 << j, xs)
                            for j in range(N * r):
                                assert F(pp, qq, xs | 1 << j)
    print("S6 general transfer: E_up monotone, equal to E when E(d, .) is monotone; shared-description function monotone for 40 random evaluators and three outer functions")

if __name__ == "__main__":
    s1(); s2(); s3(); s4(); s5(); s6()
    print("ALL TESTS PASSED")
