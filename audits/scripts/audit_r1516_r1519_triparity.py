"""Second AI audit, run 118: Sections 380 to 383 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (rounds 1516 to 1519,
R559 TRIRANK / LOW-RANK-CUBIC, R560 KRON / TRI-PLANT, R561 BLOCK, R562 TRI-UNCOND). Independent code, standard
library only.   python3 audits/scripts/audit_r1516_r1519_triparity.py     (about 1 minute)

T1  the alternating matrix of D_h t is the cherry matrix (M_h)_(ab,ac) = h_bc (from the polynomial itself)
T2  380.1: g_K of triangle parity depends exactly on the edges meeting K
T3  380.2: LOW-RANK-CUBIC expansion of (-1)^P
T4  381.1: KRON principal submatrix; def = 0 iff the characteristic polynomials are coprime (sizes <= 4, exhaustive)
T5  382.1: BLOCK (a), (b), (c)
T6  383.2: VDC2 identity and inequality, exact, on random quadratic forms with mixed biases
T7  383.3: SUBSPACE, exact
T8  383.4: STAR on V' (rank M[R cap F, F] >= d - 1 for every centre) and the auditor's remark rank <= |R cap F| - 1
T9  383.1 to 383.3 on the real object: conditional bias of D_h t given x_J versus (1 - pi_0)^(rank M[R,F]/2), n = 6, 7
T10 constants of 380.1, 381.3, 383.5
"""
import itertools, math, random

rng = random.Random(1516)
P0 = math.exp(-2)
S = 2 * P0 * (1 - P0)
PS = P0 * P0 / (P0 * P0 + (1 - P0) ** 2)
PI0 = 2 * PS * (1 - PS)


def rank_bits(rows):
    rows = [r for r in rows if r]
    rk = 0
    while rows:
        piv = rows.pop()
        rk += 1
        low = piv & -piv
        rows = [r ^ piv if r & low else r for r in rows]
        rows = [r for r in rows if r]
    return rk


def par(x):
    return bin(x).count("1") & 1


def edges(n):
    E = list(itertools.combinations(range(n), 2))
    return E, {e: i for i, e in enumerate(E)}


