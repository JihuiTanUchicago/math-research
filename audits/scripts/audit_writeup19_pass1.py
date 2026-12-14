#!/usr/bin/env python3
"""Audit run 216 (second unit), write-up Section 19.3: the planted chain for cubics on the edges of K_4 and K_5
(independent code, standard library only).
 per K:   abs(bias_p P_K)^4 <= E_S bias(T; (S - E(K))^3) <= bias(T; U_K^3)^(alpha^3),  alpha = log2(1/(1 - q/6)), q = 2p
 null:    abs(bias_p P)^4  <= E_S bias(T; S^3) <= bias(T)^(alpha^3)
 kernel:  E_K bias(T; U_K^3) <= bias(T; R^3) + P_K(E(K) meets R) for every R of size 3 (K_4 only)
 U3:      E_(x,h,g,k) (-1)^(third derivative of P) = bias(T)   (R681)"""
import itertools, math, random
random.seed(1916)

def run(n, ks, ncub, ps, kernel):
    edges = list(itertools.combinations(range(n), 2)); N = len(edges); idx = {e: i for i, e in enumerate(edges)}
    full = (1 << N) - 1
    pc = [bin(x).count('1') for x in range(1 << N)]
    out = dict(chain=0, fail=0, kern=0, kfail=0, u3=0, u3fail=0)
    for rep in range(ncub):
        mons = [m for d in (1, 2, 3) for m in itertools.combinations(range(N), d) if random.random() < (0.35 if d == 3 else 0.3)]
        if rep == 0:  # triangle parity
            mons = [tuple(sorted((idx[(a, b)], idx[(a, c)], idx[(b, c)]))) for a, b, c in itertools.combinations(range(n), 3)]
        masks = [sum(1 << i for i in m) for m in mons]
        P = [sum(1 for mk in masks if x & mk == mk) & 1 for x in range(1 << N)]
        cub = [m for m in mons if len(m) == 3]
        # slices: for (a, b) the mask of c with T[a][b][c] = 1
        sl = [[0] * N for _ in range(N)]
        for m in cub:
            for a, b, c in itertools.permutations(m): sl[a][b] |= 1 << c
        # bias(T; S^3) for all S: count pairs (x, y) in S with T(x, y, .) = 0 on S
        vec = [[0] * (1 << N) for _ in range(N)]   # vec[a][y] = sum_b y_b sl[a][b]
        for a in range(N):
            for y in range(1, 1 << N):
                low = (y & -y).bit_length() - 1
                vec[a][y] = vec[a][y & (y - 1)] ^ sl[a][low]
        def bias(S):
            subs = []; s = S
            while True:
                subs.append(s)
                if s == 0: break
                s = (s - 1) & S
            cnt = 0
            for y in subs:
                va = [vec[a][y] & S for a in range(N) if (S >> a) & 1]
                # number of x in F2^S with sum_a x_a va[a] = 0 is 2^(|S| - rank)
                rows = list(va); r = 0
                while rows:
                    p = rows.pop()
                    if p:
                        r += 1; low = p & -p
                        rows = [v ^ p if v & low else v for v in rows]
                cnt += 1 << (len(va) - r)
            return cnt / (len(subs) ** 2)
        B = [bias(S) for S in range(1 << N)]
        if N <= 6:
            tot = 0
            for h in range(1 << N):
                for g in range(1 << N):
                    for k in range(1 << N):
                        x = random.randrange(1 << N)
                        d = P[x] ^ P[x ^ h] ^ P[x ^ g] ^ P[x ^ k] ^ P[x ^ h ^ g] ^ P[x ^ h ^ k] ^ P[x ^ g ^ k] ^ P[x ^ h ^ g ^ k]
                        tot += 1 - 2 * d
            out['u3'] += 1
            if abs(tot / 8 ** N - B[full]) > 1e-12: out['u3fail'] += 1
        for p in ps:
            q = 2 * p; al3 = math.log2(1 / (1 - q / 6)) ** 3
            wq = [q ** pc[S] * (1 - q) ** (N - pc[S]) for S in range(1 << N)]
            wp = [p ** pc[x] * (1 - p) ** (N - pc[x]) for x in range(1 << N)]
            b = sum(wp[x] * (1 - 2 * P[x]) for x in range(1 << N))
            mid = sum(wq[S] * B[S] for S in range(1 << N)); out['chain'] += 1
            if abs(b) ** 4 > mid + 1e-12 or mid > B[full] ** al3 + 1e-12: out['fail'] += 1
            for k in ks:
                for K in itertools.combinations(range(n), k):
                    EK = sum(1 << idx[e] for e in itertools.combinations(K, 2)); U = full & ~EK
                    bK = 0.0; sub = U
                    while True:
                        x = sub | EK
                        bK += p ** pc[sub] * (1 - p) ** (pc[U] - pc[sub]) * (1 - 2 * P[x])
                        if sub == 0: break
                        sub = (sub - 1) & U
                    mid = sum(wq[S] * B[S & U] for S in range(1 << N)); out['chain'] += 1
                    if abs(bK) ** 4 > mid + 1e-12 or mid > B[U] ** al3 + 1e-12: out['fail'] += 1
        if kernel:
            for k in ks:
                Ks = list(itertools.combinations(range(n), k))
                EKs = [sum(1 << idx[e] for e in itertools.combinations(K, 2)) for K in Ks]
                lhs = sum(B[full & ~EK] for EK in EKs) / len(Ks)
                for R in itertools.combinations(range(N), 3):
                    Rm = sum(1 << i for i in R)
                    rhs = B[Rm] + sum(1 for EK in EKs if EK & Rm) / len(Ks); out['kern'] += 1
                    if lhs > rhs + 1e-12: out['kfail'] += 1
                    # monotonicity used by the kernel step
                    for EK in EKs:
                        if not EK & Rm and B[full & ~EK] > B[Rm] + 1e-12: out['kfail'] += 1
    return out

print("K_4 (N = 6), k = 2, 3:", run(4, (2, 3), 6, (0.2, 0.35, 0.5), True))
print("K_5 (N = 10), k = 2:", run(5, (2,), 2, (0.25, 0.5), False))
