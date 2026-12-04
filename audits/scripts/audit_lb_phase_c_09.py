"""Second AI audit, item 24c-8 (file C_09: LB29, LB30, LB31).
Written from the text of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md, without
reading experiments/exterior-lb/phase_c9_*.py.
  python3 audit_lb_phase_c_09.py            parts A, B, D (about a minute)
  python3 audit_lb_phase_c_09.py orbits     part C: completeness of the block
                                            family for pairs of alternating
                                            forms in dimensions 4 and 5
Quadrics on F_2^n are alternating matrices, stored as n row bitmasks."""
import sys, itertools
from collections import Counter

def companion(coeffs):                 # monic x^m + c_{m-1}x^{m-1}+...+c_0, coeffs = [c_0..c_{m-1}]
    m = len(coeffs); C = [[0]*m for _ in range(m)]
    for i in range(1, m): C[i][i-1] = 1
    for i in range(m): C[i][m-1] = coeffs[i]
    return C
def hyper(A):                          # alternating matrix [[0,A],[A^T,0]] for a p x q matrix A
    p, q = len(A), len(A[0]) if A else 0
    n = p + q; M = [[0]*n for _ in range(n)]
    for i in range(p):
        for j in range(q):
            M[i][p+j] = M[p+j][i] = A[i][j]
    return M
def blocks(maxsize):
    out = []
    k = 0
    while 2*k+1 <= maxsize:            # singular block K_k: k x (k+1) matrices [I 0], [0 I]
        if k == 0: out.append((1, 'K0', [[0]], [[0]]))
        else:
            A = [[1 if j == i else 0 for j in range(k+1)] for i in range(k)]
            B = [[1 if j == i+1 else 0 for j in range(k+1)] for i in range(k)]
            out.append((2*k+1, 'K%d' % k, hyper(A), hyper(B)))
        k += 1
    m = 1
    while 2*m <= maxsize:
        I = [[int(i == j) for j in range(m)] for i in range(m)]
        for c in range(1 << m):        # superset: every monic polynomial of degree m
            out.append((2*m, 'R%d:%d' % (m, c), hyper(I), hyper(companion([c >> i & 1 for i in range(m)]))))
        out.append((2*m, 'Rinf%d' % m, hyper(companion([0]*m)), hyper(I)))
        m += 1
    return out
def multisets(bl, total, start=0):
    if total == 0: yield []; return
    for i in range(start, len(bl)):
        if bl[i][0] <= total:
            for rest in multisets(bl, total - bl[i][0], i):
                yield [bl[i]] + rest
def assemble(ms, n):
    F = [0]*n; D = [0]*n; off = 0
    for size, name, Fb, Db in ms:
        for i in range(size):
            for j in range(size):
                if Fb[i][j]: F[off+i] |= 1 << (off+j)
                if Db[i][j]: D[off+i] |= 1 << (off+j)
        off += size
    return tuple(F), tuple(D)
def rank(rows):
    rows = list(rows); rk = 0
    for i in range(len(rows)):
        r = rows[i]
        if r:
            rk += 1; low = r & -r
            for j in range(i+1, len(rows)):
                if rows[j] & low: rows[j] ^= r
    return rk
def xr(A, B): return tuple(a ^ b for a, b in zip(A, B))
def pencils(n):
    for ms in multisets(blocks(n), n):
        F, D = assemble(ms, n)
        if any(F) and any(D) and F != D:
            yield '+'.join(b[1] for b in ms), F, D

def part_AB():
    n = 9
    pairs = [(i, j) for i in range(n) for j in range(i+1, n)]
    pidx = {p: k for k, p in enumerate(pairs)}
    quart = {}
    for q in itertools.combinations(range(n), 4): quart[sum(1 << i for i in q)] = len(quart)
    def qvec(M): return sum(1 << pidx[(i, j)] for (i, j) in pairs if M[i] >> j & 1)
    def rows_of(v):
        R = [0]*n
        for k, (i, j) in enumerate(pairs):
            if v >> k & 1: R[i] |= 1 << j; R[j] |= 1 << i
        return R
    pm = [(1 << i) | (1 << j) for (i, j) in pairs]
    def times(v, k):                   # quadric v times pair k, as a 126-bit vector
        r = 0
        for l in range(36):
            if v >> l & 1 and not pm[l] & pm[k]: r ^= 1 << quart[pm[l] | pm[k]]
        return r
    rcache = {}
    def qrank(v):
        r = rcache.get(v)
        if r is None: r = rcache[v] = rank(rows_of(v))
        return r
    cnt = Counter(); spectra = Counter(); syz = Counter(); nrep = 0; worst = []
    for name, F, D in pencils(n):
        cnt['pencils'] += 1
        f, d = qvec(F), qvec(D)
        pr = tuple(sorted((qrank(f), qrank(d), qrank(f ^ d))))
        cols = [(times(f, k), 1 << k) for k in range(36)] + [(times(d, k), 1 << (36 + k)) for k in range(36)]
        piv = {}; ker = []
        for vec, tag in cols:          # elimination with tags: kernel of (G,E) -> FG+DE
            while vec:
                h = vec.bit_length() - 1
                if h in piv: vec ^= piv[h][0]; tag ^= piv[h][1]
                else: piv[h] = (vec, tag); break
            if not vec: ker.append(tag)
        syz[(pr, len(ker))] += 1
        if pr[0] < 4: continue
        cnt['pencils min>=4'] += 1
        triv = [f, d << 36, d | (f << 36)]
        for t in triv: assert t in span_set(ker) if len(ker) <= 12 else True
        basis = []; red = {}
        def reduce(v):
            while v:
                h = v.bit_length() - 1
                if h in red: v ^= red[h]
                else: return v
            return 0
        for t in triv:
            v = reduce(t); assert v; red[v.bit_length() - 1] = v
        for kv in ker:
            v = reduce(kv)
            if v: red[v.bit_length() - 1] = v; basis.append(kv)
        assert len(basis) == len(ker) - 3
        if len(basis) > 20:
            cnt['left to the analytic argument'] += 1; worst.append((name, pr, len(basis), rank(list(F) + list(D)))); continue
        cnt['enumerated pencils'] += 1
        had = False
        Fr, Dr = rows_of(f), rows_of(d)
        cur = 0
        for g in range(1 << len(basis)):
            if g:
                b = (g & -g).bit_length() - 1; cur ^= basis[b]      # Gray-code style walk
            # cur runs over all elements: g -> XOR of basis[lowest set bit] visits every subset exactly once
            G = cur & ((1 << 36) - 1); E = cur >> 36
            if rank([f, d, G, E]) < 4: continue
            had = True; nrep += 1
            gens = (f, d, G, E); rks = []
            for c in range(1, 16):
                v = 0
                for i in range(4):
                    if c >> i & 1: v ^= gens[i]
                rks.append(qrank(v))
            sup = rank(Fr + Dr + rows_of(G) + rows_of(E))
            spectra[(min(rks), max(rks), sup)] += 1
            if min(rks) >= 4 and sup == 8: cnt['min>=4, support 8: rank multiset 4^3 8^12'] += (sorted(rks) == [4]*3 + [8]*12)
            assert min(rks) <= 4 and sup <= 8, (name, rks, sup)
        if had: cnt['pencils admitting an independent relation'] += 1
    print('A/B: syzygy histogram ((ranks of F, D, F+D), dim of solution space): count')
    print('    ', sorted(syz.items()))
    print('A/B:', dict(cnt), 'independent quadruple representatives', nrep)
    print('A/B: (min rank, max rank, support) spectra', sorted(spectra.items()))
    print('A/B: pencils not enumerated (name, ranks, quotient dim, joint support of F, D):', worst)
