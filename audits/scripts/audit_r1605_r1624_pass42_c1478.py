#!/usr/bin/env python3
"""Audit pass 42 (run 204, second unit): rounds 1605 to 1624 of proofs/STATUS_ROUTE_B_CLAUDE.md.
Python 3 standard library only.

U1  Section 472 (R649, never audited before): the N = 4 'minimizer' and the two reference forms;
    arank and arank^(q)/arank at q = 0.5, 0.7, 0.9, 0.99, exact enumeration over S and x.
U2  Section 482 (R659): the one-variable inequalities r g(1) <= f(r), r g(2) <= 2 f(r) in exact
    integer arithmetic for r = 1..400 (the author's table stops at r = 60), and the coloop facts on
    all 4 x 4 and random 5 x 5, 6 x 6 matrices.
U3  C1478 (conjecture, Sections 476, 478): sum_v (a(S) - a(S - v)) <= 3 a(S) on general trilinear
    forms (random 3-tensors, N = 4, 5; several densities; all restrictions S), and on symmetric
    trilinear forms of cubics N = 5, 6; reports the maximum ratio and how many forms attain 3.
U4  Section 485.2 (b), 486.2, 488.1: (I2) for k = 2 is rank subadditivity; structure lemma
    P(W_-g = 0 | x) = (1 + [e_g in U_x]) / |U_x|; disjoint supermultiplicativity; exact on random pencils.
"""
import random, itertools, math
from fractions import Fraction as Fr
random.seed(1605)

def rank_rows(rows):
    rows = list(rows); rk = 0
    while rows:
        piv = rows.pop()
        if piv:
            rk += 1; low = piv & -piv
            rows = [x ^ piv if x & low else x for x in rows]
    return rk

def a_table(N, T):
    """T: dict (i,j,k) -> 1 (coefficient of x_i y_j z_k). Returns list over S of 2^(-a(S)) as Fraction:
    E_{x in F2^S} 2^(-rank of the matrix (sum_i x_i T[i,j,k])_{j,k in S})."""
    sl = [[0] * N for _ in range(N)]         # sl[i][j] = bitmask over k
    for (i, j, k) in T:
        sl[i][j] ^= 1 << k
    out = []
    for S in range(1 << N):
        tot = Fr(0); cnt = 0
        x = S
        while True:                          # all submasks of S
            rows = [0] * N
            for i in range(N):
                if (x >> i) & 1:
                    for j in range(N):
                        rows[j] ^= sl[i][j]
            rk = rank_rows([rows[j] & S for j in range(N) if (S >> j) & 1])
            tot += Fr(1, 1 << rk); cnt += 1
            if x == 0: break
            x = (x - 1) & S
        out.append(tot / cnt)
    return out

def lg(fr): return math.log2(fr.numerator) - math.log2(fr.denominator)

def ratio_q(N, tab, q):
    f = sum(q**bin(S).count("1") * (1 - q)**(N - bin(S).count("1")) * tab[S] for S in range(1 << N))
    return lg(f) / lg(tab[-1])

def U1():
    forms = {
        "472.1 N = 4 minimizer": (4, [(0,2,3),(0,3,2),(1,3,0),(2,0,3),(3,0,1),(3,1,0)]),
        "monomial x1 y2 z3": (3, [(0,1,2)]),
        "diagonal, 5 terms": (5, [(i,i,i) for i in range(5)]),
    }
    for name, (N, mon) in forms.items():
        tab = a_table(N, {m: 1 for m in mon})
        print("U1 %-24s arank %.3f; arank^(q)/arank at q = 0.5, 0.7, 0.9, 0.99: %s" % (
            name, -lg(tab[-1]), ", ".join("%.3f" % ratio_q(N, tab, Fr(q)) for q in ("1/2", "7/10", "9/10", "99/100"))))
    print("U1 bootstrap exponent ln 0.62 / ln 0.9 = %.2f" % (math.log(0.62) / math.log(0.9)))

def U2():
    # f(r) = 1 - log2(1 + 2^-r);  g(d) = f(r) - f(r - d) = log2((2^(r-d) + 1) 2^d / (2^r + 1))
    # r g(1) <= f(r)   <=>  ((2^r + 2)/(2^r + 1))^r <= 2^(r+1)/(2^r + 1)
    # r g(2) <= 2 f(r) <=>  ((2^r + 4)/(2^r + 1))^r <= (2^(r+1)/(2^r + 1))^2
    bad = 0; eq = []
    for r in range(1, 401):
        A = 1 << r
        l1 = (A + 2)**r * (A + 1); r1 = (2 * A) * (A + 1)**r
        l2 = (A + 4)**r * (A + 1)**2; r2 = (2 * A)**2 * (A + 1)**r
        if r == 1:   # g(2) = f(1) - f(max(r - 2, 0)) = f(1): the claim r g(2) <= 2 f(r) is f(1) <= 2 f(1)
            l2, r2 = 1, 2
        if l1 > r1 or l2 > r2: bad += 1
        if l1 == r1: eq.append(("g1", r))
        if l2 == r2: eq.append(("g2", r))
    print("U2 one-variable inequalities, r = 1..400, exact integers: violations %d, equality cases %s" % (bad, eq))
    def facts(M, n):
        r = rank_rows(M)
        cols = [sum(((M[i] >> j) & 1) << i for i in range(n)) for j in range(n)]
        Rc = {v for v in range(n) if rank_rows(M[:v] + M[v+1:]) < r}
        Cc = {v for v in range(n) if rank_rows(cols[:v] + cols[v+1:]) < r}
        ok = len(Rc) <= r and len(Cc) <= r
        loss2 = loss1 = 0
        for v in range(n):
            mask = ~(1 << v)
            d = r - rank_rows([M[i] & mask for i in range(n) if i != v])
            ok &= 0 <= d <= 2 and (d == 0 or v in Rc | Cc) and (d < 2 or v in Rc & Cc)
            loss2 += d == 2; loss1 += d == 1
        ok &= 2 * loss2 + loss1 <= 2 * r
        return ok
    fails = 0; n = 4
    for code in range(1, 1 << 16):
        if not facts([(code >> (4 * i)) & 15 for i in range(4)], 4): fails += 1
    cnt = 65535
    for n in (5, 6):
        for _ in range(3000):
            dens = random.choice((0.15, 0.3, 0.5))
            M = [sum((random.random() < dens) << j for j in range(n)) for _ in range(n)]
            cnt += 1
            if not facts(M, n): fails += 1
    print("U2 coloop facts (d <= 2; d >= 1 only on Rc u Cc; d = 2 only on Rc n Cc; |Rc|, |Cc| <= r; 2 #{d=2} + #{d=1} <= 2r): %d matrices, failures %d" % (cnt, fails))

