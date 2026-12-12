#!/usr/bin/env python3
"""Second AI audit, run 174: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 699 to 703 (Lemma K', R150, R151, F069 claim).
t1: R150 on random restrictions-in-image-form (random matrices M_p with a valid A): equivalences (a) to (d) by brute force.
t2: the counterexample to the last clause of R151 / first sentence of round 703, checked on the tensor T_Z itself.
t3: criterion for the single-entry hard case (zero column p reachable with (G B, H C) iff e_p in
    span(m_jj, m_kk, kappa) - span(m_jj, m_kk)) against brute force over GL_r x GL_r.
Usage: python3 -u audit_slice_strength_fq_r699_703.py t1|t2|t3"""
import itertools, random, sys
def rref(rows, n, p):
    M = [[x % p for x in r] for r in rows]; piv = []; rk = 0
    for c in range(n):
        pv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if pv is None: continue
        M[rk], M[pv] = M[pv], M[rk]; iv = pow(M[rk][c], p - 2, p); M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]: f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        piv.append(c); rk += 1
    return M[:rk], piv
def rank(rows, n, p): return len(rref(rows, n, p)[1]) if rows else 0
def in_span(v, rows, n, p): return rank(rows + [v], n, p) == rank(rows, n, p)
def solve_all(Ms, target, p):
    """all x in F^d with sum_p x_p M_p = target (flattened matrices); returns (particular or None, kernel basis)"""
    d = len(Ms); m = len(target)
    aug = [[Ms[q][e] for q in range(d)] + [target[e]] for e in range(m)]
    R_, piv = rref(aug, d + 1, p)
    if d in piv: return None, None
    x = [0] * d
    for r, pc in enumerate(piv): x[pc] = R_[r][d]
    ker = []
    for c in range(d):
        if c in piv: continue
        v = [0] * d; v[c] = 1
        for r, pc in enumerate(piv): v[pc] = (-R_[r][c]) % p
        ker.append(v)
    return x, ker
def E(r, i, j): return [int((a, b) == (i, j)) for a in range(r) for b in range(r)]
def GL(r, p):
    out = []
    for e in itertools.product(range(p), repeat=r * r):
        M = [list(e[i * r:(i + 1) * r]) for i in range(r)]
        if rank(M, r, p) == r: out.append(M)
    return out
def conj(G, M, H, r, p):   # G M H^T, M flattened
    return [sum(G[a][j] * M[j * r + k] * H[b][k] for j in range(r) for k in range(r)) % p for a in range(r) for b in range(r)]

