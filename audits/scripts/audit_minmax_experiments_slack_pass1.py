#!/usr/bin/env python3
"""Audit pass 1 (run 248) of proofs/MONOTONE_HYPERPLANE_MINMAX_EXPERIMENTS_AND_SLACK_CHATGPT.md
(ChatGPT round 31).  Standard library only.

 S1  lattice evaluation: Phi(R) with AND -> max, OR -> min equals the first accepting prefix and equals
     min over positive certificates of the max rank (random monotone DAGs with constants).
 S2  pi_h(j) = 4/(h+1) (I_{1/2} - I_{1/4}), exact (Fractions), against direct integration of the binomial;
     pi_h(j) <= 4/(h+1); p uniform on [0,1] gives W uniform.
 S3  d0 and the conditioned d: formulas of Section 1 against a brute-force enumeration of the law Q0 / Q
     on small random matrices (all e, u, permutations; W integrated exactly).
 S4  the 'positive sanity theorem' in the idealized fully independent model M = identity:
     d0_all(g) = (2/r)(H_g(1/2) - H_g(0)), exact, and A_raw <= 2(r+1)/r.
 S5  Section 3: tau^0 = b, tau^1 = a - 1 for v_i given e = i (brute force), OR_i v_i = Thr_a, certificate
     sizes; the constant in pi_h(j) >= c/r on j in [a-1, b-1], h in [3r/8, 5r/8]; the Lipschitz step.
 S6  Section 4: (a_0 - ahat_0)_+ <= E0 <= M0 and (ahat_1 - a_1)_+ <= E1 <= M1 on random monotone outer
     functions and random rank vectors (E0, E1 by brute force over ALL certificates); the example of
     Section 4 (all v_i replaced by Thr_a: E0 = E1 = 0, M0 >= b - a).
"""
import itertools, math, random
from fractions import Fraction as Fr

rng = random.Random(248002)


# ------------------------------------------------------------------ monotone DAGs
def random_dag(nin, ngates, consts=True):
    """gates: list of (op, i, j) with i, j indices of earlier vertices; vertices 0..nin-1 are inputs,
    nin = const 0, nin+1 = const 1."""
    g = []
    base = nin + 2
    for t in range(ngates):
        lim = base + t
        while True:
            i, j = rng.randrange(lim), rng.randrange(lim)
            if consts or (i not in (nin, nin + 1) and j not in (nin, nin + 1)):
                break
        g.append((rng.choice('AO'), i, j))
    return g


def eval_bool(nin, gates, x):
    v = list(x) + [0, 1]
    for op, i, j in gates:
        v.append(v[i] & v[j] if op == 'A' else v[i] | v[j])
    return v[-1]


def eval_rank(nin, gates, R, top):
    v = list(R) + [top, 0]
    for op, i, j in gates:
        v.append(max(v[i], v[j]) if op == 'A' else min(v[i], v[j]))
    return v[-1]


def S1():
    cnt = 0
    for _ in range(3000):
        nin = rng.randrange(2, 7)
        gates = random_dag(nin, rng.randrange(1, 14))
        h = rng.randrange(1, nin + 1)
        top = h + 1
        # ranks: a permutation position for h coordinates, top for the others, possibly one rank 0
        perm = rng.sample(range(nin), h)
        R = [top] * nin
        for pos, i in enumerate(perm):
            R[i] = pos + 1
        if rng.random() < .5:
            out = [i for i in range(nin) if R[i] == top]
            if out:
                R[rng.choice(out)] = 0
        tau = eval_rank(nin, gates, R, top)
        first = top
        for W in range(0, h + 1):
            x = [1 if R[i] <= W else 0 for i in range(nin)]
            if eval_bool(nin, gates, x):
                first = W
                break
        assert tau == first, (tau, first)
        # min over positive certificates (sets A with f(1_A) = 1) of max rank
        best = top
        for mask in range(1 << nin):
            x = [(mask >> i) & 1 for i in range(nin)]
            if eval_bool(nin, gates, x):
                m = max([R[i] for i in range(nin) if x[i]], default=0)
                best = min(best, m)
        assert best == tau
        cnt += 1
    print("S1 lattice evaluation = first accepting prefix = min-max over positive certificates:", cnt, "cases OK")


# ------------------------------------------------------------------ weights
def binom_tail_ge(n, x, k):
    """P[Bin(n, x) >= k], x a Fraction."""
    return sum(Fr(math.comb(n, i)) * x ** i * (1 - x) ** (n - i) for i in range(k, n + 1))


_pi_cache = {}


