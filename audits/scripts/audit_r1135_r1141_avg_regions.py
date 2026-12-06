#!/usr/bin/env python3
"""Audit run 64. Modes:
  av   : Lemmas AV3, AV4 (proofs/AVG_NEGATION_CLAUDE.md): Efron-Stein, Cov = p(1-p)Inf, agreement identity,
         total-influence bound, on random monotone functions and random product measures (n <= 6).
  sr   : Lemma SR (proofs/STATE_REGIONS_CLAUDE.md): (a), (b), (c) and the monotone circuit for the cuts
         (auditor note: one copy of the skeleton C_z plus T gates) on random circuits with NOT gates.
  eb   : exact ExpBias of Tribes(b,w) at the balancing p (Section 5 of AVG_NEGATION, and small cases of Section 6).
  ch   : arithmetic of the chain criterion (2): counterexample to the first sentence of Lemma CH.
Standard library only."""
import sys, random, itertools, math
from fractions import Fraction as Fr

def rand_monotone(n, rng):
    # up-closure of random minterms, possibly constant-free
    N = 1 << n
    k = rng.randint(1, 4)
    mins = [rng.randrange(1, N) for _ in range(k)]
    return [1 if any(x & m == m for m in mins) else 0 for x in range(N)]

def av(seed=1, trials=3000):
    rng = random.Random(seed); worst = None
    for _ in range(trials):
        n = rng.randint(1, 6); N = 1 << n
        f = rand_monotone(n, rng)
        p = [Fr(rng.randint(1, 19), 20) for _ in range(n)]
        w = []
        for x in range(N):
            v = Fr(1)
            for i in range(n): v *= p[i] if x >> i & 1 else 1 - p[i]
            w.append(v)
        Ef = sum(w[x] * f[x] for x in range(N)); var = Ef * (1 - Ef)
        tot = Fr(0); totinf = Fr(0)
        for i in range(n):
            cov = sum(w[x] * f[x] * (x >> i & 1) for x in range(N)) - Ef * p[i]
            # influence: probability over the other coordinates that x_i is pivotal
            inf = sum(w[x] / (1 - p[i]) for x in range(N) if not x >> i & 1 and f[x] != f[x | 1 << i])
            assert cov == p[i] * (1 - p[i]) * inf
            tot += cov; totinf += inf
            # AV4 identity in general form: P[f = h] = 1 - Ef - Eh + 2 Ef Eh + 2 Cov, h = x_i
            agree = sum(w[x] for x in range(N) if f[x] == (x >> i & 1))
            assert agree == 1 - Ef - p[i] + 2 * Ef * p[i] + 2 * cov
        assert tot >= var                      # AV3
        if var > 0:
            r = tot / var
            worst = r if worst is None else min(worst, r)
        # AV4 with an arbitrary h
        h = [rng.randint(0, 1) for _ in range(N)]
        Eh = sum(w[x] * h[x] for x in range(N))
        covh = sum(w[x] * f[x] * h[x] for x in range(N)) - Ef * Eh
        assert sum(w[x] for x in range(N) if f[x] == h[x]) == 1 - Ef - Eh + 2 * Ef * Eh + 2 * covh
    # equal-p total influence bound I <= (1/2) sqrt(n/(p(1-p))) checked as (p(1-p) I)^2 <= n p(1-p)/4
    for _ in range(500):
        n = rng.randint(1, 6); N = 1 << n; f = rand_monotone(n, rng); q = Fr(rng.randint(1, 19), 20)
        w = [q ** bin(x).count('1') * (1 - q) ** (n - bin(x).count('1')) for x in range(N)]
        Ef = sum(w[x] * f[x] for x in range(N))
        s = sum(sum(w[x] * f[x] * (x >> i & 1) for x in range(N)) - Ef * q for i in range(n))
        assert s * s <= n * q * (1 - q) / 4
    print("av: %d random (f, mu): Cov = p(1-p)Inf, sum Cov >= Var, agreement identity, influence bound: all hold;"
          " min (sum Cov)/Var = %s" % (trials, worst))
    # exactly balanced examples: dictator-free majority on 3, uniform: max_i P[f = x_i] = 3/4 >= 1/2 + 1/(2n)
    # extremal direction: f = x_1 XOR-free example parity is not monotone; tightness of Efron-Stein only for n = 1.

def rand_circuit(n, s, T, rng):
    # gates: ('in', i) | ('and', a, b) | ('or', a, b) | ('not', a); exactly T NOT gates
    gates = [('in', i) for i in range(n)]
    kinds = ['not'] * T + ['bin'] * (s - T); rng.shuffle(kinds)
    for k in kinds:
        m = len(gates)
        if k == 'not': gates.append(('not', rng.randrange(m)))
        else: gates.append((rng.choice(['and', 'or']), rng.randrange(m), rng.randrange(m)))
    return gates

