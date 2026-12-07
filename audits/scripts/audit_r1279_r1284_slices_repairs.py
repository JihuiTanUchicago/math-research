#!/usr/bin/env python3
"""Audit run 84 (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 139 to 144 (rounds 1279 to 1284).
Standard library only. Modes:
  sls   Lemma SLS (R337): independent implementation, random circuits with NOT gates anywhere (also as output gate)
  rmi   Lemma RMI (R340): exhaustive on 5 vertices, random monotone functions, u = 2..5
  moeb  Section 144 heuristic: Moebius transform of f(U) = [x in U and U - x meets S]; signed tail of one critical vertex
  thr   Section 141 (a): (**) for the edge-count threshold with ONE convention on both sides (pointwise, or mixture average)
Usage: python3 audit_r1279_r1284_slices_repairs.py [sls|rmi|moeb|thr|all]
"""
import sys, random, itertools
from math import comb, lgamma, log, exp, sqrt

# ---------------------------------------------------------------- sls
def rand_circuit(rng, n, size, t):
    """gates: ('IN', i) | ('AND', a, b) | ('OR', a, b) | ('NOT', a); output = last gate."""
    gates = [('IN', i) for i in range(n)]
    kinds = ['NOT'] * t + [rng.choice(['AND', 'OR']) for _ in range(size - t)]
    rng.shuffle(kinds)
    if rng.random() < 0.3 and t > 0:           # force a negation as output gate sometimes
        i = max(j for j, k in enumerate(kinds) if k == 'NOT'); kinds[i], kinds[-1] = kinds[-1], kinds[i]
    for k in kinds:
        m = len(gates)
        if k == 'NOT': gates.append(('NOT', rng.randrange(m)))
        else: gates.append((k, rng.randrange(m), rng.randrange(m)))
    return gates

def evaluate(gates, x, b=None):
    """returns (output, list of values at the inputs of the NOT gates, list of NOT outputs). b: forced NOT outputs."""
    val = []; gin = []; out = []
    for g in gates:
        if g[0] == 'IN': v = (x >> g[1]) & 1
        elif g[0] == 'AND': v = val[g[1]] & val[g[2]]
        elif g[0] == 'OR': v = val[g[1]] | val[g[2]]
        else:
            gin.append(val[g[1]])
            v = (1 - val[g[1]]) if b is None else b[len(gin) - 1]
            out.append(v)
        val.append(v)
    return val[-1], gin, out

def mode_sls():
    rng = random.Random(84139)
    ncirc = ninp = viol = nonconst = 0
    for _ in range(400):
        n = rng.randint(2, 6); t = rng.randint(0, 4); size = rng.randint(t + 1, 16)
        gates = rand_circuit(rng, n, size, t)
        bs = sorted(itertools.product((0, 1), repeat=t), reverse=True)   # decreasing lex, coordinate 1 most significant
        T = 2 ** (t + 1) - 1
        table = {}                                                    # x -> (K, slices by formula)
        for x in range(1 << n):
            f, _, astar = evaluate(gates, x); astar = tuple(astar)
            R = bs.index(astar); K = 2 * R + f
            lexle = []; Cb = []
            for b in bs:
                cb, g, _ = evaluate(gates, x, b)
                E = all(g[j] for j in range(t) if b[j] == 0)
                Tor = any(g[i] and all(g[j] for j in range(i) if b[j] == 0) for i in range(t) if b[i] == 1)
                val = int(E or Tor)
                if val != int(astar <= b): viol += 1
                lexle.append(val); Cb.append(cb)
            m = []
            for j in range(1, T + 1):
                r = j // 2
                if j % 2 == 0: v = lexle[r]
                else: v = int((lexle[r + 1] if r + 1 < len(bs) else 0) or (lexle[r] and Cb[r]))
                if v != int(K >= j): viol += 1
                m.append(v)
            J = max([j + 1 for j in range(T) if m[j]], default=0)
            if J % 2 != f or J != K: viol += 1
            table[x] = (K, m); ninp += 1
        for x in range(1 << n):                                       # monotone on every cube edge
            for i in range(n):
                if not (x >> i) & 1:
                    y = x | (1 << i)
                    if table[y][0] < table[x][0] or any(a > c for a, c in zip(table[x][1], table[y][1])): viol += 1
        if len({table[x][0] for x in table}) > 1: nonconst += 1
        ncirc += 1
    print(f"sls: circuits {ncirc} (K non-constant in {nonconst}) inputs {ninp} violations {viol}")

