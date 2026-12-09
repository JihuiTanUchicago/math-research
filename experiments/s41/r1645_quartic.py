"""Round 1645 (R686): RESTRICTED-ARANK in every degree, checked for quartics.
Claim: for P of degree <= D over F2 with D-linear form T (T = D_(h_1) ... D_(h_D) P, symmetric, entries 1 on the
permutations of the degree-D monomials), abs(bias_p P)^(2^(D-1)) <= E_S 2^(-arank_S(T)) <= 2^(-a^D arank(T)),
a = log2(1/(1 - q/(2D))), q = 2p (SPARSE-VDC, Cauchy-Schwarz, AFFINE-EXP-MOMENT, R685).
Full enumeration for D = 4, N = 4, 5, 6 (and D = 3 as control), p in {0.15, 0.3, 0.5}; quartics with lower-degree parts."""
import itertools, math, random, sys
sys.path.insert(0, '.')
from r1644_klinear import bias

def poly(N, D, rng, dtop, dlow):
    top = [m for m in itertools.combinations(range(N), D) if rng.random() < dtop]
    low = [m for k in range(D) for m in itertools.combinations(range(N), k) if rng.random() < dlow]
    return top, low

def biasp(mons, N, p):
    tot = 0.0
    for x in range(1 << N):
        w = 1.0; v = 0
        for i in range(N): w *= p if x >> i & 1 else 1 - p
        for m in mons:
            if all(x >> i & 1 for i in m): v ^= 1
        tot += w * (-1) ** v
    return tot

def form(top, N, D):
    T = {idx: 0 for idx in itertools.product(range(N), repeat=D)}
    for m in top:
        for perm in itertools.permutations(m): T[perm] = 1
    return T

def _main():
    rng = random.Random(1645); bad1 = bad2 = 0; n = 0; out = []
    for D, Ns in ((3, (4, 5)), (4, (4, 5, 6))):
        for N in Ns:
            for t in range(6 if N < 6 else 3):
                top, low = poly(N, D, rng, [0.3, 0.6, 0.9][t % 3], 0.3)
                if not top: continue
                T = form(top, N, D); full = list(range(N))
                sb = {S: bias(T, D, S) for s in range(N + 1) for S in itertools.combinations(full, s)}
                b0 = sb[tuple(full)]; ark = -math.log2(b0)
                for p in (0.15, 0.3, 0.5):
                    q = 2 * p; a = -math.log2(1 - q / (2 * D))
                    lhs = abs(biasp(top + low, N, p)) ** (2 ** (D - 1))
                    mid = sum(q ** len(S) * (1 - q) ** (N - len(S)) * v for S, v in sb.items())
                    n += 1
                    if lhs > mid + 1e-12: bad1 += 1
                    if mid > b0 ** (a ** D) + 1e-12: bad2 += 1
                out.append((D, N, len(top), round(ark, 3)))
    print('forms', out)
    print('cases', n, 'RESTRICTED-ARANK failures', bad1, 'R685 failures', bad2)

if __name__ == '__main__':
    _main()
