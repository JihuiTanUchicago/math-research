# Audit run 213 (second AI audit), write-up Sections 25, 26. Python 3 standard library only.
# (1) F2-degree of the square wave 1[(w + c) mod 2D >= D] as a symmetric function of m variables.
# (2) Vertex Moebius decomposition (26.3) and the level split (25.3) by brute force at n = 6 for arbitrary F.
# (3) Closed forms of Psi for edge-count functions of a matching, a star, a clique, K_(2,3) at n = 6.
# (4) Numbers of R747 / F374 (10^142, 10^440.7, 10^17878.6) and the tail bound of the matching lemma.
import itertools, random, math
from fractions import Fraction as Fr
random.seed(213)

# ---------- (1)
def sym_degree(g, m):
    # g: table g(0..m) in {0,1}; symmetric ANF coefficient of e_j is sum over i 'subset' j (binary) of g(i) mod 2
    deg = 0
    for j in range(m + 1):
        c = 0
        for i in range(j + 1):
            if i & j == i: c ^= g[i]
        if c: deg = j
    return deg
print("(1) max over shifts c of the F2-degree of 1[(w+c) mod 2D >= D] on m variables")
for D in (2, 3, 4, 5, 6, 8, 16):
    row = []
    for m in (D, 2 * D, 12, 20, 40, 64):
        row.append(max(sym_degree([1 if (w + c) % (2 * D) >= D else 0 for w in range(m + 1)], m) for c in range(2 * D)))
    print("   D = %2d: m = D, 2D, 12, 20, 40, 64 -> degrees" % D, row)

# ---------- (2), (3)
n = 6
V = list(range(n)); E = list(itertools.combinations(V, 2)); NE = len(E); eidx = {e: i for i, e in enumerate(E)}
def emask(W):
    m = 0
    for e in itertools.combinations(sorted(W), 2): m |= 1 << eidx[e]
    return m
subsets = [frozenset(s) for r in range(n + 1) for s in itertools.combinations(V, r)]
EM = {W: emask(W) for W in subsets}
def analyse(F, label, ks=(3, 4)):
    # F: list of 2^NE values (ints). Exact rational arithmetic.
    tot = sum(F); size = 1 << NE
    cond = {}
    for W in subsets:
        mk = EM[W]; s = 0; c = 0
        for x in range(size):
            if x & mk == mk: s += F[x]; c += 1
        cond[W] = Fr(s, c) - Fr(tot, size)          # phi(W)
    Psi = {}
    for U in subsets:
        Psi[U] = sum((-1) ** (len(U) - r) * cond[frozenset(W)] for r in range(len(U) + 1) for W in itertools.combinations(sorted(U), r))
    # Fourier side: Psi(U) = sum over S with vertex set exactly U of hat F(S) (-1)^|S|
    f = list(F)
    h = 1
    while h < size:
        for x in range(0, size, 2 * h):
            for y in range(x, x + h):
                u, w = f[y], f[y + h]; f[y] = u + w; f[y + h] = u - w
        h *= 2
    vs = [0] * size
    for S in range(1, size):
        low = S & -S; e = E[low.bit_length() - 1]
        vs[S] = vs[S ^ low] | (1 << e[0]) | (1 << e[1])
    four = {}
    for S in range(1, size):
        four[vs[S]] = four.get(vs[S], 0) + f[S] * (-1) ** bin(S).count("1")
    errF = max(abs(Psi[U] - Fr(four.get(sum(1 << v for v in U), 0), size)) for U in subsets)
    out = []
    for k in ks:
        Ks = [frozenset(K) for K in itertools.combinations(V, k)]
        planted = Fr(0)
        for K in Ks:
            mk = EM[K]
            planted += Fr(sum(F[x | mk] for x in range(size)), size)
        planted /= len(Ks)
        diff = planted - Fr(tot, size)
        rhs = sum(Psi[U] * Fr(math.comb(n - len(U), k - len(U)), math.comb(n, k)) for U in subsets if 2 <= len(U) <= k)
        rho = Fr(math.comb(k, 2), math.comb(n, 2))
        lvl1 = -rho * Fr(sum(f[1 << i] for i in range(NE)), size)
        first_vertex = sum(Psi[U] for U in subsets if len(U) == 2) * rho
        out.append((k, diff == rhs, lvl1 == first_vertex, float(diff)))
    print("   %-28s Fourier form of Psi: max error %s; (k, identity exact, level-1 = u=2 term, diff):" % (label, errF), out)
    return Psi
print("(2) vertex Moebius decomposition at n = 6 (exact rationals)")
analyse([random.choice((-1, 1)) for _ in range(1 << NE)], "random +-1 function")
analyse([random.randint(-3, 3) for _ in range(1 << NE)], "random integer function")
def count_fn(J, G):
    mk = [1 << eidx[e] for e in J]
    return [(-1) ** G[sum(1 for b in mk if x & b)] for x in range(1 << NE)]
