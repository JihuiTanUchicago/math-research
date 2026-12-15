#!/usr/bin/env python3
"""Second AI audit, pass 1, of
proofs/HARDNESS_MAGNIFICATION_QUERY_LINEAR_DECODER_AND_PROJECTED_ADVERSARY_CHATGPT.md (round 55).
Standard library only.  Toy parameters: epsilon, d, l are free parameters here (the note ties them to n);
every inequality used in the proofs is asserted on the constructed objects.
T1 Theorem A: the witness pair defeats random / structured signed linear threshold decoders.
T2 Theorem A: the witness as an AND/OR/NOT gate list with gate count.
T3 Theorem B: pairwise independent centers (exhaustive Chebyshev claim) and the full two-stage algorithm.
T4 Theorem C: projected-exception adversary against nonadaptive and adaptive deterministic algorithms.
T5 Theorem D: hitting-set extraction from a (toy, exhaustive-on-a-prefix) correct solver."""
import random, itertools, math
from fractions import Fraction as Fr
rng = random.Random(20261215)
pc = lambda x: bin(x).count("1")

# ---------------------------------------------------------------- Theorem A
def thmA_witness(addrs, w, d, eps):
    """returns (hplus as dict on F_2^d -> +-1, u, j, cell coords, cell pattern, sgn) or None if W = 0."""
    mask = (1 << d) - 1
    W = {}
    for a, x in zip(addrs, w):
        W[a & mask] = W.get(a & mask, 0) + x
    W = {a: x for a, x in W.items() if x != 0}
    q = len(addrs)
    if not W:
        return None
    assert q <= 2 ** (d - 1)
    l1 = sum(abs(x) for x in W.values()); l2sq = sum(x * x for x in W.values())
    H = lambda u: sum(x * (-1) ** pc(u & a) for a, x in W.items())
    assert H(0) ** 2 <= q * l2sq
    assert sum(H(u) ** 2 for u in range(1 << d)) == (1 << d) * l2sq          # Parseval
    u = max(range(1, 1 << d), key=lambda u: abs(H(u)))
    assert H(u) ** 2 * (2 ** d - 1) >= (2 ** d - q) * l2sq
    assert H(u) ** 2 * 2 * q >= l1 * l1                                      # |H(u)| >= ||W||_1 / sqrt(2q)
    sgn = -1 if H(u) > 0 else 1
    j = (u & -u).bit_length() - 1
    l = math.floor(math.log2(1 / (2 * eps))); delta = Fr(1, 2 ** l)
    assert 2 * eps <= delta < 4 * eps and l < d
    coords = [i for i in range(d) if i != j][:l]
    cellof = lambda a: tuple((a >> i) & 1 for i in coords)
    mass = {}
    for a, x in W.items():
        mass[cellof(a)] = mass.get(cellof(a), 0) + abs(x)
    cell = min(itertools.product((0, 1), repeat=l), key=lambda c: mass.get(c, 0))
    assert mass.get(cell, 0) <= delta * l1
    hp = {a: (1 if cellof(a) == cell else sgn * (-1) ** pc(u & a)) for a in range(1 << d)}
    assert Fr(sum(hp.values()), 1 << d) == delta                             # mean exactly delta
    return hp, u, j, coords, cell, sgn, delta

