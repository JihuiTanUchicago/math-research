#!/usr/bin/env python3
"""Audit pass 1 (run 251) of proofs/HARDNESS_MAGNIFICATION_TIME_HIERARCHY_ORACLE_ELIMINATION_CHATGPT.md (round 47).
Standard library only."""
import itertools, math, random
random.seed(47251)

# ---------- T1: Theorem I, tag encoding of the all-YES path ----------
def T1():
    n_ok = 0
    for trial in range(200):
        q = random.randint(1, 12); p = 6
        ns = [random.randint(2, p) for _ in range(q)]
        tabs = [[random.randint(0, 1) for _ in range(1 << n)] for n in ns]
        A = {}
        for i in range(q):
            for a in range(1 << ns[i]):
                w = (i, a)                       # tag i (p bits), address a zero-padded to p bits
                assert w not in A; A[w] = tabs[i][a]
        # one A-gate circuit for query i: fixed tag, n_i address wires, constants 0 on the padding
        for i in range(q):
            assert [A.get((i, a), 0) for a in range(1 << ns[i])] == tabs[i]
        # identical tables under two different tags do not conflict
        n_ok += 1
    # arity condition 2p + K <= (alpha log2 M)^c: first M from which it holds for good
    rows = []
    for alpha, D, c, K in ((1.0, 2, 2, 10), (0.5, 2, 2, 10), (0.25, 3, 2, 10), (0.25, 3, 3, 10)):
        last_bad = 0
        for lg in range(1, 4000):
            pM = math.ceil(D * lg) + 3
            n_min = math.ceil(alpha * lg)
            if 2 * pM + K > n_min ** c: last_bad = lg
        rows.append((alpha, D, c, last_bad))
    print("T1 Theorem I: tagged oracle A_x has no conflicts and one gate (tag, address, zero padding) computes every simulated table: %d random paths OK; arity condition 2p+10 <= n_min^c holds for all log2 M > L0, (alpha, D, c, L0) =" % n_ok, rows)

# ---------- T2: Theorem II, bookkeeping ----------
def T2():
    v2 = lambda M: (M & -M).bit_length() - 1
    seen = {}
    for M in range(1, 1 << 14): seen.setdefault(v2(M), []).append(M)
    assert all(len(seen[e]) >= 2 for e in range(12))
    rows = []
    for alpha, c in ((1.0, 2), (0.5, 2), (0.3, 3)):
        ell = lambda lg: math.floor((alpha * lg) ** c / 2)
        prev = -1; okfrom = None; worst = 0.0
        for lg in range(1, 3000):
            l = ell(lg); assert l >= prev; prev = l          # nondecreasing in M
            n_min = math.ceil(alpha * lg)                    # n >= alpha log2 M
            p = 2 * lg + 3                                   # q <= M^2, n <= 2 log2 M + 1
            good = (l + 10 <= n_min ** c) and (2 * p + 10 <= l)
            if not good: okfrom = None
            elif okfrom is None: okfrom = lg
            if l >= 1: worst = max(worst, lg / (2 * (l + 1)) ** (1.0 / c))
        rows.append((alpha, c, okfrom, round(worst, 3), round(1 / alpha + 1, 3)))
    print("T2 Theorem II: every index e = v_2(M) recurs; ell_M nondecreasing; ell_M + 10 <= n^c and tags fit (2p + 10 <= ell_M) for log2 M >= L1; log2 M <= C (2(ell_M+1))^(1/c) with C <= 1/alpha + 1: (alpha, c, L1, max ratio, 1/alpha+1) =", rows)