def pi(h, j):
    """P[W = j], p uniform on [1/4, 1/2], W ~ Bin(h, p): formula of the note, with
    I_x(j+1, h-j+1) = P[Bin(h+1, x) >= j+1]."""
    if (h, j) not in _pi_cache:
        _pi_cache[(h, j)] = Fr(4, h + 1) * (binom_tail_ge(h + 1, Fr(1, 2), j + 1) - binom_tail_ge(h + 1, Fr(1, 4), j + 1))
    return _pi_cache[(h, j)]


def pi_direct(h, j):
    """4 * integral_{1/4}^{1/2} C(h,j) p^j (1-p)^(h-j) dp by exact polynomial integration."""
    tot = Fr(0)
    for i in range(h - j + 1):
        c = Fr(math.comb(h, j) * math.comb(h - j, i) * (-1) ** i, j + i + 1)
        tot += c * (Fr(1, 2) ** (j + i + 1) - Fr(1, 4) ** (j + i + 1))
    return 4 * tot


def Cdf(h, a):
    return sum(pi(h, j) for j in range(0, min(a, h + 1)))


def S2():
    for h in range(0, 13):
        s = Fr(0)
        for j in range(h + 1):
            assert pi(h, j) == pi_direct(h, j)
            assert pi(h, j) <= Fr(4, h + 1)
            s += pi(h, j)
        assert s == 1
        # p uniform on [0,1]: integral of C(h,j) p^j (1-p)^(h-j) = 1/(h+1)
        for j in range(h + 1):
            assert Fr(math.factorial(j) * math.factorial(h - j) * math.comb(h, j), math.factorial(h + 1)) == Fr(1, h + 1)
    print("S2 pi_h(j) formula exact for h <= 12, sums to 1, <= 4/(h+1); uniform law for p in [0,1]: OK")