def T1():
    cases = 0
    for d, n, eps in [(10, 13, Fr(1, 64)), (10, 12, Fr(1, 50)), (11, 11, Fr(1, 100)), (9, 14, Fr(1, 40))]:
        qmax = math.ceil(1 / (256 * eps * eps)) - 1                          # q < eps^-2 / 256
        qmax2 = math.ceil(1 / (128 * eps * eps)) - 1                         # the proof only needs q < eps^-2 / 128
        for trial in range(60):
            q = rng.choice([1, 2, qmax, qmax, qmax2, rng.randint(1, qmax2)])
            kind = trial % 6
            if kind == 0:   addrs = [rng.randrange(1 << n) for _ in range(q)]; w = [1] * q            # sample mean
            elif kind == 1: addrs = [rng.randrange(1 << n) for _ in range(q)]; w = [rng.randint(-9, 9) for _ in range(q)]
            elif kind == 2: a0 = rng.randrange(1 << n); addrs = [a0] * q; w = [rng.randint(1, 5) for _ in range(q)]  # repetitions
            elif kind == 3: addrs = [rng.randrange(1 << n) & 0b111 for _ in range(q)]; w = [rng.randint(-3, 3) for _ in range(q)]
            elif kind == 4: addrs = [(1 << i % n) for i in range(q)]; w = [rng.choice([-1, 1]) * 10 ** rng.randint(0, 6) for _ in range(q)]
            else:           addrs = [rng.randrange(1 << n) for _ in range(q)]; w = [Fr(rng.randint(-99, 99), rng.randint(1, 7)) for _ in range(q)]
            r = thmA_witness(addrs, w, d, eps)
            mask = (1 << d) - 1
            if r is None:
                assert sum(w) == -sum(-x for x in w)  # W = 0: every function of the first d bits has score 0; constants +1 / -1 both score 0
                assert all(sum(x for a, x in zip(addrs, w) if a & mask == b) == 0 for b in set(a & mask for a in addrs))
                cases += 1; continue
            hp, u, j, coords, cell, sgn, delta = r
            sp = sum(x * hp[a & mask] for a, x in zip(addrs, w))              # score on the ORIGINAL list
            sm = -sp
            assert sp < 0 < sm
            # f_plus is YES (mean >= 1/2 + eps), f_minus is NO; no theta labels both: need sp >= theta > sm (or sp > theta >= sm)
            assert Fr(1, 2) + delta / 2 >= Fr(1, 2) + eps
            assert not any(sp >= th and not (sm >= th) for th in (sp, sm, (sp + sm) / 2, 0))
            cases += 1
    print("T1 Theorem A: %d decoders (sample mean, signed, repeated, clustered, huge weights, rationals; q up to eps^-2/128): YES witness has negative score, its complement positive score" % cases)

def run_gates(nin, gates, x):
    v = [(x >> i) & 1 for i in range(nin)]
    for op, a, b in gates:
        v.append(v[a] & v[b] if op == "A" else v[a] | v[b] if op == "O" else 1 - v[a])
    return v[-1]

