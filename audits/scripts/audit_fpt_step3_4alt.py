# Second AI audit, checklist items 4 and 5:
#   proofs/FPT_STEP3_GAUGE.md  (Lemmas G1, G2, G3, Theorem G4)
#   proofs/FPT_STEP4_ALTERNATIVE.md  (A1 to A7)
# Python 3 standard library only.  Run: python3 audits/scripts/audit_fpt_step3_4alt.py
# Exterior algebra over F2 = squarefree commutative algebra; an element is a
# frozenset/set of bitmask monomials.
import random, itertools, math, sys

def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0:
                R ^= {a | b}
    return R

def contr(P, l):                      # iota_l P, l a covector bitmask
    R = set()
    for m in P:
        x = m & l
        while x:
            b = x & -x
            R ^= {m ^ b}
            x ^= b
    return R

def vec(mask):                        # vector bitmask -> element of degree 1
    return {1 << i for i in range(mask.bit_length()) if mask >> i & 1}

def rank_rows(rows):
    rows = list(rows); r = 0
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v; r += 1
                break
    return r

def support_rows(C, n):               # rows iota_{e_i^*} C as vector bitmasks
    out = []
    for i in range(n):
        c = contr(C, 1 << i)
        v = 0
        for m in c:
            v |= m
        # c is a set of single-bit monomials
        assert all(m & (m - 1) == 0 for m in c)
        out.append(v)
    return out

def rank2(C, n):
    return rank_rows(support_rows(C, n))

def span_basis(rows):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return list(piv.values())

def apply_lin(gimg, C):               # Lambda^2 g (C), gimg[i] = g(e_i) as bitmask
    R = set()
    for m in C:
        i = (m & -m).bit_length() - 1
        j = m.bit_length() - 1
        R ^= mul(vec(gimg[i]), vec(gimg[j]))
    return R

def par(x):
    return bin(x).count('1') & 1

def quart(F, M):
    Q = set()
    m = len(F)
    for j in range(m):
        for k in range(j + 1, m):
            if M[j][k]:
                Q ^= mul(F[j], F[k])
    return Q

def Jmap(F, E, M, l):
    m = len(F)
    a = [contr(E[j], l[j]) for j in range(m)]
    J = set()
    for i in range(m):
        for j in range(m):
            if M[i][j]:
                J ^= mul(F[i], a[j])
    return J

def elt_to_int(P, index):
    v = 0
    for m in P:
        v |= 1 << index[m]
    return v

def kernel(cols):                     # cols: list of ints (images); returns kernel vectors as index masks
    piv = {}
    ker = []
    for idx, v in enumerate(cols):
        comb = 1 << idx
        while v:
            h = v.bit_length() - 1
            if h in piv:
                pv, pc = piv[h]
                v ^= pv; comb ^= pc
            else:
                piv[h] = (v, comb)
                break
        if v == 0:
            ker.append(comb)
    return ker

# ---------------------------------------------------------------- step 3
def test_G1_G2(rnd, trials=400, n=7):
    q2 = [(1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n)]
    strict = 0
    for _ in range(trials):
        C = set(rnd.sample(q2, rnd.randint(1, 8)))
        y = rnd.randrange(1, 1 << n); l = rnd.randrange(1 << n)
        gimg = [(1 << i) ^ (y if l >> i & 1 else 0) for i in range(n)]
        lhs = apply_lin(gimg, C)
        rhs = C ^ mul(vec(y), contr(C, l))
        assert lhs == rhs, 'G1 fails'
        # G2 for an arbitrary linear map
        gimg2 = [rnd.randrange(1 << n) for _ in range(n)]
        D = apply_lin(gimg2, C)
        assert rank2(D, n) <= rank2(C, n), 'G2 fails'
        # strict part: g kills a nonzero vector of S(C)
        S = span_basis(support_rows(C, n))
        s = 0
        while s == 0:
            for b in S:
                if rnd.randint(0, 1):
                    s ^= b
        # choose l with l(s) = 1, then g = id + s (x) l kills s
        l2 = rnd.randrange(1 << n)
        if par(l2 & s) == 0:
            l2 ^= s & -s
        gimg3 = [(1 << i) ^ (s if l2 >> i & 1 else 0) for i in range(n)]
        D3 = apply_lin(gimg3, C)
        assert rank2(D3, n) < rank2(C, n), 'G2 strict fails'
        strict += 1
    print('G1, G2: %d random cases OK (n = %d), strict drop in all %d' % (trials, n, strict))

