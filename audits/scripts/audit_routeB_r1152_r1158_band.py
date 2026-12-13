#!/usr/bin/env python3
"""Audit run 190: independent checks for rounds 1152, 1153, 1158 of proofs/STATUS_ROUTE_B_CLAUDE.md
(Lemma SAND, Theorem BAND / R262, Theorem SNC (a) / R264 of proofs/MILESTONE_B_FILTERS_CLAUDE.md).
Written from the statements; experiments/s41 not read. Standard library only.

band : n = 6. Random monotone f. D_v is (1) the genuine Berkowitz circuit of the full minterm expansion
       of f (every literal NOT x_j replaced by [sum_{i != j} x_i >= v]), (2) the pointwise minimal and
       (3) maximal sandwich function, (4) a random monotone sandwich function. Lemma SAND is checked
       for (1); the downward extension of Theorem BAND is built for every band [w, t] and checked for
       agreement with f on the band and for monotonicity.
snc  : random symmetric-NOT skeletons: q_i = a random function of (weight, z_1..z_{i-1}) that is
       nondecreasing in the weight and in every z_j; count the weights where (z_1..z_t) changes.
"""
import sys, random
n = 6
X = range(1 << n)
W = [bin(x).count("1") for x in X]

def is_monotone(F):
    return all(F[x] <= F[x | (1 << j)] for x in X for j in range(n))

def random_monotone(rnd):
    # up-closure of random minterms, then random monotone thinning from the top
    F = [0] * (1 << n)
    for _ in range(rnd.randint(1, 5)):
        s = 0
        for j in rnd.sample(range(n), rnd.randint(1, 4)): s |= 1 << j
        for x in X:
            if x & s == s: F[x] = 1
    return F

def berkowitz(F, v):
    D = [0] * (1 << n)
    ones = [a for a in X if F[a]]
    for x in X:
        val = 0
        for a in ones:
            ok = True
            for j in range(n):
                xj = x >> j & 1
                lit = xj if a >> j & 1 else (1 if W[x] - xj >= v else 0)
                if not lit: ok = False; break
            if ok: val = 1; break
        D[x] = val
    return D

def sandwich_ok(F, D, v):
    return all((D[x] == F[x]) if W[x] == v else (D[x] <= F[x]) if W[x] < v else (D[x] >= F[x]) for x in X)

def extreme(F, v, top):
    return [F[x] if W[x] == v else (F[x] if (W[x] < v) == top else (0 if W[x] < v else 1)) for x in X]

def random_sandwich(F, v, rnd):
    # random monotone function between the minimal and the maximal sandwich function
    lo, hi = extreme(F, v, False), extreme(F, v, True)
    D = lo[:]
    order = sorted(X, key=lambda x: -W[x])
    for x in order:                       # from the top: D[x] may be 1 only if hi allows; keep up-closed
        if D[x] == 0 and hi[x] == 1 and rnd.random() < 0.5 and all(D[x | (1 << j)] for j in range(n)):
            D[x] = 1
    return D

def band(F, Dfam):
    """returns number of bands checked, failures"""
    checked = fails = 0
    for t in range(n + 1):
        G = Dfam[t][:]
        for w in range(t - 1, -1, -1):
            newG = [0] * (1 << n)
            for x in X:
                first = (W[x] >= w + 1) and G[x]
                cnt = sum(G[x | (1 << j)] for j in range(n))
                second = Dfam[w][x] and cnt >= n - w
                newG[x] = 1 if (first or second) else 0
            G = newG
            checked += 1
            if not is_monotone(G) or any(G[x] != F[x] for x in X if w <= W[x] <= t):
                fails += 1
    return checked, fails

def run_band(trials=150):
    rnd = random.Random(7)
    tot = {"berkowitz": [0, 0], "minimal": [0, 0], "maximal": [0, 0], "random": [0, 0]}
    sand = 0
    for _ in range(trials):
        F = random_monotone(rnd)
        assert is_monotone(F)
        fams = {
            "berkowitz": [berkowitz(F, v) for v in range(n + 1)],
            "minimal": [extreme(F, v, False) for v in range(n + 1)],
            "maximal": [extreme(F, v, True) for v in range(n + 1)],
            "random": [random_sandwich(F, v, rnd) for v in range(n + 1)],
        }
        for name, fam in fams.items():
            for v in range(n + 1):
                assert is_monotone(fam[v]) and sandwich_ok(F, fam[v], v), (name, v)
                if name == "berkowitz": sand += 1
            c, f = band(F, fam)
            tot[name][0] += c; tot[name][1] += f
    print("Lemma SAND: %d genuine Berkowitz circuits (minterm expansion) checked, all monotone sandwiches" % sand)
    for name, (c, f) in tot.items():
        print("Theorem BAND, D_v = %-9s: %d bands, %d failures" % (name, c, f))

def run_snc(trials=300):
    rnd = random.Random(3)
    for N in (20, 200):
        for t in range(1, 7):
            worst = 0
            for _ in range(trials):
                # q_i(weight, z) = [weight >= thr_i(z)], thr nonincreasing in every z_j (so q_i is monotone)
                thr = []
                for i in range(t):
                    base = {}
                    for zmask in range(1 << i):
                        base[zmask] = rnd.randint(0, N + 1)
                    for zmask in sorted(base, key=lambda m: bin(m).count("1")):   # enforce monotonicity
                        for j in range(i):
                            if not zmask >> j & 1:
                                up = zmask | (1 << j)
                                base[up] = min(base[up], base[zmask])
                    # second pass to make it fully consistent
                    for zmask in sorted(base, key=lambda m: bin(m).count("1")):
                        for j in range(i):
                            if not zmask >> j & 1:
                                assert base[zmask | (1 << j)] <= base[zmask]
                    thr.append(base)
                prev = None; br = 0
                for wgt in range(N + 1):
                    zmask = 0
                    for i in range(t):
                        q = 1 if wgt >= thr[i][zmask] else 0
                        if not q: zmask |= 1 << i
                    if prev is not None and zmask != prev: br += 1
                    prev = zmask
                worst = max(worst, br)
            assert worst <= 2 ** t - 1
            print("SNC (a): n = %3d, t = %d: max breakpoints %2d <= 2^t - 1 = %2d" % (N, t, worst, 2 ** t - 1))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("band", "all"): run_band()
    if mode in ("snc", "all"): run_snc()