def span_set(vs):
    s = {0}
    for v in vs: s |= {x ^ v for x in s}
    return s

def part_D():
    def mul(A, B):
        r = set()
        for a in A:
            for b in B:
                if not a & b: r ^= {a | b}
        return r
    def contract(lam, T):
        r = set()
        for m in T:
            for i in range(9):
                if m >> i & 1 and lam >> i & 1: r ^= {m ^ (1 << i)}
        return r
    T = [set((1 << b) | (1 << (3 + (a + b) % 3)) | (1 << (6 + (a + 2*b) % 3)) for b in range(3)) for a in range(3)]
    zeros = 0; hist = Counter(); allowed = 0
    for lam in range(1, 512):
        B = [contract(lam, t) for t in T]
        P = mul(mul(B[0], B[1]), B[2])
        Lbasis = []                    # basis of ker lam
        i0 = (lam & -lam).bit_length() - 1
        for i in range(9):
            if i == i0: continue
            Lbasis.append((1 << i) | ((1 << i0) if lam >> i & 1 else 0))
        idx = {}
        rows = []
        for c in Lbasis:
            cp = mul({1 << i for i in range(9) if c >> i & 1}, P)
            rows.append(sum(1 << idx.setdefault(m, len(idx)) for m in cp))
        dim = 8 - rank(rows); hist[dim] += 1
        if not P: zeros += 1; allowed += 2**dim
        else: allowed += 2**dim - 1
    print('D: zero triple products', zeros, 'annihilator dimensions', sorted(hist.items()), 'allowed (lambda, c) at b = 0:', allowed)
    quartics = [sum(1 << i for i in q) for q in itertools.combinations(range(9), 4)]
    rows = []
    for q in quartics:
        v = 0
        for a in range(3):
            for m in mul({q}, T[a]):
                v ^= 1 << (a*512 + m)
        rows.append(v)
    r = rank(rows); print('D: joint map P -> (P T_0, P T_1, P T_2) on Lambda^4: rank', r, 'kernel', 126 - r)

def part_C():
    for n in (4, 5):
        pairs = [(i, j) for i in range(n) for j in range(i+1, n)]; N = len(pairs)
        def qv(M): return sum(1 << k for k, (i, j) in enumerate(pairs) if M[i] >> j & 1)
        gens = []
        for a in range(n):
            for b in range(n):
                if a == b: continue    # substitution e_a -> e_a + e_b on quadrics
                tab = []
                for v in range(1 << N):
                    r = 0
                    for k, (i, j) in enumerate(pairs):
                        if v >> k & 1:
                            r ^= 1 << k
                            x, y = (b, j) if i == a else ((i, b) if j == a else (None, None))
                            if x is not None and x != y: r ^= 1 << pairs.index((min(x, y), max(x, y)))
                    tab.append(r)
                gens.append(tab)
        seen = bytearray(1 << (2*N)); reps = 0; covered = 0; norb = 0
        allp = [(0,)*n]
        for ms in multisets(blocks(n), n):          # here ALL pairs, including dependent ones
            F, D = assemble(ms, n); s = (qv(F) << N) | qv(D); reps += 1
            if seen[s]: continue
            norb += 1; seen[s] = 1; stack = [s]; covered += 1
            while stack:
                s = stack.pop(); f, d = s >> N, s & ((1 << N) - 1)
                for tab in gens:
                    t = (tab[f] << N) | tab[d]
                    if not seen[t]: seen[t] = 1; covered += 1; stack.append(t)
        print('C: n = %d: %d block representatives fall into %d congruence orbits covering %d of %d ordered pairs of alternating forms'
              % (n, reps, norb, covered, 1 << (2*N)))
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'orbits': part_C()
    else: part_D(); part_AB()
