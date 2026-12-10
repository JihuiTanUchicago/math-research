"""Round 1770 (R810, F390): direct sums of normal forms. A form is a dict (k, i, j) -> 1 for i < j meaning B(e_i, e_j) has e_k-coefficient 1; B(e_i, e_i) = e_i.
For B = B1 + B2 (coordinates of B2 shifted by d1, no cross terms) compute R_2, the evaluation matrix N, its corank, the directed cycles of the arc graph
(lengths 2..8), nu, tau and pairwise disjointness, and compare corank N with corank N1 + corank N2.
Usage: python3 r1770_dirsum.py seed samples"""
import sys
import random
import itertools


def Mrows(D, coef, x):
    rows = [((x >> k) & 1) << k for k in range(D)]
    for (k, i, j) in coef:
        if (x >> i) & 1:
            rows[k] ^= 1 << j
        if (x >> j) & 1:
            rows[k] ^= 1 << i
    return rows


def apply(rows, z):
    out = 0
    for k, r in enumerate(rows):
        if bin(r & z).count("1") & 1:
            out |= 1 << k
    return out


def rank(vs):
    piv = {}; rk = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v; rk += 1; break
    return rk


def analyse(D, coef, want_cycles=True):
    R = []; rows = {}
    for x in range(1 << D):
        r = Mrows(D, coef, x)
        if rank(r) <= 2:
            R.append(x); rows[x] = r
    n = len(R)
    Nr = []
    for x in R:
        v = 0
        for j, y in enumerate(R):
            if apply(rows[x], y) == x:
                v |= 1 << j
        Nr.append(v)
    cork = n - rank(Nr)
    if not want_cycles:
        return cork, None
    arc = [[(i != j) and ((Nr[i] >> j) & 1) for j in range(n)] for i in range(n)]
    cyc = set()

    def dfs(start, cur, path, L):
        if len(path) == L:
            if arc[cur][start]:
                cyc.add((L, frozenset(path)))
            return
        for v in range(start + 1, n):
            if arc[cur][v] and v not in path:
                dfs(start, v, path + [v], L)
    for L in range(2, 9):
        for s in range(n):
            dfs(s, s, [s], L)
    cl = list(cyc)
    lens = sorted(set(L for L, _ in cl))
    disj = all(not (a[1] & b[1]) for a, b in itertools.combinations(cl, 2))
    return cork, (lens, len(cl), disj)


def shift(coef, d1):
    return [(k + d1, i + d1, j + d1) for (k, i, j) in coef]


def all_forms(D):
    triples = [(k, i, j) for k in range(D) for i in range(D) for j in range(i + 1, D)]
    return triples


def random_form(D, rng, dens):
    return [t for t in all_forms(D) if rng.random() < dens]


seed = int(sys.argv[1]); samples = int(sys.argv[2])
rng = random.Random(seed)
# singular forms of dimension 3 (exhaustive) and samples of dimension 4
T3 = all_forms(3)
sing3 = []; nons3 = []
for f in range(1 << len(T3)):
    coef = [T3[b] for b in range(len(T3)) if (f >> b) & 1]
    c, _ = analyse(3, coef, False)
    (sing3 if c else nons3).append(coef)
print("d = 3: singular %d, nonsingular %d" % (len(sing3), len(nons3)))
T4 = all_forms(4)
four = []
while len([1 for c in four if c[1] > 0]) < samples:
    coef = [t for t in T4 if rng.random() < rng.choice([0.1, 0.3, 0.5])]
    c, info = analyse(4, coef, True)
    if c > 0 and info[0] == [4]:
        four.append((coef, c))
print("collected %d singular d = 4 forms with a 4-cycle" % len(four))
# (a) uniformity counterexample: 3-cycle form + 4-cycle form at d = 7
c3 = sing3[0]; c4, k4 = four[0]
cs, info = analyse(7, c3 + shift(c4, 3), True)
print("(a) sum of %s and %s: corank %d, cycle lengths %s, cycles %d, pairwise disjoint %s" % (c3, c4, cs, info[0], info[1], info[2]))
# (b) corank additivity on many sums
ok = 0; tot = 0; disj = 0; lenmix = 0; eqcyc = 0
pairs = []
for t in range(samples):
    a = rng.choice(sing3 + nons3[:40]); b = rng.choice([c for c, _ in four] + [random_form(4, rng, 0.3) for _ in range(2)])
    pairs.append((3, a, 4, b))
for t in range(samples):
    a = rng.choice(sing3 + nons3[:40]); b = rng.choice(sing3 + nons3[:40])
    pairs.append((3, a, 3, b))
for d1, a, d2, b in pairs:
    c1, i1 = analyse(d1, a, True); c2, i2 = analyse(d2, b, True)
    c, i = analyse(d1 + d2, a + shift(b, d1), True)
    tot += 1; ok += (c == c1 + c2); disj += i[2]; lenmix += (len(i[0]) > 1); eqcyc += (i[1] == i1[1] + i2[1])
print("(b) sums tested %d: corank = corank1 + corank2 for %d; cycles of the sum = cycles of the summands (count) %d; all cycles pairwise disjoint %d; sums with two cycle lengths %d" % (tot, ok, eqcyc, disj, lenmix))