def t1(N=4000):
    print('T1 R150: (a) <=> (b) <=> (c) <=> (d), brute force over all valid A\'')
    for p in (2, 3):
        rng = random.Random(701 + p); n = 0; st = dict(tested=0, A_zero_col=0, a_true=0, mismatch=0, W_not_in_kerA=0, dimS_wrong=0)
        while st['tested'] < N // (p - 1):
            r = rng.choice((2, 3)); d = rng.randint(r + 1, r + 3)
            # random matrices whose span contains the diagonal space: start from random and keep if solvable
            Ms = [[rng.randrange(p) if rng.random() < 0.5 else 0 for _ in range(r * r)] for _ in range(d)]
            if rng.random() < 0.7:        # plant: diagonal + few off-diagonal patterns
                offs = [(j, k) for j in range(r) for k in range(r) if j != k]; L = rng.sample(offs, rng.randint(0, 2))
                Ms = [[(rng.randrange(p) if (e // r == e % r or (e // r, e % r) in L) and rng.random() < 0.6 else 0) for e in range(r * r)] for _ in range(d)]
            sols = [solve_all(Ms, E(r, i, i), p) for i in range(r)]
            if any(s[0] is None for s in sols): continue
            st['tested'] += 1
            A = [s[0] for s in sols]; ker = sols[0][1]
            m = {(j, k): [Ms[q][j * r + k] for q in range(d)] for j in range(r) for k in range(r)}
            Wb = [m[jk] for jk in m if jk[0] != jk[1]]; Sb = list(m.values())
            dot = lambda u, v: sum(a * b for a, b in zip(u, v)) % p
            if any(dot(A[i], w) for i in range(r) for w in Wb): st['W_not_in_kerA'] += 1
            dimW, dimS = rank(Wb, d, p), rank(Sb, d, p)
            if dimS != r + dimW: st['dimS_wrong'] += 1
            zero_col = any(all(A[i][q] == 0 for i in range(r)) for q in range(d)); st['A_zero_col'] += zero_col
            # (a) by brute force: all A' = A + (kernel combinations per row); column q can be zeroed iff every row can
            def row_can_zero(i, q):
                return any((A[i][q] + sum(c * kv[q] for c, kv in zip(co, ker))) % p == 0 for co in itertools.product(range(p), repeat=len(ker)))
            a = any(all(row_can_zero(i, q) for i in range(r)) for q in range(d)); st['a_true'] += a
            b = zero_col or dimS != d; c = zero_col or rank(Ms, r * r, p) < d; dd = zero_col or dimW != d - r
            if not (a == b == c == dd): st['mismatch'] += 1
        print('  p = %d: %s' % (p, st))

def t2():
    print('T2 counterexample to "a zero column needs (B, C) with a different row space" (R151, round 703), over F2')
    Z = [(0,0,0),(1,1,1),(2,2,1)]; p = 2
    A = [[1,1,1],[0,1,0]]; B = {0: (1,0), 1: (0,1), 2: (1,1)}; C = {0: (1,1), 1: (0,1)}
    def image(A, B, C):
        T = {}
        for (a, b, c) in Z:
            for i in range(2):
                for j in range(2):
                    for k in range(2):
                        v = A[i][a] * B[b][j] * C[c][k]
                        if v: T[(i, j, k)] = (T.get((i, j, k), 0) + v) % p
        return sorted(k for k, v in T.items() if v)
    print('  image of T_Z under (A, B, C):', image(A, B, C), '(unit tensor <2> = [(0,0,0),(1,1,1)])')
    Ms = [[B[b][j] * C[c][k] for j in range(2) for k in range(2)] for (a, b, c) in Z]
    print('  M_0, M_1, M_2 =', Ms, 'rank', rank(Ms, 4, p), '(independent: hard case of R150); A has no zero column; L = E_12, kappa = (1,0,1)')
    H = [[1,0],[1,1]]; C2 = {c: tuple(sum(H[a][k] * v[k] for k in range(2)) % p for a in range(2)) for c, v in C.items()}
    A2 = [[1,0,0],[0,1,0]]
    print('  H =', H, 'invertible; C\' = H C =', C2)
    print('  image of T_Z under (A\', B, H C) with A\' =', A2, ':', image(A2, B, C2), '-> zero column p = 2 with the same row spaces')
    print('  the c-dimension of Z is 2, so Q(T_Z) = 2 = r < d = 3: an optimal restriction, codimension one; Z is tight (labels a = 0, 1, 2; b = 0, 5, 4; c = 0, -6)')

def t3():
    print('T3 single-entry hard case L = E_jk: criterion vs brute force over (G, H) in GL_r x GL_r')
    for p, r, N in ((2, 2, 400), (3, 2, 150), (2, 3, 40)):
        rng = random.Random(703 + 10 * p + r); gl = GL(r, p); d = r + 1
        st = dict(hard_cases=0, columns=0, reachable=0, mismatch=0, cases_with_reachable=0)
        while st['hard_cases'] < N:
            j, k = rng.sample(range(r), 2)
            D = [[rng.randrange(p) for _ in range(r)] for _ in range(d)]; kap = [rng.randrange(p) for _ in range(d)]
            Ms = [[(D[q][a] if a == b else (kap[q] if (a, b) == (j, k) else 0)) for a in range(r) for b in range(r)] for q in range(d)]
            if rank(Ms, r * r, p) < d: continue
            sols = [solve_all(Ms, E(r, i, i), p)[0] for i in range(r)]
            if any(all(sols[i][q] == 0 for i in range(r)) for q in range(d)): continue
            st['hard_cases'] += 1
            mjj = [D[q][j] for q in range(d)]; mkk = [D[q][k] for q in range(d)]
            pred = set(q for q in range(d) if in_span([int(x == q) for x in range(d)], [mjj, mkk, kap], d, p)
                       and not in_span([int(x == q) for x in range(d)], [mjj, mkk], d, p))
            reach = set()
            for G in gl:
                for H in gl:
                    Ms2 = [conj(G, M, H, r, p) for M in Ms]
                    A2 = [solve_all(Ms2, E(r, i, i), p)[0] for i in range(r)]
                    if any(x is None for x in A2): continue
                    for q in range(d):
                        if all(A2[i][q] == 0 for i in range(r)): reach.add(q)
                if len(reach) == d: break
            st['columns'] += d; st['reachable'] += len(reach); st['mismatch'] += (reach != pred); st['cases_with_reachable'] += bool(reach)
        print('  p = %d, r = %d: %s' % (p, r, st))

if __name__ == '__main__':
    {'t1': t1, 't2': t2, 't3': t3}[sys.argv[1]]()