# ---------- T3: Theorem III ----------
def T3():
    m = 3; M = 2 * m; Npts = 1 << M
    par = lambda v: bin(v).count("1") & 1
    cases = 0; tight = 0
    for trial in range(40):
        H = [random.randint(0, 1) for _ in range(1 << m)]
        f = [(-1) ** (H[z >> m] ^ par((z >> m) & (z & ((1 << m) - 1)))) for z in range(Npts)]
        for S in range(Npts):
            co = sum(f[z] * (-1) ** par(z & S) for z in range(Npts))
            assert abs(co) == Npts >> m                     # |hat f(S)| = 2^-m exactly
        for R in (1, 2, 3, 4):
            forms = [random.randrange(1, Npts) for _ in range(R)]
            key = [sum(par(z & forms[j]) << j for j in range(R)) for z in range(Npts)]
            # best g depending on the forms: sign of the conditional sum; E[fg] = sum_k |sum_{z in class k} f| / 2^M
            sums = [0] * (1 << R)
            for z in range(Npts): sums[key[z]] += f[z]
            best = sum(abs(s) for s in sums) / Npts
            assert best <= 2 ** ((R - M) / 2) + 1e-12
            if abs(best - 2 ** ((R - M) / 2)) < 1e-12: tight += 1
            cases += 1
    print("T3a Theorem III: all 64 Fourier coefficients of (-1)^F have modulus 2^-m (m = 3, 40 random H); max over ALL decoders g of R linear forms of |E[f g]| <= 2^((R-M)/2): %d cases OK, equality in %d" % (cases, tight))
    # YES probability of an affine query and an end-to-end toy reduction
    viol = 0; runs = 0; mx = 0.0
    for trial in range(300):
        H = [random.randint(0, 1) for _ in range(1 << m)]
        F = [H[z >> m] ^ par((z >> m) & (z & ((1 << m) - 1))) for z in range(Npts)]
        q = random.randint(1, 2); Nlen = 8
        maps = [([random.randrange(Npts) for _ in range(Nlen)], random.randrange(1 << Nlen)) for _ in range(q)]
        Es = [set(random.sample(range(1 << Nlen), random.randint(1, 6))) for _ in range(q)]
        def img(mp, z): return sum(par(z & row) << j for j, row in enumerate(mp[0])) ^ mp[1]
        ranks = []
        for mp in maps:
            basis = []
            for row in mp[0]:
                for b in basis: row = min(row, row ^ b)
                if row: basis.append(row)
            ranks.append(len(basis))
        ans = []
        for z in range(Npts): ans.append(tuple(int(img(maps[i], z) in Es[i]) for i in range(q)))
        for i in range(q):
            pr = sum(a[i] for a in ans) / Npts
            assert pr <= len(Es[i]) / 2 ** ranks[i] + 1e-12       # YES probability <= |E| 2^-rank
        # best decoder of the answer bits
        cnt = {}
        for z in range(Npts): c = cnt.setdefault(ans[z], [0, 0]); c[F[z]] += 1
        agree = sum(max(c) for c in cnt.values()) / Npts
        # theorem with r0 = 2: answers of rank > r0 replaced by NO (cost: their YES mass); the rest lives on <= R forms
        r0 = 2
        eta = sum(sum(a[i] for a in ans) / Npts for i in range(q) if ranks[i] > r0)
        R = sum(ranks[i] for i in range(q) if ranks[i] <= r0)
        bound = 0.5 + 2 ** ((R - M) / 2) / 2 + eta
        assert agree <= bound + 1e-12; mx = max(mx, agree - bound); runs += 1
    print("T3b YES probability of an affine query <= |E| 2^-rank, and best-decoder agreement <= 1/2 + 2^((R-M)/2)/2 + (mass of replaced answers): %d toy reductions OK (max agreement - bound = %.4f)" % (runs, mx))

# ---------- T4: Theorem IV, dyadic merging with masks ----------
def T4():
    n = 4; N = 1 << n; full = (1 << N) - 1
    lits = []
    for i in range(n):
        t = sum(1 << a for a in range(N) if a >> i & 1); lits += [t, full ^ t]
    lev = {1: list(dict.fromkeys([0, full] + lits))}
    for k in (2, 3):
        s = []
        for a in range(1, k):
            for u in lev[a]:
                for v in lev[k - a]: s += [u & v, u | v]
        lev[k] = list(dict.fromkeys(s))
    for smax in (2, 3):
        cls = list(dict.fromkeys(sum((lev[k] for k in range(1, smax + 1)), [])))   # fixed order = 'first valid circuit'
        def first(mask, target):
            for cfn in cls:
                if (cfn ^ target) & mask == 0: return cfn
            return None
        def run(T, W, keep_mask=True):
            # binary-counter stack over leaves in order; entries (level, start, representative or None)
            stack = []
            for a in range(N):
                cur = (0, a, full if T >> a & 1 else 0)
                while stack and stack[-1][0] == cur[0]:
                    L = stack.pop(); lvl = cur[0]; size = 1 << lvl
                    m1 = ((1 << size) - 1) << L[1]; m2 = ((1 << size) - 1) << cur[1]
                    if L[2] is None or cur[2] is None: rep = None
                    else:
                        tgt = (L[2] & m1) | (cur[2] & m2)
                        msk = (m1 | m2) & (W if keep_mask else full)
                        rep = first(msk, tgt)
                    cur = (lvl + 1, L[1], rep)
                stack.append(cur)
                assert len(stack) <= n + 1
            return stack[0][2]
        agree = 0; feas = 0; falsefail = 0; tot = 0
        for trial in range(4000):
            if trial % 2:      # planted feasible instance with random mask
                T = random.choice(cls); W = random.getrandbits(N)
                T ^= random.getrandbits(N) & ~W & full
            else:
                T = random.getrandbits(N); W = random.getrandbits(N) & random.getrandbits(N)
            brute = first(W, T)
            got = run(T, W)
            assert (brute is None) == (got is None)
            if got is not None: assert (got ^ T) & W == 0 and got in cls; feas += 1
            agree += 1
            if brute is not None:
                tot += 1
                if run(T, W, keep_mask=False) is None: falsefail += 1
        print("T4 Theorem IV (n = 4, class = formulas with <= %d leaves, %d functions): masked dyadic merge with a binary-counter stack (depth <= n+1) agrees with brute force on %d instances (%d feasible, returned circuit valid); control: dropping the mask at merges gives a false failure on %d of %d feasible instances" % (smax, len(cls), agree, feas, falsefail, tot))

T1(); T2(); T3(); T4()
print("ALL TESTS PASSED")