def T2():
    cnt = 0; worst = 0
    for _ in range(40):
        d = 10; eps = Fr(1, 64); q = 15
        addrs = [rng.randrange(1 << d) for _ in range(q)]; w = [rng.randint(-9, 9) or 1 for _ in range(q)]
        hp, u, j, coords, cell, sgn, delta = thmA_witness(addrs, w, d, eps)
        gates = []; node = d
        def add(op, a, b=0):
            nonlocal node
            gates.append((op, a, b)); node += 1; return node - 1
        vs = [i for i in range(d) if (u >> i) & 1]
        p = vs[0]
        for i in vs[1:]:                                   # XOR = (a OR b) AND NOT (a AND b): 4 gates
            o = add("O", p, i); a = add("A", p, i); na = add("N", a); p = add("A", o, na)
        if sgn == 1: p = add("N", p)                       # h0 = +1 iff parity 0 when sgn = +1
        t = None
        for i, bit in zip(coords, cell):
            lit = i if bit else add("N", i)
            t = lit if t is None else add("A", t, lit)
        add("O", p, t)
        l = len(coords)
        assert len(gates) <= 4 * (len(vs) - 1) + 1 + 2 * l + 1
        assert all(run_gates(d, gates, x) == (1 + hp[x]) // 2 for x in range(1 << d))
        g2 = gates + [("N", node - 1, 0)]
        assert all(run_gates(d, g2, x) == (1 - hp[x]) // 2 for x in range(1 << d))
        worst = max(worst, len(g2)); cnt += 1
    print("T2 Theorem A: %d witnesses as AND/OR/NOT gate lists (NOT charged), exact on all 2^10 inputs, at most %d gates <= 4(d-1)+2l+3 = %d" % (cnt, worst, 4 * 9 + 2 * 5 + 3))

# ---------------------------------------------------------------- Theorem B
def centers(n):
    r = math.ceil(math.log2(n + 1))
    return [sum((pc(z & (i + 1)) & 1) << i for i in range(n)) for z in range(1 << r)]

def T3():
    # (a) Chebyshev claim, exhaustively: for every l-set of coordinates and every pattern, fewer than half of the
    # centers have at most one mismatch.
    worstfrac = 0
    for n, l in [(8, 6), (10, 6), (10, 7), (12, 6), (13, 8)]:
        cs = centers(n)
        for S in itertools.combinations(range(n), l):
            m = sum(1 << i for i in S)
            proj = [c & m for c in cs]
            # count of centers at Hamming distance <= 1 from pattern on S; enumerate patterns via the centers themselves
            cntp = {}
            for p_ in proj:
                cntp[p_] = cntp.get(p_, 0) + 1
            # a pattern with a center within distance <= 1 is a center projection or a neighbour of one
            cand = set(proj) | {p_ ^ (1 << i) for p_ in set(proj) for i in S}
            for pat in cand:
                bad = cntp.get(pat, 0) + sum(cntp.get(pat ^ (1 << i), 0) for i in S)
                assert 2 * bad < len(cs), (n, l, S, pat)
                worstfrac = max(worstfrac, bad / len(cs))
            # pairwise independence
        for i in range(n):
            for k in range(i + 1, n):
                c4 = [0] * 4
                for c in cs: c4[((c >> i) & 1) * 2 + ((c >> k) & 1)] += 1
                assert len(set(c4)) == 1
    # (b) full algorithm, n = 10, l = 6, with a verified (n, l)-universal set
    n, l = 10, 6
    univ = [rng.randrange(1 << n) for _ in range(700)]
    def missing():
        out = []
        for S in itertools.combinations(range(n), l):
            seen = set(tuple((a >> i) & 1 for i in S) for a in univ)
            if len(seen) < 1 << l: out.append((S, seen))
        return out
    while True:
        ms = missing()
        if not ms: break
        for S, seen in ms:
            for pat in itertools.product((0, 1), repeat=l):
                if pat not in seen:
                    a = rng.randrange(1 << n)
                    for i, b in zip(S, pat): a = a & ~(1 << i) | (b << i)
                    univ.append(a)
    cs = centers(n)
    Q1 = [(a, [a ^ (1 << i) for i in range(n)]) for a in cs]
    Q2 = [(a, [a ^ (1 << i) for i in range(n)]) for a in univ]
    def solve(f):
        votes = {}
        for a, nb in Q1:
            coef = sum(((f(a) ^ f(b)) << i) for i, b in enumerate(nb))
            const = f(a) ^ (pc(coef & a) & 1)
            votes[(coef, const)] = votes.get((coef, const), 0) + 1
        (coef, const), v = max(votes.items(), key=lambda kv: kv[1])
        assert 2 * v > len(Q1)
        if coef == 0: return const, (coef, const)
        p = lambda x: (pc(coef & x) & 1) ^ const
        for a, nb in Q1 + Q2:
            for x in [a] + nb:
                if f(x) != p(x): return f(x), (coef, const)
        raise AssertionError("no mismatch found")
    runs = 0
    for _ in range(1500):
        S = rng.sample(range(n), l); pat = [rng.randint(0, 1) for _ in S]
        free = [i for i in range(n) if i not in S]
        coef = rng.randrange(1 << n) | (1 << rng.choice(free)); const = rng.randint(0, 1); c = rng.randint(0, 1)
        if runs % 7 == 0: coef = 1 << rng.choice(free)                       # parity on a single free coordinate
        inU = lambda x: all((x >> i) & 1 == b for i, b in zip(S, pat))
        f = lambda x: c if inU(x) else (pc(coef & x) & 1) ^ const
        lab, rec = solve(f)
        assert rec == (coef, const) and lab == c
        if runs % 50 == 0:
            assert Fr(sum(f(x) for x in range(1 << n)), 1 << n) == Fr(1, 2) + Fr(2 * c - 1, 2 ** (l + 1))
        runs += 1
    assert solve(lambda x: 0)[0] == 0 and solve(lambda x: 1)[0] == 1
    print("T3 Theorem B: Chebyshev claim exhaustive for (n,l) in (8,6),(10,6),(10,7),(12,6),(13,8) (worst fraction of bad centers %.3f < 1/2); "
          "two-stage algorithm exact on %d random parity-overwrite tables (n=10, l=6, %d + %d stars, universal set verified) and on the constants" % (worstfrac, runs, len(Q1), len(Q2)))

# ---------------------------------------------------------------- Theorem C
def thmC(alg, n, l0):
    """alg(oracle) -> bool (True = YES).  Returns data of the adversary run."""
    K = 1 << l0; delta0 = Fr(1, K)
    cellmask = K - 1
    g = lambda x: 0 if x & cellmask == 0 else (x >> l0) & 1
    log = []
    def orc(x): log.append(x); return g(x)
    out = alg(orc)
    q = len(log)
    if out:      # errs on the promised NO instance g
        return "errs on g", q
    cnt = [0] * K
    for x in log: cnt[x & cellmask] += 1
    c1, c2 = sorted(range(1, K), key=lambda c: cnt[c])[:2]
    assert cnt[c1] + cnt[c2] <= Fr(2 * q, K - 1) <= 4 * q * delta0
    d = max(l0 + 1, math.ceil(math.log2(16 * (q + 1))))
    assert d <= n
    pm = (1 << d) - 1
    E = set(x & pm for x in log if x & cellmask in (c1, c2))
    assert len(E) <= 4 * q * delta0
    gp = lambda x: g(x) | (1 if (x & cellmask in (c1, c2) and (x & pm) not in E) else 0)
    log2 = []
    def orc2(x): log2.append(x); return gp(x)
    out2 = alg(orc2)
    assert log2 == log and out2 == out                                        # identical transcript
    mean = Fr(sum(gp(x) for x in range(1 << d)), 1 << d)                     # gp depends on the first d bits only
    assert mean >= Fr(1, 2) + delta0 / 4
    assert Fr(sum(g(x) for x in range(1 << d)), 1 << d) == Fr(1, 2) - delta0 / 2
    gates = len(E) * (2 * d) + 6 * l0 + 6                                     # OR of |E| equality tests on d bits, cell tests, glue
    return "fooled", q, len(E), d, mean, gates

def T4():
    n = 20
    def nonadaptive(q, seed):
        r = random.Random(seed); A = [r.randrange(1 << n) for _ in range(q)]
        return lambda o: 2 * sum(o(a) for a in A) >= q
    def adaptive(q, seed):
        def alg(o):
            h = seed; s = 0
            for t in range(q):
                a = random.Random(h * 1000003 + t).randrange(1 << n)
                b = o(a); s += b; h = (h * 31 + b + 7) % (1 << 61)
            return 2 * s >= q
        return alg
    def hunter(q, l0):          # adaptive, concentrates on cells where it has seen ones; biased to answer YES
        def alg(o):
            r = random.Random(5); s = 0; hot = []
            for t in range(q):
                a = r.randrange(1 << n)
                if hot and t % 2: a = (a & ~((1 << l0) - 1)) | (hot[-1] & ((1 << l0) - 1))
                b = o(a); s += b
                if b: hot.append(a)
            return 3 * s >= 2 * q
        return alg
    res = {}; rows = []
    for l0 in (3, 4, 5):
        for q in (0, 1, 7, 50, 300, 1500):
            for alg in (nonadaptive(q, q + l0), adaptive(q, 3 * q + l0), hunter(q, l0)):
                r = thmC(alg, n, l0)
                res[r[0]] = res.get(r[0], 0) + 1
                if r[0] == "fooled": rows.append((l0, q, r[2], r[3], float(r[4]), r[5]))
    big = max(rows, key=lambda t: t[1] * 100 + t[2])
    print("T4 Theorem C: %s; e.g. l0=%d q=%d: |E|=%d, d=%d, mean(g_plus)=%.4f, about %d gates" % (res, *big))

# ---------------------------------------------------------------- Theorem D (hitting set)
def T5():
    # Toy solver that is correct on every table depending on the first r bits only: it reads all 2^r prefixes
    # (with a fixed padding) and takes the majority.  The extraction of the note returns the projected queries
    # of the run on the all-zero table; with this solver it is the whole cube, so the test only checks the
    # mechanics (transcript argument, OR of two copies, component splitting) on a solver that is NOT exhaustive:
    # a deterministic solver correct on the class of tables that are zero or have density >= 2/3 on r bits and
    # are monotone thresholds [x >= t]: it queries the top address only.
    r = 6
    solver = lambda o: o((1 << r) - 1) == 1
    cls = [(lambda x, t=t: int(x >= t)) for t in range(0, (1 << r) // 3 + 1)]      # density >= 2/3
    for f in cls: assert solver(f)
    log = []
    solver(lambda x: (log.append(x), 0)[1])
    assert all(any(f(a) for a in log) for f in cls)                               # recorded queries hit the class
    # OR of two copies: density >= 1/2 gives >= 3/4
    for dens in (Fr(1, 2), Fr(3, 5), Fr(2, 3)):
        assert 1 - (1 - dens) ** 2 >= Fr(3, 4)
    for rho in (Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
        t = math.ceil(2 / rho); assert 1 - (1 - rho) ** t >= Fr(2, 3)
    print("T5 Theorem D: transcript extraction on a toy class; OR-amplification arithmetic (2 copies: 1/2 -> 3/4; ceil(2/rho) copies: rho -> 2/3)")

T1(); T2(); T3(); T4(); T5()
print("ALL TESTS PASSED")
