"""Round 1638 (R679): ONE-MODE LEMMA and the proof of C1458, exact checks by full enumeration.
bias(T; X, Y, Z) = P_(x in F2^X, y in F2^Y)(T(x, y, .) restricted to Z = 0) = 2^(-ark).
(a) ONE-MODE: for Z a q-random subset of the z-domain, E_Z bias(T; X, Y, Z) <= bias(T; X, Y, Zdom)^alpha,
    alpha = -log2(1 - q/2); exact over all Z with weights.
(b) MONOTONICITY: bias(T; X', Y', Z') >= bias(T; X, Y, Z) for X' in X, Y' in Y, Z' in Z (one mode at a time).
(c) THEOREM: E_S 2^(-arank_S(T)) <= 2^(-alpha3 ark(T)), alpha = -log2(1 - q/6), alpha3 = alpha^3, S q-random,
    arank_S the analytic rank of T on S x S x S; exact over all S, N = 3, 4, 5; random forms and the diagonal.
Also reports the slack -log2 E_S 2^(-arank_S) / ark(T) against alpha^3."""
import random, itertools, math

def bias(T, X, Y, Z):
    X, Y, Z = list(X), list(Y), list(Z)
    if not X or not Y or not Z: return 1.0
    cnt = 0
    for xm in range(1 << len(X)):
        for ym in range(1 << len(Y)):
            ok = True
            for c in Z:
                s = 0
                for i, a in enumerate(X):
                    if xm >> i & 1:
                        for j, b in enumerate(Y):
                            if ym >> j & 1: s ^= T[a][b][c]
                if s: ok = False; break
            if ok: cnt += 1
    return cnt / (1 << (len(X) + len(Y)))

def subsets(U):
    U = list(U)
    for k in range(len(U) + 1):
        for S in itertools.combinations(U, k): yield S

def _main():
    rng = random.Random(1638); badA = badB = badC = 0; worst = 9e9; nA = nC = 0
    for N in (3, 4, 5):
        forms = [[[[1 if rng.random() < d else 0 for _ in range(N)] for _ in range(N)] for _ in range(N)] for d in (0.1, 0.2, 0.35, 0.5) for _ in range(2 if N == 5 else 4)]
        forms.append([[[1 if a == b == c else 0 for c in range(N)] for b in range(N)] for a in range(N)])
        for T in forms:
            full = list(range(N)); b0 = bias(T, full, full, full)
            if b0 >= 1.0: continue
            ark = -math.log2(b0)
            for q in (0.3, 0.6, 1.0):
                al = -math.log2(1 - q / 2)
                if N <= 4:
                    E = sum(q ** len(Z) * (1 - q) ** (N - len(Z)) * bias(T, full, full, Z) for Z in subsets(full))
                    nA += 1
                    if E > b0 ** al + 1e-12: badA += 1
                al3 = (-math.log2(1 - q / 6)) ** 3
                E = sum(q ** len(S) * (1 - q) ** (N - len(S)) * bias(T, S, S, S) for S in subsets(full))
                nC += 1
                if E > 2 ** (-al3 * ark) + 1e-12: badC += 1
                if E < 1: worst = min(worst, (-math.log2(E) / ark) / al3)
            if N <= 4:
                for _ in range(20):
                    X = [i for i in full if rng.random() < 0.7]; Y = [i for i in full if rng.random() < 0.7]; Z = [i for i in full if rng.random() < 0.7]
                    X2 = [i for i in X if rng.random() < 0.6]
                    if bias(T, X2, Y, Z) < bias(T, X, Y, Z) - 1e-12: badB += 1
    print('(a) one-mode lemma: cases', nA, 'failures', badA)
    print('(b) monotonicity under restriction: failures', badB)
    print('(c) theorem E_S 2^(-arank_S) <= 2^(-alpha^3 ark): cases', nC, 'failures', badC, 'min slack ratio %.1f' % worst)

if __name__ == '__main__':
    _main()