def c1478_stats(N, tab):
    worst = Fr(0); viol = 0; n_eq = 0
    for S in range(1, 1 << N):
        if tab[S] == 1: continue
        # prod_v B(S - v) <= B(S)^(|S| - 3)   (B = 2^-a), exact
        k = bin(S).count("1")
        prod = Fr(1)
        for v in range(N):
            if (S >> v) & 1: prod *= tab[S & ~(1 << v)]
        rhs = tab[S] ** (k - 3) if k >= 3 else Fr(1) / tab[S] ** (3 - k)
        if prod > rhs: viol += 1
        if prod == rhs: n_eq += 1
    return viol, n_eq

def ratio_full(N, tab):
    a = -lg(tab[-1])
    if a == 0: return 0.0
    full = (1 << N) - 1
    return sum(a + lg(tab[full & ~(1 << v)]) for v in range(N)) / a

def U3():
    tot = viol = eqS = 0; mx = 0.0
    for (N, nform) in ((4, 1500), (5, 400)):
        idx = list(itertools.product(range(N), repeat=3))
        for t in range(nform):
            dens = (0.03, 0.08, 0.2, 0.5)[t % 4]
            T = {m: 1 for m in idx if random.random() < dens}
            if not T: continue
            tab = a_table(N, T)
            v, e = c1478_stats(N, tab)
            tot += 1; viol += v; eqS += e; mx = max(mx, ratio_full(N, tab))
    print("U3 C1478 on general trilinear forms: %d forms (N = 4, 5), all restrictions S: violations %d, restrictions with equality %d, max ratio at S = [N]: %.4f" % (tot, viol, eqS, mx))
    tot = viol = 0; mx = 0.0
    for (N, nform) in ((5, 200), (6, 40)):
        triples = list(itertools.combinations(range(N), 3))
        for t in range(nform):
            dens = (0.1, 0.25, 0.5, 0.8)[t % 4]
            T = {}
            for m in triples:
                if random.random() < dens:
                    for perm in itertools.permutations(m): T[perm] = 1
            if not T: continue
            tab = a_table(N, T)
            v, e = c1478_stats(N, tab)
            tot += 1; viol += v; mx = max(mx, ratio_full(N, tab))
    print("U3 C1478 on symmetric trilinear forms of cubics: %d forms (N = 5, 6), all restrictions: violations %d, max ratio at S = [N]: %.4f" % (tot, viol, mx))

def U4():
    bad_struct = bad_super = bad_k2 = inst = 0
    for t in range(300):
        n = random.choice((3, 4)); k = random.choice((2, 3, 4))
        Ms = [[random.getrandbits(n) for _ in range(n)] for _ in range(k)]
        inst += 1
        def Mz(z):
            R = [0] * n
            for g in range(k):
                if (z >> g) & 1: R = [R[i] ^ Ms[g][i] for i in range(n)]
            return R
        rk = [rank_rows(Mz(z)) for z in range(1 << k)]
        # structure lemma: for each x, U_x = image of y -> (x^T M_g y)_g
        for x in range(1 << n):
            vecs = []
            for g in range(k):
                row = 0
                for i in range(n):
                    if (x >> i) & 1: row ^= Ms[g][i]
                vecs.append(row)                 # x^T M_g as a bitmask over y-coordinates
            U = set()
            for y in range(1 << n):
                U.add(sum((bin(vecs[g] & y).count("1") & 1) << g for g in range(k)))
            for g in range(k):
                # P_y(W_-g = 0) = #{y : W(y) in {0, e_g}} / 2^n = (1 + [e_g in U]) / |U|
                lhs = Fr(sum(1 for y in range(1 << n) if sum((bin(vecs[h] & y).count("1") & 1) << h for h in range(k)) in (0, 1 << g)), 1 << n)
                if lhs != Fr(1 + ((1 << g) in U), len(U)): bad_struct += 1
        # disjoint supermultiplicativity for all disjoint nonempty A, B
        def pi(A):
            zs = [z for z in range(1 << k) if z & ~A == 0]
            return Fr(sum(Fr(1, 1 << rk[z]) for z in zs), len(zs))
        for A in range(1, 1 << k):
            for B in range(1, 1 << k):
                if A & B == 0 and pi(A | B) < pi(A) * pi(B): bad_super += 1
        if k == 2 and rk[3] > rk[1] + rk[2]: bad_k2 += 1
    print("U4 %d random pencils (n = 3, 4; k = 2, 3, 4): structure lemma failures %d, disjoint supermultiplicativity failures %d, rank subadditivity failures %d" % (inst, bad_struct, bad_super, bad_k2))

U1(); U2(); U3(); U4()
