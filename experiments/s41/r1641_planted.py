"""Round 1641 (R682): the planted middle regime C1483, exact computations on edge coordinates.
Coordinates: edges of K_n (N = C(n,2)). T: symmetric trilinear form of a cubic in the edge variables.
U_K = edges not inside K (K a k-set of vertices). Quantities, all exact by enumeration:
  ark(T) = -log2 bias(T), bias(T; U, U, U) = E_(x in F2^U) 2^(-rank M_x[U, U]),  M_x[c][b] = sum_a x_a T[a][b][c];
  loss(T) = ark(T) - (-log2 E_K bias(T; U_K, U_K, U_K)) compared with the worst-case loss 3 C(k,2) of R680;
  identity check (a): bias(T; U, U, U) computed two ways (formula above and the pair count over (x, y) in F2^U)
  for n = 5;
  (b) one-mode removal bound: E_K bias(T; [N], [N], U_K) <= E_x 2^(-rank M_x) E_K 2^(abs(R_x meet E(K))) with R_x a
  fixed row basis (exact).
Cubics: triangle parity (monomials = triangles), random cubics in the edge variables, and a cubic supported on the
edges of a fixed small vertex set."""
import random, itertools, math

def edges(n):
    return list(itertools.combinations(range(n), 2))

def tform_from(mons, N):
    T = [[[0] * N for _ in range(N)] for _ in range(N)]
    for m in mons:
        for a, b, c in itertools.permutations(m): T[a][b][c] = 1
    return T

def rows_of(T, N, x, U, cols=None):
    rows = []
    cols = U if cols is None else cols
    for c in U:
        v = 0
        for j, b in enumerate(cols):
            s = 0
            for a in range(N):
                if x >> a & 1 and T[a][b][c]: s ^= 1
            if s: v |= 1 << j
        rows.append(v)
    return rows

def rank_and_basis(rows):
    basis = []; idx = []
    for i, v in enumerate(rows):
        w = v
        for b in basis: w = min(w, w ^ b)
        if w: basis.append(w); idx.append(i)
    return len(basis), idx

def bias_U(T, N, U):
    U = list(U); tot = 0.0
    xs = [0]
    for a in U: xs = xs + [x | (1 << a) for x in xs]
    for x in xs:
        r, _ = rank_and_basis(rows_of(T, N, x, U))
        tot += 2.0 ** (-r)
    return tot / len(xs)

def bias_pairs(T, N, U):
    U = list(U); cnt = 0; tot = 0
    for xm in range(1 << len(U)):
        x = sum(1 << U[i] for i in range(len(U)) if xm >> i & 1)
        for ym in range(1 << len(U)):
            y = [U[i] for i in range(len(U)) if ym >> i & 1]
            ok = True
            for c in U:
                s = 0
                for a in range(N):
                    if x >> a & 1:
                        for b in y: s ^= T[a][b][c]
                if s: ok = False; break
            cnt += ok; tot += 1
    return cnt / tot

def _main():
    rng = random.Random(1641)
    out = []; badA = 0; badB = 0
    for n, k in ((5, 2), (5, 3), (6, 2), (6, 3)):
        E = edges(n); N = len(E); eid = {e: i for i, e in enumerate(E)}
        tri = [tuple(sorted((eid[(a, b)], eid[(a, c)], eid[(b, c)]))) for a, b, c in itertools.combinations(range(n), 3)]
        cubics = [('triangles', tri)]
        for d in (0.03, 0.1):
            cubics.append(('random %.2f' % d, [m for m in itertools.combinations(range(N), 3) if rng.random() < d]))
        sub = [eid[e] for e in itertools.combinations(range(4), 2)]
        cubics.append(('on 4 vertices', [m for m in itertools.combinations(sub, 3) if rng.random() < 0.5]))
        Ks = list(itertools.combinations(range(n), k))
        for name, mons in cubics:
            if not mons: continue
            T = tform_from(mons, N); full = list(range(N))
            b0 = bias_U(T, N, full); ark = -math.log2(b0)
            if n == 5 and k == 2:
                if abs(b0 - bias_pairs(T, N, full)) > 1e-12: badA += 1
            EK = 0.0; EK1 = 0.0; bound1 = 0.0
            for K in Ks:
                EKs = set(eid[e] for e in itertools.combinations(K, 2))
                U = [i for i in full if i not in EKs]
                EK += bias_U(T, N, U) / len(Ks)
            xs = range(1 << N) if N <= 10 else [rng.randrange(1 << N) for _ in range(0)]
            if N <= 10:
                for x in xs:
                    r, idx = rank_and_basis(rows_of(T, N, x, full))
                    Rx = [full[i] for i in idx]
                    m = 0.0
                    for K in Ks:
                        EKs = set(eid[e] for e in itertools.combinations(K, 2))
                        m += 2.0 ** sum(1 for e in Rx if e in EKs) / len(Ks)
                    bound1 += 2.0 ** (-r) * m / (1 << N)
                for K in Ks:
                    EKs = set(eid[e] for e in itertools.combinations(K, 2))
                    U = [i for i in full if i not in EKs]
                    tot = 0.0
                    for x in range(1 << N):
                        tot += 2.0 ** (-rank_and_basis(rows_of(T, N, x, U, full))[0])
                    EK1 += tot / (1 << N) / len(Ks)
                if EK1 > bound1 + 1e-12: badB += 1
            loss = ark - (-math.log2(EK))
            out.append((n, k, name, round(ark, 3), round(loss, 3), 3 * k * (k - 1) // 2))
    for r in out: print('n', r[0], 'k', r[1], r[2], 'ark', r[3], 'loss', r[4], 'worst-case loss', r[5])
    print('(a) bias identity failures', badA, '(b) one-mode removal bound failures', badB)

if __name__ == '__main__':
    _main()