def test_G3_descent(rnd, trials=60, n=7, m=3):
    # Random (not minimal) solutions; while J has a kernel element not vanishing on
    # supports, perform the move of the proof of G4 and check all its claims.
    q2 = [(1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n)]
    q3 = [a | b | c for a, b, c in itertools.combinations([1 << i for i in range(n)], 3)]
    idx3 = {mm: i for i, mm in enumerate(q3)}
    moves = 0; inj_at_start = 0
    for _ in range(trials):
        G = [set(rnd.sample(q2, rnd.randint(1, 6))) for _ in range(m)]
        E = [set(rnd.sample(q2, rnd.randint(1, 4))) for _ in range(m)]
        M = [[0] * m for _ in range(m)]
        for j in range(m):
            for k in range(j + 1, m):
                M[j][k] = M[k][j] = rnd.randint(0, 1)
        Q = quart([G[j] ^ E[j] for j in range(m)], M)
        first = True
        while True:
            F = [G[j] ^ E[j] for j in range(m)]
            assert quart(F, M) == Q
            # J on (V^*)^m, basis (slot j, e_i^*)
            cols = []
            for j in range(m):
                for i in range(n):
                    l = [0] * m; l[j] = 1 << i
                    cols.append(elt_to_int(Jmap(F, E, M, l), idx3))
            ker = kernel(cols)
            tot = sum(rank2(E[j], n) for j in range(m))
            # injective on (+) S_j^*  iff  rank J = total error rank
            rkJ = m * n - len(ker)
            assert rkJ <= tot
            bad = None
            for kv in ker:
                l = [(kv >> (j * n)) & ((1 << n) - 1) for j in range(m)]
                for a in range(m):
                    if contr(E[a], l[a]):        # l_a does not vanish on S_a
                        bad = (l, a); break
                if bad:
                    break
            assert (bad is None) == (rkJ == tot), 'kernel criterion mismatch'
            if bad is None:
                if first:
                    inj_at_start += 1
                break
            first = False
            l, a = bad
            assert not Jmap(F, E, M, l)
            S = span_basis(support_rows(E[a], n))
            y = None
            for cmb in range(1, 1 << len(S)):
                s = 0
                for t, b in enumerate(S):
                    if cmb >> t & 1:
                        s ^= b
                if par(s & l[a]):
                    y = s; break
            assert y is not None, 'no y in S_a with l_a(y) = 1'
            E2 = [E[j] ^ mul(vec(y), contr(E[j], l[j])) for j in range(m)]
            F2 = [G[j] ^ E2[j] for j in range(m)]
            assert quart(F2, M) == Q, 'G3 fails'
            for j in range(m):
                assert rank2(E2[j], n) <= rank2(E[j], n), 'rank increased'
            assert rank2(E2[a], n) < rank2(E[a], n), 'no strict drop'
            E = E2; moves += 1
    print('G3/G4 mechanism: %d instances (n = %d, m = %d), %d descent moves, all claims hold; '
          'J injective at start in %d' % (trials, n, m, moves, inj_at_start))

def test_G4_bruteforce(rnd, n, m, rho, instances):
    # Enumerate ALL legal solutions of a small residual problem, take those of
    # minimal total error rank, check injectivity of J (rank J = total rank).
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    q2 = [(1 << i) | (1 << j) for i, j in pairs]
    np_ = len(q2)
    quads = [a | b | c | d for a, b, c, d in itertools.combinations([1 << i for i in range(n)], 4)]
    idx4 = {mm: i for i, mm in enumerate(quads)}
    q3 = [a | b | c for a, b, c in itertools.combinations([1 << i for i in range(n)], 3)]
    idx3 = {mm: i for i, mm in enumerate(q3)}
    # product table of basis pairs -> quartic bit
    pt = [[(1 << idx4[q2[a] | q2[b]]) if q2[a] & q2[b] == 0 else 0 for b in range(np_)] for a in range(np_)]
    N = 1 << np_
    def to_set(c):
        return {q2[i] for i in range(np_) if c >> i & 1}
    rk = [rank2(to_set(c), n) for c in range(N)]
    def prodtab(c):                    # table x -> c*x for all x
        img = [0] * np_
        for b in range(np_):
            v = 0
            for a in range(np_):
                if c >> a & 1:
                    v ^= pt[a][b]
            img[b] = v
        tab = [0] * N
        for x in range(1, N):
            lb = (x & -x).bit_length() - 1
            tab[x] = tab[x & (x - 1)] ^ img[lb]
        return tab
    PT = [prodtab(c) for c in range(N)]
    legal = [c for c in range(N) if rk[c] <= rho]
    checked = 0; minimizers = 0; noninj_nonmin = 0; nonmin = 0; unsolv = 0
    for _ in range(instances):
        G = [rnd.randrange(N) for _ in range(m)]
        M = [[0] * m for _ in range(m)]
        while not any(any(r) for r in M):
            for j in range(m):
                for k in range(j + 1, m):
                    M[j][k] = M[k][j] = rnd.randint(0, 1)
        if rnd.random() < 0.7:         # planted
            Et = [rnd.choice(legal) for _ in range(m)]
            Q = 0
            for j in range(m):
                for k in range(j + 1, m):
                    if M[j][k]:
                        Q ^= PT[G[j] ^ Et[j]][G[k] ^ Et[k]]
        else:
            Q = rnd.randrange(1 << len(quads))
        sols = []
        for Es in itertools.product(legal, repeat=m):
            v = 0
            for j in range(m):
                Fj = PT[G[j] ^ Es[j]]
                for k in range(j + 1, m):
                    if M[j][k]:
                        v ^= Fj[G[k] ^ Es[k]]
            if v == Q:
                sols.append(Es)
        if not sols:
            unsolv += 1
            continue
        best = min(sum(rk[e] for e in Es) for Es in sols)
        def Jrank(Es):
            E = [to_set(e) for e in Es]
            F = [to_set(G[j] ^ Es[j]) for j in range(m)]
            cols = []
            for j in range(m):
                for i in range(n):
                    l = [0] * m; l[j] = 1 << i
                    cols.append(elt_to_int(Jmap(F, E, M, l), idx3))
            return rank_rows(cols)
        for Es in sols:
            tot = sum(rk[e] for e in Es)
            if tot == best:
                assert Jrank(Es) == tot, ('G4 FAILS', n, m, rho, G, M, Q, Es)
                minimizers += 1
        # how sharp: among a sample of non-minimal solutions, how often is J not injective
        for Es in rnd.sample(sols, min(40, len(sols))):
            tot = sum(rk[e] for e in Es)
            if tot > best:
                nonmin += 1
                if Jrank(Es) < tot:
                    noninj_nonmin += 1
        checked += 1
    print('G4 brute force n=%d m=%d rho=%d: %d solvable instances (%d unsolvable skipped), '
          '%d minimizers all with J injective; sampled non-minimal solutions: %d, J non-injective in %d'
          % (n, m, rho, checked, unsolv, minimizers, nonmin, noninj_nonmin))