def run(gates, x, z=None):
    """returns (values, notinputs, notoutputs); if z is given the NOT outputs are replaced by the constants z."""
    v = []; nin = []; nout = []
    for g in gates:
        if g[0] == 'in': v.append(x >> g[1] & 1)
        elif g[0] == 'and': v.append(v[g[1]] & v[g[2]])
        elif g[0] == 'or': v.append(v[g[1]] | v[g[2]])
        else:
            nin.append(v[g[1]])
            o = (1 - v[g[1]]) if z is None else z[len(nout)]
            nout.append(o); v.append(o)
    return v, nin, tuple(nout)

def sr(seed=2, trials=1500):
    rng = random.Random(seed); cnt = 0; maxreg = 0
    for _ in range(trials):
        n = rng.randint(2, 5); T = rng.randint(1, 4); s = T + rng.randint(2, 14); N = 1 << n
        G = rand_circuit(n, s, T, rng)
        Z = {}; out = {}
        for x in range(N):
            v, _, z = run(G, x); Z[x] = z; out[x] = v[-1]
        maxreg = max(maxreg, len(set(Z.values())))
        for x in range(N):
            assert run(G, x, Z[x])[0][-1] == out[x]                          # (a)
            for i in range(n):
                if not x >> i & 1:
                    assert Z[x | 1 << i] <= Z[x]                              # (b) (covering pairs suffice)
        for z in itertools.product((0, 1), repeat=T):
            # skeleton with constants z: monotone in x (check), and the cut formula
            w = {x: run(G, x, z)[1] for x in range(N)}                        # inputs of the NOT gates in C_z
            for x in range(N):
                # auditor formula: z(x) <_lex z  iff  OR_{i: z_i = 1} ( w_i AND AND_{j < i: z_j = 0} w_j )
                F = any(z[i] == 1 and w[x][i] and all(w[x][j] for j in range(i) if z[j] == 0) for i in range(T))
                assert F == (Z[x] < z)
                # ChatGPT recursion for [z(x) <=_lex z]
                A = 1
                for i in reversed(range(T)):
                    A = (w[x][i] & A) if z[i] == 0 else (w[x][i] | A)
                assert A == (Z[x] <= z)
                for i in range(n):
                    if not x >> i & 1:
                        assert all(a <= b for a, b in zip(w[x], w[x | 1 << i]))  # skeleton monotone
            cnt += 1
    print("sr: %d random circuits (n <= 5, T <= 4), %d (circuit, z) pairs: (a), (b), monotone cut formulas hold;"
          " max number of nonempty regions %d" % (trials, cnt, maxreg))

def expbias(b, w, gamma):
    """exact ExpBias - 1/2 of Tribes(b, w) = OR of b ANDs of width w at the balancing p."""
    p = (1 - 2 ** (-1.0 / b)) ** (1.0 / w)
    # block states: killed (some fixed 0) -> factor 1 ; j free, rest fixed 1 -> factor 1 - p^j (j = 0: factor 0)
    pr = [math.comb(w, j) * gamma ** j * ((1 - gamma) * p) ** (w - j) for j in range(w + 1)]
    pk = 1 - sum(pr)
    # distribution of the product over b iid blocks: dictionary DP on rounded logs, with an atom at 0
    dist = {0.0: 1.0}; zero = 0.0
    vals = [(0.0, pk)] + [(math.log(1 - p ** j), pr[j]) for j in range(1, w + 1)]
    for _ in range(b):
        nd = {}
        zero = zero + (1 - zero) * pr[0]
        for l, q in dist.items():
            for dl, r in vals:
                k = round(l + dl, 9); nd[k] = nd.get(k, 0.0) + q * r
        dist = nd
    tot = sum(dist.values())
    e = zero * 1.0 + sum(q * max(math.exp(l), 1 - math.exp(l)) for l, q in dist.items())
    assert abs(tot + zero - 1) < 1e-9
    return p, e - 0.5

def eb():
    for (b, w, g, claim) in [(4, 2, 0.1, 0.43037), (8, 3, 0.1, 0.40803), (16, 4, 0.1, 0.38856),
                             (8, 10, 0.05, 0.4475), (16, 8, 0.6, 0.1295)]:
        p, eta = expbias(b, w, g)
        print("eb: Tribes(%d,%d) gamma=%.2f: p=%.4f eta=%.5f (file: %.5f)" % (b, w, g, p, eta, claim))

def ch():
    # criterion (2): M <= K - 1 + K sum eps + (K - 1) sum eta.  "Forced" = (2) violated.
    K = 64; M = 4 * K; eps = Fr(6, 10) / K
    rhs = K - 1 + K * M * eps
    print("ch: K=%d M=%d all eps_i = 0.6/K >= 1/(2K), eta = 0: RHS of (2) = %s < M = %d: %s (forcing although no"
          " eps_i < 1/(2K))" % (K, M, rhs, M, rhs < M))
    eps = Fr(1, K); print("ch: all eps_i = 1/K: RHS = %s >= M: %s (nothing forced)" % (K - 1 + K * M * eps, K - 1 + K * M * eps >= M))
    print("ch: zero errors: (2) reads M <= K - 1, i.e. K >= M + 1 (Lemma BB writes K >= (M+1)/2)")

if __name__ == "__main__":
    {"av": av, "sr": sr, "eb": eb, "ch": ch}[sys.argv[1]]()