def tri_list(n, idx):
    return [(1 << idx[(a, b)]) | (1 << idx[(a, c)]) | (1 << idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]


def tpar(x, tris):
    c = 0
    for m in tris:
        if x & m == m:
            c ^= 1
    return c


def cherry(n, idx, h, verts=None):
    """rows of M_h as bitmasks; if verts is given, only cherries inside verts (M_h[V'])."""
    V = list(range(n)) if verts is None else sorted(verts)
    M = [0] * len(idx)
    for a, b, c in itertools.combinations(V, 3):
        ab, ac, bc = idx[(a, b)], idx[(a, c)], idx[(b, c)]
        for e, f, g in ((ab, ac, bc), (ab, bc, ac), (ac, bc, ab)):
            if h >> g & 1:
                M[e] ^= 1 << f
                M[f] ^= 1 << e
    return M


def t1():
    bad = 0
    for n in (5, 6):
        E, idx = edges(n)
        tris = tri_list(n, idx)
        N = len(E)
        for _ in range(40):
            h = rng.getrandbits(N)
            M = cherry(n, idx, h)
            D = lambda x: tpar(x ^ h, tris) ^ tpar(x, tris)
            d0 = D(0)
            for _ in range(60):
                x, y = rng.getrandbits(N), rng.getrandbits(N)
                bil = D(x ^ y) ^ D(x) ^ D(y) ^ d0
                xMy = 0
                for i in range(N):
                    if x >> i & 1:
                        xMy ^= par(M[i] & y)
                bad += bil != xMy
    print("T1 cherry matrix = polar form of D_h t: %d mismatches in 4800 (h, x, y)" % bad)


def t2():
    out = []
    for n, k in ((6, 2), (6, 3), (7, 3)):
        E, idx = edges(n)
        tris = tri_list(n, idx)
        N = len(E)
        K = range(k)
        EK = sum(1 << idx[e] for e in itertools.combinations(K, 2))
        meet = set(i for i, (a, b) in enumerate(E) if a < k or b < k)
        dep = set()
        xs = range(1 << N) if N <= 15 else [rng.getrandbits(N) for _ in range(20000)]
        for x in xs:
            d = tpar(x | EK, tris) ^ tpar(x, tris)
            for i in range(N):
                if i in dep:
                    continue
                y = x ^ (1 << i)
                if d != tpar(y | EK, tris) ^ tpar(y, tris):
                    dep.add(i)
        out.append("n=%d k=%d: |dep|=%d, C(k,2)+k(n-k)=%d, dep == edges meeting K: %s" % (n, k, len(dep), k * (k - 1) // 2 + k * (n - k), dep == meet))
    print("T2 J_K for triangle parity: " + "; ".join(out))


def rand_quad(m, dens=0.5):
    """quadratic polynomial with linear part and constant: (list of pair masks, linear mask, const)."""
    pairs = [(1 << i) | (1 << j) for i in range(m) for j in range(i + 1, m) if rng.random() < dens]
    return pairs, rng.getrandbits(m), rng.getrandbits(1)


def ev_quad(q, x):
    pairs, lin, c = q
    v = c ^ par(lin & x)
    for pm in pairs:
        if x & pm == pm:
            v ^= 1
    return v


def t3():
    worst = 0.0
    for _ in range(30):
        m = 7
        R = rng.choice((1, 2, 3))
        Q0 = rand_quad(m)
        Qs = [rand_quad(m) for _ in range(R)]
        Ls = [(rng.getrandbits(m), rng.getrandbits(1)) for _ in range(R)]
        for x in range(1 << m):
            Lv = [par(l & x) ^ c for l, c in Ls]
            Pv = ev_quad(Q0, x)
            for i in range(R):
                Pv ^= Lv[i] & ev_quad(Qs[i], x)
            tot = 0
            for a in itertools.product((0, 1), repeat=R):
                qa = ev_quad(Q0, x)
                for i in range(R):
                    if a[i]:
                        qa ^= ev_quad(Qs[i], x)
                for b in itertools.product((0, 1), repeat=R):
                    e = qa
                    for i in range(R):
                        e ^= (a[i] & b[i]) ^ (b[i] & Lv[i])
                    tot += -1 if e else 1
            worst = max(worst, abs(tot / 2 ** R - (-1 if Pv else 1)))
    print("T3 LOW-RANK-CUBIC expansion: max deviation %.1e over 30 random P on 7 variables (R = 1, 2, 3)" % worst)


def adj_rows(vs, idx, h):
    """adjacency matrix of {h = 1} inside the vertex list vs, as list of rows (lists of 0/1)."""
    return [[0 if a == b else (h >> idx[(min(a, b), max(a, b))] & 1) for b in vs] for a in vs]


def kron_sum_rows(HA, HB):
    na, nb = len(HA), len(HB)
    rows = []
    for a in range(na):
        for b in range(nb):
            r = 0
            for a2 in range(na):
                for b2 in range(nb):
                    v = (HA[a][a2] if b == b2 else 0) ^ (HB[b][b2] if a == a2 else 0)
                    if v:
                        r |= 1 << (a2 * nb + b2)
            rows.append(r)
    return rows


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pmod(a, b):
    db = b.bit_length()
    while a.bit_length() >= db:
        a ^= b << (a.bit_length() - db)
    return a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def charpoly(H):
    """det(xI + H) over F2[x] by permutation expansion (polynomials as bitmasks)."""
    m = len(H)
    tot = 0
    for perm in itertools.permutations(range(m)):
        term = 1
        for i in range(m):
            e = (2 if perm[i] == i else 0) ^ H[i][perm[i]]
            if e == 0:
                term = 0
                break
            term = pmul(term, e)
        tot ^= term
    return tot


def sym_mats(m):
    pos = [(i, j) for i in range(m) for j in range(i + 1, m)]
    for bits in range(1 << len(pos)):
        H = [[0] * m for _ in range(m)]
        for t, (i, j) in enumerate(pos):
            if bits >> t & 1:
                H[i][j] = H[j][i] = 1
        yield H


def t4():
    # principal submatrix identity, random partitions
    bad = 0
    cases = 0
    for n in (7, 9, 11, 12):
        E, idx = edges(n)
        for _ in range(15):
            h = 0
            for i in range(len(E)):
                if rng.random() < rng.choice((S, 0.5)):
                    h |= 1 << i
            M = cherry(n, idx, h)
            vs = list(range(n))
            rng.shuffle(vs)
            na = rng.randint(2, n - 2)
            A, B = sorted(vs[:na]), sorted(vs[na:])
            bip = [idx[(min(a, b), max(a, b))] for a in A for b in B]
            sub = []
            for e in bip:
                r = 0
                for t, f in enumerate(bip):
                    if M[e] >> f & 1:
                        r |= 1 << t
                sub.append(r)
            ks = kron_sum_rows(adj_rows(A, idx, h), adj_rows(B, idx, h))
            cases += 1
            bad += sub != ks
            assert rank_bits(M) >= rank_bits(ks)
    # Sylvester: def = 0 iff gcd of characteristic polynomials is 1 (zero-diagonal symmetric, sizes <= 4, exhaustive)
    viol = 0
    tot = 0
    for ma, mb in ((2, 2), (2, 3), (3, 3), (2, 4), (3, 4), (4, 4)):
        A_ = [(H, charpoly(H)) for H in sym_mats(ma)]
        B_ = [(H, charpoly(H)) for H in sym_mats(mb)]
        for HA, ca in A_:
            for HB, cb in B_:
                d = ma * mb - rank_bits(kron_sum_rows(HA, HB))
                tot += 1
                viol += (d == 0) != (pgcd(ca, cb) == 1)
    print("T4 KRON: principal submatrix = Kronecker sum in %d/%d random (n, h, A, B); 'def = 0 iff coprime characteristic polynomials': %d violations in %d pairs" % (cases - bad, cases, viol, tot))


def rand_sym(m, dens):
    H = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < dens:
                H[i][j] = H[j][i] = 1
    return H


def mat_rows(H):
    return [sum(v << j for j, v in enumerate(r)) for r in H]


def t5():
    bad = 0
    for _ in range(60):
        mb = rng.randint(2, 9)
        HB = rand_sym(mb, rng.choice((S, 0.5)))
        na = rng.randint(1, 4)
        # (a)
        Z = [[0] * na for _ in range(na)]
        bad += rank_bits(kron_sum_rows(Z, HB)) != na * rank_bits(mat_rows(HB))
        # (b) one matching edge
        J2 = [[0, 1], [1, 0]]
        HBI = [[HB[i][j] ^ (i == j) for j in range(mb)] for i in range(mb)]
        sq = [[sum(HBI[i][t] & HBI[t][j] for t in range(mb)) & 1 for j in range(mb)] for i in range(mb)]
        bad += rank_bits(kron_sum_rows(J2, HB)) != 2 * mb - (mb - rank_bits(mat_rows(sq)))
    # (c) on the real cherry matrix: two vertex-disjoint pairs
    badc = 0
    n = 10
    E, idx = edges(n)
    for _ in range(30):
        h = sum(1 << i for i in range(len(E)) if rng.random() < 0.4)
        M = cherry(n, idx, h)
        vs = list(range(n))
        rng.shuffle(vs)
        A1, B1, A2, B2 = vs[:2], vs[2:5], vs[5:7], vs[7:10]
        e1 = [idx[(min(a, b), max(a, b))] for a in A1 for b in B1]
        e2 = [idx[(min(a, b), max(a, b))] for a in A2 for b in B2]
        m2 = sum(1 << f for f in e2)
        badc += any(M[e] & m2 for e in e1)
    print("T5 BLOCK: (a), (b) rank formulas: %d violations in 120; (c) cross block zero: %d violations in 30" % (bad, badc))


def t6():
    viol_id = 0.0
    viol = 0
    viol_rank = 0
    n_cases = 0
    for _ in range(250):
        m = rng.randint(3, 8)
        q = rand_quad(m, rng.choice((0.3, 0.6)))
        Rm = rng.getrandbits(m)
        base = rng.choice((PS, 0.1, 0.3))
        pi = [0.5 if Rm >> i & 1 else base for i in range(m)]
        M = [0] * m
        for pm in q[0]:
            i = (pm & -pm).bit_length() - 1
            j = pm.bit_length() - 1
            M[i] |= 1 << j
            M[j] |= 1 << i

        def w(x, pr):
            r = 1.0
            for i in range(m):
                r *= pr[i] if x >> i & 1 else 1 - pr[i]
            return r
        lhs = sum(w(x, pi) * (-1 if ev_quad(q, x) else 1) for x in range(1 << m)) ** 2
        hp = [2 * t * (1 - t) for t in pi]
        rhs_id = 0.0
        prob = 0.0
        for h2 in range(1 << m):
            wh = w(h2, hp)
            pr2 = [0.5 if h2 >> i & 1 else pi[i] ** 2 / (pi[i] ** 2 + (1 - pi[i]) ** 2) for i in range(m)]
            inner = sum(w(x, pr2) * (-1 if ev_quad(q, x ^ h2) ^ ev_quad(q, x) else 1) for x in range(1 << m))
            rhs_id += wh * inner
            Mh = 0
            for i in range(m):
                if h2 >> i & 1:
                    Mh ^= M[i]
            if Mh & Rm == 0:
                prob += wh
            elif abs(inner) > 1e-12:
                viol += 1
        rk = rank_bits([M[i] for i in range(m) if Rm >> i & 1])
        pi0 = 2 * base * (1 - base)
        viol_id = max(viol_id, abs(lhs - rhs_id))
        viol += lhs > prob + 1e-12
        viol_rank += prob > (1 - pi0) ** rk + 1e-12
        n_cases += 1
    print("T6 VDC2: identity max |diff| %.1e; '|E|^2 <= P((M h')_R = 0)' and vanishing: %d violations; 'P <= (1 - pi_0)^rank(M[R,F])': %d violations; %d forms" % (viol_id, viol, viol_rank, n_cases))


def t7():
    viol = 0
    tight = 0.0
    for _ in range(400):
        m = rng.randint(2, 9)
        d = rng.randint(1, m)
        rows = [rng.getrandbits(m) for _ in range(d)]
        rk = rank_bits(rows)
        rhs = [rng.getrandbits(1) for _ in range(d)]
        pi0 = rng.choice((PI0, 0.2, 0.4))
        pi = [rng.choice((pi0, 1 - pi0, 0.5, rng.uniform(pi0, 1 - pi0))) for _ in range(m)]
        pr = 0.0
        nonempty = False
        for x in range(1 << m):
            if all(par(rows[i] & x) == rhs[i] for i in range(d)):
                nonempty = True
                wgt = 1.0
                for i in range(m):
                    wgt *= pi[i] if x >> i & 1 else 1 - pi[i]
                pr += wgt
        viol += pr > (1 - pi0) ** rk + 1e-12
        if nonempty:
            tight = max(tight, pr / (1 - pi0) ** rk)
    print("T7 SUBSPACE: %d violations in 400 affine subspaces; max ratio P/(1 - pi_0)^codim = %.4f" % (viol, tight))


def t8():
    viol = 0
    viol_up = 0
    eq_up = 0
    cases = 0
    for n in (10, 14, 20, 28):
        E, idx = edges(n)
        for _ in range(6):
            h = sum(1 << i for i in range(len(E)) if rng.random() < S)
            vs = list(range(n))
            rng.shuffle(vs)
            Vp = sorted(vs[rng.randint(0, n // 3):])
            M = cherry(n, idx, h, Vp)
            F = [idx[e] for e in itertools.combinations(Vp, 2)]
            RF = [e for e in F if h >> e & 1]
            rk = rank_bits([M[e] for e in RF])
            cases += 1
            if RF:
                viol_up += rk > len(RF) - 1
                eq_up += rk == len(RF) - 1
            for v in Vp:
                Nv = [a for a in Vp if a != v and h >> idx[(min(a, v), max(a, v))] & 1]
                d = len(Nv)
                star = [M[idx[(min(a, v), max(a, v))]] for a in Nv]
                colmask = sum(1 << idx[e] for e in itertools.combinations(Nv, 2))
                viol += rank_bits([r & colmask for r in star]) != max(d - 1, 0)
                viol += rk < d - 1
    print("T8 STAR on V': %d violations (star block rank = d - 1 and rank M[R,F] >= d - 1, all centres, %d instances); rank M[R,F] <= |R cap F| - 1: %d violations, equality in %d" % (viol, cases, viol_up, eq_up))


def t9():
    """the chain 383.1-383.3 on triangle parity itself: for (h, K, K', x_J) the conditional bias of D_h t on F under
    mu_h is at most (1 - pi_0)^(rank M_h[V'][R cap F, F] / 2). The measure parameter p_* is also replaced by larger
    values to make the test less trivial."""
    viol = 0
    cases = 0
    maxratio = 0.0
    for n, k in ((6, 2), (7, 2), (7, 1)):
        E, idx = edges(n)
        tris = tri_list(n, idx)
        N = len(E)
        for _ in range(40):
            dens = rng.choice((S, 0.5))
            h = sum(1 << i for i in range(N) if rng.random() < dens)
            K = rng.sample(range(n), k)
            K2 = rng.sample(range(n), k)
            Vp = sorted(set(range(n)) - set(K) - set(K2))
            F = [idx[e] for e in itertools.combinations(Vp, 2)]
            if len(F) > 12:
                continue
            Fm = sum(1 << e for e in F)
            M = cherry(n, idx, h, Vp)
            RF = [e for e in F if h >> e & 1]
            rk = rank_bits([M[e] for e in RF])
            ps = rng.choice((PS, 0.1, 0.25))
            pi0 = 2 * ps * (1 - ps)
            bound = (1 - pi0) ** (rk / 2)
            wts = []
            for sub in range(1 << len(F)):
                xF = 0
                wgt = 1.0
                for t, e in enumerate(F):
                    bit = sub >> t & 1
                    if bit:
                        xF |= 1 << e
                    pe = 0.5 if h >> e & 1 else ps
                    wgt *= pe if bit else 1 - pe
                wts.append((xF, wgt))
            for _ in range(6):
                xJ = rng.getrandbits(N) & ~Fm
                bias = sum(wgt * (-1 if tpar(xJ | xF ^ h, tris) ^ tpar(xJ | xF, tris) else 1) for xF, wgt in wts)
                cases += 1
                viol += abs(bias) > bound + 1e-12
                maxratio = max(maxratio, abs(bias) / bound)
    print("T9 conditional bias of D_h t given x_J <= (1 - pi_0)^(rank/2): %d violations in %d cases; max ratio %.4f" % (viol, cases, maxratio))


def t10():
    base = 1 - 2 * PS * PS
    print("T10 s = %.6f, p_* = %.6f, pi_0 = %.6f, 1 - 2 p_*^2 = %.6f, 2/(-ln) = %.1f" % (S, PS, PI0, base, 2 / -math.log(base)))
    n, eps, D = 300, 0.1, 3000
    k = n ** 0.3
    print("    381.3 at n = 300, delta = 0.3: n^2/8 - 2kn = %.0f versus 1747 ln(4/eps) + D/2 = %.0f (k = %.2f); with k n replaced by the exact J_*: %.0f"
          % (n * n / 8 - 2 * k * n, 1747 * math.log(4 / eps) + D / 2, k, n * n / 8 - 2 * (k * (k - 1) / 2 + k * (n - k))))
    b = 1 - S + S * math.sqrt(1 - PI0)
    c = (1 - PI0) ** -0.25
    print("    383.5: 1 - s + s sqrt(1 - pi_0) = %.6f, prefactor %.4f, rate %.5f" % (b, c, -math.log(b) / 2))
    for eps in (0.1, 0.01):
        m = math.ceil(2 * math.log(c / eps) / -math.log(b))
        print("    adv <= %.2f once n' - 1 >= %d, i.e. n - 2k >= %d (text: 828 and 1659)" % (eps, m, m + 1))
    # exact form with max(d - 1, 0): E (1 - pi_0)^((d - 1)_+ / 2)
    r = math.sqrt(1 - PI0)
    for m in (100, 828):
        loose = (b ** m) / r
        exact = loose - (1 - S) ** m * (1 / r - 1)
        print("    n' - 1 = %d: E r^(d-1) = %.6g, with (d - 1)_+ : %.6g" % (m, loose, exact))


if __name__ == "__main__":
    t1(); t2(); t3(); t4(); t5(); t6(); t7(); t8(); t9(); t10()