# ---------------------------------------------------------------- step 4 alternative
class GF:
    def __init__(self, h, poly):
        self.h = h; self.poly = poly; self.q = 1 << h
    def mul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1; a <<= 1
            if a >> self.h & 1:
                a ^= self.poly
        return r
    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul(r, a)
        return r
    def det3(self, r0, r1, r2):       # characteristic 2: determinant = permanent
        m = self.mul; d = 0
        for p in itertools.permutations(range(3)):
            d ^= m(m(r0[p[0]], r1[p[1]]), r2[p[2]])
        return d

def pi_images(K, a, n):               # pi_a(e_c) as a 3h-bit mask: coordinate r occupies bits [r*h, (r+1)*h)
    return [K.pw(a[0], c) | (K.pw(a[1], c) << K.h) | (K.pw(a[2], c) << (2 * K.h)) for c in range(n)]

def lam3(img, T):                     # Lambda^3 pi (T) in Lambda^3 F2^{3h}
    R = set()
    for mm in T:
        ids = [i for i in range(mm.bit_length()) if mm >> i & 1]
        R ^= mul(mul(vec(img[ids[0]]), vec(img[ids[1]])), vec(img[ids[2]]))
    return R

def theta(K, X):                      # Lambda^3_{F2}(K^3) -> Lambda^3_K(K^3) = K
    h = K.h; d = 0
    for mm in X:
        ids = [i for i in range(mm.bit_length()) if mm >> i & 1]
        rows = []
        for p in ids:
            r = [0, 0, 0]; r[p // h] = 1 << (p % h)
            rows.append(r)
        d ^= K.det3(*rows)
    return d

def P_T(K, T, a):
    d = 0
    for mm in T:
        i, j, k = [c for c in range(mm.bit_length()) if mm >> c & 1]
        d ^= K.det3(*[[K.pw(a[r], c) for c in (i, j, k)] for r in range(3)])
    return d

def test_theta(rnd):
    cnt = 0
    for (h, poly, n) in [(3, 0b1011, 6), (4, 0b10011, 7)]:
        K = GF(h, poly)
        q3 = [x | y | z for x, y, z in itertools.combinations([1 << i for i in range(n)], 3)]
        for _ in range(150):
            a = [rnd.randrange(K.q) for _ in range(3)]
            T = set(rnd.sample(q3, rnd.randint(1, 8)))
            img = pi_images(K, a, n)
            assert theta(K, lam3(img, T)) == P_T(K, T, a), 'A3 identity fails'
            cnt += 1
    print('A3: theta(Lambda^3 pi_a (T)) = P_T(a) in %d of %d random cases (F_8 n=6, F_16 n=7)' % (cnt, cnt))

def test_exhaustive(h, poly, n):
    # For EVERY a in K^3: kernel of Lambda^3 pi_a on Lambda^3 F2^n; check that
    # every kernel element T has P_T(a) = 0 (contrapositive of A3), and count,
    # for every nonzero T, the number of bad a; compare with 3(n-1)|K|^2.
    K = GF(h, poly)
    q3 = [x | y | z for x, y, z in itertools.combinations([1 << i for i in range(n)], 3)]
    d3 = len(q3)
    tgt = [x | y | z for x, y, z in itertools.combinations([1 << i for i in range(3 * h)], 3)]
    tidx = {mm: i for i, mm in enumerate(tgt)}
    badcount = [0] * (1 << d3)
    badv = [0] * (1 << n)
    viol = 0; gooda = 0
    for a in itertools.product(range(K.q), repeat=3):
        img = pi_images(K, a, n)
        # A1 counts
        kerv = kernel(img)
        for cmb in range(1, 1 << len(kerv)):
            v = 0
            for t, b in enumerate(kerv):
                if cmb >> t & 1:
                    v ^= b
            badv[v] += 1
        cols = [elt_to_int(lam3(img, {mm}), tidx) for mm in q3]
        ker = kernel(cols)
        if not ker and not kerv:
            gooda += 1
        for cmb in range(1, 1 << len(ker)):
            v = 0
            for t, b in enumerate(ker):
                if cmb >> t & 1:
                    v ^= b
            badcount[v] += 1
            if len(ker) <= 6 or cmb < 64:
                T = {q3[i] for i in range(d3) if v >> i & 1}
                if P_T(K, T, a) != 0:
                    viol += 1
    assert viol == 0, 'kernel element with P_T(a) != 0'
    mx3 = max(badcount[1:]); mx1 = max(badv[1:])
    b3 = 3 * (n - 1) * K.q ** 2; b1 = (n - 1) * K.q ** 2
    assert mx3 <= b3 and mx1 <= b1
    print('exhaustive F_%d, n=%d: all %d a; max #bad a over nonzero T in Lambda^3: %d (bound 3(n-1)|K|^2 = %d, |K|^3 = %d); '
          'max #a with pi_a(v)=0: %d (bound %d); a injective on everything: %d'
          % (K.q, n, K.q ** 3, mx3, b3, K.q ** 3, mx1, b1, gooda))

def test_recursion():
    worst = 0
    for D in list(range(0, 60)) + [100, 1000, 4800, 10 ** 5]:
        for n in [1, 2, 5, 100, 255, 256, 257, 10 ** 3, 10 ** 4, 10 ** 6, 10 ** 9, 2 ** 64, 2 ** 200, 2 ** 3000] + \
                 [256 * (D + 1) + e for e in (-1, 0, 1, 2)]:
            if n < 1:
                continue
            seq = [n]
            while seq[-1] > 256 * (D + 1):
                nj = seq[-1]
                x = 12 * max(1, nj) * 2 ** D
                hh = (x - 1).bit_length()          # ceil(log2 x), exact
                nxt = 3 * hh
                assert nxt <= 3 * D + 3 * math.log2(nj) + 14 + 1e-9
                assert 2 * nxt <= nj, ('no halving', D, nj, nxt)
                seq.append(nxt)
            assert seq[-1] <= 256 * (D + 1)
            if len(seq) > 1:
                assert sum(seq[1:]) <= 2 * seq[1]
            worst = max(worst, len(seq) - 1)
    # the elementary inequality of A5
    for x in range(256, 200000):
        assert 3 * math.log2(x) + 14 <= x / 4
    # field size bound of A4
    for D in range(0, 12):
        for n in range(1, 200):
            x = 12 * n * 2 ** D
            hh = (x - 1).bit_length()
            assert 2 ** hh >= x and 2 ** hh < 2 * x
            assert 4 * n * 2 ** D * 3 <= 2 ** hh
    print('A4/A5/A7 arithmetic: recursion halves, sum n_{j+1} <= 2 n_1, final <= 256(D+1); max rounds seen %d' % worst)

if __name__ == '__main__':
    rnd = random.Random(20261130)
    test_G1_G2(rnd)
    test_G3_descent(rnd)
    test_G4_bruteforce(rnd, n=4, m=2, rho=4, instances=40)
    test_G4_bruteforce(rnd, n=4, m=2, rho=2, instances=40)
    test_G4_bruteforce(rnd, n=4, m=3, rho=2, instances=12)
    test_G4_bruteforce(rnd, n=5, m=2, rho=2, instances=6)
    test_G4_bruteforce(rnd, n=5, m=2, rho=4, instances=4)
    test_theta(rnd)
    test_exhaustive(3, 0b1011, 5)
    test_exhaustive(4, 0b10011, 5)
    test_recursion()
    print('ALL CHECKS PASSED')
