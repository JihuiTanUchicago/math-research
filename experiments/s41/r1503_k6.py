"""Round 1503: C1402 on triangle parity of K_6 (15 edge variables, 20 triangle monomials, nu = 4): distribution of
   X_T, and the minimum ratio P(X_T >= j) / P(Bin(t, s^3) >= j) for t = 1..4, over s up to 0.5 and up to 1."""
import itertools, sys, io, contextlib
sys.path.insert(0, 'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1502_cubic import binom_tail, rank_rows


def XT(mons, n, T):
    M = [0] * n
    for (i, j, k) in mons:
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            if T >> a & 1 and T >> b & 1 and T >> c & 1:
                M[b] ^= 1 << c
                M[c] ^= 1 << b
    idx = [x for x in range(n) if T >> x & 1]
    return rank_rows([sum(1 << t for t, y in enumerate(idx) if M[x] >> y & 1) for x in idx], len(idx)) // 2


m = 6
E = list(itertools.combinations(range(m), 2))
pos = {e: i for i, e in enumerate(E)}
n = len(E)
mons = [tuple(sorted((pos[(a, b)], pos[(a, c)], pos[(b, c)]))) for a, b, c in itertools.combinations(range(m), 3)]
H = {}
for T in range(1 << n):
    key = (bin(T).count('1'), XT(mons, n, T))
    H[key] = H.get(key, 0) + 1
print("max X_T:", max(x for _, x in H), "; X on all edges:", XT(mons, n, (1 << n) - 1))
for smax in (50, 100):
    for t in (1, 2, 3, 4):
        worst = (9.0, 0.0, 0)
        for i in range(1, smax + 1):
            s = 0.01 * i
            P = [0.0] * (n + 2)
            for (sz, x), c in H.items():
                P[x] += c * s ** sz * (1 - s) ** (n - sz)
            tails = [sum(P[j:]) for j in range(n + 2)]
            for j in range(1, t + 1):
                b = binom_tail(t, s ** 3, j)
                if b > 0 and tails[j] / b < worst[0]:
                    worst = (tails[j] / b, s, j)
        print("s <= %.2f, t = %d: min ratio %.4f at s = %.2f, j = %d" % (smax / 100, t, worst[0], worst[1], worst[2]))