# ---------------------------------------------------------------- rmi
def mode_rmi():
    rng = random.Random(84142)
    n = 5; V = range(n); pairs = list(itertools.combinations(V, 2)); N = len(pairs); idx = {e: i for i, e in enumerate(pairs)}
    def EU(U):
        m = 0
        for e in itertools.combinations(sorted(U), 2): m |= 1 << idx[e]
        return m
    funcs = []
    for _ in range(40):                                              # random monotone functions via random minterms
        terms = [sum(1 << i for i in rng.sample(range(N), rng.randint(1, 6))) for _ in range(rng.randint(1, 6))]
        funcs.append([int(any(W & t == t for t in terms)) for W in range(1 << N)])
    def conn(W):
        comp = list(V)
        for i, (a, b) in enumerate(pairs):
            if (W >> i) & 1:
                ca, cb = comp[a], comp[b]
                comp = [ca if c == cb else c for c in comp]
        return int(len(set(comp)) == 1)
    funcs.append([conn(W) for W in range(1 << N)])
    funcs.append([int(bin(W).count('1') >= 5) for W in range(1 << N)])
    worst = 0.0; eqdev = 0.0; viol = 0; cases = 0
    for g in funcs:
        for p in (0.3, 0.5, 0.7):
            pr = [p ** bin(W).count('1') * (1 - p) ** (N - bin(W).count('1')) for W in range(1 << N)]
            I = sum(pr[W] for W in range(1 << N) for i in range(N) if g[W | (1 << i)] != g[W & ~(1 << i)])
            for u in range(2, 6):
                masks = [EU(U) for U in itertools.combinations(V, u)]
                lhs = sum(pr[W] * sum(g[W | m] for m in masks) for W in range(1 << N) if not g[W])
                bound = (1 - p) * (1 + 1 / p) ** (comb(u, 2) - 1) * comb(n - 2, u - 2) * I
                cases += 1
                if lhs > bound * (1 + 1e-12): viol += 1
                if bound > 0: worst = max(worst, lhs / bound)
                if u == 2: eqdev = max(eqdev, abs(lhs - bound))
    print(f"rmi: functions {len(funcs)} cases {cases} violations {viol}; max lhs/bound for u >= 2: {worst:.4f}; "
          f"max |lhs - bound| at u = 2: {eqdev:.2e}")

# ---------------------------------------------------------------- moeb
def moebius(f, K):
    mu = {}
    for r in range(len(K) + 1):
        for U in itertools.combinations(K, r):
            mu[U] = sum((-1) ** (r - s) * f(X) for s in range(r + 1) for X in itertools.combinations(U, s))
    return mu