# ------------------------------------------------------------------ small matrices
def rank_f2(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def S3():
    done = 0
    for trial in range(6):
        k = 3
        r = rng.choice((5, 6))
        while True:
            cols = [rng.randrange(1, 1 << k) for _ in range(r)]
            if rank_f2(cols) == k:
                break
        gates = random_dag(r, rng.randrange(3, 10), consts=False)
        num0 = Fr(0)   # brute force: sum over chains of sum_W P(W) (g(Y) - g(X))
        numc = Fr(0)   # same restricted to X spanning ker(u)
        den = Fr(0)
        f0 = Fr(0)
        fc_num = Fr(0)
        fc_den = Fr(0)
        nchains = 0
        for e in range(r):
            us = [u for u in range(1, 1 << k) if bin(u & cols[e]).count('1') % 2 == 1]
            for u in us:
                H = [i for i in range(r) if bin(u & cols[i]).count('1') % 2 == 0]
                h = len(H)
                for perm in itertools.permutations(H):
                    wgt = Fr(1, r * len(us) * math.factorial(h))
                    nchains += 1
                    R0 = [h + 1] * r
                    for pos, i in enumerate(perm):
                        R0[i] = pos + 1
                    R1 = list(R0)
                    R1[e] = 0
                    t0 = eval_rank(r, gates, R0, h + 1)
                    t1 = eval_rank(r, gates, R1, h + 1)
                    assert t1 <= t0
                    sigma = h + 1
                    for W in range(0, h + 1):
                        if rank_f2([cols[i] for i in perm[:W]]) == k - 1:
                            sigma = W
                            break
                    f0 += wgt * (Cdf(h, t0) - Cdf(h, t1))
                    fc_num += wgt * max(Fr(0), Cdf(h, t0) - Cdf(h, max(t1, sigma)))
                    fc_den += wgt * (1 - Cdf(h, sigma))
                    for W in range(0, h + 1):
                        x = [0] * r
                        for i in perm[:W]:
                            x[i] = 1
                        y = list(x)
                        y[e] = 1
                        dg = eval_bool(r, gates, y) - eval_bool(r, gates, x)
                        p = wgt * pi(h, W)
                        num0 += p * dg
                        if rank_f2([cols[i] for i in perm[:W]]) == k - 1:
                            numc += p * dg
                            den += p
        assert num0 == f0
        assert fc_den == den and fc_num == numc
        done += 1
    print("S3 d0 and conditioned d formulas equal brute force on", done, "random (matrix, circuit) pairs, k=3, r in {5,6}: OK")


def S4():
    done = 0
    for trial in range(40):
        r = rng.choice((3, 4, 5))
        gates = random_dag(r, rng.randrange(2, 9), consts=False)
        # M = identity: u uniform with u_e = 1; H_u = zero set of u
        d_all = Fr(0)
        raw = Fr(0)
        for e in range(r):
            others = [i for i in range(r) if i != e]
            for zs in itertools.product((0, 1), repeat=r - 1):
                H = [i for i, z in zip(others, zs) if z]
                h = len(H)
                for perm in itertools.permutations(H):
                    wgt = Fr(1, r * 2 ** (r - 1) * math.factorial(h))
                    R0 = [h + 1] * r
                    for pos, i in enumerate(perm):
                        R0[i] = pos + 1
                    R1 = list(R0)
                    R1[e] = 0
                    t0 = eval_rank(r, gates, R0, h + 1)
                    t1 = eval_rank(r, gates, R1, h + 1)
                    d_all += wgt * Fr(t0 - t1, h + 1)
                    raw += wgt * (t0 - t1)
        Hhalf = Fr(sum(eval_bool(r, gates, x) for x in itertools.product((0, 1), repeat=r)), 2 ** r)
        H0 = eval_bool(r, gates, [0] * r)
        assert d_all == Fr(2, r) * (Hhalf - H0), (d_all, Hhalf, H0)
        assert raw <= Fr(2 * (r + 1), r)
        done += 1
    print("S4 Russo identity d0_all = (2/r)(H_g(1/2) - H_g(0)) in the fully independent model, A_raw <= 2(r+1)/r:", done, "circuits OK")


def S5():
    # brute force on small r with hand-chosen a < b <= h
    for (r, a, b) in ((7, 2, 4), (8, 2, 3), (8, 1, 3)):
        def thr(x, c):
            return 1 if sum(x) >= c else 0

        def v(i, x):
            return thr(x, b) | (x[i] & thr(x, a))
        for x in itertools.product((0, 1), repeat=r):
            assert max(v(i, x) for i in range(r)) == thr(x, a)
        for i in range(r):
            # minimal positive / negative certificates by brute force
            minpos = min(sum(x) for x in itertools.product((0, 1), repeat=r) if v(i, x))
            # a set Z of zeros is a negative certificate iff v_i(1 outside Z) = 0
            minneg = min(r - sum(x) for x in itertools.product((0, 1), repeat=r) if not v(i, x))
            assert minpos == a and minneg == r - b + 1
        for trial in range(300):
            e = rng.randrange(r)
            h = rng.randrange(b, r)            # h >= b, H inside the other coordinates
            H = rng.sample([i for i in range(r) if i != e], h)
            t0 = t1 = h + 1
            for W in range(h, -1, -1):
                x = [0] * r
                for i in H[:W]:
                    x[i] = 1
                y = list(x)
                y[e] = 1
                if v(e, x):
                    t0 = W
                if v(e, y):
                    t1 = W
            assert (t0, t1) == (b, a - 1)
    # constant c in pi_h(j) >= c/r: exact minimum of (h+1) pi_h(j) / 4 over the stated window
    print("S5 Section 3: OR_i v_i = Thr_a, certificate minima a and r-b+1, tau^0 = b, tau^1 = a-1 given e = i: OK")
    for r in (64, 256, 1024, 2048):
        a = r // 6
        b = a + math.isqrt(r)
        worst = None
        for h in sorted(set([math.ceil(3 * r / 8), 5 * r // 8, r // 2])):
            assert h > b
            for j in (a - 1, b - 1):          # extreme ranks; the mass in [1/4,1/2] is smallest at the ends
                val = pi(h, j) * (h + 1) / 4
                if worst is None or val < worst[0]:
                    worst = (val, h, j)
            lower = sum(pi(h, j) for j in range(a - 1, b))
        # d0(v_i | e = i) at the least favourable h, times sqrt(r)
        dmin = min(sum(pi(h, j) for j in range(a - 1, b)) for h in (math.ceil(3 * r / 8), 5 * r // 8))
        print("   r=%d a=%d b=%d: min (h+1) pi_h(j)/4 at the window ends = %.6f (h=%d, j=%d); "
              "sqrt(r) * d0(v_i|e=i) >= %.4f" % (r, a, b, float(worst[0]), worst[1], worst[2], float(dmin) * math.sqrt(r)))
    # larger r in floating point (log-space binomial tails)
    def tail(n, x, k):
        lx, l1 = math.log(x), math.log(1 - x)
        return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lx + (n - i) * l1)
                   for i in range(k, n + 1))
    for r in (2304, 8192, 65536):
        a = r // 6
        b = a + math.isqrt(r)
        h = math.ceil(3 * r / 8)
        j = b - 1
        mass = tail(h + 1, .5, j + 1) - tail(h + 1, .25, j + 1)
        print("   r=%d (float): beta mass in [1/4,1/2] at h=ceil(3r/8), j=b-1 (j/h=%.4f): %.6f" % (r, j / h, mass))
    # Lipschitz step: |C_h(x) - C_h(y)| <= 4|x-y|/(h+1) <= (32/(3r)) |x-y| when h >= 3r/8
    for h in (3, 6, 9, 12):
        r = (8 * h) // 3
        assert h >= Fr(3 * r, 8)
        for x in range(h + 2):
            for y in range(x, h + 2):
                assert Cdf(h, y) - Cdf(h, x) <= Fr(4 * (y - x), h + 1) <= Fr(32 * (y - x), 3 * r)
    print("   Lipschitz bound of C_h with constant 4/(h+1) <= 32/(3r): OK")


def S6():
    cnt = 0
    strict = 0
    for _ in range(4000):
        L = rng.randrange(1, 7)
        gates = random_dag(L, rng.randrange(1, 10), consts=False)
        h = rng.randrange(1, 8)
        top = h + 1
        for b in (0, 1):
            rv = [rng.randrange(0, top + 1) for _ in range(L)]
            # replacements: a perturbation, some formal inputs are 'raw' (unchanged)
            rh = [x if rng.random() < .3 else max(0, min(top, x + rng.randrange(-3, 4))) for x in rv]
            a = eval_rank(L, gates, rv, top)
            ah = eval_rank(L, gates, rh, top)
            if b == 0:
                M = max(max(x - y, 0) for x, y in zip(rv, rh))
                if a == 0:
                    E = 0
                else:
                    E = None
                    for mask in range(1 << L):      # I = set of inputs fixed to zero
                        I = [l for l in range(L) if (mask >> l) & 1]
                        if any(rv[l] < a for l in I):
                            continue
                        x = [0 if (mask >> l) & 1 else 1 for l in range(L)]
                        if eval_bool(L, gates, x) == 0:
                            val = max([max(a - rh[l], 0) for l in I], default=0)
                            E = val if E is None else min(E, val)
                    assert E is not None
                assert max(a - ah, 0) <= E <= M, (a, ah, E, M)
                strict += (E < M)
            else:
                M = max(max(y - x, 0) for x, y in zip(rv, rh))
                if a == top:
                    E = 0
                else:
                    E = None
                    for mask in range(1 << L):      # J = set of inputs fixed to one
                        J = [l for l in range(L) if (mask >> l) & 1]
                        if any(rv[l] > a for l in J):
                            continue
                        x = [(mask >> l) & 1 for l in range(L)]
                        if eval_bool(L, gates, x) == 1:
                            val = max([max(rh[l] - a, 0) for l in J], default=0)
                            E = val if E is None else min(E, val)
                    assert E is not None
                assert max(ah - a, 0) <= E <= M, (a, ah, E, M)
                strict += (E < M)
            cnt += 1
    print("S6 certificate slack: (a_0 - ahat_0)_+ <= E0 <= M0 and (ahat_1 - a_1)_+ <= E1 <= M1 in", cnt,
          "cases (E < M strictly in %d)" % strict)
    # example: r = 12, a = 2, b = 5, all v_i replaced by Thr_a
    r, a, b = 12, 2, 5
    for trial in range(200):
        e = rng.randrange(r)
        h = rng.randrange(b, r)
        H = rng.sample([i for i in range(r) if i != e], h)
        pos = {i: p + 1 for p, i in enumerate(H)}

        def ranks_v(up):
            out = []
            for i in range(r):
                # rank of v_i: first W with Thr_b or (x_i and Thr_a) on the prefix (plus e if up)
                res = h + 1
                for W in range(h + 1):
                    wt = W + up
                    xi = 1 if (pos.get(i, h + 1) <= W or (up and i == e)) else 0
                    if wt >= b or (xi and wt >= a):
                        res = W
                        break
                out.append(res)
            return out
        r0, r1 = ranks_v(0), ranks_v(1)
        rh0 = [a] * r
        rh1 = [a - 1] * r
        a0, a1 = min(r0), min(r1)            # outer function: OR
        assert (a0, a1) == (a, a - 1)
        E0 = max(max(a0 - x, 0) for x in rh0)                  # the only negative certificate of OR: all inputs
        E1 = min(max(rh1[l] - a1, 0) for l in range(r) if r1[l] <= a1)
        M0 = max(max(x - y, 0) for x, y in zip(r0, rh0))
        assert E0 == 0 and E1 == 0 and M0 == b - a and r0[e] == b and r1[e] == a - 1
    print("   example of Section 4 (r=12, a=2, b=5): E0 = E1 = 0 while M0 = b - a on every chain: OK")


if __name__ == '__main__':
    S1()
    S2()
    S3()
    S4()
    S5()
    S6()
    print("ALL TESTS PASSED")