def phi_count(G, m):
    # phi(c) = E(-1)^G(c + Bin(m-c)) - E(-1)^G(Bin(m))
    def ex(c): return sum(Fr(math.comb(m - c, i), 2 ** (m - c)) * (-1) ** G[c + i] for i in range(m - c + 1))
    return [ex(c) - ex(0) for c in range(m + 1)]
def delta(f, j): return sum(math.comb(j, i) * (-1) ** (j - i) * f[i] for i in range(j + 1))
print("(3) closed forms of Psi for edge-count functions (all tables G)")
# matching
J = [(0, 1), (2, 3), (4, 5)]; bad = 0
for G in itertools.product((0, 1), repeat=4):
    Psi = analyse(count_fn(J, G), "matching G=%s" % (G,), ks=(3,)) if G in ((0, 1, 1, 0), (0, 0, 1, 1)) else None
    if Psi is None:
        F = count_fn(J, G); Psi = None
    ph = phi_count(G, 3)
    if Psi is None: continue
    for U in subsets:
        pairs = [e for e in J if e[0] in U and e[1] in U]
        want = delta(ph, len(pairs)) if len(U) == 2 * len(pairs) and len(U) > 0 else 0
        if Psi[U] != want: bad += 1
print("   matching, 2 tables: mismatches with (Delta^j phi)(0):", bad)
# star centre 0, leaves 1..4 ; clique on 0..3 ; K_(2,3) on {0,1} x {2,3,4}
shapes = {"star m=4": [(0, i) for i in range(1, 5)], "clique r=4": list(itertools.combinations(range(4), 2)),
          "K_(2,3)": [(a, b) for a in (0, 1) for b in (2, 3, 4)]}
for name, J in shapes.items():
    m = len(J); bad = 0
    for trial in range(2):
        G = [random.randint(0, 1) for _ in range(m + 1)]
        Psi = analyse(count_fn(J, G), "%s G=%s" % (name, "".join(map(str, G))), ks=(3,))
        ph = phi_count(G, m)
        for U in subsets:
            if not U: continue
            if name.startswith("star"):
                want = delta(ph, len(U) - 1) if 0 in U and all(v <= 4 for v in U) and len(U) >= 2 else 0
            elif name.startswith("clique"):
                psi = [ph[math.comb(s, 2)] for s in range(5)]
                want = delta(psi, len(U)) if all(v <= 3 for v in U) else 0
            else:
                al = len([v for v in U if v in (0, 1)]); be = len([v for v in U if v in (2, 3, 4)])
                want = sum(math.comb(al, i) * math.comb(be, j) * (-1) ** (al - i + be - j) * ph[i * j]
                           for i in range(al + 1) for j in range(be + 1)) if al + be == len(U) else 0
            if Psi[U] != want: bad += 1
    print("   %s: mismatches with the closed form: %d" % (name, bad))

# ---------- (4)
print("(4) R747 / F374: log10 of (c D)^l Pr[S subset E(K)] at the full clique l = C(k,2), c = 4")
for (nn, k, D) in ((10 ** 6, 32, 1), (10 ** 6, 32, 4), (10 ** 6, 251, 1)):
    l = math.comb(k, 2)
    val = l * math.log10(4 * D) - (math.lgamma(nn + 1) - math.lgamma(k + 1) - math.lgamma(nn - k + 1)) / math.log(10)
    print("   n = %d, k = %d, D = %d: 10^%.1f" % (nn, k, D, val))
print("   controlled range: largest v with sum over 3 <= v' <= v of (4D)^C(v',2) P_v' <= 0.01 * 4 D rho (per-vertex-count worst level)")
for D in (1, 2, 4, 16):
    nn, k = 10 ** 6, 32; rho = k * (k - 1) / (nn * (nn - 1)); s = 0.0; best = 2
    for v in range(3, k + 1):
        lp = math.comb(v, 2) * math.log(4 * D) + sum(math.log((k - i) / (nn - i)) for i in range(v))
        s += math.exp(lp) if lp < 700 else float("inf")
        if s <= 0.01 * 4 * D * rho: best = v
        else: break
    print("   D = %2d: v <= %d ; 2 log(n/k)/log(4D) - 1 = %.1f" % (D, best, 2 * math.log(nn / k) / math.log(4 * D) - 1))
print("   matching tail: exact sum over j >= 2 of C(m,j) P_2j 2^(j+1) against 2 x^2 e^x, x = 2 m k^2/n^2, and against rho")
for (nn, k, m) in ((10 ** 4, 16, 52), (10 ** 6, 32, 208), (10 ** 4, 16, 600), (10 ** 4, 16, 5000)):
    P = lambda u: math.exp(sum(math.log((k - i) / (nn - i)) for i in range(u)))
    tail = sum(math.comb(m, j) * P(2 * j) * 2 ** (j + 1) for j in range(2, min(m, k // 2) + 1))
    x = 2 * m * k * k / nn ** 2; rho = k * (k - 1) / (nn * (nn - 1))
    print("   n = %d, k = %d, m = %d (n/k = %d): tail = %.3e <= bound %.3e ; tail/rho = %.3e" % (nn, k, m, nn // k, tail, 2 * x * x * math.exp(x), tail / rho))