def mode_moeb():
    # (1) one critical vertex x = 0 with deficit r_x = 1, S = non-neighbours of x inside K
    bad = 0
    for msz in range(1, 6):
        K = tuple(range(msz + 2)); S = set(range(1, msz + 1))        # vertex msz+1 is a neighbour of x
        f = lambda U: int(0 in U and any(y in S for y in U))
        mu = moebius(f, K)
        for U, c in mu.items():
            if 0 in U and set(U) - {0} <= S and len(U) >= 2: exp_c = (-1) ** len(U)      # (-1)^(|S'|+1), |S'| = |U| - 1
            else: exp_c = 0
            if c != exp_c: bad += 1
        for v0 in range(2, msz + 2):
            tail = sum(c for U, c in mu.items() if len(U) >= v0)
            if tail != (-1) ** v0 * comb(msz - 1, v0 - 2): bad += 1
    print(f"moeb (1): f(U) = [x in U, U - x meets S]: mu(x + S') = (-1)^(|S'|+1) for every nonempty S' in S; "
          f"tail_v0 = (-1)^v0 C(|S| - 1, v0 - 2); mismatches {bad}")
    K = (0, 1, 2); S = {1, 2}; f = lambda U: int(0 in U and any(y in S for y in U))
    print(f"moeb (1): |U| = 3 = 1 + r_x + 1, r_x = 1: mu_f({{x, y, z}}) = {moebius(f, K)[K]} (the aimed lemma of Section 144 says 0)")
    # (2) the same with the actual function g = [max degree >= d] on a concrete graph: 7 vertices, d = 4,
    #     x = 0 adjacent to 4, 5, 6 (degree 3 = d - 1), all other degrees <= 1, K = {0, 1, 2, 3}
    n = 7; d = 4; edges = {(0, 4), (0, 5), (0, 6)}
    def g_after(U):
        E = set(edges) | set(itertools.combinations(sorted(U), 2))
        deg = [0] * n
        for a, b in E: deg[a] += 1; deg[b] += 1
        return int(max(deg) >= d)
    K = (0, 1, 2, 3); mu = moebius(g_after, K)
    print("moeb (2): max degree >= 4, W = star {04, 05, 06}, K = {0,1,2,3}: nonzero Moebius coefficients:",
          {U: c for U, c in mu.items() if c})
    for v0 in (3, 4):
        print(f"moeb (2): tail v0 = {v0}: {sum(c for U, c in mu.items() if len(U) >= v0)} "
              f"(formula (-1)^v0 C(3 - 1, v0 - 2) = {(-1) ** v0 * comb(2, v0 - 2)})")
    # (3) deficit r_x = 2: f(U) = [x in U, |U cap S| >= 2]
    K = tuple(range(6)); S = set(range(1, 6)); f = lambda U: int(0 in U and len(S & set(U)) >= 2)
    mu = moebius(f, K); ok = all(c == ((-1) ** (len(U) - 1) * (len(U) - 2) if 0 in U and len(U) >= 3 else 0) for U, c in mu.items())
    print(f"moeb (3): deficit 2: mu(x + S') = (-1)^|S'| (|S'| - 1) for |S'| >= 2: {ok} (opposite sign to deficit 1 at equal size)")

# ---------------------------------------------------------------- thr
def lbin(N, p, k): return lgamma(N + 1) - lgamma(k + 1) - lgamma(N - k + 1) + k * log(p) + (N - k) * log(1 - p)

def mode_thr():
    print("thr: edge-count threshold g = [|W| >= theta], theta = round(N/2), p' = 1/2, kappa = log n, Delta = 0.1, tau = 1, v0 = 3")
    print("     c3 = Pr[absent pairs inside a 3-set cover it] = Pr[Bin(3, 1/2) >= 2] = 1/2 (i.i.d. approximation of {|W| = theta - 1})")
    for n in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        N = n * (n - 1) // 2; kappa = log(n); a = kappa / n; Delta = 0.1; tau = 1.0; v0 = 3; th = round(N / 2)
        EC = exp(lgamma(n + 1) - lgamma(v0 + 1) - lgamma(n - v0 + 1) + v0 * log(a))          # E C(|K|, v0) = C(n, v0) a^v0
        # pointwise at the centre: lhs >= 2^v0 (1/2) E C(|K|, v0) Pr[|W| = theta - 1]; I_q <= N max_q Pr[Bin(N - 1, q) = theta - 1]
        P = exp(lbin(N, 0.5, th - 1))
        Imax = N * exp(lbin(N - 1, (th - 1) / (N - 1), th - 1))
        lhs_pt = 2 ** v0 * 0.5 * EC * P; rhs_pt = tau * (1 + Delta * Imax) / (2 * N)
        # mixture average on both sides: avg_p Pr[|W| = theta - 1] = 1/(Delta (N + 1)); avg_p I_p <= 1/Delta (Russo)
        lhs_av = 2 ** v0 * 0.5 * EC / (Delta * (N + 1)); rhs_av = tau * (1 + Delta * (1 / Delta)) / (2 * N)
        # the author's reading: lhs averaged (upper bound with C(|K|, 2) positions), rhs pointwise at the centre
        print(f"  n = {n:>7}: pointwise lhs_lower / rhs_upper = {lhs_pt / rhs_pt:9.3e};  averaged lhs_lower / rhs_upper = "
              f"{lhs_av / rhs_av:9.3e};  kappa^3 / (tau Delta) = {kappa ** 3 / (tau * Delta):9.3e}")

if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'all'
    for name, fn in (('sls', mode_sls), ('rmi', mode_rmi), ('moeb', mode_moeb), ('thr', mode_thr)):
        if m in (name, 'all'): fn()
